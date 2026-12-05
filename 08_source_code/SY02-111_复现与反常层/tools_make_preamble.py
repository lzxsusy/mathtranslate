# -*- coding: utf-8 -*-
"""SY02-111 施工脚本 A：从底本 LaTeX 源生成 源码/preamble.tex。

底本 Maxim-60-2.tex（arXiv:2512.22718v1）自带完整前导区（大量自定义宏），
数学完全依赖这些宏，所以整段保留；本脚本只做「中文化注入」：
  1) 去掉未安装且全文未用的 theoremref；
  2) hyperref 改到 ctex 之后加载（Unicode 书签/TOC 正常）；
  3) 注入 ctex(Fandol)、xcolor、\\zhnote、emergencystretch/tolerance；
  4) 定理环境名中文化（编号仍与 equation 共用，保持与原文 1.2.3 式编号一致）；
  5) \\AtBeginDocument 里改 \contentsname/\abstractname/\refname/\proofname/\@setdate 等。
用法：python tools_make_preamble.py
"""
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source", "tex", "Maxim-60-2.tex")
OUT = os.path.join(ROOT, "源码", "preamble.tex")

TEX = open(SRC, encoding="utf-8").read()
lines = TEX.split("\n")

# 取前导区：到 \begin{document} 之前
cut = next(i for i, ln in enumerate(lines) if "\\begin{document}" in ln)
head = "\n".join(lines[:cut])

# 1) theoremref 未安装且全文 0 处 \thref
head = head.replace("\\usepackage{theoremref}\n", "")
# 2) hyperref 后移
head = head.replace("\\usepackage{hyperref}\n", "")
# 3) 在 \usepackage{url} 后注入 ctex/xcolor
head = head.replace(
    "\\usepackage{url}\n",
    "\\usepackage{url}\n"
    "\\usepackage{xcolor}\n"
    "\\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}\n"
    "\\usepackage[unicode,bookmarksnumbered]{hyperref}\n",
)

# 4) 定理环境名中文化
rep = {
    r"\newtheorem{thm}[equation]{Theorem}": r"\newtheorem{thm}[equation]{定理}",
    r"\newtheorem{cor}[equation]{Corollary}": r"\newtheorem{cor}[equation]{推论}",
    r"\newtheorem{lem}[equation]{Lemma}": r"\newtheorem{lem}[equation]{引理}",
    r"\newtheorem{prop}[equation]{Proposition}": r"\newtheorem{prop}[equation]{命题}",
    r"\newtheorem{refo}[equation]{Reformulation}": r"\newtheorem{refo}[equation]{重述}",
    r"\newtheorem{definition}[equation]{Definition}": r"\newtheorem{definition}[equation]{定义}",
    r"\newtheorem{defi}[equation]{Definition}": r"\newtheorem{defi}[equation]{定义}",
    r"\newtheorem{reform}[equation]{Reformulation}": r"\newtheorem{reform}[equation]{重述}",
    r"\newtheorem{remark}[equation]{Remark}": r"\newtheorem{remark}[equation]{注}",
    r"\newtheorem{rem}[equation]{Remark}": r"\newtheorem{rem}[equation]{注}",
    r"\newtheorem{rems}[equation]{Remarks}": r"\newtheorem{rems}[equation]{注记}",
    r"\newtheorem{example}[equation]{Example}": r"\newtheorem{example}[equation]{例}",
    r"\newtheorem{ex}[equation]{Example}": r"\newtheorem{ex}[equation]{例}",
    r"\newtheorem{exas}[equation]{Examples}": r"\newtheorem{exas}[equation]{例}",
}
for a, b in rep.items():
    if a not in head:
        raise SystemExit("preamble 补丁失配: " + a)
    head = head.replace(a, b)

# 5) 中文排版注入（放在前导区末尾）
TAIL = r"""
% ================= SY02-111 中文化注入（不改任何数学） =================
\setlength{\emergencystretch}{6em}
\tolerance=5000
\hbadness=10000
\vbadness=10000
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}
\renewcommand{\proofname}{证明}
\renewcommand{\figurename}{图}
\renewcommand{\tablename}{表}
\renewcommand{\partname}{部分}
\renewcommand{\appendixname}{附录}
\renewcommand{\abstractname}{摘要}
\renewcommand{\refname}{参考文献}
\renewcommand{\contentsname}{目录}
\renewcommand{\indexname}{索引}

\makeatletter
\def\uppercasenonmath#1{}%
\AtBeginDocument{%
  \def\uppercasenonmath#1{}%
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{摘要}%
  \renewcommand{\refname}{参考文献}%
  \renewcommand{\figurename}{图}%
  \renewcommand{\tablename}{表}%
  \renewcommand{\proofname}{证明}%
  \def\@setdate{日期：\@date。}%

}
\makeatother
"""
head = head.rstrip() + "\n" + TAIL

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8", newline="\n").write(head + "\n")
print("[preamble]", OUT, len(head), "chars")
