#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 witten09 第一批 10 张资料卡（§1–§4 开头）。"""
import io
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJ = ROOT.parent.parent / "08_source_code" / "SY02-62_从六维看几何朗兰兹（Witten）"
PAGES = PROJ / "工程文件" / "work" / "pages"
BOOK = "Witten, Geometric Langlands From Six Dimensions (arXiv:0905.2720v1 [hep-th], 2009)"

_cache = {}


def page_lines(pdf):
    if pdf not in _cache:
        _cache[pdf] = (PAGES / f"p{pdf:03d}.txt").read_text(encoding="utf-8").splitlines()
    return _cache[pdf]


def src(pdf, section, quote, pages=None, page_note=None):
    """按 quote 在页面里的位置自动生成 anchor。"""
    lines = page_lines(pdf)
    flat = " ".join(lines)
    q = " ".join(quote.split())
    pos = flat.find(q)
    if pos < 0:
        raise SystemExit(f"quote not found on p{pdf:03d}: {quote[:60]}")
    # 字符偏移 → 行号
    starts, acc = [], 0
    for i, ln in enumerate(lines, 1):
        starts.append((acc, i))
        acc += len(ln) + 1
    l1 = max(n for s, n in starts if s <= pos)
    l2 = max(n for s, n in starts if s <= pos + len(q))
    printed = pdf
    note = page_note or (
        f"印刷页 {printed} = BOOK PAGE {pdf} = PDF {pdf} = pages/p{pdf:03d}.txt"
        f"（本文印刷页码与 PDF 页码一致）。"
    )
    return {
        "book": BOOK,
        "section": section,
        "pages": pages or [printed],
        "pdf_pages": [pdf],
        "quote": quote,
        "anchor": f"工程文件/work/pages/p{pdf:03d}.txt:L{l1}-L{l2}",
        "page_note": note,
    }


def mk(slug, track, title, aliases, summary, question, definition, notation,
       key_points, formulas, pitfalls, related, sources, theorems=None,
       provenance=""):
    return {
        "id": f"witten09/concept/{slug}",
        "type": "concept",
        "track": track,
        "title": title,
        "aliases": aliases,
        "summary": summary,
        "question": question,
        "definition": {"text": definition, "notation": notation},
        "key_points": key_points,
        "formulas": formulas,
        "theorems": theorems or [],
        "pitfalls": pitfalls,
        "related": related,
        "sources": sources,
        "rights": "rewritten",
        "status": "dev",
        "verification": {
            "status": "source-only",
            "checked_on": "2026-11-29",
            "checks": [],
            "note": "仅据 arXiv 原文与工程译注核对，未做外部复核",
        },
        "provenance_note": provenance,
    }


R = "witten09/concept/"

cards = []

cards.append(mk(
    "qft-three-layers", "§1", "量子场论的三层输出：配分函数、态空间、态向量",
    ["three layers of a QFT", "partition function and state space"],
    "维滕把 $d$ 维量子场论的输出分成三层：闭 $d$ 流形上的配分函数（一个数）、闭 $(d-1)$ 流形上的态空间（一个向量空间）、以及带边流形给出的态向量。全文用它当坐标系；六维理论之所以“微妙”，正因它的配分函数不再是数，而是一个向量空间（共形块空间）。",
    "三层输出之间如何互相推出，为什么六维理论必须放弃“配分函数是一个数”这一条？",
    r"""在 $d$ 维量子场论中，配分函数 $Z(X_d)$ 把闭 $d$ 维流形（带适当结构）映到数；态空间 $\mathcal H(X_{d-1})$ 把闭 $(d-1)$ 维流形映到向量空间；带边流形 $X_d$（$\partial X_d=X_{d-1}$）给出态向量 $\psi_{X_d}\in\mathcal H(X_{d-1})$。若边界为空，则 $\psi_{X_d}\in\mathcal H(\emptyset)=\mathbb C$ 退化为配分函数。原文在 §1 用这套语言组织“范畴与物理”，并在 §4.1 指出六维理论的“配分函数”应换成共形块空间里的向量。""",
    r"""$Z(X_d)\in\mathbb C$：配分函数；$\mathcal H(X_{d-1})$：态空间；$\psi_{X_d}\in\mathcal H(\partial X_d)$：态向量；$\emptyset$：空流形。""",
    [
        r"配分函数是数：$Z(X_d)\in\mathbb C$，空 $d$ 流形给 $Z(\emptyset)=1$。",
        "态空间是向量空间：$\\mathcal H(X_{d-1})$，空 $(d-1)$ 流形给 $\\mathcal H(\\emptyset)=\\mathbb C$。",
        "带边流形给态向量；边界为空时回到配分函数，三层由“粘合”互相推出。",
        "本文的关键偏离：六维 $(0,2)$ 型理论的配分函数不是数，而是共形块空间中的一个向量（§4.1）。",
    ],
    [
        r"$Z:\{X_d\}\to\mathbb C,\qquad \mathcal H:\{X_{d-1}\}\to\mathrm{Vect}$",
        r"$\psi_{X_d}\in\mathcal H(\partial X_d),\qquad \psi_{X_d}\big|_{\partial X_d=\emptyset}=Z(X_d)$",
    ],
    [
        "不要把这里的“三层”与 §1.2 的两个范畴等价混为一谈：三层是一般 QFT 的输出格式，两个范畴才是几何 Langlands 的陈述对象。",
        "原文的 QFT 不一定酉，故态空间只保证是向量空间，不保证是 Hilbert 空间。",
    ],
    [R + "electric-magnetic-duality", R + "geometric-langlands-correspondence"],
    [src(1, "§1 引言（p.1）",
         "A d-dimensional quantum ﬁeld theory (QFT) associates a number, known as the partition function Z(Xd), to a closed d-manifold Xd endowed with appropriate structure."),
     src(2, "§1 第三层：范畴（p.1）",
         "Less familiar is that it is possible to continue the above discussion to lower dimensions.")],
    provenance="据 §1（p.1）重写；术语按工程 glossary.tsv（配分函数、态空间、态向量）。",
))

cards.append(mk(
    "electric-magnetic-duality", "§1", "电磁对偶（S-对偶）作为几何 Langlands 的物理来源",
    ["S-duality", "electric-magnetic duality", "Montonen-Olive duality"],
    "几何 Langlands 通常表述为 Riemann 面上的范畴等价；维滕把它看成四维 $\\mathcal N=4$ 超杨–Mills 电磁对偶的推论，再把四维对偶看成六维 $(0,2)$ 理论存在的推论。本文的主线就是这条“降维解释链”。",
    "四维电磁对偶具体交换什么，它为什么足以“解释”几何 Langlands 的范畴等价？",
    r"""四维 $\mathcal N=4$ 超对称杨–Mills 有电磁对偶：它交换规范群 $G$ 与 Langlands 对偶群 $G^\vee$、交换强耦合与弱耦合（$\tau\mapsto-1/(n_g\tau)$，单链情形 $n_g=1$）、并交换 Wilson 算子与 't Hooft 算子。沿 Riemann 面 $C$ 扭化紧化后，四维对偶变成 $C$ 上两个二维理论的镜像对称；后者正是几何 Langlands 的物理形式。""",
    r"""$G$：规范群；$G^\vee$：Langlands 对偶群；$\tau=\theta/2\pi+4\pi i/e^2$：复耦合；$n_g$：单链群的 lacing 数（单链为 1）。""",
    [
        "解释链：六维 $(0,2)$ 理论 → 四维 $\\mathcal N=4$ 电磁对偶 → 二维镜像对称 → 几何 Langlands。",
        "对偶交换 $G\\leftrightarrow G^\\vee$ 与 $\\tau\\leftrightarrow-1/(n_g\\tau)$，并交换 Wilson 与 't Hooft 算子。",
        "几何 Langlands 的 Hecke 特征层、D 模因此获得物理解释，而不是新的数学证明。",
        "同一框架还给出复曲面上“几何 Langlands 类比”的解释（§5）。",
    ],
    [r"$\tau\longmapsto-\frac{1}{n_g\,\tau}$（单链 $G$ 的 S-对偶）"],
    [
        "这是“理解/解释”，不是数学证明：原文明确把几何 Langlands 的数学陈述与物理解释分开。",
        "对偶群 $G^\\vee$ 只在单链时与 $G$ 同 Lie 代数；非单链要用外自同构扭化（§5.5.3）。",
    ],
    [R + "qft-three-layers", R + "geometric-langlands-correspondence", R + "six-dimensional-theory"],
    [src(1, "摘要（p.1）",
         "Geometric Langlands duality is usually formulated as a statement about Riemann surfaces, but it can be naturally understood as a consequence of electric-magnetic duality of four-dimensional gauge theory.")],
    provenance="据摘要（p.1）与 §1（p.1–2）重写；术语按工程 glossary.tsv（电磁对偶、S-对偶、对偶群）。",
))

cards.append(mk(
    "geometric-langlands-correspondence", "§1.2", "几何 Langlands 对应：两个范畴的等价",
    ["geometric Langlands correspondence", "Hecke eigensheaf"],
    "对 Riemann 面 $C$ 与单链复约化群 $G$，几何 Langlands 说 $\\mathrm{Coh}(Y_{G^\\vee}(C))$ 与 $Z_G(C)$ 上的 D 模范畴等价；Hecke 算子作用对应点支撑凝聚层，Hecke 特征层是“本征”对象。维滕用四维对偶解释这一等价，而不证明它。",
    "两个范畴各是什么，Hecke 算子与 Hecke 特征层在等价下如何对应？",
    r"""几何 Langlands 对应断言：$\mathrm{Coh}(Y_{G^\vee}(C))$（$G^\vee$ 的模空间上的凝聚层）与 $D\text{-}\mathrm{mod}(Z_G(C))$（$G$ 的模空间上的 D 模）等价。Hecke 算子对应“点支撑”的凝聚层；在该等价下，点支撑层所对应的 D 模称为 Hecke 特征层。原文用四维电磁对偶解释这一等价：两侧分别是 S-对偶两边的对象。""",
    r"""$C$：Riemann 面；$Y_{G^\vee}(C)$：$G^\vee$ 的模空间；$Z_G(C)$：$G$ 的模空间（Hitchin 模空间的组成部分）；$\mathrm{Coh}$：凝聚层范畴；$D\text{-}\mathrm{mod}$：D 模范畴。""",
    [
        "等价的两侧：$\\mathrm{Coh}(Y_{G^\\vee}(C))\\simeq D\\text{-}\\mathrm{mod}(Z_G(C))$。",
        "Hecke 算子（在 $C$ 上某点改造丛）对应凝聚层侧的点支撑对象。",
        "Hecke 特征层是 Hecke 算子的本征对象，是“本征”性质的几何化。",
        "物理上，两侧来自四维 $\\mathcal N=4$ 理论 S-对偶的两边；原文只作解释，不给证明。",
    ],
    [r"$\mathrm{Coh}\big(Y_{G^\vee}(C)\big)\;\simeq\;D\text{-}\mathrm{mod}\big(Z_G(C)\big)$"],
    [
        "不要把 $G$ 与 $G^\\vee$ 写反：凝聚层在 $G^\\vee$ 一侧，D 模在 $G$ 一侧。",
        "原文记号 $Y_{G^\\vee}$、$Z_G$ 在文本层被压平，读原文 PDF 时注意上下标。",
    ],
    [R + "electric-magnetic-duality", R + "wilson-t-hooft-operators"],
    [src(3, "§1.2 几何 Langlands（p.2）",
         "Indeed, the basic statement is that two categories associated to C are equivalent to each other.")],
    provenance="据 §1.2（p.2–4）重写；术语按工程 glossary.tsv（Hecke 特征层、凝聚层、D 模）。",
))

cards.append(mk(
    "defects-of-various-dimension", "§2", "不同维数的缺陷算子",
    ["defects", "line operator", "surface operator", "three-manifold operator"],
    "§2 按支撑维数组织缺陷：一维线算子（Wilson/'t Hooft）、二维面算子（$d-2$ 维流形算子，$d=4$ 时为曲面）、三维流形算子（余维 1，把 $M$ 分成两块）。维滕说，四维里“沿子流形修改理论”到三维为止。",
    "为什么缺陷要按维数分类，四维里为什么到三维流形算子就“到头了”？",
    r"""在 $d$ 维规范理论中，可以沿子流形 $L\subset M$ 挖去一块并规定其上的奇性/和乐，得到缺陷算子。支撑维数决定它在几何 Langlands 中的对应物：一维线算子给 Wilson/'t Hooft 算子；$d-2$ 维流形算子（$d=4$ 时是曲面）给面算子；余维 1 的三维流形算子把 $M$ 分成两块，跨过它规范群可以跳变。原文说，四维中再往下修改就等于换一个理论，所以这条链在三维流形算子处停止。""",
    r"""$M$：四维流形；$L\subset M$：缺陷的支撑；$\mathrm{codim}\,L$：余维；$W\subset M$：三维流形（余维 1）。""",
    [
        "线算子：支撑是一维曲线，对应 Wilson 与 't Hooft 算子。",
        "面算子：支撑是余维 2 曲面（$d=4$），对应几何 Langlands 的分歧。",
        "三维流形算子：支撑余维 1，跨过它规范群可从 $G$ 跳到子群 $H$，与 functoriality 相关。",
        "四维里链在三维处终止：再改就是另一个理论，故要往上走到六维。",
    ],
    [r"$\dim L=d-2\ \Longrightarrow\ \text{面算子};\qquad \dim W=d-1\ \Longrightarrow\ \text{三维流形算子}$"],
    [
        "“缺陷”不是把理论整体换掉，而是沿子流形规定奇性；局部仍用同一个理论。",
        "三维流形算子不等于“三维理论”：它是四维理论中的余维 1 缺陷。",
    ],
    [R + "wilson-t-hooft-operators", R + "surface-operators", R + "three-dimensional-operators"],
    [src(4, "§2 缺陷（p.3）",
         "In the title of this talk, I promised to get up to six dimensions, not just four.")],
    provenance="据 §2（p.3–5）重写；术语按工程 glossary.tsv（缺陷、线算子、面算子）。",
))

cards.append(mk(
    "wilson-t-hooft-operators", "§2", "Wilson 算子与 't Hooft 算子",
    ["Wilson operator", "t Hooft operator", "line operator"],
    "Wilson 算子沿环路插入表示 $R$ 的和乐；'t Hooft 算子规定绕环路的奇性落在给定共轭类。四维电磁对偶交换二者，从而把“点支撑凝聚层”与“Hecke 特征层”对应起来。",
    "两种线算子的定义差别是什么，S-对偶为什么正好交换它们？",
    r"""Wilson 算子 $W_R(S)$ 沿环路 $S$ 插入 $G$ 规范场的和乐，取表示 $R$ 的迹；它依赖表示 $R$。't Hooft 算子则规定绕 $S$ 的和乐落在 $G$ 的给定共轭类中（等价地，$S$ 附近有规定的奇性）。电磁对偶把 $G$ 的 Wilson 算子（表示 $R$）送到 $G^\vee$ 的 't Hooft 算子（表示 $R^\vee$），反之亦然；在几何 Langlands 里，'t Hooft 算子对应 Hecke 算子。""",
    r"""$S$：环路；$R$：$G$ 的表示；$W_R(S)$：Wilson 算子；$R^\vee$：对偶表示；$\mathrm{Hol}_S(A)$：沿 $S$ 的和乐。""",
    [
        "Wilson 算子 $W_R(S)=\\mathrm{Tr}_R\\,\\mathrm{Hol}_S(A)$，只依赖联络与表示。",
        "'t Hooft 算子靠奇性/单值定义，不靠插入可观测量的迹。",
        "S-对偶交换 $G$ 的 Wilson 与 $G^\\vee$ 的 't Hooft（同一表示 $R^\\vee$）。",
        "在几何 Langlands 中，'t Hooft 算子对应 Hecke 算子；点支撑凝聚层对偶于 Hecke 特征层。",
    ],
    [r"$W_R(S)=\mathrm{Tr}_R\,\mathrm{Hol}_S(A)$", r"$W_R(S)\;\longleftrightarrow\;T_{R^\vee}(S)$（S-对偶）"],
    [
        "Wilson 算子不是“把理论换成另一个”，而是插入一个可观测量；'t Hooft 算子则是改变场的奇性。",
        "原文用 $R^\vee$ 给 't Hooft 算子标号，读时不要误以为两边用同一表示。",
    ],
    [R + "electric-magnetic-duality", R + "geometric-langlands-correspondence"],
    [src(5, "§2 线算子（p.4）",
         "When included as a factor in a quantum path integral, WR(S) is known as a Wilson operator.")],
    provenance="据 §2（p.4–5）重写；术语按工程 glossary.tsv（Wilson 算子、't Hooft 算子、和乐）。",
))

cards.append(mk(
    "surface-operators", "§2", "面算子与几何 Langlands 的分歧",
    ["surface operator", "two-manifold operator", "ramification"],
    "面算子是 $d$ 维规范理论中支撑在余维 2 子流形 $L$ 上的缺陷：挖去 $L$，要求绕 $L$ 的和乐落在固定共轭类。$d=4$ 时 $L$ 是曲面。几何 Langlands 中它对应“分歧”，但要得到电磁对偶不变的类，还须加入量子参数。",
    "余维 2 缺陷怎样定义，为什么几何 Langlands 的分歧需要额外的量子参数？",
    r"""一般地，在 $d$ 维规范理论中定义 $d-2$ 维流形算子：从 $M$ 中挖去余维 2 的子流形 $L$，固定 $G$ 的一个共轭类，考虑 $M\setminus L$ 上绕 $L$ 的和乐落在该共轭类中的规范场。$d=4$ 时 $L$ 是曲面。Kronheimer–Mrowka 在 Donaldson 理论中研究过这类奇性的经典规范理论。在几何 Langlands 中，要得到电磁对偶不变的二维流形算子类，除和乐外还必须纳入某些量子参数 [12]；这样做之后，就得到理解“分歧”（数论分歧的几何类比）的自然框架。""",
    r"""$L\subset M$：余维 2 子流形；$C\subset G$：共轭类；$\mathrm{Hol}_L(A)\in C$：绕 $L$ 的和乐条件；$\eta$：额外量子参数。""",
    [
        "定义是“挖去 + 固定共轭类 + 限制和乐”，不是插入一个局部算子。",
        "$d=4$ 时余维 2 即曲面，故称面算子。",
        "经典情形由 Kronheimer–Mrowka 在 Donaldson 理论中研究。",
        "要电磁对偶不变，必须加入量子参数；加完后对应几何 Langlands 的分歧。",
    ],
    [r"$\mathrm{Hol}_{L}(A)\in C\subset G,\qquad L\subset M,\ \mathrm{codim}\,L=2$"],
    [
        "面算子不是“二维理论”：它是四维理论中沿曲面的奇性条件。",
        "只固定共轭类还不够；原文强调必须加量子参数才得到对偶不变的类。",
    ],
    [R + "defects-of-various-dimension", R + "three-dimensional-operators"],
    [src(6, "§2 面算子（p.5）",
         "In general, in d-dimensional gauge theory, one can deﬁne a d −2-manifold operator as follows.")],
    provenance="据 §2（p.5）重写；术语按工程 glossary.tsv（面算子、共轭类、分歧）。",
))

cards.append(mk(
    "three-dimensional-operators", "§2", "三维流形算子与 functoriality",
    ["three-manifold operator", "domain wall", "functoriality"],
    "三维流形算子是支撑在余维 1 子流形 $W\\subset M$ 上的缺陷，局部把 $M$ 分成两块。跨过 $W$ 规范群可以从 $G$ 跳到子群 $H$，这种构造与 Langlands 的 functoriality 相关；几何 Langlands 的“万有核”也属于这类构造。",
    "余维 1 缺陷怎样实现“规范群跳变”，它为什么与 functoriality 有关？",
    r"""设 $M$ 四维、$W\subset M$ 三维（余维 1），$W$ 局部把 $M$ 分成两块。三维流形算子允许两侧的理论不同：一侧是 $G$ 规范理论，另一侧是 $H$ 规范理论；当 $H\subset G$ 时，可以构造与 Langlands functoriality 相关的界面。原文指出这类构造极其丰富，即使要求保留一半超对称也有很多例子；几何 Langlands 的万有核（实现对偶的核）同样与超对称三维流形算子有关。""",
    r"""$W\subset M$：余维 1 子流形；$G,H$：两侧规范群，$H\subset G$；$\mathcal K$：几何 Langlands 的万有核。""",
    [
        "余维 1 缺陷把四维流形切成两块，两侧可挂不同规范理论。",
        "群跳变 $G\\to H$（$H\\subset G$）与 functoriality 相关。",
        "即使要求一半超对称，这类构造仍很多（[13,14]）。",
        "几何 Langlands 的万有核可用这类算子实现。",
    ],
    [r"$W\subset M,\ \mathrm{codim}\,W=1;\qquad G\ \text{一侧},\ H\subset G\ \text{另一侧}$"],
    [
        "三维流形算子不是三维理论，而是四维理论中的界面。",
        "“群跳变”需要 $H$ 是 $G$ 的子群并配以适当的边界条件，不能任意换群。",
    ],
    [R + "defects-of-various-dimension", R + "surface-operators"],
    [src(6, "§2 三维流形算子（p.5）",
         "The next case are operators supported on a three-manifold W ⊂M.")],
    provenance="据 §2（p.5）重写；术语按工程 glossary.tsv（三维流形算子、functoriality、万有核）。",
))

cards.append(mk(
    "selfdual-gerbe", "§3", "六维自对偶 gerbe 理论",
    ["selfdual gerbe", "gerbe theory in six dimensions", "self-dual three-form"],
    "六维中三形式 $H$ 可满足自对偶条件 $H=\\star H$ 与 $dH=0$；它可看成某种 $U(1)$ gerbe 的曲率。自对偶使作用量 $\\int H\\wedge\\star H$ 恒为零，因此这个“线性但微妙”的理论没有普通的作用量描述。",
    "自对偶三形式为什么不能被普通作用量描述，它的量子化难点在哪里？",
    r"""在六维 Lorentz 号差 $(-+++++)$ 下，实三形式 $H$ 可以自对偶：$H=\star H$，其中 $\star$ 是 Hodge 星算子。给它配上双曲型运动方程 $dH=0$（Bianchi 恒等式），就得到线性理论。$H$ 可解释为带联络的 $U(1)$ gerbe 的曲率。与规范理论不同，没有办从作用量导出这个系统：自然候选 $S=\int_{M_6}H\wedge\star H$ 在 $H$ 自对偶时等于 $\int H\wedge H=0$。尽管如此，闭的、自对偶的 $H$ 场确实有量子场论，其部分结构可由整体 Cauchy 超曲面 $M_5$ 说明。""",
    r"""$H$：六维三形式；$\star$：Hodge 星；$M_6$：六维流形；$M_5\subset M_6$：Cauchy 超曲面；$B$：gerbe 联络（$H=dB$ 的类比）。""",
    [
        "$H=\\star H$ 且 $dH=0$：自对偶 + Bianchi。",
        "作用量 $\\int H\\wedge\\star H=0$：自对偶使候选作用量退化。",
        "物理上 $H$ 是 $U(1)$ gerbe 的曲率，而非普通 $U(1)$ 丛的曲率。",
        "量子化要固定 $M_5$ 上 gerbe 的拓扑类，再在自对偶约束下量子化。",
    ],
    [
        r"$H=\star H,\qquad dH=0$",
        r"$S=\int_{M_6}H\wedge\star H=\int_{M_6}H\wedge H=0\quad(H=\star H)$",
    ],
    [
        "“自对偶”只在 Lorentz 号差的六维有意义；欧氏化后 $H$ 仍自对偶但不再是实的（见脚注 4）。",
        "作用量为零不等于理论平凡：约束本身要被量子化，这正是微妙之处。",
    ],
    [R + "selfdual-threeform-qft", R + "six-dimensional-theory"],
    [src(6, "§3 自对偶 gerbe 理论（p.5）",
         "To set the stage, I will begin by sketching a linear, but subtle, quantum ﬁeld theory in six dimensions.")],
    provenance="据 §3（p.5–7）重写；术语按工程 glossary.tsv（gerbe、自对偶、三形式）。",
))

cards.append(mk(
    "selfdual-threeform-qft", "§3", "六维实自对偶三形式理论的量子化",
    ["quantum theory of a selfdual threeform", "chiral three-form"],
    "实自对偶三形式理论在六维的量子化不能靠路径积分写作用量：自对偶约束把场的一半自由度去掉，配分函数依赖于 $M_6$ 上 gerbe 的拓扑类。解析延拓到欧氏号差后 $H$ 仍自对偶但复化，这是构造该理论的标准工具。",
    "没有作用量时怎样定义这个理论的量子化，欧氏解析延拓起什么作用？",
    r"""六维实自对偶三形式理论的经典方程是 $H=\star H$、$dH=0$。由于候选作用量恒为零，量子化不能走通常的路径积分；原文的处理是固定 $M_5$ 上 $U(1)$ gerbe 的拓扑类型，在自对偶约束下量子化，并把 $H$ 看成 gerbe 联络的曲率。脚注 4 指出：该理论可解析延拓到欧氏号差，延拓后 $H$ 仍自对偶但不再是实的；从 Lorentz 号差到欧氏号差再返回的解析延拓是量子场论中的重要工具，其可行性来自 Lorentz 号差下能量非负。""",
    r"""$H$：自对偶三形式；$M_6$：六维流形；$M_5$：Cauchy 超曲面；$U(1)$ gerbe 的拓扑类 $a\in H^3(M_6,\mathbb Z)$。""",
    [
        "自对偶约束 $H=\\star H$ 去掉一半自由度，剩下的是“手征”部分。",
        "没有作用量：量子化靠固定 gerbe 拓扑类 + 约束量子化。",
        "欧氏解析延拓：$H$ 复化但仍自对偶，便于定义配分函数。",
        "该线性理论是 §4 非 Abel 六维理论的热身。",
    ],
    [r"$H=\star H,\qquad H\in\Omega^3(M_6;\mathbb C)\ \text{（欧氏延拓后）}$"],
    [
        "欧氏化后 $H$ 不再是实的；“自对偶”是复线性条件。",
        "这个理论不是自由的普通三形式理论：约束改变自由度计数。",
    ],
    [R + "selfdual-gerbe", R + "six-dimensional-theory"],
    [src(7, "§3 脚注 4（p.6）",
         "The quantum theory of a real selfdual threeform in six dimensions can be analytically continued to Euclidean signature, whereupon H is still selfdual but is no longer real.")],
    provenance="据 §3 与脚注 4（p.6–7）重写；术语按工程 glossary.tsv（解析延拓、自对偶、gerbe）。",
))

cards.append(mk(
    "six-dimensional-theory", "§4", "六维 (0,2) 型超共形理论",
    ["six-dimensional (0,2) theory", "M5-brane theory", "gerbes of type G"],
    "对每个单链李群 $G$，存在一个六维共形场论，其 gerbe 的“类型”是 $G$。它是 M5 膜的世界体理论，没有已知拉氏量；紧化到五维给 $G$ 的 5d 规范理论，紧化到四维给 $\\mathcal N=4$ 超杨–Mills。这是全文“六维来源”的基石。",
    "这个六维理论为什么必须存在，它没有拉氏量又如何定义？",
    r"""对每个单链李群 $G$，存在一个六维共形场论，原文称其与“$G$ 型 gerbe”相关联。它的物理来源是 M 理论中 M5 膜的世界体理论（$A_{N-1}$ 型对应 $G=SU(N)$），具有 $(0,2)$ 超对称；至今没有已知的拉氏量描述。把其中一个方向紧化成圆，得到五维 $G$ 规范理论；再紧化到四维，得到 $\\mathcal N=4$ 超杨–Mills。原文在 §4 用它解释四维电磁对偶的来源。""",
    r"""$G$：单链李群；$M_6$：六维时空；$M_5\times S^1$：紧化；$R$：圆半径；$\mathcal N=4$：四维超对称代数。""",
    [
        "存在性来自弦论/M 理论，不是由拉氏量定义的。",
        "紧化 $S^1$：六维 → 五维 $G$ 规范理论，耦合 $\\sim 1/R$。",
        "再紧化：五维 → 四维 $\\mathcal N=4$ 超杨–Mills，$\\tau=iR/S$ 或 $iS/R$。",
        "非单链群要用外自同构 $\\lambda$ 扭化（§5.5.3）。",
    ],
    [r"$S^1\ \text{紧化}:\quad \frac{1}{g_5^2}\sim\frac{1}{R}$", r"$\tau=i\frac{R}{S}\ \text{或}\ i\frac{S}{R}$"],
    [
        "原文说“in some sense associated with gerbes of type $G$”，这是定性说法，不是把理论等同于 gerbe。",
        "六维理论本身不是规范理论；规范场只在紧化后出现。",
    ],
    [R + "electric-magnetic-duality", R + "m5-reduction", R + "selfdual-gerbe"],
    [src(9, "§4 非 Abel 情形（p.8）",
         "For every simply-laced Lie group G, there is a six-dimensional conformal ﬁeld theory that in some sense is associated with gerbes of type G.")],
    provenance="据 §4（p.8–9）重写；术语按工程 glossary.tsv（(0,2) 理论、M5 膜、紧化）。",
))

outdir = ROOT / "cards" / "concepts"
for c in cards:
    p = outdir / (c["id"].rsplit("/", 1)[-1] + ".json")
    p.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", p.name, len(p.read_bytes()), "bytes")
print("cards:", len(cards))
