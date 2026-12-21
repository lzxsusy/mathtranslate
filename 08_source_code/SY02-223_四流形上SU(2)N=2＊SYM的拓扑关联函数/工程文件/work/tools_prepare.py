#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-223: split the author TeX by source-line boundaries (L4 excerpts stay local).

Run from the project root or pass --project. The source archive is NOT committed.
"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

SRC_NAME = "2starUplane_v21arXiv.tex"

# id, first source line, last source line, section label (for contract + human navigation)
CHUNKS = [
    ("ch01", 255, 420, "§1 引言（上）：物理数学背景、四维流形、数据与数学定义"),
    ("ch02", 421, 570, "§1 引言（下）：u-平面积分、单值性、反常、结果与约定"),
    ("ch03", 571, 945, "§2 开头–§2.3：场内容、Seiberg–Witten 解、预势"),
    ("ch04", 946, 1261, "§2.5–§2.7：引力耦合与 Omega 背景、单值变换、耦合的变换"),
    ("ch05", 1262, 1487, "§2.8–§2.9：耦合 C 与 Jacobi 形式、三种非阿贝尔秩一理论的 S-对偶"),
    ("ch06", 1488, 1774, "§3.1–§3.3：四维流形与格、b2+ 奇数、Spin 与 Spinc 结构"),
    ("ch07", 1775, 1914, "§3.4：拓扑扭曲"),
    ("ch08", 1915, 2262, "§3.5–§3.6：与 Vafa–Witten 扭曲比较、瞬子与单极子模空间的虚拟维数"),
    ("ch09", 2263, 2580, "§3.7：N=2* 路径积分的局域化（Mathai–Quillen 形式与路径积分）"),
    ("ch10", 2581, 2972, "§4 开头–§4.4：一般扭曲有效拉氏量、与 Spinc 耦合、积去有质量模、通量求和"),
    ("ch11", 2973, 3320, "§4.5–§4.7：u-平面积分的表述、被积函数单值性、Nf=0 极限"),
    ("ch12", 3321, 3694, "§4.8–§4.10：可观测量、u-平面积分的正则化、Stokes 定理求值"),
    ("ch13", 3695, 4033, "§5 开头–§5.1：u-平面积分分析、各边界 u→∞ 与 ui 处的行为"),
    ("ch14", 4034, 4222, "§5.2：Phi^J_mu 的 S-对偶"),
    ("ch15", 4223, 4463, "§5.3：全纯反常"),
    ("ch16", 4464, 4723, "§5.4–§5.5：度规依赖与穿墙、吹胀公式"),
    ("ch17", 4724, 5112, "§6 开头–§6.2：特殊周期点 J、分解 Psi、奇数交形式下无穷远贡献"),
    ("ch18", 5113, 5417, "§6.3–§6.4：P2 的点可观测量、奇数交形式下 ui 的贡献"),
    ("ch19", 5418, 5804, "§6.5–§6.6：偶数交形式下特殊 J 的求值、有理曲面的 Vafa–Witten 配分函数回顾"),
    ("ch20", 5805, 5940, "§7 开头–§7.1：b2+>1 的 Seiberg–Witten 贡献、SW 不变量与穿墙"),
    ("ch21", 5941, 6310, "§7.2：Seiberg–Witten 贡献的确定"),
    ("ch22", 6311, 6679, "§7.3–§7.5：可观测量、S-对偶验证、约化到 Nf=0"),
    ("ch23", 6680, 6805, "§7.6：与 Göttsche–Kool–Nakajima–Williams 的比较"),
    ("ch24", 6806, 6944, "§8 开头–§8.1：推广到 class S 理论的鸟瞰、记号"),
    ("ch25", 6945, 7171, "§8.2–§8.3：一般 d=4,N=2 理论的拓扑扭曲、class S 的库仑分支积分"),
    ("ch26", 7172, 7489, "§8.4–§8.6：六维、四维与二维视角"),
    ("ch27", 7490, 7536, "§9 进一步开放问题 + 致谢"),
    ("ch28", 7537, 7919, "附录 A：模形式（Eisenstein 级数、Dedekind eta、Jacobi theta、Appell–Lerch 和、双模形式）"),
    ("ch29", 7920, 8213, "附录 B–C：Delta_phys 与 da/du 的推导；几乎复四维流形"),
    ("ch30", 8214, 8351, "附录 D：符号表"),
]

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--no-main", action="store_true")
    args = ap.parse_args()
    root = Path(args.project)
    work = root / "工程文件" / "work"
    src = (work / "arxiv_src" / SRC_NAME).read_text(encoding="utf-8")
    lines = src.splitlines()
    assert len(lines) >= 9419 and lines[251].strip() == r"\begin{document}"
    ex = work / "excerpts"
    ex.mkdir(exist_ok=True)
    plan = []
    for cid, a, b, topic in CHUNKS:
        text = "\n".join(lines[a - 1 : b]) + "\n"
        (ex / f"{cid}.tex").write_text(text, encoding="utf-8")
        plan.append({
            "id": cid,
            "tex_from": a,
            "tex_to": b,
            "section": topic,
            "chars": len(text),
            "tokens": len(text) // 4,
        })
    (work / "chunks.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {len(plan)} excerpts and chunks.json; source lines {plan[0]['tex_from']}..{plan[-1]['tex_to']}")

    # refs.tex: author's inline thebibliography, kept in English (verbatim, not L4 prose to translate).
    bib_a, bib_b = 8356, 9414
    assert lines[bib_a - 1].startswith(r"\providecommand{\href}") and lines[bib_b - 1].startswith(r"\end{thebibliography}")
    refs = "\n".join(lines[bib_a - 1 : bib_b]) + "\n"
    (root / "源码" / "refs.tex").write_text(refs, encoding="utf-8")
    print(f"refs.tex: {len(refs)} chars, {refs.count(chr(92)+'bibitem')} bibitems")
    if args.no_main:
        return

    # Reuse the author's macro definitions, replacing only the document class / front matter.
    macros = "\n".join(lines[52:157])  # source lines 53..157
    tikz_setup = "\n".join(lines[26:34])  # lines 27..34 (stretch key + drawloop)
    preamble = r"""\documentclass[11pt]{amsart}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage{amscd,amsmath,amssymb,amsfonts,xspace,mathrsfs,amsthm}
\usepackage{xcolor}
\let\normalcolor\relax
\usepackage{latexsym,slashed}
\usepackage{graphicx}
\usepackage{dsfont}
\usepackage{color}
\usepackage{longtable}
\usepackage{tikz-cd}
\tikzset{>=latex}
\tikzcdset{arrow style=tikz}
\usetikzlibrary{shapes.geometric,positioning}
\usetikzlibrary{bending}
\usetikzlibrary{shapes}
\usetikzlibrary{calc}
""" + tikz_setup + r"""
\usepackage{enumerate}
\usepackage[unicode,hidelinks]{hyperref}
\graphicspath{{figures/}}
""" + macros + r"""

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% SY02-223 中译本主文件（据 arXiv:2104.06492v1 作者源改造；公式与宏照录）
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% 作者源的三处旧式 \cal 字体开关；amsart 下显式提供等价别名。
\providecommand{\cal}[1]{\mathcal{#1}}
\makeatletter
\renewcommand{\proofname}{证明}
\renewcommand{\contentsname}{目录}
\renewcommand{\abstractname}{摘要}
\renewcommand{\figurename}{图}
\renewcommand{\tablename}{表}
\renewcommand{\refname}{参考文献}
\makeatother
\setlength{\emergencystretch}{6em}
\tolerance=5000
\allowdisplaybreaks[3]
\numberwithin{equation}{section} % JHEP3 原文按节编号（如 (2.56)、(6.25)、(A.12)）；amsart 须显式恢复
\raggedbottom
\AtBeginEnvironment{thebibliography}{\raggedright}
\linespread{1.2}

\title{四流形上 $SU(2)$、$\mathcal N=2^*$ SYM 的拓扑关联函数}
\author{Jan Manschot, Gregory W. Moore}
\address{都柏林圣三一学院数学系，爱尔兰都柏林；汉密尔顿数学研究所，爱尔兰都柏林}
\address{罗格斯大学新高能理论中心（NHETC）与物理和天文学系，美国新泽西州皮斯卡塔韦}
\date{}

\begin{document}
\raggedright
\maketitle
\begin{abstract}
\input{front/摘要}
\end{abstract}
\input{front/导读}
\tableofcontents
"""
    body = "\n".join(f"\\input{{chunks/{cid}}}" for cid, *_ in CHUNKS)
    maintex = preamble + body + "\n\\input{refs}\n\\end{document}\n"
    (root / "源码" / "main.tex").write_text(maintex, encoding="utf-8")
    print(f"main.tex: {len(maintex)} chars, {len(CHUNKS)} inputs")

if __name__ == "__main__":
    main()
