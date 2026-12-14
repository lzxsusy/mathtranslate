#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""S3-b 临时脚本：比较法文源块与译本块中的 gather*/gather 块（含 xymatrix）是否逐字一致。"""
import re
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRCCH = os.path.join(ROOT, "源码", "chunks")


def blocks(path):
    s = open(path, encoding="utf-8").read()
    return re.findall(r"\\begin\{gather\*?\}.*?\\end\{gather\*?\}", s, re.S)


def norm(b):
    b = re.sub(r"%[^\n]*", "", b)
    b = b.replace("\\begin{gather*}", "\\begin{gather}").replace("\\end{gather*}", "\\end{gather}")
    return re.sub(r"\s+", " ", b).strip()


for ch in sys.argv[1:]:
    fr = blocks(os.path.join(HERE, "_b_%s.src.tex" % ch))
    zh = blocks(os.path.join(SRCCH, ch + ".tex"))
    print("=== %s: fr=%d zh=%d ===" % (ch, len(fr), len(zh)))
    for i in range(max(len(fr), len(zh))):
        a = norm(fr[i]) if i < len(fr) else "<none>"
        b = norm(zh[i]) if i < len(zh) else "<none>"
        same = (a == b)
        print("  block %d: %s" % (i, "IDENTICAL" if same else "DIFF"))
        if not same:
            # 找出第一处不同
            n = min(len(a), len(b))
            k = next((j for j in range(n) if a[j] != b[j]), n)
            print("    first diff at %d" % k)
            print("    fr: ...%s..." % a[max(0, k - 60):k + 90].replace("\n", " "))
            print("    zh: ...%s..." % b[max(0, k - 60):k + 90].replace("\n", " "))
