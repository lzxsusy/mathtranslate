# -*- coding: utf-8 -*-
"""看中文/英文源文件的行。写卡与校对时用。

用法：
  python tools/src_view.py p01a 60 100          # 中文 p01a 第 60–100 行（带行号）
  python tools/src_view.py p01a 60 100 --en     # 英文对应文件
  python tools/src_view.py --grep "基本引理" p08  # 在某章中搜
"""
from __future__ import annotations

import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_ZH = os.path.join(ROOT, "..", "..", "08_source_code", "SY02-82_调和分析迹公式与志村簇（Clay 4）", "源码", "chapters")
SRC_EN = os.path.join(ROOT, "..", "..", "08_source_code", "SY02-82_调和分析迹公式与志村簇（Clay 4）", "源码en")


def path_of(name, en=False):
    if en:
        p = os.path.join(SRC_EN, name + ".tex")
    else:
        p = os.path.join(SRC_ZH, name + ".tex")
    return os.path.normpath(p)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("chapter")
    ap.add_argument("start", nargs="?", type=int)
    ap.add_argument("end", nargs="?", type=int)
    ap.add_argument("--en", action="store_true")
    ap.add_argument("--grep")
    ap.add_argument("--context", type=int, default=0)
    a = ap.parse_args()
    p = path_of(a.chapter, a.en)
    if not os.path.isfile(p):
        print("no file:", p, file=sys.stderr)
        return 1
    lines = open(p, encoding="utf-8").read().splitlines()
    if a.grep:
        for i, ln in enumerate(lines, 1):
            if a.grep in ln:
                lo = max(1, i - a.context)
                hi = min(len(lines), i + a.context)
                for j in range(lo, hi + 1):
                    print(f"{j:5d}| {lines[j-1]}")
                print("-----")
        return 0
    s = a.start or 1
    e = a.end or len(lines)
    for j in range(s, min(e, len(lines)) + 1):
        print(f"{j:5d}| {lines[j-1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
