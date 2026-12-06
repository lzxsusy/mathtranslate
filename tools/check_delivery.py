#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查一个「数译」工程根是否把源码、工程文件、成品和资料卡都交齐了。

用法：
    python tools/check_delivery.py 08_source_code/SY02-118_xxx
    python tools/check_delivery.py 08_source_code/SY02-118_xxx --allow-no-meta

设计目标：专门抓「只有成品 PDF、源码/工程文件丢了」和「0 字节占位文件」这两类
历史问题。退出码 0 表示通过，1 表示有 error（warning 不阻断）。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

CARD_FILES = [
    "00-速览.md",
    "01-概念.tsv",
    "02-命题.tsv",
    "03-条款索引.md",
    "04-术语文献勘误.md",
]
ZERO_BAD_SUFFIXES = {
    ".tex",
    ".bib",
    ".tsv",
    ".md",
    ".json",
    ".pdf",
    ".tar",
    ".gz",
    ".eps",
    ".png",
    ".jpg",
}
INCLUDE_RE = re.compile(r"\\(?:input|include)\s*\{([^}]+)\}")


def first_existing(*paths: Path) -> Path | None:
    for p in paths:
        if p.exists():
            return p
    return None


def nonempty(p: Path) -> bool:
    return p.is_file() and p.stat().st_size > 0


def count_tsv_rows(p: Path) -> int:
    lines = [ln for ln in p.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()]
    return max(0, len(lines) - 1)


def check(root: Path, allow_no_meta: bool = False) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    root = root.resolve()

    if not root.is_dir():
        return [f"工程根不存在：{root}"], warnings

    src = first_existing(root / "源码", root / "source")
    if src is None:
        errors.append("缺 源码/（或 source/）目录")
        src = root / "源码"

    main_tex = src / "main.tex"
    if not nonempty(main_tex):
        errors.append(f"缺 {main_tex.relative_to(root)}，或文件为 0 字节")
    else:
        text = main_tex.read_text(encoding="utf-8", errors="replace")
        if len(text) < 800:
            errors.append(f"{main_tex.relative_to(root)} 只有 {len(text)} 字符，像占位文件")
        for m in INCLUDE_RE.finditer(text):
            ref = m.group(1).strip()
            if not ref or "\\" in ref or "#" in ref:
                continue
            candidates = [src / ref, src / (ref + ".tex")]
            if not any(p.is_file() and p.stat().st_size > 0 for p in candidates):
                errors.append(f"{main_tex.relative_to(root)} 引用的 {ref} 不存在或为 0 字节")

    tex_files = [p for p in src.rglob("*.tex") if p.is_file()]
    tex_bytes = sum(p.stat().st_size for p in tex_files)
    if tex_bytes < 10_000:
        warnings.append(f"源码 .tex 总量只有 {tex_bytes} 字节，确认不是残稿")
    chunks_dir = src / "chunks"
    chunk_tex = [p for p in chunks_dir.glob("*.tex") if p.is_file() and p.stat().st_size > 0] if chunks_dir.exists() else []
    if not chunk_tex:
        errors.append("源码/chunks/ 下没有非空 .tex 分块")

    chunks_json = root / "工程文件" / "work" / "chunks.json"
    if not nonempty(chunks_json):
        errors.append("缺 工程文件/work/chunks.json，或为 0 字节")
    else:
        try:
            data = json.loads(chunks_json.read_text(encoding="utf-8", errors="replace"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"chunks.json 不是合法 JSON：{exc}")
            data = None
        if isinstance(data, list):
            n_chunks = len(data)
        elif isinstance(data, dict):
            n_chunks = len(data.get("chunks") or [])
        else:
            n_chunks = 0
        if n_chunks <= 0:
            errors.append("chunks.json 里没有分块")
        elif chunk_tex and len(chunk_tex) + 1 < n_chunks:
            warnings.append(f"chunks.json 有 {n_chunks} 块，但 源码/chunks/ 只有 {len(chunk_tex)} 个 .tex")

    for rel in ["工程文件/work/通读笔记.md", "工程文件/work/glossary.tsv", "工程文件/work/definitions.tsv"]:
        p = root / rel
        if not nonempty(p):
            errors.append(f"缺 {rel}，或为 0 字节")
    if nonempty(root / "工程文件/work/通读笔记.md"):
        note = (root / "工程文件/work/通读笔记.md").read_text(encoding="utf-8", errors="replace")
        if len(note) < 300:
            warnings.append("通读笔记不足 300 字符，gate 可能不过")

    product_dir = root / "成品"
    products = [p for p in product_dir.glob("*.pdf") if p.is_file()] if product_dir.exists() else []
    products = [p for p in products if p.stat().st_size > 100_000]
    if not products:
        errors.append("缺 成品/*.pdf（>100KB）")
    if not (root / "成品").exists():
        warnings.append("没有 成品/ 目录（老工程可能用 deliverable/）")

    brief = first_existing(root / "BRIEF.md", root / "工程文件" / "BRIEF.md", root / "工程文件/work/BRIEF.md")
    handoff = first_existing(root / "HANDOFF.md", root / "工程文件" / "HANDOFF.md", root / "工程文件/work/HANDOFF.md")
    if brief is None or not nonempty(brief):
        errors.append("缺 BRIEF.md")
    if handoff is None or not nonempty(handoff):
        errors.append("缺 HANDOFF.md")
    if not nonempty(root / "版权与署名.md"):
        errors.append("缺 版权与署名.md")

    card_dir = root / "资料卡"
    for name in CARD_FILES:
        p = card_dir / name
        if not nonempty(p):
            errors.append(f"缺 资料卡/{name}，或为 0 字节")
    card1 = card_dir / "01-概念.tsv"
    card2 = card_dir / "02-命题.tsv"
    if nonempty(card1):
        n = count_tsv_rows(card1)
        if n < 10:
            errors.append(f"资料卡/01-概念.tsv 只有 {n} 条（要求 ≥10）")
    if nonempty(card2):
        n = count_tsv_rows(card2)
        if n < 8:
            errors.append(f"资料卡/02-命题.tsv 只有 {n} 条（要求 ≥8）")

    prefix = root.name.split("_", 1)[0]
    meta = root.parent.parent / "03_translations_meta" / prefix / "投稿信息.md"
    if not nonempty(meta) and not allow_no_meta:
        errors.append(f"缺 03_translations_meta/{prefix}/投稿信息.md")

    for p in root.rglob("*"):
        if p.is_file() and p.stat().st_size == 0 and p.suffix.lower() in ZERO_BAD_SUFFIXES:
            errors.append(f"0 字节文件：{p.relative_to(root)}")

    return errors, warnings


def main() -> int:
    ap = argparse.ArgumentParser(description="检查数译工程交付完整性")
    ap.add_argument("roots", nargs="+", help="一个或多个工程根目录")
    ap.add_argument("--allow-no-meta", action="store_true", help="允许缺 03_translations_meta/<卷号>/投稿信息.md")
    args = ap.parse_args()

    failed = 0
    for raw in args.roots:
        root = Path(raw)
        errors, warnings = check(root, allow_no_meta=args.allow_no_meta)
        print(f"\n== {root}")
        for w in warnings:
            print(f"  [warn] {w}")
        for e in errors:
            print(f"  [error] {e}")
        if errors:
            failed += 1
        else:
            print("  [ok] 交付完整")
    if failed:
        print(f"\n{failed} 个工程未通过")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
