#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 witten09 第二批 10 张资料卡（§4–§5.4）。"""
import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from cardlib import mk, src, dump  # noqa: E402

R = "witten09/concept/"
cards = []

cards.append(mk(
    "m5-reduction", "§4", "$M_5\\times S^1$ 约化与四维 $\\mathcal N=4$ 的来源",
    ["M5-brane compactification", "5d gauge theory from 6d", "compactification on a circle"],
    "六维理论放在 $M_5\\times S^1$ 上，沿圆约化得到五维 $G$ 规范理论，作用量 $\\propto 1/R$；再把五维理论沿另一个圆约化到四维，得到 $\\mathcal N=4$ 超杨–Mills，其复耦合 $\\tau=iR/S$ 或 $iS/R$。S-对偶于是等价于交换两个圆。",
    "为什么六维理论约化出的五维耦合是 $1/R$，四维的 S-对偶又为什么是交换两个圆？",
    r"""令 $M_6=M_5\times S^1$，度规取乘积 $g_6=g_5\oplus g_1$。把六维 $(0,2)$ 型 $G$ 理论沿圆约化，长距离下得到五维 $G$ 规范理论，其作用量为 $I_5=\frac{1}{8\pi R}\int_{M_5}\mathrm{Tr}\,F\wedge\star F$，即 $1/g_5^2\sim 1/R$。若五维流形再取 $M_4\times S^1$（半径 $S$），进一步约化到四维 $M_4$，得到 $\mathcal N=4$ 超杨–Mills，复耦合 $\tau=iS/R$（或按另一约定 $iR/S$）。S-对偶 $\tau\mapsto-1/\tau$ 正好对应把两个圆 $R\leftrightarrow S$ 交换。""",
    r"""$R$：$S^1$ 半径；$S$：第二圆的半径；$g_5$：五维耦合；$\tau=iS/R$：四维复耦合；$I_5$：五维作用量。""",
    [
        "六维 → 五维：$1/g_5^2\\sim 1/R$，半径越小耦合越强。",
        "五维 → 四维：$\\tau=iS/R$（或 $iR/S$），两个半径的比给出复耦合。",
        "S-对偶 $\\tau\\mapsto-1/\\tau$ = 交换 $R$ 与 $S$ = 交换两个紧化圆。",
        "这条链解释了为什么四维电磁对偶“来自”六维理论。",
    ],
    [
        r"$I_5=\frac{1}{8\pi R}\int_{M_5}\mathrm{Tr}\,F\wedge\star F,\qquad \frac{1}{g_5^2}\sim\frac{1}{R}$",
        r"$\tau=i\frac{S}{R}\ \text{或}\ i\frac{R}{S},\qquad \tau\longmapsto-\frac{1}{\tau}$",
    ],
    [
        "原文的 $\\tau$ 有两种约定（$iS/R$ 与 $iR/S$），读公式时要看上下文，不要混用。",
        "约化得到的是五维/四维规范理论，不是把六维理论“等同”于规范理论；只在长距离极限成立。",
    ],
    [R + "six-dimensional-theory", R + "electric-magnetic-duality", R + "conformal-blocks"],
    [src(10, "§4 约化（p.9）",
         "Let M6 = M5 × S1 be the product of a ﬁve-manifold M5 with a circle; we endow it with a product metric g6 = g5 ⊕g1.")],
    provenance="据 §4（p.9–11）重写；术语按工程 glossary.tsv（紧化、五维规范理论、复耦合）。",
))

cards.append(mk(
    "conformal-blocks", "§4.1", "共形块空间：六维理论的“配分函数”",
    ["space of conformal blocks", "conformal block", "partition vector"],
    "六维 $(0,2)$ 理论没有单一的配分函数：给定 $M_6$ 上的共形结构，得到的是共形块空间中的一个向量。空间的维数依赖 $M_6$ 的拓扑，粘合对应张量积与缩并；S-对偶交换两组循环，作用为 Fourier 变换。",
    "为什么六维理论的配分函数必须换成“共形块空间里的向量”，这个空间怎样随粘合变化？",
    r"""对六维 $(0,2)$ 型理论，固定 $M_6$ 上的共形结构后，理论给出的不是一个数，而是共形块空间 $\mathcal H(M_6)$ 中的一个向量；不同的“边界条件/插入”给出不同的向量。共形块空间对 $M_6$ 的粘合是乘性的：沿共同边界粘合两块时，对相应的态空间作张量积并缩并。S-对偶在 $M_6$ 上交换两组循环（A 环与 B 环），在共形块空间上实现为 Fourier 变换（4.11）–（4.12）。""",
    r"""$\mathcal H(M_6)$：共形块空间；$Z_a(\tau)$：第 $a$ 个共形块；$\tau$：$M_6$ 的模参数；$A,B$：两组循环。""",
    [
        "配分函数是向量：$Z\\in\\mathcal H(M_6)$，不是数。",
        "共形块空间随 $M_6$ 的共形结构变化；粘合给张量积/缩并。",
        "S-对偶交换 $A$ 环与 $B$ 环，在共形块上作用为 Fourier 变换。",
        "四维 $\\mathcal N=4$ 的配分函数可由六维共形块约化得到。",
    ],
    [
        r"$Z\in\mathcal H(M_6),\qquad \mathcal H(M_6)\ \text{依赖}\ M_6\ \text{的共形结构}$",
        r"$Z_b(-1/\tau)=C\sum_a e^{2\pi i\langle b,a\rangle}Z_a(\tau)$",
    ],
    [
        "共形块空间不是“所有配分函数的集合”这么简单：它是理论在线性意义上给出的向量空间，粘合规则是其中的结构。",
        "原文用 $Z_a$ 表示共形块，容易与普通配分函数 $Z$ 混淆，注意下标。",
    ],
    [R + "m5-reduction", R + "heisenberg-extension", R + "circle-fibration"],
    [src(12, "§4.1 共形块（p.11）",
         "Rather, it has a vector space of possible partition functions, known as the space of conformal blocks.")],
    provenance="据 §4.1（p.11–14）重写；术语按工程 glossary.tsv（共形块、粘合、Fourier 变换）。",
))

cards.append(mk(
    "heisenberg-extension", "§4.1", "Heisenberg 群扩张与共形块的自由度",
    ["Heisenberg group extension", "Heisenberg algebra", "central extension"],
    "六维理论的共形块空间上有一个 Heisenberg 群扩张 $1\\to U(1)\\to F\\to H^3(M_6,\\mathbb Z)\\to 0$ 作用；$H^3$ 的元素标记“插入一个二维曲面算子”，$U(1)$ 中心来自 Poincaré 对偶配对。物理态就是该 Heisenberg 群的表示。",
    "Heisenberg 扩张从哪里来，为什么 $H^3(M_6,\\mathbb Z)$ 标记曲面算子？",
    r"""在六维理论中，二维曲面算子由 $H^3(M_6,\mathbb Z)$ 中的类标记；Poincaré 对偶给出完美配对 $H^3(M_6,\mathbb Z)\times H^3(M_6,\mathbb Z)\to U(1)$，于是有 Heisenberg 群扩张 $1\to U(1)\to F\to H^3(M_6,\mathbb Z)\to 0$（4.9）。其 Lie 代数版本是 Heisenberg 代数（4.8）：$[J_a,J_b]=\omega(a,b)$，$\omega$ 为辛形式。共形块空间是 $F$ 的表示空间，物理态即其中的向量。$M_6$ 换成带边流形时，$H^3$ 相应换成相对上同调，得到（4.10）的版本。""",
    r"""$H^3(M_6,\mathbb Z)$：三阶整上同调；$F$：Heisenberg 群扩张；$\omega$：$H^3$ 上的辛配对；$J_a$：生成元。""",
    [
        "曲面算子由 $H^3(M_6,\\mathbb Z)$ 标记，$U(1)$ 中心来自 Poincar\\'e 配对。",
        "扩张 $1\\to U(1)\\to F\\to H^3\\to 0$（4.9）是共形块上的对称群。",
        "Lie 代数形式：$[J_a,J_b]=\\omega(a,b)$，$\\omega$ 为辛形式（4.8）。",
        "带边版本用相对上同调（4.10）。",
    ],
    [
        r"$1\to U(1)\to F\to H^3(M_6,\mathbb Z)\to 0$",
        r"$[J_a,J_b]=\omega(a,b),\qquad \omega:H^3\times H^3\to\mathbb R$",
    ],
    [
        "这是群扩张而不是普通直积：中心 $U(1)$ 与 $H^3$ 的截面有相位。",
        "不要把 $H^3(M_6,\\mathbb Z)$ 与 $H^3(M_6,\\mathbb R)$ 混用；整数类是拓扑荷。",
    ],
    [R + "conformal-blocks", R + "m5-reduction"],
    [src(13, "§4.1 Heisenberg 扩张（p.12）",
         "Poincar´e duality, we again have a perfect pairing H3(M6, Z)×H3(M6, Z) →U(1), leading to a Heisenberg group extension (4.9) 1 →U(1) →F →H3(M6, Z) →0.")],
    provenance="据 §4.1（p.12–13）重写；术语按工程 glossary.tsv（Heisenberg 代数、中心扩张、上同调）。",
))

cards.append(mk(
    "circle-fibration", "§5.1", "圆丛：从乘积到一般纤维化",
    ["circle fibration", "circle bundle", "twisted compactification"],
    "最基本的推广是不取乘积 $M_5\\times S^1$，而取以 $S^1$ 为纤维的圆丛 $S^1\\to M_6\\to M_5$。纤维化的扭化由第一 Chern 类（或等价的 $f\\in H^2(M_5)$）刻画，它给作用量增加一项 $\\Delta I=\\frac{i}{2\\pi}\\int f\\wedge\\mathrm{CS}(A)$。",
    "圆丛的扭化怎样进入六维理论的作用量，为什么它对应几何 Langlands 中的“参数”？",
    r"""把 $M_6$ 取成圆丛 $S^1\to M_6\xrightarrow{\pi}M_5$（5.1），其扭化由第一 Chern 类 $c_1\in H^2(M_5,\mathbb Z)$ 或曲率 $f$ 刻画。与乘积情形相比，六维理论的作用量多出一项拓扑/边界项 $\Delta I=\frac{i}{2\pi}\int_{M_6}f\wedge\mathrm{CS}(A)$（5.2），其中 $\mathrm{CS}(A)$ 是五维 Chern–Simons 三形式。这一项使约化后的四维理论带上“扭转参数”，正是几何 Langlands 中出现的参数。""",
    r"""$\pi:M_6\to M_5$：圆丛；$f\in\Omega^2(M_5)$：纤维化曲率；$c_1$：第一 Chern 类；$\mathrm{CS}(A)$：Chern–Simons 三形式。""",
    [
        "乘积是 $c_1=0$ 的特例；一般圆丛由 $c_1$（或 $f$）分类。",
        "扭化给作用量加 $\\Delta I=\\frac{i}{2\\pi}\\int f\\wedge\\mathrm{CS}(A)$（5.2）。",
        "约化后这一项变成四维理论的扭转参数，对应几何 Langlands 的参数。",
        "圆丛的观点是 §5 处理曲面情形的基本设定。",
    ],
    [
        r"$S^1\to M_6\xrightarrow{\pi}M_5,\qquad c_1\in H^2(M_5,\mathbb Z)$",
        r"$\Delta I=\frac{i}{2\pi}\int_{M_6}f\wedge\mathrm{CS}(A)$",
    ],
    [
        "圆丛不是“把圆逐点粘起来”的平凡构造：不同点的圆可以整体扭转。",
        "$\\Delta I$ 是拓扑项，不改变局部方程，但改变量子化/参数。",
    ],
    [R + "conformal-blocks", R + "allowing-singularities", R + "geometric-langlands-correspondence"],
    [src(15, "§5.1 圆丛（p.14）",
         "The simplest generalization8 of this is to consider not a product M5 × S1, but a ﬁbration over M5 with S1 ﬁbers:")],
    provenance="据 §5.1（p.14–15）重写；术语按工程 glossary.tsv（圆丛、Chern–Simons、扭转参数）。",
))

cards.append(mk(
    "allowing-singularities", "§5.2", "允许奇性：$U(1)$ 作用不自由时的商",
    ["allowing singularities", "non-free action", "quotient singularity"],
    "圆丛的 $U(1)$ 作用未必自由：可以有固定点，也可以有稳定子为有限子群的非自由轨道。商 $M_5=M_6/U(1)$ 因此可能有奇性。维滕的做法不是避开奇性，而是把它们纳入几何 Langlands 的框架：奇性对应分歧与带重数的点。",
    "非自由 $U(1)$ 作用会产生哪几类奇性，为什么必须允许它们？",
    r"""在圆丛 $S^1\to M_6\to M_5$ 中，$U(1)$ 的作用可能不自由：非自由轨道可出现在余维 2、4、6，既可以是整个群的固定点，也可以是稳定子为 $U(1)$ 的有限子群的非自由轨道（半自由轨道）。商空间 $M_5=M_6/U(1)$ 在这些轨迹的像上有奇性。原文 §5.2 明确允许这类奇性，因为几何 Langlands 的曲面情形本来就包含分歧点与带重数的点；把奇性纳入后，六维构造才能覆盖这些情形。""",
    r"""$U(1)$：圆丛的结构群；$W\subset M_5$：固定点集的像；$\mathbb Z_r\subset U(1)$：有限稳定子；$M_5=M_6/U(1)$：商空间。""",
    [
        "非自由轨道可出现在余维 2、4、6。",
        "两类：整群固定点，或稳定子为有限子群 $\\mathbb Z_r$ 的半自由轨道。",
        "商空间 $M_5$ 有奇性；原文选择允许而不是消解。",
        "奇性对应几何 Langlands 的分歧点/带重数点（§5.2.2、§5.5.4）。",
    ],
    [r"$M_5=M_6/U(1),\qquad \text{奇性}\ \leftrightarrow\ \text{非自由轨道}$"],
    [
        "“允许奇性”不是忽略奇性：量子理论在奇性附近仍有定义，但要用 WZW 项抵消反常（§5.2.1）。",
        "余维 2 与余维 4 的固定点集行为不同，不能一律处理。",
    ],
    [R + "circle-fibration", R + "fixed-point-set-w", R + "anomaly-cancellation"],
    [src(16, "§5.2 允许奇性（p.15）",
         "U(1) may have non-free orbits in codimension 2, 4, or 6, and these non-free orbits may be either ﬁxed points of the whole group, or semi-free orbits whose stabilizer is a ﬁnite subgroup of U(1).")],
    provenance="据 §5.2（p.15–16）重写；术语按工程 glossary.tsv（非自由作用、稳定子、商奇性）。",
))

cards.append(mk(
    "fixed-point-set-w", "§5.2.1", "固定点集 $W$ 与余维计数",
    ["fixed point set W", "codimension four", "C^2/U(1)"],
    "在余维 4 的固定点集上，法空间是 $\\mathbb C^2$，$U(1)$ 以 $(z_1,z_2)\\mapsto(e^{i\\theta}z_1,e^{i\\theta}z_2)$ 作用，商 $\\mathbb C^2/U(1)\\cong\\mathbb R^3$；固定点集 $W$ 在 $M_5$ 中是余维 3。链接球面上第一 Chern 类为 1，故 $df=2\\pi\\delta_W$。",
    "$W$ 的余维为什么是 3，$\\mathbb C^2/U(1)\\cong\\mathbb R^3$ 这个同构怎样用 Hopf 纤维化看出？",
    r"""考虑余维 4 的固定点集 $\widetilde W\subset M_6$，其法空间为 $\mathbb C^2$，$U(1)$ 作用为 $(z_1,z_2)\mapsto(e^{i\theta}z_1,e^{i\theta}z_2)$。商 $\mathbb C^2/U(1)$ 同构于 $\mathbb R^3$（5.3）：用 Hopf 纤维化 $S^3\to S^2$ 把 $S^3$ 上的 $U(1)$ 作用商掉，再加半径方向，即得 $\mathbb R^3$。因此 $W=\widetilde W/U(1)$ 在 $M_5$ 中是余维 $4-1=3$。链接球面 $S$ 上第一 Chern 类为 1，给出 $df=2\pi\delta_W$（5.4），即 $f$ 的曲率在 $W$ 上有 δ 型源。""",
    r"""$\widetilde W\subset M_6$：固定点集；$W\subset M_5$：其商；$\mathbb C^2/U(1)\cong\mathbb R^3$；$f$：圆丛曲率；$\delta_W$：$W$ 上的 δ 函数。""",
    [
        "余维 4 固定点：法空间 $\\mathbb C^2$，$U(1)$ 同权作用。",
        "$\\mathbb C^2/U(1)\\cong\\mathbb R^3$（5.3），用 Hopf 纤维化看。",
        "故 $W$ 在 $M_5$ 中余维 3，不是 4。",
        "链接球面 $c_1=1$，得 $df=2\\pi\\delta_W$（5.4）。",
    ],
    [
        r"$(z_1,z_2)\mapsto(e^{i\theta}z_1,e^{i\theta}z_2),\qquad \mathbb C^2/U(1)\cong\mathbb R^3$",
        r"$df=2\pi\,\delta_W$",
    ],
    [
        "余维 4 的固定点集商掉 $U(1)$ 后余维变 3；不要直接把余维照搬。",
        "同权作用 $(e^{i\\theta},e^{i\\theta})$ 与反权作用 $(e^{i\\theta},e^{-i\\theta})$ 给出不同商，原文此处用同权。",
    ],
    [R + "allowing-singularities", R + "anomaly-cancellation", R + "concrete-argument"],
    [src(17, "§5.2.1 W 的角色（p.16）",
         "In light of this information, let us consider now the (0, 2) theory of type G formulated on M6, and its reduction to an eﬀective description on M5.")],
    provenance="据 §5.2.1（p.16–17）重写；术语按工程 glossary.tsv（固定点集、法空间、Hopf 纤维化）。",
))

cards.append(mk(
    "anomaly-cancellation", "§5.2.1", "规范反常与 $W$ 上的 WZW 项",
    ["anomaly cancellation", "anomaly two-form", "level one WZW"],
    "把 $W$ 挖去后，作用量改变 $\\Delta I$ 在规范变换下不正定：$\\mathrm{CS}(A)\\to\\mathrm{CS}(A)+dX_2$，故 $\\Delta I\\to\\Delta I-i\\int_W X_2$，$X_2=\\frac{1}{4\\pi}\\mathrm{Tr}\\,\\epsilon\\,dA$ 是反常二形式。这个反常由 $W$ 上级 1 的全纯 WZW 模型抵消，于是 $\\exp(-\\Delta I)$ 是行列式线丛的截面。",
    "反常二形式从哪里来，为什么必须在 $W$ 上放一个级 1 的 WZW 模型？",
    r"""在无穷小 $G$ 规范变换 $A\to A-d_A\epsilon$ 下，Chern–Simons 三形式变换为 $\mathrm{CS}(A)\to\mathrm{CS}(A)+dX_2$，其中 $X_2=\frac{1}{4\pi}\mathrm{Tr}\,\epsilon\,dA$ 是物理学家所称的反常二形式。因此 $W$ 上的作用量改变量 $\Delta I$ 不是规范不变的，而是 $\Delta I\to\Delta I-i\int_W X_2$；等价地，$\exp(-\Delta I)$ 不是函数而是 $A/G$ 上行列式线丛 $L$ 的截面。要使量子理论一致，$W$ 上必须放一个级 1 的全纯 WZW 模型，其自身的反常正好抵消这一项。""",
    r"""$A$：规范场；$\epsilon$：无穷小规范参数；$X_2$：反常二形式；$W$：固定点集；$L$：行列式线丛。""",
    [
        "$\\mathrm{CS}(A)\\to\\mathrm{CS}(A)+dX_2$，$X_2=\\frac{1}{4\\pi}\\mathrm{Tr}\\,\\epsilon dA$。",
        "$\\Delta I\\to\\Delta I-i\\int_W X_2$：不是规范不变量。",
        "$\\exp(-\\Delta I)$ 是行列式线丛 $L$ 的截面，不是普通函数。",
        "$W$ 上级 1 全纯 WZW 的反常抵消它，理论才自洽。",
    ],
    [
        r"$X_2=\frac{1}{4\pi}\mathrm{Tr}\,\epsilon\,dA,\qquad \Delta I\to\Delta I-i\int_W X_2$",
        r"$\exp(-\Delta I)\in\Gamma(L),\qquad L\to A/G$",
    ],
    [
        "反常不是“计算错误”，而是量子理论一致性的障碍；抵消它需要额外的二维自由度。",
        "WZW 的级必须是 1；级数由链接球面的第一 Chern 类决定。",
    ],
    [R + "fixed-point-set-w", R + "concrete-argument", R + "allowing-singularities"],
    [src(17, "§5.2.1 反常（p.16）",
         "On the other hand, under an inﬁnitesimal G gauge transformation A →A −dAǫ, the Chern- Simons three-form CS(A) transforms by CS(A) →CS(A) + dX2, where X2 is known to physicists as the anomaly two-form (explicitly, X2 = (1/4π) Tr ǫdA).")],
    provenance="据 §5.2.1（p.16–17）重写；术语按工程 glossary.tsv（反常、Chern–Simons、WZW 模型）。",
))

cards.append(mk(
    "concrete-argument", "§5.2.2", "具体论证：M 理论、D4 膜与级 1 流代数",
    ["M-theory argument", "D4-brane", "U(n) current algebra"],
    "把六维理论实现为 M 理论在 $\\mathbb R^7\\times\\mathrm{TN}$ 上、$n$ 个 M5 膜在 $\\mathbb R^2\\times\\mathrm{TN}$ 上；沿 TN 的圆约化得 IIA 理论带 $n$ 个 D4 膜，D4 与 D6 的交点给出 $W=\\mathbb R^2\\times\\{0\\}$，其上出现级 1 的 $U(n)$ 流代数。",
    "M 理论的哪条链给出 $W$ 上的级 1 流代数，$D_n$ 型又怎样处理？",
    r"""取 M 理论在 $\mathbb R^7\times\mathrm{TN}$ 上（TN 为 Taub-NUT 空间，拓扑上是 $\mathbb R^4$），$n$ 个 M5 膜在 $\mathbb R^2\times\mathrm{TN}$ 上。沿 TN 的 $U(1)$ 等距约化，得到 IIA 理论在 $Q_7\times\mathbb R^3$ 上带一个 D6 膜；$n$ 个 M5 膜约化为 $n$ 个 D4 膜，位于 $\mathbb R^2\times\mathbb R^3$。D4 与 D6 的交点即 $W=\mathbb R^2\times\{0\}$，其上出现级 1 的 $U(n)$ 流代数，正是 §5.2.1 所需的 WZW 模型。$D_n$ 型用 $\mathbb R^5/\mathbb Z_2\times\mathbb R^2$ 代替 $\mathbb R^7$ 即可。""",
    r"""$\mathrm{TN}$：Taub-NUT 空间；$Q_7$：七维流形；D4/D6：IIA 膜；$W=\mathbb R^2\times\{0\}$：交点；$U(n)$ 流代数。""",
    [
        "M 理论在 $\\mathbb R^7\\times\\mathrm{TN}$ 上，$n$ 个 M5 在 $\\mathbb R^2\\times\\mathrm{TN}$。",
        "沿 TN 圆约化：IIA + 一个 D6 + $n$ 个 D4。",
        "D4∩D6 $=W$，其上出现级 1 $U(n)$ 流代数。",
        "$D_n$ 型把 $\\mathbb R^7$ 换成 $\\mathbb R^5/\\mathbb Z_2\\times\\mathbb R^2$。",
    ],
    [r"$n\,\mathrm{M5}\ \text{on}\ \mathbb R^2\times\mathrm{TN}\ \longrightarrow\ n\,\mathrm{D4}\ \text{on}\ \mathbb R^2\times\mathbb R^3$"],
    [
        "这是“具体论证”，不是严格构造：它说明 §5.2.1 的 WZW 项在弦论里确实出现。",
        "TN 的圆约化方向与 M5 的走向要分清，否则会数错膜的交点维数。",
    ],
    [R + "fixed-point-set-w", R + "anomaly-cancellation", R + "taub-nut"],
    [src(18, "§5.2.2 具体论证（p.17）",
         "We consider M-theory on R7 × TN, where TN is the Taub-NUT space, a certain hyper-Kahler four-manifold that topologically is R4.")],
    provenance="据 §5.2.2（p.17–18）重写；术语按工程 glossary.tsv（M 理论、D 膜、流代数）。",
))

cards.append(mk(
    "hyperkahler-compactification", "§5.3", "超凯勒紧化 $M_6=\\mathbb R\\times S^1\\times X$",
    ["hyper-Kahler compactification", "M6 = R x S1 x X", "elliptic genus"],
    "取 $M_6=\\mathbb R\\times S^1\\times X$，$X$ 为超凯勒四流形；因 $\\mathbb R\\times S^1$ 平坦、$X$ 超凯勒，$M_6$ 有协变常旋量，保留超对称。约化到三维（或二维）后，BPS 态由 $H-P$ 的零模刻画，其计数由椭圆亏格 $F(q)=\\mathrm{Tr}_V(-1)^F q^P$ 给出。",
    "为什么这个紧化保留超对称，BPS 态与椭圆亏格又怎样联系？",
    r"""取 $M_6=\mathbb R\times S^1\times X$，度规为乘积，$X$ 是超凯勒四流形。$\mathbb R\times S^1$ 平坦、$X$ 超凯勒，故 $M_6$ 存在协变常旋量场，保留部分超对称。约化后三维理论有超荷 $Q_\alpha$ 满足 $\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(H-P)$（5.6），其中 $H$ 为能量、$P$ 为沿 $S^1$ 的动量。被 $H-P$ 湮灭的态称为 BPS 态；令 $V$ 为 BPS 态空间，则 $(-1)^F$ 与 $q^P$ 在其上良好定义，椭圆亏格 $F(q)=\mathrm{Tr}_V(-1)^F q^P$ 是形变不变量。""",
    r"""$X$：超凯勒四流形；$H$：能量；$P$：沿 $S^1$ 的动量；$V$：BPS 态空间；$F(q)$：椭圆亏格。""",
    [
        "乘积 $\\mathbb R\\times S^1\\times X$ + 超凯勒 $X$ ⇒ 协变常旋量 ⇒ 保留超对称。",
        "超荷代数 $\\{Q_\\alpha,Q_\\beta\\}=2\\delta_{\\alpha\\beta}(H-P)$（5.6）。",
        "BPS 态 = $H-P$ 的零模；$P$ 在 BPS 态上取整。",
        "椭圆亏格 $F(q)=\\mathrm{Tr}_V(-1)^F q^P$ 是形变不变量。",
    ],
    [
        r"$M_6=\mathbb R\times S^1\times X,\qquad X\ \text{hyper-Kähler}$",
        r"$\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(H-P),\qquad F(q)=\mathrm{Tr}_V(-1)^F q^P$",
    ],
    [
        "超凯勒是 $X$ 的条件（三个复结构），不是 $M_6$ 整体的条件。",
        "$P$ 是沿 $S^1$ 的动量，不是空间动量；别与三维动量混淆。",
    ],
    [R + "bps-states", R + "two-ways-bps", R + "taub-nut"],
    [src(19, "§5.3 超凯勒紧化（p.18）",
         "Because R × S1 is ﬂat and X is hyper-Kahler, so that M6 = R × S1 × X admits covariantly constant spinor ﬁelds, there are also unbroken supersymmetries.")],
    provenance="据 §5.3（p.18–20）重写；术语按工程 glossary.tsv（超凯勒、BPS 态、椭圆亏格）。",
))

cards.append(mk(
    "bps-states", "§5.3", "BPS 态与椭圆亏格",
    ["BPS states", "elliptic genus", "H minus P"],
    "BPS 态是被 $H-P$ 湮灭的态；它们在一族形变下不变，因此可用椭圆亏格 $F(q)=\\mathrm{Tr}_V(-1)^F q^P$ 计数。$F(q)$ 只依赖 $q=e^{-2\\pi R/S}$（或 $R/S$ 比），是几何 Langlands 两侧比较的桥梁。",
    "为什么 BPS 态在形变下稳定，椭圆亏格为什么只依赖 $R/S$？",
    r"""在 $M_6=\mathbb R\times S^1\times X$ 的约化里，超荷满足 $\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(H-P)$；被 $H-P$ 湮灭的态即 BPS 态，它们在保持超对称的形变下不能衰变（能量下界被 $|P|$ 饱和）。设 $V$ 为 BPS 态空间，Fermi 数 $(-1)^F$ 与动量 $P$ 都对易，故可定义椭圆亏格 $F(q)=\mathrm{Tr}_V(-1)^F q^P$。由于四维共形不变性只依赖 $R/S$ 的比（$S$ 为另一圆半径），$F(q)$ 只依赖这一比。""",
    r"""$V$：BPS 态空间；$F$：Fermi 数；$P$：沿 $S^1$ 的动量；$q=e^{-2\\pi R/S}$；$F(q)$：椭圆亏格。""",
    [
        "BPS 条件：$H-P=0$，即能量等于动量（沿紧化圆）。",
        "BPS 态在保超对称形变下稳定，故可计数。",
        "$F(q)=\\mathrm{Tr}_V(-1)^F q^P$ 是形变不变量。",
        "共形不变性使 $F$ 只依赖 $R/S$，这是两侧比较的关键。",
    ],
    [
        r"$H-P=0\ \text{on}\ V,\qquad F(q)=\mathrm{Tr}_V(-1)^F q^P$",
        r"$q=e^{-2\pi R/S}$",
    ],
    [
        "BPS 态不是“最低能量态”的全体：还要求能量恰好等于中心荷/动量。",
        "$(-1)^F$ 使 $F(q)$ 可能为负/零，不能当普通配分函数解释。",
    ],
    [R + "hyperkahler-compactification", R + "two-ways-bps", R + "description-i"],
    [src(19, "§5.3 BPS 态（p.18）",
         "States that are annihilated by H −P are known as BPS states and play a special role in the quantum theory [31].")],
    provenance="据 §5.3（p.18–19）重写；术语按工程 glossary.tsv（BPS 态、椭圆亏格、Fermi 数）。",
))

dump(cards)
