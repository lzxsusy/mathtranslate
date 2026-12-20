# -*- coding: utf-8 -*-
"""拼装 源码/main.tex：中文版式前导区 + 底本记号宏（自 arXiv 源原样抽取）+ 八个译块 + 参考文献。

底本为 revtex4-1 双栏 letter；中文可读版改用 article + ctex(Fandol)、A4 单栏，
节号仍用罗马数字 I–VI（\\thesection = \\Roman），公式/图/参考文献编号自动与底本一致。
题名、作者/单位、摘要、关键词由本脚本直接写入 main.tex（不占 chunk）。
"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "arxiv_src", "CFD-PRL-ArxivV2-07-02-v2.tex")
TEXDIR = os.path.join(ROOT, "源码")
WORK = os.path.join(ROOT, "工程文件", "work")
os.makedirs(TEXDIR, exist_ok=True)

raw = io.open(SRC, encoding="utf-8").read().split("\n")

# ---- 抽取底本正文用到的记号宏（源文件第 30–53 行；逐字保留）----
i0 = next(i for i, l in enumerate(raw) if l.startswith(r"\def \be {\begin{equation}}"))
i1 = next(i for i, l in enumerate(raw) if l.startswith(r"\DeclareMathOperator*{\argmin}"))
MACROS = "\n".join(raw[i0:i1 + 1]).rstrip()
assert r"\def\mc{\mathcal}" in MACROS and r"\newcommand{\fracs}" in MACROS

PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,amsthm,amsfonts}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{url}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage[margin=2.5cm]{geometry}
\usepackage{newunicodechar}
\newunicodechar{θ}{\ensuremath{\theta}}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black}

\graphicspath{{figures/}}

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\allowdisplaybreaks[1]
\linespread{1.15}

% 节号沿用底本的罗马数字 I–VI
\renewcommand{\thesection}{\Roman{section}}

% 译注：蓝色脚注；\ifhmode\nobreak\fi 防标号单独成行
\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}

% 底本用 {\it ...} {\bf ...} 等旧式声明，补上以防新发行版移除
\providecommand{\it}{\itshape}
\providecommand{\sl}{\slshape}
\providecommand{\sc}{\scshape}
\providecommand{\bf}{\bfseries}
\providecommand{\rm}{\rmfamily}
\providecommand{\sf}{\sffamily}
\providecommand{\tt}{\ttfamily}

% ===== 以下记号宏与底本完全一致（自 arXiv 源第 30–53 行原样抽取，未改一字符）=====
"""

TAIL = r"""
\begin{document}

\title{五维超共形场论与图}

\author{Fabio Apruzzi$^{1}$\quad Craig Lawrie$^{2}$\quad Ling Lin$^{2}$\\ Sakura Sch\"afer-Nameki$^{1}$\quad Yi-Nan Wang$^{1}$\\[6pt]
\small $^{1}$Mathematical Institute, University of Oxford, Woodstock Road,\\ Oxford, OX2 6GG, United Kingdom\\
\small $^{2}$Department of Physics and Astronomy, University of Pennsylvania,\\ Philadelphia, PA 19104, USA}

\date{}

\maketitle

\begin{abstract}
\noindent 我们提出一种图论描述，用以确定并刻画由 6d $\mathcal N=(1,0)$ 超共形场论（SCFT）作圆约化所产生的 5d 超共形场论（SCFT）。每个 5d SCFT 由一个图刻画，称为组合纤维图（Combined Fiber Diagram，CFD）。CFD 之间的跃迁编码触发 SCFT 之间流的质量形变。如此，给定 6d 理论的全套后裔可由单个边缘 CFD 得到。这些图编码关键物理信息，如超共形味对称性与 BPS 态。正如我们对 6d 极小 $(E_6,E_6)$ 与 $(D_k,D_k)$ 共形物质（对任意 $k$）的 5d 后裔所展示的，我们的方案不仅重现已知结果，还尤其对迄今未知的味对称性增强作出预言。
\end{abstract}

\noindent\textbf{关键词：}超共形场论；Calabi--Yau 上的 M 理论。

\noindent{\small 原题：\emph{5d Superconformal Field Theories and Graphs}；arXiv:1906.11820v2 [hep-th]，2019 年 7 月 2 日。}

\bigskip

"""


def main():
    parts = [PREAMBLE, "% ===== 底本记号宏 =====\n", MACROS + "\n", TAIL]
    for k in range(1, 9):
        parts.append("\\input{chunks/ch%02d}\n" % k)
    parts.append("\\input{refs}\n\\end{document}\n")
    out = "".join(parts)
    io.open(os.path.join(TEXDIR, "main.tex"), "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", os.path.join(TEXDIR, "main.tex"), len(out), "chars")


if __name__ == "__main__":
    main()
