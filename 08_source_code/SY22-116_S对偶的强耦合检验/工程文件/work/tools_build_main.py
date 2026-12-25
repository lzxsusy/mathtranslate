# -*- coding: utf-8 -*-
r"""SY22-116：拼装 源码/main.tex = 本脚本前导区 + frontmatter.tex + chunks.json 各块 + refs.tex。

底本：Cumrun Vafa, Edward Witten, arXiv:hep-th/9408074v2 [hep-th]，1994-09-01，100 页（旧式 harvmac）。
版式：article + ctex Fandol 11pt A4 单栏，2.3cm 边距，1.15 行距。
编号：207 个 equation 环境由 LaTeX 自动编号（与底本同一计数器，不手写编号）；
文献 62 条在 源码/refs.tex（英文照录，按底本印刷 [1]–[62] 顺序）。
显示层宏只作同义定义；数学记号本身不改。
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
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black,pdftitle={S-对偶的强耦合检验},pdfauthor={Cumrun Vafa, Edward Witten}}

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

% ---- 底本自定义记号：语义照 arxiv_src/Vafa-Witten_9408074.tex 的 \def\Tr，换成等义的 LaTeX 写法 ----
\newcommand{\Tr}{\operatorname{Tr}}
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
