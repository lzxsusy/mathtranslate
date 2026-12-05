#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""装配篇二（SY02-107）的 main.tex。

用法：
    python tools_build_main.py src      # 用 <id>.src.txt 做结构验证
    python tools_build_main.py trans    # 用 <id>.tex 译文（默认）

产物：源码/main.tex（单篇：题名页 + 体例说明 + 目录 + 正文 + 参考文献）。
宏块与参考文献：源码/macros_B.tex、源码/refs_B.tex。
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码")
CH = os.path.join(SRC, "chunks")

MODE = (sys.argv[1] if len(sys.argv) > 1 else "trans").lower()

# ---------------------------------------------------------------- 本篇配置
TITLE_ZH = "Shtukas 上的特殊闭链与范畴迹"
TITLE_EN = "Special Cycle on Shtukas and Categorical Trace"
AUTHORS = "王志宇（Zeyu Wang）"
SOURCE_LINE = "底本：arXiv:2509.05526v1（61 页）"
SERIES = "数译·几何 Langlands 系列"
MACROS = "macros_B"
REFS = "refs_B"
TOCDEPTH = 2
NOTE = (
    "本篇是 Zeyu Wang 的《Special Cycle on Shtukas and Categorical Trace》"
    "（arXiv:2509.05526v1）的中文译本。体例说明如下。其一，数学内容一律照录底本，公式、编号、环境、"
    "图与参考文献条目均不作改动；仅译正文散文、节标题、定理与图的标题文字，以及 "
    "\\texttt{\\textbackslash text\\{\\}}、\\texttt{\\textbackslash emph\\{\\}} 内的说明性英文。"
    "其二，\\emph{Shtuka}、\\emph{oper}、\\emph{parahoric} 等尚无通行中译的术语保留原文。"
    "其三，人名与机构名首次出现时附原文，其后从简。其四，译者所加之说明以【译注】标出，作蓝色脚注，"
    "每条注明其在底本中的位置（节号与页码）。其五，本篇沿用底本的按节编号（定理 2.1、4.3 等）。"
)

PREAMBLE = r"""\documentclass[11pt]{amsart}
\usepackage{amsmath,amssymb,amsthm,mathrsfs}
\usepackage{enumerate}
\usepackage{framed}
\usepackage{adjustbox}
\usepackage{xspace}
\usepackage{graphicx}
\usepackage{tikz}
\usetikzlibrary{matrix,arrows,calc,decorations.pathmorphing,decorations.markings,positioning,patterns}
\usepackage{tikz-cd}
\usepackage{amsrefs}
\usepackage{xy}
\usepackage{array}
\usepackage{booktabs}
\usepackage{multirow}
\usepackage{makecell}
\usepackage{verbatim}
\usepackage{url}
\usepackage{xcolor}
\usepackage{hyperref}
\hypersetup{hidelinks}
\usepackage{geometry}
\geometry{margin=1in}
\usepackage[UTF8,fontset=windows,scheme=chinese]{ctex}
\emergencystretch=12em
\tolerance=5000
\allowdisplaybreaks[2]
\vfuzz=3pt
\hfuzz=0.5pt
\raggedbottom
\sloppy
\synctex=1
\subjclass[2020]{14D24,20G25,22E50,22E67}

% ---------------- 译注：蓝色脚注
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue}{【译注】#1}}}

% ---------------- 全卷格式（必须放在 \AtBeginDocument 里，ctex 会稍后才定义这些名字）
\makeatletter
\AtBeginDocument{%
  \let\uppercasenonmath\@empty
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{摘要}%
  \renewcommand{\refname}{参考文献}%
  \renewcommand{\proofname}{证明}%
  \renewcommand{\figurename}{图}%
  \renewcommand{\tablename}{表}%
  \renewcommand{\datename}{日期：}%
  \def\@setdate{\datename\ \@date}%
}
\makeatother
\usepackage{newunicodechar}
\newunicodechar{θ}{\ensuremath{\theta}}
\newunicodechar{Θ}{\ensuremath{\Theta}}
%% 把 ASCII 括号/方括号的数学码还原到标准字体族（否则依赖某个未绑定的符号字体族）
\AtBeginDocument{\mathcode`\("4028 \mathcode`\)"5029 \mathcode`\["405B \mathcode`\]"505D}
\begin{document}
\pagestyle{plain}
%% ============ 题名页 ============
\thispagestyle{empty}%
\begin{center}
\vspace*{1.6cm}
{\LARGE\bfseries """ + TITLE_ZH + r"""\par}
\vspace{1.2cm}
{\large """ + TITLE_EN + r"""\par}
\vspace{1.2cm}
{\large """ + SERIES + r"""\par}
\vspace{2.2cm}
{\large """ + AUTHORS + r"""\par}
\vspace{0.6cm}
{\normalsize """ + SOURCE_LINE + r"""\par}
\vfill
{\small \today\par}
\end{center}
\newpage
\pagenumbering{roman}
\section*{体例说明}
""" + NOTE + r"""
\newpage
\tableofcontents
\newpage
\pagenumbering{arabic}
"""


def main():
    chunks = json.load(open(os.path.join(ROOT, "工程文件", "work", "chunks.json"), encoding="utf-8"))
    ids = sorted(c["id"] for c in chunks)
    ext = ".src.txt" if MODE == "src" else ".tex"
    body = [cid for cid in ids if cid != "a09"]  # 只有 A 篇的 a09 是参考文献块
    missing = [c for c in body if not os.path.exists(os.path.join(CH, c + ext))]
    if missing:
        print("警告：缺文件", missing[:5])

    out = [PREAMBLE]
    out.append(r"\begingroup")
    out.append(r"\setcounter{section}{0}")
    out.append(r"\setcounter{equation}{0}")
    out.append(r"\setcounter{tocdepth}{%d}" % TOCDEPTH)
    out.append(r"\input{" + MACROS + "}")
    for cid in body:
        out.append(r"\input{chunks/" + cid + ext + "}")
    out.append(r"\input{" + REFS + "}")
    out.append(r"\endgroup")
    out.append(r"\end{document}")
    open(os.path.join(SRC, "main.tex"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("main.tex 已生成（%s 模式）：%d 块 + 参考文献" % (MODE, len(body)))


if __name__ == "__main__":
    main()
