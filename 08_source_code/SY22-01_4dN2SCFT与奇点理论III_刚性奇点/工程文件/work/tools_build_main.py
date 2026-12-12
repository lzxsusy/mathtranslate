# -*- coding: utf-8 -*-
"""拼装 源码/main.tex：中文版式前导区 + 底本记号宏（自 arXiv 源原样抽取）+ 九个译块 + 参考文献。

记号宏原样抽取，保证与底本一致（数学零改动）；只把定理环境名、版式设置、日期、
题名、作者单位、摘要与致谢改成中文。摘要与题名页由 Lead 直接写在本脚本里（不进 chunk）。
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "arxiv_src", "CNYYZ2017III.tex")
TEXDIR = os.path.join(ROOT, "源码")
os.makedirs(TEXDIR, exist_ok=True)


def read_src(path=SRC):
    """arXiv 源是混合编码：整体 UTF-8，但文献 [ALLM] 里 "Lü" 的 ü 是单字节 0xFC（latin-1）。

    先把这个字节补成 UTF-8 的 ü 再整体解码，其余原样（不改一个字，只是编码归一）。
    """
    data = io.open(path, "rb").read()
    data = data.replace(b"\xfc", b"\xc3\xbc")
    return data.decode("utf-8")


raw = read_src().split("\n")

# ---- 抽取底本的记号宏（\newcommand{\nc}{\newcommand} … \newcommand{\coker}{…}）----
try:
    i0 = next(i for i, l in enumerate(raw) if l.startswith(r"\newcommand{\nc}{\newcommand}"))
    i1 = next(i for i, l in enumerate(raw) if l.startswith(r"\newcommand{\coker}"))
except StopIteration:
    sys.exit("找不到宏区标记")
MACROS = "\n".join(raw[i0:i1 + 1]).rstrip()
# 底本宏区里夹着英文的定理环境定义（\newtheorem{thm}{Theorem}…、\theoremstyle），
# 这些必须剔除：中文定理名与编号方案由 PREAMBLE 统一给出，否则重复定义会炸。
_DROP = re.compile(r"\\(newtheorem|theoremstyle)\b|\\def\\thethemletter")
MACROS = "\n".join(l for l in MACROS.split("\n") if not _DROP.search(l))
for key in (r"\newcommand{\ii}", r"\def\Bbb", r"\nc{\pc}", r"\newcommand{\ii}{\textrm{i}}"):
    pass
if "coker" not in MACROS or "operatorname{trace}" not in MACROS:
    sys.exit("宏区抽取不完整")

PREAMBLE = r"""\documentclass[12pt,reqno]{amsart}
\usepackage{amsmath, amssymb, amsthm, amsfonts, amsxtra}
\usepackage{bbm}
\usepackage{mathrsfs}
\usepackage{color}
\usepackage{amscd}
\usepackage{indentfirst,latexsym,bm}
\usepackage{graphics}
\usepackage{verbatim}
\usepackage{xcolor}
\usepackage[top=1.1in, bottom=1.2in, left=1.1in, right=1.1in]{geometry}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black}

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\allowdisplaybreaks[1]
\setcounter{secnumdepth}{3}
\linespread{1.22}

% ---- 定理类环境：名字中文化，编号方案与底本完全一致 ----
% 底本里 thm/prp/cor/lem/state/cla 各自带 [section] 的独立计数器，exa 为全局编号；
% 这里逐个照搬，保证 定理 3.1–3.5、推论 3.1–3.2、断言 3.1、例 1–3 与底本对得上。
\newtheorem{thm}{定理}[section]
\newtheorem{themletter}{定理}
\def\thethemletter{\Alph{themletter}}
\newtheorem*{YauConjecture}{Yau 猜想}
\newtheorem{prp}{命题}[section]
\newtheorem{cor}{推论}[section]
\newtheorem{lem}{引理}[section]
\newtheorem{state}{陈述}[section]
\newtheorem{example}{例}
\newtheorem{claim}{断言}[section]
\theoremstyle{definition}
\newtheorem{Conjecture}{猜想}[section]
\newtheorem{Question}{问题}[section]
\newtheorem{dfn}{定义}[section]
\newtheorem{rem}{注}[section]

% 汉字之间给一点可伸可缩的胶：中文整行两端对齐时，行内若有长公式无法断开，
% 缺的空白只能落在公式两侧的西文空格上，会出现难看的巨缝。让 CJK 字间也参与伸缩，
% 缝就被摊到整行（视觉上不可见），Underfull 也会消失。
\AtBeginDocument{\xeCJKsetup{CJKglue={\hskip 0pt plus 0.06em minus 0.06em}}}

% ---- 译注：蓝色脚注；用 \ifhmode\nobreak\fi 防止标号单独成行 ----
\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}


"""

TAIL = r"""
\pagestyle{plain}
\makeatletter
\AtBeginDocument{%
  \renewcommand{\uppercasenonmath}[1]{}%
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{摘要}%
  \renewcommand{\refname}{参考文献}%
  \renewcommand{\proofname}{证明}%
}
\makeatother

\begin{document}

\title[4d $\mathcal{N}=2$ SCFT 与奇点理论 III：刚性奇点]{4d $\mathcal{N}=2$ SCFT 与奇点理论\\
第三部分：刚性奇点}

\author[B. Chen]{Bingyi Chen}
\address{清华大学数学科学系，北京 100084，中国}
\email{chenby16@mails.tsinghua.edu.cn}

\author[D. Xie]{Dan Xie}
\address{哈佛大学杰斐逊物理实验室数学科学与应用中心，Cambridge 02138，美国}
\email{dxie@cmsa.fas.harvard.edu}

\author[S. S.-T. Yau]{Stephen S.-T.\ Yau}
\address{清华大学数学科学系，北京 100084，中国}
\email{yau@uic.edu}

\author[S.-T. Yau]{Shing-Tung Yau}
\address{哈佛大学数学系、杰斐逊物理实验室数学科学与应用中心，Cambridge 02138，美国}
\email{yau@math.harvard.edu}

\author[H. Zuo]{Huaiqing Zuo}
\address{清华大学丘成桐数学科学中心，北京 100084，中国}
\email{hqzuo@mail.tsinghua.edu.cn}

\thanks{S.-T.\ Yau 的工作受 NSF 基金 DMS-1159412、PHY-0937443、DMS-0804454 资助。Stephen S.-T.\ Yau 的工作受 NSFC 基金 11531007 与清华大学启动经费资助。Huaiqing Zuo 的工作受 NSFC 基金（批准号 11771231、11531007、11401335）与清华大学自主科研计划资助。Dan Xie 的工作受哈佛大学数学科学与应用中心资助，并部分受哈佛大学基本定律研究中心 Fundamental Laws Initiative 资助。\nopunct}

\date{}

\maketitle

% 摘要：不用 amsart 的 abstract 环境——ctex 的中文字族切换与 amsart abstract 的 \small\bfseries
% 叠加时会遗留 \fam，导致摘要里的 $...$ 用未定义的数学字族（XeTeX: \textfont 6 is undefined）。
% 改为手工排一个同形的摘要块，版式与底本一致（居中「摘要」+ 小号正文）。见 BRIEF 的版式决定。
\begin{center}
  {\normalsize\bfseries 摘要}
\end{center}
{\small
\noindent 我们分类了三折（三维）孤立商 Gorenstein 奇点 $C^3/G$。这类奇点是刚性的，即不存在非平凡形变；我们猜测它们给出没有库仑分支的 4d $\mathcal{N}=2$ SCFT。\par
}
\bigskip

"""


def main():
    parts = [PREAMBLE, "% ===== 以下记号宏与底本完全一致（自 arXiv 源原样抽取）=====\n",
             MACROS + "\n", TAIL]
    for k in range(1, 10):
        parts.append("\\input{chunks/ch%02d}\n" % k)
    parts.append("\\input{refs}\n\\end{document}\n")
    out = "".join(parts)
    io.open(os.path.join(TEXDIR, "main.tex"), "w", encoding="utf-8").write(out)
    print("wrote", os.path.join(TEXDIR, "main.tex"), len(out), "chars")


if __name__ == "__main__":
    main()
