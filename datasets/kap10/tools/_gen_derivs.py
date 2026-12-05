# -*- coding: utf-8 -*-
"""生成 kap10 推导卡（d1–d7）。"""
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


DERIVS = []

DERIVS.append(dict(
    slug="half-plane-to-brane-category",
    track="§2.1",
    title="从半平面到膜范畴：为什么边界条件构成范畴",
    aliases=["半平面论证", "边界条件构成范畴的推导"],
    summary=("推导的核心是『态—算子对应』：把半平面的点算子换成小半圆上的边界条件，再把半平面重新解释为"
             "『时间 $\\times$ 空间』，点算子就变成初始条件，从而属于某个向量空间。对每一对边界条件都做一次，"
             "就得到态射空间 $V_{AB}$，进而得到范畴。"),
    question="为什么每对边界条件之间的变界点算子构成向量空间，而不是一个集合？",
    goal="从二维 TFT 的边界条件的定义出发，推出变界点算子空间 $V_{AB}$ 有向量空间结构，并给出范畴的构造。",
    setup=("取半平面 $\\Sigma=\\{(x,y)\\in\\R^2\\mid x\\ge0\\}$，在直线边界的两段分别施加边界条件 $A$（$y<0$）与 $B$（$y>0$）。"
           "泛函积分在分界点 $(0,0)$ 处需要额外数据才唯一确定，这些数据即变界点算子 $\\mathcal{O}_{AB}$。"),
    steps=[
        {"no": 1,
         "text": "在 $\\Sigma$ 上引入极坐标 $(r,\\phi)$，$r\\in\\R_+$、$\\phi\\in[-\\pi/2,\\pi/2]$，使原点对应 $r=0$。",
         "why": "极坐标把『点』与『半圆』分开，是用半圆上的边界条件替换点算子的前置准备。"},
        {"no": 2,
         "text": "挖去小半圆盘 $r<\\epsilon$，在其边界 $r=\\epsilon$ 上换成适当的边界条件，以规避量子场论中常见的发散。",
         "why": "点算子在 $r=0$ 处是奇性的；挖去后用有光滑边界的流形上的 TFT 公理处理，物理上等价。"},
        {"no": 3,
         "text": "注意挖去半圆盘后的半平面微分同胚于 $\\R_+\\times[-\\pi/2,\\pi/2]$，把 $r$ 重新解释为时间、$\\phi$ 为空间坐标。",
         "why": "只有把几何改写成『时间 $\\times$ 空间』，才能把边界条件读成初态，进而用态空间的向量空间结构。"},
        {"no": 4,
         "text": "在新解释下，$\\phi=\\pm\\pi/2$ 上的边界条件是 $A$ 与 $B$，而 $r=\\epsilon$ 上的边界条件被读成一个初始条件。",
         "why": "初始条件在任意量子理论中构成（希尔伯特）空间，这是向量空间结构的来源。"},
        {"no": 5,
         "text": "结论：介于 $A$ 与 $B$ 之间的变界点算子构成复向量空间 $V_{AB}$；把 $V_{AB}$ 当作 $\\mathrm{Hom}(A,B)$，融合积当作复合，即得 $\\C$-线性范畴。",
         "why": "范畴的其余公理（单位、结合）由平凡算子与融合积的极限存在性给出（§2.1）。"},
    ],
    result=("$V_{AB}$ 是复向量空间（半平面的态空间），膜范畴的对象是边界条件、态射是 $V_{AB}$ 的元素、"
            "复合是融合积；$V_{AA}$ 含平凡算子作为单位。"),
    gaps=[
        "论文没有证明『挖去半圆盘不改变物理』，只把它作为规避发散的标准操作。",
        "把 $r=\\epsilon$ 上的边界条件读成初始条件依赖 $r$ 方向确实成为『时间』，论文没有逐条验证时间定向的选择。",
        "$V_{AB}$ 是否有限维、是否带内积，论文均未讨论（只说『事实上是希尔伯特空间』）。",
    ],
    related=[
        "kap10/concept/brane-category-2d",
        "kap10/concept/boundary-changing-point-operator",
        "kap10/concept/fusion-product",
        "kap10/concept/extended-tft",
    ],
    source=src(4, "§2.1（半平面论证）",
               "Initial states in any quantum theory form a vector space",
               "ch-02.tex", 26, 27, "初态构成向量空间与 V_AB"),
    provenance="据底本 §2.1（印 3–4）改写；ggl20 无对应推导卡；步骤划分按论文的叙述顺序。",
))

DERIVS.append(dict(
    slug="line-operator-to-2category",
    track="§2.2",
    title="从变界线算子到 2-范畴：五边形与融合",
    aliases=["2-范畴的构造", "线算子融合与五边形"],
    summary=("推导说明三维 TFT 的边界条件为什么只能是 2-范畴：线算子之间可以插入点算子，故线算子构成范畴；"
             "线算子可以融合，给出这个范畴上的张量积；张量积的结合性只能到同构，且必须满足五边形恒等式，"
             "这正好是 2-范畴的 1-态射层面的结构。"),
    question="为什么 2-范畴的『结合性』必须用五边形恒等式而不能用等式？",
    goal="从三维 TFT 的边界条件出发，逐层构造 2-范畴：对象—1-态射—2-态射，并说明五边形恒等式的必要性。",
    setup=("三维 TFT 的边界面 $\\partial W$ 被闭曲线分成若干区域，区域标号是边界条件 $\\mathbb{X},\\mathbb{Y},\\dots$；"
           "分隔区域的闭曲线被变界线算子标号；线算子的接合处可以插入点算子。"),
    steps=[
        {"no": 1,
         "text": "定义对象：边界条件 $\\mathbb{X}$ 为 2-范畴的对象。",
         "why": "边界条件是整片的、0 维的选择，所以它只能是最高层的对象。"},
        {"no": 2,
         "text": "定义 1-态射：从 $\\mathbb{X}$ 到 $\\mathbb{Y}$ 的变界线算子，其集合记作 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$。",
         "why": "切换边界条件需要沿一条曲线插入 1 维对象，这就是 1-态射。"},
        {"no": 3,
         "text": "定义 2-态射：线算子接合处的点算子，其空间记作 $\\mathcal{V}_{AB}$；点算子可以融合，给出 $\\mathcal{V}$ 上的复合。",
         "why": "有了 2-态射，$\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 才成为范畴，而不只是一个集合。"},
        {"no": 4,
         "text": "定义张量积：两条线算子相撞的极限给出 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}\\times\\mathcal{W}_{\\mathbb{Y}\\mathbb{Z}}\\to\\mathcal{W}_{\\mathbb{X}\\mathbb{Z}}$，$(A,B)\\mapsto A\\otimes B$。",
         "why": "融合是 1-态射层面的额外结构，它把范畴升为 2-范畴。"},
        {"no": 5,
         "text": "因为『两个物理上等价的线算子未必数值相等』，结合性只能写成同构 $\\alpha:(A\\otimes B)\\otimes C\\to A\\otimes(B\\otimes C)$，并要求 $\\alpha$ 满足五边形恒等式。",
         "why": "少了五边形，三种括号化方式给出的同构可能不一致，张量积就没有良好定义。"},
    ],
    result=("得到 2-范畴：对象为边界条件，1-态射为变界线算子（构成范畴 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$），"
            "2-态射为接合处点算子；张量积为融合，结合子满足五边形恒等式。"),
    gaps=[
        "论文只写出同构与五边形要求，没有给出完整的 2-范畴公理（单位、三角形等）。",
        "『物理上等价但数值不等』是直观说法，论文未给出等价关系的精确定义。",
        "对 $\\mathcal{W}_{\\mathbb{X}\\mathbb{Y}}$ 是否半单、是否带对偶，论文未讨论。",
    ],
    related=[
        "kap10/concept/two-category-of-boundary-conditions",
        "kap10/concept/boundary-changing-line-operator",
        "kap10/concept/pentagon-identity",
        "kap10/concept/fusion-product",
    ],
    source=src(8, "§2.2（五边形与 2-范畴）",
               "The isomorphism must be specified and must satisfy the so-called pentagon identity [25].",
               "ch-03.tex", 99, 104, "结合子与五边形恒等式"),
    provenance="据底本 §2.2（印 6–8）改写；ggl20 的 line-operators-to-2category 与本卡同题，步骤按 v1.0 重排。",
))

DERIVS.append(dict(
    slug="defect-dimension-to-k-category",
    track="§2.3",
    title="从缺陷融合到幺半 $k$-范畴结构",
    aliases=["缺陷融合的幺半结构", "k-范畴的来历"],
    summary=("两个 $k$ 维缺陷可以融合，这给出 $\\mathcal{D}_k$ 上的幺半结构。论文用『实心球挖去两个小球』的配边"
             "解释这个结构的来源：扩展 TFT 给该配边配一个 $k$-函子 $\\mathcal{D}_k\\times\\mathcal{D}_k\\to\\mathcal{D}_k$，"
             "其结合性（非同凡响意义下）来自配边的粘合。"),
    question="缺陷的融合为什么给出幺半结构，而不是别的代数结构？",
    goal="从『挖两个小球的实心球』这一配边出发，推出 $k$ 维缺陷范畴上的幺半结构、编织结构与对称结构出现的条件。",
    setup=("$n$ 维 TFT 中 $k$ 维缺陷构成 $k$-范畴 $\\mathcal{D}_k$。取 $n-k$ 维实心球，挖去两个小球，"
           "得到一个从 $S^{n-k-1}\\sqcup S^{n-k-1}$ 到 $S^{n-k-1}$ 的配边。"),
    steps=[
        {"no": 1,
         "text": "写出配边：实心球（$n-k$ 维）挖去两个小球后，边界是 $S^{n-k-1}\\sqcup S^{n-k-1}$ 与 $S^{n-k-1}$ 的并。",
         "why": "这条配边正是『两个缺陷合成一个』的几何实现（图 8）。"},
        {"no": 2,
         "text": "扩展 TFT 给这条配边配一个 $k$-函子 $\\mathcal{D}_k\\times\\mathcal{D}_k\\to\\mathcal{D}_k$。",
         "why": "扩展 TFT 的公理要求：从 $k$ 维流形的配边得 $k$-函子，这正是『融合』的代数化。"},
        {"no": 3,
         "text": "验证结合性：两种把三个小球粘成一个的方式给出同一条配边（相差微分同胚），故函子在『非同凡响的意义下』结合。",
         "why": "结合性不是显然的：它要求配边的粘合与函子的复合相容，论文用『in some nontrivial sense』提醒这一点。"},
        {"no": 4,
         "text": "讨论交换性：若 $n-k>2$，把两个小球互换可连续形变到恒等，故得到对称幺半；若 $n-k=2$，只能得到编织幺半。",
         "why": "法向余维决定两个小球互换的拓扑，这正是编织与对称的分界。"},
        {"no": 5,
         "text": "把这个结构与 Kapranov–Voevodsky 的 2-范畴定义 [16] 对照，指出两者是否一致尚不清楚。",
         "why": "论文对既有定义持保留态度，这是 §2.3 的结论之一，不是细节。"},
    ],
    result=("$\\mathcal{D}_k$ 带幺半结构；$n-k>2$ 时对称，$n-k=2$ 时编织；"
            "与 Kapranov–Voevodsky 定义的一致性未定。"),
    gaps=[
        "『结合性在非同凡响的意义下』没有给出精确定义（论文未展开 2-范畴层面的相干性）。",
        "与 [16] 定义的一致性论文明确说『不清楚』，因此本卡不能断言两者等价。",
        "配边的微分同胚类与函子的同构类之间的对应，论文只给出直观论证。",
    ],
    related=[
        "kap10/concept/defect",
        "kap10/concept/monoidal-k-category",
        "kap10/concept/kaluza-klein-reduction",
        "kap10/concept/infinity-n-category",
    ],
    source=src(10, "§2.3（缺陷融合与幺半结构）",
               "This functor is associative (in some nontrivial sense).",
               "ch-03.tex", 144, 146, "缺陷的融合与幺半结构"),
    provenance="据底本 §2.3（印 10）改写；ggl20 的 defect-k-category 含相邻内容，本卡按配边重建推导。",
))

DERIVS.append(dict(
    slug="lagrangian-intersection-to-matrix-factorization",
    track="§3.1",
    title="从复 Lagrange 子流形交点得到矩阵分解范畴",
    aliases=["交点 → 矩阵分解", "单交点情形的范畴"],
    summary=("RW 模型的边界条件 2-范畴在『两个复 Lagrange 子流形交于孤立点』这一最简单情形下可以显式计算："
             "每个交点附近取 Darboux 坐标，局部模型给出一个势函数，其矩阵分解构成的范畴就是该交点的贡献；"
             "不同交点的贡献取直和。"),
    question="为什么孤立交点的局部范畴恰好是矩阵分解的范畴？",
    goal="说明 RW 模型的边界条件 2-范畴在单交点情形下由 $Y$ 上的矩阵分解给出，并给出 $D_{12}$ 的定义。",
    setup=("靶 $X$ 为复辛流形，$Y_1,Y_2\\subset X$ 为复 Lagrange 子流形，交于孤立点。论文只讨论两个极端简单的情形"
           "（更一般的情形引 [18]）。"),
    steps=[
        {"no": 1,
         "text": "把交点附近取成标准型：由 Darboux 定理，局部上 $X\\cong T^*Y$、$Y_1,Y_2$ 分别对应零截面与一个全纯函数的图像。",
         "why": "复辛流形的 Darboux 定理保证局部形态与整体几何无关，这是『单交点局部分析』合法的原因。"},
        {"no": 2,
         "text": "由此得到势函数 $w$（来自两个 Lagrange 子流形之差），矩阵分解以 $w$ 为数据。",
         "why": "矩阵分解的定义需要一个全纯函数；这里 $w$ 由交点的局部模型给出。"},
        {"no": 3,
         "text": "写出复合微分 $D_{12}=D_2-(-1)^{|\\phi|}\\phi D_1$，并验证 $D_{12}^2=(c_2-c_1)\\cdot\\mathrm{id}$。",
         "why": "平方差一个常数，是『微分』在 2-周期范畴里能被定义的条件；常数来自局部模型的规范化。"},
        {"no": 4,
         "text": "把每个交点的矩阵分解范畴取直和，得到 $\\mathrm{Hom}(Y_1,Y_2)$。",
         "why": "论文明确指出：不同交点的对象之间的态射空间是 0 维（即没有态射），故整体是直和。"},
    ],
    result=("单交点情形的边界条件范畴由 $Y$ 上矩阵分解的范畴给出，微分 $D_{12}$ 满足 $D_{12}^2=(c_2-c_1)\\mathrm{id}$；"
            "多交点时为各交点贡献的直和。"),
    gaps=[
        "论文没有逐项验证 Darboux 坐标下的 $w$ 与矩阵分解势函数的对应，只引用 [21] 的定义。",
        "『更一般的情形』（非孤立交点）论文引 [18]，本卡无法从底本给出。",
        "$c_1,c_2$ 在原文中作为局部常数出现，论文未说明其几何来源。",
    ],
    related=[
        "kap10/concept/matrix-factorization",
        "kap10/concept/complex-lagrangian-brane",
        "kap10/concept/rozansky-witten-model",
        "kap10/concept/coherent-sheaves-derived-category",
    ],
    source=src(13, "§3.1（交于孤立点的态射范畴）",
               "the category of matrix factorizations",
               "ch-04.tex", 35, 42, "矩阵分解范畴与 $D_{12}$"),
    provenance="据底本 §3.1（印 12–13）改写；ggl20 的 lagrangian-intersection-to-matrix-factorization 与本卡同题。",
))

DERIVS.append(dict(
    slug="maurer-cartan-to-monoidal-deformation",
    track="§3.2",
    title="从 Maurer–Cartan 解到幺半形变：猜想的机制",
    aliases=["MC 解 → 幺半形变", "形变的范畴化"],
    summary=("论文用『Maurer–Cartan 解 $\\leftrightarrow$ 幺半形变』的对应解释 $D_{\\Z_2}(\\Coh(Y))$ 的形变："
             "取值于 $\\bigoplus_{p\\ge2}\\Sym^pTY$ 的 $(0,1)$-形式给出平坦形变，规范变换给出等价。"
             "这与 $A_\\infty$ 形变理论（$P\\in\\Lambda^\\bullet TY$，式 (5)）逐项对照。"),
    question="为什么幺半形变可以化归为 Maurer–Cartan 方程的求解？",
    goal="说明 $D_{\\Z_2}(\\Coh(Y))$ 的幺半形变由 MC 方程 (3) 的解参数化，并解释它与 $A_\\infty$ 形变的类比。",
    setup=("$Y$ 为复流形，$D_{\\Z_2}(\\Coh(Y))$ 为 2-周期导出范畴；形变参数 $\\beta$ 取值于 "
           "$\\bigoplus_{p\\ge2}\\Sym^pTY$，满足式 (3)；规范变换由式 (4) 给出。"),
    steps=[
        {"no": 1,
         "text": "识别形变的『一次项』：$\\beta$ 的线性部分给出 $D_{\\Z_2}(\\Coh(Y))$ 的无穷小形变。",
         "why": "形变理论的通用出发点是把形变参数化为某个 dg Lie 代数的一次上同调类。"},
        {"no": 2,
         "text": "把高阶项求和成 MC 方程 $\\bar\\partial\\beta+\\tfrac12[\\beta,\\beta]=0$，其解给出平坦（可积）的形变。",
         "why": "只有解 MC 方程，才能保证形变在二阶以上的相容性（否则张量积不再结合）。"},
        {"no": 3,
         "text": "把规范变换写成 $\\beta\\mapsto\\beta+\\bar\\partial a+[\\beta,a]$（式 (4)），其无穷小形式即等价关系的方向。",
         "why": "同一个形变的不同参数化之间相差规范变换，故等价类才是形变空间的点。"},
        {"no": 4,
         "text": "与 $A_\\infty$ 形变对照：把 $\\Sym^{\\ge2}TY$ 换成 $\\Lambda^\\bullet TY$、把 Lie 括号换成 Schouten–Nijenhuis 括号，即得式 (5)。",
         "why": "论文用这个对照说明猜想的『范畴化』性质：两者是同一机制在不同分次丛上的实现。"},
        {"no": 5,
         "text": "注意 $p\\ge2$ 的限制：它保证 $Y$ 的复结构不被形变；放宽到 $p=1$ 时就退化为复结构的形变（原注 5 的讨论）。",
         "why": "这是论文原注 5 的核心：为什么从 $p=2$ 起，以及放宽后发生什么。"},
    ],
    result=("$D_{\\Z_2}(\\Coh(Y))$ 的幺半形变由 MC 方程 (3) 的解模规范变换给出（猜想）；"
            "与 $A_\\infty$ 形变（式 (5)）逐项对应。"),
    gaps=[
        "这是猜想（论文用斜体标出），没有证明；本卡只重建论文给出的动机，不构成证明。",
        "论文没有说明满射的核由什么构成（等价类之外是否还有信息丢失）。",
        "式 (5) 的括号（Schouten–Nijenhuis）与式 (3) 的括号（楔积 + Poisson）之间的关系，论文只说『惊人地相似』。",
    ],
    related=[
        "kap10/concept/maurer-cartan-equation",
        "kap10/concept/monoidal-deformations-conjecture",
        "kap10/concept/two-periodic-derived-category",
        "kap10/concept/coherent-sheaves-derived-category",
    ],
    source=src(15, "§3.2（幺半形变的非对称性）",
               "The corresponding deformation of the monoidal structure makes the tensor product on DZ2(Coh(Y )) non-symmetric [17, 18].",
               "ch-04.tex", 87, 96, "幺半形变的非对称性与形变的范畴化"),
    provenance="据底本 §3.2（印 14–15）改写；ggl20 的 monoidal-deformation-mc 含相邻内容，本卡聚焦机制。",
))

DERIVS.append(dict(
    slug="montonen-olive-parameter-map",
    track="§4.2",
    title="Montonen–Olive 对偶如何作用在扭化参数上",
    aliases=["MO 的参数映射", "t 的变换"],
    summary=("MO 对偶不仅把 $G$ 换成 $^LG$，还把扭化参数 $t$ 送到另一个值；正是这一步使"
             "$\\mathcal{F}(G,i,C)\\simeq\\mathcal{F}({}^LG,1,C)$ 成立。论文没有给出映射的显式公式，"
             "只给出两个特殊点的对应（$i\\leftrightarrow1$）以及亏格零时 $t=0$ 情形的困难。"),
    question="$t\\mapsto ?$ 的映射到底是什么？论文给出了多少？",
    goal="梳理论文中关于 MO 对偶如何变换 $t$ 的全部信息，并标出未给出的部分。",
    setup=("扭化参数 $t=(u:v)\\in\\CP^1$；MO 对偶把 $G$ 的理论与 $^LG$ 的理论等同，同时把一个 $t$ 与另一个 $t'$ 配对。"),
    steps=[
        {"no": 1,
         "text": "确认 MO 对偶『不仅换 $G$，还作用在 $t$ 上』（§4.2 开头，引 [20]）。",
         "why": "若 $t$ 不变，$t=i$ 一侧与 $t=1$ 一侧就无法配对，几何 Langlands 的推导链就断了。"},
        {"no": 2,
         "text": "取出论文实际使用的两个点：$t=i$ 与 $t'=1$，得到 $\\mathcal{F}(G,i,C)\\simeq\\mathcal{F}({}^LG,1,C)$。",
         "why": "这是全文唯一被显式使用的参数对应，也是 §4.2 的核心公式。"},
        {"no": 3,
         "text": "在圆周情形（$S^1$）检查同一对应是否给出 MO 的 2-范畴陈述：$\\mathcal{F}(G,i,S^1)\\simeq\\mathcal{F}({}^LG,1,S^1)$。",
         "why": "§5 把它作为 MO 的最强陈述的推论，验证参数对应在不同维数下的自洽性。"},
        {"no": 4,
         "text": "记录论文明确承认的空白：$t=0$ 且亏格为零时二维 TFT『尚未被彻底分析』。",
         "why": "这说明参数映射并非在整个 $\\CP^1$ 上已知，$t=0$ 是反例区域。"},
    ],
    result=("论文只显式使用 $i\\leftrightarrow1$ 这一对应；一般 $t$ 的映射未给出，$t=0$ 的亏格零情形明确未解决。"),
    gaps=[
        "$\\sigma(t)$ 的显式公式论文没有给出（只引 [20]）。",
        "$t=0$、亏格零时二维 TFT 的性质论文明确说『尚未彻底分析』。",
        "论文没有说明 $t\\mapsto\\sigma(t)$ 是否是 $\\CP^1$ 的对合或射影变换。",
    ],
    related=[
        "kap10/concept/montonen-olive-duality",
        "kap10/concept/geometric-langlands-twist-family",
        "kap10/concept/mo-implies-geometric-langlands",
        "kap10/concept/rigid-braided-monoidal-2category",
    ],
    source=src(18, "§4.2（亏格零与 $t=0$）",
               "For t = 0 and genus zero the 2d TFT has not been analyzed thoroughly yet.",
               "ch-05.tex", 20, 20, "$t=0$、亏格零情形的空白"),
    provenance="据底本 §4.2（印 17–18）改写；ggl20 无对应推导卡；本卡的目的正是标出论文未给的部分。",
))

DERIVS.append(dict(
    slug="three-categories-gl-derivation",
    track="§5",
    title="四构件重构：从 3-范畴等价推出曲面上的对偶",
    aliases=["四构件重构", "3-范畴 → 曲面范畴"],
    summary=("若 $G$ 与 $^LG$ 的四维 TFT 的 3-范畴等价，则沿任意闭曲面 $C$ 约化所得的范畴也等价。"
             "论文给出的论证是『四构件重构』：任何闭定向 2 维流形都可以用裤子、杯子与两个水管接头粘成，"
             "3-范畴的等价逐块给出 2-函子，粘合的一致性由扩展 TFT 公理保证。"),
    question="3-范畴等价为什么能推出每个曲面上的范畴等价？",
    goal="重建论文 §5 的论证：由 3-范畴等价得到 $\\mathcal{F}(G,i,C)\\simeq\\mathcal{F}({}^LG,1,C)$（任意闭曲面 $C$）。",
    setup=("3-范畴（边界条件的 3-范畴）在 $G$ 与 $^LG$ 两侧等价；闭曲面 $C$ 可以用图 9 的四类基本配边粘成。"),
    steps=[
        {"no": 1,
         "text": "把 $C$ 分解为四类基本 2 维配边的粘合：裤子、杯子、向上/向下的水管接头。",
         "why": "这是二维配边范畴由『裤子 + 杯子 + 两个水管接头』生成的经典事实（图 9）。"},
        {"no": 2,
         "text": "扩展 TFT 给每块配边配一个 2-函子，这些 2-函子作用在向量空间范畴上得到 $\\mathcal{F}(G,t,C)$。",
         "why": "把 3-范畴的等价『求值』到具体曲面，就是把 2-函子复合起来。"},
        {"no": 3,
         "text": "用扩展 TFT 的公理说明：整个 $C$ 对应的 2-函子的等价类不依赖于具体的切分方式。",
         "why": "若依赖切分，则『3-范畴等价』就无法给出曲面上的确定范畴——这是论证的关键一致性。"},
        {"no": 4,
         "text": "于是 3-范畴的等价诱导出 $\\mathcal{F}(G,i,C)\\simeq\\mathcal{F}({}^LG,1,C)$ 对任意闭曲面 $C$ 成立。",
         "why": "这正是几何 Langlands 对偶的范畴形式，且不再限于亏格零或特定曲面。"},
    ],
    result=("3-范畴等价 $\\Rightarrow$ 对任意闭定向曲面 $C$ 有 $\\mathcal{F}(G,i,C)\\simeq\\mathcal{F}({}^LG,1,C)$；"
            "论证依赖『四构件生成 2 维配边范畴』与扩展 TFT 公理。"),
    gaps=[
        "3-范畴等价本身的精确含义（用哪种 3-范畴、等价是何种意义）论文未定义。",
        "『四构件生成』论文只作陈述，未给证明（这是 2 维配边范畴的标准结论，但本文未引具体文献）。",
        "水管接头给出的是刚性与对偶数据，其兼容性条件论文只说『应当满足各种兼容性条件』，未逐条列出。",
    ],
    related=[
        "kap10/concept/three-categories-gl",
        "kap10/concept/mo-implies-geometric-langlands",
        "kap10/concept/rigid-braided-monoidal-2category",
        "kap10/concept/infinity-n-category",
    ],
    source=src(20, "§5（MO 的 2-范畴预言）",
               "Montonen-Olive duality predicts that F(G, i, S1) and F(LG, 1, S1) are",
               "ch-06.tex", 46, 46, "MO 预言的 2-范畴等价与四构件重构"),
    provenance="据底本 §5（印 19–20）改写；ggl20 的 three-category-to-glc 含相邻内容，本卡聚焦『四构件重构』这一步。",
))


def emit(d):
    out = {
        "id": "kap10/deriv/%s" % d["slug"],
        "type": "derivation",
        "track": d["track"],
        "title": d["title"],
        "aliases": d["aliases"],
        "summary": d["summary"],
        "question": d["question"],
        "goal": d["goal"],
        "setup": d["setup"],
        "steps": d["steps"],
        "result": d["result"],
        "gaps": d["gaps"],
        "related": d["related"],
        "sources": [d["source"]],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": d["provenance"],
    }
    path = os.path.join(CARDS, "derivations", "%s.json" % d["slug"])
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(out, ensure_ascii=False, indent=2))
        f.write("\n")


def main():
    os.makedirs(os.path.join(CARDS, "derivations"), exist_ok=True)
    for d in DERIVS:
        emit(d)
    print("wrote %d derivation cards" % len(DERIVS))


if __name__ == "__main__":
    main()
