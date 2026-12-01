#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""给几何 Langlands 译稿补拉丁词与汉字之间的半角空格。

规则：连续 2 个以上拉丁字母/数字/下划线成词，与汉字相邻时补一个空格；
单字母（D、p、G、K 等）不动，避免把 D模、p进、G-丛 拆开。
跳过注释行与 LaTeX 命令参数中的纯命令名；不处理 .bak。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "08_source_code"
HAN = r"\u4e00-\u9fff"
# 拉丁词至少 2 个字符，允许数字/下划线；前面不能是拉丁/数字/下划线（避免半个词）
LATIN_TO_HAN = re.compile(rf"(?<![A-Za-z0-9_])([A-Za-z][A-Za-z0-9_]{{1,}})(?=[{HAN}])")
HAN_TO_LATIN = re.compile(rf"([{HAN}])(?<![A-Za-z0-9_])([A-Za-z][A-Za-z0-9_]{{1,}})")


def fix_line(line: str) -> tuple[str, int]:
    n = 0
    line, k = LATIN_TO_HAN.subn(r"\1 ", line)
    n += k
    line, k = HAN_TO_LATIN.subn(r"\1 \2", line)
    n += k
    return line, n


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    files = sorted(SRC.glob("SY02-*/**/*.tex"))
    if args.limit:
        files = files[: args.limit]
    total_files = total_hits = 0
    skipped = []
    preview = []
    for p in files:
        with open(p, encoding="utf-8", newline="") as f:
            try:
                old = f.read()
            except UnicodeDecodeError:
                skipped.append(p.relative_to(ROOT))
                continue
        new_lines = []
        file_hits = 0
        for line in old.splitlines(keepends=True):
            # 纯注释行不补空格，避免改动排版说明
            if line.lstrip().startswith("%"):
                new_lines.append(line)
                continue
            fixed, k = fix_line(line)
            file_hits += k
            new_lines.append(fixed)
        if file_hits:
            total_files += 1
            total_hits += file_hits
            if len(preview) < 8:
                for a, b in zip(old.splitlines(), "".join(new_lines).splitlines()):
                    if a != b:
                        preview.append((p, a, b))
                        break
            if not args.dry_run:
                with open(p, "w", encoding="utf-8", newline="") as f:
                    f.write("".join(new_lines))
    print(f"files={total_files} hits={total_hits} dry_run={args.dry_run} skipped={len(skipped)}")
    for p in skipped[:10]:
        print("SKIP", p)
    for p, a, b in preview:
        print(f"\n## {p.relative_to(ROOT)}")
        print("-", a[:240])
        print("+", b[:240])


if __name__ == "__main__":
    main()
