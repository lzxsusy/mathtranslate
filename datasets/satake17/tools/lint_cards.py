#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lint_cards.py —— satake17 资料卡质检（对齐 04_playbook/23 规范 v1.0）。

用法：
    python tools/lint_cards.py                # 全量质检
    python tools/lint_cards.py --allow-missing # 起草阶段（related 可暂时悬空）
    python tools/lint_cards.py --strict        # 有 error 时退出码 1

检查：JSON 可解析；id/文件/type/目录一致；type 必填字段；summary ≤120 汉字；
question 以问号结尾；sources 的 section/quote/pages(1–38)/anchor；概念卡 key_points/formulas/
proof 规则；推导卡 steps 四字段；勘误卡 location/original/corrected/why；related 可解析；
禁本机绝对路径；track/status/rights 合法。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACKS = {"A", "B", "C", "D", "E", "F", "G", "O"}
STATUS = {"draft", "dev", "reviewed", "published"}
RIGHTS = {"rewritten", "self", "arxiv", "book"}
PROOF = {"complete", "sketch", "cited", "none"}
KIND_TYPE = {"concepts": "concept", "derivations": "derivation", "corrections": "correction"}
ID_RE = re.compile(r"^satake17/(concept|deriv|correction)/([a-z0-9]+(?:-[a-z0-9]+)*)$")
ANCHOR_RE = re.compile(r"^(A|B|C|D) (p\.\d+(\s*[–-]\s*\d+)?(\s+eq\.?\s*\(?[\w.\-]+\)?)?|nLab: .+)$")
ABS_RE = re.compile(r"(?:[A-Za-z]:\\+(?:Users|admin|Desktop|dsh|Program|Windows)|C:/Users|/c/Users|file:///)")


def text_len(s: str) -> int:
    s = re.sub(r"\$[^$]*\$", "", s or "")
    s = re.sub(r"\s+", "", s)
    return len(s)


def check_card(path: Path, card: dict, ids: set, allow_missing: bool) -> list[str]:
    e: list[str] = []
    kind = path.parent.name
    want = KIND_TYPE.get(kind, "?")
    cid = card.get("id", "")
    m = ID_RE.match(cid)
    if not m:
        e.append(f"id 格式错：{cid}")
    else:
        if m.group(1) != {"concept": "concept", "derivation": "deriv", "correction": "correction"}[want]:
            e.append("id 类型与目录不符")
        if m.group(2) != path.stem:
            e.append(f"slug 与文件名不符：{m.group(2)} vs {path.stem}")
    if card.get("type") != want:
        e.append(f"type 应为 {want}，实为 {card.get('type')}")
    if card.get("track") not in TRACKS:
        e.append(f"track 非法：{card.get('track')}")
    if card.get("status") not in STATUS:
        e.append(f"status 非法：{card.get('status')}")
    if card.get("rights") not in RIGHTS:
        e.append(f"rights 非法：{card.get('rights')}")

    if text_len(card.get("summary", "")) > 120:
        e.append(f"summary 过长：{text_len(card.get('summary', ''))}")
    q = card.get("question", "")
    if not q.rstrip().endswith(("？", "?")):
        e.append("question 未以问号结尾")

    # type 必填
    if want in ("concept",):
        for f in ("definition", "key_points", "formulas"):
            if not card.get(f):
                e.append(f"缺字段 {f}")
        if not isinstance(card.get("definition"), dict) or not (card.get("definition") or {}).get("text"):
            e.append("definition.text 必填")
        if len(card.get("key_points", [])) < 3:
            e.append("key_points 至少 3 条")
        if len(card.get("formulas", [])) < 1:
            e.append("formulas 至少 1 条")
        for j, t in enumerate(card.get("theorems", [])):
            pr = (t or {}).get("proof") or {}
            st = pr.get("status")
            if st not in PROOF:
                e.append(f"theorems[{j}].proof.status 非法：{st}")
                continue
            steps = pr.get("steps") or []
            if st == "complete":
                if len(steps) < 2:
                    e.append(f"theorems[{j}] complete 需 ≥2 步")
                for k, stp in enumerate(steps):
                    if not stp.get("text") or not stp.get("why"):
                        e.append(f"theorems[{j}].steps[{k}] 缺 text/why")
            elif st == "sketch" and not pr.get("gap_note"):
                e.append(f"theorems[{j}] sketch 必须有 gap_note")
            if not t.get("source"):
                e.append(f"theorems[{j}] 缺 source")
    elif want == "derivation":
        for f in ("goal", "setup", "steps", "result", "gaps"):
            if not card.get(f):
                e.append(f"缺字段 {f}")
        steps = card.get("steps", [])
        if len(steps) < 3:
            e.append(f"steps 至少 3 条（现 {len(steps)}）")
        for k, stp in enumerate(steps):
            for f in ("text", "why", "locator", "provenance"):
                if not stp.get(f):
                    e.append(f"steps[{k}] 缺 {f}")
            if stp.get("provenance") not in {"A", "B", "C"}:
                e.append(f"steps[{k}].provenance 非法")
            if not ANCHOR_RE.match(stp.get("locator", "")):
                e.append(f"steps[{k}].locator 格式错：{stp.get('locator')}")
        if not card.get("gaps"):
            e.append("gaps 至少 1 条")
    elif want == "correction":
        for f in ("location", "original", "corrected", "why", "note"):
            if not card.get(f):
                e.append(f"缺字段 {f}")

    if want in ("concept", "derivation"):
        if not isinstance(card.get("pitfalls"), list) or len(card.get("pitfalls", [])) < 2:
            e.append("pitfalls 至少 2 条")
    rel = card.get("related", [])
    if not isinstance(rel, list) or len(rel) < 1:
        e.append("related 至少 1 条")
    if not allow_missing:
        for r in rel:
            if r not in ids:
                e.append(f"related 指向不存在的卡：{r}")

    srcs = card.get("sources", [])
    if not isinstance(srcs, list) or not srcs:
        e.append("sources 必须非空")
    for i, s in enumerate(srcs or []):
        if s.get("text") not in {"A", "B", "C", "D"}:
            e.append(f"sources[{i}].text 非法")
        if not s.get("section"):
            e.append(f"sources[{i}] 缺 section")
        pages = s.get("pages")
        if not (isinstance(pages, list) and len(pages) == 2 and all(isinstance(x, int) and not isinstance(x, bool) for x in pages)):
            e.append(f"sources[{i}].pages 必须是两整数")
        elif not (1 <= pages[0] <= pages[1] <= 38):
            e.append(f"sources[{i}].pages 越界（本包印本页 1–38）：{pages}")
        if not ANCHOR_RE.match(s.get("anchor", "")):
            e.append(f"sources[{i}].anchor 格式错：{s.get('anchor')}")
        if not s.get("quote"):
            e.append(f"sources[{i}] 缺逐字 quote")

    raw = json.dumps(card, ensure_ascii=False)
    if ABS_RE.search(raw):
        e.append("含本机绝对路径")
    return e


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("target", nargs="?", default="cards")
    ap.add_argument("--allow-missing", action="store_true")
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    base = ROOT / args.target if not Path(args.target).is_absolute() else Path(args.target)

    cards: dict[Path, dict | None] = {}
    for kind in KIND_TYPE:
        for p in sorted((base / kind).glob("*.json")):
            try:
                cards[p] = json.loads(p.read_text(encoding="utf-8"))
            except Exception as ex:  # noqa: BLE001
                print(f"[JSON ERROR] {p.name}: {ex}")
                cards[p] = None
    ids = {c["id"] for c in cards.values() if c}
    dup = len(cards) - len(ids)
    total_err = 0
    by_track: dict[str, int] = {}
    for p, c in cards.items():
        if c is None:
            total_err += 1
            continue
        errs = check_card(p, c, ids, args.allow_missing)
        by_track[c.get("track", "?")] = by_track.get(c.get("track", "?"), 0) + 1
        if errs:
            total_err += len(errs)
            print(f"{p.name}:")
            for x in errs:
                print(f"  - {x}")
    print("-" * 60)
    print(f"cards={len(cards)} ids={len(ids)} dup={dup} tracks={by_track} errors={total_err}")
    if total_err == 0:
        print("OK: 0 error")
    if args.strict and (total_err or dup):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
