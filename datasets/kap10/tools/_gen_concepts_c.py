# -*- coding: utf-8 -*-
"""生成 kap10 概念卡（第 3 批：c20–c28）。"""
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
    slug="monoidal-deformations-conjecture",
    track="§3.2",
    title="幺半形变猜想（§3.2）",
    aliases=["monoidal deformations", "幺半形变", "Conjecture（§3.2）"],
    summary=("论文 §3.2 提出一个未编号的猜想：设 $M_Y$ 是 Maurer–Cartan 方程 (3) 的解空间（$\\beta$ 为取值于 "
             "$\\bigoplus_{p\\ge2}\\Sym^pTY$ 的 $(0,q)$-形式，$q$ 奇），则存在从 $M_Y$ 到 $D_{\\Z_2}(\\Coh(Y))$ 的"
             "幺半形变空间上的满射；两个形变等价当且仅当相应解由一个规范变换（无穷小形式为式 (4)）相联系。"),
    question="为什么说这个猜想是『M. Kontsevich 形式性定理的范畴化』？",
    definition={
        "text": ("设 $M_Y$ 为方程 $\\bar\\partial\\beta+\\tfrac12[\\beta,\\beta]=0$ 的解空间（$\\beta$ 为 $Y$ 上型 $(0,q)$、$q$ 奇、"
                 "取值于 $\\bigoplus_{p\\ge2}\\Sym^pTY$ 的非齐次形式）。猜想断言：存在满射 $M_Y\\to\\{$"
                 "$D_{\\Z_2}(\\Coh(Y))$ 的幺半形变$\\}$；两个幺半形变等价，如果相应的 MC 解由一个规范变换"
                 "（无穷小形式 $\\beta\\mapsto\\beta+\\bar\\partial a+[\\beta,a]$）相联系。"),
        "notation": "$M_Y$：MC 解空间；$D_{\\Z_2}(\\Coh(Y))$：2-周期导出范畴；式 (4)：规范变换。",
    },
    key_points=[
        "这是论文中唯一的正式陈述（conjecture），所以本译本用引文块排印而不编号（原文也没有给编号）。",
        "猜想的两个方向：满射（每个 MC 解给出一个幺半形变）与等价判定（规范等价 $\\Leftrightarrow$ 形变同构）。",
        "它与 $A_\\infty$ 形变理论（$D^b(\\Coh(Y))$ 的全部形变，由式 (5) 的 $P$ 描述）结构相同，只是把 $\\Lambda^\\bullet TY$ 换成 $\\Sym^{\\ge2}TY$。",
        "论文说它『与 Kontsevich 形式性定理的范畴化有关』：后者把形变理论化归到 Hochschild 上同调的计算。",
        "猜想若成立，就把 $D_{\\Z_2}(\\Coh(Y))$ 的幺半形变全部算出来，这是 RW 模型对二维 TFT 的定量预言。",
    ],
    formulas=[
        "$M_Y\\;\\longrightarrow\\;\\{\\text{$D_{\\Z_2}(\\Coh(Y))$ 的幺半形变}\\}$（满射）",
        "$\\beta\\sim\\beta+\\bar\\partial a+[\\beta,a]$（规范等价，式 (4)）",
    ],
    pitfalls=[
        "这不是定理：论文用斜体『Conjecture』标出，且没有给证明思路；引用时必须说明是猜想。",
        "猜想只谈幺半（monoidal）形变，不是所有形变：非幺半形变不在陈述范围内。",
        "满射不是双射：$M_Y$ 的解与形变类之间可能多对一，等价关系由规范变换给出。",
    ],
    related=[
        "kap10/concept/maurer-cartan-equation",
        "kap10/concept/two-periodic-derived-category",
        "kap10/concept/coherent-sheaves-derived-category",
        "kap10/deriv/maurer-cartan-to-monoidal-deformation",
    ],
    source=src(14, "§3.2（幺半形变猜想）",
               "The following natural conjecture was formulated in [17]",
               "ch-04.tex", 67, 71, "猜想的提出与其内容"),
    provenance="据底本 §3.2（印 14）改写；ggl20 的 monoidal-deformation-mc 与本卡同题，本卡把『唯一正式陈述』单列。",
))

CONCEPTS.append(dict(
    slug="four-dimensional-topological-gauge-theory",
    track="§4.1",
    title="四维拓扑规范理论",
    aliases=["4d TFT", "拓扑规范理论", "twisted N=4 SYM"],
    summary=("四维拓扑规范理论是 N=4 超 Yang–Mills 的拓扑扭化，规范群为 $G$。它给闭 3 维流形配一个"
             "2-范畴（边界条件），给 2 维闭曲面配一个范畴，是论文 §4 的主角：Montonen–Olive 对偶把它"
             "与对偶群 $^LG$ 的理论联系起来，扭化参数 $t\\in\\CP^1$ 给出一族理论。"),
    question="为什么四维拓扑规范理论是扩展 TFT 的理想试验场？",
    definition={
        "text": ("四维拓扑规范理论由 N=4 超 Yang–Mills 经拓扑扭化得到。它配给闭定向 3 维流形一个 2-范畴"
                 "（其对象是边界条件），配给闭定向 2 维曲面一个范畴。它的 Montonen–Olive 对偶把 $G$ 换成 $^LG$，"
                 "并把扭化参数 $t$ 同时变换。"),
        "notation": "$G$：规范群；$^LG$：Langlands 对偶群；$t\\in\\CP^1$：扭化参数（$t=i$ 与 $t=1$ 是两个特殊点）。",
    },
    key_points=[
        "它是论文 §4 的全部内容：五步主线的第四步『四维：应用』就落在这个理论上。",
        "电磁对偶在经典与量子层面都是 $U(1)$ 规范理论的对称性（§4.1 开头），这是 MO 对偶的出发点。",
        "三种不等价的扭化给出三个理论，它们通过 $Q=uQ_\\ell+vQ_r$ 的线性组合族联系起来，构成 $\\CP^1$ 上的族。",
        "对偶不仅换群，还作用在扭化参数上：$t\\mapsto$ 某个与 $^LG$ 对应的值（§4.2 开头）。",
        "它沿曲面 $C$ 的 KK 约化给出 $\\mathcal{F}(G,t,C)$，从而把四维对偶翻译成二维 TFT 的膜范畴等价。",
    ],
    formulas=[
        "$\\text{4d TFT}(G)\\ \\xrightarrow{\\;\\mathrm{MO}\\;}\\ \\text{4d TFT}({}^LG)$",
        "$Q=uQ_\\ell+vQ_r,\\qquad u,v\\in\\C$",
    ],
    pitfalls=[
        "它不是 Chern–Simons 的四维版本：CS 是三维 TFT，4d TFT 的规范场是无质量玻色场。",
        "『拓扑扭化』改变了理论的场内容（引入鬼场、改变旋量），不能当成普通 SYM 直接套用。",
        "论文不展开这个理论的作用量，只引用 [20]（Kapustin–Witten），所以本卡只描述结构。",
    ],
    related=[
        "kap10/concept/montonen-olive-duality",
        "kap10/concept/geometric-langlands-twist-family",
        "kap10/concept/mo-implies-geometric-langlands",
        "kap10/concept/three-categories-gl",
    ],
    source=src(16, "§4.1 电磁对偶与拓扑规范理论",
               "Electric-magnetic duality is well known to be a symmetry of the U(1) gauge theory both on the classical and quantum levels.",
               "ch-04.tex", 103, 107, "扩展 TFT 的第二个应用：四维规范理论"),
    provenance="据底本 §4.1（印 16）改写；ggl20 的 gl-twisted-theory 与本卡同题，本卡补入 $\\CP^1$ 族与 $t$ 的变换。",
))

CONCEPTS.append(dict(
    slug="montonen-olive-duality",
    track="§4.1",
    title="Montonen–Olive 对偶",
    aliases=["MO 对偶", "Montonen-Olive", "电磁对偶的推广"],
    summary=("Montonen–Olive 对偶断言规范群为 $G$ 与 $^LG$ 的四维规范理论等价，它把电磁对偶从 $U(1)$ 推广到"
             "非阿贝尔群：基本粒子与磁单极互换。论文把它作为整个几何 Langlands 对偶的物理源头，"
             "并强调：虽有大量局部验证，一般证明仍缺失。"),
    question="Montonen–Olive 对偶为什么能推出几何 Langlands 对偶？",
    definition={
        "text": ("Montonen–Olive 对偶是四维 $\\mathcal{N}=4$ 超对称规范理论的强弱对偶：规范群 $G$ 的理论与"
                 "对偶群 $^LG$ 的理论在耦合常数互为倒数时给出相同的物理，基本表示与磁单极表示互换。"
                 "在拓扑扭化后它成为两个四维 TFT 的等价，进而给出沿曲面约化所得二维 TFT 的膜范畴等价。"),
        "notation": "$G\\leftrightarrow{}^LG$；$g\\leftrightarrow 1/g$（强弱对偶）；扭化参数 $t$ 同时变换。",
    },
    key_points=[
        "论文明确说：『有许多计算验证了 MO 猜想的某些推论，但没有一般证明』——引用时必须保留这一保留。",
        "MO 对偶不只换群，还作用在扭化参数 $t$ 上（§4.2 开头）：这是本文相对经典陈述的新增内容。",
        "它给出两个方向的应用：把 MO 的扭化版本化为 3-范畴等价（§5），以及化为曲面上的范畴等价（§4.2）。",
        "在 $t=i$ 与 $t=1$ 两个特殊点，两个理论分别退化为 B-模型与 A-模型，这就是几何 Langlands 对偶的两侧。",
        "它也是 SY02-37 的主题；本报告给出它的『范畴化』版本。",
    ],
    formulas=[
        "$\\text{4d TFT}(G,t)\\;\\simeq\\;\\text{4d TFT}({}^LG,\\sigma(t))$",
        "$\\mathcal{F}(G,i,S^1)\\;\\simeq\\;\\mathcal{F}({}^LG,1,S^1)$（刚性编织幺半 2-范畴等价，§5）",
    ],
    pitfalls=[
        "MO 对偶是猜想而非定理（论文原话），不要在引用时把它当成已证事实。",
        "它不等于 S-对偶：S-对偶是同一理论的耦合常数变换，MO 对偶还要求两个不同的规范群配对。",
        "论文讨论的是拓扑扭化后的版本，与原始 $\\mathcal{N}=4$ SYM 的 MO 猜想不是逐字相同。",
    ],
    related=[
        "kap10/concept/four-dimensional-topological-gauge-theory",
        "kap10/concept/mo-implies-geometric-langlands",
        "kap10/concept/geometric-langlands-program",
        "kap10/deriv/montonen-olive-parameter-map",
        "kap10/concept/three-categories-gl",
    ],
    source=src(16, "§4.1（MO 猜想的地位）",
               "There are many computations verifying particular implications of the Montonen-Olive conjecture, but no general proof.",
               "ch-04.tex", 105, 107, "MO 与几何 Langlands 对偶的关系"),
    provenance="据底本 §4.1（印 16）改写；ggl20 的 montonen-olive-duality 与本卡同题，本卡补入『无一般证明』的保留。",
))

CONCEPTS.append(dict(
    slug="geometric-langlands-twist-family",
    track="§4.2",
    title="GL-扭化族 $\\mathcal{F}(G,t,C)$",
    aliases=["GL-twisted", "扭化族", "F(G,t,C)"],
    summary=("对四维拓扑规范理论的扭化参数取 $Q=uQ_\\ell+vQ_r$ 的线性组合族，整体归一化后参数落在 $\\CP^1$ 上，"
             "记作 $t$。把四维理论沿曲面 $C$ 做 KK 约化，就得到一族二维 TFT，其膜范畴记作 "
             "$\\mathcal{F}(G,t,C)$；它们以 $t$ 为参数，$t=i$ 与 $t=1$ 是其中的两个特殊点。"),
    question="扭化参数 $t$ 到底是什么？为什么取 $\\CP^1$ 而不是 $\\C$？",
    definition={
        "text": ("四维拓扑规范理论的扭化由超荷 $Q=uQ_\\ell+vQ_r$（$u,v\\in\\C$）给出。对 $Q$ 的整体归一化不影响理论，"
                 "故参数空间是 $(u:v)\\in\\CP^1$，记作 $t$。沿闭合黎曼面 $C$ 做 KK 约化得到二维 TFT，"
                 "其膜范畴记作 $\\mathcal{F}(G,t,C)$。"),
        "notation": "$t=(u:v)\\in\\CP^1$；$\\mathcal{F}(G,t,C)$：沿 $C$ 约化所得二维 TFT 的膜范畴；$t=i$：B-模型；$t=1$：A-模型。",
    },
    key_points=[
        "参数空间是 $\\CP^1$ 而不是 $\\C$：整体归一化不改变理论，这是射影化。",
        "两个特殊点：$t=i$ 时约化得到 $G_\\C$-等变的 B-模型，$t=1$ 时得到 A-模型（Fukaya–Floer 一侧）。",
        "MO 对偶作用在这个族上：$\\mathcal{F}(G,t,C)\\simeq\\mathcal{F}({}^LG,t',C)$，其中 $t'$ 是 $t$ 在对偶下的像。",
        "它把几何 Langlands 对偶写成族在两点取值的等价：$\\mathcal{F}(G,i,C)\\simeq\\mathcal{F}({}^LG,1,C)$。",
        "族的存在说明对偶不是单点陈述，而是 $\\CP^1$ 上的整体结构——这是本文相对经典 GL 陈述的加强。",
    ],
    formulas=[
        "$Q=uQ_\\ell+vQ_r,\\quad (u:v)\\in\\CP^1,\\quad t=(u:v)$",
        "$\\mathcal{F}(G,t,C)$：$\\mathrm{KK}$ 约化后二维 TFT 的膜范畴",
    ],
    pitfalls=[
        "不要把 $t$ 理解为耦合常数：它是扭化参数（拓扑旋量的选择），与 $\\mathcal{N}=4$ 的复耦合 $\\tau$ 不是一回事。",
        "$t=i$ 对应 B-模型、$t=1$ 对应 A-模型这一对应关系依赖论文的归一化约定，换约定会交换两者。",
        "族 $\\mathcal{F}(G,t,C)$ 只对闭合曲面 $C$ 定义得清楚；带边界的版本要另行处理。",
    ],
    related=[
        "kap10/concept/four-dimensional-topological-gauge-theory",
        "kap10/concept/montonen-olive-duality",
        "kap10/concept/geometric-langlands-program",
        "kap10/concept/fukaya-floer-category",
    ],
    source=src(17, "§4.2（MO 作用在 $t$ 上）",
               "It turns out that Montonen-Olive duality not only replaces G with LG but also acts on the parameter t [20].",
               "ch-05.tex", 2, 4, "扭化参数 $t$ 与 MO 对偶的作用"),
    provenance="据底本 §4.1 末与 §4.2 开头（印 16–17）改写；ggl20 的 gl-twist-family 与本卡同题，本卡补入 $\\CP^1$ 的参数化。",
))

CONCEPTS.append(dict(
    slug="mo-implies-geometric-langlands",
    track="§4.2",
    title="由 Montonen–Olive 对偶推出几何 Langlands 对偶",
    aliases=["MO ⇒ GL", "几何 Langlands 的物理推导"],
    summary=("把四维拓扑规范理论沿曲面 $C$ 约化，Montonen–Olive 对偶就变成二维 TFT 的膜范畴等价："
             "$\\mathcal{F}(G,i,C)\\simeq\\mathcal{F}({}^LG,1,C)$。这一步是全文的核心论证，"
             "它把物理上的电磁对偶翻译成几何 Langlands 对偶的范畴陈述。"),
    question="四维的对偶怎样变成二维的范畴等价？",
    definition={
        "text": ("Montonen–Olive 对偶把 $G$ 的四维 TFT 与 $^LG$ 的四维 TFT 等同。沿同一曲面 $C$ 做 KK 约化，"
                 "两边分别得到二维 TFT，其膜范畴应等价：$\\mathcal{F}(G,t,C)\\simeq\\mathcal{F}({}^LG,t',C)$。"
                 "取 $t=i$ 与 $t'=1$，即得几何 Langlands 对偶的范畴形式。"),
        "notation": "$\\mathcal{F}(G,i,C)$：B-模型一侧；$\\mathcal{F}({}^LG,1,C)$：A-模型（Fukaya–Floer）一侧。",
    },
    key_points=[
        "论证的关键是『对偶 + 约化可交换』：先对偶后约化 $=$ 先约化后对偶。",
        "$t=i$ 一侧给出 $G_\\C$ 等变的 B-模型，其膜范畴是 $\\mathcal{M}_{\\mathrm{flat}}(G_\\C,C)$ 上凝聚层的导出范畴。",
        "$t=1$ 一侧给出 A-模型，其膜范畴是 $\\mathcal{M}^{\\mathrm{symp}}_{\\mathrm{flat}}({}^LG_\\C,C)$ 的 Fukaya–Floer 范畴。",
        "于是 MO 对偶蕴含：$\\mathcal{M}_{\\mathrm{flat}}(G_\\C,C)$ 上凝聚层的导出范畴与上述 Fukaya–Floer 范畴等价。",
        "论文随即指出：GL 对偶的通常陈述『略有不同』——它用 $D$-模模叠上的导出范畴取代 Fukaya–Floer 范畴。",
    ],
    formulas=[
        "$\\mathcal{F}(G,t,C)\\;\\simeq\\;\\mathcal{F}({}^LG,t',C)$（MO 的二维化）",
        "$\\mathcal{F}(G,i,C)\\;\\simeq\\;\\mathcal{F}({}^LG,1,C)$（$t=i$ 与 $t'=1$）",
        "$D^b_{\\Coh}\\big(\\mathcal{M}_{\\mathrm{flat}}(G_\\C,C)\\big)\\;\\simeq\\;\\mathrm{Fukaya\\text{-}Floer}\\big(\\mathcal{M}^{\\mathrm{symp}}_{\\mathrm{flat}}({}^LG_\\C,C)\\big)$",
    ],
    pitfalls=[
        "『等价』发生在范畴层面，不是向量空间层面：不要把它读成某个上同调群的同构。",
        "论文明确说这一步蕴含的是 GL 对偶的『范畴版本』，与文献中 $D$-模版本的陈述不完全相同。",
        "推导本身依赖 MO 猜想，因此结论的地位不高于 MO 猜想。",
    ],
    related=[
        "kap10/concept/montonen-olive-duality",
        "kap10/concept/geometric-langlands-program",
        "kap10/concept/fukaya-floer-category",
        "kap10/concept/geometric-langlands-twist-family",
        "kap10/deriv/montonen-olive-parameter-map",
    ],
    source=src(17, "§4.2（MO 蕴含 GL）",
               "Thus Montonen-Olive duality implies that the derived category of coherent sheaves on Mflat(GC, C) is equivalent to the Fukaya-Floer category of Msymp flat (LGC, C).",
               "ch-05.tex", 8, 10, "MO 对偶推出的范畴等价"),
    provenance="据底本 §4.2（印 17）改写；ggl20 的 glc-from-extended-tft 覆盖相邻内容，本卡专讲推导链。",
))

CONCEPTS.append(dict(
    slug="fukaya-floer-category",
    track="§4.2",
    title="Fukaya–Floer 范畴与 A-模型一侧",
    aliases=["Fukaya-Floer", "A-模型", "Fukaya 范畴", "D-模一侧"],
    summary=("Fukaya–Floer 范畴是以辛流形的 Lagrange 子流形为对象、Floer 上同调为态射空间的 $A_\\infty$-范畴。"
             "在几何 Langlands 对偶里它出现在 $t=1$ 的 A-模型一侧；而文献中 GL 对偶的通常陈述则改用"
             "$D$-模模叠上的导出范畴，两者『略有不同』。"),
    question="几何 Langlands 对偶的两侧到底是什么范畴？",
    definition={
        "text": ("对辛流形 $(M,\\omega)$，Fukaya–Floer 范畴的对象是 Lagrange 子流形（带附加数据），"
                 "态射空间由横截交点的 Floer 复形给出，$A_\\infty$ 结构来自伪全纯圆盘的计数。"
                 "在本文中 $M=\\mathcal{M}^{\\mathrm{symp}}_{\\mathrm{flat}}({}^LG_\\C,C)$，即平坦联络模空间的辛结构版本。"),
        "notation": "$\\mathcal{M}^{\\mathrm{symp}}_{\\mathrm{flat}}({}^LG_\\C,C)$：A-模型一侧的靶；Floer 复形；$A_\\infty$ 结构。",
    },
    key_points=[
        "论文把它与 B-模型一侧并列：$\\mathcal{F}({}^LG,1,C)$ 是 Fukaya–Floer 范畴（$t=1$，A-模型）。",
        "GL 对偶的『通常陈述』不用它，而用 $^LG_\\C$ 全纯丛模叠上的 $D$-模导出范畴；论文说这『涉及的不是很清楚是否等价』。",
        "A-模型一侧的几何依赖辛形式，$\\Omega$ 与 Kähler 形式都要用上，这与 B-模型只依赖复结构形成对照。",
        "论文对 $D$-模版本只引用 [20]，没有展开，所以本卡不补细节。",
        "在 $S^1$ 上约化时（§4.2 末），$t=1$ 的三维 TFT 尚未被彻底研究，其对象『似乎是 $T^*G$ 的 Fukaya–Floer 范畴的 $G$-等变版本』。",
    ],
    formulas=[
        "$\\mathrm{Ob}=\\{\\text{Lagrange 子流形}\\}$，$\\mathrm{Hom}(L_1,L_2)=HF^\\bullet(L_1,L_2)$",
        "$\\mathcal{F}({}^LG,1,C)=\\mathrm{Fukaya\\text{-}Floer}\\big(\\mathcal{M}^{\\mathrm{symp}}_{\\mathrm{flat}}({}^LG_\\C,C)\\big)$",
    ],
    pitfalls=[
        "Fukaya–Floer 范畴的严格定义需要横截性/扰动技术，论文只把它当作已知对象引用。",
        "A-模型与 B-模型的『$t$ 值』对应依赖约定：本卡按论文正文（$t=1$ 为 A-模型）。",
        "不要把 $\\mathcal{M}^{\\mathrm{symp}}_{\\mathrm{flat}}$ 与 $\\mathcal{M}_{\\mathrm{flat}}$ 混同：前者带辛结构，后者只带复结构。",
    ],
    related=[
        "kap10/concept/mo-implies-geometric-langlands",
        "kap10/concept/geometric-langlands-program",
        "kap10/concept/geometric-langlands-twist-family",
        "kap10/concept/complex-lagrangian-brane",
    ],
    source=src(17, "§4.2（GL 对偶的通常陈述）",
               "Instead of the Fukaya-Floer category of Msymp flat (LGC, C) it involves the derived category of D-modules over the moduli stack of holomorphic LGC-bundles over C.",
               "ch-05.tex", 18, 18, "GL 对偶通常陈述用 D-模取代 Fukaya–Floer"),
    provenance="据底本 §4.2（印 17）改写；ggl20 无单卡；本卡把 A-模型一侧与 D-模版本的差异写清。",
))

CONCEPTS.append(dict(
    slug="rigid-braided-monoidal-2category",
    track="§5",
    title="刚性编织幺半 2-范畴 $\\mathcal{F}(G,t,S^1)$",
    aliases=["刚性编织幺半 2-范畴", "rigid braided monoidal", "F(G,t,S^1)"],
    summary=("四维拓扑规范理论配给圆周 $S^1$ 的 2-范畴 $\\mathcal{F}(G,t,S^1)$ 被预期具有刚性编织幺半结构："
             "幺半来自『裤子』配边，单位对象来自『杯子』配边，刚性来自两个『水管接头』配边。"
             "Montonen–Olive 对偶因此可以写成这两个 2-范畴作为刚性编织幺半 2-范畴的等价。"),
    question="为什么 $S^1$ 上的 2-范畴带编织幺半结构而不是对称幺半结构？",
    definition={
        "text": ("$\\mathcal{F}(G,t,S^1)$ 是四维 TFT 沿圆周约化得到的 2-范畴（边界条件的 2-范畴）。"
                 "它带有幺半结构（来自从 $S^1\\sqcup S^1$ 到 $S^1$ 的『裤子』配边）、单位对象（来自从空到 $S^1$ 的『杯子』配边），"
                 "以及刚性（来自两个方向的『水管接头』配边），且结构是编织的而非对称的。"),
        "notation": "$\\mathcal{F}(G,t,S^1)$；裤子（pants）、杯子（cup）、向下/向上的水管接头（plumbing fixture）；$e$、$\\iota$：两个 2-函子。",
    },
    key_points=[
        "论文把幺半结构、单位对象、刚性分别归因于图 9 的四类基本配边，这是『2-范畴的结构来自配边』的范例。",
        "编织而非对称：因为约化后的法向余维是 2（见幺半 $k$-范畴卡），交换两次只能给出编织同构。",
        "刚性意味着每个对象有对偶，这由两个方向的水管接头配边给出，满足相应的兼容性条件。",
        "MO 对偶的精确陈述：$\\mathcal{F}(G,i,S^1)$ 与 $\\mathcal{F}({}^LG,1,S^1)$ 作为刚性编织幺半 2-范畴等价。",
        "论文指出这些 2-函子要满足各种兼容性条件，其来源是『同一个 2 维流形可以用这四块以多种方式粘成』。",
    ],
    formulas=[
        "$\\mathcal{F}(G,i,S^1)\\;\\simeq\\;\\mathcal{F}({}^LG,1,S^1)\\quad(\\text{刚性编织幺半 }2\\text{-范畴})$",
        "$S^1\\sqcup S^1\\to S^1$（裤子）：幺半结构；$\\emptyset\\to S^1$（杯子）：单位对象",
    ],
    pitfalls=[
        "刚性不是『每个态射可逆』：它指每个对象有左/右对偶，伴随于相应的 2-函子。",
        "编织幺半 2-范畴的严格定义在文献中并不唯一，论文 §2.3 已提示这一点。",
        "不要把 $\\mathcal{F}(G,t,S^1)$ 与 $\\mathcal{F}(G,t,C)$（曲面情形）混淆：前者是圆周，后者是任意闭曲面。",
    ],
    related=[
        "kap10/concept/monoidal-k-category",
        "kap10/concept/geometric-langlands-twist-family",
        "kap10/concept/montonen-olive-duality",
        "kap10/concept/three-categories-gl",
    ],
    source=src(19, "§5（$\\mathcal{F}(G,t,S^1)$ 的刚性编织幺半结构）",
               "Further, the 2-category F(G, t, S1) is expected to be rigid, i.e.",
               "ch-06.tex", 8, 8, "2-范畴的刚性预期与四类基本配边"),
    provenance="据底本 §5（印 19）改写；ggl20 无单卡；本卡把配边—结构的对应单列。",
))

CONCEPTS.append(dict(
    slug="infinity-n-category",
    track="§5",
    title="$\\infty$-范畴与扩展 TFT 的严格化",
    aliases=["(∞,n)-范畴", "无穷范畴", "Lurie"],
    summary=("论文 §5 指出：扩展拓扑场论的正确数学形式体系似应由 J. Lurie 发展的 $(\\infty,n)$-范畴理论提供，"
             "更确切地说是其线性情形——$n$-态射的集合具有微分分次向量空间的结构。"
             "问题是：$(\\infty,n)$-范畴的定义是否抓住了物理上期望的融合性质。"),
    question="为什么扩展 TFT 需要 $(\\infty,n)$-范畴，而不是普通的 $n$-范畴？",
    definition={
        "text": ("$(\\infty,n)$-范畴是 $n$-范畴的弱化版本：所有 $k$-态射（包括 $k>n$ 的）都只要求可逆到同伦意义，"
                 "且合成只在同伦意义下结合。扩展 $n$ 维 TFT 应给 $k$ 维闭流形配一个线性 $(\\infty,n-k-1)$-范畴，"
                 "而状态射空间带微分分次结构。"),
        "notation": "$(\\infty,n)$-范畴；线性版本：态射空间是 dg 向量空间；对象 $=$ 边界条件，$k$-态射 $=$ 余维 $k$ 的变界算子。",
    },
    key_points=[
        "论文的定位很谨慎：『似应由』（seems to be provided by）而不是『就是』，且只取线性情形。",
        "物理上期望的融合性质（$k$-态射的合成来自余维 $k$ 子流形上算子的融合）是否能由抽象定义抓住，是论文提出的开放问题。",
        "线性的来源是量子力学：态空间是（分次的）向量空间（原注 10）。",
        "$n$ 维 TFT 对应 $(\\infty,n-1)$-范畴：对象是边界条件，$1$-态射是余维 1 变界算子，依此类推。",
        "论文把它与 §2.3 的『$k$ 维缺陷构成 $k$-范畴』对照：前者是公理化方案，后者是物理来源。",
    ],
    formulas=[
        "$n\\text{ 维 TFT}\\;\\longleftrightarrow\\;\\text{线性 }(\\infty,n-1)\\text{-范畴}$",
        "$k\\text{-态射}=\\text{支撑在边界余维 }k\\text{ 子流形上的算子}$",
    ],
    pitfalls=[
        "$(\\infty,n)$-范畴不是『$n$-范畴取极限』：弱化的是结合律与单位律本身（相干数据），不是对象。",
        "论文只讨论线性情形，不要把它推广到一般（非线性）$(\\infty,n)$-范畴。",
        "『物理期望的融合性质』与『抽象定义』是否一致，论文明确说尚不清楚，不能当作已知。",
    ],
    related=[
        "kap10/concept/atiyah-axioms",
        "kap10/concept/monoidal-k-category",
        "kap10/concept/defect",
        "kap10/concept/extended-tft",
    ],
    source=src(19, "§5（开放问题：$(\\infty,n)$-范畴）",
               "One categorical level down, it would be very interesting to study the rich",
               "ch-06.tex", 4, 4, "(∞,n)-范畴作为扩展 TFT 的形式体系"),
    provenance="据底本 §5（印 18–19）改写；ggl20 无单卡；本卡把『线性』与『融合性质』两条要点单列。",
))

CONCEPTS.append(dict(
    slug="three-categories-gl",
    track="§5",
    title="几何 Langlands 对偶的 3-范畴陈述",
    aliases=["3-范畴等价", "3-category", "MO 的最强陈述"],
    summary=("Montonen–Olive 猜想的拓扑扭化版本所蕴含的最强陈述，是规范群为 $G$ 与 $^LG$ 的四维拓扑规范理论"
             "配给一个点的 3-范畴之间的等价。物理上这些是边界条件的 3-范畴；论文指出我们距离理解这个"
             "3-范畴的本性还很远，但已有一些边界条件的例子被构造出来。"),
    question="为什么 MO 对偶的『最强陈述』是 3-范畴等价？",
    definition={
        "text": ("对四维 TFT，扩展 TFT 的公理要求它给一个点配一个 3-范畴（边界条件的 3-范畴：对象是边界条件，"
                 "1-态射是边界上的变界算子，依此类推）。MO 对偶的扭化版本断言 $G$ 与 $^LG$ 的两个四维 TFT 的"
                 "3-范畴等价。这是比『曲面上的范畴等价』更强的陈述，因为曲面情形可由 3-范畴求值得到。"),
        "notation": "$3$-范畴；边界条件 $\\mapsto$ 对象；余维 1 的变界算子 $\\mapsto$ 1-态射；[14, 15] 构造的例子。",
    },
    key_points=[
        "强度排序：3-范畴等价 $\\Rightarrow$ 曲面上的范畴等价 $\\Rightarrow$ 通常的几何 Langlands 陈述。",
        "论文说『我们距离理解这个 3-范畴的本性还很远』——这是对现状的明确判断，引用时不要夸大。",
        "极大超对称规范理论及其 MO 对偶的边界条件已有例子（[14, 15]），但远未系统化。",
        "3-范畴作为『边界条件的 3-范畴』，其对象/1-态射/2-态射/3-态射分别对应边界条件、线算子、面算子、点算子。",
        "论文把这条陈述放在 §5『开放问题』，而不是作为已建立的结论。",
    ],
    formulas=[
        "$3\\text{-范畴}(G)\\;\\simeq\\;3\\text{-范畴}({}^LG)$（MO 的扭化版本）",
    ],
    pitfalls=[
        "3-范畴的严格定义本身仍不成熟（论文 §5 已在讨论 $(\\infty,n)$-范畴），所以『等价』的精确含义尚待澄清。",
        "不要把它与 2-范畴 $\\mathcal{F}(G,t,S^1)$ 的等价混为一谈：后者是前者的一个求值结果。",
        "边界条件的例子（[14, 15]）只覆盖极大超对称情形，不是一般 $G$ 的证明。",
    ],
    related=[
        "kap10/concept/montonen-olive-duality",
        "kap10/concept/geometric-langlands-program",
        "kap10/concept/rigid-braided-monoidal-2category",
        "kap10/concept/infinity-n-category",
        "kap10/deriv/three-categories-gl-derivation",
    ],
    source=src(19, "§5（MO 的最强陈述）",
               "The most powerful statement implied by the topologically twisted version of the Montonen-Olive conjecture is the equivalence of 3-categories",
               "ch-06.tex", 6, 6, "3-范畴等价作为最强陈述"),
    provenance="据底本 §5（印 19）改写；ggl20 的 three-category-to-glc 与本卡同题，本卡补入强度排序。",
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
