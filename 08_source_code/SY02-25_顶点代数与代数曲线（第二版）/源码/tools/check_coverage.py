#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""编号覆盖自检：原文每个「节.序号」编号是否都在译文里出现。

用法（在 源码/ 目录下）：
    python tools/check_coverage.py            # 检查全部已存在的块
    python tools/check_coverage.py ch09 ch10a

口径：
  · 原文侧：`_底本/SY02-25/ch_blocks/<block>.txt` 中行首的 N.M.K.
  · 译文侧：chunks/<block>.tex 里 `\\para{N.M.K}`、`\\statement{类型}{N.M.K}`、`\\tag{N.M.K}`
  · 只做覆盖率检查，不判断内容对错；缺号必须人工确认是「原书无此号」还是「漏译」。
"""
import glob
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ORIG = r"（仓外）_底本/SY02-25\ch_blocks"

NUM = re.compile(r"^\s*(\d+\.\d+\.\d+)\.")
IN_TEX = [
    re.compile(r"\\para\{(\d+\.\d+\.\d+)\}"),
    re.compile(r"\\statement\{[^{}]*\}\{(\d+\.\d+\.\d+)\}"),
    re.compile(r"\\tag\{(\d+\.\d+\.\d+)\}"),
    # 原书有些编号段落没有小标题，译稿直接写成 \textbf{1.2.7.}（与 \para 同形）
    re.compile(r"\\textbf\{(\d+\.\d+\.\d+)\.\}"),
]


def check(block):
    chunk = os.path.join(ROOT, "chunks", block + ".tex")
    orig = os.path.join(ORIG, block + ".txt")
    if not os.path.exists(chunk):
        return None
    if not os.path.exists(orig):
        print("%-8s 无原文对照文件" % block)
        return 0
    nums = []
    for line in io.open(orig, encoding="utf-8"):
        m = NUM.match(line)
        if m:
            nums.append(m.group(1))
    s = io.open(chunk, encoding="utf-8").read()
    have = set()
    for rx in IN_TEX:
        have |= set(rx.findall(s))
    miss = [x for x in nums if x not in have]
    flag = "OK " if not miss else "缺 "
    print("%-8s %s 原文 %3d, 译文编号 %3d, 缺 %2d  %s"
          % (block, flag, len(nums), len(have), len(miss), ", ".join(miss)))
    return len(miss)


def main():
    blocks = sys.argv[1:] or sorted(
        os.path.basename(p)[:-4] for p in glob.glob(os.path.join(ROOT, "chunks", "*.tex")))
    total = 0
    for b in blocks:
        r = check(b)
        if r:
            total += r
    print("-" * 62)
    print("合计缺号 %d（缺号须人工确认，见 STATUS.md 欠账清单）" % total)
    sys.exit(0 if total == 0 else 1)


if __name__ == "__main__":
    main()
