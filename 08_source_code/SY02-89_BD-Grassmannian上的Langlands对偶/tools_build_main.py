# -*- coding: utf-8 -*-
"""拼 源码/main.tex：原前导区 + ctex 中文化 + 中文封面/摘要 + 18 块 + 参考文献。

用法：python tools_build_main.py
"""
import os
import re
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码", "源文", "satake.tex")
OUT = os.path.join(ROOT, "源码", "main.tex")
BBL_SRC = os.path.join(ROOT, "源码", "源文", "satake.bbl")
BBL_DST = os.path.join(ROOT, "源码", "satake.bbl")
BIB_TEX = os.path.join(ROOT, "源码", "satake_bib.tex")

ABSTRACT = r"""本文用 Langlands 对偶的语言，计算 Beilinson--Drinfeld Grassmann 簇上若干等变层范畴。作为其中一个结果，我们得到因子化的导出几何 Satake 定理；更一般地，我们计算该 Grassmann 簇上层之 Jacquet 模中无分歧向量的范畴类比。在所有这些情形中，谱侧范畴都涉及与 Langlands 对偶群相关的因子化代数的因子化模。"""

THEOREM_NAMES = [
    (r"\newtheorem{theorem}{Theorem}[subsection]", r"\newtheorem{theorem}{定理}[subsection]"),
    (r"\newtheorem{lemma}[theorem]{Lemma}", r"\newtheorem{lemma}[theorem]{引理}"),
    (r"\newtheorem{conjecture}[theorem]{Conjecture}", r"\newtheorem{conjecture}[theorem]{猜想}"),
    (r"\newtheorem{corollary}{Corollary}[theorem]", r"\newtheorem{corollary}{推论}[theorem]"),
    (r"\newtheorem{proposition}[theorem]{Proposition}", r"\newtheorem{proposition}[theorem]{命题}"),
    (r"\newtheorem{rem}[theorem]{Remark}", r"\newtheorem{rem}[theorem]{注}"),
    (r"\newtheorem{example}[theorem]{Example}", r"\newtheorem{example}[theorem]{例}"),
    (r"\newtheorem{definition}[theorem]{Definition}", r"\newtheorem{definition}[theorem]{定义}"),
]


def main():
    raw = open(SRC, encoding="utf-8", errors="replace").read().replace("\r\n", "\n").replace("\r", "\n")
    lines = raw.split("\n")
    try:
        k = next(i for i, ln in enumerate(lines) if ln.strip().startswith(r"\begin{document}"))
    except StopIteration:
        raise SystemExit("找不到 \\begin{document}")
    preamble = "\n".join(lines[:k])
    # 去掉原有的 title/author/date（它们在 begin{document} 之后，这里其实不在 preamble，保险处理）
    preamble = re.sub(r"(?m)^\\title\{.*?\}\s*$", "", preamble)
    preamble = re.sub(r"(?m)^\\author\{.*?\}\s*$", "", preamble)
    preamble = re.sub(r"(?m)^\\date\{.*?\}\s*$", "", preamble)

    # ctex：紧跟在 documentclass 之后
    preamble = re.sub(r"(\\documentclass(?:\[[^\]]*\])?\{[^}]*\})",
                      r"\1\n\\usepackage[fontset=fandol,scheme=chinese]{ctex}", preamble, count=1)
    # \textup 在 xymatrix 单元格里会让 xy 崩；只改前导区
    preamble = preamble.replace(r"\textup{", r"\mathrm{")
    for old, new in THEOREM_NAMES:
        if old not in preamble:
            print("!! 未找到定理声明:", old)
        preamble = preamble.replace(old, new)
    # 中英混排断行
    preamble += "\n\\setlength{\\emergencystretch}{3em}\n\\tolerance=5000\n"
    preamble += "\\newcommand{\\zhnote}[1]{\\footnote{\\textcolor{blue!50!black}{【译注】#1}}}\n"

    body = []
    body.append(r"\begin{document}")
    body.append(r"\renewcommand{\MakeUppercase}[1]{#1}")
    body.append(r"\title[BD Grassmann 簇上的 Langlands 对偶]{Beilinson--Drinfeld Grassmann 簇上的 Langlands 对偶}")
    body.append(r"\author{Justin Campbell \and Sam Raskin}")
    body.append(r"\date{2026 年 12 月}")
    body.append(r"\makeatletter\def\@setdate{日期：\@date。}\makeatother")
    body.append(r"\renewcommand{\uppercasenonmath}[1]{}")
    body.append(r"\maketitle")
    body.append(r"\newenvironment{cnabstract}{\begin{center}{\bfseries 摘要}\end{center}\begin{quotation}\small}{\end{quotation}}")
    body.append(r"\begin{cnabstract}")
    body.append(ABSTRACT)
    body.append(r"\end{cnabstract}")
    body.append(r"\renewcommand{\contentsname}{目录}")
    body.append(r"\renewcommand{\refname}{参考文献}")
    body.append(r"\renewcommand{\proofname}{证明}")
    body.append(r"\renewcommand{\figurename}{图}")
    body.append(r"\renewcommand{\tablename}{表}")
    body.append(r"\setcounter{tocdepth}{1}")
    body.append(r"\tableofcontents")
    body.append("")
    for i in range(1, 19):
        body.append(r"\input{chunks/ch%02d}" % i)
        body.append("")
    body.append(r"\input{satake_bib.tex}")
    body.append(r"\end{document}")
    body.append("")

    open(OUT, "w", encoding="utf-8", newline="\n").write(preamble + "\n" + "\n".join(body))
    if os.path.exists(BBL_SRC):
        shutil.copyfile(BBL_SRC, BBL_DST)
        shutil.copyfile(BBL_SRC, BIB_TEX)
    print("写出", OUT, len(open(OUT, encoding="utf-8").read()), "字符")
    print("bbl:", os.path.exists(BBL_DST), "bib.tex:", os.path.exists(BIB_TEX))


if __name__ == "__main__":
    main()
