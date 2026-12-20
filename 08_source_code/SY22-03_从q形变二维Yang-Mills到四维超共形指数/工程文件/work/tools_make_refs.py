# -*- coding: utf-8 -*-
"""生成 源码/refs.tex：底本参考文献原样照录（不译）。

源：arxiv_src/src/2dqYMindex26A.tex（latin-1 字节，541 行）第 439–539 行
    = \begin{thebibliography}{99} ... \end{thebibliography}（14 条 \bibitem）。
照录范围：作者、期刊、卷页年、arXiv 号；源 tex 中被 % 注释掉的论文标题行同样保留
（LaTeX 会忽略它们，底本 PDF 印刷出来也没有标题）。不改动任何字符。
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "arxiv_src", "src", "2dqYMindex26A.tex")
OUT = os.path.join(ROOT, "源码", "refs.tex")


def main():
    raw = open(SRC, "rb").read().decode("latin-1").split("\n")
    i0 = next(i for i, l in enumerate(raw) if l.strip() == r"\begin{thebibliography}{99}")
    i1 = next(i for i, l in enumerate(raw) if l.strip() == r"\end{thebibliography}")
    block_lines = raw[i0:i1 + 1]
    block = "\n".join(block_lines[:1] + [r"\raggedright\small"] + block_lines[1:]).rstrip()
    # 注：唯一新增的排版命令是 \raggedright\small（紧接 \begin{thebibliography}{99} 之后），
    #     用于消除英文参考文献行在中文 A4 版心下产生的 2 处 Underfull \hbox，并把末条 [14] 收回第 10 页；书目内容一字未改。
    header = (
        "% 参考文献：底本原样照录（不译）；条目顺序、编号、\\bibitem 键与底本一致。\n"
        "% 由 工程文件/work/tools_make_refs.py 从 arxiv_src/src/2dqYMindex26A.tex 第 439–539 行生成。\n"
        "% 底本用 revtex 的 thebibliography 环境；在 article 下同样排版，源 tex 中被注释的标题行保留。\n"
        "% 为消除 2 处 Underfull hbox 并收紧参考文献版面，在 \\begin{thebibliography}{99} 后加一行 \\raggedright\\small（仅排版）。\n"
    )
    out = header + block + "\n"
    open(OUT, "w", encoding="utf-8", newline="\n").write(out)
    n = sum(1 for l in raw[i0:i1 + 1] if l.startswith(r"\bibitem"))
    print("wrote", OUT, len(out), "chars;", n, "bibitems")


if __name__ == "__main__":
    main()
