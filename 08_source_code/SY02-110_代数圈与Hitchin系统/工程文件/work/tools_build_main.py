# -*- coding: utf-8 -*-
"""拼装 源码/main.tex：中文版式前导区 + 本书自带的记号宏（从 arXiv 源抽取）+ 十个块 + 参考文献。

记号宏原样抽取，保证与底本一致（数学零改动）；只把定理环境名、版式设置、日期与题名改成中文。
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "arxiv_src", "Motive_Hitchin.tex")
TEXDIR = os.path.join(ROOT, "源码")
os.makedirs(TEXDIR, exist_ok=True)

raw = open(SRC, encoding="utf-8").read().split("\n")

# ---- 抽取底本的记号宏（\newcommand{\BA} ... 到 \addtolength{\hoffset} 之前）----
try:
    i0 = next(i for i, l in enumerate(raw) if l.startswith(r"\newcommand{\BA}"))
    i1 = next(i for i, l in enumerate(raw) if l.startswith(r"\addtolength{\hoffset}"))
except StopIteration:
    sys.exit("找不到宏区标记")
MACROS = "\n".join(raw[i0:i1]).rstrip()
if "DeclareFontFamily" not in MACROS or "newcommand{\\git}" not in MACROS:
    sys.exit("宏区抽取不完整")

PREAMBLE = r"""\documentclass[11pt]{amsart}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath, amsthm, amssymb, amsfonts}
\usepackage[normalem]{ulem}
\usepackage{mathrsfs}
\usepackage{verbatim}
\usepackage{longtable}
\usepackage{mathtools}
\DeclarePairedDelimiter\ceil{\lceil}{\rceil}
\DeclarePairedDelimiter\floor{\lfloor}{\rfloor}
\usepackage{tikz}
\usetikzlibrary{decorations.pathmorphing}
\tikzset{snake it/.style={decorate, decoration=snake}}
\usepackage{caption}
\usepackage{tikz-cd}
\usetikzlibrary{arrows}
\usepackage{xcolor}
\usepackage{url}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black}

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\allowdisplaybreaks[1]

% ---- 定理类环境：名字中文化，编号沿用底本的 [section] 方案 ----
\theoremstyle{plain}
\newtheorem{thm}{定理}[section]
\newtheorem{cor}[thm]{推论}
\newtheorem{lem}[thm]{引理}
\newtheorem{prop}[thm]{命题}
\newtheorem{conj}[thm]{猜想}
\newtheorem{question}[thm]{问题}
\newtheorem{speculation}[thm]{猜测}
\theoremstyle{definition}
\newtheorem{defn}[thm]{定义}
\newtheorem{example}[thm]{例}
\theoremstyle{remark}
\newtheorem{rmk}[thm]{注}

\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}

"""

TAIL = r"""
\linespread{1.15}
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

\begin{document}
\title[代数圈与 Hitchin 系统]{代数圈与 Hitchin 系统}

\date{\today}

\author[D. Maulik]{Davesh Maulik}
\address{麻省理工学院（Massachusetts Institute of Technology）}
\email{maulik@mit.edu}

\author[J. Shen]{Junliang Shen}
\address{耶鲁大学（Yale University）}
\email{junliang.shen@yale.edu}

\author[Q. Yin]{Qizheng Yin}
\address{北京大学（Peking University）}
\email{qizheng@math.pku.edu.cn}

\begin{abstract}
本文研究 $\mathrm{GL}_n$ 的 Hitchin 系统的动机层面。我们的结果包括如下几条。
(a) 对 Hitchin 系统证明了 Corti--Hanamura 的动机分解猜想；特别地，与 Hitchin 系统相伴的分解定理由代数圈诱导。由此得到 Hitchin 系统的动机 perverse 滤过的一个无条件构造，它提升上同调的（亦即层论的）perverse 滤过。
(b) 我们证明相对 hard Lefschetz 对称的逆由相对代数对应诱导，从而对 Hitchin 系统证实了相对 Lefschetz 标准猜想。
(c) 关于动机 perverse 滤过，我们给出万有丛的归一化 Chern 类的一个强 perversity 界；它特化到 Maulik--Shen 先前得到的层论结果。
(d) 我们证明与 Hitchin 系统相伴的相对 Chow 动机的 $\chi$-无关性结果。

我们的方法结合了如下三件工具：与整的局部平面曲线相伴的紧化 Jacobi 纤维化的 Fourier 变换、邻近圈与消失圈技术，以及抛物 Hitchin 模空间的 Springer 理论解释。
\end{abstract}

\par\bigskip
\noindent{\scshape 摘要（法文原文）.}\quad
L'objectif de cet article est d'\'etudier des aspects motiviques du syst\`eme de Hitchin pour $\mathrm{GL}_n$. Nos r\'esultats incluent les suivants. (a) Nous prouvons la conjecture de d\'ecomposition motivique de Corti--Hanamura pour le syst\`eme de Hitchin ; en particulier, le th\'eor\`eme de d\'ecomposition associ\'e au syst\`eme de Hitchin est induit par des cycles alg\'ebriques. Cela fournit une construction inconditionnelle de la filtration perverse motivique pour le syst\`eme de Hitchin, qui rel\`eve la filtration perverse cohomologique/faisceautique. (b) Nous prouvons que l'inverse de la sym\'etrie de Lefschetz difficile relative est induit par une correspondance alg\'ebrique relative, ce qui confirme la conjecture standard de Lefschetz relative pour le syst\`eme de Hitchin. (c) Nous montrons une borne de perversit\'e forte pour les classes de Chern normalis\'ees d'un fibr\'e universel par rapport \`a la filtration perverse motivique ; cela se restreint au r\'esultat faisceautique obtenu pr\'ec\'edemment par Maulik--Shen. (d) Nous prouvons un r\'esultat de $\chi$-ind\'ependance pour les motifs de Chow relatifs associ\'es aux syst\`emes de Hitchin.

Nos m\'ethodes combinent les transform\'ees de Fourier pour les fibrations jacobiennes compactifi\'ees associ\'ees aux courbes int\'egrales localement planes, des techniques de cycles proches et \'evanescents, et une interpr\'etation en termes de la th\'eorie de Springer des espaces de modules de Hitchin paraboliques.

\maketitle

\setcounter{tocdepth}{1}

\tableofcontents
\setcounter{section}{-1}

"""


def main():
    parts = [PREAMBLE, "% ===== 以下记号宏与底本完全一致（自 arXiv 源原样抽取）=====\n",
             MACROS + "\n", TAIL]
    for k in range(1, 11):
        parts.append("\\input{chunks/ch%02d}\n" % k)
    parts.append("\\input{refs}\n\\end{document}\n")
    out = "".join(parts)
    open(os.path.join(TEXDIR, "main.tex"), "w", encoding="utf-8").write(out)
    print("wrote", os.path.join(TEXDIR, "main.tex"), len(out), "chars")


if __name__ == "__main__":
    main()
