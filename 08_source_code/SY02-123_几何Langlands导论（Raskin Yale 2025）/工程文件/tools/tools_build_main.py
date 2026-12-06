# -*- coding: utf-8 -*-
"""SY02-96 施工脚本：拼 源码/main.tex（ctex 中文化 + 中文前置页）。

底本无 LaTeX 电子源，chunks/ch01–ch08.tex 为按 PDF 逐页重建的译稿；
本脚本只负责把 前导区 + 中文前置页 + 8 个 chunk + refs.tex 拼成可编译的 main.tex。

用法：
  python tools_build_main.py            # 拼 main.tex
"""
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "源码")
CHUNKS = ["ch%02d" % i for i in range(1, 9)]

PREAMBLE = r"""\documentclass[11pt]{amsart}

\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{amsthm}
\usepackage{mathtools}
\usepackage{array}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning,calc}
\usepackage{url}
\usepackage{xcolor}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\renewcommand{\proofname}{证明}
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}

\makeatletter
\AtBeginDocument{%
  \renewcommand{\uppercasenonmath}[1]{}%
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{摘要}%
  \renewcommand{\refname}{参考文献}%
  \def\@setdate{日期：\@date。}%
}
\makeatother

% ---- 定理环境：与原文编号一致，全部共用节内计数器 ----
\theoremstyle{plain}
\newtheorem{thm}{定理}[section]
\newtheorem{prop}[thm]{命题}
\newtheorem{lem}[thm]{引理}
\newtheorem{cor}[thm]{推论}
\newtheorem{conj}[thm]{猜想}
\newtheorem{question}[thm]{问题}
\theoremstyle{definition}
\newtheorem{defn}[thm]{定义}
\theoremstyle{remark}
\newtheorem{rem}[thm]{注}

% ---- 记号 ----
\newcommand{\Z}{\mathbb{Z}}
\newcommand{\Q}{\mathbb{Q}}
\newcommand{\R}{\mathbb{R}}
\newcommand{\C}{\mathbb{C}}
\newcommand{\F}{\mathbb{F}}
\newcommand{\N}{\mathbb{N}}
\newcommand{\PP}{\mathbb{P}}
\newcommand{\Aff}{\mathbb{A}}
\newcommand{\Gm}{\mathbb{G}_m}
\newcommand{\Ga}{\mathbb{G}_a}
\newcommand{\cO}{\mathcal{O}}
\newcommand{\cE}{\mathcal{E}}
\newcommand{\cF}{\mathcal{F}}
\newcommand{\cA}{\mathcal{A}}
\newcommand{\cB}{\mathcal{B}}
\newcommand{\cC}{\mathcal{C}}
\newcommand{\cD}{\mathcal{D}}
\newcommand{\cG}{\mathcal{G}}
\newcommand{\cL}{\mathcal{L}}
\newcommand{\cM}{\mathcal{M}}
\newcommand{\cT}{\mathcal{T}}
\newcommand{\cX}{\mathcal{X}}
\newcommand{\Spec}{\operatorname{Spec}}
\newcommand{\Spa}{\operatorname{Spa}}
\newcommand{\Proj}{\operatorname{Proj}}
\newcommand{\Frac}{\operatorname{Frac}}
\newcommand{\Bun}{\operatorname{Bun}}
\newcommand{\Rep}{\operatorname{Rep}}
\newcommand{\Gal}{\operatorname{Gal}}
\newcommand{\Pic}{\operatorname{Pic}}
\newcommand{\Br}{\operatorname{Br}}
\newcommand{\End}{\operatorname{End}}
\newcommand{\GL}{\operatorname{GL}}
\newcommand{\PGL}{\operatorname{PGL}}
\newcommand{\Ext}{\operatorname{Ext}}
\newcommand{\cEnd}{\mathcal{E}nd}
\newcommand{\Isom}{\operatorname{Isom}}
\newcommand{\Hom}{\operatorname{Hom}}
\newcommand{\ord}{\operatorname{ord}}
\newcommand{\Fil}{\operatorname{Fil}}
\newcommand{\tr}{\operatorname{tr}}
\newcommand{\Div}{\operatorname{div}}
\newcommand{\Perv}{\operatorname{Perv}}
\newcommand{\Res}{\operatorname{Res}}
\newcommand{\RHom}{\mathrm{R}\mathcal{H}om}
\newcommand{\RGamma}{\mathrm{R}\Gamma}
\newcommand{\et}{\text{\'et}}
\newcommand{\geo}{\text{géo}}
\newcommand{\der}{\mathrm{der}}
\newcommand{\ab}{\mathrm{ab}}
\newcommand{\cl}{\mathrm{cl}}
\newcommand{\alg}{\mathrm{alg}}
\newcommand{\can}{\mathrm{can}}
\newcommand{\cris}{\mathrm{cris}}
\newcommand{\dR}{\mathrm{dR}}
\newcommand{\Bcris}{B_{\cris}}
\newcommand{\BdR}{B_{\dR}}
\newcommand{\Be}{B_e}
\newcommand{\ol}[1]{\overline{#1}}
\newcommand{\wh}[1]{\widehat{#1}}
\newcommand{\wt}[1]{\widetilde{#1}}
\newcommand{\isoto}{\xrightarrow{\ \sim\ }}

\begin{document}

\frenchspacing

\title{从局部类域论到曲线，反之亦然}

\author{Laurent Fargues}
\thanks{作者受 ANR-14-CE25「PerCoLaTor」项目资助}

\address{CNRS, Institut de Math\'ematiques de Jussieu, 4 place Jussieu 75252 Paris}
\email{laurent.fargues@imj-prg.fr}

\date{2017 年 2 月 3 日}

\begin{abstract}
我们首先回顾与 J.-M.~Fontaine 关于 $p$-进 Hodge 理论中基本曲线的合作工作。
然后解释我们在 \cite{r4} 中得到的、关于该曲线上 $G$-丛的分类及其与局部类域论之联系的结果。
最后提出一些将把这些结果推广出去的猜想。
\end{abstract}

\maketitle

\setcounter{tocdepth}{1}
\tableofcontents

"""


def do_build():
    body = "\n".join("\\input{chunks/%s}" % c for c in CHUNKS)
    doc = PREAMBLE + body + "\n\n\\input{refs}\n\n\\end{document}\n"
    path = os.path.join(OUT, "main.tex")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
    print("[build] 源码/main.tex", len(doc), "chars")


if __name__ == "__main__":
    do_build()
