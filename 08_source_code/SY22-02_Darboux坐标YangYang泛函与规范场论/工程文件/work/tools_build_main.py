# -*- coding: utf-8 -*-
"""拼装 源码/main.tex：中文版式前导区 + 底本记号宏（自 arXiv 源原样抽取）+ 中文标题页 + 8 个块 + 参考文献。

记号宏一个字符都不改，保证数学零改动；只把版式、定理环境名、题名、摘要与日期改成中文。
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "arxiv_src", "DarbouxCargeseFin2013.tex")
TEXDIR = os.path.join(ROOT, "源码")
os.makedirs(TEXDIR, exist_ok=True)

raw = open(SRC, encoding="utf-8").read().split("\n")

# ---- 抽取底本的记号宏区（第 25 行 \\newcommand{\\ttbs} 到第 124 行 \\hyphenation{...}）----
try:
    i0 = next(i for i, l in enumerate(raw) if l.startswith(r"\newcommand{\ttbs}"))
    i1 = next(i for i, l in enumerate(raw) if l.startswith(r"\hyphenation{"))
except StopIteration:
    raise SystemExit("找不到宏区标记")
MACROS = "\n".join(raw[i0:i1 + 1]).rstrip()
for must in (r"{\CalN}", r"{\p}", r"{\ve}", r"{\gm}", r"{\CalO}"):
    if must not in MACROS:
        raise SystemExit("宏区抽取不完整：" + must)

PREAMBLE = r"""\documentclass[11pt,fleqn,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,amsthm,amsfonts}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{url}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage[margin=2.5cm]{geometry}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black}

\graphicspath{{figures/}}

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\allowdisplaybreaks[1]
\linespread{1.15}

% ---- 定理类环境：名字中文化（底本为物理论文，正文未用到定理环境，此处备而不用）----
\theoremstyle{plain}
\newtheorem{thm}{定理}[section]
\newtheorem{lem}[thm]{引理}
\newtheorem{prop}[thm]{命题}
\newtheorem{cor}[thm]{推论}
\theoremstyle{definition}
\newtheorem{defn}[thm]{定义}
\newtheorem{example}[thm]{例}
\theoremstyle{remark}
\newtheorem{rmk}[thm]{注}

\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}

% 底本第 278、284、285 行用 \l（ł，共形因子）而数学字体 lmmi10 没有该字形，
% 底本 PDF 上只印成一个 l。为保留原符号又不出缺字，把 \l 在数学模式下按文本 ł 排出。
\let\svl\l
\renewcommand{\l}{\text{\svl}}

% 底本用 {\it ...} {\sl ...} {\bf ...} {\rm ...} 这类旧式声明，补上以防新发行版移除
\providecommand{\it}{\itshape}
\providecommand{\sl}{\slshape}
\providecommand{\sc}{\scshape}
\providecommand{\bf}{\bfseries}
\providecommand{\rm}{\rmfamily}
\providecommand{\sf}{\sffamily}
\providecommand{\tt}{\ttfamily}
\providecommand{\uppercasenonmath}[1]{}

\makeatletter
\AtBeginDocument{%
  \renewcommand{\uppercasenonmath}[1]{}%
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{摘要}%
  \renewcommand{\refname}{参考文献}%
  \renewcommand{\proofname}{证明}%
  \def\@setdate{日期：\@date。}%
}
\makeatother

"""

TAIL = r"""\begin{document}

\title{Darboux 坐标、Yang--Yang 泛函与规范场论}

\author{N. Nekrasov\\
IHES, 35 route de Chartres, 91440 Bures-sur-Yvette, France\\
ITEP, Bol. Cheremushkinskaya 25, 117259 Moscow, Russia\\
Simons Center for Geometry and Physics, Stony Brook University, USA
\and
A. Rosly\\
ITEP, Bol. Cheremushkinskaya 25, 117259 Moscow, Russia\\
Laboratory of Algebraic Geometry, SU-HSE, 7 Vavilova Str., 117312 Moscow, Russia
\and
S. Shatashvili\\
IHES, 35 route de Chartres, 91440 Bures-sur-Yvette, France\\
Hamilton Mathematics Institute, Trinity College Dublin, Dublin 2, Ireland\\
School of Mathematics, Trinity College Dublin, Dublin 2, Ireland}

\date{\today}

\maketitle

\begin{abstract}
带固定单值共轭类的、$\Sigma$ 上 $SL_2$ 平坦联络的模空间，被赋予一套全纯 Darboux 坐标；在这套坐标下，$SL_2$-opers 簇的生成函数等同于相应四维 $\CalN=2$ 超对称理论（受二维 $\Omega$-形变）有效扭转超势的普适部分。由此可以用对偶规范群局部系统模空间的经典几何，给出量子 Hitchin 系统 Yang--Yang 泛函的定义，并在秩一情形把它与四维规范理论的瞬子计数联系起来。

\bigskip
\noindent TCD MATH 11-05\\
\noindent HMI-11-04\\
\noindent IHES/P/11/16\\
\noindent ITEP-TH-16/11
\end{abstract}

\newpage
\setcounter{tocdepth}{2}
\tableofcontents
\newpage

"""


def main():
    parts = [PREAMBLE, "% ===== 以下记号宏与底本完全一致（自 arXiv 源原样抽取，未改一字符）=====\n",
             MACROS + "\n\n", TAIL]
    for k in range(1, 9):
        parts.append("\\input{chunks/ch%02d}\n" % k)
    parts.append("\\input{refs}\n\n\\end{document}\n")
    out = "".join(parts)
    open(os.path.join(TEXDIR, "main.tex"), "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", os.path.join(TEXDIR, "main.tex"), len(out), "chars")


if __name__ == "__main__":
    main()
