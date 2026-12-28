# -*- coding: utf-8 -*-
r"""SY22-13：拼装 源码/main.tex = 本脚本前导区 + frontmatter.tex + chunks.json 各块 + refs.tex。

底本：Pavel I. Etingof, Quantum integrable systems and representations of Lie algebras,
arXiv:hep-th/9311132v1，1993-11-22，17 页（旧式 amsppt / amstex 2.1，无 \section 命令）。
版式：article + ctex Fandol 11pt A4 单栏，2.3cm 边距，1.15 行距。
编号：定理类共用按节自动编号的计数器，复现底本 1.1, 1.2, 2.1–2.5, 3.1, 4.1–4.4, 5.1–5.4；
      公式用 \tag 照底本 (1)–(3), (1.1)–(5.11) 逐号照排（75 个）。
自定义宏照 arxiv_src/9311132.tex 第 12–34 行的 \def 同义改写；数学记号本身不改。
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
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black,pdftitle={量子可积系统与李代数表示},pdfauthor={Pavel I. Etingof}}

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

% 定理类环境：按节共用编号计数器，复现底本 Proposition 1.1 / Theorem 1.2 / Lemma 2.3 ...
\theoremstyle{plain}
\newtheorem{proposition}{命题}[section]
\newtheorem{theorem}[proposition]{定理}
\newtheorem{lemma}[proposition]{引理}
\newtheorem{corollary}[proposition]{推论}
\theoremstyle{definition}
\newtheorem*{definition}{定义}
\theoremstyle{remark}
\newtheorem*{remark}{注}
\renewcommand{\proofname}{证明}

% ---- 底本自定义记号：语义照 arxiv_src/9311132.tex 第 12--34 行 \def，换成等义 LaTeX ----
\newcommand{\C}{\mathbb{C}}
\newcommand{\Z}{\mathbb{Z}}
\newcommand{\Ml}{M_{\lambda}}
\renewcommand{\d}{\partial}
\newcommand{\g}{\mathfrak g_0}
\newcommand{\Uloc}{U(\g)_{\text{reg}}}
\newcommand{\hatglN}{\mathfrak g_0}
\newcommand{\glN}{\mathfrak{gl}_N}
\newcommand{\vlk}{v_{\lambda,k}}
\renewcommand{\l}{\lambda}
\newcommand{\Mlk}{M_{\lambda,k}}
\newcommand{\Vm}{V_{\mu}}
\newcommand{\pslk}{\psi_{\lambda,k}}
\newcommand{\bz}{\bold z}
\newcommand{\ord}{\operatorname{ord}}
\newcommand{\sdeg}{\operatorname{sdeg}}
\newcommand{\Ucr}{U_{\text{crit}}}
\newcommand{\hatslN}{\widehat{\mathfrak{sl}_N}}
\newcommand{\SLN}{\mathfrak{sl}_N}
\newcommand{\Fn}{F_{-\rho,k}}
\newcommand{\bk}{\bold k}
\newcommand{\bx}{\bold x}
\newcommand{\Cal}{\mathcal}
\renewcommand{\bold}[1]{\mathbf{#1}}
\providecommand{\frak}[1]{\mathfrak{#1}}
% 旧式 amstex 在数学模式使用 \i（点无 i）；LaTeX 的 \i 是文本命令。仅作显示层兼容，不改数学。
\renewcommand{\i}{\imath}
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
