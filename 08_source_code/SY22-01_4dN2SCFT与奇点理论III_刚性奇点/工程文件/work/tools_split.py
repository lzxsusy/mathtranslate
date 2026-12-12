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
SRC = os.path.join(ROOT, "arxiv_src", "CNYYZ2017III.tex")
OUT = os.path.join(WORK, "src_chunks")


def read_src(path=SRC):
    """arXiv 源是混合编码：整体 UTF-8，但文献 [ALLM] 里 "Lü" 的 ü 是单字节 0xFC（latin-1）。

    先把这个字节补成 UTF-8 的 ü 再整体解码，其余原样（不改一个字，只是编码归一）。
    """
    data = io.open(path, "rb").read()
    data = data.replace(b"\xfc", b"\xc3\xbc")
    return data.decode("utf-8")


def main():
    raw = read_src().split("\n")
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    os.makedirs(OUT, exist_ok=True)
    for c in plan:
        a, b = c["src_lines"]
        body = "\n".join(raw[a - 1:b])
        p = os.path.join(OUT, "%s_src.tex" % c["id"])
        io.open(p, "w", encoding="utf-8").write(
            "%% %s  %s  src lines %d-%d\n%s\n" % (c["id"], c["title"], a, b, body))
        print("%s  lines %d-%d  %d chars" % (c["id"], a, b, len(body)))


if __name__ == "__main__":
    main()
