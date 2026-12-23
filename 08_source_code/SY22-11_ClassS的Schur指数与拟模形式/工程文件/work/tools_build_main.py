# -*- coding: utf-8 -*-
"""SY22-11：拼装 源码/main.tex = 源码/preamble.tex + 题名摘要(frontmatter.tex)
+ 十四块译文(chunks/ch01–ch14.tex) + 参考文献(refs.tex)。

底本：Christopher Beem, Palash Singh, Shlomo S. Razamat,
arXiv:2112.10715v1 [hep-th]（2021-12-20），14 页。
版式：article + ctex Fandol 11pt A4 单栏，2.3cm 边距，1.15 行距。
公式编号：正文全局 (1)–(57)，附录由 ch13 的 \appendix 后重置计数器并改为 (A1)–(A18)，与底本同号。
"""
import io
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEXDIR = os.path.join(ROOT, "源码")
WORK = os.path.join(ROOT, "工程文件", "work")


def main():
    base = io.open(os.path.join(TEXDIR, "preamble.tex"), encoding="utf-8").read()
    front = io.open(os.path.join(TEXDIR, "frontmatter.tex"), encoding="utf-8").read()
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    tail = ["\n\\begin{document}\n\n", front, "\n"]
    for c in plan:
        tail.append("\\input{chunks/%s}\n\n" % c["id"])
    tail.append("\\begingroup\\raggedright\\small\\linespread{0.98}\\selectfont\n\\input{refs}\n\\endgroup\n")
    tail.append("\\end{document}\n")
    out = base + "".join(tail)
    p = os.path.join(TEXDIR, "main.tex")
    io.open(p, "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", p, len(out), "chars")


if __name__ == "__main__":
    main()
