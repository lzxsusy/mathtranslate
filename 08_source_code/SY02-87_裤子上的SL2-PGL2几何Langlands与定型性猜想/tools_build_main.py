# -*- coding: utf-8 -*-
"""Build the two main.tex wrappers (Part I: Nadler-Yun, Part II: Faergeman-Raskin)."""
import os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
OVR = ''
SRC = os.path.join(ROOT, 'source')

ny = open(os.path.join(SRC, 'ny_main.tex'), encoding='utf-8', errors='replace').read().split('\n')
fr = open(os.path.join(SRC, 'fr_src', 'fr.tex'), encoding='utf-8', errors='replace').read().split('\n')

# ---------------- NY preamble: lines 2..539 (1-based), skip title block (starts 540)
ny_pre = '\n'.join(ny[1:539])
# theorem names -> Chinese
pairs = [
    (r'\newtheorem{theorem}[subsubsection]{Theorem}', r'\newtheorem{theorem}[subsubsection]{定理}'),
    (r'\newtheorem{lemma}[subsubsection]{Lemma}', r'\newtheorem{lemma}[subsubsection]{引理}'),
    (r'\newtheorem{prop}[subsubsection]{Proposition}', r'\newtheorem{prop}[subsubsection]{命题}'),
    (r'\newtheorem{cor}[subsubsection]{Corollary}', r'\newtheorem{cor}[subsubsection]{推论}'),
    (r'\newtheorem{conj}[subsubsection]{Conjecture}', r'\newtheorem{conj}[subsubsection]{猜想}'),
    (r'\newtheorem*{claim}{Claim}', r'\newtheorem*{claim}{断言}'),
    (r'\newtheorem{fact}[subsubsection]{Fact}', r'\newtheorem{fact}[subsubsection]{事实}'),
    (r'\newtheorem{ansatz}[subsubsection]{Ansatz}', r'\newtheorem{ansatz}[subsubsection]{拟设}'),
    (r'\newtheorem{defn}[subsubsection]{Definition}', r'\newtheorem{defn}[subsubsection]{定义}'),
    (r'\newtheorem{cons}[subsubsection]{Construction}', r'\newtheorem{cons}[subsubsection]{构造}'),
    (r'\newtheorem{remark}[subsubsection]{Remark}', r'\newtheorem{remark}[subsubsection]{注}'),
    (r'\newtheorem{exam}[subsubsection]{Example}', r'\newtheorem{exam}[subsubsection]{例}'),
    (r'\newtheorem{ques}[subsubsection]{Question}', r'\newtheorem{ques}[subsubsection]{问题}'),
    (r'\newtheorem{ex}[subsubsection]{Example}', r'\newtheorem{ex}[subsubsection]{例}'),
]
for a, b in pairs:
    assert a in ny_pre, a
    ny_pre = ny_pre.replace(a, b)
ny_pre = ny_pre.replace('\\textup{', '\\mathrm{')

NY_MAIN = r'''\documentclass[10pt]{amsart}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
__NY_PRE__
\usepackage{xcolor}
\renewcommand{\refname}{参考文献}
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}
__OVR__
\title{裤子上 $\mathrm{SL}(2)$、$\mathrm{PGL}(2)$ 的几何 Langlands 对应}
\author{David Nadler \quad Zhiwei Yun}
\address{加州大学伯克利分校数学系；耶鲁大学数学系}
\date{2017 年 8 月（arXiv:1610.08398v2）\\[2pt]
中译注本：数译 $\cdot$ DeepSeek 生成（deepseek-flash，2026）}
\subjclass[2010]{14D24, 22E57}
\setlength{\emergencystretch}{3em}\tolerance=5000
\makeatletter
\def\@setdate{日期：\@date。}
\makeatother
\begin{document}
\renewcommand{\uppercasenonmath}[1]{}
\renewcommand{\contentsname}{目录}
\renewcommand{\abstractname}{摘要}
\renewcommand{\refname}{参考文献}
\begin{abstract}
我们在射影直线上、三个驯顺分歧点（裤子曲面）的情形下，证明了紧支撑 Whittaker 层一侧的
几何 Langlands 对应：谱侧的凝聚层范畴与自守侧的构造性层范畴等价，并与 Hecke 修正、抛物诱导、
Atkin--Lehner 对称及新形式相容；随后给出单幂幺单值版本。本文是 Nadler--Yun 原文的中文译注本。
\end{abstract}
\maketitle
\tableofcontents
__BODY__
\input{refs_ny}
\end{document}
'''

body = '\n'.join('\\input{chunks/%s}' % c for c in
                 ['ch%02d' % i for i in range(1, 15)])
open(os.path.join(ROOT, '源码', 'main_ny.tex'), 'w', encoding='utf-8').write(
    NY_MAIN.replace('__NY_PRE__', ny_pre).replace('__BODY__', body).replace('__OVR__', OVR))

# ---------------- FR preamble: lines 1..436
fr_pre = '\n'.join(fr[1:429])
fr_pairs = [
    (r'\newtheorem{thm}{Theorem}[subsubsection]', r'\newtheorem{thm}{定理}[subsubsection]'),
    (r'\newtheorem*{thm*}{Theorem}', r'\newtheorem*{thm*}{定理}'),
    (r'\newtheorem*{mainthm}{Main Theorem}', r'\newtheorem*{mainthm}{主定理}'),
    (r'\newtheorem{cor}[thm]{Corollary}', r'\newtheorem{cor}[thm]{推论}'),
    (r'\newtheorem*{cor*}{Corollary}', r'\newtheorem*{cor*}{推论}'),
    (r'\newtheorem{lem}[thm]{Lemma}', r'\newtheorem{lem}[thm]{引理}'),
    (r'\newtheorem{sublem}[thm]{Sublemma}', r'\newtheorem{sublem}[thm]{次引理}'),
    (r'\newtheorem{prop}[thm]{Proposition}', r'\newtheorem{prop}[thm]{命题}'),
    (r'\newtheorem{prop-const}[thm]{Proposition-Construction}', r'\newtheorem{prop-const}[thm]{命题--构造}'),
    (r'\newtheorem{exer}[thm]{Exercise}', r'\newtheorem{exer}[thm]{习题}'),
    (r'\newtheorem{conjecture}{Conjecture}[subsection]', r'\newtheorem{conjecture}{猜想}[subsection]'),
    (r'\newtheorem*{conjecture*}{Conjecture}', r'\newtheorem*{conjecture*}{猜想}'),
    (r'\newtheorem*{mainconjecture}{Main Conjecture}', r'\newtheorem*{mainconjecture}{主猜想}'),
    (r'\newtheorem*{princ*}{Principle}', r'\newtheorem*{princ*}{原则}'),
    (r'\newtheorem{rem}[thm]{Remark}', r'\newtheorem{rem}[thm]{注}'),
    (r'\newtheorem{example}[thm]{Example}', r'\newtheorem{example}[thm]{例}'),
]
for a, b in fr_pairs:
    if a in fr_pre:
        fr_pre = fr_pre.replace(a, b)

FR_CHECK = ''
FR_MAIN = r'''\documentclass[reqno,11pt]{amsart}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
__FR_PRE__
\usepackage{xcolor}
\renewcommand{\refname}{参考文献}
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}
__OVR__
\title{Arinkin--Gaitsgory 定型性猜想}
\author{Joakim F\ae rgeman \quad Sam Raskin}
\address{得克萨斯大学奥斯汀分校数学系}
\date{2021 年 8 月（arXiv:2108.02719v1）\\[2pt]
中译注本：数译 $\cdot$ DeepSeek 生成（deepseek-flash，2026）}
\setlength{\emergencystretch}{3em}\tolerance=5000
\makeatletter
\def\@setdate{日期：\@date。}
\makeatother
\begin{document}
\frenchspacing
\renewcommand{\uppercasenonmath}[1]{}
\renewcommand{\contentsname}{目录}
\renewcommand{\abstractname}{摘要}
\renewcommand{\refname}{参考文献}

\begin{abstract}
Arinkin 与 Gaitsgory 在 $\Bun_G$ 上定义了一类\emph{定型}（tempered）$D$-模范畴，猜想它与
对偶群的局部系统模空间 $\LocSys$ 上的拟凝聚（而非 ind-凝聚！）层范畴等价。然而他们的定义依赖于曲线上一个辅助点的选取；
他们猜想该定义与这一选取无关。Beraldo 曾给出该猜想的一个证明纲要，但依赖于目前尚不可用的技术。
本文给出 Arinkin--Gaitsgory 猜想的简短、无条件证明。
\end{abstract}
\maketitle
\tableofcontents
__BODY__
\input{refs_fr}
\end{document}
'''
fr_body = '\n'.join('\\input{chunks/%s}' % c for c in ['fr01', 'fr02', 'fr03'])
open(os.path.join(ROOT, '源码', 'main_fr.tex'), 'w', encoding='utf-8').write(
    FR_MAIN.replace('__FR_PRE__', fr_pre).replace('__BODY__', fr_body).replace('__OVR__', OVR).replace('\\begin{document}', FR_CHECK + '\\begin{document}'))
print('written main_ny.tex, main_fr.tex')
