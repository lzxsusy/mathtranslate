# -*- coding: utf-8 -*-
r"""拼装 源码/main.tex：中文版式前导区 + 题名/作者/单位/摘要/关键词/原题题注 + 目录 + 六个译块 + 参考文献。

底本为 2016 年 amsart 单栏旧稿（9 页）；中文可读版改用 article + ctex(Fandol)、A4、11pt、
2.5cm 边距。节号沿用底本的 1–3（§1 概述、§2 各篇贡献、§3 全卷结构）；原文有 Contents，
故保留 \tableofcontents。\volcite{PZ} 等 17 键在导言展开为 \cite{ContributionXX}。
参考文献由 tools_make_refs.py 从 SU.bbl 生成。
"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEXDIR = os.path.join(ROOT, "源码")
WORK = os.path.join(ROOT, "工程文件", "work")
os.makedirs(TEXDIR, exist_ok=True)

PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,amsfonts}
\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{url}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage[margin=2.5cm]{geometry}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black}

\setlength{\emergencystretch}{6em}
\tolerance=5000
\raggedbottom
\allowdisplaybreaks[1]
\linespread{1.15}

% 译注：蓝色脚注；\ifhmode\nobreak\fi 防注码单独成行
\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}

% 脚注用不齐右行：原文脚注含两条长 URL，避免 Underfull hbox（仅排版，不改文字）
\let\SYoldfootnote\footnote
\renewcommand{\footnote}[1]{\SYoldfootnote{\raggedright #1}}

% 底本 header.tex 的引用宏：单篇贡献按 Contribution 键展开为 [1]–[17]
\newcommand{\volcite}[1]{\cite{Contribution#1}}

\renewcommand{\refname}{参考文献}
"""

TITLE = r"""\begin{document}

\thispagestyle{plain}

\begin{center}
{\LARGE\bfseries 量子场论中的局部化技术}\\[5pt]
{\large\itshape Localization techniques in quantum field theories}\\[9pt]
{\normalsize Vasily Pestun$^{1}$, Maxim Zabzine$^{2}$, Francesco Benini$^{3,4}$, Tudor Dimofte$^{5}$,\\
Thomas T. Dumitrescu$^{6}$, Kazuo Hosomichi$^{7}$, Seok Kim$^{8}$, Kimyeong Lee$^{9}$,\\
Bruno Le Floch$^{10}$, Marcos Mari{\~n}o$^{11}$, Joseph A. Minahan$^{2}$, David R. Morrison$^{12}$,\\
Sara Pasquetti$^{13}$, Jian Qiu$^{2,14,15}$, Leonardo Rastelli$^{16}$, Shlomo S. Razamat$^{17}$,\\
Silvu S. Pufu$^{18}$, Yuji Tachikawa$^{19}$, Brian Willett$^{20}$, Konstantin Zarembo$^{21,2}$}\\[6pt]
{\fontsize{8.4}{9.9}\selectfont
\begin{minipage}{0.96\textwidth}
\raggedright
$^{1}$Institut des Hautes \'Etudes Scientifique, France\\
$^{2}$Department of Physics and Astronomy, Uppsala University, Sweden\\
$^{3}$International School for Advanced Studies (SISSA), via Bonomea 265, 34136 Trieste, Italy\\
$^{4}$Blackett Laboratory, Imperial College London, London SW7 2AZ, United Kingdom\\
$^{5}$Perimeter Institute for Theoretical Physics, 31 Caroline St. N, Waterloo, ON N2J 2Y5, Canada; (on leave) Department of Mathematics, University of California, Davis, CA 95616, USA\\
$^{6}$Department of Physics, Harvard University, Cambridge, MA 02138, USA\\
$^{7}$Department of Physics, National Taiwan University, Taipei 10617, Taiwan\\
$^{8}$Department of Physics and Astronomy \& Center for Theoretical Physics, Seoul National University, Seoul 151-747, Korea\\
$^{9}$School of Physics, Korea Institute for Advanced Study, Seoul 130-722, Korea\\
$^{10}$Princeton Center for Theoretical Science, Princeton University, Princeton, NJ 08544, USA\\
$^{11}$D\'epartement de Physique Th\'eorique et Section de Math\'ematiques, Universit\'e de Gen\`eve, Gen\`eve, CH-1211 Switzerland\\
$^{12}$Departments of Mathematics and Physics, University of California, Santa Barbara, Santa Barbara, CA 93106 USA\\
$^{13}$Dipartimento di Fisica, Universit\`a di Milano-Bicocca, Piazza della Scienza 3, I-20126 Milano, Italy\\
$^{14}$Max-Planck-Institut f\"ur Mathematik, Vivatsgasse 7, 53111 Bonn, Germany\\
$^{15}$Department of Mathematics, Uppsala University, Box 480, SE-75106 Uppsala, Sweden\\
$^{16}$C. N. Yang Institute for Theoretical Physics, Stony Brook University, Stony Brook, NY 11794-3840, USA\\
$^{17}$Department of Physics, Technion, Haifa, 32000, Israel\\
$^{18}$Joseph Henry Laboratories, Princeton University, Princeton, NJ 08544, USA\\
$^{19}$Kavli Institute for the Physics and Mathematics of the Universe, University of Tokyo, Kashiwa, Chiba 277-8583, Japan\\
$^{20}$KITP/UC Santa Barbara\\
$^{21}$Nordita, KTH Royal Institute of Technology and Stockholm University, Roslagstullsbacken 23, SE-106 91 Stockholm, Sweden
\end{minipage}}
\end{center}

\begin{abstract}
本文是量子场论中的局部化技术专卷的前言。文中概述各篇贡献，并讨论它们之间的相互关系。
\end{abstract}

\noindent{\small\textbf{关键词：}局部化；超对称规范理论；配分函数；等变上同调；超对称指标；AGT 对应；全纯块；'t~Hooft 极限；AdS/CFT 对应；M 理论}

\noindent{\small 原题：\emph{Localization techniques in quantum field theories}；arXiv:1608.02952v5 [hep-th]，2016-10-13；底本 9 页（PDF 页 = 印刷页）；作者 20 人、单位 21 个。}

\tableofcontents

"""


def main():
    parts = [PREAMBLE, TITLE]
    for k in range(1, 7):
        parts.append("\\input{chunks/ch%02d}\n" % k)
    parts.append("\\addcontentsline{toc}{section}{参考文献}\n\\input{refs}\n\\end{document}\n")
    out = "".join(parts)
    io.open(os.path.join(TEXDIR, "main.tex"), "w", encoding="utf-8", newline="\n").write(out)
    print("wrote", os.path.join(TEXDIR, "main.tex"), len(out), "chars")


if __name__ == "__main__":
    main()
