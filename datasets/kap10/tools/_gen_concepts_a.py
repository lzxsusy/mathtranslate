# -*- coding: utf-8 -*-
"""生成 kap10 概念卡（第 1 批：c01–c09）。"""
import io
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # datasets/kap10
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
    slug="atiyah-axioms",
    track="§1",
    title="Atiyah 公理与 n 维 TFT 的函子式定义",
    aliases=["Atiyah 公理", "Atiyah axioms", "配边范畴", "Bord_n"],
    summary=("Atiyah 公理把 n 维拓扑场论定义为一个从 n 维配边范畴到复向量空间范畴的对称幺半函子："
             "n 维闭流形（作为空集到自身的配边）得一个复数，n−1 维闭流形得一个向量空间，n 维配边得一个线性映射，"
             "粘合对应复合。论文以这条底线为出发点，指出公理本身对『更低的闭流形该配什么』并未作答，"
             "而扩展 TFT 正是补上这一层层答案的方案。"),
    question="Atiyah 公理到底给哪些闭流形配了东西？它没有回答什么？",
    definition={
        "text": ("按 Atiyah 公理，n 维 TFT 是把 n 维配边范畴对称幺半地映入复向量空间范畴的函子 $F$："
                 "对象（n−1 维闭定向流形）配复向量空间，态射（n 维配边）配线性映射，"
                 "闭 n 维流形（空流形到自身的配边）配一个复数；函子性保证粘合对应复合，"
                 "对称幺半性保证不交并对应对称张量积。"),
        "notation": ("$\\mathrm{Bord}_n$：n 维配边范畴（对象为 n−1 维闭定向流形，态射为 n 维配边）；"
                     "$\\mathrm{Vect}$：有限维复向量空间范畴；$F:\\mathrm{Bord}_n\\to\\mathrm{Vect}$。"),
    },
    key_points=[
        "公理只保证两件事：n 维闭流形配数、n−1 维闭流形配向量空间。更低的闭流形不在函子的定义域里。",
        "配边范畴的对象本身就是低维流形，所以『n 维 TFT 给低维闭流形配什么』在公理框架内是合法的问题，只是没有答案。",
        "论文把它写成『自然要问』，并把答案指向高阶范畴：n 维 TFT 应该还给 n−2 维闭流形配范畴，依此类推（§1）。",
        "对 $n>2$，$n$-范畴尚无普遍接受的定义，这是把扩展 TFT 严格化的主要技术障碍（原注 3）。",
        "论文不追求公理化的严格，而是用物理直觉说明每一层该配什么，这正是它作为综述的价值所在。",
    ],
    formulas=[
        "$F:\\mathrm{Bord}_n\\longrightarrow\\mathrm{Vect}$",
        "$F(\\emptyset\\to M^n\\to\\emptyset)\\in\\C$，$F(\\Sigma^{n-1})\\in\\mathrm{Vect}$",
        "$F(M_1\\sqcup M_2)=F(M_1)\\otimes F(M_2)$（对称幺半性）",
    ],
    pitfalls=[
        "不要把 Atiyah 公理当成已经包含扩展结构：扩展 TFT 是在公理之外额外要求给低维流形配对象。",
        "配边范畴必须带定向（以及论文 §2 逐步加上的边界条件、标号），否则粘合公理无从陈述。",
        "n−1 维流形配的是向量空间，不是希尔伯特空间：公理层面不需要内积，把态空间叫『希尔伯特空间』是物理语言。",
    ],
    related=[
        "kap10/concept/extended-tft",
        "kap10/concept/two-category-of-boundary-conditions",
        "kap10/concept/brane-category-2d",
        "kap10/concept/infinity-n-category",
    ],
    source=src(2, "§1 引言（TFT 公理）",
               "It is natural to ask if an n-dimensional TFT assigns anything to closed oriented manifolds of lower dimensions.",
               "ch-01.tex", 21, 23, "自然要问低维闭流形配什么"),
    provenance="据底本 §1（印 2）改写；ggl20 无对应单卡；与 §2.2 的扩展公理互补。",
))

CONCEPTS.append(dict(
    slug="extended-tft",
    track="§2.2",
    title="扩展拓扑场论（extended TFT）",
    aliases=["extended TFT", "扩展 TFT", "装饰流形", "decoration"],
    summary=("扩展 TFT 是把 TFT 的公理沿维度逐层补全的系统：不仅给 n 维流形配数、给 n−1 维配向量空间，"
             "还给带边界的流形配范畴、给带角的流形配高阶范畴。论文用『装饰流形』统一表述：边界的连通分支"
             "被某个范畴的对象（膜、边界条件）标号，扩展 TFT 给装饰好的流形配该维度的对象。"),
    question="『扩展』到底扩展了什么？为什么必须给带边界的流形配东西？",
    definition={
        "text": ("设在 $n$ 维 TFT 中边界的连通分支被某个范畴的对象标号（称为对流行的一个装饰）。"
                 "扩展 TFT 给装饰好的 $k$ 维流形配对应的 $k$-范畴中的对象：装饰 2 维流形配复数，"
                 "装饰 1 维流形配向量空间，装饰 0 维流形（点）配范畴。三维情形下装饰 1 维流形只有区间，"
                 "其装饰是有序对 $(A,B)$，配的向量空间就是变界点算子空间 $V_{AB}$。"),
        "notation": ("$\\mathrm{Bord}_n^{\\mathrm{ext}}$ 或带装饰的配边范畴；装饰 $=$ 给每个边界连通分支指定一个对象；"
                     "$V_{AB}$：$A,B$ 之间的变界局域算子空间。"),
    },
    key_points=[
        "『扩展』有两个等价的说法：一是要求 TFT 给更低维闭流形配范畴（代数说法），二是要求它给带边界/角的流形配对象（几何说法）。论文用后者。",
        "三维扩展 TFT 的分层：点 $\\mapsto$ $\\C$-线性 2-范畴；闭定向 1 维流形 $\\mapsto$ $\\C$-线性范畴；装饰 2 维流形 $\\mapsto$ 复数；装饰区间 $\\mapsto$ 向量空间。",
        "论文强调这个规则与原来的 Atiyah 公理相容：把边界取空，就退回『闭流形配数』。",
        "『给点配 2-范畴』不是额外假设，而是三维 TFT 的边界条件（2-范畴的对象）与变界线算子（1-态射）结构逼出来的。",
        "二维 TFT 的半平面图像（图 1、图 2）正是把『装饰』画出来的最小例子。",
    ],
    formulas=[
        "$\\text{点}\\mapsto\\C\\text{-线性 }2\\text{-范畴}$，$S^1\\mapsto\\C\\text{-线性范畴}$",
        "$\\text{装饰区间}(A,B)\\mapsto V_{AB}$，$\\text{装饰 }2\\text{ 维流形}\\mapsto\\C$",
    ],
    pitfalls=[
        "不要把『扩展 TFT』当成某个具体模型（如 Chern–Simons 或 Rozansky–Witten）：它是一套组织数据的公理，具体模型只是实现。",
        "『装饰』不是额外的物理输入：在物理里它就是边界条件的选取，数学上才是标号。",
        "并不是每个 $n$ 维 TFT 都能扩展：论文 §5 明确指出 $n$-范畴的定义问题使『扩展』在 $n>2$ 时缺少严格基础。",
    ],
    related=[
        "kap10/concept/atiyah-axioms",
        "kap10/concept/brane-category-2d",
        "kap10/concept/two-category-of-boundary-conditions",
        "kap10/concept/defect",
        "kap10/concept/monoidal-k-category",
    ],
    source=src(5, "§2.2 三维中的扩展 TFT（装饰流形）",
               "Three-dimensional TFT is supposed to assigns a C-linear category to a closed oriented 1-manifold and a C-linear 2-category to a point.",
               "ch-02.tex", 82, 84, "自对偶性与装饰流形"),
    provenance="据底本 §2.2（印 5–6）改写；ggl20 的 extended-tft-hierarchy 与本卡同题，本卡按 v1.0 重写并补装饰语言。",
))

CONCEPTS.append(dict(
    slug="geometric-langlands-program",
    track="§1",
    title="几何 Langlands 纲领",
    aliases=["geometric Langlands", "几何 Langlands 对偶", "GLC"],
    summary=("几何 Langlands 纲领是论文两个应用之一。它最初是函数域 Langlands 纲领的几何化，在本文的框架里"
             "表现为四维拓扑规范理论扭化到 $t=i$ 时，$C$ 上 Kaluza–Klein 约化所得二维 TFT 的膜范畴与"
             "Langlands 对偶群 $^LG$ 一侧的等价，是一个范畴层面的对偶。"),
    question="几何 Langlands 对偶在扩展 TFT 的语言里长什么样？",
    definition={
        "text": ("对紧黎曼面 $C$ 与约化群 $G$，几何 Langlands 对偶断言两个几何对象上的范畴等价："
                 "一侧是 $^LG$ 的全纯丛模叠上的 $D$-模导出范畴，另一侧是 $G$ 的平坦联络模空间的"
                 "$\\mathrm{Fukaya}$–$\\mathrm{Floer}$ 范畴。论文把它实现为四维拓扑规范理论在 $C$ 上"
                 "约化所得二维 TFT 的膜范畴在 $t=i$ 与 $t=1$ 处的等价。"),
        "notation": "$G$：规范群；$^LG$：Langlands 对偶群；$\\mathcal{M}_{\\mathrm{flat}}(G_\\C,C)$：平坦 $G_\\C$-联络模空间；$t\\in\\CP^1$：扭化参数。",
    },
    key_points=[
        "论文在摘要里把它与『凝聚层导出范畴的幺半形变分类』并列为扩展 TFT 的两个应用。",
        "几何 Langlands 对偶在本文中不是被证明的定理，而是 Montonen–Olive 对偶在特定扭化参数下的推论（§4.2）。",
        "对偶的两侧分别落在 $t=i$（B-模型）与 $t=1$（A-模型），这正是论文 §4.2 反复使用的对应。",
        "论文指出对偶的通常陈述（$D$-模 vs Fukaya–Floer）与四维 TFT 给出的陈述『略有不同』，差别在于用不用 $D$-模。",
        "$\\mathrm{SY02\\text{-}57}$ 讨论的是同一个对偶在 $t=i$ 附近的量子形变，本报告给出的是它的范畴骨架。",
    ],
    formulas=[
        "$\\mathcal{F}(G,i,C)\\;\\simeq\\;\\mathcal{F}({}^LG,1,C)$",
        "$D^b(\\text{$D$-模模叠})\\;\\simeq\\;\\mathrm{Fukaya\\text{-}Floer}\\big(\\mathcal{M}^{\\mathrm{symp}}_{\\mathrm{flat}}({}^LG_\\C,C)\\big)$",
    ],
    pitfalls=[
        "不要把几何 Langlands 对偶与数域 Langlands 纲领混为一谈：前者是函数域版本的几何化，对象是模叠上的范畴。",
        "对偶不是『$G$ 换成 $^LG$』这么简单：扭化参数 $t$ 同时被换掉（$i\\leftrightarrow 1$）。",
        "论文承认这一层面的陈述尚未被证明，它是由 Montonen–Olive 猜想蕴含的。",
    ],
    related=[
        "kap10/concept/montonen-olive-duality",
        "kap10/concept/mo-implies-geometric-langlands",
        "kap10/concept/geometric-langlands-twist-family",
        "kap10/concept/fukaya-floer-category",
        "kap10/concept/three-categories-gl",
    ],
    source=src(1, "§1 引言（两个应用）",
               "One is related to the problem of classifying monoidal deformations of the derived category of coherent sheaves, and the other one is geometric Langlands duality.",
               "ch-01.tex", 6, 8, "两个应用"),
    provenance="据底本 §1（印 1）与 §4.2（印 17）改写；ggl20 的 glc-from-extended-tft 与本卡同题，本卡补入 $t=i$ 的定位。",
))

CONCEPTS.append(dict(
    slug="brane-category-2d",
    track="§2.1",
    title="二维 TFT 的膜范畴",
    aliases=["膜范畴", "brane category", "边界条件范畴"],
    summary=("二维 TFT 的边界条件（论文沿用弦论术语称为『膜』）构成一个 $\\C$-线性范畴：对象是边界条件，"
             "态射是变界局域算子。这个范畴正是二维 TFT 给一个点所配的范畴，也是扩展 TFT 分层里最底层、"
             "唯一被完全理解的例子。"),
    question="为什么二维 TFT 的边界条件会构成范畴，而不是一个集合？",
    definition={
        "text": ("给定二维 TFT 与它的一条边界，边界条件（膜）作为对象；两条边界条件 $A,B$ 之间的变界局域算子"
                 "作为从 $A$ 到 $B$ 的态射。态射的复合由算子在边界上的融合给出，恒等态射是平凡的变界算子。"
                 "由此得到一个 $\\C$-线性范畴，论文把它记作配给点的范畴。"),
        "notation": "$\\mathcal{B}$：膜范畴；对象 $A,B,\\dots$ 为边界条件；$\\mathrm{Hom}(A,B)=V_{AB}$。",
    },
    key_points=[
        "『边界条件构成范畴』这一观察归功于 M. Douglas [7]，论文把它当作二维情形的基本事实使用。",
        "范畴是 $\\C$-线性的：态射空间 $V_{AB}$ 是复向量空间，融合是双线性的。",
        "二维 TFT 给点配的正是这个范畴，这与三维 TFT 给点配 2-范畴形成逐维上升的阶梯。",
        "膜范畴里的『对象』是整体数据（整条边界条件），不是边界上的局域场；局域场只用来描述态射。",
        "论文用它作为扩展 TFT 的『唯一被完全理解的例子』，并据此类比出三维的 2-范畴。",
    ],
    formulas=["$\\mathrm{Ob}(\\mathcal{B})=\\{\\text{边界条件}\\}$，$\\mathrm{Hom}(A,B)=V_{AB}$"],
    pitfalls=[
        "边界条件不是『边界上给场设定的值』：它可能包含非局域约束（图 2 的讨论），所以不能当成 Dirichlet 条件的同义词。",
        "膜范畴的态射是变界局域算子，不是边界上的所有算子；只保括那些真正改变边界条件的插入。",
        "论文在 §2.1 只讨论有非空边界的紧定向 2 维流形，闭流形的情形要另外用配分函数处理。",
    ],
    related=[
        "kap10/concept/boundary-changing-point-operator",
        "kap10/concept/fusion-product",
        "kap10/concept/two-category-of-boundary-conditions",
        "kap10/deriv/half-plane-to-brane-category",
    ],
    source=src(3, "§2.1 二维中的扩展 TFT（边界条件构成范畴）",
               "Boundary conditions in a 2d TFT (also known as branes) form a C-linear category.",
               "ch-02.tex", 8, 8, "边界条件构成 C-线性范畴"),
    provenance="据底本 §2.1（印 3）改写；ggl20 的 brane-category-in-2d 与本卡同题，本卡补入与三维阶梯的对照。",
))

CONCEPTS.append(dict(
    slug="boundary-changing-point-operator",
    track="§2.1",
    title="变界点算子与向量空间 $V_{AB}$",
    aliases=["变界点算子", "boundary-changing point operator", "O_AB", "V_AB"],
    summary=("变界点算子是在半平面边界上把边界条件从 $A$ 换成 $B$ 的那种局域插入。半平面被一条半直线分成两段，"
             "分别施加边界条件 $A$ 与 $B$，在分界点处需要额外数据才能唯一确定泛函积分，这些数据就定义一个"
             "变界点算子 $\\mathcal{O}_{AB}$。所有这样的算子构成向量空间 $V_{AB}$，它是膜范畴的态射空间。"),
    question="$V_{AB}$ 为什么是向量空间？它的元素在几何上对应什么？",
    definition={
        "text": ("取半平面 $\\Sigma=\\{(x,y)\\in\\R^2\\mid x\\ge 0\\}$，在半直线 $\\{(0,y)\\mid y<0\\}$ 上施加边界条件 $A$、"
                 "在 $\\{(0,y)\\mid y>0\\}$ 上施加 $B$。在分界点 $(0,0)$ 处，泛函积分需要额外数据才能唯一确定，"
                 "这些数据定义一个从 $A$ 到 $B$ 的变界点算子 $\\mathcal{O}_{AB}\\in V_{AB}$。"),
        "notation": "$\\mathcal{O}_{AB}$：$A$ 到 $B$ 的变界点算子；$V_{AB}$：全部这类算子构成的复向量空间；定向重要：$V_{AB}\\ne V_{BA}$。",
    },
    key_points=[
        "变界点算子的集合有（分次的）向量空间结构，这是『基本的物理原理』：量子理论的初态构成（希尔伯特）空间。",
        "证明方式是挖去小半圆盘把点算子换成半圆上的边界条件，再把半平面重新解释为『时间 $\\times$ 空间』，于是点算子成为初始条件（图 2）。",
        "由此得到的向量空间正是半平面的态空间，这就是二维情形下的态—算子对应。",
        "定向起作用：$V_{AB}$ 与 $V_{BA}$ 是互为对偶的不同空间（原注 4）。",
        "$V_{AB}$ 是膜范畴的态射空间，它的复合就是融合积，从而把范畴结构完全确定下来。",
    ],
    formulas=[
        "$\\mathcal{O}_{AB}\\in V_{AB}=\\mathrm{Hom}_{\\mathcal{B}}(A,B)$",
        "$\\text{半平面}+A,B\\ \\Longrightarrow\\ \\text{态空间}=\\text{初态空间}$",
    ],
    pitfalls=[
        "分界点处的数据不是任意的：它必须使泛函积分良定义，这正是原注 4 强调定向的原因。",
        "把点算子换成半圆上的边界条件之后，新边界条件一般是**非局域**的（涉及场的 Fourier 分量约束），不能当成普通局域条件。",
        "论文只说明 $V_{AB}$ 是向量空间，没有断言它在一般情况下有限维。",
    ],
    related=[
        "kap10/concept/brane-category-2d",
        "kap10/concept/fusion-product",
        "kap10/deriv/half-plane-to-brane-category",
        "kap10/concept/two-category-of-boundary-conditions",
    ],
    source=src(4, "§2.1（变界点算子与 $V_{AB}$）",
               "Note that orientation is important here, so VAB is not the same as VBA.",
               "ch-02.tex", 26, 27, "点算子的向量空间结构（原注 4 的定向说明）"),
    provenance="据底本 §2.1（印 3–4）改写；ggl20 无单卡；本卡把原注 4 的定向要点单列。",
))

CONCEPTS.append(dict(
    slug="fusion-product",
    track="§2.1",
    title="融合积（fusion product）",
    aliases=["fusion product", "融合", "fusion"],
    summary=("融合积是把两个相邻的变界算子『挤到一起』得到一个新算子的运算。在半平面边界被分成三段"
             "$A,B,C$ 时，两个变界点算子 $\\mathcal{O}_{AB}$ 与 $\\mathcal{O}_{BC}$ 在中间那段长度 $a\\to0$ 的极限下"
             "合成为一个从 $A$ 到 $C$ 的算子，即 $V_{AB}\\times V_{BC}\\to V_{AC}$。它给出膜范畴的复合，"
             "并（在三维情形）给出 2-范畴的合成。"),
    question="两个变界算子为什么能在极限下合成一个？融合积为什么是结合的？",
    definition={
        "text": ("设半平面的边界被分成三段：$y<0$、$0<y<a$、$y>a$，分别施加边界条件 $A,B,C$。两个变界点算子是"
                 "$\\mathcal{O}_{AB}\\in V_{AB}$ 与 $\\mathcal{O}_{BC}\\in V_{BC}$。在 TFT 中极限 $a\\to0$ 总是存在，"
                 "两个算子被解释为单个从 $A$ 到 $C$ 的算子，即 $V_{AC}$ 中的元素。这就定义了融合积"
                 "$V_{AB}\\times V_{BC}\\to V_{AC}$。"),
        "notation": "$V_{AB}\\times V_{BC}\\to V_{AC}$；$a$：中间那段边界的长度；在三维情形记作 $\\otimes$。",
    },
    key_points=[
        "融合积是双线性的，并且结合（在明显的意义下）：这正是范畴的复合公理。",
        "每个 $V_{AA}$ 有特殊元素——平凡的变界算子，它充当代数 $V_{AA}$ 的单位元。",
        "融合积把『边界条件的集合 + 向量空间 + 复合』组织成范畴，这就是膜范畴的构造方式（图 3）。",
        "在三维中，点算子的融合给出 2-范畴 $\\mathcal{W}_{XY}$ 的态射复合，线算子的融合给出式 (1) 的 $\\otimes$。",
        "物理上融合积就是『把两个插入点推近到重合』；TFT 的极限 $a\\to0$ 存在，是这个操作良定义的关键。",
    ],
    formulas=[
        "$V_{AB}\\times V_{BC}\\longrightarrow V_{AC}$",
        "$(\\mathcal{O}_{AB},\\mathcal{O}_{BC})\\longmapsto \\mathcal{O}_{AB}\\cdot\\mathcal{O}_{BC}$",
    ],
    pitfalls=[
        "融合积不是张量积：它降低而不是升高『边界条件指标』，$V_{AB}\\times V_{BC}\\to V_{AC}$ 才是它的正确形状。",
        "三维中一般不能说两个线算子『相等』，只能说同构：$\\mathcal{W}_{XY}$ 是范畴而不是集合（§2.2）。",
        "极限 $a\\to0$ 的存在性是 TFT 的性质，不是任意二维场论都有的。",
    ],
    related=[
        "kap10/concept/brane-category-2d",
        "kap10/concept/boundary-changing-point-operator",
        "kap10/concept/boundary-changing-line-operator",
        "kap10/deriv/half-plane-to-brane-category",
    ],
    source=src(5, "§2.1（融合积与范畴构造）",
               "with the composition of morphisms defined by means of the fusion product",
               "ch-02.tex", 50, 50, "融合积给出范畴的复合"),
    provenance="据底本 §2.1（印 4–5）改写；ggl20 无单卡；本卡把二维与三维的融合分开表述。",
))

CONCEPTS.append(dict(
    slug="kaluza-klein-reduction",
    track="§2.3",
    title="Kaluza–Klein 约化",
    aliases=["KK 约化", "Kaluza-Klein reduction", "紧化"],
    summary=("Kaluza–Klein 约化是把 $n$ 维 TFT 沿一个紧流形（如 $S^1$ 或 $S^{n-k-1}$）紧化，得到低维有效 TFT 的操作。"
             "论文用它把『$n$ 维 TFT 配给 $S^{n-k-1}$ 的东西』翻译成『$(k+1)$ 维有效 TFT 的边界条件』，"
             "从而说明 $k$ 维缺陷构成 $k$-范畴。"),
    question="为什么 $n$ 维 TFT 会给一个闭定向 $(n-k-1)$ 维流形配 $k$-范畴？",
    definition={
        "text": ("设 $n$ 维 TFT 定义在 $N=S^{n-k-1}\\times M$ 上。沿 $S^{n-k-1}$ 紧化后，物理由一个定义在 $M$ 上的"
                 "有效 $(k+1)$ 维 TFT 描述；$n$ 维 TFT 中沿 $S^{n-k-1}$ 纤维张开的 $k$ 维缺陷，在约化后变成"
                 "有效理论中的边界条件。于是 $k$ 维缺陷构成 $k$-范畴 $\\mathcal{D}_k$。"),
        "notation": "$S^{n-k-1}$：紧化用的球面；$M$：有效理论所在流形；$\\mathcal{D}_k$：$k$ 维缺陷的 $k$-范畴。",
    },
    key_points=[
        "约化的要点是『维度账』：$n=(n-k-1)+1+(k)$，球面给 $n-k-1$、剩余流形给 $(k+1)$ 维、缺陷给 $k$ 维。",
        "论文用它解释三维 TFT 给点配 2-范畴：$k=2$ 时 $n-k-1=0$，球面退化为点，$2$ 维缺陷就是边界条件。",
        "$k=1$ 时得到线算子构成范畴；$k=0$ 时得到局域算子构成向量空间（态—算子对应）。",
        "约化后的有效理论可能只在小半径下有效，但 TFT 的拓扑性使结论与半径无关。",
        "论文 §2.2 还用区间上的 KK 约化把三维 TFT 的边界条件翻译成二维 TFT 的膜范畴（$\\mathcal{C}_{XY}$ 的构造）。",
    ],
    formulas=[
        "$N=S^{n-k-1}\\times M\\;\\longrightarrow\\;\\text{$(k+1)$ 维有效 TFT}$",
        "$k\\text{ 维缺陷}\\;\\longleftrightarrow\\;\\text{有效理论中的边界条件}$",
    ],
    pitfalls=[
        "不要把 KK 约化当成『丢掉高维信息』：在 TFT 里它给出的是精确的等价（拓扑不变性），不是近似。",
        "球面必须是 $S^{n-k-1}$ 而不是任意紧流形：只有球面才能让约化后剩下 $(k+1)$ 维。",
        "约化后的缺陷不一定是局域的：图 7 的半圆柱边界条件在角方向可能非局域。",
    ],
    related=[
        "kap10/concept/defect",
        "kap10/concept/monoidal-k-category",
        "kap10/concept/brane-category-2d",
        "kap10/concept/two-periodic-derived-category",
        "kap10/deriv/defect-dimension-to-k-category",
    ],
    source=src(9, "§2.3 $n$ 维中的扩展 TFT（KK 约化）",
               "The Kaluza-Klein reduction principle tells us that we can describe the physics by an effective k + 1-dimensional TFT on N.",
               "ch-03.tex", 138, 140, "KK 约化给出有效 (k+1) 维 TFT"),
    provenance="据底本 §2.3（印 9–10）改写；ggl20 的 defect-k-category 含同类内容，本卡专讲约化机制。",
))

CONCEPTS.append(dict(
    slug="two-category-of-boundary-conditions",
    track="§2.2",
    title="三维 TFT 的边界条件 2-范畴",
    aliases=["边界条件 2-范畴", "2-category of boundary conditions", "W_XY"],
    summary=("三维 TFT 的边界条件构成一个 2-范畴：对象是边界条件，1-态射是变界线算子，2-态射是插在变界线算子"
             "接合处的点算子。这条『逐维上升』的规则是论文的主线：二维给点配范畴，三维给点配 2-范畴。"),
    question="三维 TFT 的边界条件为什么必须是 2-范畴而不是范畴？",
    definition={
        "text": ("设三维 TFT 定义在带边界的定向 3 维流形 $W$ 上，$\\partial W$ 的某个连通分支被闭曲线分成若干区域，"
                 "不同区域施加不同的边界条件。分隔区域 $\\mathbb{X}$ 与 $\\mathbb{Y}$ 的闭曲线被一个集合"
                 "$\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 的元素标号，其元素称为从 $\\mathbb{X}$ 到 $\\mathbb{Y}$ 的变界线算子。"
                 "这些线算子之间的点算子使 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 成为范畴；线算子的融合（式 (1)）"
                 "给出该范畴的张量结构，从而整体构成 2-范畴。"),
        "notation": "$\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$：$\\mathbb{X}$ 到 $\\mathbb{Y}$ 的变界线算子范畴；$\\mathcal{V}_{AB}$：$A,B\\in\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 之间的点算子空间。",
    },
    key_points=[
        "3 维 TFT 的边界条件是有维度的对象：沿一条曲线切换边界条件需要插入 1 维的『线算子』，所以边界条件本身只能当 2-范畴的对象。",
        "变界线算子之间的点算子构成态射空间 $\\mathcal{V}_{AB}$，它使 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 成为范畴（图 5）。",
        "线算子的融合给出 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 上的张量积（式 (1)），这是把范畴升为 2-范畴的第二层结构。",
        "论文强调一般不能说两个线算子相等，只能说同构：$\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 是范畴而不是集合。",
        "这个 2-范畴正是三维 TFT 给一个点所配的对象，也是 §2.2 与 §2.3 的接口。",
    ],
    formulas=[
        "$\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}\\times\\mathcal{W}_{\\mathbb{Y}\\mathbb{Z}}\\to\\mathcal{W}_{\\mathbb{X}\\mathbb{Z}},\\quad (A,B)\\mapsto A\\otimes B$",
        "$\\mathrm{Hom}_{\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}}(A,B)=\\mathcal{V}_{AB}$",
    ],
    pitfalls=[
        "变界线算子不是变界点算子的高维版本那么简单：它沿一条曲线支撑，切换的是区域而不是半直线的两段。",
        "2-范畴的『对象—1-态射—2-态射』三层结构分别对应边界条件、线算子、接合处的点算子，不要错位。",
        "论文只给出这个 2-范畴的公理骨架，没有给出完整定义（严格定义依赖 $\\infty$-范畴，见 §5）。",
    ],
    related=[
        "kap10/concept/boundary-changing-line-operator",
        "kap10/concept/fusion-product",
        "kap10/concept/pentagon-identity",
        "kap10/concept/brane-category-2d",
        "kap10/deriv/line-operator-to-2category",
    ],
    source=src(6, "§2.2 三维中的扩展 TFT（2-范畴的来历）",
               "Elements of the set WXY will be called boundary-changing line operators from X to Y.",
               "ch-03.tex", 6, 8, "配给点的 2-范畴与式 (1)"),
    provenance="据底本 §2.2（印 6–7）改写；ggl20 的 boundary-changing-line-2category 与本卡同题，本卡补入 2-范畴的三层结构。",
))


def emit_concept(d):
    flags = d["flags"]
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
    if flags:
        out["flags"] = flags
    path = os.path.join(CARDS, "concepts", "%s.json" % d["slug"])
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(out, ensure_ascii=False, indent=2))
        f.write("\n")
    return path


def main():
    os.makedirs(os.path.join(CARDS, "concepts"), exist_ok=True)
    for d in CONCEPTS:
        d.setdefault("flags", [])
        emit_concept(d)
    print("wrote %d concept cards" % len(CONCEPTS))


if __name__ == "__main__":
    main()
