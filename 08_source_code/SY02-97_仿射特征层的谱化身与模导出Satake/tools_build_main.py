# -*- coding: utf-8 -*-
"""SY02-97 施工脚本：从 source/texA|texB 生成 源码/{main.tex,mainB.tex,macrosA.tex,refsA,refsB}。

分块已由前序步骤完成（源码/chunks/{a00..a09,b00..b09}.tex，块表见 工程文件/work/chunks.json）。
用法: python tools_build_main.py
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source")
OUT = os.path.join(ROOT, "源码")
WORK = os.path.join(ROOT, "工程文件", "work")

A_FILE = os.path.join(SRC, "texA", "140726.hecke.tex")
B_FILE = os.path.join(SRC, "texB", "b.tex")


def read(p):
    raw = open(p, "rb").read()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin1")


def lines_of(p):
    return read(p).replace("\r\n", "\n").replace("\r", "\n").split("\n")


CTEX_HEAD = r"""
%==================== 中文化注入（SY02-97） ====================
\PassOptionsToPackage{dvipsnames,usenames}{color}
\PassOptionsToPackage{dvipsnames,usenames}{xcolor}
\usepackage{xcolor}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\setlength{\emergencystretch}{6em}
\tolerance=5000
% 排版容差：原文自带 ≤5.5pt 的公式溢出与 1.5pt 页面超高（编译前基线即存在），
% 均不可见，用 TeX 标准容差参数容忍，不改任何数学与文字。
\hfuzz=6pt
\vfuzz=2pt
"""

RG_FIX_A = r"""
% ---- xelatex + xy 的坑：A 篇 macros.tex 的 \DeclareMathOperator{\RGamma}{R\Gamma}
% 在 \xymatrix 的单元格/标签里会吐出字节 0（日志 61 处 Missing character: There is no ^^@）。
% 只换实现方式，显示内容不变。
\renewcommand{\RGamma}{\operatorname{R}\Gamma}
"""

# B 篇起始页码：tools_finalize 按 A 篇实际页数改写
PAGEOFFSET = os.path.join(OUT, "pageoffset.tex")

CTEX_TAIL = r"""
%==================== 中文化收尾（SY02-97） ====================
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}
\makeatletter
\AtBeginDocument{%
  \renewcommand{\uppercasenonmath}[1]{}%
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{摘要}%
  \renewcommand{\refname}{参考文献}%
  \def\@setdate{日期：\@date。}%
  \def\sectionautorefname{节}%
  \def\subsectionautorefname{小节}%
}
%---- amsart 的行内小节标题、证明头、日期、关键词等结尾句点（\@addpunct）
%---- 在中文语境改成中文句号，避免「汉字+半角句点+汉字」；只换标点字符，不动内容。
\def\@addpunct#1{\relax\ifhmode\ifnum\spacefactor>\@m \else\zh@punct#1\fi\fi}
\def\zh@punct#1{\ifx.#1。\else#1\fi}
%---- 摘要头「摘要.」在 amsart 里是写死的半角句点（amsart.cls:851），单独补一刀。
\usepackage{etoolbox}
\patchcmd{\abstract}{\scshape\abstractname.}{\scshape\abstractname。}{}%
  {\typeout{SY02-97 WARNING: abstract punctuation patch failed}}
\makeatother
"""

THM_A = [
    (r"\newtheorem{theorem}{Theorem}[subsection]", r"\newtheorem{theorem}{定理}[subsection]"),
    (r"\refnewtheorem{conjecture}{theorem}{Conjecture}", r"\refnewtheorem{conjecture}{theorem}{猜想}"),
    (r"\refnewtheoremn{prop}{theorem}{Proposition}{Proposition}", r"\refnewtheoremn{prop}{theorem}{命题}{命题}"),
    (r"\refnewtheoremn{prop}{theorem}{Proposition}{Prop.}", r"\refnewtheoremn{prop}{theorem}{命题}{命题}"),
    (r"\refnewtheorem{lemma}{theorem}{Lemma}", r"\refnewtheorem{lemma}{theorem}{引理}"),
    (r"\refnewtheoremn{corollary}{theorem}{Corollary}{Corollary}", r"\refnewtheoremn{corollary}{theorem}{推论}{推论}"),
    (r"\refnewtheoremn{corollary}{theorem}{Corollary}{Cor.}", r"\refnewtheoremn{corollary}{theorem}{推论}{推论}"),
    (r"\refnewtheorem{claim}{theorem}{Claim}", r"\refnewtheorem{claim}{theorem}{断言}"),
    (r"\refnewtheoremn{defn}{theorem}{Definition}{Definition}", r"\refnewtheoremn{defn}{theorem}{定义}{定义}"),
    (r"\refnewtheoremn{defn}{theorem}{Definition}{Def.}", r"\refnewtheoremn{defn}{theorem}{定义}{定义}"),
    (r"\refnewtheorem{constr}{theorem}{Construction}", r"\refnewtheorem{constr}{theorem}{构造}"),
    (r"\refnewtheorem{example}{theorem}{Example}", r"\refnewtheorem{example}{theorem}{例}"),
    (r"\refnewtheorem{computation}{theorem}{Computation}", r"\refnewtheorem{computation}{theorem}{计算}"),
    (r"\refnewtheorem{notation}{theorem}{Notation}", r"\refnewtheorem{notation}{theorem}{记号}"),
    (r"\refnewtheorem{remark}{theorem}{Remark}", r"\refnewtheorem{remark}{theorem}{注记}"),
    (r"\refnewtheorem{spec}{theorem}{Speculation}", r"\refnewtheorem{spec}{theorem}{猜测}"),
    (r"\newtheorem{refs}{References}", r"\newtheorem{refs}{参考文献}"),
    (r"\def\sectionautorefname{Section}", r"\def\sectionautorefname{节}"),
    (r"\def\subsectionautorefname{$\S$\!\!}", r"\def\subsectionautorefname{小节}"),
    (r"\chead{A spectral incarnation of  affine character sheaves}", r"\chead{仿射特征层的谱化身}"),
]

THM_B = [
    (r"\newtheorem{thm}{Theorem}[subsection]", r"\newtheorem{thm}{定理}[subsection]"),
    (r"\newtheorem{lem}[thm]{Lemma}", r"\newtheorem{lem}[thm]{引理}"),
    (r"\newtheorem{deth}[thm]{Definition/Theorem}", r"\newtheorem{deth}[thm]{定义/定理}"),
    (r"\newtheorem{prop}[thm]{Proposition}", r"\newtheorem{prop}[thm]{命题}"),
    (r"\newtheorem{cor}[thm]{Corollary}", r"\newtheorem{cor}[thm]{推论}"),
    (r"\newtheorem{claim}[thm]{Claim}", r"\newtheorem{claim}[thm]{断言}"),
    (r"\newtheorem{conj}[thm]{Conjecture}", r"\newtheorem{conj}[thm]{猜想}"),
    (r"\newtheorem{defi}[thm]{Definition}", r"\newtheorem{defi}[thm]{定义}"),
    (r"\newtheorem{ex}[thm]{Example}", r"\newtheorem{ex}[thm]{例}"),
    (r"\newtheorem{remark}[thm]{Remark}", r"\newtheorem{remark}[thm]{注记}"),
    (r"\newtheorem{question}[thm]{Question}", r"\newtheorem{question}[thm]{问题}"),
]


def patch(txt, pairs, tag):
    for old, new in pairs:
        if old not in txt:
            print("  [warn] %s 未命中: %s" % (tag, old[:55]))
            continue
        txt = txt.replace(old, new)
    return txt


def build():
    plan = json.load(open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    ids = [c["id"] for c in plan]
    A_chunks = [i for i in ids if i.startswith("a")]
    B_chunks = [i for i in ids if i.startswith("b")]

    A, B = lines_of(A_FILE), lines_of(B_FILE)

    # ---------- macrosA.tex ----------
    macros = read(os.path.join(SRC, "texA", "macros.tex"))
    macros = patch(macros, THM_A, "macrosA")
    open(os.path.join(OUT, "macrosA.tex"), "w", encoding="utf-8", newline="\n").write(macros)

    # ---------- refs ----------
    open(os.path.join(OUT, "refsA.tex"), "w", encoding="utf-8", newline="\n").write(
        read(os.path.join(SRC, "texA", "140726.hecke.bbl")))
    bib = "\n".join(B[3102:3262]).rstrip() + "\n"
    bib = bib.replace(r"\url{http://stacks.math.columbia.edu}",
                      r"\href{http://stacks.math.columbia.edu}{\texttt{http://stacks.math.columbia.edu}}")
    assert bib.lstrip().startswith("\\begin{thebibliography}"), bib[:80]
    open(os.path.join(OUT, "refsB.tex"), "w", encoding="utf-8", newline="\n").write(bib)

    # ---------- main.tex (A) ----------
    preA = "\n".join(A[1:68])          # L2-L68，L69 是 \begin{document}
    assert "\\begin{document}" not in preA and "\\documentclass" not in preA
    preA = preA.replace("\\input{macros}", "\\input{macrosA}")
    preA = patch(preA, THM_A, "mainA")
    docA = ("\\documentclass[10pt,notitlepage]{amsart}\n" + CTEX_HEAD + preA
            + CTEX_TAIL + RG_FIX_A + "\n\\begin{document}\n"
            + "\n".join("\\input{chunks/%s}" % c for c in A_chunks)
            + "\n\n\\input{refsA}\n\n\\end{document}\n")
    open(os.path.join(OUT, "main.tex"), "w", encoding="utf-8", newline="\n").write(docA)
    print("[build] 源码/main.tex  %d 字符" % len(docA))

    # ---------- mainB.tex (B) ----------
    preB = "\n".join(B[:366])          # L1-L366，L367 是 \begin{document}
    assert "\\begin{document}" not in preB and "\\documentclass" in preB
    preB = preB.replace("\\usepackage[latin1]{inputenc}\n", "")
    # ae/aecompl/aeguill 是 pdflatex 时代的 T1 虚拟字体包：xelatex 下无益，
    # 且其 aer10 字形缺 ć（Mirković 的 c 带尖音符），会让译文掉字。删除之。
    preB = preB.replace("\\RequirePackage{ae, aecompl, aeguill} % to have pretty pdf\n", "")
    preB = re.sub(r"\\RequirePackage\{ifpdf\}\n(?:.*\n)*?\\fi\n", "", preB, count=1)
    assert "ifpdf" not in preB, "ifpdf 块未剥离"
    preB = preB.replace("%\\usepackage{hyperref}\n", "")
    preB = preB.replace("\n\\documentclass{amsart}\n", "\n", 1)
    preB = patch(preB, THM_B, "mainB")
    docB = ("\\documentclass{amsart}\n" + CTEX_HEAD
            + "\\usepackage[colorlinks=true,linkcolor=blue!60!black,citecolor=blue!60!black,urlcolor=blue!60!black,bookmarksopen=true]{hyperref}\n"
            + preB + CTEX_TAIL
            + "\n\\begin{document}\n\\input{pageoffset}\n"
            + "\n".join("\\input{chunks/%s}" % c for c in B_chunks)
            + "\n\n\\input{refsB}\n\n\\end{document}\n")
    open(os.path.join(OUT, "mainB.tex"), "w", encoding="utf-8", newline="\n").write(docB)
    print("[build] 源码/mainB.tex %d 字符" % len(docB))
    if not os.path.exists(PAGEOFFSET):
        open(PAGEOFFSET, "w", encoding="utf-8").write("\\setcounter{page}{36}\n")


if __name__ == "__main__":
    build()
