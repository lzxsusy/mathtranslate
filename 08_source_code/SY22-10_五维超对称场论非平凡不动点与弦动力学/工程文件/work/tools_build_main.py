# -*- coding: utf-8 -*-
"""拼装 源码/main.tex：中文 article+ctex(Fandol) 前导区 + 题名摘要 + 九块译文 + 参考文献。

底本：N. Seiberg, arXiv:hep-th/9608111v2 [hep-th]，13 页（PDF p1 题名页，印刷页 1 = PDF p2）。
数学宏 \CA \CF \CT \CN 沿用底本（语义不译）；其余显示层从 1996 harvmac 改为标准 article。
公式编号 \numberwithin{equation}{section}：§2 2.1–2.6，§3 3.1–3.8，§4 4.1–4.5，共 19 式，与底本 PDF 同号。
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
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black,pdftitle={五维超对称场论、非平凡不动点与弦动力学},pdfauthor={Nathan Seiberg}}

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\allowdisplaybreaks[1]
\linespread{1.15}
\numberwithin{equation}{section}
\renewcommand{\refname}{参考文献}

% 译注：蓝色脚注；\ifhmode\nobreak\fi 防注码单独成行
\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}
\let\SYoldfootnote\footnote
\renewcommand{\footnote}[1]{\SYoldfootnote{\raggedright #1}}

% ---- 底本自定义数学宏（语义逐字取自 arxiv_src/hep-th9608111.tex 第 86--94 行；只作 \cal→\mathcal 等同义写法） ----
\newcommand{\CA}{{\mathcal{A}}}
\newcommand{\CF}{{\mathcal{F}}}
\newcommand{\CT}{{\mathcal{T}}}
\newcommand{\CN}{{\mathcal{N}}}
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
