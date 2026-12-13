#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""S3-b 临时脚本：统计 ch10–ch13 术语/结构出现次数（去注释行）。"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRCCH = os.path.join(os.path.dirname(os.path.dirname(HERE)), "源码", "chunks")

TERMS = ["chtouca", "shtuka", "邻近闭链", "邻近链", "划分", "分划", "分拆",
         "巡游算子", "造腿", "灭腿", "融合", "合并", "上同调对应", "主丛",
         "非分裂群", "非分歧", "一致化", "γ-因子", "凝聚", "层"]
STRUCT = ["\\section", "\\subsection", "\\begin{thm}", "\\begin{prop}", "\\begin{lem}",
          "\\begin{rem}", "\\begin{defi}", "\\xymatrix", "\\begin{CD}",
          "\\ysrc", "\\zhnote", "\\label", "\\eqref", "\\ref{"]


def strip_comments(s):
    out = []
    for line in s.split("\n"):
        # 保留 \% 转义的情况简单处理：本工程正文无 \% 转义
        i = line.find("%")
        out.append(line if i < 0 else line[:i])
    return "\n".join(out)


rows = {}
for ch in ["ch10", "ch11", "ch12", "ch13"]:
    s = strip_comments(open(os.path.join(SRCCH, ch + ".tex"), encoding="utf-8").read())
    d = {}
    for t in TERMS + STRUCT:
        n = s.count(t)
        if n:
            d[t] = n
    rows[ch] = d

allk = []
for d in rows.values():
    for k in d:
        if k not in allk:
            allk.append(k)

w = max(len(k) for k in allk) + 2
print("".ljust(w) + "".join(c.rjust(8) for c in rows))
for k in allk:
    print(k.ljust(w) + "".join(str(rows[c].get(k, 0)).rjust(8) for c in rows))
