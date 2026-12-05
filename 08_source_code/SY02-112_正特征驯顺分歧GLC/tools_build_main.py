# -*- coding: utf-8 -*-
"""SY02-112 施工脚本：拼 源码/main.tex。

底本有原生 LaTeX 源 source/main_orig.tex，故前导区直接取原文第 1–67 行，
只做四类改动：
  1. 注入 ctex（Fandol）、中文定理名、排版参数、\\zhnote；
  2. 标题/作者/单位/致谢中文化；
  3. 定理环境显示名中文化（环境名与编号一律不变）；
  4. \\AtBeginDocument 内处理 \\uppercasenonmath / \\contentsname / \\abstractname /
     \\refname / \\@setdate。

用法：python tools_build_main.py
"""
import io
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source", "main_orig.tex")
OUT = os.path.join(ROOT, "源码", "main.tex")
CHUNKS = [c for c in ["ch%02d" % i for i in range(1, 11)]
           if os.path.exists(os.path.join(ROOT, "源码", "chunks", c + ".tex"))]

CTEX_BLOCK = r"""\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage{hyperref}"""

TITLE_BLOCK = r"""\title[正特征驯顺分歧的几何朗兰兹对应]{正特征驯顺分歧的几何朗兰兹对应}
\author{Shiyu Shen}
\address{\normalfont 奥地利科学技术研究所（Institute of Science and Technology Austria）\\Klosterneuburg 3400，奥地利}
\email{shiyu.shen@ist.ac.at}
\thanks{Shiyu Shen 受美国国家科学基金 DMS-1502125 与欧盟「地平线 2020」研究与创新计划
Marie Skłodowska-Curie 资助协议 No.\ 101034413 资助。}"""

TAIL = r"""\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\renewcommand{\proofname}{证明}
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}

\makeatletter
\AtBeginDocument{%
  \renewcommand{\uppercasenonmath}[1]{}%
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{\normalfont 摘要}%
  \def\section{\@startsection{section}{1}\z@{.7\linespacing\@plus\linespacing}{.5\linespacing}{\normalfont\bfseries\centering}}%
  \renewcommand{\refname}{参考文献}%
  \def\@setdate{日期：\@date。}%
}
\makeatother

\date{2026 年 12 月}"""

# 原文定理环境显示名 → 中文（环境名、计数器、共享关系一律不动）
THM_NAMES = [
    (r"\newtheorem{theorem}{Theorem}[section]", r"\newtheorem{theorem}{定理}[section]"),
    (r"\newtheorem{examples}[theorem]{Examples}", r"\newtheorem{examples}[theorem]{例}"),
    (r"\newtheorem{lemma}[theorem]{Lemma}", r"\newtheorem{lemma}[theorem]{引理}"),
    (r"\newtheorem{case}{Case}", r"\newtheorem{case}{情形}"),
    (r"\newtheorem{question}[theorem]{Question}", r"\newtheorem{question}[theorem]{问题}"),
    (r"\newtheorem{idea}[theorem]{Idea}", r"\newtheorem{idea}[theorem]{想法}"),
    (r"\newtheorem{computation}[theorem]{Computation}", r"\newtheorem{computation}[theorem]{计算}"),
    (r"\newtheorem{prop}[theorem]{Proposition}", r"\newtheorem{prop}[theorem]{命题}"),
    (r"\newtheorem{corollary}[theorem]{Corollary}", r"\newtheorem{corollary}[theorem]{推论}"),
    (r"\newtheorem{definition}[theorem]{Definition}", r"\newtheorem{definition}[theorem]{定义}"),
    (r"\newtheorem{remark}[theorem]{Remark}", r"\newtheorem{remark}[theorem]{注}"),
]


def patch(pre):
    # 1) ctex 放进 hyperref 之前
    old = "\\usepackage{hyperref}"
    assert pre.count(old) == 1
    pre = pre.replace(old, CTEX_BLOCK)

    # 2) 标题块：原文 \title ... \thanks{...} 整段替换
    start = pre.index("\\title[Tamely ramified")
    end = pre.index("\\numberwithin{equation}{section}")
    pre = pre[:start] + TITLE_BLOCK + "\n\n\n" + pre[end:]

    # 2.5) parcolumns 全文未使用且 MiKTeX 无此包，去掉
    pre = pre.replace("\\usepackage{parcolumns}\n", "")

    # 3) 定理名
    for a, b in THM_NAMES:
        assert pre.count(a) == 1, a
        pre = pre.replace(a, b)
    return pre


def main():
    text = io.open(SRC, encoding="utf-8").read()
    lines = text.split("\n")
    pre = patch("\n".join(lines[:67]).rstrip())
    assert pre.count("\\begin{document}") == 0
    doc = [pre, "", TAIL, "", "\\begin{document}", "", "\\maketitle", ""]
    doc += ["\\input{chunks/%s}" % c for c in CHUNKS]
    doc += ["", "\\input{chunks/refs}", "", "\\end{document}", ""]
    out = "\n".join(doc)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print("[build] %s  %d chars, %d lines" % (OUT, len(out), out.count("\n") + 1))


if __name__ == "__main__":
    main()
