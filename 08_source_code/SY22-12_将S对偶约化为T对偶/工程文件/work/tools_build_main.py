# -*- coding: utf-8 -*-
"""SY22-12：拼装 源码/main.tex = 本脚本前导区 + frontmatter.tex + chunks.json 各块 + refs.tex。

底本：Jeffrey A. Harvey, Gregory Moore, Andrew Strominger,
arXiv:hep-th/9501022v2 [hep-th]，1995-03-02，14 页（旧式 harvmac）。
版式：article + ctex Fandol 11pt A4 单栏，2.3cm 边距，1.15 行距。
编号：正文 (1)–(30)；附录由 ch10 的 \\appendix 后计数器重置为 (A.1)–(A.6)，与底本同号。
显示层宏移植只作同义定义；数学记号本身不改。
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
\usepackage{graphicx}
\usepackage{bm}
\usepackage{array}
\usepackage{url}
\usepackage{cite}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage{newunicodechar}
\newunicodechar{′}{\ensuremath{\prime}}
\usepackage[margin=2.3cm]{geometry}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black,pdftitle={将 S-对偶约化为 T-对偶},pdfauthor={Jeffrey A. Harvey, Gregory Moore, Andrew Strominger}}

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\allowdisplaybreaks[1]
\linespread{1.15}
\renewcommand{\refname}{参考文献}

% 译注：蓝色脚注；\ifhmode\nobreak\fi 防注码单独成行
\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}
\let\SYoldfootnote\footnote
\renewcommand{\footnote}[1]{\SYoldfootnote{\raggedright #1}}

% ---- 底本自定义记号：语义照 arxiv_src/9501022.tex 第 9--27 行，换成等义的 LaTeX 写法 ----
\newcommand{\lieg}{{\underline{\mathbf g}}}
\newcommand{\liet}{{\underline{\mathbf t}}}
\newcommand{\Tr}{\operatorname{Tr}}
\newcommand{\p}{\partial}
\newcommand{\half}{\frac{1}{2}}
\newcommand{\IR}{\mathbb{R}}
\newcommand{\IC}{\mathbb{C}}
\newcommand{\IZ}{\mathbb{Z}}
"""


def main():
    front = io.open(os.path.join(TEXDIR, "frontmatter.tex"), encoding="utf-8").read()
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    tail = ["\n\\begin{document}\n\n", front, "\n"]
    for c in plan:
        tail.append("\\input{chunks/%s}\n\n" % c["id"])
    tail.append("\\begingroup\\raggedright\\small\\linespread{0.98}\\selectfont\n\\input{refs}\n\\endgroup\n")
    tail.append("\\end{document}\n")
    out = BASE + "".join(tail)
    p = os.path.join(TEXDIR, "main.tex")
    io.open(p, "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", p, len(out), "chars")


if __name__ == "__main__":
    main()
