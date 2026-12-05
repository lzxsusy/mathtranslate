# -*- coding: utf-8 -*-
"""从 源码/源文 切出正文（去掉标题页/摘要），生成结构测试用 main。"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.abspath(__file__))
SR = os.path.join(ROOT, "源码", "源文")
OUT = os.path.join(ROOT, "源码")

A = open(os.path.join(SR, "_body_A.tex"), encoding="utf-8").read()
B = open(os.path.join(SR, "_body_B.tex"), encoding="utf-8").read()

# A: 从 \section{Introduction} 开始
ia = A.index("\\section{Introduction}")
bodyA = A[ia:]
# B: 从 \section{Introduction} 到 \bibliographystyle 之前
ib = B.index("\\section{Introduction}")
ie = B.index("\\bibliographystyle")
bodyB, tailB = B[ib:ie], B[ie:]
# B 的参考文献：main.bbl 全文
bbl = open(os.path.join(SR, "main.bbl"), encoding="utf-8").read()
bbl = bbl.replace("\\begin{thebibliography}", "\\begin{thebibliography}", 1)

open(os.path.join(OUT, "body_A_test.tex"), "w", encoding="utf-8", newline="\n").write(bodyA)
open(os.path.join(OUT, "body_B_test.tex"), "w", encoding="utf-8", newline="\n").write(bodyB)
open(os.path.join(OUT, "refs_B.tex"), "w", encoding="utf-8", newline="\n").write(
    "%% 论文二参考文献（由 main.bbl 转来，thebibliography + \\bibitem）\n" + bbl)

main = r"""%% 结构测试主文件（英文原文全文，验证两篇合并后能否编译）
\documentclass[11pt]{amsart}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{mathrsfs}
\usepackage{setspace}
\usepackage{comment}
\usepackage{url}
\usepackage[alphabetic]{amsrefs}
\usepackage[dvipsnames]{xcolor}
\usepackage{xspace}
\usepackage{graphicx}
\usepackage[mathcal]{euscript}
\usepackage{verbatim}
\usepackage{tikz}
\usepackage{tikz-cd}
\usepackage[all]{xy}
\usepackage{enumerate}
\usepackage{framed}
\usepackage{bbm}
\usepackage{stmaryrd}
\usepackage[titletoc]{appendix}
\usepackage{adjustbox}
\usepackage[margin=1in]{geometry}
\usepackage[hidelinks]{hyperref}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\emergencystretch=6em
\tolerance=5000
\raggedbottom
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!55!black}{【译注】#1}}}
\AtBeginDocument{%
  \let\uppercasenonmath\@empty
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{摘要}%
  \renewcommand{\refname}{参考文献}%
  \renewcommand{\proofname}{证明}%
  \renewcommand{\figurename}{图}%
  \renewcommand{\tablename}{表}%
}
\begin{document}
\part{Geometric Langlands for Irregular Theta Connections and Epipelagic Representations}
\begingroup
\setcounter{section}{0}
\input{macros_A}
\input{body_A_test}
\endgroup
\clearpage
\part{Special Cycle on Shtukas and Categorical Trace}
\begingroup
\setcounter{section}{0}
\input{macros_B}
\input{body_B_test}
\input{refs_B}
\endgroup
\end{document}
"""
open(os.path.join(OUT, "_test_main.tex"), "w", encoding="utf-8", newline="\n").write(main)
print("bodyA", len(bodyA), "bodyB", len(bodyB), "bbl", len(bbl), "tailB", len(tailB))
print("bodyA 末:", bodyA.strip()[-80:].replace("\n", " "))
print("bodyB 末:", bodyB.strip()[-80:].replace("\n", " "))
print("tailB:", tailB)
