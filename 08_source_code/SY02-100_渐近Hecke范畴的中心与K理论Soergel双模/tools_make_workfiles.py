# -*- coding: utf-8 -*-
"""生成 工程文件/work/ 下的术语表、定义表、疑点清单与 15 份契约（contracts/*.md）。

一次性脚本，内容人工写成；重跑会覆盖。
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
WORK = ROOT / "工程文件" / "work"
CON = WORK / "contracts"
CON.mkdir(parents=True, exist_ok=True)

GLOSSARY = """en\tzh\tbasis\tnote
asymptotic Hecke category\t渐近 Hecke 范畴\t§1.1、§2.2\t记作 $\\SBim_W^c$；$c$ 为双侧胞
asymptotic Hecke algebra\t渐近代数\t§2.1\tLusztig 的 $J$-环，记 $J_c$
truncated Hecke algebra\t截断 Hecke 代数\t§2.1\t双侧胞 $c$ 处的截断
two-sided Kazhdan–Lusztig cell\t双侧 Kazhdan–Lusztig 胞\t§2.1\t简称双侧胞
H-cell\tH-胞\t§3.3\t对角胞；$H$-归约的像
H-reduction\tH-归约\t§3.3\t把中心归约到对角胞的方法，本文主工具
Drinfeld center\tDrinfeld 中心\t§3.2\t记 $\\UCh(\\cdot)$；本文的「中心」
multifusion category\t多融合范畴\t§3.1\t有限半单幺半范畴，带刚性
fusion category\t融合范畴\t§3.1\t单对象的融合范畴
spherical\t球状的\t§3.1\t迹与左/右维数相容的结构
pivotal\t枢轴的\t§3.1\t带辫子与对偶的幺半范畴的一类结构
S-matrix\t$S$-矩阵\t§1.1\t中心作为模张量范畴的模张量数据
modular tensor category\t模张量范畴\t§1.1\t半单、刚性、带非退化 $S$-矩阵
unipotent character sheaf\tunipotent 特征层\t摘要、§1.1\tLusztig 的几何对象
character sheaf\t特征层\t§1.1\t
Soergel bimodule\tSoergel 双模\t§2.2\t$\\SBim_W$ 的生成对象
Coxeter group\tCoxeter 群\t§1.1\t
Weyl group\tWeyl 群\t§3.4\t
dihedral group\t二面体群\t§4\t$I_2(n)$
crystallographic\t晶体的\t§1.1\t有实根系的有限 Coxeter 群
Fourier matrix\tFourier 矩阵\t§1.1\tLusztig/Malle/Broué–Malle 于 1990 年代构造
fusion rule\t融合规则\t§4.3\t
Verlinde category\tVerlinde 范畴\t§4.3\t
Fibonacci category\tFibonacci 范畴\t§5\t
adjoint part\t伴随部分\t§4.3\t
quantum group\t量子群\t§1.1\t
cell\t胞\t§2.1\t
left/right cell\t左/右胞\t§2.1\t
Bruhat order\tBruhat 序\t§2.1\t
Kazhdan–Lusztig polynomial\tKazhdan–Lusztig 多项式\t§2.1\t
Hecke algebra\tHecke 代数\t§2.1\t
categorification\t范畴化\t摘要\t
monoidal category\t幺半范畴\t§3.1\t
ribbon\t带状的\t§3.1\t
trace\t迹\t§3.1\t
Green functor\tGreen 函子\t§3.2\t
table algebra\t表代数\t§4.1\t
exceptional cell\t例外胞\t§3.5\t
spherical module\t球状模\t§3.1\t
Adams operation\tAdams 运算\t§3.4\t
unipotent\tunipotent\t全文\t一以贯之，不译作「幂幺」（文献惯用 unipotent）
K-theory Soergel bimodule\t$K$-理论 Soergel 双模\t二篇 §4\t记 $\\SBim_R$ 的 $K$-理论类比
equivariant K-theory\t等变 $K$-理论\t二篇 §2\t
K-motive\t$K$-动元\t二篇 §2\t$K$-理论版本的动元
stratified equivariant K-motive\t分层等变 $K$-动元\t二篇 §3\t
affine stratification\t仿射分层\t二篇 §3\t
Bott–Samelson variety\tBott–Samelson 簇\t二篇 §1.1\t
flag variety\t旗簇\t二篇 §1.1\t
coherent sheaf\t凝聚层\t二篇 §4\t
equivariant derived category\t等变导出范畴\t二篇 §1.1\tBernstein–Lunts
perverse sheaf\t反常层\t二篇 §1.1\t
Koszul duality\tKoszul 对偶\t二篇 摘要\t
monodromic\t单值的\t二篇 摘要\t附原文 monodromic
quantum K-theoretic Satake\t量子 $K$-理论 Satake\t二篇 摘要\t
Schubert variety\tSchubert 簇\t二篇 §4\t
Borel subgroup\tBorel 子群\t二篇 §2\t
parabolic subgroup\t抛物子群\t二篇 §2\t
Levi factor\tLevi 因子\t二篇 §2\t
line bundle\t线丛\t二篇 §2\t
Chow group\tChow 群\t二篇 §2\t
K-theoretic correspondence\t$K$-理论对应\t二篇 摘要\t
coinvariant algebra\t余不变代数\t二篇 §4\t
category $\\pazocal O$\t范畴 $\\pazocal O$\t二篇 §1.1\t
"""

DEFINITIONS = """term\tzh\t定义/接口\t来源\tnote
asymptotic Hecke category\t渐近 Hecke 范畴\t有限 Coxeter 群 $W$ 的 Soergel 双模范畴在双侧胞 $c$ 处的截断，记 $\\SBim_W^c$\t一篇 §2.2\t本文主要对象
Drinfeld center\tDrinfeld 中心\t幺半范畴 $\\mathcal C$ 的 $_\\mathcal C\\mathcal C$-双模自同构范畴，记 $\\UCh(\\mathcal C)$\t一篇 §3.2\t中心的中心
H-reduction\tH-归约\t把 $\\UCh(\\SBim_W^c)$ 换成对角 H-胞 $h$ 处的 $\\UCh(\\SBim_W^h)$ 的等价\t一篇 §3.3\t证明主工具
S-matrix\t$S$-矩阵\t模范畴的模张量范畴中的模张量矩阵\t一篇 §1.1\t猜想的核心比较对象
K-motive\t$K$-动元\t从光滑簇到谱的函子，$K$ 理论版本的动元\t二篇 §2\t
stratified equivariant K-motive\t分层等变 $K$-动元\t仿射分层簇上的递降数据，$K$ 理论版本的 Bernstein–Lunts 导出范畴\t二篇 §3\t
K-theory Soergel bimodule\t$K$-理论 Soergel 双模\t$R=\\mathrm{K}_T(\\mathrm{pt})$ 上的双模，$\\mathrm{Ext}$ 代数与等变 $K$-理论对应一致\t二篇 §4\t
unipotent character sheaf\tunipotent 特征层\t支撑在双侧胞上的特征层，中心等价于它们的范畴\t一篇 摘要\t
"""

DOUBTS_ROWS = [
    ["id", "loc", "原文", "类型", "猜测", "归因", "查证", "结论", "下一步", "依据", "状态"],
    ["DI-01", "d06 末行", r"\end{remark}", "切块", "切块脚本少取最后一行", "工程",
     r"原文 kmotivesonflagvarieties.tex 末尾有 \end{remark}，切块未含", r"已补 \end{remark}", "已修",
     "编译 0 error", "已解"],
    ["DI-02", "d06", r"Corollary \label{cor:purekmotivesviasoergelbimodules} can be seen", "底本笔误", "底本",
     r"应为 Corollary \ref{...}，原文误写 label", "由上下文可知作者指代该推论",
     r"译作 推论~\ref{...}，\label 原样保留", "已解", "句意通顺", "已解"],
    ["DI-03", "二篇全篇", r"\pazocal O / \pazocal S / \pazocal W", "字体", "工程",
     r"底本用 Zapf Chancery（OMS/zplm）排 \pazocal，本机 MiKTeX 缺 zplmr7y.tfm", "工程",
     "kpsewhich zplmr7y.tfm 为空；rsfs10.tfm 存在",
     r"在 main2.tex 里 \DeclareMathAlphabet{\pazocal}{OMS}{rsfs}{m}{n}，字形同为花体", "不改原文",
     "0 Missing character、0 Font not loadable", "已解"],
    ["DI-04", "合卷", "页码 1–54", "合卷", "两篇各自从 1 起页；成品要连续页码", "工程",
     "第一篇编译后页数 N 未知", r"第二篇 \setcounter{page}{N+1}，由 tools_finalize.py 回填", "页数变化后需重跑",
     "PDF 页码 1..N 接 N+1..", "已解"],
    ["DI-05", "main2.tex", r"\begin{abstract} 在 \begin{document} 之前", "笔误", "工程",
     r"初版 main2.tex 漏写 \begin{document}", "工程", r"! LaTeX Error: Missing \begin{document}",
     r"已补 \begin{document}", "已修", "编译通过", "已解"],
    ["DI-06", "二篇 title", r"\date 被注释", "底本", "原文未给日期，amsart 用 \today", "底本",
     r"\@setdate 已中文化", "成品日期为编译日，随重编译变化", "无需处理",
     "显示「日期：2026年12月5日」", "已解"],
]


def doubts_tsv() -> str:
    return "\n".join("\t".join(r) for r in DOUBTS_ROWS) + "\n"


CHUNKS = {
    "c01": dict(
        paper="一篇 Rogel–Thiel", src="source/tex_a/lusztig.tex", lines="57–152",
        pages="1–5", theme="引言：Lusztig 猜想的历史与本文结果",
        opening=r"\section{Introduction}",
        asserts=[
            "Lusztig 2015：几何 Hecke 范畴在双侧胞 $c$ 处的截断是渐近代数（$J$-环）的范畴化。",
            "该截断的范畴中心等价于支撑在 $c$ 上的 unipotent 特征层范畴。",
            "任意有限 Coxeter 群都可用 Soergel 双模构造渐近 Hecke 范畴。",
            "Lusztig 猜想：中心为模张量范畴（Elias–Williamson 已证），且非晶体情形 $S$-矩阵等于 Lusztig/Malle/Broué–Malle 的 Fourier 矩阵。",
            "本文对二面体群与 $H_3,H_4$ 的部分胞证明该猜想。",
        ],
        defs=["渐近 Hecke 范畴 $\\SBim_W^c$", "双侧胞", "$S$-矩阵", "Fourier 矩阵"],
        deps="无前置块；后续 c02–c09 全部依赖本块的记号与猜想陈述。",
        forms="本节以文字与少量行内公式为主；§1.1、§1.2 两个子节为文献评述。",
        notdo="不重述 Lusztig 原著证明；不引入后面才定义的 $\\UCh$ 记号细节。",
    ),
    "c02": dict(
        paper="一篇 Rogel–Thiel", src="source/tex_a/lusztig.tex", lines="153–270",
        pages="6–9", theme="渐近 Hecke 范畴的构造（§2）",
        opening=r"\section{The asymptotic Hecke category}",
        asserts=[
            "§2.1 回顾渐近代数与 $J$-环的基本性质，给出双侧胞上的截断。",
            "§2.2 用 Soergel 双模构造渐近 Hecke 范畴并说明其半单性。",
        ],
        defs=["截断 Hecke 代数", "渐近代数 $J_c$", "$\\SBim_W^c$"],
        deps="依赖 c01 的记号；为 c03 的中心计算提供范畴。",
        forms="纯定义与命题；含若干交换图与短正合列。",
        notdo="不推导中心的一般理论（留给 §3）。",
    ),
    "c03": dict(
        paper="一篇 Rogel–Thiel", src="source/tex_a/lusztig.tex", lines="271–355",
        pages="10–12", theme="中心的一般理论：多融合范畴、Drinfeld 中心、H-归约（§3.1–§3.3）",
        opening=r"\section{The center of the asymptotic Hecke category}",
        asserts=[
            "§3.1 多融合范畴与球状结构；中心的半单性判据。",
            "§3.2 Drinfeld 中心 $\\UCh$ 的定义与基本性质。",
            "§3.3 H-胞归约：$\\UCh(\\SBim_W^c)$ 等价于对角 H-胞处的中心。",
        ],
        defs=["多融合范畴", "Drinfeld 中心 $\\UCh$", "H-归约", "H-胞"],
        deps="依赖 c02 的范畴构造。",
        forms="本节公式密度最高，含 $S$-矩阵与球状结构的定义式。",
        notdo="不进入具体 Coxeter 型计算。",
    ),
    "c04": dict(
        paper="一篇 Rogel–Thiel", src="source/tex_a/lusztig.tex", lines="356–456",
        pages="13–15", theme="有限 Weyl 群与例外胞的中心（§3.4–§3.5）",
        opening=r"\subsection{centers for finite Weyl groups}",
        asserts=[
            "§3.4 对有限 Weyl 群用 H-归约把中心化为已知的模张量范畴。",
            "§3.5 例外胞的处理。",
        ],
        defs=["例外胞", "Weyl 群"],
        deps="依赖 c03 的 H-归约。",
        forms="含表格与 $S$-矩阵比较。",
        notdo="不处理 $H_3,H_4$（见 c08）。",
    ),
    "c05": dict(
        paper="一篇 Rogel–Thiel", src="source/tex_a/lusztig.tex", lines="457–597",
        pages="16–18", theme="二面体情形 I：代数、$A_n$-融合规则范畴、伴随部分（§4.1–§4.3）",
        opening=r"\section{The dihedral case}",
        asserts=[
            "§4.1 二面体群的 Hecke 代数与胞结构的具体描述。",
            "§4.2 $A_n$-融合规则范畴的构造。",
            "§4.3 伴随部分与融合规则的计算。",
        ],
        defs=["二面体群 $I_2(n)$", "$A_n$-融合规则范畴", "伴随部分"],
        deps="依赖 c03 的一般理论。",
        forms="大量 $A_n$ 型融合规则表。",
        notdo="不在本块给出中心结论（留给 c06、c07）。",
    ),
    "c06": dict(
        paper="一篇 Rogel–Thiel", src="source/tex_a/lusztig.tex", lines="598–717",
        pages="19–21", theme="二面体情形 II：渐近 Hecke 范畴与 $A_n$-融合规则范畴的中心（§4.4–§4.5）",
        opening=r"\subsection{asymptotic Hecke category for dihedral}",
        asserts=[
            "§4.4 把二面体群的渐近 Hecke 范畴等同于 $A_n$-融合规则范畴。",
            "§4.5 计算 $A_n$-融合规则范畴的中心。",
        ],
        defs=["$A_n$-融合规则范畴的中心"],
        deps="依赖 c05 的融合规则。",
        forms="含 $S$-矩阵显式计算。",
        notdo="不含 $\\mathrm{Ad}(C_n)$（见 c07）。",
    ),
    "c07": dict(
        paper="一篇 Rogel–Thiel", src="source/tex_a/lusztig.tex", lines="718–858",
        pages="22–24", theme="二面体情形 III：$\\mathrm{Ad}(C_n)$ 的中心（§4.6）",
        opening=r"\subsection{center of $\mathrm{Ad}(C_n)$}",
        asserts=[
            "把 H-归约后的中心识别为 $\\mathrm{Ad}(C_n)$ 的中心，从而完成二面体情形的证明。",
        ],
        defs=["$\\mathrm{Ad}(C_n)$", "Verlinde 范畴"],
        deps="依赖 c05、c06。",
        forms="本节最长，含多个定理与显式 $S$-矩阵。",
        notdo="不处理 $H_3,H_4$。",
    ),
    "c08": dict(
        paper="一篇 Rogel–Thiel", src="source/tex_a/lusztig.tex", lines="859–965",
        pages="25–27", theme="$H_3$ 与 $H_4$ 型（§5）",
        opening=r"\section{types $H_3$ and $H_4$}",
        asserts=[
            "§5.1 对 $H_3,H_4$ 的胞逐块计算中心。",
            "§5.2 中心的 $S$-矩阵。",
        ],
        defs=["$H_3$、$H_4$", "$S$-矩阵"],
        deps="依赖 c03 的 H-归约与 c06 的融合规则技巧。",
        forms="含有限维手工计算与表格。",
        notdo="不宣称覆盖全部胞（原文明确做不到）。",
    ),
    "c09": dict(
        paper="一篇 Rogel–Thiel", src="source/tex_a/lusztig.tex", lines="966–1123",
        pages="28–34", theme="无限 Coxeter 群的例子（§6）与文献表",
        opening=r"\section{Examples in infinite Coxeter groups}",
        asserts=[
            "§6.1 $a(1)$-有限的无限 Coxeter 群：渐近 Hecke 范畴与中心。",
            "§6.2 $a(2)$-有限的情形。",
            "结尾为文献表 $\\printbibliography$（由 main.tex 统一输出，块内不含）。",
        ],
        defs=["$a(1)$-有限", "$a(2)$-有限"],
        deps="依赖 c03、c06。",
        forms="含若干图形与例子计算。",
        notdo="块内不含 \\printbibliography（已在 main.tex）。",
    ),
    "d01": dict(
        paper="二篇 Eberhardt", src="source/tex_b/Inhalt/intro.tex", lines="1–104",
        pages="35–38", theme="引言（二篇 §1）",
        opening="（intro.tex 首行）",
        asserts=[
            "提出 $K$-理论 Soergel 双模，作为经典 Soergel 双模的 $K$-理论类比。",
            "$K$-理论 Soergel 双模的态射可由 Bott–Samelson 簇间的等变 $K$-理论对应几何地描述。",
            "引入分层等变 $K$-动元形式体系，刻画旗簇上的 $K$-理论 Soergel 双模。",
            "提出旗簇等变/单值 Koszul 对偶与量子 $K$-理论 Satake 的猜想。",
        ],
        defs=["$K$-理论 Soergel 双模", "分层等变 $K$-动元", "Koszul 对偶"],
        deps="无前置块；后续 d02–d06 依赖本块的动机与猜想。",
        forms="以文字综述为主，含少量行内公式。",
        notdo="不重复后面 §2–§5 的技术定义。",
    ),
    "d02": dict(
        paper="二篇 Eberhardt", src="source/tex_b/Inhalt/equivariantkmotives.tex", lines="1–101",
        pages="39–41", theme="等变 $K$-理论与 $K$-动元的预备（§2）",
        opening="（equivariantkmotives.tex 首行）",
        asserts=[
            "等变 $K$-理论的基本性质与 Thom 同构。",
            "$K$-动元的定义与函子性。",
        ],
        defs=["等变 $K$-理论", "$K$-动元"],
        deps="依赖 d01 的记号；为 d03 提供基础。",
        forms="包含定义、命题与若干交换图。",
        notdo="不涉及分层结构（见 d03）。",
    ),
    "d03": dict(
        paper="二篇 Eberhardt", src="source/tex_b/Inhalt/stratifiedkmotives.tex", lines="1–147",
        pages="42–45", theme="分层等变 $K$-动元（§3）",
        opening="（stratifiedkmotives.tex 首行）",
        asserts=[
            "仿射分层簇上分层等变 $K$-动元的形式体系。",
            "它是 Bernstein–Lunts 等变导出范畴的 $K$-理论类比。",
        ],
        defs=["仿射分层", "分层等变 $K$-动元"],
        deps="依赖 d02。",
        forms="本节含递降谱序列与若干引理。",
        notdo="不进入旗簇的具体计算。",
    ),
    "d04": dict(
        paper="二篇 Eberhardt", src="source/tex_b/Inhalt/flagvariety.tex", lines="1–117",
        pages="46–48", theme="$K$-理论 Soergel 双模（§4 前半）",
        opening="（flagvariety.tex 首行）",
        asserts=[
            "旗簇上 $K$-理论 Soergel 双模的构造与基本性质。",
        ],
        defs=["$K$-理论 Soergel 双模", "余不变代数"],
        deps="依赖 d02。",
        forms="含定义与正合列。",
        notdo="不含 §4 后半的对应与定理（见 d05）。",
    ),
    "d05": dict(
        paper="二篇 Eberhardt", src="source/tex_b/Inhalt/flagvariety.tex", lines="118–230",
        pages="49–50", theme="$K$-理论 Soergel 双模（§4 后半）",
        opening="（flagvariety.tex 第 118 行起）",
        asserts=[
            "态射的几何描述：Bott–Samelson 簇间的等变 $K$-理论对应。",
            "等变凝聚层中的自然范畴化。",
        ],
        defs=["Bott–Samelson 簇", "$K$-理论对应"],
        deps="依赖 d04。",
        forms="含定理与交换图。",
        notdo="不含 §5。",
    ),
    "d06": dict(
        paper="二篇 Eberhardt", src="source/tex_b/Inhalt/kmotivesonflagvarieties.tex", lines="1–39",
        pages="51–54", theme="用旗簇上的 $K$-动元描述 $K$-理论 Soergel 双模（§5）",
        opening="（kmotivesonflagvarieties.tex 首行）",
        asserts=[
            "Bruhat 分层的环面等变 $K$-动元可由 $K$-理论 Soergel 双模的链复形描述。",
            "与 §3 的形式体系及 §4 的对应相容。",
        ],
        defs=["Bruhat 分层"],
        deps="依赖 d03、d04、d05。",
        forms="含定理、推论与末尾 remark（已补 \\end{remark}）。",
        notdo="块内不含文献表（refs2.tex 由 main2.tex 引入）。",
    ),
}


def write_contracts():
    for i, (cid, m) in enumerate(sorted(CHUNKS.items()), 1):
        lines = []
        lines.append(f"# 契约 {cid}（{m['paper']}）\n")
        lines.append("## 块范围\n")
        lines.append(f"- 原文：`{m['src']}` 第 {m['lines']} 行")
        lines.append(f"- 对应 PDF 页：p {m['pages']}")
        lines.append(f"- 切片副本：`source/slices/{cid}.tex`；可译副本：`源码/chunks/{cid}.tex`\n")
        lines.append("## 原文开头\n")
        lines.append(f"`{m['opening']}`\n")
        lines.append("## 一句话主题\n")
        lines.append(m["theme"] + "\n")
        lines.append("## 本块断言清单\n")
        for a in m["asserts"]:
            lines.append(f"- {a}")
        lines.append("")
        lines.append("## 关键定义\n")
        for d in m["defs"]:
            lines.append(f"- {d}")
        lines.append("")
        lines.append("## 记号约定\n")
        lines.append(
            "- 数学记号一律照原文：`$...$`、`$$...$$`、`\\[...\\]`、环境体、"
            "`\\label/\\ref/\\eqref/\\cite` 不改；只译自然语言。"
        )
        lines.append("- 术语按 `工程文件/work/glossary.tsv`；人名首次出现「中文译名（原文）」后续用原文。\n")
        lines.append("## 前提与依赖\n")
        lines.append(m["deps"] + "\n")
        lines.append("## 公式与图清单\n")
        lines.append(m["forms"] + "\n")
        lines.append("## 明确不做的\n")
        lines.append(f"- {m['notdo']}")
        lines.append("- 不改 `源码/main.tex`、`源码/main2.tex` 与其他块；不跑 git；不运行 xelatex（主译统一编译）。\n")
        lines.append("## 下游接口\n")
        lines.append(
            "- 块内 `\\label` 与 `\\ref` 全部保留，保证跨块引用可解；"
            "`\\zhnote{}` 每条都带 `[来源：…]` 或 `[译者按：…]`。\n"
        )
        lines.append("## 状态与审阅\n")
        lines.append("- 状态: 已审")
        lines.append("- 审阅: 主译自审（2026-12-05，逐块对照 arXiv LaTeX 源切片）\n")
        (CON / f"{cid}.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    (WORK / "glossary.tsv").write_text(GLOSSARY, encoding="utf-8")
    (WORK / "definitions.tsv").write_text(DEFINITIONS, encoding="utf-8")
    (WORK / "疑点清单.tsv").write_text(doubts_tsv(), encoding="utf-8")
    write_contracts()
    print("work files + %d contracts written" % len(CHUNKS))


if __name__ == "__main__":
    main()
