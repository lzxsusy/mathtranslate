# -*- coding: utf-8 -*-
"""SY02-108 施工脚本：切块 + 拼稿 + 出厂统计（重写版，2026-12-05 灾后重建）"""
import os
import re
import shutil
import subprocess
import sys
import hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source")
TEXNAME = "HitchinFinal.tex"
BBLNAME = "HitchinFinal.bbl"
PRE_END = 77                       # 第 78 行是 \begin{document}
CHUNK_RANGES = [("c01", 118, 297), ("c02", 299, 571), ("c03", 573, 990)]
OUT = os.path.join(ROOT, "源码")
OSRC = os.path.join(OUT, "源文")
OCH = os.path.join(OUT, "chunks")

CTEX = r"""% ===== 数译工程统一注入（ctex 中文化 + 版式修补）=====
\usepackage{xcolor}
\usepackage[UTF8,fontset=windows,scheme=chinese]{ctex}
\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\renewcommand{\uppercasenonmath}[1]{}
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}
\providecommand{\newblock}{\hskip 1em\relax}
\makeatletter
\AtBeginDocument{%
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{摘要}%
  \renewcommand{\refname}{参考文献}%
  \def\@setdate{日期：\@date。}%
}
\makeatother
"""

FRONT = r"""\begin{document}
\frenchspacing
\def\Bbb{\mathbb}
\title{镜像对称、Hitchin 方程与 Langlands 对偶}
\author{Edward Witten}
\address{School of Natural Sciences, Institute for Advanced Study, Princeton NJ 08540}
\email{dgaiotto@gmail.com, witten@ias.edu}
\thanks{部分受 NSF 基金 Phy-0503584 资助。}
\date{2007 年 2 月（arXiv:0802.0999v1）}
\begin{abstract}
几何 Langlands 对偶可以从镜像对称的若干陈述来理解，而这些陈述可以纯粹拓扑地对一个定向二维流形 $C$ 陈述。但若不选取 $C$ 上的复结构并使用 Hitchin 方程，要理解这些陈述就极其困难。我们概述两种情形下的基本陈述：$C$ 为无边紧定向二维流形的「非分歧」情形，以及允许有穿刺点的「分歧」情形。我们还给出若干线索，说明为什么更精确的描述需要以四维规范场论为起点。
\end{abstract}
\maketitle
\setcounter{tocdepth}{1}
\tableofcontents
\input{chunks/c01}
\input{chunks/c02}
\input{chunks/c03}
\input{refs}
\end{document}
"""


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def split():
    lines = read_lines(os.path.join(SRC, TEXNAME))
    print("orig lines:", len(lines))
    for d in (OSRC, OCH):
        os.makedirs(d, exist_ok=True)
    bbl = os.path.join(SRC, BBLNAME)
    if os.path.exists(bbl):
        with open(bbl, encoding="utf-8") as f:
            txt = f.read()
        with open(os.path.join(OUT, "refs.tex"), "w", encoding="utf-8", newline="\n") as f:
            f.write(txt)
        print("refs.tex", len(txt.encode("utf-8")), "bytes")
    for cid, a, b in CHUNK_RANGES:
        seg = lines[a - 1:b]
        while seg and not seg[0].strip():
            seg.pop(0)
        while seg and not seg[-1].strip():
            seg.pop()
        body = "\n".join(seg) + "\n"
        for d in (OSRC, OCH):
            p = os.path.join(d, cid + ".tex")
            if d is OCH and os.path.exists(p) and os.path.getsize(p) > 0:
                print("skip existing", p)
                continue
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write(body)
            print("wrote", p, len(body.encode("utf-8")), "bytes", len(seg), "lines")


def build():
    lines = read_lines(os.path.join(SRC, TEXNAME))
    pre = "\n".join(lines[:PRE_END]) + "\n"
    parts = [pre, CTEX, FRONT]
    main = "\n".join(parts)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, "main.tex")
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(main)
    print("wrote", p, len(main.encode("utf-8")), "bytes")


if __name__ == "__main__":
    if "--split" in sys.argv:
        split()
    else:
        build()
