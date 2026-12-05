# -*- coding: utf-8 -*-
"""输出 chunks/*.tex 中每个页锚 \ysrc{p} 的行号区间（p 从该行起到下一个页锚前一行）。"""
import glob
import os
import re

SRC = "源码"
ORDER = ["ch-1", "ch-2", "ch-3", "ch-4", "ch-5a", "ch-5b", "ch-6"]
files = [os.path.join(SRC, "chunks", n + ".tex") for n in ORDER]
files = [f for f in files if os.path.exists(f)]
YS = re.compile(r"\\ysrc\{(\d+)\}")
rows = []
for f in files:
    lines = open(f, encoding="utf-8").read().split("\n")
    marks = [(i + 1, int(m.group(1))) for i, l in enumerate(lines) for m in [YS.search(l)] if m]
    for k, (ln, p) in enumerate(marks):
        end = (marks[k + 1][0] - 1) if k + 1 < len(marks) else len(lines)
        # 若下一个页锚在别的文件，则本页在本文件末尾结束，下一文件接着算
        rows.append((p, os.path.basename(f), ln, end))
for p, f, a, b in rows:
    print("%2d  %-8s L%d-L%d" % (p, f, a, b))
