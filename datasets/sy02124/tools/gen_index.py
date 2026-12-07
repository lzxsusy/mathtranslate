# -*- coding: utf-8 -*-
"""生成 sy02124 的 index.jsonl 与 verification.jsonl。

用法：
    python datasets/sy02124/tools/gen_index.py            # 生成
    python datasets/sy02124/tools/gen_index.py --check     # 只校验，不写盘；不一致退出码 1

index.jsonl 每行一张卡：id/type/track/title/summary/pages/aliases
verification.jsonl 每行一条 check：id/status/checked_on/checks
"""
import argparse
import glob
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(ROOT))
INDEX = os.path.join(ROOT, "index.jsonl")
VERIF = os.path.join(ROOT, "verification.jsonl")


def load_cards():
    paths = sorted(glob.glob(os.path.join(ROOT, "cards", "**", "*.json"), recursive=True))
    cards = []
    for p in paths:
        if os.path.basename(p) in ("index.json", "work.json"):
            continue
        with open(p, encoding="utf-8") as f:
            cards.append((p, json.load(f)))
    return cards


def pages_of(card):
    pages = set()
    for s in card.get("sources") or []:
        for k in ("pages", "pdf_pages"):
            v = s.get(k)
            if isinstance(v, list):
                pages.update(int(x) for x in v if isinstance(x, int))
            elif isinstance(v, int):
                pages.add(v)
    return sorted(pages)


def build():
    idx_lines, ver_lines = [], []
    for path, c in load_cards():
        rel = os.path.relpath(path, REPO).replace("\\", "/")
        entry = {
            "id": c.get("id"),
            "type": c.get("type"),
            "track": c.get("track"),
            "title": c.get("title"),
            "summary": c.get("summary") or (c.get("natural_language") or {}).get("zh") or c.get("statement") or "",
            "pages": pages_of(c),
            "aliases": c.get("aliases") or [],
            "status": c.get("status"),
            "path": rel,
        }
        idx_lines.append(json.dumps(entry, ensure_ascii=False))
        v = c.get("verification") or {}
        if v:
            ver_lines.append(json.dumps({
                "id": c.get("id"),
                "status": v.get("status"),
                "checked_on": v.get("checked_on"),
                "checks": v.get("checks") or [],
            }, ensure_ascii=False))
    return idx_lines, ver_lines


def write_atomic(path, lines):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + ("\n" if lines else ""))
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    idx_lines, ver_lines = build()
    if args.check:
        ok = True
        for path, lines in ((INDEX, idx_lines), (VERIF, ver_lines)):
            cur = []
            if os.path.exists(path):
                with open(path, encoding="utf-8") as f:
                    cur = [ln.rstrip("\n") for ln in f if ln.strip()]
            if cur != lines:
                ok = False
                print("[不一致] %s：现有 %d 行，应为 %d 行" % (os.path.relpath(path, REPO), len(cur), len(lines)))
                for i in range(max(len(cur), len(lines))):
                    a = cur[i] if i < len(cur) else "<缺失>"
                    b = lines[i] if i < len(lines) else "<多余>"
                    if a != b:
                        print("  第一处差异 行%d\n    现有: %s\n    应为: %s" % (i + 1, a[:200], b[:200]))
                        break
        types = Counter(json.loads(x)["type"] for x in idx_lines)
        print("卡片 %d 张：%s" % (len(idx_lines), dict(types)))
        print("verification %d 条" % len(ver_lines))
        if not ok:
            sys.exit(1)
        print("index.jsonl / verification.jsonl 与 cards/ 一致")
        return

    write_atomic(INDEX, idx_lines)
    write_atomic(VERIF, ver_lines)
    print("写入 %s（%d 行）与 %s（%d 行）" % (INDEX, len(idx_lines), VERIF, len(ver_lines)))


if __name__ == "__main__":
    main()
