# -*- coding: utf-8 -*-
"""拼装 源码/main.tex：中文 article+ctex(Fandol) 前导区 + 源宏 + 题名摘要 + 16 块 + refs + 附录。

底本：F. Apruzzi, I. Bah, F. Bonetti, S. Schäfer-Nameki, arXiv:2208.07373v2 [hep-th]，10 页。
数学宏原样取自底本前导区，存于 preamble_macros.tex；正文只读 源码/frontmatter.tex 与 chunks。
公式编号：主文 global 1..17；附录 A/B/C 由 \\appendix + \\numberwithin 重置为 A/B/C 前缀。
"""
import io
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEXDIR = os.path.join(ROOT, "源码")
WORK = os.path.join(ROOT, "工程文件", "work")

BASE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{xcolor}
\usepackage{amsmath,amssymb,amsfonts,amsthm}
\usepackage{mathtools}
\usepackage{graphicx}
\usepackage{bm}
\usepackage{slashed}
\usepackage{array}
\usepackage{longtable}
\usepackage{float}
\usepackage{url}
\usepackage{cite}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage[margin=2.3cm]{geometry}
\usepackage{newunicodechar}
\newunicodechar{π}{\ensuremath{\pi}}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black,pdftitle={全息与膜的非可逆对称性},pdfauthor={Fabio Apruzzi, Ibrahima Bah, Federico Bonetti, Sakura Schäfer-Nameki}}

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\allowdisplaybreaks[1]
\linespread{1.15}
\numberwithin{equation}{section}
\renewcommand{\theequation}{\ifnum\value{section}>0 \thesection\arabic{equation}\else\arabic{equation}\fi}
\renewcommand{\refname}{参考文献}

% 译注：蓝色脚注；\ifhmode\nobreak\fi 防注码单独成行
\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}

% 原文脚注较长且含公式：仅以 raggedright 改善断行，不改内容
\let\SYoldfootnote\footnote
\renewcommand{\footnote}[1]{\SYoldfootnote{\raggedright #1}}

"""


def main():
    macros = io.open(os.path.join(WORK, "preamble_macros.tex"), encoding="utf-8").read()
    front = io.open(os.path.join(TEXDIR, "frontmatter.tex"), encoding="utf-8").read()
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    ids = [c["id"] for c in plan]
    main_ids = [i for i in ids if int(i[2:]) <= 10]
    app_ids = [i for i in ids if int(i[2:]) > 10]
    tail = ["\n\\begin{document}\n\n", front, "\n"]
    for cid in main_ids:
        tail.append("\\input{chunks/%s}\n\n" % cid)
    # 参考文献排版：footnotesize + 稍紧行距，使 41 条连续排在主文之后，避免仅数条落入孤立页
    tail.append("\\begingroup\\raggedright\\footnotesize\\linespread{0.98}\\selectfont\n\\input{refs}\n\\endgroup\n")
    tail.append("\\clearpage\n\\appendix\n")
    for cid in app_ids:
        tail.append("\\input{chunks/%s}\n\n" % cid)
    tail.append("\\end{document}\n")
    out = BASE + macros + "\n" + "".join(tail)
    p = os.path.join(TEXDIR, "main.tex")
    io.open(p, "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", p, len(out), "chars")


if __name__ == "__main__":
    main()
