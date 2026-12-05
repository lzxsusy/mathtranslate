# -*- coding: utf-8 -*-
"""SY03-21 施工脚本：切分原文为 15 个 chunk + 拼 源码/main.tex（ctex 中文化 + 中文前置页）。

底本：source/frenkel.tex（Frenkel, Lectures on the Langlands Program and Conformal Field
Theory, arXiv:hep-th/0512172v1），工作副本：源码/源文/frenkel.tex。

用法:
  python tools_build_main.py --split     # 只切 chunk（已存在的不覆盖）
  python tools_build_main.py             # 只拼 main.tex
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "源码")
CHUNKS = os.path.join(OUT, "chunks")
SRCCH = os.path.join(OUT, "源文")
SRCFILE = os.path.join(SRCCH, "frenkel.tex")

# 1-based 行号，边界取在 \part / \section 之前，均为环境深度 0
CHUNK_RANGES = [
    ("c01", 216, 559),     # 引言（含数学内容地图、致谢）
    ("c02", 560, 1100),    # Part I + §1 前半：Galois 群、ACFT、Frobenius、刚性化
    ("c03", 1101, 1657),   # §1 后半：非交换 Langlands、GL_2 自守表示、椭圆曲线
    ("c04", 1658, 2294),   # §2 函数域：函数域、Galois 表示、自守表示、Langlands 对应
    ("c05", 2295, 2900),   # Part II + §3 前半：局部系统、adèles 与向量丛、函数→层、反常层→D-模
    ("c06", 2901, 3432),   # §3 后半：D-模续、线上一例、Hecke 对应、Hecke 特征层与猜想
    ("c07", 3433, 3958),   # §4 几何 abelian 类域论：Deligne 证明、Fourier–Mukai
    ("c08", 3959, 4543),   # §5 一般约化群：球 Hecke 代数、Satake、仿射 Grassmannian、几何 Satake
    ("c09", 4544, 5124),   # §6 C 上的几何 Langlands 猜想：Hecke 特征层、FM、两参数形变、D-膜
    ("c10", 5125, 5620),   # Part III + §7 前半：共形块、模空间上的 D-模、Bun_G 上的共形块
    ("c11", 5621, 6004),   # §7 后半：扭曲 D-模的构造、Bun_G 上的扭曲 D-模、WZW 例
    ("c12", 6005, 6600),   # §8 前半：临界水平、手性代数、中心、opers
    ("c13", 6601, 7083),   # §8 后半：回到中心、自由场实现、T-对偶与对偶群
    ("c14", 7084, 7900),   # §9 前半：以 opers 参数化的表示、attach 的 D-模、共形块如何知道曲线、Hecke 性质
    ("c15", 7901, 8585),   # §9 后半：Hitchin 系统量子化、其他局部系统、分歧与抛物结构
]

THM_NAMES = {
    "Theorem": "定理", "Lemma": "引理", "Proposition": "命题", "Corollary": "推论",
    "Definition": "定义", "Remark": "注记", "Example": "例", "Claim": "断言",
    "Notation": "记号", "Conjecture": "猜想", "Main Theorem": "主定理",
    "Main Conjecture": "主猜想", "Principle": "原则", "Exercise": "练习",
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
% —— 交叉引用宏中文化：原文 \thmref/\secref 等展开出英文 "Theorem~"/"Sect.~"，必须换成中文
\renewcommand{\thmref}[1]{定理~\ref{#1}}
\renewcommand{\secref}[1]{§~\ref{#1}}
\renewcommand{\lemref}[1]{引理~\ref{#1}}
\renewcommand{\propref}[1]{命题~\ref{#1}}
\renewcommand{\corref}[1]{推论~\ref{#1}}
\renewcommand{\remref}[1]{注记~\ref{#1}}
\renewcommand{\conjref}[1]{猜想~\ref{#1}}
% —— 部分（\part）标题中文化：amsart 的默认格式是 "Part I. Title"，改为「第一部分」上下两行
\makeatletter
\renewcommand{\thepart}{\chinese{part}}
\def\part{\@ifnextchar[{\@zhpart}{\@zhpart[]}}
\def\@zhpart[#1]#2{%
  \ifnum\c@secnumdepth>-\tw@\relax
    \refstepcounter{part}%
    \addcontentsline{toc}{part}{第\chinese{part}部分\hspace{0.6em}#2}%
  \else
    \addcontentsline{toc}{part}{#2}%
  \fi
  \par\addvspace{2.2\linespacing}%
  \begingroup\centering
    \ifnum\c@secnumdepth>-\tw@\relax
      {\LARGE\bfseries 第\chinese{part}部分\par}\vskip 8pt
    \fi
    {\LARGE\bfseries #2\par}%
  \endgroup
  \addvspace{1.6\linespacing}\@afterheading}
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

\title{朗兰兹纲领与共形场论讲义}

\author{Edward Frenkel}

\thanks{部分受 DARPA 基金 HR0011-04-1-0031 与国家科学基金会（NSF）基金 DMS-0303529 资助。}

\address{美国加州大学伯克利分校数学系，
Berkeley, CA 94720, USA}
\email{frenkel@math.berkeley.edu}

\date{2005 年 12 月\\[3pt]
{\footnotesize 据作者 2003 年 3 月在 Les Houches 学校「数论与物理」以及
2004 年 3 月在普林斯顿高等研究院 DARPA「朗兰兹纲领与物理」研讨会上的讲稿整理；
将收入 Les Houches 学校论文集}}

\maketitle

\setcounter{tocdepth}{2}
\tableofcontents

\newpage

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


def read_lines():
    lines = read_tex(SRCFILE).split("\n")
    assert lines[186].startswith("\\begin{document}"), lines[186][:40]
    return lines


def do_split():
    lines = read_lines()
    os.makedirs(SRCCH, exist_ok=True)
    ranges = []
    head = CHUNK_RANGES[0][1]
    for i, (cid, a, b) in enumerate(CHUNK_RANGES):
        a2 = head if i == 0 else ranges[-1][2] + 1
        b2 = CHUNK_RANGES[i][2]
        ranges.append((cid, a2, b2))
    for cid, a, b in ranges:
        seg = lines[a - 1:b]
        txt = "\n".join(seg).rstrip() + "\n"
        txt = re.sub(r"\\S(?![A-Za-z])", "§", txt)
        for env in set(re.findall(r"\\begin\{([A-Za-z*]+)\}", txt)):
            nb = len(re.findall(r"\\begin\{" + re.escape(env) + r"\}", txt))
            ne = len(re.findall(r"\\end\{" + re.escape(env) + r"\}", txt))
            assert nb == ne, (cid, env, nb, ne)
        assert "\\begin{document}" not in txt and "\\end{document}" not in txt, cid
        dst = os.path.join(SRCCH.replace(SRCCH, CHUNKS), cid + ".tex")
        if os.path.exists(dst):
            print("[skip]", cid)
            continue
        open(dst, "w", encoding="utf-8", newline="\n").write(txt)
        print("[split]", cid, "L%d-%d" % (a, b), len(txt), "chars")

    # 参考文献（原文内联 \begin{thebibliography}）
    i0 = next(i for i, l in enumerate(lines) if l.startswith("\\begin{thebibliography}"))
    i1 = next(i for i, l in enumerate(lines) if l.startswith("\\end{thebibliography}"))
    bbl = "\n".join(lines[i0:i1 + 1]).rstrip() + "\n"
    open(os.path.join(OUT, "refs.tex"), "w", encoding="utf-8", newline="\n").write(bbl)
    print("[bib] refs.tex L%d-%d" % (i0 + 1, i1 + 1), len(bbl), "chars")


def do_build():
    lines = read_lines()
    pre = localize("\n".join(lines[:186]))
    # \Ref 与 amsxtra 冲突（"Command \Ref already defined"）：改为 \def，避免 \newcommand 报错
    pre = pre.replace("\\newcommand{\\Ref}[1]", "\\def\\Ref#1")
    assert "\\begin{document}" not in pre
    assert "\\documentclass" in pre
    body = FRONT + "\n".join(
        "\\input{chunks/%s}" % cid for cid, _, _ in CHUNK_RANGES
    )
    doc = pre + CTEX + body + "\n\n\\newpage\n\\input{refs}\n\n\\end{document}\n"
    open(os.path.join(OUT, "main.tex"), "w", encoding="utf-8", newline="\n").write(doc)
    print("[build] 源码/main.tex", len(doc), "chars")


if __name__ == "__main__":
    if "--split" in sys.argv:
        do_split()
    else:
        do_build()
