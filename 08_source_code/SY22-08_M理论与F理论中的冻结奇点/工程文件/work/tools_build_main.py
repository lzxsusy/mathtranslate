# -*- coding: utf-8 -*-
"""拼装 源码/main.tex：中文版式前导区 + 题名页/摘要 ch01 + 七个正文译块 + 参考文献。

底本：Yuji Tachikawa, arXiv:1508.06679v2 [hep-th]（9 页）。中文可读版改用
article + ctex(Fandol) 11pt A4 单栏、2.5cm 边距、1.15 行距。
题名、报告号、作者单位、摘要、译者拟关键词、原题题注都写在 ch01（对应源 titlepage）。
源宏在导言重定义；正文不增删数学。
"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEXDIR = os.path.join(ROOT, "源码")
os.makedirs(TEXDIR, exist_ok=True)

PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,amsfonts}
\usepackage{mathtools}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{url}
\usepackage{cite}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage[margin=2.5cm]{geometry}
\usepackage{float}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black,pdftitle={M 理论与 F 理论中的冻结奇点},pdfauthor={Yuji Tachikawa}}

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\allowdisplaybreaks[1]
\linespread{1.15}
\numberwithin{equation}{section}
\renewcommand{\theequation}{\arabic{section}.\arabic{equation}}
\renewcommand{\refname}{参考文献}

% 译注：蓝色脚注；\ifhmode\nobreak\fi 防标号单独成行
\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}

% ---- 底本自定义记号：逐字取自 arxiv_src/frozenpaper7.tex 第 28--70 行 ----
\newcommand{\cM}{\mathcal{M}}
\newcommand{\cG}{\mathcal{C}}
\def\Nequals#1{$\mathcal{N}{=}#1$}
\newcommand{\cO}{\mathcal{O}}
\newcommand{\bC}{\mathbb{C}}
\newcommand{\bR}{\mathbb{R}}
\newcommand{\bZ}{\mathbb{Z}}
\def\ket#1{\left| #1 \right\rangle}
\def\bra#1{\left\langle #1 \right|}
\def\vev#1{\left\langle #1 \right\rangle}
\def\vvevv#1{\left\langle\left\langle #1 \right\rangle\right\rangle}
\def\SU{\mathrm{SU}}
\def\SL{\mathrm{SL}}
\def\ff{\mathfrak{f}}
\def\fg{\mathfrak{g}}
\def\fh{\mathfrak{h}}
\def\fk{\mathfrak{k}}
\def\fsu{\mathfrak{su}}
\def\fso{\mathfrak{so}}
\def\fsp{\mathfrak{sp}}
\def\fe{\mathfrak{e}}
\let\oldmid\mid
\def\mid{\,\oldmid\,}
\def\ord{\mathop{\mathrm{ord}}}
\def\gcd{\mathop{\mathrm{gcd}}}
\def\iia{\mathrm{IIA}}
\def\iib{\mathrm{IIB}}
\def\II{I\!I}
\def\III{I\!I\!I}
\def\IV{I\!V}
"""

TAIL = r"""
\begin{document}

\input{chunks/ch01}
\input{chunks/ch02}
\input{chunks/ch03}
\input{chunks/ch04}
\input{chunks/ch05}
\input{chunks/ch06}
\input{chunks/ch07}
\input{chunks/ch08}
\input{refs}
\end{document}
"""


def main():
    out = PREAMBLE + TAIL
    p = os.path.join(TEXDIR, "main.tex")
    io.open(p, "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", p, len(out), "chars")


if __name__ == "__main__":
    main()
