# -*- coding: utf-8 -*-
r"""生成 源码/refs.tex：参考文献照录底本（不译）。

底本 arxiv_src/SU.bbl 共 17 条 \bibitem{ContributionXX}（PZ, PE, BL, MO, DU,
WI, MA, PU, DI, HO, ZA, TA, RR, QZ, MI, PA, KL）。本脚本摘录
\begin{thebibliography}...\end{thebibliography} 的条目正文，只添加 \raggedright
（仅显示层，避免长条目的 Underfull hbox）；作者、题名、刊名、arXiv 号、原有拼写
（如 {\tt ...}、{\bf xx}、{\bf 000}）逐字保留，不译、不纠错、不补 DOI。
"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "arxiv_src", "SU.bbl")
OUT = os.path.join(ROOT, "源码", "refs.tex")


def main():
    text = io.open(SRC, encoding="utf-8").read()
    b0 = text.index(r"\begin{thebibliography}")
    b1 = text.index(r"\end{thebibliography}") + len(r"\end{thebibliography}")
    body = text[b0:b1]
    n = body.count(r"\bibitem{")
    assert n == 17, n
    body = body.replace(r"\begin{thebibliography}{10}", "\\begin{thebibliography}{10}\n\\raggedright", 1)
    head = (
        "%% 参考文献：底本 arxiv_src/SU.bbl 原样照录（不译）；17 条 \\bibitem{ContributionXX}，编号 [1]–[17]。\n"
        "%% 条目正文逐字未改（含原有拼写、{\\tt ...}、{\\bf xx}、占位 000 与 arXiv 号）；仅显示层加 \\raggedright。\n"
        "%% 由 工程文件/work/tools_make_refs.py 生成。\n"
        "\\providecommand{\\href}[2]{#2}\n"
    )
    out = head + body + "\n"
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", OUT, "bibitems:", n, "chars:", len(out))


if __name__ == "__main__":
    main()
