# -*- coding: utf-8 -*-
"""按 chunks.json 的 src_lines 把 arXiv 源切成英文源块，供逐块对照翻译。

用法：python 工程文件/work/tools_split.py
产物：工程文件/work/src_chunks/chNN_src.tex（英文原文，只读参考，不入 源码/）
"""
import io
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
SRC = os.path.join(ROOT, "arxiv_src", "CFD-PRL-ArxivV2-07-02-v2.tex")
OUT = os.path.join(WORK, "src_chunks")


def main():
    raw = io.open(SRC, encoding="utf-8").read().split("\n")
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    os.makedirs(OUT, exist_ok=True)
    for c in plan:
        a, b = c["src_lines"]
        body = "\n".join(raw[a - 1:b])
        p = os.path.join(OUT, "%s_src.tex" % c["id"])
        io.open(p, "w", encoding="utf-8", newline="\n").write(
            "%% %s  %s  src lines %d-%d\n%s\n" % (c["id"], c["title"], a, b, body))
        print("%s  lines %d-%d  %d chars" % (c["id"], a, b, len(body)))


if __name__ == "__main__":
    main()
