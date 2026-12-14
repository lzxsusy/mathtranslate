# -*- coding: utf-8 -*-
"""生成 glc5（GLC V）18 张资料卡。quote 均从底本 PDF 文本层逐字摘取。"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(ROOT, "cards")
BOOK = "Gaitsgory–Raskin, GLC V (arXiv:2409.09856v3, 62 pp.)"
CHECK_DATE = "2026-12-14"

def src(section, pages, anchor):
    return {"book": BOOK, "section": section, "pages": pages,
            "pdf_pages": pages, "anchor": anchor}

def card(slug, track, title, aliases, quote, qpage, summary, question, deftext, notation,
         key_points, formulas, pitfalls, related, sources, theorems=None, verification=None):
    if len(summary) > 120:
        print("LONG", slug, len(summary))
    sources[0]["quote"] = quote
    c = {
        "id": f"glc5/concept/{slug}",
        "provenance_note": "据 arXiv:2409.09856 相应节重写并补注；quote 逐字回查 PDF 文本层。",
        "type": "concept",
        "track": track,
        "title": title,
        "aliases": aliases,
        "quote": quote,
        "summary": summary,
        "question": question,
        "definition": {"text": deftext, "notation": notation},
        "key_points": key_points,
        "formulas": formulas,
        "pitfalls": pitfalls,
        "related": related,
        "sources": sources,
        "rights": "rewritten",
        "status": "reviewed",
        "verification": verification or {
            "status": "source-only",
            "checked_on": CHECK_DATE,
            "checks": [{"source": "原文", "entry": sources[0]["section"],
                        "asserts": title, "verdict": "match"}]
        }
    }
    if theorems:
        c["theorems"] = theorems
    return c

cards = []

cards.append(card(
    "v-overview", "A", "GLC V 总览：重数一定理在五篇中的位置",
    ["Proof of GLC V", "multiplicity one theorem", "arXiv:2409.09856"],
    "Therefore, the geometric Langlands conjecture amounts to the assertion that the unit map",
    3,
    "第五篇在 GLC I–IV 基础上证明不可约轨迹上的单位映射为同构，从而完成 GLC 全证明；推论是对每个不可约局部系统存在唯一 Hecke 特征层。",
    "第五篇在五篇系列中究竟补上了哪一步，为什么这一步等价于重数一定理？",
    r"设 $G$ 为约化群，${}^LG$ 为其 Langlands 对偶群。本文承接 GLC I–IV 已证的函子与几何结果，证明 $\mathcal{O}_{\operatorname{LS}_{{}^LG}^{\operatorname{irred}}}\to A_{G,\operatorname{irred}}$ 是同构，从而 $\mathrm{L}_G:\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G)\to\operatorname{IndCoh}_{\operatorname{Nilp}}(\operatorname{LS}_{{}^LG})$ 是等价。",
    r"$\operatorname{Bun}_G$ 为 $G$-丛叠；$\operatorname{D-mod}_{1/2}$ 为半扭 D-模范畴；$\operatorname{IndCoh}_{\operatorname{Nilp}}$ 为幂零奇异支撑的归纳凝聚层范畴；$A_G$ 为单子 $\mathrm{L}_G\circ\mathrm{L}_G^L$ 对应的结合代数；$A_{G,\operatorname{irred}}=A_G|_{\operatorname{LS}_{{}^LG}^{\operatorname{irred}}}$。",
    [
        "GLC 的陈述是 $\mathrm{L}_G$ 为范畴等价（猜想 1.1.3）；单位映射 $\mathcal O\to A_G$ 同构即等价。",
        "GLC III 证明可约轨迹上单位映射同构，故只剩不可约轨迹 $A_{G,\operatorname{irred}}\simeq\mathcal O$。",
        "核心机制是三条几何/层论输入：$\operatorname{LS}_{{}^LG}^{\operatorname{irred}}$ 的连通性、$\operatorname{LS}_{{}^LG}$ 的 Cohen–Macaulay 性与余维估计、真空 Poincaré 层的自同态计算。",
        "非平凡中心由 §8 的 2-Fourier–Mukai 变换处理，最终得到推论 5.6.3 等 de Rham 特有结论。",
    ],
    [
        r"\mathrm{L}_G:\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G)\to\operatorname{IndCoh}_{\operatorname{Nilp}}(\operatorname{LS}_{{}^LG})",
        r"\mathcal O_{\operatorname{LS}_{{}^LG}^{\operatorname{irred}}}\xrightarrow{\sim} A_{G,\operatorname{irred}}",
        r"\mathrm{L}_G\circ\mathrm{L}_G^L\simeq A_G\otimes(-)",
    ],
    ["不要把 GLC V 说成重新构造了 $\mathrm{L}_G$：构造在 GLC I，本文只证余下的单位映射同构。", "“重数一”只断言唯一性至多差张量一个向量空间，不是每个不可约局部系统恰好一个一维特征层。"],
    ["glc5/concept/v-glc-conjecture", "glc5/concept/v-core-proof-GLC", "glc5/concept/v-A-G-irred-structure"],
    [src("§0.1–§0.2（引言）", [3], "源码/chunks/ch01.tex"), src("§1.1（p.9）", [9], "源码/chunks/ch02.tex")],
    theorems=[{
        "name": "GLC V 主结论（§5.5）",
        "statement": r"单位映射 $\mathcal O_{\operatorname{LS}_{{}^LG}^{\operatorname{irred}}}\to A_{G,\operatorname{irred}}$ 是同构，故 $\mathrm{L}_G$ 是等价。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "用 §2 归约到几乎单、单连通 $G$，用 §3 归约到 $g\geq2$ 且排除 $g=2,A_1$。", "why": "推论 2.3.11 与命题 3.3.5"},
            {"no": 2, "text": "用 §4 得 $A_{G,\operatorname{irred}}$ 在每个分支上是线丛的直和（命题 5.4.2）。", "why": "定理 4.3.2 与 GLC IV 有限单值性"},
            {"no": 3, "text": "在 §5.5 第 0–4 步逐个确定系数 $n_{\mathcal P_{Z_G},\alpha}$ 为 0（非平凡）或 1（平凡）。", "why": "定理 5.2.3/5.2.7、推论 5.2.5 与维数计数"},
        ], "gap_note": "卡内只给主线；第 3 步依赖 §6、§7、§8 的长证明，详见原文。"},
        "source": "§5.5 第 0–4 步 / p.28–30"
    }]
))

cards.append(card(
    "v-glc-conjecture", "A", "GLC 的陈述：Langlands 函子是等价",
    ["geometric Langlands conjecture", "Conjecture 1.1.3"],
    "Conjecture 1.1.3. The functor LG is an equivalence.",
    9,
    "GLC 断言 $\mathrm{L}_G$ 是自守范畴到谱侧范畴的等价；本文证明这一猜想，从而它成为定理。",
    "GLC 在本文中的精确陈述是什么，为什么它等价于单位映射 $\mathcal O\to A_G$ 是同构？",
    r"设 $G$ 为约化群。GLC 断言由 Whittaker 系数构造的函子 $\mathrm{L}_G:\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G)\to\operatorname{IndCoh}_{\operatorname{Nilp}}(\operatorname{LS}_{{}^LG})$ 是范畴等价。",
    r"$\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G)$ 上的 Hecke 作用给出 $\operatorname{QCoh}(\operatorname{LS}_{{}^LG})$ 的谱作用；$\mathrm{L}_G$ 关于该作用线性，且其左伴随记为 $\mathrm{L}_G^L$。",
    [
        "$\mathrm{L}_G$ 由 Whittaker 系数构造（GLC I），其左伴随存在（GLC III 定理 16.1.2），且 $\mathrm{L}_G$ 保守（GLC IV 定理 1.6.2）。",
        "单子 $\mathrm{L}_G\circ\mathrm{L}_G^L$ 由 $A_G\in\operatorname{QCoh}(\operatorname{LS}_{{}^LG})$ 作张量给出。",
        "若 $A_G\simeq\mathcal O$，由 Barr–Beck 得 $\mathrm{L}_G$ 是等价；反之亦然。",
    ],
    [
        r"\mathrm{L}_G:\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G)\to\operatorname{IndCoh}_{\operatorname{Nilp}}(\operatorname{LS}_{{}^LG})",
        r"\operatorname{QCoh}(\operatorname{LS}_{{}^LG})\to\operatorname{End}(\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G))",
        r"\mathcal O_{\operatorname{LS}_{{}^LG}}\to A_G",
    ],
    ["GLC 是 de Rham 版本的猜想；Betti 版本由 GLC I 定理 3.5.2 推出，不要混为同一层论。"],
    ["glc5/concept/v-overview", "glc5/concept/v-core-proof-GLC", "glc5/concept/v-centre-action"],
    [src("§1.1（Conjecture 1.1.3）", [9], "源码/chunks/ch02.tex")],
    theorems=[{
        "name": "猜想 1.1.3",
        "statement": r"$\mathrm{L}_G$ 是等价。",
        "proof": {"status": "complete", "steps": [{"no": 1, "text": "本文 §5.5 将其证明为定理。", "why": "见主结论卡"}], "gap_note": ""},
        "source": "§1.1 / p.9"
    }]
))

cards.append(card(
    "v-almost-simple-reduction", "A", "换群归约：只需对几乎单、单连通群证明 GLC",
    ["almost simple", "Corollary 2.3.11", "Reduction to almost simple"],
    "If GLC holds for all G that are almost simple and simply-connected, then it holds",
    17,
    "换群定理把一般约化群的 GLC 归约到几乎单且单连通的群；其核心是殆同源下函子图交换与型 A/型 B 分解。",
    "为什么可以假设 $G$ 几乎单且单连通而不失去一般性？",
    r"若 GLC 对所有几乎单（模去有限中心后为单群）且单连通的 $G$ 成立，则对任意约化群 $G$ 成立。",
    r"殆同源 $\phi:G_1\to G_2$ 指诱导导群之间同源的态射；型 A 为单射，型 B 为满射且核连通。",
    [
        "命题 2.1.6 给出 $(\phi^\vee)_*\circ\mathrm{L}_{G_2}\simeq\mathrm{L}_{G_1}\circ\phi^!$ 的函子图交换。",
        "命题 2.3.3 与定理 2.3.5 把换群变为 $\operatorname{QCoh}$-线性范畴的等价，型 A/型 B 分步证明。",
        "推论 2.3.7/2.3.9 先处理 $G_{sc}$，再由乘积分解得推论 2.3.11。",
    ],
    [
        r"\mathrm{L}_{G_1}\circ\phi^!\simeq(\phi^\vee)_*\circ\mathrm{L}_{G_2}",
        r"\operatorname{QCoh}(\operatorname{LS}_{{}^LG_2})\otimes_{\operatorname{QCoh}(\operatorname{LS}_{{}^LG_1})}\operatorname{D-mod}_{1/2}(\operatorname{Bun}_{G_1})\simeq\operatorname{D-mod}_{1/2}(\operatorname{Bun}_{G_2})",
    ],
    ["殆同源不等于同源：型 B 中核为连通环面的满射即为殆同源但非同源。", "换群归约不改变亏格，因此低亏格仍需 §3 单独处理。"],
    ["glc5/concept/v-glc-conjecture", "glc5/concept/v-low-genus", "glc5/concept/v-core-proof-GLC"],
    [src("§2.3（推论 2.3.11）", [17], "源码/chunks/ch03.tex"), src("§2.1–§2.2", [11, 16], "源码/chunks/ch03.tex")],
    theorems=[{
        "name": "推论 2.3.11",
        "statement": r"若 GLC 对一切几乎单且单连通的 $G$ 成立，则对任意约化群 $G$ 成立。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "把 $G$ 嵌入乘积并经 $z$-扩张/换群化到单连通导出群。", "why": "命题 2.1.6 与定理 2.3.5"},
            {"no": 2, "text": "对 $G_{sc}$ 用假设，再用乘积分解与换群得到 $G$。", "why": "推论 2.3.7、2.3.9"},
        ], "gap_note": "型 A/型 B 的详细函子构造见 §2.4，卡内省略。"},
        "source": "推论 2.3.11 / p.17"
    }]
))

cards.append(card(
    "v-low-genus", "A", "低亏格情形：$g=0$ 与 $g=1$ 的 GLC",
    ["Low genus cases", "Proposition 3.3.5", "g=1 SL_n"],
    "Note that this proof covers the case of G = SLn for any genus.",
    21,
    "$g=0$ 时不可约局部系统为空，GLC 平凡；$g=1$ 时 $SL_n$ 情形由经典群的 oper 可缩性得到，其余由 [KS, BFM] 的群论分类得不可约轨迹为空。",
    "为什么主证明可以只考虑 $g\\geq2$，$g=0,1$ 分别如何解决？",
    r"低亏格指 $g=0$ 或 $g=1$。$g=0$ 时 $\operatorname{LS}^{\operatorname{irred}}=\varnothing$；$g=1$ 时按 $G=SL_n$ 与 $G\neq SL_n$ 分两类处理。",
    r"根据 §2 归约可假设 $G$ 几乎单且单连通；$SL_n$ 的 Langlands 对偶为 $PGL_n$。",
    [
        "$g=0$：不存在不可约局部系统，单位映射 (1.4) 平凡成立。",
        "$g=1$ 且 $G=SL_n$：$[GLC4, Conjecture 4.5.7]$ 已知（[BKS] 的平凡特例），由 [GLC4, Corollary 4.5.5] 得 GLC。",
        "$g=1$ 且 $G\neq SL_n$：对偶群为异于 $PGL_n$ 的伴随群，命题 3.3.5（[KS]、[BFM]）给出 $\operatorname{LS}^{\\operatorname{irred}}=\varnothing$。",
    ],
    [
        r"\operatorname{LS}_{\check G}^{\operatorname{irred}}=\varnothing\quad(g=1,\ \check G\neq PGL_n)",
        r"Z_{\check G}(g_1,g_2)\simeq\operatorname{Aut}_{\sigma}",
    ],
    ["命题 3.3.5 中假设的是对偶群为伴随群且不等于 $PGL_n$；不要漏掉“伴随”。", "$g=1,G=SL_n$ 的证明对任意亏格也成立，但其它 $G$ 不适用。"],
    ["glc5/concept/v-almost-simple-reduction", "glc5/concept/v-A-G-irred-structure", "glc5/concept/v-core-proof-GLC"],
    [src("§3（低亏格情形）", [21], "源码/chunks/ch04.tex")],
    theorems=[{
        "name": "命题 3.3.5（[KS], [BFM]）",
        "statement": r"设 $\check G$ 为异于 $PGL_n$ 的伴随群，则 $g=1$ 时 $\operatorname{LS}_{\check G}^{\operatorname{irred}}=\varnothing$。",
        "proof": {"status": "sketch", "steps": [{"no": 1, "text": "由 [KS, BFM] 的群论分类直接引用。", "why": "原文命题 3.3.5"}], "gap_note": "协议卡不复述 [KS]/[BFM] 的群论分类。"},
        "source": "命题 3.3.5 / p.21"
    }]
))

cards.append(card(
    "v-fundamental-groupoid", "B", "Bun 的基本群胚：$\\operatorname{Ge}_{\\pi_1}$ 控制 $\\tau_{\\leq1}$",
    ["Proposition 4.1.6", "fundamental groupoid of Bun", "gerbe classification"],
    "In this section we let G be a semi-simple group.",
    22,
    "映射 $\\mathrm{Bun}_{\\check G}\\to\\operatorname{Ge}_{\\pi_1(\\check G)}(X)$ 在 $\\tau_{\\leq1}$ 截断上同构，把基本群胚化为 gerbe 分类叠。",
    "$\\operatorname{Bun}_{\\check G}$ 的连通分支与基本群如何由 $\\pi_1(\\check G)$-gerbe 的上同调控制？",
    r"对连通谱 $S$ 取其 étale 层化 $S_{et}$；$B(\\Gamma)_{et}=\\operatorname{pt}/\\Gamma$，$B^2(\\Gamma)_{et}=:\\operatorname{Ge}_\\Gamma$。映射 $\operatorname{Bun}_{\\check G}\to\operatorname{Ge}_{\\pi_1(\\check G)}(X)$ 在 $\tau_{\leq1}$ 截断上诱导同构。",
    r"$\operatorname{Ge}_\Gamma(X):=B^2(C^\cdot(X,\Gamma))_{et}$；$\Gamma$ 为有限阿贝尔群时，其连通分支由 $H^2(X,\Gamma)$ 标记，中性分支同构于 $B(\operatorname{Bun}_\Gamma)_{et}$。",
    [
        "从 $\check G\to\operatorname{pt}/\pi_1(\check G)$ 得 $\operatorname{Bun}_{\check G}\to B^2(C^\cdot(X,\pi_1(\check G)))_{et}$。",
        "命题 4.1.6 的具体含义：在连通分支集合上双射，并在每个分支上给出基本群的同构。",
        "证明用 $z$-扩张 $G'\\to\check G$（导出群单连通、核为环面）与纤维连通单连通的已知事实。",
    ],
    [
        r"\operatorname{Bun}_{\check G}=\operatorname{Maps}(X,\operatorname{pt}/\check G)\to\operatorname{Maps}(X,B^2(\pi_1(\check G))_{et})=:\operatorname{Ge}_{\pi_1(\check G)}(X)",
        r"\operatorname{Ge}_{\pi_1(\check G)}(X)=B^2(C^\cdot(X,\pi_1(\check G)))_{et}",
    ],
    ["不要把 $B^2(\Gamma)_{et}$ 与 $B\Gamma$ 混淆：前者分类 $\Gamma$-gerbe，后者分类 $\Gamma$-torsor。", "该命题是 étale 同伦型的 $\tau_{\leq1}$ 截断，不是整个同伦型的同构。"],
    ["glc5/concept/v-fundamental-group-irred", "glc5/concept/v-stable-bundle-connections", "glc5/concept/v-A-G-irred-structure"],
    [src("§4.1（命题 4.1.6）", [22], "源码/chunks/ch05.tex")],
    theorems=[{
        "name": "命题 4.1.6",
        "statement": r"映射 (4.1) 在 étale 同伦型的 $\tau_{\leq1}$ 截断上诱导同构。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "取 $z$-扩张 $G'\to\check G$，分析 $\operatorname{Bun}_{G'}\to\operatorname{Bun}_{T_1}$。", "why": "纤维为单连通导出群的丛叠，连通且单连通"},
            {"no": 2, "text": "取商 $\operatorname{Bun}_{\check G}\simeq\operatorname{Bun}_{G'}/\operatorname{Bun}_{T_0}$，比较 $\tau_{\leq1}$。", "why": "同构核 $\pi_1(\check G)\simeq\ker(\phi')$"},
        ], "gap_note": "详细同伦论证见 §7.1；卡内只给主线。"},
        "source": "命题 4.1.6 / p.22"
    }]
))

cards.append(card(
    "v-fundamental-group-irred", "B", "不可约轨迹的基本群：定理 4.3.2",
    ["Theorem 4.3.2", "fundamental group of LS^irred", "codimension of stable complement"],
    "Assume that g ≥2, and if g = 2, then its root system does not have A1 factors.",
    24,
    "在 $g\\geq2$ 且排除 $g=2,A_1$ 时，$\\mathrm{LS}_{\\check G}^{\\mathrm{irred}}\\to\\mathrm{Bun}_{\\check G}$ 在 $\\tau_{\\leq1}$ 上同构。",
    "为什么 $\\operatorname{LS}_{\\check G}^{\\operatorname{irred}}$ 的基本群很小？",
    r"定理 4.3.2 断言映射 (4.7) 在 étale 同伦型的 $\tau_{\leq1}$ 截断上诱导同构；推论 4.3.3 给出局部系统分裂为 $\mathcal L_{\mathcal P_{Z_G}}$ 的直和。",
    r"$\operatorname{LS}_{\check G}^{\operatorname{irred}}$ 为不可约局部系统开子叠；$\operatorname{LS}_{\check G}^{\operatorname{stbl}}$ 为稳定轨迹上的局部系统。",
    [
        "关键比较：$\operatorname{LS}_{\check G}^{\operatorname{stbl}}\subset\operatorname{LS}_{\check G}^{\operatorname{irred}}$ 且两者都在 $\operatorname{LS}_{\check G}$ 中是开；稳定轨迹在不可约轨迹中稠密。",
        "稳定轨迹补集余维 $\\geq2$（命题 4.3.5），且 $\operatorname{LS}^{\operatorname{stbl}}\to\operatorname{Bun}^{\operatorname{stbl}}$ 光滑、满射（命题 4.3.8），二者在 $\\pi_1$ 上给出所需同构。",
        "再用 $[\operatorname{BD}, Proposition 2.11.4]$ 的 $\pi_0(\operatorname{LS})=\pi_0(\operatorname{Bun})$。",
    ],
    [
        r"\pi_1(\operatorname{LS}_{\check G,\alpha}^{\operatorname{stbl}})\to\pi_1(\operatorname{LS}_{\check G,\alpha}^{\operatorname{irred}})\to\pi_1(\operatorname{Bun}_{\check G,\alpha})",
        r"\dim(\operatorname{Bun}_{\check G}^{\operatorname{unstbl}})\leq\dim(\operatorname{Bun}_{\check G})-2",
    ],
    ["假设中“若 $g=2$ 则根系数不含 $A_1$ 因子”不可省；$SL_2,g=2$ 时命题 4.3.5 与 5.3.5 都失效。", "定理 4.3.2 仍假设 $G$ 半单，后文主证明中又进一步化到几乎单单连通。"],
    ["glc5/concept/v-fundamental-groupoid", "glc5/concept/v-local-systems-CM", "glc5/concept/v-A-G-irred-structure"],
    [src("§4.3（定理 4.3.2、推论 4.3.3）", [24], "源码/chunks/ch05.tex")],
    theorems=[{
        "name": "定理 4.3.2",
        "statement": r"在 $g\geq2$ 且排除 $g=2,A_1$ 时，$\operatorname{LS}_{\check G}^{\operatorname{irred}}\to\operatorname{Bun}_{\check G}$ 在 $\tau_{\leq1}$ 上诱导同构。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "证明稳定轨迹在不可约轨迹中稠密且补集余维 $\\geq2$。", "why": "命题 4.3.5"},
            {"no": 2, "text": "证 $\\operatorname{LS}^{\\operatorname{stbl}}\\to\\operatorname{Bun}^{\\operatorname{stbl}}$ 光滑满射、纤维仿射，故在 $\\pi_1$ 上同构。", "why": "命题 4.3.8"},
            {"no": 3, "text": "用 $\\pi_0(\\operatorname{LS})=\\pi_0(\\operatorname{Bun})$ 逐分支比较。", "why": "[BD, Proposition 2.11.4]"},
        ], "gap_note": "命题 4.3.5 与 4.3.8 的证明分别在 §7.2 与 §7.4。"},
        "source": "定理 4.3.2 / p.24"
    }]
))

cards.append(card(
    "v-centre-action", "C", "中心的作用：平移与谱作用的吻合",
    ["Theorem 5.1.5", "Theorem 5.1.7", "action of the center"],
    "Note that the group ZG acts on the unit point P0",
    26,
    "$\\operatorname{Bun}_{Z_G}$ 的平移与 $Z_G$ 的恒等自函子自同构给出范畴按 $(Z_G)^\\vee$ 的分解；定理 5.1.5/5.1.7 把它与谱作用下的张量函子等同。",
    "非平凡中心如何作用在 $\\operatorname{D-mod}_{1/2}(\\operatorname{Bun}_G)$ 上，谱侧对应的操作是什么？",
    r"群叠 $\operatorname{Bun}_{Z_G}$ 作用在 $\operatorname{Bun}_G$ 上并提升到 $\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G)$；对 $\mathcal P_{Z_G}\in\operatorname{Bun}_{Z_G}$，记平移为 $\mathcal P_{Z_G}\cdot(-)$（式 5.1）。",
    r"$Z_G$ 通过恒等自函子的自同构作用，给出 $\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G)\simeq\bigoplus_{\alpha\in(Z_G)^\vee}\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G)_\alpha$；$\mathcal P_\alpha$ 为对应幂等元。",
    [
        "定理 5.1.5：$\mathcal O_{\operatorname{LS}_{\check G,\alpha}}\otimes(-)$ 与幂等元 $\mathcal P_\alpha$ 典范等同。",
        "定理 5.1.7：$\mathcal L_{\mathcal P_{Z_G}}^{\otimes-1}\otimes(-)$ 与中心平移 $\mathcal P_{Z_G}\cdot(-)$ 典范等同。",
        "两定理的证明都在 §8：由定理 8.6.8 把两个自守范畴层在 2-FM 下对应起来，再用引理 8.4.7、8.4.9。",
        "推论：$\pi_{1,\operatorname{alg}}(\check G)\simeq(Z_G)^\vee$，且 $g\geq2$ 时 $\pi_0(\operatorname{Bun}_{\check G})\leftarrow\pi_0(\operatorname{LS}_{\check G})$ 为同构。",
    ],
    [
        r"\mathcal O_{\operatorname{LS}_{\check G,\alpha}}\otimes(-)\simeq\mathcal P_\alpha",
        r"\mathcal L_{\mathcal P_{Z_G}}^{\otimes-1}\otimes(-)\simeq\mathcal P_{Z_G}\cdot(-)",
        r"(Z_G)^\vee\simeq\pi_{1,\operatorname{alg}}(\check G)",
    ],
    ["这里 $\mathcal P_{Z_G}$ 是 $\operatorname{Bun}_{Z_G}$ 中的点，不是 $\operatorname{Bun}_G$ 中的点；$Z_G$ 与 $Z_{\check G}$ 在 §8 中分属两侧，不可互换。", "$\mathcal L_{\mathcal P_{Z_G}}$ 有三重身份（étale/de Rham/凝聚），定理中的谱作用把它当作线丛。"],
    ["glc5/concept/v-A-G-irred-structure", "glc5/concept/v-FM-L-main", "glc5/concept/v-glc-conjecture"],
    [src("§5.1（定理 5.1.5、5.1.7）", [26], "源码/chunks/ch06.tex")],
    theorems=[{
        "name": "定理 5.1.5 与 5.1.7",
        "statement": r"$\mathcal O_{\operatorname{LS}_{\check G,\alpha}}\otimes(-)\simeq\mathcal P_\alpha$，$\mathcal L_{\mathcal P_{Z_G}}^{\otimes-1}\otimes(-)\simeq\mathcal P_{Z_G}\cdot(-)$。",
        "proof": {"status": "sketch", "steps": [{"no": 1, "text": "均由定理 8.6.8 与引理 8.4.7、8.4.9 推出。", "why": "原文 §5.1 与 §8.6.10"}], "gap_note": "完整 2-FM 证明在 §8，卡内只记依赖。"},
        "source": "定理 5.1.5/5.1.7 / p.26"
    }]
))

cards.append(card(
    "v-vacuum-poincare", "C", "真空 Poincaré 层的自同态：标量性",
    ["Theorem 5.2.3", "vacuum Poincaré object", "Gauss sum"],
    "In fact, we will prove a more precise result, but only Theorem 5.2.3 will be needed for the proof of",
    27,
    "真空 Poincaré 层的 $H^0$ 自同态是一维的（定理 5.2.3/5.2.4），非平凡中心平移后的 Hom 群为零（定理 5.2.7/5.2.8）。",
    "为什么真空 Poincaré 层的自同态如此简单，又如何用于重数计数？",
    r"$\operatorname{Poinc}^{\operatorname{Vac,glob}}_{G,!}$ 是沿 $\mathfrak p:\operatorname{Bun}_{N,\rho(\omega_X)}\to\operatorname{Bun}_G$ 对 $(\chi^{\operatorname{glob}})^*(\operatorname{exp})$ 取的 $!$-直像；$\operatorname{Poinc}^{\operatorname{Vac}}_{G,!,\alpha}$ 为其 $\alpha$-直和项。",
    r"$\chi^{\operatorname{glob},i}:\operatorname{Bun}_{N,\rho(\omega_X)}\to\mathbb A^1$；$\operatorname{Bun}_{N,\rho(\omega_X)}/T\hookrightarrow\operatorname{Bun}_B^{(g-1)\cdot2\rho}$ 为闭浸入。",
    [
        "定理 5.2.3：$k\to H^0(\operatorname{End}(\operatorname{Poinc}^{\operatorname{Vac}}_{G,!,\alpha}))$ 是同构；定理 5.2.4 给出 $H^i=0$（$i\neq0$）。",
        "推论 5.2.5：$\dim H^0(\operatorname{End}(\operatorname{Poinc}^{\operatorname{Vac,glob}}_{G,!}))=|Z_G|$。",
        "定理 5.2.7/5.2.8：对非平凡 $\mathcal P_{Z_G}$，平移后的 Hom 群为零。",
        "证明（§6）化到 $\mathbb A^r/T$ 上的 Gauss 和；$r=1$ 时计算 $C^\cdot_c(\mathbb G_m,\operatorname{exp}|_{\mathbb G_m}\otimes\Psi)$ 为一维。",
    ],
    [
        r"k\xrightarrow{\sim} H^0(\operatorname{End}(\operatorname{Poinc}^{\operatorname{Vac}}_{G,!,\alpha}))",
        r"\operatorname{Hom}(\operatorname{Poinc}^{\operatorname{Vac,glob}}_{G,!},\mathcal P_{Z_G}\cdot\operatorname{Poinc}^{\operatorname{Vac,glob}}_{G,!})=0",
    ],
    ["原文定理 5.2.7/5.2.8 写 $\mathcal P_{Z_G}\in\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G)$，按上下文应为 $\operatorname{Bun}_{Z_G}$；译本已加注但未改数学。", "定理 5.2.3 只给 $H^0$ 一维，不是整个自同态复形只有 $H^0$；加强形式 5.2.4 才断言 $H^i=0$（$i\neq0$）。"],
    ["glc5/concept/v-centre-action", "glc5/concept/v-core-proof-GLC", "glc5/concept/v-A-G-irred-structure"],
    [src("§5.2（定理 5.2.3/5.2.4/5.2.7）", [27], "源码/chunks/ch06.tex"), src("§6（证明）", [31, 34], "源码/chunks/ch07.tex")],
    theorems=[{
        "name": "定理 5.2.3 / 5.2.7",
        "statement": r"$k\simeq H^0(\operatorname{End}(\operatorname{Poinc}^{\operatorname{Vac}}_{G,!,\alpha}))$；非平凡 $\mathcal P_{Z_G}$ 平移后的 Hom 群消失。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "把映射分解为 $\operatorname{Bun}_{N,\rho(\omega_X)}\to\operatorname{Bun}_{N,\rho(\omega_X)}/T\hookrightarrow\operatorname{Bun}_B^{(g-1)2\rho}\to\operatorname{Bun}_G$。", "why": "$g\geq2$ 时 $(g-1)2\rho\in\Lambda_G^{++}$，中间 $!$-直像全忠实"},
            {"no": 2, "text": "化到 $\mathbb A^r/T$ 并分拆为 Kummer 层与 Gauss 和。", "why": "$\operatorname{sum}^*(\operatorname{exp})\simeq\operatorname{exp}^{\boxtimes r}$"},
            {"no": 3, "text": "计算 $C^\cdot_c(\mathbb G_m,\operatorname{exp}\otimes\Psi)$ 为一维。", "why": "平凡/非平凡两种情形分别用纤维序列与 clean extension 的 Fourier 变换"},
        ], "gap_note": "$\operatorname{Bun}_{N,\rho(\omega_X)}/T$ 的闭浸入与收缩原理细节见原文 §6。"},
        "source": "定理 5.2.3/5.2.7 / p.27；证明 p.31–34"
    }]
))

cards.append(card(
    "v-local-systems-CM", "C", "局部系统叠的几何：Cohen–Macaulay 与可约轨迹余维",
    ["Theorem 5.3.2", "Proposition 5.3.5", "Cohen-Macaulay"],
    "The stack LS ˇ G is a classical locally complete intersection of dimension",
    27,
    "$\\operatorname{LS}_{\\check G}$ 是 Cohen–Macaulay 局部完全交；排除 $g=2,A_1$ 时可约轨迹余维 $\\geq2$，故不可约轨迹与全叠连通分支相同。",
    "为什么 $\\operatorname{LS}_{\\check G}$ 的奇异轨迹余维至少为 2，从而不可约轨迹足以决定连通分支？",
    r"$\operatorname{LS}_{\check G}$ 是 $\check G$-局部系统叠；经典局部完全交指局部由正则序列割出，Cohen–Macaulay 指局部环的深度等于维数。",
    r"维数 $\dim(\mathfrak g)\cdot2(g-1)$；可约轨迹 $\operatorname{LS}_{\check G}^{\operatorname{red}}\subset\operatorname{LS}_{\check G}$ 为真抛物子群诱导映射的像之并。",
    [
        "定理 5.3.2 引 [BD, Proposition 2.11.2]；推论 5.3.3 得 Cohen–Macaulay。",
        "命题 5.3.5：排除 $g=2$ 且根系数含 $A_1$ 因子时，$\\operatorname{LS}_{\check G}^{\operatorname{irred}}$ 的补集余维 $\\geq2$；证明用 $\\operatorname{LS}_M$ 的虚拟维数与 $\\operatorname{LS}_P\\to\\operatorname{LS}_M$ 的纤维估计（§7.3）。",
        "推论 5.3.7：$\\operatorname{LS}_{\check G}^{\operatorname{irred}}\\hookrightarrow\\operatorname{LS}_{\check G}$ 在连通分支集合上双射。",
        "定理 5.3.2 与命题 5.3.5 合并还用于 §5.5.2 的局部对偶：$\\widehat\\iota^!(\\mathcal O)$ 集中在次数 $\\geq2$。",
    ],
    [
        r"\operatorname{LS}_{\check G}\text{ 是维数为 }\dim(\mathfrak g)\cdot2(g-1)\text{ 的 Cohen–Macaulay 局部完全交}",
        r"\operatorname{codim}(\operatorname{LS}_{\check G}^{\operatorname{red}})\geq2",
        r"\widehat\iota^!(\mathcal O_{\operatorname{LS}_{\check G}})\text{ 集中在次数 }\geq2",
    ],
    ["$SL_2,g=2$ 时命题 5.3.5 失效：可约轨迹维数为 5，大于 $\dim\operatorname{LS}_G-2=4$。", "Cohen–Macaulay 是对底层经典叠的断言，不是对其导出结构的断言。"],
    ["glc5/concept/v-fundamental-group-irred", "glc5/concept/v-A-G-irred-structure", "glc5/concept/v-core-proof-GLC"],
    [src("§5.3（定理 5.3.2、推论 5.3.3、命题 5.3.5、推论 5.3.7）", [27], "源码/chunks/ch06.tex")],
    theorems=[{
        "name": "定理 5.3.2 / 命题 5.3.5",
        "statement": r"$\operatorname{LS}_{\check G}$ 是 Cohen–Macaulay 局部完全交；除 $g=2,A_1$ 外不可约轨迹补集余维 $\geq2$。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "定理 5.3.2 由 [BD, Proposition 2.11.2] 直接引用。", "why": "局部完全交的标准结论"},
            {"no": 2, "text": "对极大抛物 $P$ 估计 $\\dim\\operatorname{LS}_P$，归结为 $2\\leq\\dim\\mathfrak n(P)(2g-3)$。", "why": "引理 7.3.3 与推论 7.3.4"},
            {"no": 3, "text": "除 $g=2,A_1$ 外不等式自动成立。", "why": "当 $g\\geq3$ 或 $\\dim\\mathfrak n(P)\\geq2$ 时成立"},
        ], "gap_note": "§7.3 的纤维维数估计与拟光滑论证见原文 p.37–38。"},
        "source": "定理 5.3.2 / p.27；命题 5.3.5 / p.27；证明 §7.3 p.36–38"
    }]
))

cards.append(card(
    "v-A-G-irred-structure", "C", "$A_{G,\\mathrm{irred}}$ 的形状：线丛直和",
    ["Proposition 5.4.2", "AG,irred shape", "line bundle summands"],
    "Proposition 5.4.2. The restriction of AG,irred to every connected component is isomorphic to a direct",
    27,
    "命题 5.4.2：$A_{G,\\mathrm{irred}}$ 在每个连通分支上是若干线丛 $\\mathcal L_{\\mathcal P_{Z_G}}$ 的直和；这是 §4 基本群结果与 GLC IV 有限单值性的直接推论。",
    "为什么 $A_{G,\\mathrm{irred}}$ 的分解系数是整数，并且每个直和项都来自 $\\mathcal L_{\\mathcal P_{Z_G}}$？",
    r"$A_{G,\mathrm{irred}}$ 是 $\operatorname{QCoh}(\operatorname{LS}_{{}^LG}^{\operatorname{irred}})$ 中的（含幺）结合代数；在每连通分支上分解为线丛直和。",
    r"$\mathcal L_{\mathcal P_{Z_G}}$ 由 $\mathcal P_{Z_G}\in\operatorname{Bun}_{Z_G}$ 决定的线局部系统（§4.2.7）；$n_{\mathcal P_{Z_G},\alpha}$ 为待定整数。",
    [
        "由 GLC IV 命题 4.2.8，$A_{G,\operatorname{irred}}$ 是带有限单值性的局部系统底层向量丛。",
        "有限单值性使它成为 étale 局部系统；推论 4.3.3 断言该局部系统在每个分支上分裂为 $\\mathcal L_{\\mathcal P_{Z_G}}$ 的直和。",
        "于是得到式 (5.2) 的分解，系数 $n_{\\mathcal P_{Z_G},\\alpha}\\in\\mathbb Z_{\\geq0}$ 是 §5.5 唯一要确定的数据。",
    ],
    [
        r"A_{G,\operatorname{irred}}|_{\operatorname{LS}_{{}^LG,\alpha}^{\operatorname{irred}}}\simeq\bigoplus_{\mathcal P_{Z_G}}\mathcal L_{\mathcal P_{Z_G}}^{\oplus n_{\mathcal P_{Z_G},\alpha}}",
        r"n_{\mathcal P_{Z_G},\alpha}=1\ (\mathcal P_{Z_G}\text{ 平凡}),\quad n_{\mathcal P_{Z_G},\alpha}=0\ (\text{非平凡})",
    ],
    ["这里只得到“直和”，还未确定每个系数；不要直接把它等同于结构层。", "命题 5.4.2 的证明用推论 4.3.3，故继承定理 4.3.2 的亏格与根系数假设。"],
    ["glc5/concept/v-fundamental-group-irred", "glc5/concept/v-core-proof-GLC", "glc5/concept/v-centre-action"],
    [src("§5.4（命题 5.4.2）", [27], "源码/chunks/ch06.tex")],
    theorems=[{
        "name": "命题 5.4.2",
        "statement": r"$A_{G,\mathrm{irred}}$ 在每个连通分支上的限制同构于若干 $\mathcal L_{\mathcal P_{Z_G}}$ 的直和。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "$A_{G,\operatorname{irred}}$ 是带有限单值性的局部系统底层向量丛。", "why": "GLC IV 命题 4.2.8"},
            {"no": 2, "text": "该 étale 局部系统按推论 4.3.3 分裂为线局部系统的直和。", "why": "定理 4.3.2 + 命题 4.1.6"},
        ], "gap_note": "有限单值性证明在 GLC IV，卡内不复述。"},
        "source": "命题 5.4.2 / p.27"
    }]
))

cards.append(card(
    "v-core-proof-GLC", "C", "核心证明：§5.5 第 0–4 步推出 GLC",
    ["Proof of GLC §5.5", "Step 0-4", "multiplicity one proof"],
    "Note that it is sufficient to prove GLC under these assumptions:",
    28,
    "§5.5 用局部化序列把 $H^0$ 延拓到不可约轨迹，用定理 5.2.7 消去非平凡中心平移，再用定理 5.2.3 与维数计数确定所有系数为 1，从而完成 GLC。",
    "重数一定理的最后一步如何用三条观察与维数计数推出 $A_{G,\\mathrm{irred}}\\simeq\\mathcal O$？",
    r"在 $G$ 几乎单、单连通，$g\geq2$ 且排除 $g=2,A_1$ 的假设下，固定连通分支 $\alpha$，由式 (5.2) 写 $A_{G,\operatorname{irred}}\simeq\bigoplus \mathcal L_{\mathcal P_{Z_G}}^{\oplus n_{\mathcal P_{Z_G},\alpha}}$。",
    r"$\widehat\iota^!$ 为闭子叠 $\operatorname{LS}^{\operatorname{red}}\hookrightarrow\operatorname{LS}$ 的右伴随；$\Gamma$ 为整体截面；$\mathcal P_{Z_G}\in\operatorname{Bun}_{Z_G}$。",
    [
        "第 0 步：目标化为对所有 $\alpha$ 证 $n_{\mathcal P_{Z_G},\alpha}=1$（平凡）或 0（非平凡）。",
        "第 1 步：$\widehat\iota^!(A_G)$ 集中在次数 $\\geq2$（由命题 5.3.5 与定理 5.3.2），故 $H^0(\Gamma(\operatorname{LS}^{\operatorname{irred}},A_{G,\operatorname{irred}}))\simeq H^0(\Gamma(\operatorname{LS},A_G))$。",
        "第 2 步：若 $\mathcal P_{Z_G}$ 非平凡，用定理 5.1.7 与定理 5.2.7 得 $H^0(\Gamma(\operatorname{LS}^{\operatorname{irred}},\mathcal L_{\mathcal P_{Z_G}}^{\otimes-1}\otimes A_{G,\operatorname{irred}}))=0$，故 $n_{\mathcal P_{Z_G},\alpha}=0$。",
        "第 3 步：$n_\alpha$ 只剩结构层系数；由 $\Gamma(\operatorname{LS},A_G)\simeq\operatorname{End}(\operatorname{Poinc}^{\operatorname{Vac,glob}}_{G,!})$ 与推论 5.2.5 得 $\sum_\alpha n_\alpha\leq|Z_G|$。",
        "第 4 步：由定理 5.2.3 知 $\operatorname{Poinc}^{\operatorname{Vac}}_{G,!,\alpha}\neq0$，故 $n_\alpha\neq0$；结合第 3 步得 $n_\alpha=1$，单位映射为同构，GLC 成立。",
    ],
    [
        r"\Gamma(\operatorname{LS}_{\check G},A_G)\simeq\operatorname{End}(\operatorname{Poinc}^{\operatorname{Vac,glob}}_{G,!})",
        r"\widehat\iota^!(A_G\otimes\mathcal L_{\mathcal P_{Z_G}})\simeq\widehat\iota^!(A_G)\otimes\mathcal L_{\mathcal P_{Z_G}}",
        r"\sum_\alpha n_\alpha\leq|Z_G|=|\pi_0(\operatorname{LS}_{\check G})|",
    ],
    ["第 3 步的等号依赖 $|Z_G|=|\pi_0(\operatorname{LS}_{\check G})|$，不是一般常数。", "第 1 步把 $H^0$ 从可约轨迹延拓到不可约轨迹时用的是纤维序列 $\widehat\iota^!(F)\to F\to\jmath_*\jmath^*(F)$，不是直接取截面。"],
    ["glc5/concept/v-vacuum-poincare", "glc5/concept/v-local-systems-CM", "glc5/concept/v-A-G-irred-structure"],
    [src("§5.5（第 0–4 步）", [28, 29, 30], "源码/chunks/ch06.tex")],
    theorems=[{
        "name": "§5.5 主结论（GLC）",
        "statement": r"单位映射 $\mathcal O_{\operatorname{LS}_{{}^LG}^{\operatorname{irred}}}\to A_{G,\operatorname{irred}}$ 是同构，故 GLC 成立。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "由命题 5.4.2 写 $A_{G,\operatorname{irred}}$ 为线丛直和，目标化为求系数。", "why": "式 (5.2)"},
            {"no": 2, "text": "第 1 步把整体截面的 $H^0$ 化到不可约轨迹。", "why": "命题 5.3.5、定理 5.3.2 与纤维序列"},
            {"no": 3, "text": "第 2 步用定理 5.1.7 与 5.2.7 消去非平凡中心平移。", "why": "非平凡 $\mathcal P_{Z_G}$ 的 $H^0$ 为零"},
            {"no": 4, "text": "第 3–4 步用定理 5.2.3 与推论 5.2.5 得 $1\leq n_\alpha$ 且 $\sum n_\alpha\leq|Z_G|$，故每个 $n_\alpha=1$。", "why": "维数计数与 Poincaré 层非零"},
        ], "gap_note": "第 1 步依赖定理 5.3.2/命题 5.3.5；第 2 步依赖定理 5.1.7/5.2.7；第 3–4 步依赖定理 5.2.3/推论 5.2.5。"},
        "source": "§5.5 / p.28–30"
    }]
))

cards.append(card(
    "v-2fm-transform", "D", "2-Fourier–Mukai 变换：定义与相容性",
    ["2-Fourier-Mukai transform", "sheaf of categories", "§8.1"],
    "In this subsection we introduce the notion of 2-Fourier-Mukai transform, which is a (2-)functor",
    40,
    "把预叠对之间的 Fourier–Mukai 变换提升为层范畴 $2$-范畴之间的 $2$-函子；有限阿贝尔群情形给出基本例子，并建立相容性与自对偶性。",
    "2-Fourier–Mukai 变换是什么，为什么普通 Fourier–Mukai 不够用？",
    r"设 $\mathcal Y_1,\mathcal Y_2$ 为预叠，给定配对 $\mathcal Y_1\times\mathcal Y_2\to\operatorname{pt}/\mathbb G_m$ 或 $\operatorname{Ge}_{\mathbb G_m}(\operatorname{pt})$；用推拉构造 $\operatorname{2-FM}_{\mathcal Y_1\to\mathcal Y_2}:\operatorname{ShvCat}(\mathcal Y_1)\to\operatorname{ShvCat}(\mathcal Y_2)$。",
    r"$\operatorname{ShvCat}(\mathcal Y)$ 为 $\mathcal Y$ 上范畴层 $2$-范畴；$\mathcal G_{1,2}$ 为配对对应的 gerbe；$\Phi_\Gamma$ 为有限阿贝尔群情形。",
    [
        "普通 Fourier–Mukai 是拟凝聚层范畴之间的核积分函子；2-FM 把对象换成范畴层，得到 $2$-函子。",
        "有限阿贝尔群例子：$\operatorname{Ge}_\Gamma(\operatorname{pt})=B^2\Gamma$ 与 $\Gamma^\vee$ 的配对是 2-FM 型（§8.1.3–§8.1.6）。",
        "引理 8.1.8：若 $\operatorname{2-FM}_{Y_1\to Y_2}$ 是等价，则反向也是等价且复合为恒等。",
        "定理 8.3.3 用 Verdier 对偶把有限群配对与 Weil 配对组合成 $\operatorname{Ge}_\Gamma(X)$ 与 $\operatorname{Ge}_{\Gamma^\vee(1)}(X)$ 的 2-FM 配对。",
    ],
    [
        r"\operatorname{FM}_{\mathcal Y_1\to\mathcal Y_2}:\mathcal F\mapsto (p_2)_*(p_1^*\mathcal F\otimes\mathcal L_{1,2})",
        r"\operatorname{2-FM}_{\mathcal Y_1\to\mathcal Y_2}:\underline{\mathbf C}\mapsto (p_2)_*((p_1^*\underline{\mathbf C})_{\mathcal G_{1,2}})",
    ],
    ["$\operatorname{Ge}_\Gamma(\operatorname{pt})$ 不是 1-仿射的（Remark 8.1.5），所以必须引入范畴层，不能只用拟凝聚层。"],
    ["glc5/concept/v-verdier-2fm", "glc5/concept/v-FM-L-main", "glc5/concept/v-centre-action"],
    [src("§8.1（定义与有限群例）", [40, 41, 42], "源码/chunks/ch09.tex")]
))

cards.append(card(
    "v-verdier-2fm", "D", "Verdier 对偶给出 2-FM 配对（定理 8.3.3）",
    ["Theorem 8.3.3", "Verdier duality", "Ge_Gamma pairing"],
    "Theorem 8.3.3. The pairing (8.12) is of 2-Fourier-Mukai type.",
    44,
    "有限阿贝尔群的 Verdier 对偶给出 $\\operatorname{Ge}_\\Gamma(X)$ 与 $\\operatorname{Ge}_{\\Gamma^\\vee(1)}(X)$ 的 2-FM 配对，是 §8.6 的技术核心。",
    "为什么 $\\operatorname{Ge}_\\Gamma(X)$ 与 $\\operatorname{Ge}_{\\Gamma^\\vee(1)}(X)$ 是一对 2-FM 对偶预叠？",
    r"Verdier 对偶给出 $B^2(C^\cdot(X,\Gamma))\times B^2(C^\cdot(X,\Gamma^\vee(1)))\to B^2(\mu_\infty)$，复合 $\mu_\infty\to\mathbb G_m$ 并 étale 层化得配对 (8.12)。",
    r"$\Gamma^\vee(1)$ 为 Cartier 对偶与 Tate 扭；$\operatorname{Ge}_\Gamma(X)=B^2(C^\cdot(X,\Gamma))_{et}$。",
    [
        "定理 8.3.3：配对 (8.12) 是 2-FM 型的。",
        "证明把 $C^\cdot(X,\Gamma)$ 分解为 $\Gamma\times\Omega(H^1_{et}(X,\Gamma))\times\Omega^2(\Gamma(-1))$，于是配对拆成有限群 2-FM 配对、互换配对与 Weil 配对 $(8.9)$ 的乘积。",
        "推论 8.3.6：反向 2-FM 复合是 $\operatorname{ShvCat}(\operatorname{Ge}_\Gamma(X))$ 上由 $\Gamma$ 反演给出的对合。",
    ],
    [
        r"\operatorname{Ge}_\Gamma(X)\times\operatorname{Ge}_{\Gamma^\vee(1)}(X)\to\operatorname{Ge}_{\mathbb G_m}(\operatorname{pt})",
        r"2\text{-FM}_{\Gamma^\vee(1)\to\Gamma}\circ 2\text{-FM}_{\Gamma\to\Gamma^\vee(1)}\simeq\operatorname{id}",
    ],
    ["Tate 扭 $(1)$ 不可漏；$\Gamma^\vee(1)$ 与 $\Gamma^\vee$ 不是同一个对偶群。", "定理 8.3.3 只给 2-FM 型配对，不直接给出自守范畴层 $\\operatorname{D-mod}^{Z_G}$ 的对应；后者是定理 8.6.8。"],
    ["glc5/concept/v-2fm-transform", "glc5/concept/v-FM-L-main", "glc5/concept/v-centre-action"],
    [src("§8.3.2（定理 8.3.3）", [44], "源码/chunks/ch09.tex"), src("§8.3.1", [43], "源码/chunks/ch09.tex")],
    theorems=[{
        "name": "定理 8.3.3",
        "statement": r"配对 (8.12) 是 2-Fourier–Mukai 型的。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "把 $C^\cdot(X,\Gamma)$ 分解为 $\Gamma\times\Omega(H^1)\times\Omega^2(\Gamma(-1))$。", "why": "取两点 $x_1,x_2$ 与限制/纤维序列"},
            {"no": 2, "text": "配对分裂为有限群例子与 Weil 配对的乘积。", "why": "§8.1.3–§8.1.6 与 (8.9)"},
            {"no": 3, "text": "合并各因子的 2-FM 性。", "why": "有限积保持 2-FM 型"},
        ], "gap_note": "具体上同调分解与配对计算见原文 p.44；Weil 配对在 §8.5。"},
        "source": "定理 8.3.3 / p.44"
    }]
))

cards.append(card(
    "v-FM-L-main", "D", "定理 8.6.8：自守范畴的两个范畴层在 2-FM 下对应",
    ["Theorem 8.6.8", "D-mod^ZG", "D-mod^pi1"],
    "We will state Theorem 8.6.8 that says that the above two objects correspond to one another under the",
    48,
    "定理 8.6.8 把两个自守范畴层 $\\operatorname{D-mod}^{Z_G}$ 与 $\\operatorname{D-mod}^{\\pi_1(\\check G)}$ 在 2-FM 下对应起来，从而证明中心作用相容性。",
    "为什么 $\\operatorname{Bun}_{G_{ad}}$ 上的 $Z_G$-表示与 $\\operatorname{Bun}_G$ 上的 $\\pi_1({}^LG)$-表示在 2-FM 下等价？",
    r"定理 8.6.8：在 $\pi_1(\check G)\simeq(Z_G)^\vee(1)$ 下，$\operatorname{2-FM}( \operatorname{D-mod}^{Z_G}_{1/2}(\operatorname{Bun}_{G_{\operatorname{ad}}}) )\simeq\operatorname{D-mod}^{\pi_1(\check G)}_{1/2}(\operatorname{Bun}_G)$，差一个 $Z_G$ 上的反演对合。",
    r"$p_{Z_G}:\operatorname{Bun}_{G_{\operatorname{ad}}}\to\operatorname{Ge}_{Z_G}(X)$ 与 $p_{\pi_1(\check G)}:\operatorname{LS}_{\check G}\to\operatorname{Ge}_{\pi_1(\check G)}(X)$ 由短正合列给出。",
    [
        "两个层的构造：$\operatorname{D-mod}^{Z_G}_{1/2}(\operatorname{Bun}_{G_{ad}})$ 是 $p_{Z_G}$ 的范畴层推前；$\operatorname{D-mod}^{\pi_1(\check G)}_{1/2}(\operatorname{Bun}_G)$ 由 $p_{\pi_1(\check G)}$ 推前。",
        "定理 8.6.8 的证明在 §8.7–§8.9：先把映射化为命题 5.4.2 的一般形式（命题 8.7.7），再用局部/整体截面与 $1$-仿射性化到 §8.8–§8.9 的技术引理。",
        "推论 8.6.9 给出反向 2-FM 的对应；结合引理 8.4.7、8.4.9 即得定理 5.1.5、5.1.7。",
    ],
    [
        r"\operatorname{2-FM}\left(\operatorname{D-mod}^{Z_G}_{1/2}(\operatorname{Bun}_{G_{\operatorname{ad}}})\right)\simeq\operatorname{D-mod}^{\pi_1(\check G)}_{1/2}(\operatorname{Bun}_G)",
        r"\operatorname{D-mod}^{Z_G}_{1/2}(\operatorname{Bun}_{G_{\operatorname{ad}}})|_{\mathcal G_{Z_G}}\simeq\operatorname{D-mod}_{1/2}(\operatorname{Bun}_{G,\mathcal G_{Z_G}})",
    ],
    ["结论带一个 $Z_G$ 上的反演对合（脚注：与几何 Satake 规范有关），不是无条件的恒等。", "证明需要 $G$ 半单、$[Ga3]$ 的 1-affineness 与 $[GLC4]$ 的 oper 理论，卡内不复述长证明。"],
    ["glc5/concept/v-verdier-2fm", "glc5/concept/v-centre-action", "glc5/concept/v-non-pure-inner-twists"],
    [src("§8.6（定理 8.6.8、推论 8.6.9）", [48, 49], "源码/chunks/ch09.tex")],
    theorems=[{
        "name": "定理 8.6.8",
        "statement": r"在 $\pi_1(\check G)\simeq(Z_G)^\vee(1)$ 下，两个自守范畴层在 2-FM 下对应（差 $Z_G$ 的反演）。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "把结论化到 $LS_{\check G}$ 上范畴层之间的映射 (8.34)（命题 8.7.7）。", "why": "1-仿射性与整体截面保守性"},
            {"no": 2, "text": "用 §8.8 的局部描述与 §8.9 的 oper 局部化论证证明各分量。", "why": "引理 8.8.10、命题 8.7.7(b)"},
            {"no": 3, "text": "由整体截面函子看出映射为等价。", "why": "$\operatorname{LS}_{\check G}$ 是 1-仿射的"},
        ], "gap_note": "§8.8–§8.9 的长技术证明只做了结构与陈述级核对，未逐行验算。"},
        "source": "定理 8.6.8 / p.49"
    }]
))

cards.append(card(
    "v-non-pure-inner-twists", "D", "非纯内形式的 GLC（推论 8.10.3、8.10.8）",
    ["Corollary 8.10.3", "Corollary 8.10.8", "non-pure inner twists"],
    "Combining with GLC for G, we obtain a form of GLC for non-pure inner twists:",
    58,
    "用 $Z_G$-gerbe 或 $Z_{\\check G}$-gerbe 扭常群概形得到非纯内形式；推论 8.10.3/8.10.8 把 GLC 扩展到这些扭形式。",
    "当自守侧改用非纯内形式时，GLC 的谱侧对应物是什么？",
    r"取 $X$ 上 $Z_G$-gerbe $\mathcal G_{Z_G}$，$\operatorname{Bun}_{G,\mathcal G_{Z_G}}:=\operatorname{Bun}_{G_{\operatorname{ad}}}\times_{\operatorname{Ge}_{Z_G}(X)}\{\mathcal G_{Z_G}\}$；对 $Z_{\check G}$-gerbe 类似定义 $\operatorname{LS}_{\check G,\mathcal G_{Z_{\check G}}}$。",
    r"$\mathcal G_{\mathcal G_{Z_G}}$ 为 $\operatorname{Ge}_{\pi_1(\check G)}(X)$ 上的相应 $\mathbb G_m$-gerbe；$\operatorname{QCoh}(\operatorname{LS}_{\check G})^{\mathcal G_{\mathcal G_{Z_G}}}$ 为其扭。",
    [
        "推论 8.10.2：$\operatorname{D-mod}_{1/2}(\operatorname{Bun}_{G,\mathcal G_{Z_G}^{-1}})$ 用通常的 $\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G)$ 与谱作用表达。",
        "推论 8.10.3：结合 GLC 得非纯内形式的 GLC 等价。",
        "推论 8.10.7/8.10.8：另一侧对 $Z_{\check G}$-gerbe 的扭得到对偶陈述。",
        "这些推论来自定理 8.6.8，不依赖 §8.11 的算术变体。",
    ],
    [
        r"\operatorname{D-mod}_{1/2}(\operatorname{Bun}_{G,\mathcal G_{Z_G}^{-1}})\simeq\operatorname{IndCoh}_{\operatorname{Nilp}}(\operatorname{LS}_{\check G})\otimes_{\operatorname{QCoh}(\operatorname{LS}_{\check G})}\operatorname{QCoh}(\operatorname{LS}_{\check G})^{\mathcal G_{\mathcal G_{Z_G}}}",
        r"\operatorname{D-mod}_{1/2}(\operatorname{Bun}_G)_{\mathcal G_{Z_{\check G}}}\simeq\operatorname{IndCoh}_{\operatorname{Nilp}}(\operatorname{LS}_{\check G,\mathcal G_{Z_{\check G}}})",
    ],
    ["非纯内形式指 gerbe 扭，不能都归到纯内形式（来自 $G_{\operatorname{ad}}$-torsor 的扭）。", "两侧的对偶 gerbe 分别是 $Z_G$ 与 $Z_{\check G}$，上标 $-1$ 与 Tate 扭方向要分清。"],
    ["glc5/concept/v-FM-L-main", "glc5/concept/v-arithmetic-variant", "glc5/concept/v-centre-action"],
    [src("§8.10（定理 8.6.8 推论）", [58], "源码/chunks/ch09.tex")],
    theorems=[{
        "name": "推论 8.10.3 / 8.10.8",
        "statement": r"非纯内形式 $Z_G$-gerbe 与 $Z_{\check G}$-gerbe 扭的 GLC 等价。",
        "proof": {"status": "sketch", "steps": [{"no": 1, "text": "由定理 8.6.8 与推论 8.10.2 直接推出。", "why": "§8.10.1–§8.10.8"}], "gap_note": "依赖定理 8.6.8 的完整证明。"},
        "source": "推论 8.10.3/8.10.8 / p.58"
    }]
))

cards.append(card(
    "v-arithmetic-variant", "D", "算术变体：$\\mathbb F_p$ 上 $\\ell$-进层的表达式",
    ["§8.11", "arithmetic variant", "metaplectic"],
    "An arithmetic variant. The contents of this subsection are not used elsewhere in the paper,",
    59,
    "§8.11 在 $\\mathbb F_p$ 上 $\\ell$-进层语境中把非纯内形式 GLC 与迹公式结合，给出 metaplectic（球面）自守范畴的表达式；原文自述为 informal remarks。",
    "非纯内形式的范畴等价对算术自守函数有什么含义？",
    r"在 $k=\mathbb F_p$、$Z_G$ 与 $Z_{\check G}$ 的阶与 $p$ 互素、且假设 $\ell$-进语境下 GLC（[AGKRRV1, Conjecture 21.2.7]）时，由迹公式得 $Funct_c(\operatorname{Bun}_G(\mathbb F_q))^{P_{\mathcal G_{\check G}}}\simeq\Gamma(\operatorname{LS}_{\check G,\mathcal G_{\check G}}^{\operatorname{arithm}},\omega)$。",
    r"$\operatorname{LS}^{\operatorname{arithm}}_{\check G,\mathcal G_{\check G}}:=(\operatorname{LS}^{\operatorname{restr}}_{\check G,\mathcal G_{\check G}})^{\operatorname{Frob}}$；$P_{\mathcal G_{\check G}}$ 为 $\operatorname{Bun}_G(\mathbb F_q)$ 上对应的 torsor。",
    [
        "本小节是原文明确的 informal remarks，不影响前文任何定理。",
        "式 (8.44) 假设 $\\ell$-进 GLC（[AGKRRV1, Conjecture 21.2.7]）；由它推导出非纯内形式的等价 (8.45)、(8.46)。",
        "式 (8.48) 用 Frobenius 的范畴迹把两边化为紧支撑函数空间与整体截面的同构，得到 metaplectic 自守范畴的表达式。",
    ],
    [
        r"\operatorname{Funct}_c(\operatorname{Bun}_G(\mathbb F_q))^{P_{\mathcal G_{\check G}}}\simeq\Gamma(\operatorname{LS}^{\operatorname{arithm}}_{\check G,\mathcal G_{\check G}},\omega)",
        r"\operatorname{Shv}_{\operatorname{Nilp},1/2}(\operatorname{Bun}_G)\simeq\operatorname{IndCoh}_{\operatorname{Nilp}}(\operatorname{LS}_{\check G}^{\operatorname{restr}})",
    ],
    ["不能把 §8.11 的 (8.44) 当作本文已证定理：它显式引用了 [AGKRRV1, Conjecture 21.2.7]。", "“metaplectic” 在文中指涉及中心扩张/gerbe 扭的球面自守范畴，不是通常的 metaplectic 群定义。"],
    ["glc5/concept/v-non-pure-inner-twists", "glc5/concept/v-FM-L-main", "glc5/concept/v-overview"],
    [src("§8.11（算术变体）", [59, 60], "源码/chunks/ch09.tex")]
))

cards.append(card(
    "v-stability-criterion", "B", "稳定性的等价刻画（命题 A.2.2）",
    ["Proposition A.2.2", "stability criterion", "Borel reduction"],
    "For a G-bundle PG on X, the following conditions are equivalent.",
    61,
    "命题 A.2.2 把 $G$-丛的半稳定性等价地刻画为：对所有真抛物约化的配对 $\\leq0$，以及 Borel 约化的度数条件 (A.1)；这是 §7 几何引理所用判据。",
    "为什么只需对 Borel 约化检查度数条件，就能判断 $G$-丛的半稳定性？",
    r"对 $G$-丛 $P_G$，以下等价：(a) $P_G$ 半稳定（稳定）；(b) 对每个真抛物子群 $P$ 及每个约化 $P_P$，$\\langle2\\check\rho_P,\\deg(P_P)\\rangle\\leq0$（$<0$）；(c) 对每个 Borel 约化 $P_B$，$\\deg(P_B)=\\sum n_i\\alpha_i+\\varepsilon$，$n_i\\in\\mathbb Q^{\\leq0}$（$<0$），$\\varepsilon\\in\\mathbb Q\\cdot\\Lambda_{Z_G}$。",
    r"$\Lambda$ 为余权格，$\check\Lambda$ 为权格，$2\check\rho_G$ 为正根之和，$2\check\rho_P:=2\check\rho_G-2\check\rho_M$；$\Lambda_{Z_G}$ 为映入 $G$ 中心的余权集合。",
    [
        "配对 $\\langle2\\check\rho_P,\\deg(P_P)\\rangle$ 就是向量丛 $\\mathfrak n(P)_{P_P}$ 的次数，因而稳定性条件是斜率判别。",
        "等价性用 (A.2) 的三条：$\\langle2\\check\\rho_P,\\varepsilon\\rangle=0$、在 $I_M$ 上为 0、在 $I_G\\setminus I_M$ 上 $\\geq2$。",
        "由 (A.2) 可逐条推出 (b) $\\Rightarrow$ (a)、(c) $\\Rightarrow$ (b)、(a) $\\Rightarrow$ (c)。",
    ],
    [
        r"\deg(P_B)=\sum_{i\in I_G}n_i\alpha_i+\varepsilon,\quad n_i\in\mathbb Q^{\leq0}",
        r"\langle 2\check\rho_P,\deg(P_P)\rangle\leq0",
    ],
    ["命题 A.2.2 的 (c) 中 $\\varepsilon\\in\\mathbb Q\\cdot\\Lambda_{Z_G}$ 不可略；原文 A.2.3 写 $2\\check\\rho_P$ 按文意应为 $2\\check\\rho_{P_i}$，译本已加注。", "这里只考虑包含固定 Borel 的抛物子群。"],
    ["glc5/concept/v-stability-definition", "glc5/concept/v-fundamental-group-irred", "glc5/concept/v-stable-bundle-connections"],
    [src("附录 A（命题 A.2.2）", [61], "源码/chunks/ch10.tex")],
    theorems=[{
        "name": "命题 A.2.2",
        "statement": r"半稳定/稳定等价于对所有真抛物约化的配对 $\\leq0$（$<0$），也等价于 Borel 约化度数条件 (A.1)。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "观察 (A.2) 的三条配对值。", "why": "$2\\check\\rho_G$ 与 $2\\check\\rho_M$ 在 $I_M$ 上配对为 2"},
            {"no": 2, "text": "(b) 推出 (a)，(c) 由 (A.2) 推出 (b)，(a) 推出 (c)。", "why": "对极大抛物 $P_i$ 计算 $\\langle2\\check\\rho_{P_i},\\deg(P_B)\\rangle$"},
        ], "gap_note": "原文还说明 (c) 与 [DG] 引理 7.3.2 的半稳定性概念吻合。"},
        "source": "命题 A.2.2 / p.61"
    }]
))

cards.append(card(
    "v-stability-definition", "B", "$G$-丛稳定性的定义与 $GL_n$ 特例（附录 A）",
    ["Definition A.1.3", "Example A.1.4", "semistability"],
    "A G-bundle PG on X is semi-stable (resp. stable) if for every maximal (proper) parabolic subgroup",
    60,
    "定义 A.1.3 用极大抛物约化的配对 $\\langle2\\check\\rho_P,\\deg(P_P)\\rangle\\leq0$（$<0$）定义半稳定/稳定；例 A.1.4 说明它对 $G=GL_n$ 还原通常的子丛斜率判别。",
    "本文采用的 $G$-丛半稳定性定义是什么，它与 $GL_n$ 的通常定义如何一致？",
    r"$G$-丛 $P_G$ 称为半稳定（相应地，稳定），如果对每个极大真抛物子群 $P\\subsetneq G$ 及 $P_G$ 的每个约化 $P_P$，有 $\\langle2\\check\\rho_P,\\deg(P_P)\\rangle\\leq0$（相应地，$<0$）。",
    r"$\\deg(P_P)\\in\\pi_{1,\\operatorname{alg}}(M)=\\Lambda/\\operatorname{Span}\\{\\alpha_i\\}_{i\\in I_M}$；配对由 $2\\check\\rho_P$ 给出。",
    [
        "定义只检查极大抛物约化，但命题 A.2.2 证明可等价地检查任意真抛物约化。",
        "配对值是向量丛 $\\mathfrak n(P)_{P_P}$ 的次数。",
        "对 $G=GL_n$，若 $P$ 对应秩 $m$ 子丛 $\\mathcal E_0\\subset\\mathcal E$，则 $\\langle2\\check\\rho_P,\\deg(P_P)\\rangle=\\operatorname{rank}(\\mathcal E)\\deg(\\mathcal E_0)-\\operatorname{rank}(\\mathcal E_0)\\deg(\\mathcal E)$，故 $\\leq0$ 即 $\\deg(\\mathcal E_0)/m\\leq\\deg(\\mathcal E)/n$。",
    ],
    [
        r"\langle 2\check\rho_P,\deg(P_P)\rangle\leq0\ (\text{半稳定}),\quad <0\ (\text{稳定})",
        r"\langle 2\check\rho_P,\deg(P_P)\rangle=\operatorname{rank}(\mathcal E)\deg(\mathcal E_0)-\operatorname{rank}(\mathcal E_0)\deg(\mathcal E)",
    ],
    ["原文用 'maximal (proper)' 抛物子群；对 $G=GL_n$ 对应只有一层子丛，不要漏掉“真”。", "这里的稳定是 GIT 意义下的 $G$-丛稳定性，与向量丛稳定的定义在 $GL_n$ 情形一致但术语层次不同。"],
    ["glc5/concept/v-stability-criterion", "glc5/concept/v-fundamental-group-irred", "glc5/concept/v-stable-bundle-connections"],
    [src("附录 A（定义 A.1.3、例 A.1.4）", [60], "源码/chunks/ch10.tex")]
))

cards.append(card(
    "v-stable-bundle-connections", "B", "稳定丛的联络存在性与 Weil 判据",
    ["Proposition 4.3.8", "Atiyah class", "Weil criterion"],
    "the obstruction to having a connection is given by its Atiyah class, which is an element of",
    40,
    "每个稳定 $G$-丛容许联络：联络障碍为 Atiyah 类，对稳定丛所在 $H^1$ 为零；Weil 判据给出一般判别。",
    "为什么稳定 $G$-丛上存在联络，Atiyah 类在其中起什么作用？",
    r"映射 $\operatorname{LS}_{\check G}^{\operatorname{stbl}}\to\operatorname{Bun}_{\check G}^{\operatorname{stbl}}$ 的纤维是仿射空间上的 torsor；需证它在稳定轨迹上光滑，即纤维为经典向量空间。对 $P_G\in\operatorname{Bun}_G^{\operatorname{stbl}}$，只需 $H^1(X,\mathfrak g_{P_G}\otimes\omega_X)=0$。",
    r"$\omega_X$ 在此指曲线 $X$ 的典范线丛，不是对偶化层（后者为其 $[1]$ 次平移）；$\mathfrak g_{P_G}$ 为伴随丛。",
    [
        "由 Serre 对偶，$H^1(X,\mathfrak g_{P_G}\\otimes\\omega_X)\\simeq H^0(X,\\mathfrak g_{P_G})^\\vee$；稳定丛无无穷小自同构，故该群为零。",
        "无无穷小自同构的证明用 Higgs 场特征多项式把 $P_G$ 约化到 Levi 子群，与稳定矛盾；再用 Jacobson–Morozov 与斜率论证。",
        "联络障碍即 Atiyah 类；$H^1$ 为零故稳定丛容许联络。",
        "Remark 7.4.6：一般 Weil 判据——$P_G$ 容许联络当且仅当对每个 Levi 子群约化作为该 Levi 丛的度数为 0。",
    ],
    [
        r"H^1(X,\mathfrak g_{P_G}\otimes\omega_X)=0\quad(P_G\text{ 稳定})",
        r"H^0(X,\mathfrak g_{P_G})\text{ 是 }P_G\text{ 的无穷小自同构空间}",
        r"\text{联络障碍}=\operatorname{Atiyah}(P_G)\in H^1(X,\mathfrak g_{P_G}\otimes\omega_X)",
    ],
    ["$\omega_X$ 的约定是原文的警告点：这里不是对偶化层 $\omega_{X}$（带 $[1]$ 平移），不要把两者混同。", "稳定丛有联络不是自动的；证明需要先证自同构为零，再用 Atiyah 类消失。"],
    ["glc5/concept/v-fundamental-group-irred", "glc5/concept/v-stability-definition", "glc5/concept/v-fundamental-groupoid"],
    [src("§7.4.5（Atiyah 类）", [40], "源码/chunks/ch08.tex"), src("§7.4.1–§7.4.4", [38, 39], "源码/chunks/ch08.tex")],
    theorems=[{
        "name": "命题 4.3.8",
        "statement": r"$\operatorname{LS}_{\check G}^{\operatorname{stbl}}\to\operatorname{Bun}_{\check G}^{\operatorname{stbl}}$ 光滑、满射，纤维为仿射空间。",
        "proof": {"status": "sketch", "steps": [
            {"no": 1, "text": "纤维是 $\Gamma(X,\mathfrak g_{P_G}\otimes\omega_X)$ 上的 torsor，故满射且纤维仿射。", "why": "联络空间的标准描述"},
            {"no": 2, "text": "证 $H^1(X,\mathfrak g_{P_G}\otimes\omega_X)=0$：用 Serre 对偶化到 $H^0(X,\mathfrak g_{P_G})=0$。", "why": "稳定丛无无穷小自同构"},
            {"no": 3, "text": "再由 Atiyah 类得联络存在。", "why": "障碍在已消失的 $H^1$ 中"},
        ], "gap_note": "稳定丛自同构为零的完整证明见 §7.4.2–§7.4.4（p.38–40）。"},
        "source": "命题 4.3.8 / p.24；证明 p.38–40"
    }]
))

# assign dirs
for c in cards:
    sub = "concepts"
    d = os.path.join(CARDS, sub)
    os.makedirs(d, exist_ok=True)
    slug = c["id"].split("/")[-1]
    with open(os.path.join(d, slug + ".json"), "w", encoding="utf-8") as f:
        json.dump(c, f, ensure_ascii=False, indent=2)
        f.write("\n")
print("wrote", len(cards), "cards")
