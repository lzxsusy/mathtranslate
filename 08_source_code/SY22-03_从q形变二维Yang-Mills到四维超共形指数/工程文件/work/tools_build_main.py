# -*- coding: utf-8 -*-
"""拼装 源码/main.tex：中文版式前导区 + 底本记号宏（源 tex 第 10–22 行逐字抽取）+ 中文标题页/摘要 + 8 块 + 参考文献。

数学记号宏一字不改；只把版式、题名、作者单位、摘要、日期改成中文。
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "arxiv_src", "src", "2dqYMindex26A.tex")
TEXDIR = os.path.join(ROOT, "源码")
os.makedirs(TEXDIR, exist_ok=True)

raw = open(SRC, "rb").read().decode("latin-1").split("\n")
# 底本记号宏区：第 10 行 \def\be 到第 24 行 \renewcommand \arraystretch{1.8}
i0 = next(i for i, l in enumerate(raw) if l.startswith(r"\def\be{"))
i1 = next(i for i, l in enumerate(raw) if l.startswith(r"\renewcommand \arraystretch"))
MACROS = "\n".join(raw[i0:i1 + 1]).rstrip()
for must in (r"\def\be{\begin{eqnarray}}", r"\def\ee{\end{eqnarray}}", r"\def\l{\lambda}",
             r"\def\half{\frac{1}{2}}", r"\newcommand{\Tr}{\mbox{Tr}}", r"\arraystretch{1.8}"):
    if must not in MACROS:
        raise SystemExit("宏区抽取不完整：" + must)

PREAMBLE = r"""\documentclass[11pt,fleqn,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,amsfonts}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{url}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage[margin=2.5cm]{geometry}
% bookmarks=false：节标题含数学（$SU(2)$ 等），PDF 书签字符串会触发 6 条 hyperref "Token not allowed" 警告；
% 关闭书签只影响 PDF 侧栏书签，不影响目录、交叉引用与超链接，可让日志干净。
\usepackage[bookmarks=false]{hyperref}
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black}

\graphicspath{{figures/}}

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\allowdisplaybreaks[1]
\linespread{1.15}

% ---- 译注：蓝色脚注（每块 3 条，共 24 条；均带 [来源：/[译者按：）----
\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}

% 底本用 {\it ...} {\sl ...} {\bf ...} {\rm ...} 这类旧式声明，补上以防新发行版移除
\providecommand{\it}{\itshape}
\providecommand{\sl}{\slshape}
\providecommand{\sc}{\scshape}
\providecommand{\bf}{\bfseries}
\providecommand{\rm}{\rmfamily}
\providecommand{\sf}{\sffamily}
\providecommand{\tt}{\ttfamily}
\providecommand{\uppercasenonmath}[1]{}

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

TAIL = r"""\begin{document}

\title{从 \texorpdfstring{$q$}{q}-形变二维 Yang--Mills 到四维超共形指数}

\author{Abhijit Gadde,\quad Leonardo Rastelli,\quad Shlomo S. Razamat,\quad 颜文斌（Wenbin Yan）\\[6pt]
\small C.~N.~Yang 理论物理研究所（C.~N.~Yang Institute for Theoretical Physics）\\
石溪大学（Stony Brook University），纽约州石溪 11794，美国}

\date{arXiv:1104.3850v1 [hep-th]（2011 年 4 月 19 日）\\[2pt] 预印本编号：YITP-SB-11-13}

\maketitle

\begin{abstract}
我们把 ${\cal N}=2$ $4d$ 超共形指数背后的 $2d$ 拓扑理论识别为一个显式模型：$q$-形变 $2d$ Yang--Mills 理论。通过这条途径，我们能够算出一些强耦合 $4d$ SCFT 的指数，例如 Gaiotto 的 $T_N$ 理论。
\end{abstract}

\newpage
\setcounter{tocdepth}{2}
\tableofcontents
\newpage

"""


def main():
    parts = [PREAMBLE,
             "% ===== 以下记号宏与底本完全一致（源 tex 第 10–24 行原样抽取，未改一字符）=====\n",
             MACROS + "\n\n", TAIL]
    for k in range(1, 9):
        parts.append("\\input{chunks/ch%02d}\n" % k)
    parts.append("\\input{refs}\n\n\\end{document}\n")
    out = "".join(parts)
    open(os.path.join(TEXDIR, "main.tex"), "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", os.path.join(TEXDIR, "main.tex"), len(out), "chars")


if __name__ == "__main__":
    main()
