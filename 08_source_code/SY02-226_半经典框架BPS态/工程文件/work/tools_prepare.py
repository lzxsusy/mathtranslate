#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-226：按作者 TeX 源码行切分 Moore–Royston–Van den Bleeken 论文的译文块。

用法：python tools_prepare.py [--project 工程根] [--no-main]
L4 原文只读自 work/arxiv_src/；excerpts/、pages/、fulltext.txt 等均不入仓。
正文块首尾相接覆盖作者源正文；不切坏环境（切点均在顶层空行/标题处）。
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

SRC_NAME = "MRVframedP3v2.tex"
BIB_FILE = "MRVframedP3v2.bbl"
STYLE_FILE = "jheppub.sty"
FIGURES = ["pic1.pdf", "fig1.pdf", "fig2.pdf", "fig3.pdf", "CDcoords.pdf"]

CHUNKS = [
    ("ch01", 384, 406, "§1 引言：带框 BPS 态的物理背景、问题与主张"),
    ("ch02", 407, 461, "§1.1 本文工作 + §1.2 全文结构导览"),
    ("ch03", 462, 616, "§2 引言 + §2.1 ζ 型线缺陷"),
    ("ch04", 617, 689, "§2.2 带框 BPS 态"),
    ("ch05", 690, 799, "§2.3 原味真空结构、BPS 谱与低能有效理论"),
    ("ch06", 800, 899, "§2.4 红外线缺陷"),
    ("ch07", 900, 1001, "§2.5 带框 BPS 指标、保护自旋特征标与（无）奇异态"),
    ("ch08", 1002, 1083, "§2.6 核心–halo 图像与带框穿墙"),
    ("ch09", 1084, 1253, "§2.7 弱耦合展开 + §3 引言 + §3.1 哈密顿量与电磁荷"),
    ("ch10", 1254, 1451, "§3.2 经典 BPS 界与 BPS 场构型"),
    ("ch11", 1452, 1627, "§3.3 奇异与原味单极子模空间 + §3.3.1 维数与超凯勒结构"),
    ("ch12", 1628, 1792, "§3.3.2 来自对称性的等距 + §3.3.3 三全纯 U(1) 与 G-映射"),
    ("ch13", 1793, 1923, "§3.3.4 周期等距与原味模空间的分解（上）"),
    ("ch14", 1924, 2009, "§3.3.4 周期等距与原味模空间的分解（下）"),
    ("ch15", 2010, 2198, "§3.4 经典双荷子、束缚态半径与穿墙 + §3.4.1 带框构型空间 + §3.4.2 原味构型空间"),
    ("ch16", 2199, 2228, "§3.4.3 经典束缚态半径与经典穿墙 + §4 引言"),
    ("ch17", 2229, 2280, "§4.1 半经典展开与模空间近似（上）"),
    ("ch18", 2281, 2348, "§4.1 半经典展开与模空间近似（下）"),
    ("ch19", 2349, 2470, "§4.2 费米子零模 + §4.2.1 玻色与费米零模间的四元数映射 + §4.3 引言"),
    ("ch20", 2471, 2675, "§4.3.1 集体坐标拟设 + §4.3.2 集体坐标超对称 + §4.3.3 相空间结构与哈密顿量"),
    ("ch21", 2676, 2905, "§4.3.4 集体坐标 SU(2)_R 对称性 + §4.3.5 靶空间等距：电荷与角动量"),
    ("ch22", 2906, 3089, "§4.4 量子化"),
    ("ch23", 3090, 3179, "§4.5 半经典分析与低能分析的比较"),
    ("ch24", 3180, 3274, "§4.6 带框 BPS 态空间的半经典识别"),
    ("ch25", 3275, 3454, "§4.7 原味 BPS 态空间的半经典识别（上）"),
    ("ch26", 3455, 3556, "§4.7 原味 BPS 态空间的半经典识别（下）"),
    ("ch27", 3557, 3642, "§5 应用引言 + §5.1 特殊轨迹上的完整带框 BPS 谱 + §5.2 引言"),
    ("ch28", 3643, 3778, "§5.2.1 经由旋量"),
    ("ch29", 3779, 3891, "§5.2.2 经由 (0,*) 形式"),
    ("ch30", 3892, 3933, "§5.2.3 作为共轭 ∂bar 算子的 Q"),
    ("ch31", 3934, 4016, "§5.3 保护自旋特征标与 Dirac 算子的指标特征标（上）"),
    ("ch32", 4017, 4174, "§5.3 保护自旋特征标与 Dirac 算子的指标特征标（下）"),
    ("ch33", 4175, 4334, "§6 原味示例：|γ_m|=2 的束缚态引言 + §6.1 单极子模空间"),
    ("ch34", 4335, 4547, "§6.2 由 Dirac 核读谱与穿墙 + §6.3 与低能有效理论比较"),
    ("ch35", 4548, 4675, "§7 带框示例：su(2) SYM 中的奇异单极子引言 + §7.1 su(2) 理论中的带框 BPS 态（上）"),
    ("ch36", 4676, 4814, "§7.1 su(2) 理论中的带框 BPS 态（下）"),
    ("ch37", 4815, 5017, "§7.2 Blair–Cherkis–Durcan 单极子及其模空间 + §7.3 由 Dirac 核读谱与穿墙"),
    ("ch38", 5018, 5176, "§7.4 |γ̃_m|=2 流形上 Dirac 核的预言 + §7.5 电墙、热带标签与磁反墙 + §8 展望"),
    ("ch39", 5177, 5432, "致谢 + 附录 A N=2 超对称记号与约定 + A.1 实变量与 R 超对称 + 附录 B 引言 + B.1 UV 缺陷与边界项"),
    ("ch40", 5433, 5707, "附录 B.2 r^{-1/2} 次主导行为的缺陷可容许性 + B.3 原味加缺陷作用量的 R 超对称不变性"),
    ("ch41", 5708, 5797, "附录 B.4 红外缺陷与边界项 + 附录 C 单极子模空间补充材料引言"),
    ("ch42", 5798, 6134, "附录 C.1 单极子模空间的嵌入 + C.2 规范诱导的覆叠变换与同态 μ"),
    ("ch43", 6135, 6374, "附录 C.3 ker μ 的基与对偶基"),
    ("ch44", 6375, 6519, "附录 D 带缺陷的集体坐标展开 + 附录 E 经由 (0,*) 形式量子化的细节引言"),
    ("ch45", 6520, 6761, "附录 E.1 基本定义 + E.2 R 对称算子 + E.3 Killing 向量对应算子 + E.3.1 三全纯 Killing 向量与电荷算子"),
    ("ch46", 6762, 6942, "附录 E.3.2 空间旋转 Killing 向量与角动量 + E.4 超荷 + 附录 F 弱耦合引理引言"),
    ("ch47", 6943, 7163, "附录 F.1 原味情形 + F.2 带框情形 + 附录 G Taub–NUT 上 G-扭曲 Dirac 算子的零模引言"),
    ("ch48", 7164, 7403, "附录 G.1 Taub–NUT 几何 + G.2 扭曲 Dirac 算子的零模 + G.3 零模谱总结与物理解释 + 附录 H 引言"),
    ("ch49", 7404, 7711, "附录 H.1 经由（半）超多重态墙的带框穿墙 + H.2 su(2) SYM 情形 + H.2.1 y=1 的穿墙恒等式"),
    ("ch50", 7712, 7838, "附录 H.2.2 任意 y 的穿墙恒等式"),
    ("ch51", 7839, 8113, "附录 I 符号与记号总表"),
]

BODY_START = 384
BODY_END = 8113


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--no-main", action="store_true")
    args = ap.parse_args()
    root = Path(args.project).resolve()
    work = root / "工程文件" / "work"
    src = work / "arxiv_src" / SRC_NAME
    lines = src.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 8122 and lines[377].strip() == r"\begin{document}"
    prev = BODY_START - 1
    for cid, a, b, _ in CHUNKS:
        assert a == prev + 1 and a <= b, (cid, a, prev)
        prev = b
    assert prev == BODY_END, prev
    ex = work / "excerpts"
    ex.mkdir(exist_ok=True)
    plan = []
    for cid, a, b, topic in CHUNKS:
        text = "\n".join(lines[a - 1 : b]) + "\n"
        (ex / f"{cid}.tex").write_text(text, encoding="utf-8")
        plan.append({"id": cid, "tex_from": a, "tex_to": b, "section": topic, "chars": len(text), "tokens": len(text) // 2})
    (work / "chunks.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote %d excerpts and chunks.json; source lines %d..%d; chars %d" % (len(plan), plan[0]["tex_from"], plan[-1]["tex_to"], sum(c["chars"] for c in plan)))

    # 参考文献：作者提供的 .bbl 含 170 条，保持原貌（不翻译文献条目）。
    bib = (work / "arxiv_src" / BIB_FILE).read_text(encoding="utf-8")
    assert bib.count(r"\bibitem") == 170 and r"\end{thebibliography}" in bib
    (root / "源码" / "refs.tex").write_text(bib, encoding="utf-8")
    print("refs.tex: %d chars, %d bibitems" % (len(bib), bib.count(r"\bibitem")))

    figdir = root / "源码" / "figures"
    figdir.mkdir(exist_ok=True)
    for name in FIGURES:
        shutil.copy2(work / "arxiv_src" / name, figdir / name)
    shutil.copy2(work / "arxiv_src" / STYLE_FILE, root / "源码" / STYLE_FILE)
    print("figures: %d; style copied" % len(FIGURES))
    if args.no_main:
        return

    # 保留作者全部数学宏与排版设置；仅做 XeLaTeX/中文适配，题名摘要作者区重写。
    pre = lines[:353]
    assert pre[1].strip() == r"\pdfoutput=1" and pre[2].strip() == r"\usepackage{jheppub}"
    pre[1] = "% \\pdfoutput=1 % XeLaTeX 不使用此 pdfTeX 开关（SY02-226 适配）"
    pre[2] = "\\usepackage[no-math]{fontspec}\n\\usepackage[UTF8,fontset=windows,scheme=chinese]{ctex}\n\\usepackage{jheppub}"
    preamble = "\n".join(pre) + r"""

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
%% SY02-226 中译本主文件（据 arXiv:1512.08924v2 作者源改造；数学宏与公式照录）
%% 版式沿用作者 JHEP 样式；中文由 ctex/xeCJK 排版，西文数学字体保持原样。
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
\graphicspath{{figures/}}
% 中文行内公式较密，给段落少量伸缩余地以减少不可断行造成的溢出行（不改公式）。
\setlength{\emergencystretch}{3em}
\tolerance=3000

\title{半经典框架 BPS 态}
\author[a]{Gregory W.~Moore,}
\author[b]{Andrew B.~Royston,}
\author[c]{Dieter Van den Bleeken}
\affiliation[a]{罗格斯大学 NHETC 与物理和天文学系\\
126 Frelinghuysen Rd., Piscataway NJ 08855, USA}
\affiliation[b]{得克萨斯 A\&M 大学 George P.\ \& Cynthia Woods Mitchell 基础物理与天文学研究所\\
College Station, TX 77843, USA}
\affiliation[c]{博阿齐奇大学物理系\\
34342 Bebek / Istanbul, TURKEY}
\emailAdd{gmoore@physics.rutgers.edu}
\emailAdd{aroyston@physics.tamu.edu}
\emailAdd{dieter.van@boun.edu.tr}
\abstract{\input{front/摘要}}
\keywords{$\NN=2$ 超杨--Mills 理论，缺陷，孤子，半经典近似}

\begin{document}
\begin{flushright} MI-TH-1603 \end{flushright}
\maketitle
\input{front/导读}
\tableofcontents
"""
    body = "\n".join("\\input{chunks/%s}" % cid for cid, *_ in CHUNKS)
    maintex = preamble + body + "\n\\input{refs}\n\\end{document}\n"
    (root / "源码" / "main.tex").write_text(maintex, encoding="utf-8")
    print("main.tex: %d chars, %d inputs" % (len(maintex), len(CHUNKS)))


if __name__ == "__main__":
    main()
