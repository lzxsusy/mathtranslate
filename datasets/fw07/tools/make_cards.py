#!/usr/bin/env python3
"""Generate the fw07 concept cards from the SY01-07 result sheet.

This is a seed set: 15 cards, all `dev` / `source-only`. The prose is
hand-written from 资料卡/01-结果清单.md and the translation; page numbers are
original-book pages. `anchor` points at the section file, not a PDF offset.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "cards", "concepts")
BOOK = "Frenkel–Witten, Geometric Endoscopy and Mirror Symmetry (arXiv:0710.5939v3, 2008)"
DATE = "2026-12-05"

def src(section, pages, anchor, zh=""):
    return {
        "book": BOOK,
        "section": section,
        "pages": pages,
        "quote": "",
        "quote_zh": zh,
        "anchor": anchor,
    }

def card(slug, track, title, aliases, summary, question, definition, notation,
         key_points, formulas, theorems, pitfalls, related, sources, provenance):
    return {
        "id": f"fw07/concept/{slug}",
        "type": "concept",
        "track": track,
        "title": title,
        "aliases": aliases,
        "summary": summary,
        "question": question,
        "definition": {"text": definition, "notation": notation},
        "key_points": key_points,
        "formulas": formulas,
        "theorems": theorems,
        "pitfalls": pitfalls,
        "related": [f"fw07/concept/{r}" for r in related],
        "sources": sources,
        "rights": "rewritten",
        "status": "dev",
        "verification": {
            "status": "source-only",
            "checked_on": DATE,
            "checks": [],
            "note": "据中译注本、工程审校报告与资料卡重写；未逐字回英文原 PDF 复核。",
        },
        "provenance_note": provenance,
    }

C = []

C.append(card(
    "geometric-langlands-mirror-symmetry", "§1–§2",
    "几何 Langlands 对应的镜像对称图景",
    ["geometric Langlands correspondence", "mirror symmetry", "Hitchin fibration"],
    "几何 Langlands 对应被解释为两个对偶约化群的 Hitchin 纤维化之间的镜像对称；一般纤维上的 T-对偶给出 B-膜与 A-膜范畴的等价。",
    "为什么 Hitchin 纤维化能承载几何 Langlands 对应？",
    "设 $G$ 为约化群，${}^{L}G$ 为其 Langlands 对偶。Hitchin 纤维化 $\\mathcal M_H(G)\\to\\boldsymbol B$ 与 $\\mathcal M_H({}^{L}G)\\to\\boldsymbol B$ 的纤维在正则点处是对偶环面；镜像对称把这些环面上的 T-对偶整体化为 B-膜范畴与 A-膜范畴的等价。",
    "$\\mathcal M_H(G)$：$G$-Higgs 丛的模空间；$\\boldsymbol B$：Hitchin 底；${}^{L}G$：Langlands 对偶群。",
    [
        "一般纤维是环面，T-对偶逐纤维成立；奇异纤维才是内窥发生的地方。",
        "B-模型一侧看 $\\mathrm{Bun}_G$ 上的 D-模，A-模型一侧看 Hitchin 纤维上的膜。",
        "镜像对称不是把两个模空间逐点等同，而是把两个范畴配对。",
    ],
    ["$\\mathcal M_H(G)\\to\\boldsymbol B$", "$\\mathcal M_H(G)_b\\cong T^\\vee$"],
    [{"name": "总纲 G1", "statement": "几何 Langlands 对应可解释为 Hitchin 纤维化的镜像对称。", "proof": {"status": "none", "gap_note": "纲领性框架，依赖 SYZ 与 KW/GW 的物理图景。"}, "source": "§1–§2 / p.3–15"}],
    ["把镜像对称当成逐点同构；它只在一般纤维上给 T-对偶，整体还要处理单值群与 gerbe。"],
    ["geometric-endoscopy", "hitchin-fibration", "baa-to-d-module"],
    [src("§1 Introduction / §2 Duality, Branes, and Endoscopy", [3, 15], "源码/sections/s01-intro.tex:L1-L220")],
    "据 §1–§2 与资料卡 G1 重写；术语按工程 GLOSSARY（endoscopy=内窥、Hitchin fibration=Hitchin 纤维化）。",
))

C.append(card(
    "geometric-endoscopy", "§1.5",
    "几何内窥",
    ["geometric endoscopy", "endoscopy", "orbifold singularity"],
    "当 Hitchin 纤维出现轨形奇点时，对应的局部系统有有限自同构群 $\\Gamma$；B-模型一侧的膜范畴按 $\\mathrm{Rep}(\\Gamma)$ 分裂，这就是几何内窥。",
    "内窥在 Hitchin 纤维化的哪一侧出现？它和经典内窥是什么关系？",
    "设 $b\\in\\boldsymbol B$ 是 Hitchin 底的点，$\\mathcal E$ 是对应的 ${}^{L}G$-局部系统。若 $\\mathcal E$ 的自同构群 $\\Gamma$ 有限，则 $\\mathcal M_H(G)_b$ 是带 $\\Gamma$-作用的轨形；其 B-膜范畴等价于 $\\mathrm{Rep}(\\Gamma)$，A-模型一侧分解为分数膜。",
    "$\\Gamma=\\mathrm{Aut}(\\mathcal E)$；$\\mathrm{Rep}(\\Gamma)$：有限群表示范畴；$\\mathcal M_H(G)_b$：Hitchin 纤维。",
    [
        "几何内窥是 Hitchin 纤维的轨形现象，不是另起一套对应。",
        "经典内窥的稳定化与 $L$-包，是同一现象的算术影子。",
        "Ngô 基本引理中的支撑定理与 $\\kappa$-分解，是几何内窥的算术对应物。",
    ],
    ["$\\mathcal M_H(G)_b/\\Gamma$", "$\\mathrm{Coh}(\\mathcal M_H(G)_b)^\\Gamma\\simeq\\mathrm{Rep}(\\Gamma)$"],
    [{"name": "总纲 G2", "statement": "轨形奇点的 B-膜范畴等价于 $\\mathrm{Rep}(\\Gamma)$。", "proof": {"status": "sketch", "gap_note": "标准轨形图像；本文在亏格一例中显式验证。"}, "source": "§1.1、§2.2、§9.1 / p.4–15、111–113"}],
    ["把 $\\Gamma$ 当成全局自同构群；它只是该纤维上的自同构群，随 $b$ 变化。"],
    ["geometric-langlands-mirror-symmetry", "fractional-brane", "endoscopic-splitting"],
    [src("§1.5 Geometric Endoscopy", [8, 9], "源码/sections/s01-intro.tex:L221-L300")],
    "据 §1.5 与资料卡 G2 重写；经典内窥的对照见卡 classical-endoscopy。",
))

C.append(card(
    "fractional-brane", "§1.5、§9.3",
    "分数膜",
    ["fractional brane", "fractional A-brane"],
    "在奇异 Hitchin 纤维上，$\\Gamma$ 的每个不可约表示对应一个分数膜；正则膜是这些分数膜的直和。",
    "为什么奇异纤维上的膜要按 $\\Gamma$ 的表示分裂？",
    "设 $\\mathcal M_H(G)_b$ 带 $\\Gamma$-作用。A-模型一侧的膜范畴分解为 $\\mathrm{Rep}(\\Gamma)$ 的直和项；对应每个不可约表示 $R$ 的对象称为分数膜 $\\mathcal A_R$。正则膜是 $\\bigoplus_R R^*\\otimes\\mathcal A_R$。",
    "$R\\in\\mathrm{Irrep}(\\Gamma)$；$\\mathcal A_R$：分数膜；$\\mathcal A_{\\mathrm{Reg}}$：正则膜。",
    [
        "分数膜不是“部分定义的膜”，而是按表示标签的不可约对象。",
        "只有分数膜的和才满足 't Hooft 算子的本征方程。",
        "亏格一例中 $\\Gamma=\\mathbb Z_2$，两个分数膜无法在普通 B-模型中区分。",
    ],
    ["$\\mathcal A_{\\mathrm{Reg}(\\Gamma)}=\\bigoplus_R R^*\\otimes\\mathcal A_R$"],
    [{"name": "总纲 G3", "statement": "$\\Gamma$ 的不可约表示对应分数膜，正则膜是直和。", "proof": {"status": "sketch", "gap_note": "核心机制；亏格一例显式验证。"}, "source": "§1.1、§2.2、§9.3 / p.4–15、111–115"}],
    ["把分数膜当成普通膜的直和项而忽略 $\\Gamma$-作用；标签 $R$ 是数据的一部分。"],
    ["geometric-endoscopy", "gerbe-twisting", "eigenbrane"],
    [src("§1.5 / §9.3", [8, 9, 114, 115], "源码/sections/s01-intro.tex:L221-L300")],
    "据 §1.5、§9.3 与资料卡 G3/G4 重写。",
))

C.append(card(
    "endoscopic-splitting", "§1.5、§6.4",
    "内窥分裂",
    ["endoscopic splitting", "Hecke eigensheaf splitting"],
    "内窥局部系统对应的正则 Hecke 本征层按 $\\Gamma$ 的不可约表示分裂，重数为表示的维数。",
    "内窥在 Hecke 本征层上留下什么可见痕迹？",
    "设 $\\mathcal E$ 是内窥 ${}^{L}G$-局部系统，$\\Gamma=\\mathrm{Aut}(\\mathcal E)$ 有限。对应的正则 Hecke 本征层 $\\mathcal F$ 分解为 $\\bigoplus_R R\\otimes\\mathcal F_R$，其中 $R$ 取遍 $\\Gamma$ 的不可约表示；每个 $\\mathcal F_R$ 是分数 Hecke 本征层。",
    "$\\mathcal F$：正则 Hecke 本征层；$\\mathcal F_R$：分数本征层；$R$：$\\Gamma$ 的不可约表示。",
    [
        "分裂的重数等于 $\\dim R$，不是 1。",
        "分裂后的层满足分数 Hecke 性质，而不是普通 Hecke 性质。",
        "在函数域情形，分裂对应 $L$-包的经典结构。",
    ],
    ["$\\mathcal F=\\bigoplus_R R\\otimes\\mathcal F_R$"],
    [{"name": "预言 P1", "statement": "内窥本征层按 $\\Gamma$ 的不可约表示分裂，重数为维数。", "proof": {"status": "none", "gap_note": "依赖 A-膜/D-模对应；本文给几何论证与亏格一例。"}, "source": "§1.5 / p.8–9"}],
    ["把“分裂”理解成直和分解而忽略重数；重数 $\\dim R$ 是内窥的算术内容。"],
    ["geometric-endoscopy", "fractional-hecke-eigensheaf", "hecke-eigensheaf"],
    [src("§1.5 / §6.4", [8, 9, 82, 83], "源码/sections/s01-intro.tex:L221-L300")],
    "据 §1.5、§6.4 与资料卡 P1/C1 重写。",
))

C.append(card(
    "hitchin-fibration", "§2–§3",
    "Hitchin 纤维化",
    ["Hitchin fibration", "Hitchin system"],
    "Hitchin 纤维化把 Higgs 对 $(E,\\varphi)$ 送到特征多项式 $a=\\chi(\\varphi)$；一般纤维是对偶环面，奇异纤维是内窥的舞台。",
    "Hitchin 纤维化的纤维为什么是环面？奇异纤维长什么样？",
    "设 $C$ 为光滑射影曲线，$\\mathcal M_H(G)$ 为 $G$-Higgs 丛模空间。Hitchin 映射 $f:\\mathcal M_H(G)\\to\\boldsymbol B$ 由 $\\varphi$ 的特征多项式给出；在正则点 $b$ 上，纤维 $\\mathcal M_H(G)_b$ 是 $\\mathrm{Prym}$ 的 torsor，非正则点处退化。",
    "$\\mathcal M_H(G)$：Higgs 丛模空间；$\\boldsymbol B=\\bigoplus H^0(C,K_C^{\\otimes d})$：Hitchin 底；$f$：Hitchin 映射。",
    [
        "一般纤维是环面（复环面），因为 Higgs 场的本征值给出一组线丛。",
        "奇异纤维对应本征值碰撞；轨形奇点给出内窥群。",
        "亏格一例中 $SL_2$ 的奇异纤维分裂为两条 $\\mathbb{CP}^1$。",
    ],
    ["$f:\\mathcal M_H(G)\\to\\boldsymbol B$", "$\\mathcal M_H(G)_b\\cong \\mathrm{Prym}(\\Sigma_b/C)$"],
    [{"name": "标准构造", "statement": "Hitchin 映射的纤维在正则点处是环面 torsor。", "proof": {"status": "cited", "gap_note": "标准 Hitchin 理论；本文引用并用于构造。"}, "source": "§2–§3 / p.13–42"}],
    ["把 Hitchin 纤维当成向量空间；它是环面 torsor，没有典范基点。"],
    ["geometric-langlands-mirror-symmetry", "spectral-cover"],
    [src("§2 Duality, Branes, and Endoscopy / §3 Explicit Example", [13, 42], "源码/sections/s02-duality.tex:L1-L200")],
    "据 §2–§3 与资料卡技术坐标重写。",
))

C.append(card(
    "spectral-cover", "§5.1–§5.2",
    "谱覆盖",
    ["spectral cover", "cameral cover"],
    "谱覆盖把 Hitchin 纤维写成覆盖曲线上的线丛/无挠层；$SL_2$ 情形是二重覆盖 $z^2+\\det\\varphi=0$。",
    "为什么 Hitchin 纤维可以换成谱覆盖上的线丛？",
    "对 $G=SL_2$，Higgs 场 $\\varphi$ 的特征方程给出二重覆盖 $\\Sigma\\to C$；每个 Higgs 丛对应 $\\Sigma$ 上一个满足次数条件的线丛 $L$。对一般 $G$，用 cameral cover 代替。",
    "$\\Sigma$：谱曲线；$L$：$\\Sigma$ 上的线丛；$\\mathrm{Prym}(\\Sigma/C)$：Hitchin 纤维。",
    [
        "谱覆盖把非线性 Hitchin 方程变成线上的线性数据。",
        "$L$ 的次数对应 't Hooft 电荷；这是后文 Hecke 对偶的关键。",
        "谱覆盖的分支数在奇异纤维处下降，产生分数膜。",
    ],
    ["$z^2+\\det\\varphi=0$", "$\\mathcal M_H(SL_2)_b\\cong\\mathrm{Prym}(\\Sigma/C)$"],
    [{"name": "构造 S1", "statement": "Hitchin 纤维可实现为谱覆盖上满足次数条件的线丛模空间。", "proof": {"status": "cited", "gap_note": "标准谱覆盖构造；本文引用。"}, "source": "§5.1–§5.2 / p.56–64"}],
    ["把谱覆盖当成无分歧覆盖；分歧点正是奇异纤维与分数膜出现的地方。"],
    ["hitchin-fibration", "t-hooft-hecke-duality"],
    [src("§5.1–§5.2", [56, 64], "源码/sections/s05a-spectral.tex:L1-L260")],
    "据 §5.1–§5.2 与资料卡 S1/S2 重写。",
))

C.append(card(
    "baa-to-d-module", "§4.1–§4.3",
    "BAA 膜到 D-模",
    ["BAA brane", "D-module", "twisted D-module"],
    "BAA 扭化把边界条件送到 $\\mathrm{Bun}_G$ 上的 D-模；由于 $K^{1/2}$ 没有典范选择，典范对象是扭 D-模。",
    "为什么 BAA 膜给出 D-模而不是普通层？扭化从哪里来？",
    "A-膜沿 $\\mathrm{Bun}_G$ 的余切方向局部化，半无限上同调给出 D-模。$K^{1/2}$ 的选择不是典范的，因此只能得到 $K^{1/2}\\otimes E$ 型的扭 D-模；只有在该扭化为零时才得到普通 D-模。",
    "$\\mathrm{Bun}_G$：$G$-丛模空间；$K$：典范线丛；$E$：扭化线丛。",
    [
        "D-模的平坦截面是局部系统，对应 BAA 膜的边界自由度。",
        "扭化不是技术装饰；它决定分数膜能否被普通 D-模看见。",
        "Hecke 本征层是带 Hecke 作用的 D-模，不是任意 D-模。",
    ],
    ["$\\mathcal D^{\\mathrm{tw}}\\text{-mod}(\\mathrm{Bun}_G)$"],
    [{"name": "构造 D1", "statement": "A-膜典范地给出扭 D-模，而非通常 D-模。", "proof": {"status": "sketch", "gap_note": "半无限上同调构造；本文给论证，未逐式复述。"}, "source": "§4.1–§4.3 / p.42–46"}],
    ["把 BAA 膜等同于任意 D-模；只有带特定奇点与特征簇的 D-模才来自边界条件。"],
    ["geometric-langlands-mirror-symmetry", "hecke-eigensheaf", "gerbe-twisting"],
    [src("§4.1–§4.3", [42, 46], "源码/sections/s04a-branes.tex:L1-L220")],
    "据 §4.1–§4.3 与资料卡 D1 重写。",
))

C.append(card(
    "hecke-eigensheaf", "§5–§6",
    "Hecke 本征层",
    ["Hecke eigensheaf", "Hecke eigen-D-module"],
    "Hecke 本征层是带 Hecke 算子作用的 D-模，其本征值由一个 ${}^{L}G$-局部系统给出。",
    "Hecke 本征层的本征值到底是什么？",
    "设 $\\mathcal F$ 是 $\\mathrm{Bun}_G$ 上的 D-模。对每个 $V\\in\\mathrm{Rep}({}^{L}G)$，Hecke 算子 $H_V$ 作用在 $\\mathcal F$ 上；若 $H_V(\\mathcal F)\\cong \\mathcal V\\otimes\\mathcal F$，其中 $\\mathcal V$ 是由局部系统 $\\mathcal E$ 关联的向量丛，则称 $\\mathcal F$ 是以 $\\mathcal E$ 为本征值的 Hecke 本征层。",
    "$\\mathcal F$：Hecke 本征层；$\\mathcal E$：${}^{L}G$-局部系统；$H_V$：Hecke 算子。",
    [
        "本征值是局部系统，不是标量。",
        "Hecke 本征层是几何 Langlands 对应的“函数侧”对象。",
        "内窥时本征层按 $\\Gamma$ 的表示分裂，得到分数本征层。",
    ],
    ["$H_V(\\mathcal F)\\cong\\mathcal V\\otimes\\mathcal F$"],
    [{"name": "定义", "statement": "以 $\\mathcal E$ 为本征值的 Hecke 本征层满足 Hecke 本征方程。", "proof": {"status": "none", "gap_note": "定义性陈述；存在性由几何 Langlands 对应预言。"}, "source": "§5–§6 / p.56–87"}],
    ["把本征值当成一个数；它是局部系统，带有单值群信息。"],
    ["endoscopic-splitting", "fractional-hecke-eigensheaf", "baa-to-d-module"],
    [src("§5–§6", [56, 87], "源码/sections/s05a-spectral.tex:L1-L260")],
    "据 §5–§6 与资料卡 S1/C1 重写。",
))

C.append(card(
    "fractional-hecke-eigensheaf", "§6.5、§8.6",
    "分数 Hecke 本征层",
    ["fractional Hecke eigensheaf", "fractional Hecke operator"],
    "分数 Hecke 本征层满足带分数平移的 Hecke 方程；它是内窥分裂后得到的对象，本征值不再是单个局部系统。",
    "分数 Hecke 的“分数”从哪里来？",
    "当谱覆盖有分歧时，Hecke 算子的平移只能按分支的分数次幂定义；对应的本征层 $\\mathcal F_R$ 满足 $H_V(\\mathcal F_R)\\cong\\mathcal V_R\\otimes\\mathcal F_R$，其中 $\\mathcal V_R$ 是 $\\Gamma$ 的表示 $R$ 关联的扭化局部系统。",
    "$R\\in\\mathrm{Irrep}(\\Gamma)$；$\\mathcal F_R$：分数本征层；$\\mathcal V_R$：扭化局部系统。",
    [
        "分数不是“部分定义的算子”，而是谱覆盖分支的分数平移。",
        "分数本征层的直和才是正则 Hecke 本征层。",
        "在函数域情形，分数本征函数对应 $L$-包。",
    ],
    ["$H_V(\\mathcal F_R)\\cong\\mathcal V_R\\otimes\\mathcal F_R$"],
    [{"name": "定义 C2", "statement": "分数 Hecke 本征层满足 (6.11) 型的分数 Hecke 方程。", "proof": {"status": "sketch", "gap_note": "定义加论证；存在性在亏格一与函数域情形验证。"}, "source": "§6.5 / p.84–87"}],
    ["把分数本征层与普通本征层混为一谈；它们的本征值扭化不同。"],
    ["endoscopic-splitting", "hecke-eigensheaf", "sl2-l-packets"],
    [src("§6.5 / §8.6", [84, 87, 104, 108], "源码/sections/s06-categories.tex:L1-L180")],
    "据 §6.5、§8.6 与资料卡 C2/F1 重写。",
))

C.append(card(
    "classical-endoscopy", "§1.4",
    "经典内窥",
    ["classical endoscopy", "endoscopic group", "stable trace formula"],
    "经典内窥用内窥群 $H$ 的稳定迹公式来补 $G$ 的稳定化；自同构群有限的局部系统对应内窥数据。",
    "经典内窥与几何内窥共享什么结构？",
    "设 $G$ 为约化群，$H$ 为内窥群，$\\Gamma$ 为局部系统的自同构群。经典内窥的转移因子 $\\Delta$ 把 $G$ 的轨道积分与 $H$ 的稳定轨道积分配对；稳定化公式把 $G$ 的迹公式写成内窥群的贡献之和。",
    "$H$：内窥群；$\\Gamma$：自同构群；$\\Delta$：转移因子。",
    [
        "内窥不是“更大的群”，而是与 $G$ 共享根数据的群。",
        "稳定化把不稳定轨道积分写成内窥群的稳定积分。",
        "几何内窥的 $\\Gamma$ 与经典内窥的自同构群是同一个东西的两种表现。",
    ],
    ["$I^{\\mathrm{st}}_G(f)=\\sum_H \\iota(G,H)\\hat I^{\\mathrm{st}}_H(f^H)$"],
    [{"name": "经典内窥总纲", "statement": "稳定迹公式按内窥群展开。", "proof": {"status": "cited", "gap_note": "标准内窥理论；本文引用 [LL]、[N1]。"}, "source": "§1.4 / p.6–8"}],
    ["把内窥群当成 $G$ 的子群；它一般不是子群，只是共享根数据。"],
    ["geometric-endoscopy", "stabilization", "ngos-support-theorem"],
    [src("§1.4 Classical Endoscopy", [6, 8], "源码/sections/s01-intro.tex:L160-L220")],
    "据 §1.4 与资料卡技术坐标重写。",
))

C.append(card(
    "stabilization", "§1.4、§7",
    "稳定化",
    ["stabilization", "stable trace formula"],
    "稳定化把迹公式中的不稳定轨道积分重新组织成稳定轨道积分与内窥群贡献之和，使迹公式可逐群比较。",
    "为什么需要稳定化？",
    "Arthur–Selberg 迹公式的几何侧按共轭类组织，但共轭类可能不稳定；稳定化用转移因子把 $G$ 的轨道积分与内窥群 $H$ 的稳定轨道积分配对，从而把迹公式写成稳定项之和。",
    "$I_G$：轨道积分；$I^{\\mathrm{st}}_G$：稳定轨道积分；$\\iota(G,H)$：转移因子。",
    [
        "稳定化是内窥的分类工具，不是技术修补。",
        "基本引理是稳定化的关键输入；Ngô 证明的正是它。",
        "几何内窥给出稳定化的几何解释。",
    ],
    ["$I_G(f)=\\sum_H \\iota(G,H) I^{\\mathrm{st}}_H(f^H)$"],
    [{"name": "稳定化总纲", "statement": "迹公式的几何侧可写成内窥群稳定项之和。", "proof": {"status": "cited", "gap_note": "标准内窥/稳定化理论；本文引用。"}, "source": "§1.4、§7 / p.6–8、87–96"}],
    ["把稳定化当成“把不稳定项扔掉”；它是重新配对，不是丢弃。"],
    ["classical-endoscopy", "ngos-support-theorem", "sl2-l-packets"],
    [src("§1.4 / §7", [6, 8, 87, 96], "源码/sections/s01-intro.tex:L160-L220")],
    "据 §1.4、§7 与资料卡技术坐标重写。",
))

C.append(card(
    "ngos-support-theorem", "§1.6",
    "Ngô 支撑定理",
    ["Ngô support theorem", "support theorem", "kappa decomposition"],
    "Ngô 的支撑定理说 Hitchin 纤维的支撑在 $\\kappa$-分解下由端点的稳定化决定；它是基本引理证明的几何核心。",
    "支撑定理与几何内窥有什么关系？",
    "对 $a\\in\\boldsymbol B$，Hitchin 纤维 $\\mathcal M_a$ 的支撑被 Ngô 的 $\\kappa$-分解描述；支撑的每个层片对应一个内窥群，端点由稳定化给出。",
    "$\\kappa$：Ngô 的分解不变量；$\\mathcal M_a$：Hitchin 纤维；$\\boldsymbol P_a$：Prym 簇。",
    [
        "支撑定理把 Hitchin 纤维的几何分解成内窥层片。",
        "$\\kappa$-分解的参数是内窥数据的算术版本。",
        "基本引理的证明用支撑定理把轨道积分化为端点计算。",
    ],
    ["$\\mathcal M_a=\\bigcup_{\\kappa}\\mathcal M_{a,\\kappa}$"],
    [{"name": "支撑定理", "statement": "Hitchin 纤维的支撑由 $\\kappa$-分解与内窥端点描述。", "proof": {"status": "cited", "gap_note": "Ngô 的定理；本文只引用其结论。"}, "source": "§1.6 / p.10–12"}],
    ["把支撑定理当成“纤维的支撑是闭集”这种平凡陈述；它说的是支撑的层片结构。"],
    ["geometric-endoscopy", "classical-endoscopy", "stabilization"],
    [src("§1.6 Connection With The Work Of B.-C. Ngô", [10, 12], "源码/sections/s01-intro.tex:L300-L380")],
    "据 §1.6 与资料卡技术坐标重写；Ngô 工程见 SY02-85。",
))

C.append(card(
    "sl2-l-packets", "§11",
    "SL2 的 L-包",
    ["L-packet", "SL2 L-packet", "endoscopic packet"],
    "附录用 Whittaker 函数显式构造 $SL_2$ 的 L-包，验证内窥分裂与定理 7.1 的奇偶判据。",
    "$SL_2$ 的 L-包为什么不是单个表示？",
    "对 $SL_2$，一个 $PGL_2$-局部系统可能对应两个 $SL_2$-表示，它们组成一个 L-包；内窥分裂把正则 Hecke 本征层分成两个分数本征层，对应包内两个元素。",
    "$L$-包：同一 L-参数下的表示集合；$\\Pi_\\sigma$：包；$\\mathrm{Wh}$：Whittaker 函数。",
    [
        "L-包的大小由内窥群（这里是 $\\mathbb Z_2$）控制。",
        "定理 7.1 的 $\\#S$ 奇偶判据是包结构的算术表现。",
        "附录用 Whittaker 函数给出显式验证。",
    ],
    ["$\\Pi_\\sigma=\\{\\pi_+,\\pi_-\\}$"],
    [{"name": "定理 7.1 / 附录", "statement": "$SL_2$ 的 L-包由两个表示组成，内窥分裂给出两个分数本征层。", "proof": {"status": "cited", "gap_note": "附录用 Whittaker 函数证明；本文引用。"}, "source": "§11 / p.124–127"}],
    ["把 L-包当成单个表示；包内元素共享 L-参数但不相同。"],
    ["fractional-hecke-eigensheaf", "classical-endoscopy", "stabilization"],
    [src("§11 Appendix. L-packets for SL2", [124, 127], "源码/sections/s11-appendix.tex:L1-L220")],
    "据 §11 与资料卡 W1/T7.1 重写。",
))

C.append(card(
    "gerbe-twisting", "§10",
    "gerbe 扭转",
    ["gerbe", "B-field", "twisted D-module"],
    "Hitchin 纤维只是 torsor，没有典范基点；B-模型必须用 $\\mathbb C^\\times$-gerbe 扭转，才能把两张分数膜区分开。",
    "为什么需要 gerbe，而不是普通线丛？",
    "设 $\\mathcal M_H({}^{L}G)$ 是 B-模型模空间。它没有典范基点，B-场给出一个 $\\mathbb C^\\times$-gerbe $\\mathcal G$；B-膜是 $\\mathcal G$-twisted 相干层。gerbe 的类在 $H^2$ 中，不是线丛的 $H^1$。",
    "$\\mathcal G$：$\\mathbb C^\\times$-gerbe；$[\\mathcal G]\\in H^2(\\mathcal M,\\mathbb C^\\times)$；twisted sheaf。",
    [
        "gerbe 不是“带群作用的层”；它局部是一叠。",
        "gerbe 扭转吸收两张分数膜的配对歧义。",
        "只有 gerbe 类为零时，twisted D-模才等同普通 D-模。",
    ],
    ["$[\\mathcal G]\\in H^2(\\mathcal M,\\mathbb C^\\times)$"],
    [{"name": "解释 G6", "statement": "B-模型需用 gerbe 扭转，分数膜在普通 B-模型中不可区分。", "proof": {"status": "none", "gap_note": "解释性/一致性论证，不是定理。"}, "source": "§10 / p.119–124"}],
    ["把 gerbe 当成线丛；线丛的类在 $H^1$，gerbe 在 $H^2$。"],
    ["fractional-brane", "baa-to-d-module", "geometric-langlands-mirror-symmetry"],
    [src("§10 Gerbes", [119, 124], "源码/sections/s10-gerbes.tex:L1-L220")],
    "据 §10 与资料卡 G6/G7 重写。",
))

C.append(card(
    "t-hooft-hecke-duality", "§5.3",
    "'t Hooft 算子与 Hecke 算子的对偶",
    ["'t Hooft operator", "Hecke operator", "Wilson operator"],
    "镜像对称把 't Hooft 算子送到 Hecke 算子：前者在规范场一侧，后者在 $\\mathrm{Bun}_G$ 一侧；本征值由 ${}^{L}G$-局部系统给出。",
    "'t Hooft 算子与 Hecke 算子为什么是一对？",
    "在 A-模型一侧，'t Hooft 算子由 ${}^{L}G$ 的表示标记；在 B-模型一侧，Hecke 算子作用在 $\\mathrm{Bun}_G$ 的 D-模上。镜像对称把两者配对，使 Hecke 本征层的本征值等于 't Hooft 算子的标签所对应的局部系统。",
    "$T_V$：'t Hooft 算子；$H_V$：Hecke 算子；$V\\in\\mathrm{Rep}({}^{L}G)$。",
    [
        "'t Hooft 算子的标签是 ${}^{L}G$ 的表示，不是 $G$ 的表示。",
        "Hecke 算子的本征值是局部系统，不是标量。",
        "配对不是把算子等同，而是把两个范畴里的对象对应起来。",
    ],
    ["$T_V\\leftrightarrow H_V$"],
    [{"name": "对偶 S4/T", "statement": "镜像对称把 't Hooft 算子与 Hecke 算子配对。", "proof": {"status": "sketch", "gap_note": "物理图景加几何论证；本文用谱覆盖计算支持。"}, "source": "§5.3 / p.64–72"}],
    ["把 't Hooft 算子当成 Wilson 算子；两者标签群不同（$G$ vs ${}^{L}G$）。"],
    ["spectral-cover", "hecke-eigensheaf", "geometric-langlands-mirror-symmetry"],
    [src("§5.3", [64, 72], "源码/sections/s05b-hecke.tex:L1-L260")],
    "据 §5.3 与资料卡 S4 重写。",
))

C.append(card(
    "eigenbrane", "§1.5、§9.1",
    "本征膜",
    ["eigenbrane", "Hecke eigenbrane"],
    "本征膜是 't Hooft 算子的本征对象；在正则情形它等于 Hecke 本征层，在内窥情形它分裂为分数本征膜。",
    "本征膜与 Hecke 本征层是什么关系？",
    "在 A-模型一侧，'t Hooft 算子 $T_V$ 作用在膜上；本征膜满足 $T_V\\cdot\\mathcal A\\cong V\\otimes\\mathcal A$。镜像对称把它送到 B-模型一侧的 Hecke 本征层；内窥时 $V$ 换成 $\\Gamma$ 的表示，得到分数本征膜。",
    "$\\mathcal A$：本征膜；$T_V$：'t Hooft 算子；$V$：${}^{L}G$ 的表示。",
    [
        "本征膜是 A-模型概念，Hecke 本征层是 B-模型概念。",
        "内窥时本征膜按 $\\Gamma$ 的表示分裂。",
        "正则本征膜是分数本征膜的直和。",
    ],
    ["$T_V\\cdot\\mathcal A\\cong V\\otimes\\mathcal A$"],
    [{"name": "定义", "statement": "本征膜是 't Hooft 算子的本征对象。", "proof": {"status": "none", "gap_note": "定义性；存在性由镜像对称预言。"}, "source": "§1.5、§9.1 / p.8–9、111–114"}],
    ["把本征膜与 Hecke 本征层当成同一范畴的对象；它们只在镜像对称下对应。"],
    ["fractional-brane", "hecke-eigensheaf", "t-hooft-hecke-duality"],
    [src("§1.5 / §9.1", [8, 9, 111, 114], "源码/sections/s09-other.tex:L1-L220")],
    "据 §1.5、§9.1 与资料卡 G4 重写。",
))

os.makedirs(OUT, exist_ok=True)
for c in C:
    path = os.path.join(OUT, c["id"].split("/")[-1] + ".json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(c, f, ensure_ascii=False, indent=2)
        f.write("\n")
print(f"wrote {len(C)} cards to {OUT}")
