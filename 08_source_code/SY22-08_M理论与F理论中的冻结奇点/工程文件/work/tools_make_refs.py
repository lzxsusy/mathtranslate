# -*- coding: utf-8 -*-
"""从 arxiv_src/frozenpaper7.bbl 照录全部 \\bibitem 到 源码/refs.tex。

不改文献文字、不删未引条目；仅把 thebibliography 的宽度参数 {10} 换成 {99}
（显示层，容纳两位编号 [10]–[16]），并保留源头的 \\begingroup\\raggedright。
"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BBL = os.path.join(ROOT, "arxiv_src", "frozenpaper7.bbl")
OUT = os.path.join(ROOT, "源码", "refs.tex")


def main():
    t = io.open(BBL, encoding="utf-8").read()
    old = r"\begin{thebibliography}{10}"
    new = r"\begin{thebibliography}{99}"
    if old not in t:
        raise SystemExit("bbl 中未找到 thebibliography{10}")
    t = t.replace(old, new, 1)
    t = t.replace(r"\begingroup\raggedright\begin{thebibliography}", r"\begingroup\raggedright\small\begin{thebibliography}", 1)
    head = "% refs.tex：自 arxiv_src/frozenpaper7.bbl 照录（16 条 \\bibitem，文字未改；仅 thebibliography 宽度 10→99、保留 \\raggedright 并加 \\small 以排在一页内）\n"
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(head + t)
    print("wrote", OUT, "bibitems:", t.count("\\bibitem"))


if __name__ == "__main__":
    main()
