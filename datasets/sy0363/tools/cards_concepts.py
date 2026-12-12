# -*- coding: utf-8 -*-
"""sy0363 概念卡数据（一）：F-理论极限、C^2/G 分类、广义 ADE、E-弦。

底本页码一律为 **印刷页 = PDF 页 − 1**；`pdf_pages` 另列 PDF 页。
引文取自底本 PDF 文字层，只把连字 ﬁ/ﬂ 还原为 fi/fl，其余逐字。
"""

BOOK = ("Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized "
        "ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028）")
PAGE_NOTE = "印刷页 = PDF 页 − 1（PDF p.3 页脚为 2）；pages 为印刷页，pdf_pages 为 PDF 页。"
ROOT = "08_source_code/SY03-63_六维SCFT分类与广义ADE轨形"
CK = "2026-12-12"


def src(section, pages, pdf_pages, quote, anchor):
    return {"book": BOOK, "section": section, "pages": pages, "pdf_pages": pdf_pages,
            "quote": quote, "anchor": anchor, "page_note": PAGE_NOTE}


CARDS = []

# --------------------------------------------------------------------------- 1
CARDS.append({
    "id": "sy0363/concept/f-theory-six-dim-limit",
    "type": "concept",
    "track": "§1–§2",
    "title": "F-理论六维极限与非紧底",
    "aliases": ["F-theory limit", "Weierstrass model", "non-compact base"],
    "summary": "F-理论在椭圆纤维化 Calabi–Yau 三维体上、底为非紧复曲面；底上紧 2-圈缩到零尺寸时得到六维超共形场论。",
    "question": "六维超共形场论如何从 F-理论的几何极限中出现，几何数据与场论数据怎样对应？",
    "definition": {
        "text": "设 $\\pi\\colon X\\to B$ 是带截面的椭圆纤维化 Calabi–Yau 三维体，$B$ 为非紧复曲面。把不交截面的纤维分量吹落，得到 Weierstrass 方程 $y^{2}=x^{3}+fx+g$，其中 $f$、$g$ 分别是 $\\mathcal{O}(-4K_{B})$、$\\mathcal{O}(-6K_{B})$ 的截面；判别式 $\\Delta=4f^{3}+27g^{2}$ 的零点轨迹标记奇异纤维的位置，也就是七膜所在。取 $B$ 上一组紧 2-圈同时缩到零尺寸的极限，缠在这些 2-圈上的 D3-膜变成无张力弦，得到六维 $(1,0)$ 或 $(2,0)$ 超共形场论；$B$ 非紧保证引力退耦。",
        "notation": "$\\pi\\colon X\\to B$：椭圆纤维化；$K_{B}$：$B$ 的典范丛；$f,g,\\Delta$：Weierstrass 数据；$\\Sigma\\subset B$：七膜所缠的紧曲线；$(\\operatorname{ord}_{\\Sigma}f,\\operatorname{ord}_{\\Sigma}g)$：决定规范代数的消失阶。",
    },
    "key_points": [
        "六维共形不动点没有紫外拉氏量描述，低能理论包含无张力弦；这是本文分类对象的物理特征（p.2）。",
        "$B$ 非紧时六维超引力理论的紧致性限制不适用，因此容易造出大量椭圆模型（p.5）。",
        "每条判别式分支对应一叠七膜，规范代数由 $f,g,\\Delta$ 沿曲线的消失阶决定；非奇异模型要求沿每条曲线 $f$ 的阶小于 4 或 $g$ 的阶小于 6（p.5）。",
        "底上每条紧曲线贡献一个张量多重态，纤维的 2-圈贡献无质量粒子；两类 2-圈叠加产生丰富的六维理论（p.2、p.5）。",
    ],
    "formulas": [
        r"y^{2}=x^{3}+fx+g,\qquad f\in\mathcal{O}(-4K_{B}),\ g\in\mathcal{O}(-6K_{B})",
        r"\Delta=4f^{3}+27g^{2}",
    ],
    "pitfalls": [
        "七膜的身份在椭圆纤维化非平凡时会被 $SL(2,\\mathbb{Z})$ 单值性模糊；探针五膜只在纤维化平凡时才能加（p.7–8；疑点清单 C9）。",
        "Weierstrass 变量的权是 $x$ 权 2、$y$ 权 3、$f$ 权 4、$g$ 权 6；把 $f,g$ 当普通函数会算错消失阶（疑点清单 A12）。",
        "本文只在规范代数层面陈述结论；规范群的全局结构另有微妙（p.5 脚注，疑点清单 B3），不要自行升格为群。",
    ],
    "related": [
        "sy0363/concept/c2-orbifold-classification",
        "sy0363/concept/non-higgsable-cluster",
        "sy0363/concept/tensor-higgs-branch",
    ],
    "sources": [
        src("§1 引言", [2], [3],
            "The basic idea will be to consider F-theory on an elliptically fibered Calabi-Yau threefold π : X →B over a non-compact complex surface B. Gravity also decouples in such cases.",
            ROOT + "/源码/sections/chunk_01.tex:25-25"),
        src("§2 来自 F-理论的 6D 理论", [4], [5],
            "Blowing down all fiber components which do not meet the section leads to a singular fibration π : X →B which always has an equation in Weierstrass form:",
            ROOT + "/源码/sections/chunk_02.tex:11-13"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "底本 PDF p.3（印刷 p.2）§1", "asserts": "非紧底 B、椭圆纤维化 CY 三维体、D3-膜无张力弦三要素均在此段出现。", "verdict": "supports"},
            {"entry": "底本 PDF p.5（印刷 p.4）§2 开头", "asserts": "Weierstrass 方程 (2.1) 与 f∈O(−4KB)、g∈O(−6KB) 的取值空间。"},
            {"entry": "底本 PDF p.6（印刷 p.5）", "asserts": "“we shall focus on the case where B is non-compact”，并说明超引力限制因此不适用。", "verdict": "supports"},
        ],
    },
    "provenance_note": "据底本 §1–§2 重写；公式 (2.1)(2.2) 与消失阶判据逐条对照 PDF p.5–6，术语从《工程文件/术语表.md》。",
})

# --------------------------------------------------------------------------- 2
CARDS.append({
    "id": "sy0363/concept/c2-orbifold-classification",
    "type": "concept",
    "track": "§3–§4",
    "title": "C²/Γ 轨形端点与 U(2) 离散子群",
    "aliases": ["C^2/Γ orbifold", "endpoint", "U(2) discrete subgroup"],
    "summary": "吹落到不含 −1 曲线的端点后，底必形如 C²/Γ；允许的 Γ 只有 SU(2) 的 ADE 子群与 A、D 型推广。",
    "question": "为什么极小 6D SCFT 的端点都是 C²/Γ 型轨形，允许的 Γ 又是哪些群？",
    "definition": {
        "text": "端点（endpoint）指反复吹落所有 $-1$ 曲线后、不再含 $-1$ 曲线的曲线构型 $\\mathcal{C}_{\\text{end}}$ 所对应的底 $B_{\\text{end}}$。本文的主要结果是：所有端点都由 F-理论在 $B_{\\text{end}}=\\mathbb{C}^{2}/\\Gamma$ 上给出，其中 $\\Gamma$ 是 $U(2)$ 的离散子群。允许的 $\\Gamma$ 有两类：$\\Gamma\\subset SU(2)$ 的 ADE 有限子群（给出 $(2,0)$ 理论），以及两类非循环情形——$p$ 阶循环群 $A(x_{1},\\dots,x_{r})$ 与广义 D 型群 $D(y\\,|\\,x_{1},\\dots,x_{\\ell})$，二者都由 Hirzebruch–Jung 负连分数 $p/q$ 描述。",
        "notation": "$\\mathcal{C}=x_{1}\\cdots x_{r}$：一条 $\\mathbb{P}^{1}$ 链，$x_{i}$ 表示自交数取负；$\\omega=e^{2\\pi i/p}$；$p/q$：负连分数；$D_{p+q,q}$：广义 D 型群的常用标号。",
    },
    "key_points": [
        "$\\Gamma\\subset SU(2)$ 时 $\\mathbb{C}^{2}/\\Gamma$ 本身是 Calabi–Yau，椭圆纤维化可以平凡（$B\\times T^{2}$），于是得到 $(2,0)$ 的 ADE 分类（p.9）。",
        "$\\Gamma\\not\\subset SU(2)$ 时，微扰 IIB 下 $\\mathbb{C}^{2}/\\Gamma$ 带闭弦快子；F-理论整族仍是 Calabi–Yau 三维体，靠轴-膨胀子的位置依赖 profile 保住超对称（p.4）。",
        "A 型生成元为 $(z_{1},z_{2})\\mapsto(\\omega z_{1},\\omega^{q}z_{2})$，且 $p/q=x_{1}-1/(x_{2}-\\cdots-1/x_{r})$（式 (4.6)）；D 型把起点换成 $y-1$（式 (4.7)）。",
        "$U(2)$ 有限子群的全分类比这更大，但除 $SU(2)$ 的 ADE 子群外，只有 $A$、$D$ 两族能作为 F-理论的端点（p.14）。",
    ],
    "formulas": [
        r"\mathcal{C}\to\cdots\to\mathcal{C}_{\text{end}},\qquad B_{\text{end}}=\mathbb{C}^{2}/\Gamma,\quad \Gamma\subset U(2)\ \text{离散}",
        r"(z_{1},z_{2})\mapsto(\omega z_{1},\omega^{q}z_{2}),\qquad \omega=e^{2\pi i/p},\qquad \frac{p}{q}=x_{1}-\frac{1}{x_{2}-\cdots\frac{1}{x_{r}}}",
        r"\frac{p}{q}=(y-1)-\frac{1}{x_{1}-\cdots\frac{1}{x_{\ell}}}\quad(\text{D 型})",
    ],
    "pitfalls": [
        "$p/q$ 是负连分数：$24/7$ 写作 $4-1/(2-1/4)$，不能按正号 $4+1/(2+1/4)$ 读（附录 D；疑点清单 A8）。",
        "左右反读构型 $x_{r}\\cdots x_{1}$ 给同一轨形群的另一生成元，不是另一个几何；表 1、表 2 因此只列一个代表（p.13、p.27；疑点清单 A10）。",
        "“端点”不是图论意义的 endpoint，而是“吹落到没有 $-1$ 曲线”的构型；把它当成图的叶节点会误解 §4 的排除论证（p.13；疑点清单 C3）。",
    ],
    "related": [
        "sy0363/concept/f-theory-six-dim-limit",
        "sy0363/concept/generalized-ade-family",
        "sy0363/concept/blowup-chain",
    ],
    "sources": [
        src("§4 极小模型的分类，(4.3)", [13], [14],
            "Quite surprisingly, it turns out that all the endpoints are specified by taking F-theory on a base of the form:",
            ROOT + "/源码/sections/chunk_04.tex:86-91"),
        src("§3.3 单簇与轨形，(3.6)–(3.7)", [10], [11],
            "Upon blowdown, all of these configurations define an orbifold of C2 by a discrete cyclic subgroup of U(2).",
            ROOT + "/源码/sections/chunk_03.tex:78-94"),
        src("§4 极小模型的分类（端点允许的群）", [14], [15],
            "The finite subgroups of U(2) have been classified [41–43] and our groups A(x1, ..., xr) and D(y|x1, ..., xℓ) do not exhaust the list, but in addition to the ADE subgroups of SU(2), they are the only ones which occur as endpoints in F-theory.",
            ROOT + "/源码/sections/chunk_04.tex:118-118"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "底本 PDF p.14（印刷 p.13）式 (4.3)", "asserts": "B_end = C2/Γ，Γ 为 U(2) 离散子群。", "verdict": "supports"},
            {"entry": "底本 PDF p.15（印刷 p.14）", "asserts": "A(x1..xr)、D(y|x1..xℓ) 未穷尽 U(2) 有限子群，但只有它们在 F-理论中作为端点出现。", "verdict": "supports"},
            {"entry": "附录 D PDF p.43（印刷 p.42）", "asserts": "p/q=24/7 对应负连分数 (4,2,4)，用于核对 (4.6) 的符号约定。", "verdict": "supports"},
        ],
    },
    "provenance_note": "据底本 §3.3、§4 重写；(4.3)–(4.7) 与 PDF p.14–15 逐行对照，负连分数读法从疑点清单 A8。",
})

# --------------------------------------------------------------------------- 3
CARDS.append({
    "id": "sy0363/concept/generalized-ade-family",
    "type": "concept",
    "track": "§5",
    "title": "广义 ADE：刚性族 αA_Nβ 与 D_Nγ",
    "aliases": ["generalized ADE", "rigid theories", "αANβ", "DNγ"],
    "summary": "非 SU(2) 的 U(2) 轨形只给广义 A/D 型；极小理论由此得到无穷刚性族 αA_Nβ、D_Nγ 加 18 个 A 型例外。",
    "question": "非 SU(2) 的 U(2) 轨形给出哪些极小 6D SCFT 族，族参数受什么限制？",
    "definition": {
        "text": "对广义 A 型与 D 型端点，作者定义“刚性”极小理论族：$\\mathcal{C}_{\\text{rigid}}^{(A)}=\\alpha A_{N}\\beta$（$N\\ge 0$）与 $\\mathcal{C}_{\\text{rigid}}^{(D)}=D_{N}\\gamma$（$N\\ge 2$），其中 $A_{N}$、$D_{N}$ 指每节点标 2 的 Dynkin 图，$\\gamma$ 接在 $D_{N}$ 线性部分的末端；$\\alpha,\\beta,\\gamma$ 是至多五个节点的广义 A 型子图。每个数字表示自交数取负号（“7”即自交数 $-7$ 的 $\\mathbb{P}^{1}$）。刚性指把任一节点的整数调大就不相容；把标号调小（只要 $\\ge 2$）总能得到另一个极小理论，因此刚性理论是理论集合的凸包顶点。",
        "notation": "$\\alpha A_{N}\\beta$：左端子图 $\\alpha$ + $A_{N}$ 链 + 右端子图 $\\beta$；$D_{N}\\gamma$：$D_{N}$ 线性部分末端接 $\\gamma$；数字 = 自交数取负。",
    },
    "key_points": [
        "$\\alpha\\in\\{7,33,24,223,2223,22223\\}$、$\\beta\\in\\{7,33,42,322,3222,32222\\}$、$\\gamma\\in\\{24,32\\}$；引言 (1.3)–(1.5) 与 §5 的 (5.9)–(5.11) 两处逐字一致（p.3、p.23）。",
        "18 个 A 型例外列于 (5.12)（不超过 9 条曲线）：$(12),92,83,822,8222,82222,352,343,262,2522,25222,252222,22422,224222,2242222,2224222,22242222,222242222$（p.24）。",
        "D 型刚性族 $D_{N}\\gamma$ 没有例外；四曲线只有两个刚性 D 型构型（(5.17)），一般形为 (5.20) 的三价顶点加一条链（p.26）。",
        "表 1（$\\le10$ 曲线）的十曲线列有 20 条，表 2 在 $N=0$ 给 21 个物理不同的刚性族，只差 $2223223222$（该串是回文，不能用镜像去重解释；原文如此，疑点 D2/F4）。",
    ],
    "formulas": [
        r"\mathcal{C}_{\text{rigid}}^{(A)}=\alpha A_{N}\beta\quad(N\ge 0),\qquad \mathcal{C}_{\text{rigid}}^{(D)}=D_{N}\gamma\quad(N\ge 2)",
        r"\alpha\in\{7,33,24,223,2223,22223\},\quad \beta\in\{7,33,42,322,3222,32222\},\quad \gamma\in\{24,32\}",
        r"(12),92,83,822,8222,82222,352,343,262,2522,25222,252222,22422,224222,2242222,2224222,22242222,222242222",
    ],
    "pitfalls": [
        "构型串里的数字是自交数取负，不是长度或重数：$7A_{N}7$ 是两端各一条 $-7$ 曲线，中间 $N$ 条 $-2$（疑点清单 A1、A3）。",
        "$(12)$ 指单条自交数 $-12$ 的曲线，不是“两条曲线 1、2”；括号正是为了防这种误读（表 1 题注 p.25；疑点 A2）。",
        "18 个例外只出现在 A 型且不超过 9 条曲线；但表 1 十曲线列与表 2 相差的一条是表 1 漏列，不能自行补行改数（p.25–27；疑点 D2/F4）。",
    ],
    "related": [
        "sy0363/concept/c2-orbifold-classification",
        "sy0363/concept/blowup-chain",
        "sy0363/conjecture/completeness",
    ],
    "sources": [
        src("§1 引言，(1.1)–(1.5)", [3], [4],
            "where each label denotes the self-intersection with signs reversed. The rigid theories have the property that increasing the integer at any node would lead to an inconsistent F-theory model.",
            ROOT + "/源码/sections/chunk_01.tex:35-44"),
        src("§5 端点的分类（刚性与凸包）", [23], [24],
            "Since decreasing the value of x also produces a consistent endpoint (provided the new value is greater than or equal to two), this collection of theories forms a convex hull, and our task is to determine its shape.",
            ROOT + "/源码/sections/chunk_07.tex:44-62"),
        src("§5.1 广义 A 型理论（表 1）", [25], [26],
            "Table 1: Table of rigid theories for A-type graphs for up to ten curves.",
            ROOT + "/源码/sections/chunk_07.tex:110-138"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "底本 PDF p.4（印刷 p.3）式 (1.3)–(1.5)", "asserts": "α、β、γ 的集合与“每个标号表示自交数取负”。", "verdict": "supports"},
            {"entry": "底本 PDF p.24–25（印刷 p.23–24）§5 开头", "asserts": "(5.7)–(5.12) 与 (1.1)–(1.5) 一致；18 个例外逐项计数。", "verdict": "supports"},
            {"entry": "底本 PDF p.26、p.28（印刷 p.25、p.27）表 1/表 2", "asserts": "表 1 十曲线列 20 条，表 2 题注称 21 个物理不同的刚性端点。", "verdict": "supports"},
        ],
    },
    "provenance_note": "据底本 §1、§5 重写；族与例外逐项对照 PDF p.4、p.24，表 1/表 2 差异取疑点清单 D2/F4 的复核结论。",
})

# --------------------------------------------------------------------------- 4
CARDS.append({
    "id": "sy0363/concept/e-string",
    "type": "concept",
    "track": "§3",
    "title": "E-弦理论与小 E₈ 瞬子",
    "aliases": ["E-string theory", "small E8 instanton", "O(-1) -> P1"],
    "summary": "E-弦理论是异质 E₈ 小瞬子的六维理论；几何上由底 O(−1)→P¹ 把 P¹ 缩到零得到，E₈ 成为味对称。",
    "question": "E-弦理论的物理定义与 F-理论几何描述如何对应，它为什么充当粘合各 NHC 的“胶水”？",
    "definition": {
        "text": "E-弦理论可定义为异质 $E_{8}\\times E_{8}$ 弦论中一个小的 $E_{8}$ 瞬子的六维理论；在该描述里，异质侧的 $E_{8}$ 规范对称性变成超共形理论的味对称。F-理论的几何描述是：取底 $B=\\mathcal{O}(-1)\\to\\mathbb{P}^{1}$，把 $\\mathbb{P}^{1}$ 缩到零尺寸到达共形相。局部 Weierstrass 模型为 $y^{2}=x^{3}+z^{\\prime}z^{5}$（式 (3.4)），交点 $z^{\\prime}=z=0$ 是小瞬子所在；吹胀该交点引入一条额外的 $\\mathbb{P}^{1}$，局部几何为 $\\mathcal{O}(-1)\\to\\mathbb{P}^{1}$，沿 $z=0$ 有一张非紧七膜给出 $E_{8}$ 味对称。",
        "notation": "$(z,z^{\\prime})$：$\\mathbb{C}^{2}$ 坐标；$\\mathcal{O}(-1)\\to\\mathbb{P}^{1}$：底的局部几何；$\\mathfrak{e}_{8}$：味对称代数。",
    },
    "key_points": [
        "$E_{8}$ 在这里是味对称而非规范对称；用 $-1$ 曲线粘两个 NHC，等于规范化 $\\mathfrak{e}_{8}$ 的一个乘积子代数（p.9–10）。",
        "同一奇点还可用 $y^{2}=x^{3}+f_{4}(z,z^{\\prime})x+g_{6}(z,z^{\\prime})$ 描述（式 (3.5)，$f_{4},g_{6}$ 为 4、6 次齐次）；不同写法只差 6D 理论的无关形变（p.10）。",
        "在 $T^{2}$ 上紧化给出具有 $E_{8}$ 味对称的四维 $\\mathcal{N}=2$ Minahan–Nemeschansky 理论（p.2）。",
        "在 $n=9,10,11$ 的极小模型里，小瞬子表现为 $g_{3}(z^{\\prime})$ 的零点；吹胀这些零点得到一条 $-12$ 曲线加 $12-n$ 条 $-1$ 曲线（p.6）。",
    ],
    "formulas": [
        r"y^{2}=x^{3}+z^{\prime}z^{5}",
        r"y^{2}=x^{3}+f_{4}(z,z^{\prime})x+g_{6}(z,z^{\prime})",
    ],
    "pitfalls": [
        "E-弦 $\\ne$ $E_{8}$ 味对称本身；$E_{8}$ 是味对称，不是该 SCFT 的规范对称（p.2、p.9）。",
        "small instanton 与 probe five-brane 是两件事：后者只在椭圆纤维化平凡时才能加，否则五膜身份被 $SL(2,\\mathbb{Z})$ 单值性模糊（p.7–8；疑点清单 C9）。",
        "同一奇点的不同 Weierstrass 写法不是不同理论；(3.4) 与 (3.5) 的差别只是无关形变，不要据此说“两个 E-弦理论”（p.10）。",
    ],
    "related": [
        "sy0363/concept/non-higgsable-cluster",
        "sy0363/concept/gluing-condition",
        "sy0363/concept/f-theory-six-dim-limit",
    ],
    "sources": [
        src("§1 引言", [2], [3],
            "The most well-known example of this type is the E-string theory, which can be defined as the theory of a small E8 instanton in heterotic E8 × E8 string theory [3–5].",
            ROOT + "/源码/sections/chunk_01.tex:19-19"),
        src("§3.2 E-弦理论", [9], [10],
            "Perhaps the simplest example of this type is the E-string theory defined by the base O(−1) →P1. We reach the conformal phase by shrinking the P1 to zero size.",
            ROOT + "/源码/sections/chunk_03.tex:55-63"),
        src("§3.2 E-弦理论（无关形变）", [10], [11],
            "However, all of these different choices amount to irrelevant deformations of the 6D theory.",
            ROOT + "/源码/sections/chunk_03.tex:65-71"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "底本 PDF p.3（印刷 p.2）§1", "asserts": "E-弦 = 异质 E8×E8 中小 E8 瞬子；E8 变味对称。", "verdict": "supports"},
            {"entry": "底本 PDF p.10–11（印刷 p.9–10）§3.2", "asserts": "(3.4)(3.5) 同奇点、无关形变；吹胀后 O(−1)→P1 与 E8 七膜。", "verdict": "supports"},
            {"entry": "底本 PDF p.7（印刷 p.6）", "asserts": "n=9,10,11 的 g3(z′) 零点为小瞬子，吹胀得 −12 曲线与 12−n 条 −1。", "verdict": "supports"},
        ],
    },
    "provenance_note": "据底本 §1、§3.2、§2 重写；(3.4)(3.5) 与 PDF p.10–11 对照，small instanton 的 n=9,10,11 描述取 PDF p.7。",
})
