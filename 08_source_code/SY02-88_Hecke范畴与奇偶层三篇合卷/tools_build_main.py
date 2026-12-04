# -*- coding: utf-8 -*-
"""拼 SY02-88 的三份 main_*.tex：原前导区（打补丁）+ ctex + 中文标题/摘要 + chunks + 参考文献。

用法: python tools_build_main.py [--starts 1,31,38]
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source")
OUT = os.path.join(ROOT, "源码")
WORK = os.path.join(ROOT, "工程文件", "work")


def read_tex(path):
    raw = open(path, "rb").read()
    try:
        t = raw.decode("utf-8")
    except UnicodeDecodeError:
        t = raw.decode("latin1")
    return t.replace("\r\n", "\n").replace("\r", "\n")


def lines_of(rel):
    return read_tex(os.path.join(SRC, rel)).split("\n")


def patch(pre, drops=(), reps=()):
    out = []
    for ln in pre:
        if any(d in ln for d in drops):
            continue
        for a, b in reps:
            ln = ln.replace(a, b)
        out.append(ln)
    return "\n".join(out)


THM_NAMES = {
    "Theorem": "定理", "Lemma": "引理", "Proposition": "命题", "Corollary": "推论",
    "Definition": "定义", "Definition/Theorem": "定义/定理", "Definition/Example": "定义/例",
    "Theorem/Definition": "定理/定义", "Remark": "注记", "Example": "例",
    "Conjecture": "猜想", "Claim": "断言", "Notation": "记号", "Construction": "构造",
    "Goal": "目标", "Observation": "观察", "Question": "问题", "Exercise": "练习",
    "Fact": "事实", "Problem": "问题", "Property": "性质", "Axiom": "公理",
    "Definition/Remark": "定义/注记", "Remark/Example": "注记/例",
}


def localize(pre):
    """把前导区里 \\newtheorem{env}{English} 的显示名换成中文。"""
    import re
    def repl(m):
        head, name, tail = m.group(1), m.group(2).strip(), m.group(3)
        return head + THM_NAMES.get(name, name) + tail
    return re.sub(r"(\\newtheorem\*?\{[^}]*\}(?:\[[^\]]*\])?\{)([^}]*)(\})", repl, pre)


CTEX = r"""
% ===== 数译工程统一注入（ctex 中文化 + 版式修补）=====
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\setlength{\emergencystretch}{6em}
\tolerance=5000
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}
\newcommand{\papersummary}[1]{\begin{quote}\small\noindent\textbf{摘要：}#1\end{quote}}
\renewcommand{\uppercasenonmath}[1]{}
\renewcommand{\contentsname}{目录}
\renewcommand{\abstractname}{摘要}
\renewcommand{\refname}{参考文献}
\makeatletter
\def\@setdate{日期：\@date。}
\makeatother
"""


def chunk_inputs(ids):
    return "\n".join(r"\input{chunks/%s}" % i for i in ids)


def build_w(p0):
    L = lines_of("1801.00896/main.tex")
    pre = patch(L[:550],
                drops=["\\usepackage[latin1]{inputenc}"],
                reps=[("\\usepackage{longtable,tabu}", "\\usepackage{longtable}"),
                      ("\\RequirePackage[hypertex]{hyperref}", "\\RequirePackage{hyperref}")])
    bib = "\n".join(L[3184:3607])
    body = r"""\title{Hecke 范畴与奇偶层\\[2mm]\large 三篇译文与注释}
\author{Geordie Williamson\quad Ben Elias\quad Vanessa Miemietz}
\date{2026 年 12 月}
\begin{document}
\maketitle
\thispagestyle{empty}
\vspace*{1.2cm}
\begin{center}
\begin{minipage}{0.86\textwidth}
\small
\noindent\textbf{本卷说明}\par\vspace{2mm}
本卷合译三篇围绕 Hecke 范畴与奇偶层的论文：Geordie Williamson 的综述《Parity sheaves and the Hecke category》（arXiv:1801.00896v1，30 页）、Ben Elias 的短札记《The Hecke category is bigraded》（arXiv:2305.08278v1，7 页）与 Vanessa Miemietz 的综述《Categorification in Representation Theory》（arXiv:2608.19830v2，18 页）。三篇按「篇一、篇二、篇三」顺序编排，页码连续。\par
译文只翻译散文：公式、环境、编号、引用一律保持底本原样；术语按卷末《术语与文献勘误》统一；必要的背景说明以脚注「译注」给出并标明出处。人名保留原文。译文供学习与研究使用，版权归原作者所有。\par
\end{minipage}
\end{center}
\clearpage
\setcounter{page}{%d}
\section*{第一篇\quad 奇偶层与 Hecke 范畴}
\papersummary{本篇是 Hecke 范畴的导引性综述。作者从 Maschke 定理与 Weyl 定理讲起，说明经典半单性在模表示论中如何失效，而相交上同调与反常层又如何提供一种几何上的半单性；分解定理正是这种半单性的精确表述。特征 p 下分解定理一般失效，Juteau–Mautner–Williamson 的奇偶层把剩余信息收拢为「奇偶消没」条件，由此得到 Hecke 范畴的几何化身，并与 Elias–Williamson 的图解化身（生成元与关系）对照。文章随后讨论球模与反球模、特征 p 下的 p-典范基及其与 Kazhdan–Lusztig 基的偏离，最后以经典、幺半与模三种 Koszul 对偶收束，提出「更深一层的半单性」这一母题。}
""" % p0
    tail = "\\begin{thebibliography}" if False else ""
    return localize(pre) + CTEX + body + chunk_inputs(
        ["w01", "w02", "w03", "w04", "w05", "w06", "w07", "w08", "w09", "w10", "w11"]
    ) + "\n\n" + bib + "\n\\end{document}\n"


def build_e(p0):
    L = lines_of("2305.08278/SoergelRescalings.tex")
    pre = patch(L[:361],
                drops=["\\usepackage[latin1,utf8]{inputenc}",
                       "\\usepackage[english]{babel}",
                       "\\usepackage{etex}",
                       "\\usepackage[dvips]{epsfig}"])
    pre = pre.replace("{fig/#2}", "{../source/2305.08278/fig/#2}")
    bbl = read_tex(os.path.join(SRC, "2305.08278", "SoergelRescalings.bbl")).strip()
    body = r"""\title{The Hecke category is bigraded}
\author{Ben Elias}
\date{2026 年 12 月}
\graphicspath{{../source/2305.08278/}}
\begin{document}
\setcounter{page}{%d}
\section*{第二篇\quad Hecke 范畴是双分次的}
\papersummary{本篇是一则短札记。作者指出：图解 Hecke 范畴实际上可以升级为 Z 的平方分次的幺半范畴，并把生成元的双分次具体写出——红点（1,0）、终点（0,1）、分裂（0,-1）、合并（-1,0），2m 价顶点为（0,0），V 中元素为（1,1）；原有的 Z-分次是双分次经（m,n）映到 m+n 的像。文章进一步分类所有细化原分次的多分次，分类保持对象的幺半自等价（它们由按次数重标度给出），并在末节给出全部证明。作者预期第二分次在几何上对应权滤过的 Soergel 化，而 Frobenius 自同构对应按第二分次的重标度。}
""" % p0
    return localize(pre) + CTEX + body + chunk_inputs(["e01", "e02", "e03", "e04"]) + "\n\n" + bbl + "\n\\end{document}\n"


def build_m(p0):
    L = lines_of("2608.19830/article_miemietz_arxiv.tex")
    pre = patch(L[:201],
                drops=["\\usepackage[active]{srcltx}",
                       "\\usepackage{todonotes}"])
    bib = "\n".join(L[973:1067])
    body = r"""\title{Categorification in representation theory}
\author{Vanessa Miemietz}
\date{2026 年 12 月}
\begin{document}
\setcounter{page}{%d}
\section*{第三篇\quad 表示论中的范畴化}
\papersummary{本篇综述 2-表示论：它研究经典表示论中重要对象的范畴化。作者把「代数在范畴上的函子性作用」形式化为 2-范畴的 2-表示，从零定义 2-范畴、fiat 2-范畴、Soergel 双模、单射 Abel 化、胞腔与胞腔 2-表示、2-表示态射与修正；随后给出分类的两大工具——H-胞腔归约与双中心化定理——并把问题归约到 Lusztig 的渐近 Hecke 代数与渐近双范畴，最终陈述特征 0、有限 Weyl 型下 Soergel 双模单传递 2-表示的分类定理（H3、H4 型尚缺，源于相应融合范畴的理解不足）。}
""" % p0
    return localize(pre) + CTEX + body + chunk_inputs(["m01", "m02", "m03", "m04"]) + "\n\n" + bib + "\n\\end{document}\n"


def main():
    starts = [1, 31, 38]
    if len(sys.argv) > 2 and sys.argv[1] == "--starts":
        starts = [int(x) for x in sys.argv[2].split(",")]
    pj = os.path.join(WORK, "page_starts.json")
    if os.path.exists(pj) and len(sys.argv) <= 2:
        starts = json.load(open(pj, encoding="utf-8"))
    for name, fn, p0 in (("main_w.tex", build_w, starts[0]),
                         ("main_e.tex", build_e, starts[1]),
                         ("main_m.tex", build_m, starts[2])):
        open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n").write(fn(p0))
        print("wrote", name, "start page", p0)


if __name__ == "__main__":
    main()
