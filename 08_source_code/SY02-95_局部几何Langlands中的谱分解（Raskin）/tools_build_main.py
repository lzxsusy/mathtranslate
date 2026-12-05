# -*- coding: utf-8 -*-
"""SY02-95 施工脚本：切分原文为 10 个 chunk + 拼 源码/main.tex（ctex 中文化 + 中文前置页）。

用法:
  python tools_build_main.py --split     # 只切 chunk（已存在的不覆盖）
  python tools_build_main.py             # 只拼 main.tex
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source", "tex")
OUT = os.path.join(ROOT, "源码")
CHUNKS = os.path.join(OUT, "chunks")
SRCCH = os.path.join(OUT, "源文")

CHUNK_RANGES = [
    ("c01", 466, 1156),    # §1 引言 前半
    ("c02", 1157, 1799),   # §1 引言 后半
    ("c03", 1800, 2750),   # §2 半无限几何 前半
    ("c04", 2751, 3700),   # §2 中段
    ("c05", 3701, 4578),   # §2 后半
    ("c06", 4579, 5671),   # §3 驯顺性
    ("c07", 5672, 6454),   # §4 紧生成 + §5 无穷小分析（归约）
    ("c08", 6455, 7540),   # §6 无穷小分析（幂零性）
    ("c09", 7541, 8247),   # §7 无穷小分析（纤维几何）
    ("c10", 8248, 8861),   # §8 主定理收尾
]

THM_NAMES = {
    "Theorem": "定理", "Lemma": "引理", "Proposition": "命题", "Corollary": "推论",
    "Definition": "定义", "Remark": "注记", "Example": "例", "Claim": "断言",
    "Notation": "记号", "Conjecture": "猜想", "Main Theorem": "主定理",
    "Main Conjecture": "主猜想", "Principle": "原则", "Exercise": "练习",
    "Proposition-Construction": "命题-构造", "Sublemma": "次引理",
    "Counterexample": "反例",
}


def read_tex(path):
    raw = open(path, "rb").read()
    try:
        t = raw.decode("utf-8")
    except UnicodeDecodeError:
        t = raw.decode("latin1")
    return t.replace("\r\n", "\n").replace("\r", "\n")


def localize(pre):
    """把前导区 \\newtheorem{env}{English} 的显示名换成中文。"""
    def repl(m):
        head, name, tail = m.group(1), m.group(2).strip(), m.group(3)
        return head + THM_NAMES.get(name, name) + tail
    return re.sub(r"(\\newtheorem\*?\{[^}]*\}(?:\[[^\]]*\])?\{)([^}]*)(\})", repl, pre)


CTEX = r"""
% ===== 数译工程统一注入（ctex 中文化 + 版式修补）=====
\usepackage{xcolor}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\setlength{\emergencystretch}{6em}
\tolerance=5000
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}
\renewcommand{\bDelta}{\boldsymbol{\Delta}}
\makeatletter
\AtBeginDocument{%
  \renewcommand{\uppercasenonmath}[1]{}%
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{摘要}%
  \renewcommand{\refname}{参考文献}%
  \def\@setdate{日期：\@date。}%
}
\makeatother
"""

FRONT = r"""
\begin{document}

\frenchspacing

\setlength{\epigraphwidth}{0.9\textwidth}
\renewcommand{\epigraphsize}{\footnotesize}

\title{论局部几何 Langlands 中的谱分解概念}

\author{Sam Raskin}

\dedicatory{献给 Sasha Beilinson}

\address{Massachusetts Institute of Technology,
77 Massachusetts Avenue, Cambridge, MA 02139.}
\email{sraskin@mit.edu}

\begin{abstract}
几何 Langlands 纲领的独特性在于：它对一切表示都指派谱分解，而不只是对不可约表示。
然而，即便在非交换约化群与有分歧的情形下，所谓「谱分解」究竟指什么，其实并不清楚。
本文旨在厘清这一局面，证明两个显而易见的候选定义彼此重合。

更一般地，我们从同调代数的视角研究（可能非正则的）de Rham 局部系统的模空间。
我们证明：尽管它具有无穷维的性质，这个模空间仍具备 Artin 栈的许多良好特征。
更具体地说，这些结果支持了「存在容许任意分歧的几何 Langlands 版本」这一信念。

在此过程中，我们借助 Babbitt–Varadarajan 的微分方程归约理论，
给出了关于联络模空间的代数几何的若干看来是新的（尽管并不令人意外）的结果。
\end{abstract}

\maketitle

\setcounter{tocdepth}{1}
\tableofcontents

"""


def depth_map(lines):
    """逐行的环境/显示数学嵌套深度（用于把切点吸附到深度 0 的行）。"""
    depth = []
    stack = []
    d = 0
    for ln in lines:
        code = re.sub(r"(?<!\\)%.*", "", ln)
        for tok in re.finditer(r"\\(begin|end)\{([A-Za-z*]+)\}|\\\[|\\\]", code):
            if tok.group(1) == "begin":
                if tok.group(2) in ("document", "comment"):
                    continue
                stack.append(tok.group(2)); d += 1
            elif tok.group(1) == "end":
                if tok.group(2) in ("document", "comment"):
                    continue
                if stack and stack[-1] == tok.group(2):
                    stack.pop()
                elif tok.group(2) in stack:
                    stack.remove(tok.group(2))
                d = max(0, d - 1)
            elif tok.group(0) == "\\[":
                d += 1
            else:
                d = max(0, d - 1)
        depth.append(d)
    return depth


def snap(lines, b):
    """从 b 往前找最近的行，使该行结束时深度为 0。"""
    depth = depth_map(lines)
    j = b
    while j > 1 and depth[j - 1] != 0:
        j -= 1
    return j


def do_split():
    lines = [l.replace("^{\\dot}", "^{\\bullet}").replace("\\mathscr{Cous}", "\\mathsf{Cous}")
             .replace("\\S ", "§ ") for l in read_tex(os.path.join(SRC, "LocSys.tex")).split("\n")]
    os.makedirs(SRCCH, exist_ok=True)
    head = CHUNK_RANGES[0][1]
    ranges = []
    for i, (cid, a, b) in enumerate(CHUNK_RANGES):
        a2 = head if i == 0 else ranges[-1][2] + 1
        b2 = snap(lines, b) if i < len(CHUNK_RANGES) - 1 else b
        ranges.append((cid, a2, b2))
    for cid, a, b in ranges:
        seg = lines[a - 1:b]
        txt = "\n".join(seg).rstrip() + "\n"
        txt = re.sub(r"\\S(?![A-Za-z])", "§", txt)
        # 结构自检：环境配对
        for env in set(re.findall(r"\\begin\{([A-Za-z*]+)\}", txt)):
            nb = len(re.findall(r"\\begin\{" + re.escape(env) + r"\}", txt))
            ne = len(re.findall(r"\\end\{" + re.escape(env) + r"\}", txt))
            assert nb == ne, (cid, env, nb, ne)
        assert "\\begin{document}" not in txt and "\\end{document}" not in txt, cid
        dst = os.path.join(SRCCH, cid + ".tex")
        if os.path.exists(dst):
            print("[skip]", cid)
            continue
        open(dst, "w", encoding="utf-8", newline="\n").write(txt)
        print("[split]", cid, "L%d-%d" % (a, b), len(txt), "chars")

    # 参考文献
    bbl = read_tex(os.path.join(SRC, "LocSys.bbl"))
    open(os.path.join(OUT, "refs.tex"), "w", encoding="utf-8", newline="\n").write(bbl)
    print("[bib] refs.tex", len(bbl), "chars")


def do_build():
    lines = read_tex(os.path.join(SRC, "LocSys.tex")).split("\n")
    pre = "\n".join(lines[:408])
    assert "\\begin{document}" not in pre
    assert "\\documentclass" in pre
    body = FRONT + "\n".join(
        "\\input{chunks/%s}" % cid for cid, _, _ in CHUNK_RANGES
    )
    doc = pre + CTEX + body + "\n\n\\input{refs}\n\n\\end{document}\n"
    doc = doc.replace(r"\date{\today}", r"\date{2015 年 11 月（arXiv:1511.01378v1）}")
    open(os.path.join(OUT, "main.tex"), "w", encoding="utf-8", newline="\n").write(doc)
    print("[build] 源码/main.tex", len(doc), "chars")


if __name__ == "__main__":
    if "--split" in sys.argv:
        do_split()
    else:
        do_build()
