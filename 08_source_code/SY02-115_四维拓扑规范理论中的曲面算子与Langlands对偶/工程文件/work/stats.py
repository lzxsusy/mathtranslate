#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""统计成品与译文的规模指标，供 00-速览.md、投稿信息.md 与收尾汇报使用。

用法:
    python stats.py            # 读 源码/main.log 与 成品/*.pdf
"""
import glob
import hashlib
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "源码")
OUT = os.path.join(ROOT, "成品")

CJK = re.compile(u"[\u4e00-\u9fff]")


def read(p):
    with io.open(p, encoding="utf-8") as fh:
        return fh.read()


def main():
    # 页数
    logp = os.path.join(SRC, "main.log")
    pages = "?"
    if os.path.exists(logp):
        m = re.findall(r"Output written on \S+ \((\d+) pages", read(logp))
        if m:
            pages = m[-1]

    # 汉字与译注
    files = [os.path.join(SRC, "main.tex")]
    files += sorted(glob.glob(os.path.join(SRC, "front", "*.tex")))
    files += sorted(glob.glob(os.path.join(SRC, "chunks", "*.tex")))
    total_cjk = 0
    notes = 0
    for p in files:
        t = read(p)
        total_cjk += len(CJK.findall(t))
        notes += len(re.findall(r"\\zhnote\{", t))

    # 块数
    nb = 0
    cj = os.path.join(HERE, "chunks.json")
    if os.path.exists(cj):
        nb = len(json.load(io.open(cj, encoding="utf-8")))

    print("页数            %s" % pages)
    print("汉字数          %d" % total_cjk)
    print("译注 \\zhnote    %d" % notes)
    print("块数            %d" % nb)

    # 成品
    pdfs = sorted(glob.glob(os.path.join(OUT, "*.pdf")))
    if not pdfs:
        print("成品            （尚未生成）")
        return
    p = pdfs[0]
    data = io.open(p, "rb").read()
    h = hashlib.sha256(data).hexdigest()
    print("成品            %s" % os.path.basename(p))
    print("字节            %d" % len(data))
    print("sha256          %s" % h)
    print("sha256 前 16 位  %s" % h[:16])


if __name__ == "__main__":
    main()
