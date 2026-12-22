# -*- coding: utf-8 -*-
"""按 chunks.json 的 src_lines 切出清理后的英文源块（L4，不入库）。

仅去除注释、空行，并把源稿的旧式公式宏规范成标准环境，供逐块对照。
原始 arXiv 源始终保持不动。原文：arxiv_src/Non-InvsHolov2.tex。
"""
import io
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
SRC = os.path.join(ROOT, "arxiv_src", "Non-InvsHolov2.tex")
OUT = os.path.join(WORK, "src_chunks")


def strip_comment(line):
    j = 0
    while j < len(line):
        if line[j] == "%":
            k = j - 1
            n = 0
            while k >= 0 and line[k] == "\\":
                n += 1
                k -= 1
            if n % 2 == 0:
                return line[:j]
        j += 1
    return line


def canon(s):
    """旧式公式宏 -> 标准 LaTeX 环境；不触碰任何数学符号。"""
    rules = [
        (r"\\beq(?![A-Za-z])", r"\\begin{equation}"),
        (r"\\eeq(?![A-Za-z])", r"\\end{equation}"),
        (r"\\be(?![A-Za-z])", r"\\begin{equation}"),
        (r"\\ee(?![A-Za-z])", r"\\end{equation}"),
        (r"\\ba(?![A-Za-z])", r"\\begin{aligned}"),
        (r"\\ea(?![A-Za-z])", r"\\end{aligned}"),
        (r"\\nn(?![A-Za-z])", r"\\nonumber"),
    ]
    for old, new in rules:
        s = re.sub(old, new, s)
    return s


def main():
    raw = io.open(SRC, encoding="utf-8").read().split("\n")
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    os.makedirs(OUT, exist_ok=True)
    for c in plan:
        a, b = c["src_lines"]
        body = "\n".join(strip_comment(l).rstrip() for l in raw[a - 1:b])
        body = canon(body)
        # 去掉纯空行（保留换行结构，便于阅读）
        body = "\n".join(l for l in body.split("\n") if l.strip())
        p = os.path.join(OUT, "%s_src.tex" % c["id"])
        io.open(p, "w", encoding="utf-8", newline="\n").write(
            "%% %s  %s  orig lines %d-%d\n%s\n" % (c["id"], c["title"], a, b, body))
        print("%s  orig lines %d-%d  %d chars" % (c["id"], a, b, len(body)))


if __name__ == "__main__":
    main()
