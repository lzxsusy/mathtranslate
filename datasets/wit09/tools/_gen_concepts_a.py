#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""wit09 概念卡 A 组（§1 引论，pp.1–6，9 张）。

运行：python datasets/wit09/tools/_gen_concepts_a.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _gen_common import emit, source  # noqa: E402

CARDS = [
    {
        "id": "wit09/concept/dual-group",
        "type": "concept",
        "track": "§1",
        "title": "对偶群与环面同态的对调",
        "aliases": ["对偶群", "Langlands 对偶群", "Goddard-Nuyts-Olive 对偶", "dual group"],
        "summary": "Langlands 对偶把一个单 Lie 群 $G$ 与它的对偶群 $G^\\vee$ 配对，而两者极大环面之间的基本关系是 $\\Hom(T^\\vee,U(1))=\\Hom(U(1),T)$：它把 $T^\\vee$ 的整权格与 $T$ 的整余权格对调。Witten 用这条等式作为全文的起点，因为几何 Langlands 的每一条陈述要交换的正是这套环面数据。",
        "question": "「对偶群」对偶的到底是哪一步？为什么一条关于环面同态的等式就足以定下 $G$ 与 $G^\\vee$ 的对应？",
        "definition": {
            "text": "设 $G$ 是紧单 Lie 群，$T\\subset G$ 是极大环面。$G$ 的 Langlands（Goddard-Nuyts-Olive）对偶群 $G^\\vee$ 是这样一个紧单 Lie 群：它的极大环面 $T^\\vee$ 满足 $\\Hom(T^\\vee,U(1))=\\Hom(U(1),T)$，并且两者的根系/权格互为对偶、Weyl 群相同。",
            "notation": "$T$、$T^\\vee$：各自极大环面；$\\Hom(U(1),T)$ 是 $T$ 的整余权格 $X_*(T)$；$\\Hom(T^\\vee,U(1))$ 是 $T^\\vee$ 的整权格 $X^*(T^\\vee)$。",
        },
        "key_points": [
            "等式两边都是「与 $U(1)$ 之间的同态群」，它交换的不是两个环面本身，而是权格与余权格：$X^*(T^\\vee)=X_*(T)$。",
            "模去单 Lie 群的标准事实（根系与权格对偶、Weyl 群相同、单根长度比取倒数），这条关系把 $G$ 与 $G^\\vee$ 的对应完全定死，因此原文说它「定义」了对应。",
            "物理一侧要从紧群换成复化：原文括注说明规范理论从紧 $G$ 出发，但一当对上几何 Langlands 的标准陈述，$G$ 就换成 $G_{\\C}$。",
            "自对偶与例外：$SU(N)$ 自对偶，$Sp(2n)$ 与 $SO(2n+1)$ 互换，$G_2$ 自对偶；这些正是下文「$G^\\vee=SU(N)$ 例子」所依赖的事实。",
        ],
        "formulas": [
            r"$\Hom(T^\vee,U(1))=\Hom(U(1),T)$",
            r"$\Hom(U(1),T)=X_*(T)$，$\Hom(T^\vee,U(1))=X^*(T^\vee)$",
        ],
        "pitfalls": [
            "不要把这条等式读成「$T$ 与 $T^\\vee$ 同构」：它说的是两个同态群同构，而环面本身方向相反（一个收、一个发）。",
            "对偶群不是「同一个群的另一个实形式」：$SU(2)$ 自对偶容易让人误以为对偶是恒等，但 $Sp(2n)\\leftrightarrow SO(2n+1)$ 立刻说明不是。",
        ],
        "related": [
            "wit09/concept/hecke-modification",
            "wit09/concept/principal-sl2",
            "wit09/deriv/dual-torus-hom",
        ],
        "sources": [
            source("§1 引论（1.1 对偶群）", 1,
                   "the basic relation between them is that",
                   "ch-01.tex", 19, 22, "极大环面之间的基本关系"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §1.1（印 1）与式 (1.1) 改写；ggl09 无对应卡（旧集从 Nahm 方程起讲）。",
    },
    {
        "id": "wit09/concept/hecke-modification",
        "type": "concept",
        "track": "§1",
        "title": "Hecke 修正",
        "aliases": ["Hecke 修正", "Hecke modification", "Hecke 修改"],
        "summary": "在 Riemann 面 $C$ 上取定全纯 $G_{\\C}$-丛 $E_0$ 与点 $p$，$E_0$ 在 $p$ 的 Hecke 修正是另一个全纯丛 $E\\to C$，连同 $C\\setminus\\{p\\}$ 上与 $E_0$ 的同构。这个同构在 $p$ 处允许「跳」，跳法由同态 $\\rho:U(1)\\to G$ 的型刻画，因此 Hecke 修正的模空间成为几何 Langlands 一侧的几何对象。",
        "question": "Hecke 修正与普通的丛同构差在哪里？「型为 $\\rho$」这个型标号是从哪里来的？",
        "definition": {
            "text": "设 $C$ 是 Riemann 面，$p\\in C$，$E_0\\to C$ 是 $G_{\\C}$-丛。$E_0$ 在 $p$ 的 Hecke 修正是二元组 $(E,\\phi)$，其中 $E\\to C$ 是全纯 $G_{\\C}$-丛，$\\phi:E|_{C\\setminus\\{p\\}}\\to E_0|_{C\\setminus\\{p\\}}$ 是同构；在 $p$ 附近 $E$ 与 $E_0$ 可以不同，差别由 $\\rho:U(1)\\to G$ 给出。",
            "notation": "$\\rho:U(1)\\to T\\subset G$ 由对偶表示 $R^\\vee$ 决定；$\\NN(\\rho)$ 是型为 $\\rho$ 的 Hecke 修正的模空间；$\\bar\\NN(\\rho)$ 是其紧化。",
        },
        "key_points": [
            "对平凡丛 $E_0$ 在 $p$ 的 Hecke 修正，等价于给一个全纯 $G_{\\C}$-丛 $E\\to\\CP^1$ 并在 $\\CP^1\\setminus\\{p\\}$ 上平凡化；原文明说这就是「平凡的 $G_{\\C}$ 丛在 $p$ 的 Hecke 修正」。",
            "型 $\\rho$ 不是 Hecke 修正的一部分，而是它的标号：同一个模空间按最高权分拆成 $\\NN(\\rho)$ 这些分支，$\\rho$ 由对偶表示 $R^\\vee$ 定。",
            "把 $\\rho$ 复化得到 $\\tilde\\rho:\\C^*\\to G_{\\C}$，于是 Hecke 修正可以用 clutching function 显式造出来；原文脚注 1 特别说明这在例子里成立而一般并不成立。",
            "在规范理论一侧，Hecke 修正不是手工对象：它就是三维 Bogomolny 方程在跨过奇点 $w=c\\times r$ 时全纯型发生的跳变（见 §2.4–2.5）。",
        ],
        "formulas": [
            r"$E|_{C\setminus\{p\}}\;\xrightarrow{\ \phi\ }\;E_0|_{C\setminus\{p\}}$",
            r"$\NN(\rho)=\{\text{型为 }\rho\text{ 的 Hecke 修正}\}/\text{同构}$",
        ],
        "pitfalls": [
            "不要把 Hecke 修正当成「换个丛」：同构只在 $C\\setminus\\{p\\}$ 上给，$p$ 处的跳才是内容。",
            "型 $\\rho$ 与表示 $R^\\vee$ 不是一回事：$\\rho$ 是 $U(1)\\to G$ 的同态，$R^\\vee$ 是 $G^\\vee$ 的表示，原文通过「对偶表示」把两者配对。",
        ],
        "related": [
            "wit09/concept/dual-group",
            "wit09/concept/schubert-cell",
            "wit09/concept/physical-states-ba",
        ],
        "sources": [
            source("§1.1–1.2 例：平凡丛的 Hecke 修正", 2,
                   "By definition, such a Hecke modification is simply a holomorphic",
                   "ch-01.tex", 31, 35, "Hecke 修正的定义与平凡丛例子"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §1.1 末与 §1.2（印 2）改写；$\\tilde\\rho$ 的说明取自原注 1（印 3）。",
    },
    {
        "id": "wit09/concept/schubert-cell",
        "type": "concept",
        "track": "§1",
        "title": "$\\NN(\\rho)$ 作为仿射 Grassmannian 的 Schubert 胞腔",
        "aliases": ["Schubert 胞腔", "仿射 Grassmannian", "Schubert 闭链", "Schubert cell"],
        "summary": "型为 $\\rho$ 的 Hecke 修正的模空间 $\\NN(\\rho)$ 是仿射 Grassmannian 中的 Schubert 胞腔，其紧化 $\\bar\\NN(\\rho)$ 是同一 Grassmannian 中的 Schubert 闭链。紧化在三维 Bogomolny 方程的语言里对应单极子冒泡，这正是把几何对象与规范理论解空间接起来的地方。",
        "question": "Hecke 修正的模空间为什么能认成 Schubert 胞腔？紧化又是怎么在规范理论里实现的？",
        "definition": {
            "text": "$\\NN(\\rho)$ 取为 $\\CP^1$ 上平凡丛的型 $\\rho$ Hecke 修正的模空间。按原文，它在仿射 Grassmannian 中是一个 Schubert 胞腔；$\\bar\\NN(\\rho)$ 把允许的跳变放宽到最高权「更小」的表示，是相应的 Schubert 闭链。",
            "notation": "$\\NN(\\rho)$：Schubert 胞腔；$\\bar\\NN(\\rho)$：Schubert 闭链；$R^\\vee$：决定型 $\\rho$ 的对偶表示。",
        },
        "key_points": [
            "要紧的不是 Grassmannian 的构造细节，而是两个模空间（Hecke 修正、Bogomolny 解）落在同一个 Schubert 对象上：§2.5 才会把后者算成前者。",
            "紧化不添加抽象点，而是允许 Hecke 修正的最高权比 $R^\\vee$ 的「更小」；原文用「更小」加引号，因为比较的是权格中的序。",
            "当 $R^\\vee$ 是 minuscule 表示时无需紧化：原文例子 $R^\\vee$ 取 $SL(N,\\C)$ 的自然表示，此时 $\\NN(\\rho)=\\CP^{N-1}$ 已经紧。",
            "紧化在三维图像中是单极子冒泡：一坨能量缩成一点，这与四维的瞬子冒泡类似，但只能发生在 't Hooft 算子的位置。",
        ],
        "formulas": [
            r"$\NN(\rho)\ \subset\ \text{仿射 Grassmannian}$",
            r"$R^\vee\ \text{minuscule}\ \Longrightarrow\ \NN(\rho)=\CP^{N-1}\ \text{（已紧）}$",
        ],
        "pitfalls": [
            "不要以为紧化只是技术性的完备化：它改变了允许的权，因此 $\\bar\\NN(\\rho)$ 的上同调与 $\\NN(\\rho)$ 的不同，原文明说 $v_i$ 在 $\\bar\\NN(\\rho)$ 上为零而 $x_i$ 不为零。",
            "minuscule 是特例而不是通例：原文特意点出这个例子里不需要紧化，正是为了提醒一般情形需要。",
        ],
        "related": [
            "wit09/concept/hecke-modification",
            "wit09/concept/physical-states-ba",
            "wit09/deriv/monopole-bubbling-reduces-weight",
        ],
        "sources": [
            source("§1.2 例：$\\NN(\\rho)$ 与 $\\bar\\NN(\\rho)$", 3,
                   "is known as a Schubert cell in the affine Grassmannian",
                   "ch-01.tex", 51, 56, "$\\NN(\\rho)$ 是 Schubert 胞腔、$\\bar\\NN(\\rho)$ 是 Schubert 闭链"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §1.2（印 3）改写；minuscule 与不需紧化的事实见同页；冒泡见 §1.2 与 §2.5。",
    },
    {
        "id": "wit09/concept/principal-sl2",
        "type": "concept",
        "track": "§1",
        "title": "主 $\\SL_2$ 与上同调的次数分级",
        "aliases": ["主 SL2", "principal SL2", "principal $SL_2$", "次数分级"],
        "summary": "把 $\\NN(\\rho)$ 的上同调按次数重标度成以零对称为中心的分级，就得到一个对角矩阵 $h$，它的本征值恰是这些次数；$h$ 正是主 $\\SL_2$ 子群的极大环面生成元。于是「上同调按次数分级」与「$G^\\vee$ 表示上主 $\\SL_2$ 的作用」是同一件事，这是全文要解释的反常现象。",
        "question": "为什么一个纯粹来自上同调次数的分级，会等于某个 Lie 代数元素在表示上的作用？",
        "definition": {
            "text": "对 $G^\\vee=SL(N,\\C)$ 的自然表示，$\\NN(\\rho)=\\CP^{N-1}$ 的上同调生成元次数为 $0,2,4,\\dots,2N-2$；把次数平移 $-(N-1)$ 使它们对称分布在零两侧，则这些次数可以对角化成一个矩阵 $h=\\mathrm{diag}(N-1,N-3,\\dots,-(N-1))$，它是主 $\\SL_2$ 子群的极大环面生成元。",
            "notation": "$h$：主 $\\SL_2$ 的 Cartan 生成元；$\\mathcal{J}_i$：$\\mathfrak{g}$ 在主 $\\SL_2$ 下的不可约分量；$d_i$：$\\mathcal{J}_i$ 的次数（$\\dim\\mathcal{J}_i=2d_i-1$）。",
        },
        "key_points": [
            "原文的构造顺序是：先看上同调的次数，再把次数平移成对称分布，最后认出所得对角矩阵就是主 $\\SL_2$ 的 $h$；认出这一步是事后验证，不是先验。",
            "对一般的 $G$，$\\mathfrak{g}$ 在主 $\\SL_2$ 下分解为 $\\mathfrak{g}=\\oplus_i\\mathcal{J}_i$，$\\dim\\mathcal{J}_i=2d_i-1$，而 $d_i$ 正是 $\\NN(\\rho)$ 上同调生成元的半次数。",
            "原文用 Kostant 的语言说 $h$「生成主 $\\SL_2$ 子群的极大环面」，这个措辞把矩阵 $h$ 与子群绑在一起，后文 §2.8 要解释它的来源是规范变换而非对称性。",
            "在例子 $G^\\vee=SU(N)$ 中，最高权向量的个数是 $N-1$，正好是 $\\CP^{N-1}$ 的上同调除 $H^0$ 外的生成元个数。",
        ],
        "formulas": [
            r"$h=\mathrm{diag}(N-1,\,N-3,\,\dots,\,-(N-1))$",
            r"$\mathfrak{g}=\oplus_{i=1}^{r}\mathcal{J}_i$，$\dim\mathcal{J}_i=2d_i-1$",
        ],
        "pitfalls": [
            "不要把主 $\\SL_2$ 当成 $G$ 的任意 $SL(2)$ 子群：主嵌入要求 $\\mathfrak{sl}_2$ 的三元组在 $\\mathfrak{g}$ 中的中心化子最小，等价于 $\\mathfrak{g}$ 按 $\\mathcal{J}_i$ 分解且各 $d_i$ 取最大值。",
            "次数平移 $-(N-1)$ 只是为了让分级对称，不改变分级本身；忘了这一步会把 $h$ 与上同调次数差一个常数。",
        ],
        "related": [
            "wit09/concept/characteristic-classes",
            "wit09/concept/ghost-number",
            "wit09/deriv/degree-grading-to-t3",
        ],
        "sources": [
            source("§1.3 主 $\\SL_2$", 3,
                   "that, in the language of Kostant, generates the maximal torus",
                   "ch-01.tex", 53, 60, "对角矩阵 $h$ 与主 $\\SL_2$ 极大环面"),
            source("§1.4 主 $\\SL_2$ 在特征类中的角色", 5,
                   "generated by a maximal torus in a principal SL2 subgroup",
                   "ch-01.tex", 96, 105, "$\\mathcal{T}$ 由主 $\\SL_2$ 极大环面与最高权向量生成"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §1.3（印 3）与 §1.4 末（印 5）改写；式 (1.3) 的矩阵取自底本原样。",
    },
    {
        "id": "wit09/concept/characteristic-classes",
        "type": "concept",
        "track": "§1",
        "title": "Atiyah–Bott 特征类 $v_i$ 与 $x_i$",
        "aliases": ["特征类", "Atiyah-Bott 特征类", "universal characteristic class", "推前类"],
        "summary": "Atiyah 与 Bott 用规范理论在丛的族上造出普遍上同调类：把不变多项式 $P_i$ 代入曲率得 $2d_i$ 维类 $P_i(F)$，限制到 $\\MM\\times c$ 得 $v_i$，沿纤维推前得 $2d_i-2$ 维类 $x_i=\\pi_*P_i(F)$。$x_i$ 的乘法给出 $H^*(\\bar\\NN(\\rho))$ 上的升次自同态，对偶地给出 $R^\\vee$ 上的 $f_i$，这就是主 $\\SL_2$ 的升算子。",
        "question": "$v_i$ 与 $x_i$ 都是「特征类」，为什么起作用的偏偏是低两维的 $x_i$？",
        "definition": {
            "text": "设 $\\EE\\to\\MM\\times C$ 是 $\\MM$ 参数化的 $G$-丛族，$P_i$ 是 $\\mathfrak{g}$ 上 $d_i$ 次不变多项式，$F$ 是曲率。令 $v_i$ 为 $P_i(F)$ 在 $\\MM\\times c$（$c\\in C$ 固定）上的限制，$x_i=\\pi_*P_i(F)$ 为沿投影 $\\pi:\\MM\\times C\\to\\MM$ 的推前。",
            "notation": "$\\pi$：投影 $\\MM\\times C\\to\\MM$；$\\pi_*$：沿复曲线的推前，把次数降 $2$；$d_i$：$P_i$ 的次数。",
        },
        "key_points": [
            "两个类的维数差 $2$ 正是复曲线 $C$ 的实维数：$v_i\\in H^{2d_i}(\\MM)$、$x_i\\in H^{2d_i-2}(\\MM)$，原文式 (1.5) 把这一点写在同一个显示里。",
            "在 $\\MM=\\bar\\NN(\\rho)$ 上，$v_i$ 为零（因为在 $p$ 处的 Hecke 修正不影响与 $p$ 不交的 $c$），而 $x_i$ 非零且有意思；这条反差是原文特意点出的。",
            "乘 $x_i$ 是 $H^*(\\bar\\NN(\\rho))$ 上的升次 $2d_i-2$ 自同态；在对偶侧它对应 $R^\\vee$ 上的 $f_i$，满足 $[h,f_i]=(2d_i-2)f_i$，且各 $f_i$ 彼此交换。",
            "$d_i$ 的最小值是 $2$ 且只出现一次，因此次数为 $2$ 的类 $x$ 本质唯一，它对应的 $f$ 就是主 $\\SL_2$ 的幂零升算子。",
        ],
        "formulas": [
            r"$v_i=P_i(F)\big|_{\MM\times c}$",
            r"$x_i=\pi_*(P_i(F))$，$\deg x_i=2d_i-2$",
            r"$[h,f_i]=(2d_i-2)f_i$",
        ],
        "pitfalls": [
            "$x_i$ 是推前而不是拉回：写成 $\\pi^*P_i(F)$ 会得到 $2d_i$ 维类，与原文的 $2d_i-2$ 差两维。",
            "底本此处把 $P_i(F)$ 说成「取值于 $H^{2i}$」、把 $P_i(F)\\in H^{2i}(\\MM\\times C)$ 写下，与紧随其后的 $v_i\\in H^{2d_i}$、$x_i\\in H^{2d_i-2}$ 自相矛盾；按次数应为 $2d_i$，译文照录字形并加译者注（疑点 Q-03）。",
        ],
        "related": [
            "wit09/concept/dual-group",
            "wit09/concept/principal-sl2",
            "wit09/concept/dual-classes-formula",
        ],
        "sources": [
            source("§1.4 规范理论中的特征类", 4,
                   "Atiyah and Bott consider the case that M parametrizes a family of G-bundles over a Riemann surface C.",
                   "ch-01.tex", 83, 88, "Atiyah–Bott 的族与 $P_i(F)$"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §1.4（印 4–5）与式 (1.5) 改写；$2i$ 与 $2d_i$ 的不一致已记入 `work/疑点清单.tsv` Q-03。",
    },
    {
        "id": "wit09/concept/ope-decomposition",
        "type": "concept",
        "track": "§1",
        "title": "张量积分解与算子积展开",
        "aliases": ["算子积展开", "OPE", "张量积分解", "operator product expansion"],
        "summary": "两个不可约表示 $R^\\vee_\\alpha\\otimes R^\\vee_\\beta=\\oplus_\\gamma N^\\gamma_{\\alpha\\beta}\\otimes R^\\vee_\\gamma$ 的经典分解，在对偶侧对应 $\\NN(\\rho)$ 上同调的一个分解；在规范理论里，前者是 Wilson 算子的算子积展开，后者是 't Hooft 算子的算子积展开，而两者都由同一个「卷积」操作给出。",
        "question": "表示论里的张量积分解，凭什么等于模空间上同调的分解？",
        "definition": {
            "text": "设 $R^\\vee_\\alpha,R^\\vee_\\beta$ 是 $G^\\vee$ 的不可约表示，$R^\\vee_\\alpha\\otimes R^\\vee_\\beta=\\oplus_\\gamma N^\\gamma_{\\alpha\\beta}\\otimes R^\\vee_\\gamma$，其中 $N^\\gamma_{\\alpha\\beta}$ 是重数向量空间。在对偶映射 $R^\\vee_\\alpha\\leftrightarrow H^*(\\bar\\NN(\\rho_\\alpha))$ 下，同一组 $N^\\gamma_{\\alpha\\beta}$ 给出 $H^*(\\bar\\NN(\\rho_\\alpha))\\otimes H^*(\\bar\\NN(\\rho_\\beta))=\\oplus_\\gamma N^\\gamma_{\\alpha\\beta}H^*(\\bar\\NN(\\rho_\\gamma))$。",
            "notation": "$N^\\gamma_{\\alpha\\beta}$：重数空间（$G^\\vee$ 在其上平凡作用）；「卷积」指上同调上的那个自然积。",
        },
        "key_points": [
            "分解 (1.8) 与 (1.7) 用的是同一批 $N^\\gamma_{\\alpha\\beta}$，原文强调「与前面相同的向量空间」，这正是对偶的实质内容而不是类比。",
            "两侧的分解都与群 $\\mathcal{T}$ 的作用相容：$\\mathcal{T}$ 作用在每个因子上，因而作用在张量积上；也作用在每个直和项上，因而作用在直和上；两个作用一致。",
            "规范理论里「张量积」对应 Wilson 算子的 OPE，「分解」对应 't Hooft 算子的 OPE；原文说这个故事已在 [1] 第 10.4 节讲过，这里不重复。",
            "§2.12 会补上为什么这些 OPE 与 $\\mathcal{T}$ 的作用相容：融合（多点合并）不改变 $x_i$ 的作用。",
        ],
        "formulas": [
            r"$R^\vee_\alpha\otimes R^\vee_\beta=\oplus_\gamma N^\gamma_{\alpha\beta}\otimes R^\vee_\gamma$",
            r"$H^*(\bar\NN(\rho_\alpha))\otimes H^*(\bar\NN(\rho_\beta))=\oplus_\gamma N^\gamma_{\alpha\beta}H^*(\bar\NN(\rho_\gamma))$",
        ],
        "pitfalls": [
            "不要把 (1.8) 当成上同调的 Künneth 型公式：它是「卷积」给出的分解，一般不是直积空间的上同调。",
            "重数空间 $N^\\gamma_{\\alpha\\beta}$ 在对偶侧是向量空间而不是数：只有在重数为一的情形才可以当系数读。",
        ],
        "related": [
            "wit09/concept/hecke-modification",
            "wit09/concept/compatibility-with-fusion",
            "wit09/concept/wilson-thooft-operators",
        ],
        "sources": [
            source("§1.5 卷积与算子积展开", 6,
                   "must correspond to a decomposition",
                   "ch-01.tex", 130, 134, "式 (1.8)：上同调的对应分解"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §1.5（印 5–6）与式 (1.7)(1.8) 改写；OPE 的规范理论解释见 §1.5 末与 §2.12。",
    },
    {
        "id": "wit09/concept/ahat-bhat-models",
        "type": "concept",
        "track": "§2.1",
        "title": "$\\wh A$-模型与 $\\wh B$-模型",
        "aliases": ["A-hat 模型", "B-hat 模型", "扭曲 N=4 规范理论", "$\\hat A$/$\\hat B$ model"],
        "summary": "把四维 $\\mathcal{N}=4$ 超 Yang-Mills 理论按两种不同方式扭化，得到两个拓扑场论：$G$ 一侧的 $\\wh A$-模型里 $(A,\\phi)$ 满足 $F-\\phi\\wedge\\phi=\\star d_A\\phi$，$G^\\vee$ 一侧的 $\\wh B$-模型里 $\\mathcal{A}=A+i\\phi$ 平坦。几何 Langlands 对偶在这两个模型之间交换，而两个方程的形状差异正是全文要解释的对象。",
        "question": "同一个 $\\mathcal{N}=4$ 理论，为什么扭化出两个不同的方程？它们各自把哪个变量当成「唯一要紧的」？",
        "definition": {
            "text": "$\\wh B$-模型（$G^\\vee$ 理论）：$A$ 与 $\\phi$ 合成复化联络 $\\mathcal{A}=A+i\\phi$，超对称要求 $\\mathcal{A}$ 平坦，于是模型本质上是研究 $\\pi_1(M)$ 在 $G^\\vee_{\\C}$ 中的表示。$\\wh A$-模型（$G$ 理论）：$(A,\\phi)$ 服从非线性椭圆方程 $F-\\phi\\wedge\\phi=\\star d_A\\phi$；当解沿 $\\R$ 方向平移不变时退化为三维 Bogomolny 方程 $F=\\star d_A\\phi_0$。",
            "notation": "$\\star$：Hodge 星算子；$d_A$：外微分的规范协变化；$\\phi_0$：$\\phi=\\phi_0\\,dt$ 中的截面。",
        },
        "key_points": [
            "扭化在 $G^\\vee$ 与 $G$ 之间引入不对称：同一个 $\\mathcal{N}=4$ 理论，$A$ 与 $\\phi$ 在两侧以不同方式组合，这是「为什么主 $\\SL_2$ 会出现」的技术根源。",
            "$\\wh B$-模型里只要 $\\mathcal{A}$ 不可约，它就是唯一的要紧变量；原文特意指出后文会遇到不可约性不成立的情形，那时还会出现别的变量。",
            "式 (2.1) 是四维方程，式 (2.2) 是它在 $M=W\\times\\R$ 且解与 $\\R$ 平移无关时的特化；原文说 (2.1) 与二维 $A$-模型的瞬子方程类似，故称 $\\wh A$-模型。",
            "式 (2.1) 在 $\\R$ 的定向反转下不变，但须同时把 $\\phi$ 变号；这个小字条件是后文论证边界条件时的隐含前提。",
        ],
        "formulas": [
            r"$F-\phi\wedge\phi=\star d_A\phi$",
            r"$F=\star d_A\phi_0$",
            r"$\mathcal{A}=A+i\phi$，$\mathcal{F}_{\mathcal{A}}=0$",
        ],
        "pitfalls": [
            "不要把 $\\wh A$-模型与二维 $A$-模型混为一谈：前者是四维扭化理论，只是方程形式上类似二维瞬子方程。",
            "$\\phi$ 不是 Higgs 场意义上的独立自由度：它与 $A$ 一起构成扭化理论的玻色子内容，$\\wh B$-模型里甚至被吸收进复化联络。",
        ],
        "related": [
            "wit09/concept/nahm-equations",
            "wit09/concept/mixed-boundary-conditions",
            "wit09/deriv/bb-equations-to-nahm",
        ],
        "sources": [
            source("§2.1 $\\wh A$-模型与 $\\wh B$-模型", 6,
                   "the twisting introduces an asymmetry between",
                   "ch-02.tex", 7, 14, "扭化在 $G^\\vee$ 与 $G$ 之间引入不对称"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.1（印 6）与式 (2.1)(2.2) 改写；模型名的帽子在底本抽文中丢失，按页面图恢复为 $\\wh A$、$\\wh B$。",
    },
    {
        "id": "wit09/concept/wilson-thooft-operators",
        "type": "concept",
        "track": "§2.2",
        "title": "Wilson 算子与 't Hooft 算子",
        "aliases": ["Wilson 算子", "'t Hooft 算子", "Wilson operator", "'t Hooft operator", "线算子"],
        "summary": "沿一维闭链 $L$ 取和乐的迹 $\\Tr_{R^\\vee}\\mathrm{Hol}(A,L)$ 就是 Wilson 算子；与它电磁对偶的是 't Hooft 算子——不插入任何因子，而是要求场沿 $L$ 具有指定类型的奇点。原文用这一对对偶算子把「表示」与「Hecke 修正」接起来：$G^\\vee$ 侧的 Wilson 算子对应 $G$ 侧的 't Hooft 算子。",
        "question": "'t Hooft 算子究竟「插入」了什么？为什么它没有对应的和乐表达式？",
        "definition": {
            "text": "在 $G^\\vee$ 规范理论中，沿闭链 $L$ 的 Wilson 算子是 $\\Tr_{R^\\vee}\\mathrm{Hol}(A,L)=\\Tr P\\exp(-\\oint_L A)$；它作为量子路径积分的因子出现，只依赖 $L$ 的同伦类。't Hooft 算子则是要求场沿 $L$ 具有某种奇点的条件：它改变被积分的场空间，而不是加一个因子。",
            "notation": "$R^\\vee$：Wilson 算子所标的表示；$L$：一维闭链（$M$ 紧时唯一相关的情形，$M$ 有边界时也可取连接边界的开链）。",
        },
        "key_points": [
            "Wilson 算子的对偶不是另一种因子，而是「对场加奇点条件」；原文引 't Hooft 近三十年前的结果，说明这是同一对偶的两侧。",
            "$\\wh B$-模型里 $\\mathcal{A}$ 平坦，故和乐只依赖 $L$ 的同伦类；这正是 Wilson 算子在 $\\wh B$-模型里好用的原因。",
            "'t Hooft 算子由表示 $R^\\vee$ 标号，但标号方式是通过奇点的类型（等价地通过 Hecke 修正的型 $\\rho$），不是通过取迹。",
            "在 $G$ 侧，'t Hooft 奇点使 Bogomolny 方程在 $w$ 处失效，全纯型可以跳变；这个跳变就是 Hecke 修正（§2.4）。",
        ],
        "formulas": [
            r"$\Tr_{R^\vee}\mathrm{Hol}(A,L)=\Tr P\exp\!\big(-\oint_L A\big)$",
            r"$\text{'t Hooft 算子}\ \longleftrightarrow\ \text{沿 }L\text{ 的指定奇点}$",
        ],
        "pitfalls": [
            "不要把 't Hooft 算子写成某个场的指数：它不是插入算符，而是改变求和/积分所遍历的场空间。",
            "Wilson 算子的迹必须在正确的表示里取；原文用 $R^\\vee$ 标号，与 Hecke 修正的型 $\\rho$ 通过「对偶表示」配对，不能混用。",
        ],
        "related": [
            "wit09/concept/hecke-modification",
            "wit09/concept/ope-decomposition",
            "wit09/concept/thooft-part-of-state",
        ],
        "sources": [
            source("§2.2 Wilson 算子与 't Hooft 算子", 7,
                   "the holonomy is known as a Wilson operator",
                   "ch-02.tex", 23, 32, "Wilson 算子是沿 $L$ 的和乐因子"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.2（印 7）改写；'t Hooft 算子的奇点定义见同页末段。",
    },
    {
        "id": "wit09/concept/mixed-boundary-conditions",
        "type": "concept",
        "track": "§2.3",
        "title": "混合边界条件与 $W=S^2\\times I$",
        "aliases": ["混合边界条件", "mixed boundary conditions", "Dirichlet 与 Neumann", "$S^2\\times I$"],
        "summary": "在 $W=S^2\\times I$ 上，一端取 Dirichlet、另一端取 Neumann 的混合边界条件，使 Bogomolny 方程的平凡解成为孤立且不可约的解，从而把态空间压到最小。原文选这个几何而不是 $W=B^3$，正是因为纯 Dirichlet 会把 $\\wh B$-模型的态空间清成零。",
        "question": "为什么非要一端 Dirichlet、一端 Neumann？纯 Dirichlet 或纯 Neumann 各缺什么？",
        "definition": {
            "text": "取 $W=S^2\\times I$，$I=[0,L]$。在 $y=0$ 端取 Dirichlet 条件（$E_y$ 在该端平凡），在 $y=L$ 端取 Neumann 条件（允许由 Bogomolny 方程解出的任意 $E_y$）；另在内部标一点 $w=c\\times r$ 放 't Hooft 奇点。",
            "notation": "$W$：三维流形，$W=S^2\\times I$；$M=W\\times\\R$；$c\\in S^2$、$r\\in I$ 给定 $w=c\\times r$。",
        },
        "key_points": [
            "纯 Dirichlet 会把 $\\wh B$-模型的物理态空间清成零（原文在 $B^3$ 上讲了这个论证），所以要看非平凡的表示必须换几何或换条件。",
            "混合条件之所以「好用」，是因为它让 Bogomolny 方程的平凡解孤立且不可约：没有连续模、没有规范自同构，态空间因此可以精确算出来。",
            "$W=S^2\\times I$ 的另一个好处是两个边界互为同调：左右边界之差同调于一个围绕 $w$ 的小二维球面，这使 $\\int_S$ 与 $w$ 处的奇点直接相关（§2.9 用到）。",
            "Neumann 端在 $\\wh B$-模型里对应 $G^\\vee$ 侧的正则 Nahm 极（§2.7），这个对偶是后文一切计算的入口。",
        ],
        "formulas": [
            r"$W=S^2\times I,\qquad M=W\times\R=S^2\times I\times\R$",
            r"$y=0:\ \text{Dirichlet},\qquad y=L:\ \text{Neumann}$",
        ],
        "pitfalls": [
            "不要以为 Dirichlet/Neumann 只是「边界上固定或不固定」：它们在超对称理论里有确定的延拓（$A,\\psi,\\sigma$ 是否为零），原文在 §2.9 用到这一点。",
            "两端的角色不要弄反：底本的图 1 里 Dirichlet 在右、Neumann 在左，而 $y=0$ 端在 §2.6 的坐标里是 Nahm 极所在的一端。",
        ],
        "related": [
            "wit09/concept/ahat-bhat-models",
            "wit09/concept/regular-nahm-pole",
            "wit09/concept/physical-states-ba",
        ],
        "sources": [
            source("§2.3 $M$ 的选取与 §2.4 开头", 9,
                   "with mixed Dirichlet and Neumann boundary conditions",
                   "ch-02.tex", 70, 75, "混合边界条件让平凡解孤立且不可约"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.3（印 8）与 §2.4 开头（印 9）改写；纯 Dirichlet 在 $B^3$ 上态空间为零的论证见 §2.3。",
    },
]

if __name__ == "__main__":
    emit(CARDS)
