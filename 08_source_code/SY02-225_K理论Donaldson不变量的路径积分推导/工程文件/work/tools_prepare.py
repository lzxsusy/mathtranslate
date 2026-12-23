#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-225：按作者 TeX 源码行切分译文块（L4 摘录与源文件只留本地，不入库）。

用法：python tools_prepare.py [--project 工程根] [--no-main]
正文块边界均取在 section/subsection/subsubsection 行；仅开头综述按段落边界拆为三块。
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

SRC_NAME = "K-DW.tex"

CHUNKS = [
    ("ch01", 216, 268, "§1 综述（一）：背景、K 理论 Donaldson 不变量、五维理论与其反常"),
    ("ch02", 270, 290, "§1 综述（二）：U-平面积分与超对称局域化两条路径"),
    ("ch03", 292, 336, "§1 综述（三）：局域化结果、谜题、开放方向与致谢"),
    ("ch04", 337, 544, "§2 未扭曲理论：五维 N=1 SYM、R^4×S^1 约化、真空模空间与预势"),
    ("ch05", 545, 776, "§2 低能有效预势、四维/五维极限、Seiberg–Witten 曲线与微分"),
    ("ch06", 777, 1008, "§2 模参数化、重要耦合、SW 几何的四维极限"),
    ("ch07", 1009, 1248, "§2 四维有效理论中的 BPS 态、耦合与周期、注记"),
    ("ch08", 1249, 1551, "§2 U-平面的对称性与单值性：各尖点"),
    ("ch09", 1552, 1678, "§2 电荷与 BPS 箭图、U-平面的模参数化"),
    ("ch10", 1679, 1834, "§3 X×S^1 上的部分拓扑扭曲"),
    ("ch11", 1835, 2117, "§4 部分扭曲理论的配分函数与 K 理论 Donaldson 不变量（上）"),
    ("ch12", 2118, 2278, "§4 背景通量诱导的线丛、反常抵消与注记"),
    ("ch13", 2279, 2449, "§4 配分函数及其他可观测量"),
    ("ch14", 2450, 2550, "§5 U-平面积分与扭曲理论的有效作用量"),
    ("ch15", 2551, 2808, "§5 被积函数、单值性与三种通量情形"),
    ("ch16", 2809, 3005, "§5 一形式对称性导致消失、U-平面积分的两种定义"),
    ("ch17", 3006, 3199, "§5 哪种定义正确、对 \\bar R 的独立性、形式求值与弱耦合穿墙"),
    ("ch18", 3200, 3374, "§5 强耦合尖点穿墙、CP^1×CP^1 特例与注记"),
    ("ch19", 3375, 3536, "§6 直接求值：X=CP^2、注记、与 Göttsche–Nakajima–Yoshioka 比较"),
    ("ch20", 3537, 3618, "§6 b_2^->0 的流形"),
    ("ch21", 3619, 3825, "§7 b_2^+>1 的 Seiberg–Witten 贡献、推导、全配分函数与比较"),
    ("ch22", 3826, 3993, "§8 E_1 超共形场论在 X×S^1 的路径积分：U-平面与 CP^2 求值"),
    ("ch23", 3994, 4103, "§8 E_1 理论的穿墙与 Seiberg–Witten 贡献"),
    ("ch24", 4104, 4389, "§9 超对称局域化：环面 Kähler 曲面上的超对称与扭曲"),
    ("ch25", 4390, 4575, "§9 BPS 构型、局域化设置"),
    ("ch26", 4576, 4747, "§9 化为有限维积分、被积函数奇点结构与正则化、微扰贡献"),
    ("ch27", 4748, 5000, "§9 瞬子贡献、全配分函数、非等变极限与注记"),
    ("ch28", 5001, 5211, "§9 围道与穿墙"),
    ("ch29", 5212, 5410, "§9 从环面局域化到 U-平面积分"),
    ("ch30", 5411, 5479, "§9 谜题"),
    ("ch31", 5480, 5722, "§9 CP^2 的等变局域化与示例展开"),
    ("ch32", 5723, 5788, "§10 展望：其他五维理论、含物质理论、六维理论、数学对应与物理对偶；转入附录"),
    ("ch33", 5789, 6106, "附录 A 旋量约定"),
    ("ch34", 6107, 6298, "附录 B 模形式：Jacobi theta 级数与 Appell–Lerch 和"),
    ("ch35", 6299, 6370, "附录 C 四维 N=2 SU(2) SYM 的 Seiberg–Witten 解"),
    ("ch36", 6371, 6442, "附录 D 序参量 U 的精确结果"),
    ("ch37", 6443, 6521, "附录 E 多对数"),
    ("ch38", 6522, 6793, "附录 F CP^2 的 K 理论 Donaldson 不变量：从 Göttsche–Nakajima–Yoshioka 到 U-平面求值"),
    ("ch39", 6794, 6897, "附录 G 尖点附近的展开"),
    ("ch40", 6898, 7006, "附录 H 单极子方程"),
    ("ch41", 7007, 7382, "附录 I 环面几何：锥与扇、构造、环面作用、除子"),
    ("ch42", 7383, 7610, "附录 I 通量与 CP^2 示例"),
    ("ch43", 7611, 7801, "附录 J 环面局域化与 K 理论瞬子配分函数"),
    ("ch44", 7802, 8048, "附录 K 五维 SU(2) Nekrasov 配分函数的性质：极点与零点"),
    ("ch45", 8049, 8561, "附录 K 五维 SU(2) 深奥对偶与留数约化：留数性质"),
    ("ch46", 8562, 8872, "附录 K 留数约化：对所有极点的求和、对半数极点的求和"),
    ("ch47", 8873, 9087, "附录 K 留数约化：插入 Heaviside 阶跃函数"),
    ("ch48", 9088, 9281, "附录 L Ω-背景下的超对称量子力学"),
    ("ch49", 9282, 9316, "附录 M Donaldson μ-映射"),
]

BIB_FILE = "K-DW.bbl"
FIGURES = [
    "5d-4d.png",
    "FUNDAMENTALDOMAIN2bb.pdf",
    "fundgamma04.pdf",
    "fundgammaFRCG.pdf",
    "fundgammaFRv3.pdf",
    "UplaneMonodromy.pdf",
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--no-main", action="store_true")
    args = ap.parse_args()
    root = Path(args.project).resolve()
    work = root / "工程文件" / "work"
    src = work / "arxiv_src" / SRC_NAME
    lines = src.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 9320 and lines[202].strip() == r"\begin{document}"
    # 验证分块首尾相接且不越出正文，不覆盖参考文献。
    prev = 215
    for cid, a, b, _ in CHUNKS:
        assert a <= b and a == prev + 1 or (a == 270 and prev == 268) or (a == 292 and prev == 290)
        prev = b
    assert prev == 9316
    ex = work / "excerpts"
    ex.mkdir(exist_ok=True)
    plan = []
    for cid, a, b, topic in CHUNKS:
        text = "\n".join(lines[a - 1 : b]) + "\n"
        (ex / f"{cid}.tex").write_text(text, encoding="utf-8")
        plan.append(
            {
                "id": cid,
                "tex_from": a,
                "tex_to": b,
                "section": topic,
                "chars": len(text),
                "tokens": len(text) // 4,
            }
        )
    (work / "chunks.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"wrote {len(plan)} excerpts and chunks.json; source lines {plan[0]['tex_from']}..{plan[-1]['tex_to']}")

    # 参考文献：作者提供的 .bbl 含 203 条，保持原貌（不翻译文献条目）。
    bib = (work / "arxiv_src" / BIB_FILE).read_text(encoding="utf-8")
    assert bib.count(r"\bibitem") == 203 and r"\end{thebibliography}" in bib
    (root / "源码" / "refs.tex").write_text(bib, encoding="utf-8")
    print(f"refs.tex: {len(bib)} chars, {bib.count(chr(92)+'bibitem')} bibitems")

    figdir = root / "源码" / "figures"
    figdir.mkdir(exist_ok=True)
    for name in FIGURES:
        shutil.copy2(work / "arxiv_src" / name, figdir / name)
    print(f"figures: {len(FIGURES)}")
    if args.no_main:
        return

    # 复用作者宏（源行 21–172）；doc class 换为 amsart+ctex，标题与正文由译文接管。
    macros = "\n".join(lines[20:172])
    preamble = r"""\documentclass[a4paper,11pt]{amsart}
\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\usepackage{amsfonts,mathrsfs,amsthm,textcomp,dsfont,esint,array,multirow,mathtools,bbm,slashed,xcolor,tikz}
\usepackage[mathscr]{euscript}
\usepackage[all,2cell]{xy}
\usepackage{graphicx}
\usepackage{tikz-cd}
\usetikzlibrary{shapes.geometric,positioning,bending,shapes,calc,arrows.meta}
\usepackage{enumerate}
\usepackage[unicode,hidelinks]{hyperref}
\graphicspath{{figures/}}
\allowdisplaybreaks
\setcounter{tocdepth}{3}
""" + macros + r"""

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% SY02-225 中译本主文件（据 arXiv:2509.23042v1 作者源改造；宏与公式照录）
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% 旧式 \cal 字体开关在 amsart 下显式给等价别名。
\providecommand{\cal}[1]{\mathcal{#1}}
\providecommand{\acknowledgments}{\section*{致谢}}
% 原 JHEP 的 \paragraph 是段首粗体小标题；amsart 的实现依赖未定义的 toc 缩进计数器。
\renewcommand{\paragraph}[1]{\par\medskip\noindent\textbf{#1}\quad}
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
\numberwithin{equation}{section} % JHEP3 原文按节编号；amsart 下显式恢复
\numberwithin{figure}{section}
\numberwithin{table}{section}
\raggedbottom
\AtBeginEnvironment{thebibliography}{\raggedright}
\linespread{1.2}

\title{K 理论 Donaldson 不变量的路径积分推导}
\author{Heeyeon Kim, Jan Manschot, Gregory W. Moore, Runkai Tao, Xinyu Zhang}
\address{韩国科学技术院（KAIST）物理系，大田；都柏林圣三一学院数学系与 Hamilton 数学研究所；罗格斯大学 NHETC 与物理和天文学系；浙江大学物理学院浙江近代物理中心}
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
