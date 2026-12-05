# -*- coding: utf-8 -*-
"""SY02-111 施工脚本 C：拼 源码/main.tex。

结构：preamble.tex（底本前导区 + 中文化注入）+ 中文前置页（题名/献词/摘要/目录/题词）
      + chunks/ch01..ch07 + refs.tex（参考文献逐字录用）。
用法：python tools_build_main.py
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "源码")
CHUNKS = ["ch%02d" % i for i in range(1, 8)]

FRONT = r"""\begin{document}

\title{复现与反常层}
\author{Mikhail Kapranov, Yan Soibelman}
\date{2025 年 12 月 30 日}

\maketitle

{\em 献给我们的朋友 Maxim Kontsevich，贺其六十寿辰}

\vskip 1cm

\begin{abstract}
我们提出一种关于复现理论的视角，其出发点是研究复直线上的反常层，它们带有关于加性卷积的代数结构。
特别地，我们把 J. \'Ecalle 最初引进的\emph{外星导数}（alien derivative）概念提升到反常层的框架中，
并研究它在层论卷积下的行为。完备的复现理论需要一种（尚待发展的）反常层概念的推广，
允许无穷、甚至稠密的奇点集。我们讨论定义这类对象的若干可能途径，以及它们的一些可能例子，
这些例子来自上同调 Hall 代数、墙穿越结构与 Chern--Simons 理论。
\end{abstract}

\addtocounter{section}{-1}

\tableofcontents

\epigraph{Le sommeil est plein de miracles!
\\
Par un caprice singulier,
\\
J'avais banni de ces spectacles
\\
Le v\'eg\'etal irr\'egulier.}
{Ch. Baudelaire, {\em R\^eve parisien}}

\vskip .3cm

{\small\noindent 睡眠充满了奇迹！\\
出于一种古怪的任性，\\
我早已把这些景象中\\
不规则的草木驱逐干净。\hfill —— 波德莱尔《巴黎的梦》}

"""


def do_build():
    body = "\n".join("\\input{chunks/%s}" % c for c in CHUNKS)
    doc = ("\\input{preamble}\n\n" + FRONT + body
           + "\n\n\\input{refs}\n\n\\end{document}\n")
    path = os.path.join(OUT, "main.tex")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(doc)
    print("[build] 源码/main.tex", len(doc), "chars")


if __name__ == "__main__":
    do_build()
