# -*- coding: utf-8 -*-
"""拼装 源码/main.tex：中文版式前导区 + 七个译块 + 参考文献。

底本为 1994 年 hep-th 单栏旧式 LaTeX（8 页）；中文可读版改用 article + ctex(Fandol)、A4、11pt。
题名、作者/单位、摘要、关键词由本脚本写入 main.tex（不占 chunk）。
节号沿用底本的阿拉伯数字 1–4；公式 (1.1)–(1.5)、(2.6)、(3.7) 与底本同号
（底本旧计数器不在节间归零；译块在各节标题后以 \\setcounter{equation} 复原）。
参考文献由 tools_make_refs.py 另行生成。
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

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\allowdisplaybreaks[1]
\linespread{1.15}

% 公式号与底本旧式 article 相同：节号.累计公式号（不在节间归零）
\renewcommand{\theequation}{\arabic{section}.\arabic{equation}}

% 译注：蓝色脚注；\ifhmode\nobreak\fi 防标号单独成行
\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}

% ---- 底本自定义记号：语义逐字取自 arxiv_src/hep-th9401021.tex 第 28--60 行 ----
\newcommand{\curve}{\Sigma_{\tau}}
\newcommand{\intc}{\int_{\Sigma_{\tau}}}
\newcommand{\elg}{{\hat {\sf g}}^{\Sigma_{\tau}}}
\newcommand{\eld}{({\hat {\sf g}}^{\Sigma_{\tau}})^{*}}
\newcommand{\ppz}{\phi (z, {\bar z})}
\newcommand{\aaz}{{\bar A} (z, {\bar z})}
\newcommand{\ggz}{g (z, {\bar z}) }
\newcommand{\slnc}{{\it sl}_{N} ({\bf C})}
\newcommand{\SLnc}{{\it SL}_{N} ({\bf C})}
\newcommand{\sun}{{\it su}_{N}}
\newcommand{\haha}{\theta_{11}}
\renewcommand{\lll}{\lambda}

\renewcommand{\refname}{参考文献}
"""

TAIL = r"""
\begin{document}

\title{从二维流代数到椭圆 Calogero--Moser 系统}

\author{Alexander Gorsky\quad and\quad Nikita Nekrasov\\[4pt]
\small Institute of Theoretical and Experimental Physics\\
\small 117259, B. Cheremushkinskaya, Moscow, Russia\\
\small ITEP-NG1/94,\quad hepth/9401ddd\\
\small email: gorsky@vxitep.itep.msk.su\quad nikita@vxitep.itep.msk.su}

\date{}

\maketitle

\begin{abstract}
\noindent 我们证明：椭圆 Calogero--Moser 系统及其由 Krichever 发现的 Lax 算子，可以从 $\slnc$ 流代数的中心扩张所对应的余切丛上的可积哈密顿系统出发，通过哈密顿约化得到。
\end{abstract}

\noindent\textbf{译者拟关键词：}二维流代数；中心扩张；哈密顿约化；椭圆 Calogero--Moser 系统；Lax 算子；Krichever。

\noindent{\small 原题：\emph{Elliptic Calogero-Moser System From Two Dimensional Current Algebra}；arXiv:hep-th/9401021v1 [hep-th]，1994 年 1 月 6 日；底本 PDF 的 $\backslash$today 排印为 2018 年 9 月 24 日。}

\bigskip

"""


def main():
    parts = [PREAMBLE, TAIL]
    for k in range(1, 8):
        parts.append("\\input{chunks/ch%02d}\n" % k)
    parts.append("\\input{refs}\n\\end{document}\n")
    out = "".join(parts)
    io.open(os.path.join(TEXDIR, "main.tex"), "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", os.path.join(TEXDIR, "main.tex"), len(out), "chars")


if __name__ == "__main__":
    main()
