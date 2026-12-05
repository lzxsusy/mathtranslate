# -*- coding: utf-8 -*-
"""生成 kap10 概念卡（第 2 批：c10–c19）。"""
import io
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(ROOT, "cards")

BOOK = ("A. Kapustin, Topological Field Theory, Higher Categories, and Their Applications, "
        "arXiv:1004.2307v2 [hep-th], 2010, 22 pp.")
PREFIX = "08_source_code/SY02-91_拓扑场论高阶范畴及其应用（Kapustin）/源码/chunks/"
PN = "印刷页 = PDF 页（底本无封面偏移，共 22 页）"


def src(page, section, quote, anchor_file, l1, l2, note):
    return {
        "book": BOOK,
        "section": section,
        "pages": [page],
        "pdf_pages": [page],
        "page_note": PN,
        "quote": quote,
        "anchor": "%s%s:L%d-L%d（%s）" % (PREFIX, anchor_file, l1, l2, note),
    }


CONCEPTS = []

CONCEPTS.append(dict(
    slug="boundary-changing-line-operator",
    track="§2.2",
    title="变界线算子与其范畴 $\\mathcal{W}_{XY}$",
    aliases=["变界线算子", "boundary-changing line operator", "W_XY", "线算子"],
    summary=("变界线算子是在三维 TFT 的边界面上沿一条闭曲线把边界条件从 $\\mathbb{X}$ 换成 $\\mathbb{Y}$ 的 1 维算子。"
             "它们构成范畴 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$：对象是线算子，态射是插在线算子接合处的点算子。"
             "线算子的融合给出这个范畴上的张量积，从而把边界条件组织成 2-范畴。"),
    question="三维中切换边界条件为什么需要线算子，而二维只需要点算子？",
    definition={
        "text": ("在三维 TFT 的边界面 $\\partial W$ 上，若某条闭曲线把被标号 $\\mathbb{X}$ 的区域与被标号 $\\mathbb{Y}$ 的区域分开，"
                 "则沿这条曲线的邻域需要额外数据，这些数据定义一个从 $\\mathbb{X}$ 到 $\\mathbb{Y}$ 的变界线算子。"
                 "所有这类算子构成集合 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$，它可以融合"
                 "（式 (1)）；它的元素之间可以插入点算子，点算子构成态射空间 $\\mathcal{V}_{AB}$。"),
        "notation": "$\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$：线算子的范畴；$\\otimes$：融合；$\\mathcal{V}_{AB}$：接合处点算子空间。",
    },
    key_points=[
        "维度账：二维的切换点位于 0 维（分界点），三维的切换线位于 1 维（闭曲线），所以载体升高一维。",
        "线算子不能直接比较相等，只能比较同构：$\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 是范畴，这是论文反复强调的要点。",
        "线算子的融合（$A\\otimes B$）来自两条曲线相撞的极限，与 §2.1 点算子的融合是同一机制（图 4）。",
        "插入在线算子接合处的点算子给出 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 的态射，其融合给出态射的复合（图 6）。",
        "把 $\\mathbb{X}$ 取成 $\\mathbb{Y}$ 时 $\\mathcal{W}_{\\mathbb{X}\\mathbb{X}}$ 是幺半范畴，平凡的线算子是单位对象。",
    ],
    formulas=[
        "$\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}\\times\\mathcal{W}_{\\mathbb{Y}\\mathbb{Z}}\\to\\mathcal{W}_{\\mathbb{X}\\mathbb{Z}},\\quad (A,B)\\mapsto A\\otimes B$",
        "$\\mathrm{Hom}_{\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}}(A,B)=\\mathcal{V}_{AB}$",
    ],
    pitfalls=[
        "变界线算子是沿闭曲线支撑的，不是边界上的局域算子；把它当成『一点上的插入』会丢掉它的拓扑信息。",
        "融合积 $\\otimes$ 只在相邻的线算子之间定义，方向不能颠倒：$\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}\\otimes\\mathcal{W}_{\\mathbb{Y}\\mathbb{Z}}$ 与反向积不是同一个东西。",
        "论文没有断言 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 一定是有限范畴或半单范畴，这些额外性质要按具体模型判断。",
    ],
    related=[
        "kap10/concept/two-category-of-boundary-conditions",
        "kap10/concept/boundary-changing-point-operator",
        "kap10/concept/fusion-product",
        "kap10/deriv/line-operator-to-2category",
    ],
    source=src(7, "§2.2（变界线算子的乘积）",
               "Composition of morphisms in the category WXY arises from the fusion of point operators sitting at the junctions of boundary-changing line operators.",
               "ch-03.tex", 61, 65, "线算子之间的点算子给出态射复合"),
    provenance="据底本 §2.2（印 7）改写；ggl20 的 boundary-changing-line-2category 与前卡分工，本卡专讲线算子。",
))

CONCEPTS.append(dict(
    slug="pentagon-identity",
    track="§2.2",
    title="五边形恒等式与融合积的结合性",
    aliases=["pentagon identity", "五边形公理", "结合性约束"],
    summary=("融合积 $\\otimes$ 的结合性不能写成等式：三个线算子的两种括号方式只给出同构"
             "$(A\\otimes B)\\otimes C\\simeq A\\otimes(B\\otimes C)$。这个同构必须被指定，并且满足五边形恒等式，"
             "否则『三重张量积』无定义。这是论文从集合升到范畴、再从范畴升到 2-范畴的关键一步。"),
    question="为什么融合积的结合性只能写成同构，而不能写成等式？",
    definition={
        "text": ("对任意 $A\\in\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$、$B\\in\\mathcal{W}_{\\mathbb{Y}\\mathbb{Z}}$、$C\\in\\mathcal{W}_{\\mathbb{Z}\\mathbb{T}}$，"
                 "存在同构 $\\alpha_{A,B,C}:(A\\otimes B)\\otimes C\\to A\\otimes(B\\otimes C)$。这些同构必须满足五边形恒等式："
                 "四条结合路径 $((A\\otimes B)\\otimes C)\\otimes D\\to A\\otimes(B\\otimes(C\\otimes D))$ 的两种组合方式给出同一个同构。"),
        "notation": "$\\alpha$：结合子（associator）；五边形恒等式 [25]；$\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 由此成为范畴化意义上的幺半结构。",
    },
    key_points=[
        "论文明确写出的是同构而不是等式：$(A\\otimes B)\\otimes C\\simeq A\\otimes(B\\otimes C)$（式在 §2.2 末）。",
        "『这个同构必须被指定，并且必须满足五边形恒等式』——这两句话是 2-范畴公理的核心，出自 [25]。",
        "之所以不能要求等式，是因为 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 里的对象只能比较同构（物理上等价的线算子未必数值相等）。",
        "五边形恒等式保证任意多重融合的括号化方式给出唯一的同构类，这是『结合性在范畴层面成立』的精确含义。",
        "这条要求与幺半范畴的标准定义一致，只是这里发生在 2-范畴的 1-态射层面。",
    ],
    formulas=[
        "$(A\\otimes B)\\otimes C\\;\\simeq\\;A\\otimes(B\\otimes C)$",
        "$\\alpha_{A,B,C}:(A\\otimes B)\\otimes C\\to A\\otimes(B\\otimes C)$",
        "$\\text{五边形：}(\\alpha\\circ\\alpha)\\text{ 的两条路径相等}$",
    ],
    pitfalls=[
        "五边形恒等式不是『再加一条公理以防万一』：少了它，张量积就不是结合的，$\\mathcal{W}$ 也就不是 2-范畴。",
        "不要把它与幺半范畴的三角形公理混淆：三角形约束单位对象，五边形约束三重积的结合。",
        "同构 $\\alpha$ 是数据而不是性质：不同的 $\\alpha$ 可以给出不等价的 2-范畴。",
    ],
    related=[
        "kap10/concept/two-category-of-boundary-conditions",
        "kap10/concept/boundary-changing-line-operator",
        "kap10/concept/monoidal-k-category",
        "kap10/concept/fusion-product",
    ],
    source=src(8, "§2.2（结合性与五边形）",
               "The isomorphism must be specified and must satisfy the so-called pentagon identity [25].",
               "ch-03.tex", 99, 104, "结合性同构与五边形恒等式"),
    provenance="据底本 §2.2（印 8）改写；ggl20 无单卡；本卡把『同构不是等式』的理由单列。",
))

CONCEPTS.append(dict(
    slug="defect",
    track="§2.3",
    title="缺陷（defect）与 $k$ 维缺陷",
    aliases=["缺陷", "defect", "局域算子", "线算子", "面算子"],
    summary=("缺陷是在流形的一个子流形上『人为插入』的物理对象：0 维缺陷是局域算子，1 维缺陷是线算子，"
             "2 维缺陷是面算子。在 $n$ 维 TFT 中，$k$ 维缺陷构成一个 $k$-范畴 $\\mathcal{D}_k$，"
             "这正是扩展 TFT 分层的物理来源。"),
    question="缺陷的维数与它所属的范畴层级是什么关系？",
    definition={
        "text": ("在 $n$ 维 TFT 中，支撑在 $k$ 维子流形上的缺陷（$k=0,1,2,\\dots$）构成 $k$-范畴 $\\mathcal{D}_k$："
                 "对象是 $k$ 维缺陷，1-态射是支撑在更高一维子流形上的缺陷，依此类推。"
                 "0 维缺陷称为局域算子，1 维缺陷称为线算子，2 维缺陷称为面算子。"),
        "notation": "$\\mathcal{D}_k$：$k$ 维缺陷的 $k$-范畴；$k=0$ 时退化为向量空间（态—算子对应）。",
    },
    key_points=[
        "论文用统一的术语串起全文：局域算子（$k=0$）、线算子（$k=1$）、面算子（$k=2$）都是缺陷的特殊情形。",
        "$k$ 维缺陷之所以构成 $k$-范畴，是因为切换缺陷需要在更高一维的子流形上插入新缺陷，层层嵌套正好对应『对象—1-态射—2-态射』。",
        "$k=0$ 时 $\\mathcal{D}_0$ 是向量空间，这就是态—算子对应（state-operator correspondence）。",
        "缺陷可以融合，这给出 $\\mathcal{D}_k$ 上的幺半结构（§2.3 末与 §5）。",
        "论文用 $N=S^{n-k-1}\\times M$ 上的 KK 约化给出 $\\mathcal{D}_k$ 的构造（见 Kaluza–Klein 约化卡）。",
    ],
    formulas=[
        "$k=0$：局域算子 $\\rightsquigarrow$ 向量空间",
        "$k=1$：线算子 $\\rightsquigarrow$ $\\C$-线性范畴",
        "$k=2$：面算子 $\\rightsquigarrow$ $\\C$-线性 2-范畴",
    ],
    pitfalls=[
        "缺陷不是『奇异点』：它是人为插入的可控对象，用来标号/装饰流形，和场论本身的奇性无关。",
        "『$k$ 维缺陷构成 $k$-范畴』里的 $k$ 是缺陷的维数，不是环境的维数；不要与 $n$ 维 TFT 的 $n$ 混淆。",
        "论文对 $\\mathcal{D}_k$ 只给构造不给严格定义：严格化依赖 $\\infty$-范畴（§5）。",
    ],
    related=[
        "kap10/concept/kaluza-klein-reduction",
        "kap10/concept/monoidal-k-category",
        "kap10/concept/two-category-of-boundary-conditions",
        "kap10/deriv/defect-dimension-to-k-category",
    ],
    source=src(9, "§2.3（缺陷的分类）",
               "Zero-dimensional defects are also known as local operators, one-dimensional defects are known as line operators, two-dimensional defects are known as surface operators.",
               "ch-03.tex", 136, 140, "局域算子/线算子/面算子的统一说法"),
    provenance="据底本 §2.3（印 9–10）改写；ggl20 的 defect-k-category 与本卡同题，本卡聚焦维数—层级的对应。",
))

CONCEPTS.append(dict(
    slug="monoidal-k-category",
    track="§2.3",
    title="幺半 / 编织幺半 / 对称幺半 $k$-范畴",
    aliases=["monoidal k-category", "braided monoidal", "symmetric monoidal", "幺半范畴"],
    summary=("缺陷的融合使 $k$-范畴 $\\mathcal{D}_k$ 自动获得幺半结构。当 $n-k>2$ 时该结构是对称的，"
             "当 $n-k=2$ 时只是编织的；$n-k=2$ 这一档正是四维拓扑规范理论在圆周上配给的 2-范畴所处的位置，"
             "也是『刚性编织幺半 2-范畴』这一说法的来源。"),
    question="为什么有些情形只得到编织幺半结构，而不能得到对称幺半结构？",
    definition={
        "text": ("$k$ 维缺陷可以融合，于是 $\\mathcal{D}_k$ 带有幺半结构。若把缺陷的融合看作配边的合成，"
                 "则交换两个缺陷相当于在 $n-k$ 维法向空间里交换两个点；法向空间的余维 $n-k$ 决定结构强弱："
                 "$n-k>2$ 时交换两次可连续形变到恒等，得到对称幺半；$n-k=2$ 时只能得到编织幺半。"),
        "notation": "$\\mathcal{D}_k$：$k$ 维缺陷的 $k$-范畴；$n-k$：缺陷在环境中的余维。",
    },
    key_points=[
        "论文的原话：『若 $n-k$ 大于 $2$，它也是交换的，而当 $n-k=2$ 时它只是编织的』。",
        "这一档次的划分有直接的几何理由：余维 2 时绕另一缺陷一圈给出非平凡的单值，余维 ≥3 时绕行可以解开。",
        "四维拓扑规范理论在圆周上配给的 2-范畴 $\\mathcal{F}(G,t,S^1)$ 正是编织幺半的，而不是对称幺半的（§4.2、§5）。",
        "与 $\\infty$-范畴的定义相比，论文指出 Monoidal/braided 2-范畴的既有定义（Kapranov–Voevodsky [16]）是否与扩展 TFT 自然给出的定义一致，尚不清楚。",
        "幺半结构是『缺陷可融合』的代数化，和 §2.1 的融合积是同一件事的高维版本。",
    ],
    formulas=[
        "$\\mathcal{D}_k\\ \\text{幺半}$；$n-k>2\\Rightarrow$ 对称；$n-k=2\\Rightarrow$ 编织",
        "$\\mathcal{F}(G,t,S^1)$：刚性编织幺半 2-范畴（$n-k=2$）",
    ],
    pitfalls=[
        "『编织』不是『交换』的弱化版这么含糊：编织幺半范畴带辫子同构 $c_{A,B}:A\\otimes B\\to B\\otimes A$ 与杨–巴克斯特方程。",
        "不要把 $k$-范畴的幺半结构与 $k$-范畴本身的合成混淆：前者是缺陷的融合，后者是态射的复合。",
        "论文对 2-范畴层面的既有定义持保留态度，不要据本文断言 Kapranov–Voevodsky 定义已被验证。",
    ],
    related=[
        "kap10/concept/defect",
        "kap10/concept/infinity-n-category",
        "kap10/concept/rigid-braided-monoidal-2category",
        "kap10/concept/pentagon-identity",
        "kap10/deriv/defect-dimension-to-k-category",
    ],
    source=src(10, "§2.3（缺陷融合与幺半结构）",
               "Thus monoidal, braided monoidal and symmetric monoidal k-categories also naturally arise from Extended TFT.",
               "ch-03.tex", 162, 162, "缺陷融合给出各类幺半 k-范畴"),
    provenance="据底本 §2.3（印 10）改写；ggl20 无单卡；本卡把『余维决定结构强弱』写成要点。",
))

CONCEPTS.append(dict(
    slug="rozansky-witten-model",
    track="§3.1",
    title="Rozansky–Witten 模型",
    aliases=["RW 模型", "Rozansky-Witten", "三维 sigma 模型"],
    summary=("Rozansky–Witten 模型是靶为带全纯辛形式的复流形 $X$ 的三维 sigma 模型，除玻色场 $\\phi:M\\to X$ 外还有"
             "两个费米场 $\\eta$、$\\rho$。它的作用量可写成 $S=Q(V)+S_0$，其中 $S_0=Q(V)$ 之外的部分与 Chern–Simons"
             "作用量逐项对应，因此它是 Chern–Simons 的『奇类比』。论文用它作为扩展 TFT 分层中唯一可显式计算的例子。"),
    question="为什么说 Rozansky–Witten 模型是 Chern–Simons 的奇类比？",
    definition={
        "text": ("设 $M$ 为定向 3 维流形，$X$ 为带全纯辛形式 $\\Omega$ 的复流形。RW 模型的场是"
                 "玻色场 $\\phi:M\\to X$ 与费米场 $\\eta\\in\\Gamma(\\phi^*T^{0,1}X)$、"
                 "$\\rho\\in\\Gamma(\\phi^*T^{1,0}X\\otimes T^*M)$。配分函数是超流形 $\\mathcal{M}$（局部坐标 $(\\phi,\\eta,\\rho)$）上的"
                 "泛函积分，测度 $\\sim\\exp(-S(\\phi,\\eta,\\rho))$，且关于某个奇向量场 $Q$ 不变，$\\{Q,Q\\}=0$。"),
        "notation": "$X$：靶（复辛流形）；$\\Omega$：全纯辛形式；$Q$：奇向量场（BRST 型）；$S=Q(V)+S_0$。",
    },
    key_points=[
        "拓扑性来自 $S=Q(V)+S_0$：$Q$-恰当项不改变配分函数，而 $S_0$ 与 $M$ 的度量无关。",
        "$S_0=\\int_M\\big(\\Omega(\\rho,D\\rho)+\\frac13\\Omega(\\rho,R(\\rho,\\rho,\\eta))\\big)$ 与 Chern–Simons 作用量 "
        "$S_{CS}=\\int_M\\big(\\kappa(A,dA)+\\frac13\\kappa(A,[A,A])\\big)$ 逐项对应：$\\rho\\leftrightarrow A$，$R\\leftrightarrow[\\cdot,\\cdot]$，$\\Omega\\leftrightarrow\\kappa$。",
        "费曼图展开与 Chern–Simons 基本相同，只是把结构常数换成曲率张量，因此配分函数是 $M$ 的有限型不变量。",
        "闭定向 2 维流形（亏格 $g$）配的向量空间已知为 $\\bigoplus_p H^p_{\\bar\\partial}(X,(\\bigwedge T^{1,0}X)^{\\otimes g})$。",
        "论文用它作为『三维 TFT 的边界条件』的具体模型：靶流形 $X$ 的复 Lagrange 子流形给边界条件，其膜范畴是 $D_{\\Z_2}(\\Coh(Y))$。",
    ],
    formulas=[
        "$S=Q(V)+S_0$，$\\{Q,Q\\}=0$",
        "$S_0=\\int_M\\Big(\\Omega(\\rho,D\\rho)+\\tfrac13\\Omega(\\rho,R(\\rho,\\rho,\\eta))\\Big)$",
        "$S_{CS}=\\int_M\\Big(\\kappa(A,dA)+\\tfrac13\\kappa(A,[A,A])\\Big)$",
        "$\\bigoplus_p H^p_{\\bar\\partial}\\Big(X,\\big(\\textstyle\\bigwedge T^{1,0}X\\big)^{\\otimes g}\\Big)$",
    ],
    pitfalls=[
        "RW 模型不是拓扑 $\\sigma$-模型的标准例子：它的拓扑性靠 $Q$-恰当性，而不是靠把 $\\phi$ 取成常值。",
        "$\\Omega$ 必须是全纯辛形式（$X$ 是复辛流形），否则 $S_0$ 写不出来，模型也就不存在。",
        "论文不给出 $S$ 的显式式子（引 [31]），所以本卡也不补：任何『完整作用量』的写法都必须注明是转引。",
        "『有限型不变量』是对闭 3 维流形配分函数而言，不是对带边界流形；带边界时要换成范畴。",
    ],
    related=[
        "kap10/concept/two-periodic-derived-category",
        "kap10/concept/complex-lagrangian-brane",
        "kap10/concept/coherent-sheaves-derived-category",
        "kap10/concept/matrix-factorization",
    ],
    source=src(11, "§3.1 定义与基本性质",
               "the Rozansky-Witten model is an odd analogue of Chern-Simons theory.",
               "ch-04.tex", 2, 6, "RW 模型的场与奇类比"),
    provenance="据底本 §3.1（印 10–11）改写；ggl20 的 rozansky-witten-model 与本卡同题，本卡补入逐项对应的公式。",
))

CONCEPTS.append(dict(
    slug="coherent-sheaves-derived-category",
    track="§3.1",
    title="凝聚层的导出范畴与 B-模型",
    aliases=["导出范畴", "derived category of coherent sheaves", "D^b(Coh)"],
    summary=("以复流形 $X$ 为靶的 B-模型的膜范畴已被充分理解，它等价于 $X$ 上凝聚层的导出范畴。"
             "论文用它说明：三维 TFT 沿圆周约化得到的二维理论就是 B-模型，因此圆周配的范畴是导出范畴的"
             "一个变体——差别只在于分次。"),
    question="B-模型的膜范畴为什么是凝聚层的导出范畴？",
    definition={
        "text": ("对复流形 $X$，以 $X$ 为靶的 B-模型的膜是复子流形及其上的全纯丛（含相干层），"
                 "膜之间的态射由导出函子 $\\mathrm{Ext}$ 给出；把链复形形式地局部化（反转拟同构）之后，"
                 "得到的就是有界导出范畴 $D^b(\\Coh(X))$。"),
        "notation": "$D^b(\\Coh(X))$：有界导出范畴；$\\Coh(X)$：凝聚层阿贝尔范畴。",
    },
    key_points=[
        "论文用它作为『三维 RW 模型沿 $S^1$ 约化得到二维 B-模型』的落点：$X$ 同时是三维靶与二维靶。",
        "B-模型的膜范畴『已被充分理解』且『已知等价于凝聚层的导出范畴 [7, 1]』——这是本文唯一直接引用的等价。",
        "导出范畴带三角结构（平移、锥），这对应膜范畴里的『tachyon 凝聚』类操作。",
        "论文关心的变体是 2-周期版本 $D_{\\Z_2}(\\Coh(X))$：把 $\\Z$-分次换成 $\\Z_2$-分次。",
        "$\\Coh(X)$ 是阿贝尔范畴，导出范畴是它的三角化；这一步『形式地反转拟同构』在文中被明确提到。",
    ],
    formulas=[
        "$\\text{B-模型的膜范畴}\\;\\simeq\\;D^b(\\Coh(X))$",
        "$\\mathrm{Hom}_{D^b}(\\mathcal{F},\\mathcal{G})=\\bigoplus_k\\mathrm{Ext}^k_{\\Coh(X)}(\\mathcal{F},\\mathcal{G})[k]$",
    ],
    pitfalls=[
        "导出范畴不是凝聚层范畴：对象是复形，态射要经过局部化，直接比较层会得到错误的态射空间。",
        "『有界』在这里指复形只在有限个次数非零；换成无界会改变范畴的等价类。",
        "B-模型还依赖复结构，而 RW 模型只依赖复辛结构：两者在 $X$ 上『碰巧』共享同一个靶，但结构不同。",
    ],
    related=[
        "kap10/concept/two-periodic-derived-category",
        "kap10/concept/rozansky-witten-model",
        "kap10/concept/matrix-factorization",
        "kap10/concept/monoidal-deformations-conjecture",
    ],
    source=src(12, "§3.1（沿 $S^1$ 约化得到 B-模型）",
               "Its category of branes is well understood and is known to be equivalent to the derived category of coherent sheaves [7, 1].",
               "ch-04.tex", 27, 29, "B-模型的膜范畴即凝聚层导出范畴"),
    provenance="据底本 §3.1（印 12）改写；ggl20 的 two-periodic-derived-category 覆盖相邻内容，本卡专讲非周期版本。",
))

CONCEPTS.append(dict(
    slug="two-periodic-derived-category",
    track="§3.1",
    title="2-周期导出范畴 $D_{\\Z_2}(\\Coh(X))$",
    aliases=["2-周期导出范畴", "2-periodic", "D_{Z2}(Coh)"],
    summary=("三维 RW 模型沿 $S^1$ 约化得到的二维理论不是普通 B-模型，而是它的 $\\Z_2$-分次版本："
             "分次群从 $\\Z$ 换成 $\\Z_2$，于是导出范畴变成『2-周期』的，记作 $D_{\\Z_2}(\\Coh(X))$。"
             "这个范畴是论文 §3 的主角，也是四维理论沿曲面约化所给范畴的原型。"),
    question="为什么圆周配的范畴是 2-周期的，而不是普通的导出范畴？",
    definition={
        "text": ("$D_{\\Z_2}(\\Coh(X))$ 是 $X$ 上凝聚层的 $\\Z_2$-分次复形范畴，态射照例通过形式地反转拟同构得到。"
                 "与 $D^b(\\Coh(X))$ 的唯一差别是把 $\\Z$-分次换成 $\\Z_2$-分次，因此平移算子 $[1]$ 满足 $[2]=\\mathrm{id}$。"),
        "notation": "$D_{\\Z_2}(\\Coh(X))$；平移 $[1]$，$[2]=\\mathrm{id}$（2-周期性）。",
    },
    key_points=[
        "论文的推理是：$S^1\\times\\Sigma$ 上的 RW 模型经 KK 约化给出以 $X$ 为靶的二维 B-模型，而圆周方向带来的分次是 $\\Z_2$。",
        "『与通常 B-模型的唯一差别在于 $\\Z$-分次被 $\\Z_2$-分次取代』——这正是 2-周期性的来源。",
        "2-周期性使范畴成为 $\\Z_2$-分次的三角范畴：$[2]\\cong\\mathrm{id}$，于是只有奇偶两类对象。",
        "论文接着用它构造三维 TFT 的边界条件范畴：复 Lagrange 子流形 $Y\\subset X$ 给 $D_{\\Z_2}(\\Coh(Y))$。",
        "§4 的 $\\mathcal{F}(G,t,C)$ 在 $t=i$ 时是 $g_\\C[2]$ 上的 2-周期 RW 模型，其膜范畴是 $\\Z$-分次与 $\\Z_2$-分次 RW 的对照点。",
    ],
    formulas=[
        "$D_{\\Z_2}(\\Coh(X))=\\Coh(X)\\text{-复形的 }\\Z_2\\text{-分次版本}$",
        "$[2]\\;\\cong\\;\\mathrm{id}$（2-周期性）",
    ],
    pitfalls=[
        "2-周期不等于『把导出范畴模掉平移』这么简单：$[2]\\cong\\mathrm{id}$ 是一个同构数据，不是商构造。",
        "不要把它与 $\\Z_2$-等变导出范畴混淆：这里的 $\\Z_2$ 是分次群，不是群作用。",
        "论文用 $D_{\\Z_2}$ 下标而不是 $\\Z_2$-graded 的长写法，引用时保持原记号。",
    ],
    related=[
        "kap10/concept/coherent-sheaves-derived-category",
        "kap10/concept/rozansky-witten-model",
        "kap10/concept/complex-lagrangian-brane",
        "kap10/concept/monoidal-deformations-conjecture",
    ],
    source=src(12, "§3.1（2-周期版本）",
               "The category associated to a circle turns out to be [29, 30] a 2-periodic version of the derived category of coherent sheaves on X which we denote DZ2(Coh(X)).",
               "ch-04.tex", 27, 29, "圆周配给的范畴是 2-周期版本"),
    provenance="据底本 §3.1（印 12）改写；ggl20 的 two-periodic-derived-category 与本卡同题，本卡补入 $[2]\\cong\\mathrm{id}$ 的表述。",
))

CONCEPTS.append(dict(
    slug="complex-lagrangian-brane",
    track="§3.1",
    title="复 Lagrange 子流形作为边界条件",
    aliases=["复 Lagrange 子流形", "complex Lagrangian", "Lagrange 膜"],
    summary=("在 RW 模型中，最容易描述的边界条件是靶流形 $X$ 的复 Lagrange 子流形 $Y$：$Y$ 上的边界条件给出"
             "第一个简单情形，其膜范畴（单交点情形）由矩阵分解刻画。这是把『三维 TFT 的边界条件』"
             "具体化为几何对象的入口。"),
    question="RW 模型的边界条件在几何上对应什么？",
    definition={
        "text": ("设 $X$ 为复辛流形、$\\Omega$ 为全纯辛形式。子流形 $Y\\subset X$ 称为复 Lagrange 的，如果 $Y$ 是全纯的、"
                 "复维数为 $\\dim_\\C X/2$，且 $\\Omega|_Y=0$。在 RW 模型中，这样的 $Y$ 给出一族边界条件；"
                 "两个复 Lagrange 子流形 $Y_1,Y_2$ 的态射范畴只依赖它们的交点。"),
        "notation": "$Y\\subset X$：复 Lagrange 子流形；$\\Omega|_Y=0$；$\\dim_\\C Y=\\frac12\\dim_\\C X$。",
    },
    key_points=[
        "『它的最简单对象是 $X$ 的复 Lagrange 子流形』（§3.1 末段）：这是 RW 模型中边界条件的标准例子。",
        "两个复 Lagrange 子流形交于孤立点时，交点附近的局部形态由 Darboux 坐标给出，不受整体几何影响。",
        "单交点情形是最简单的情形：此时态射范畴由 $Y$ 上的矩阵分解刻画（§3.2）。",
        "论文用复 Lagrange 子流形来实现『靶就是边界条件』的思想，这与二维情形里『膜就是边界条件』完全平行。",
        "论文 §4.2 的 $t=i$ 情形把 $X$ 取成 $\\mathfrak{g}_\\C[2]$，其边界条件正是由 $G_\\C$ 的复 Lagrange 子流形给出的。",
    ],
    formulas=[
        "$\\Omega|_Y=0$，$\\dim_\\C Y=\\tfrac12\\dim_\\C X$",
        "$Y_1,Y_2\\ \\text{横截/孤立相交}\\;\\Rightarrow\\;\\mathrm{Hom}=\\bigoplus_{\\text{交点}}\\mathrm{Hom}_{\\text{单点}}$",
    ],
    pitfalls=[
        "复 Lagrange 子流形不是实 Lagrange 子流形：前者要求全纯且 $\\Omega|_Y=0$，后者是实辛流形里的 Lagrange 子流形。",
        "边界条件不只由子流形决定，还要指定附加数据（如丛/全纯结构），论文在具体模型里才说明。",
        "交点非横截时，态射范畴不等于简单的直和，需要看局部 Darboux 形式。",
    ],
    related=[
        "kap10/concept/matrix-factorization",
        "kap10/concept/rozansky-witten-model",
        "kap10/concept/two-periodic-derived-category",
        "kap10/deriv/lagrangian-intersection-to-matrix-factorization",
    ],
    source=src(12, "§3.1 末（RW 模型的边界条件）",
               "Its simplest objects are complex Lagrangian submanifolds of X.",
               "ch-04.tex", 33, 35, "边界条件 2-范畴的最简单对象"),
    provenance="据底本 §3.1 末（印 12–13）改写；ggl20 无单卡；本卡把『单交点』情形作为矩阵分解的接口。",
))

CONCEPTS.append(dict(
    slug="matrix-factorization",
    track="§3.1",
    title="矩阵分解与道格拉斯范畴",
    aliases=["matrix factorization", "矩阵分解", "D_12"],
    summary=("矩阵分解是 Kontsevich 为同调镜像对称引入的代数结构：对一个全纯函数 $w$，矩阵分解是"
             "一组微分形式 $D_1,D_2$ 满足 $D_{12}^2=(c_2-c_1)\\cdot\\mathrm{id}$。在 RW 模型的两个复 Lagrange"
             "子流形交于孤立点的情形，态射范畴正是 $Y$ 上矩阵分解构成的范畴，其微分由 $D_{12}$ 给出。"),
    question="矩阵分解为什么出现在 RW 模型的边界条件范畴里？",
    definition={
        "text": ("设 $Y$ 为复流形，$w:Y\\to\\C$ 为全纯函数。$w$ 的矩阵分解是 $Y$ 上凝聚层的分次对"
                 "$(D_1,D_2)$，满足 $D_{12}^2=(c_2-c_1)\\cdot\\mathrm{id}$，其中 $D_{12}=D_2-(-1)^{|\\phi|}\\phi D_1$ 是"
                 "复合微分。对给定的复 Lagrange 子流形对，交点的局部模型给出这样的 $w$，态射范畴即由此得到。"),
        "notation": "$w$：势函数（来自超势或 Darboux 坐标）；$D_{12}$：复合微分；$c_1,c_2$：常数（局部模型的数据）。",
    },
    key_points=[
        "矩阵分解的提出者与语境：『Kontsevich 在同调镜像对称的语境中引入』（§3.2 引 [21]）。",
        "在 RW 模型中，两个复 Lagrange 子流形交于孤立点时，每个交点给出一个局部模型，矩阵分解描述的就是这个局部范畴。",
        "关键恒等式 $D_{12}^2=(c_2-c_1)\\cdot\\mathrm{id}$ 是『平方为零（差一个常数）』的精确形式，它保证微分定义良好。",
        "矩阵分解的导出范畴与凝聚层的导出范畴是同一类技术的两个实现：前者给带势函数的几何，后者给无势函数的情形。",
        "单交点情形的态射范畴是论文 §3 唯一能显式写出的 2-范畴边界条件例子。",
    ],
    formulas=[
        "$D_{12}=D_2-(-1)^{|\\phi|}\\,\\phi\\,D_1$",
        "$D_{12}^2=(c_2-c_1)\\cdot\\mathrm{id}$",
    ],
    pitfalls=[
        "矩阵分解不是『把矩阵分解成两个矩阵』的线性代数操作：它是带势函数的几何对象，矩阵只是局部坐标下的表示。",
        "常数 $c_1,c_2$ 不能随手取零：它们来自 Darboux 坐标的局部模型，决定了这个范畴是 2-周期还是普通分次。",
        "$D_{12}$ 里的符号 $(-1)^{|\\phi|}$ 依赖分次，丢掉它会得到错误的平方。",
    ],
    related=[
        "kap10/concept/complex-lagrangian-brane",
        "kap10/concept/rozansky-witten-model",
        "kap10/concept/coherent-sheaves-derived-category",
        "kap10/deriv/lagrangian-intersection-to-matrix-factorization",
    ],
    source=src(13, "§3.1（交于孤立点的态射范畴）",
               "Kontsevich in connection with Homological Mirror Symmetry and is defined as follows.",
               "ch-04.tex", 37, 42, "矩阵分解与 $D_{12}$ 的引入"),
    provenance="据底本 §3.1（印 13）改写；ggl20 的 matrix-factorization-intersection 与本卡同题，本卡聚焦 $D_{12}$ 的符号细节。",
))

CONCEPTS.append(dict(
    slug="maurer-cartan-equation",
    track="§3.2",
    title="Maurer–Cartan 型方程 (3) 与形变参数 $\\beta$",
    aliases=["Maurer-Cartan 方程", "MC 方程", "β 形变"],
    summary=("凝聚层导出范畴的幺半形变由取值于 $\\bigoplus_{p\\ge2}\\Sym^p(TY)$ 的 $(0,1)$-形式 $\\beta$ 描述，"
             "它满足 Maurer–Cartan 型方程 $\\bar\\partial\\beta+\\frac12[\\beta,\\beta]=0$。括号是形式的楔积与 "
             "$\\Sym^\\bullet TY$ 截面上的 Lie 括号（即 $T^*_fY$ 上全纯函数的 Poisson 括号）的组合。"),
    question="这个形变参数 $\\beta$ 取值在哪？为什么它满足的是 Maurer–Cartan 方程而不是线性方程？",
    definition={
        "text": ("对复流形 $Y$，$T^*_fY$ 的复结构相对标准结构的偏离由 $Y$ 上取值于分次全纯丛"
                 "$\\bigoplus_{p\\ge2}\\Sym^p(TY)$ 的 $(0,1)$-形式 $\\beta$ 描述。它满足方程 "
                 "$\\bar\\partial\\beta+\\tfrac12[\\beta,\\beta]=0$；括号是形式的楔积与 $\\Sym^\\bullet TY$ 截面上的 Lie 括号的组合。"),
        "notation": "$\\beta\\in\\Omega^{0,1}(Y,\\bigoplus_{p\\ge2}\\Sym^pTY)$；$[\\cdot,\\cdot]$：楔积 $+$ Poisson 括号。",
    },
    key_points=[
        "参数的取值丛是 $\\bigoplus_{p\\ge2}\\Sym^p(TY)$（式 (2)）：从 $p=2$ 起，因为要求 $Y$ 的复结构不被形变。",
        "Lie 括号的来源：把 $\\Sym^\\bullet TY$ 的截面与 $T^*_fY$ 上『沿纤维为全纯函数的函数』等同起来，用后者的 Poisson 括号。",
        "论文特别指出 $[\\beta,\\beta']$ 关于 $\\beta,\\beta'$ 的交换是对称的（1-形式的楔积反对称 × Poisson 括号反对称），因此 $[\\beta,\\beta]$ 不必为零。",
        "方程 (3) 是『Maurer–Cartan 型』而不是严格 Maurer–Cartan：括号只在一阶意义下给出分次 Lie 代数结构。",
        "这个方程的解空间是论文猜想（§3.2）与 $A_\\infty$ 形变理论（式 (5)）的对照点。",
    ],
    formulas=[
        "$\\bigoplus_{p=2}^{\\infty}\\Sym^p(TY)$（式 (2)）",
        "$\\bar\\partial\\beta+\\tfrac12[\\beta,\\beta]=0$（式 (3)）",
        "$a:\\beta\\mapsto\\beta+\\bar\\partial a+[\\beta,a]$（式 (4)，规范变换）",
    ],
    pitfalls=[
        "$[\\beta,\\beta]$ 不为零并不矛盾：两个反对称运算的合成是对称的，所以这一项一般非零（论文原文如此强调）。",
        "$\\beta$ 不是取值于 $TY$ 的普通 $(0,1)$-形式：从 $p=2$ 起，$TY$ 方向的形变被排除在外（对应 $Y$ 复结构不变）。",
        "括号里的 Poisson 括号定义在 $T^*_fY$ 的全纯函数上，不是 $Y$ 上的 Poisson 结构。",
    ],
    related=[
        "kap10/concept/monoidal-deformations-conjecture",
        "kap10/concept/two-periodic-derived-category",
        "kap10/deriv/maurer-cartan-to-monoidal-deformation",
        "kap10/concept/coherent-sheaves-derived-category",
    ],
    source=src(14, "§3.2（形变参数与 MC 方程）",
               "satisfies a Maurer-Cartan-type equation",
               "ch-04.tex", 53, 55, "$\\beta$ 与 MC 型方程 (3)"),
    provenance="据底本 §3.2（印 14）改写；ggl20 的 monoidal-deformation-mc 覆盖相邻内容，本卡聚焦参数取值与括号。",
))


def emit_concept(d):
    out = {
        "id": "kap10/concept/%s" % d["slug"],
        "type": "concept",
        "track": d["track"],
        "title": d["title"],
        "aliases": d["aliases"],
        "summary": d["summary"],
        "question": d["question"],
        "definition": d["definition"],
        "key_points": d["key_points"],
        "formulas": d["formulas"],
        "pitfalls": d["pitfalls"],
        "related": d["related"],
        "sources": [d["source"]],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": d["provenance"],
    }
    path = os.path.join(CARDS, "concepts", "%s.json" % d["slug"])
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(out, ensure_ascii=False, indent=2))
        f.write("\n")


def main():
    os.makedirs(os.path.join(CARDS, "concepts"), exist_ok=True)
    for d in CONCEPTS:
        emit_concept(d)
    print("wrote %d concept cards" % len(CONCEPTS))


if __name__ == "__main__":
    main()
