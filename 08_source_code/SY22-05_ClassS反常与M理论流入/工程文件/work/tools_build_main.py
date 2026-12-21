# -*- coding: utf-8 -*-
"""拼装 源码/main.tex：中文版式前导区 + 八个译块 + 参考文献。

底本为 revtex4-1/prl 双栏 letter；中文可读版改用 article + ctex(Fandol)、A4 单栏。
题名、作者/单位、摘要、关键词由本脚本直接写入 main.tex（不占 chunk）。
节号沿用底本的罗马数字 I–VI；公式/图/参考文献编号由 LaTeX 自动生成。
"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEXDIR = os.path.join(ROOT, "源码")
WORK = os.path.join(ROOT, "工程文件", "work")
os.makedirs(TEXDIR, exist_ok=True)

PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,amsfonts}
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

% 底本 bbl 的 revtex 标记可能用到旧式声明，补上以防新发行版移除
\providecommand{\it}{\itshape}
\providecommand{\sl}{\slshape}
\providecommand{\sc}{\scshape}
\providecommand{\bf}{\bfseries}
\providecommand{\rm}{\rmfamily}
\providecommand{\sf}{\sffamily}
\providecommand{\tt}{\ttfamily}

% 底本用 acknowledgments 环境；中文版排成不编号的「致谢」小节
\newenvironment{acknowledgments}{\section*{致谢}}{}
"""

TAIL = r"""
\begin{document}

\title{Class $\mathcal S$ 反常：来自 M 理论流入}

\author{Ibrahima Bah$^{1}$\quad Federico Bonetti$^{1}$\\ Ruben Minasian$^{2}$\quad Emily Nardoni$^{3}$\\[6pt]
\small $^{1}$Department of Physics and Astronomy, Johns Hopkins University, 3400 North Charles Street,\\ Baltimore, MD 21218, USA\\
\small $^{2}$Institut de Physique Th\'{e}orique, Universit\'{e} Paris Saclay, CNRS, CEA,\\ F-91191, Gif-sur-Yvette, France\\
\small $^{3}$Mani L. Bhaumik Institute for Theoretical Physics, Department of Physics and Astronomy,\\ University of California, Los Angeles, CA 90095, USA}

\date{}

\maketitle

\begin{abstract}
\noindent 我们利用相应 M 理论构型中的反常流入——其中 $N$ 层 M5-膜缠在带穿刺点的黎曼面上——给出了具有任意正则穿刺点的 $A_{N-1}$ 型四维 $\mathcal N=2$ class $\mathcal S$ 理论反常多项式的第一性原理推导。在我们的方法中，穿刺点的标记完全来自对 11 维几何与 $G_4$ 通量的分析。我们着重讨论流入方法在 AdS/CFT 对应中的应用。
\end{abstract}

\noindent\textbf{关键词：}反常流入；'t Hooft 反常；M 理论；class $\mathcal S$ 理论。

\noindent{\small 原题：\emph{Class $\mathcal S$ Anomalies from M-theory Inflow}；arXiv:1812.04016v1 [hep-th]，2018 年 12 月 10 日。}

\bigskip

"""


def main():
    parts = [PREAMBLE, TAIL]
    for k in range(1, 9):
        parts.append("\\input{chunks/ch%02d}\n" % k)
    parts.append("\\input{refs}\n\\end{document}\n")
    out = "".join(parts)
    io.open(os.path.join(TEXDIR, "main.tex"), "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", os.path.join(TEXDIR, "main.tex"), len(out), "chars")


if __name__ == "__main__":
    main()
