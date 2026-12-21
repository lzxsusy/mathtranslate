# -*- coding: utf-8 -*-
r"""生成 源码/refs.tex：参考文献照录底本（不译）。

1994 年底本的 thebibliography 直接写在主 tex 末尾（源行 357–376），共 10 条。
本脚本逐行摘录 \begin{thebibliography}{90}...\end{thebibliography}，仅添加生成说明；
条目正文（作者、题名、刊名、卷页年、预印本号、原有拼写与标点）逐字保留，不译、不纠错。
"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "arxiv_src", "hep-th9401021.tex")
OUT = os.path.join(ROOT, "源码", "refs.tex")


def main():
    lines = io.open(SRC, encoding="utf-8").read().split("\n")
    b0 = next(i for i, l in enumerate(lines) if l.strip().startswith(r"\begin{thebibliography}"))
    b1 = next(i for i, l in enumerate(lines) if l.strip().startswith(r"\end{thebibliography}"))
    body = "\n".join(lines[b0:b1 + 1])
    n = body.count(r"\bibitem{")
    assert n == 10, n
    head = (
        "%% 参考文献：底本 thebibliography 原样照录（不译）；编号 [1]–[10] 与底本 PDF p7–p8 一致。\n"
        "%% 条目正文逐字未改（含原有拼写、缩写与标点；tools_make_refs.py 生成）。\n"
    )
    # 仅排版：参考文献用不齐右行，避免长条目的 Underfull hbox；不改任何条目文字。
    body = body.replace(r"\begin{thebibliography}{90}", "\\begin{thebibliography}{90}\n\\raggedright", 1)
    out = head + body + "\n"
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", OUT, "bibitems:", n)


if __name__ == "__main__":
    main()
