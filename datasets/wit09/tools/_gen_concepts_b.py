#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""wit09 概念卡 B 组（§2.4–§2.9，pp.9–17，9 张）。

运行：python datasets/wit09/tools/_gen_concepts_b.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _gen_common import emit, source  # noqa: E402

CARDS = [
    {
        "id": "wit09/concept/bogomolny-singularity",
        "type": "concept",
        "track": "§2.4",
        "title": "带奇点的 Bogomolny 方程与全纯型的跳变",
        "aliases": ["带奇点的 Bogomolny 方程", "singular Bogomolny equation", "全纯型跳变"],
        "summary": "'t Hooft 算子使 Bogomolny 方程在 $w=c\\times r$ 处失效，于是沿 $y$ 方向移动时 $E_y$ 的全纯型会在 $y=r$ 处跳变。绕开奇点、只用 $C\\setminus\\{c\\}$ 上的限制，就能看出这个跳变恰好是 $c$ 处的 Hecke 修正；这就是把 't Hooft 算子翻译成 Hecke 修正的一步。",
        "question": "Bogomolny 方程在奇点附近失效，那还能从中读出什么？「跳变即 Hecke 修正」是怎么看出来的？",
        "definition": {
            "text": "取 $W=C\\times I$（$C$ 为 Riemann 面，本文 $C=S^2$），$E\\to C\\times I$ 是带联络的 $G$-丛。对 $y\\in I$ 限制得 $C$ 上的丛 $E_y$，Bogomolny 方程保证 $E_y$ 作为全纯丛与 $y$ 无关（相差自然同构）。在 $w=c\\times r$ 处放 't Hooft 奇点后，$E_y$ 的全纯型跨过 $y=r$ 时跳变；去掉 $c$ 后 $E_y'=E_y|_{C\\setminus\\{c\\}}$ 仍与 $y$ 无关，故跳变发生在 $c$ 处、是 Hecke 修正。",
            "notation": "$F_{y\\bar z}=-iD_{\\bar z}\\phi_0$：Bogomolny 方程的一个线性组合；$\\bar\\partial_A$：$E_y$ 上由 $A$ 决定的 $\\bar\\partial$ 算子；$E_y'$：去掉 $c$ 后的限制。",
        },
        "key_points": [
            "关键是「去掉奇点再看」：$E_y'$ 在 $C\\setminus\\{c\\}$ 上随 $y$ 不变，所以跳变被隔离在 $c$ 这一点的邻域里。",
            "方程 $F_{y\\bar z}=-iD_{\\bar z}\\phi_0$ 等价于 $[\\partial_y+A_y+i\\phi_0,\\bar\\partial_A]=0$，即 $\\bar\\partial_A$ 与 $y$ 无关（模复规范变换）；这是原文所谓「很短的验算」。",
            "把修改后的联络 $A_y+i\\phi_0$ 沿 $y$ 积分，给出 $E_y$ 之间的自然同构；这一步说明「跨过 $y=r$ 的跳变」确实是丛意义上的操作。",
            "'t Hooft 算子的型 $\\rho$ 在这里以「奇点的类型」出现：原文说通过指定 Bogomolny 方程解的奇点类型来实现，粗略地说就是要求限制到绕 $w$ 的小二维球面 $S$ 上时 $A$ 给出全纯等价于 $E_\\rho$ 的丛。",
        ],
        "formulas": [
            r"$F_{y\bar z}=-iD_{\bar z}\phi_0$",
            r"$[\partial_y+A_y+i\phi_0,\ \bar\partial_A]=0$",
        ],
        "pitfalls": [
            "不要以为 $E_y$ 在 $y$ 上真的不变：是在**去掉 $c$ 之后**不变，正是这一点让跳变成为 $c$ 处的 Hecke 修正而不是整体改写。",
            "奇点的类型不是任意指定的：它由表示 $R^\\vee$ 通过 $\\rho$ 决定，原文为此引 [1] 的细节。",
        ],
        "related": [
            "wit09/concept/hecke-modification",
            "wit09/concept/wilson-thooft-operators",
            "wit09/concept/physical-states-ba",
        ],
        "sources": [
            source("§2.4 带奇点的 Bogomolny 方程", 9,
                   "Bogomolny Equations With A Singularity.",
                   "ch-02.tex", 76, 80, "§2.4 标题：带奇点的 Bogomolny 方程"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.4（印 9–10）改写；$\\bar\\partial_A$ 的构造与跳变的结论见印 9 末至印 10 首。",
    },
    {
        "id": "wit09/concept/physical-states-ba",
        "type": "concept",
        "track": "§2.5",
        "title": "$\\wh A$-模型的物理态空间 $H^*(\\bar\\NN(\\rho))$",
        "aliases": ["物理态空间", "$H^*(N(\\rho))$", "space of physical states", "模空间上同调"],
        "summary": "在 $W=S^2\\times I$ 的混合边界条件下，$\\wh A$-模型的物理态空间是 Bogomolny 方程解模空间的上同调；有单个标号为 $R^\\vee$ 的 't Hooft 算子时，这个模空间就是型为 $\\rho$ 的 Hecke 修正的模空间 $\\NN(\\rho)$，其紧化 $\\bar\\NN(\\rho)$ 由单极子冒泡给出。于是态空间就是 $H^*(\\bar\\NN(\\rho))$。",
        "question": "为什么可以说态空间「就是」某个模空间的上同调？紧化在这里扮演什么角色？",
        "definition": {
            "text": "$\\wh A$-模型的物理态空间按一般原理等于带指定边界条件的 Bogomolny 方程解模空间的上同调。Dirichlet 端强制 $E_y$ 平凡，Neumann 端允许任意解；单个 't Hooft 算子允许任何型为 $\\rho$ 的 Hecke 修正发生，故解模空间是 $\\NN(\\rho)$，紧化后为 $\\bar\\NN(\\rho)$，态空间 $\\MH=H^*(\\bar\\NN(\\rho))$。",
            "notation": "$\\MH$：物理 Hilbert 空间；$\\NN(\\rho)$：型 $\\rho$ 的 Hecke 修正模空间；$\\bar\\NN(\\rho)$：允许单极子冒泡的紧化。",
        },
        "key_points": [
            "两端条件在做不同的事：Dirichlet 端把 $E_y$ 钉成平凡丛（这正是 §2.9 里 $v_i$ 消失的原因），Neumann 端不钉死，因此解空间才非空。",
            "紧化不是形式上的完备化：单极子冒泡（能量团缩成一点）把解空间补全，而补出来的点正是 Hecke 修正最高权「更小」的那些。",
            "原文把这一步与 $\\wh B$-模型的 $\\MH=R^\\vee$ 并列，称之为「电磁对偶建立 $H^*(\\NN(\\rho))$ 与 $R^\\vee$ 之间映射」的基本理由；全文其余部分就是把这个映射算清楚。",
            "注意原文在这里把 $H^*$ 的宗量写成 $\\NN(\\rho)$ 与 $\\bar\\NN(\\rho)$ 混用：物理上取的是紧化空间，字形按页照录。",
        ],
        "formulas": [
            r"$\MH=H^*(\bar\NN(\rho))$",
            r"$\MH_{\wh B}=R^\vee$",
        ],
        "pitfalls": [
            "不要把 $\\NN(\\rho)$ 与 $\\bar\\NN(\\rho)$ 当成同一个空间：$v_i$ 在前者非零、在后者为零，态空间取的是后者。",
            "「上同调」不是 de Rham 上同调的自由选择：拓扑扭化理论给出的是某个椭圆复形的上同调，在本文的设定下可等同于模空间的上同调。",
        ],
        "related": [
            "wit09/concept/schubert-cell",
            "wit09/concept/mixed-boundary-conditions",
            "wit09/concept/physical-states-bb",
            "wit09/deriv/monopole-bubbling-reduces-weight",
        ],
        "sources": [
            source("§2.5 物理态空间", 10,
                   "the moduli space N(ρ) of Hecke modifications of type ρ",
                   "ch-03.tex", 1, 8, "解模空间即型 $\\rho$ 的 Hecke 修正模空间"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.5（印 10）改写；单极子冒泡见同页原注 4。",
    },
    {
        "id": "wit09/concept/nahm-equations",
        "type": "concept",
        "track": "§2.6",
        "title": "Nahm 方程",
        "aliases": ["Nahm 方程", "Nahm's equations", "Nahm 方程 (2.6)"],
        "summary": "把 $\\wh B$-模型的方程 (2.3) 在 $A=0$、$\\phi=\\phi_y\\,dy$、$\\sigma^\\vee=(X_1+iX_2)/\\sqrt2$ 处截断，就剩下 $d\\vec X/dy+\\vec X\\times\\vec X=0$，即 Nahm 方程的三条分量式。它把四维的对偶方程问题降成一维常微分方程，是全文能算出答案的技术关键。",
        "question": "Nahm 方程是怎么从四维对偶方程里「掉」出来的？为什么偏偏是这三个分量？",
        "definition": {
            "text": "Nahm 方程是 $\\mathbb{R}$ 上三个 $\\mathfrak{g}^\\vee$ 值函数 $X_1,X_2,X_3$ 的方程组 $dX_1/dy+[X_2,X_3]=0$ 及其指标 $1,2,3$ 的循环置换，等价地写作 $d\\vec X/dy+\\vec X\\times\\vec X=0$。",
            "notation": "$\\vec X=(X_1,X_2,X_3)$ 取值于 $\\mathrm{ad}(E^\\vee)$ 的实子丛；$\\vec X\\times\\vec X$ 用 $\\mathfrak{g}^\\vee$ 的 Lie 括号与 $\\R^3$ 的叉积逐分量定义。",
        },
        "key_points": [
            "推导路线：取 $A=0$、$\\phi=\\phi_y dy$，并写 $\\sigma^\\vee=(X_1+iX_2)/\\sqrt2$（$X_1,X_2$ 取实伴随丛的值），则 (2.3) 的三条方程化为 (2.6)；原文用「unexpectedly」形容这个约化。",
            "方程 (2.6) 有明显的 $SO(3)$ 对称性同时转动 $\\vec X$；这个对称性在四维里是 $\\Spin(2)$（转动 $X_1-X_2$ 平面）的一部分，§2.8 会用到。",
            "Nahm 方程原先是作为 $\\R^3$ 上 Bogomolny 方程的 ADHM 型变换出现的；原文引 [13]，并指出它在数学里有广泛的应用（[14,15]）。",
            "在本文的用法里，$y$ 是 $I$ 上的坐标、$y=0$ 是 $W=S^2\\times I$ 的一端；边界条件决定的是这个一维问题的边值。",
        ],
        "formulas": [
            r"$d\vec X/dy+\vec X\times\vec X=0$",
            r"$dX_1/dy+[X_2,X_3]=0$（及 $1,2,3$ 的循环置换）",
            r"$\sigma^\vee=(X_1+iX_2)/\sqrt2,\quad \phi=\phi_y\,dy,\quad A=0$",
        ],
        "pitfalls": [
            "不要把 $\\vec X\\times\\vec X$ 当成数值叉积：它是「$\\R^3$ 叉积 + Lie 括号」的合成，$X_i$ 是 Lie 代数值。",
            "约化 $A=0$ 不是规范选择而是截断：原文用它把 (2.3) 变成 (2.6)，但 (2.3) 的解一般并不满足 $A=0$；§3.4 会说明在所选边界条件下这个截断是唯一的解。",
        ],
        "related": [
            "wit09/concept/ahat-bhat-models",
            "wit09/concept/regular-nahm-pole",
            "wit09/deriv/bb-equations-to-nahm",
        ],
        "sources": [
            source("§2.6 Nahm 方程", 11,
                   "These are Nahm’s equations.",
                   "ch-03.tex", 12, 20, "式 (2.6)：Nahm 方程"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.6（印 11–12）与式 (2.5)(2.6) 改写；ADHM 型起源见印 11 末。",
    },
    {
        "id": "wit09/concept/stable-pairs",
        "type": "concept",
        "track": "§2.6",
        "title": "稳定对与三角形式",
        "aliases": ["稳定对", "strictly stable", "semistable pair", "三角形式"],
        "summary": "方程 (2.3) 的解模 $G^\\vee$ 规范变换后，等价于满足前两条方程的「稳定对」$(\\mathcal{A},\\sigma^\\vee)$ 模 $G^\\vee_{\\C}$ 规范变换；严格稳定指不能化成上三角形式，半稳定指能。这条稳定性条件正是第三条方程 $d_{\\mathcal{A}}^*\\phi+i[\\sigma^\\vee,\\bar\\sigma^\\vee]=0$ 的几何含义。",
        "question": "第三条方程为什么是「稳定性条件」而不是又一个动力学方程？",
        "definition": {
            "text": "对满足 $\\mathcal{F}_{\\mathcal{A}}=0$、$d_{\\mathcal{A}}\\sigma^\\vee=0$ 的一对 $(\\mathcal{A},\\sigma^\\vee)$，若在某个规范下可写成 $\\begin{pmatrix}\\alpha&\\beta\\\\0&\\gamma\\end{pmatrix}$ 的块上三角形式，则称半稳定；若不能，则称严格稳定。两个半稳定的对在对角块 $\\alpha,\\gamma$ 重合时视为等价。",
            "notation": "$\\mathcal{A}=A+i\\phi$：复化联络；$\\sigma^\\vee$：取值于 $\\mathrm{ad}(E^\\vee)\\otimes\\C$ 的零形式；块结构相对于一个滤过。",
        },
        "key_points": [
            "把 $d_{\\mathcal{A}}^*\\phi+i[\\sigma^\\vee,\\bar\\sigma^\\vee]$ 看作矩映射，第三条方程就是「矩映射取零」，即稳定性条件（原文明确指出这一点）。",
            "于是 (2.3) 的解模 $G^\\vee$ 规范变换 = 前两条方程的解（稳定对）模 $G^\\vee_{\\C}$ 规范变换：紧群商掉与复群商掉之间的差别由稳定性补齐。",
            "原文说「不存在严格不稳定的对」：任何对都能写成三角形式或不能，但没有「既不能又不半稳定」的第三类。",
            "对 $\\sigma^\\vee=0$ 的情形，这个解释来自 [12]；一般情形的类比是本文用到的关键。",
        ],
        "formulas": [
            r"$\begin{pmatrix}\alpha&\beta\\0&\gamma\end{pmatrix}$（半稳定）",
            r"$d_{\mathcal A}^*\phi+i[\sigma^\vee,\bar\sigma^\vee]=0$（矩映射为零）",
        ],
        "pitfalls": [
            "不要把「半稳定」当成比「稳定」弱的技术条件：在这个定义里半稳定包含严格稳定之外的可约情形，两者的区分正是模空间分层的方式。",
            "等价关系只在对角块重合时成立：$\\beta$ 不受约束，这一点容易在数模空间维数时漏掉。",
        ],
        "related": [
            "wit09/concept/nahm-equations",
            "wit09/concept/regular-nahm-pole",
            "wit09/concept/physical-states-bb",
        ],
        "sources": [
            source("§2.6 稳定对", 11,
                   "A pair is considered strictly stable if it cannot be put in a triangular form",
                   "ch-03.tex", 25, 30, "严格稳定与半稳定的定义"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.6（印 11）改写；矩映射解释与 $\\sigma^\\vee=0$ 的出处见同页。",
    },
    {
        "id": "wit09/concept/regular-nahm-pole",
        "type": "concept",
        "track": "§2.7",
        "title": "奇异解与正则 Nahm 极",
        "aliases": ["正则 Nahm 极", "regular Nahm pole", "Nahm 极", "奇异解"],
        "summary": "Nahm 方程允许形如 $\\vec X=\\vec t/y$ 的奇异解，其中 $\\vec t$ 是 $\\mathfrak{su}(2)$ 生成元在主嵌入 $\\vartheta:\\mathfrak{su}(2)\\to\\mathfrak{g}^\\vee$ 下的像；当 $\\vartheta$ 是主嵌入时称它为正则 Nahm 极。它之所以解方程，是因为 $\\vec t$ 满足 $[t_i,t_j]=\\epsilon_{ijk}t_k$，于是 $d\\vec t/y/dy$ 与 $\\vec t\\times\\vec t/y^2$ 恰好抵消。",
        "question": "为什么 $\\vec X=\\vec t/y$ 会是 Nahm 方程的解？「正则」这个词加在哪里？",
        "definition": {
            "text": "Nahm 方程的奇异解为 $\\vec X=\\vec t/y$，其中 $\\vec t=(t_1,t_2,t_3)$ 是 $\\mathfrak{su}(2)$ 的三元组在某个同态 $\\vartheta:\\mathfrak{su}(2)\\to\\mathfrak{g}^\\vee$ 下的像。当 $\\vartheta$ 取主嵌入（即 $\\mathfrak{g}^\\vee$ 按主 $\\SL_2$ 分解时各分量次数取最大）时，称该奇异解为正则 Nahm 极。",
            "notation": "$\\vec t$：$\\mathfrak{su}(2)$ 生成元的像；$\\vartheta$：主嵌入；$y$：$I$ 上的坐标，奇点在 $y=0$。",
        },
        "key_points": [
            "验算只有一行：$d(\\vec t/y)/dy=-\\vec t/y^2$，而 $\\vec t\\times\\vec t/y^2=\\vec t/y^2$ 仅当 $[t_i,t_j]=\\epsilon_{ijk}t_k$；两式相消即得方程。",
            "「正则」限定的是嵌入 $\\vartheta$ 的选取：任意 $\\mathfrak{su}(2)$ 嵌入都给出奇异解，但只有主嵌入给出后文要用的那个（与 §1.3 的 $h$、$d_i$ 对应）。",
            "在 $\\wh B$-模型里，$y=0$ 端的正则 Nahm 极正是 Dirichlet 边界条件的对偶（§2.7.1）；它不是「额外加的东西」，而是对偶强制出来的边界条件。",
            "对 $\\vartheta=0$ 的平凡情形，解就是 $\\vec X=0$；把 $\\vec t$ 取成主嵌入的非零三元组，才得到非平凡的边界条件。",
        ],
        "formulas": [
            r"$\vec X=\vec t/y$",
            r"$d(\vec t/y)/dy=-[X_2,X_3]$（当 $[t_i,t_j]=\epsilon_{ijk}t_k$ 时成立）",
        ],
        "pitfalls": [
            "不要把 $\\vec t/y$ 当成「近似解」：它是精确解，只是 $y=0$ 处奇异，而奇点正是边界条件所在的位置。",
            "正则 vs 非正则不是「光滑 vs 奇异」：两者都奇异，区别在嵌入是否主嵌入。",
        ],
        "related": [
            "wit09/concept/nahm-equations",
            "wit09/concept/mixed-boundary-conditions",
            "wit09/deriv/nahm-pole-principal-sl2",
        ],
        "sources": [
            source("§2.7 对偶边界条件", 12,
                   "The most important case for us will be what we call a regular Nahm pole.",
                   "ch-03.tex", 54, 58, "正则 Nahm 极的定义"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.7（印 12–13）与式 (2.7) 改写；$[t_i,t_j]=\\epsilon_{ijk}t_k$ 的验算见印 12。",
    },
    {
        "id": "wit09/concept/physical-states-bb",
        "type": "concept",
        "track": "§2.8",
        "title": "$\\wh B$-模型的物理态空间 $R^\\vee$",
        "aliases": ["$\\wh B$-模型态空间", "H = R^vee", "space of physical states in the B-model"],
        "summary": "在正则 Nahm 极的边界条件下，Nahm 方程在 $S^2\\times I$ 上有唯一且不可约的解，没有规范自同构、没有需要量子化的模；因此无标记点时 $\\wh B$-模型的态空间是一维（一个复数的拷贝），加上标号为 $R^\\vee$ 的标记点后就是整个 $R^\\vee$。",
        "question": "为什么 $\\wh B$-模型的态空间能这么「便宜」地得到？标记点贡献了什么？",
        "definition": {
            "text": "无标记点时，Nahm 方程的解空间只有一点，量子化给出 $\\MH=\\C$。有标号为 $R^\\vee$ 的标记点 $w$ 时，$\\MH$ 一般算作某个以 $R^\\vee$ 为纤维的全纯向量丛在模空间 $\\mathcal{M}$ 上的 $\\bar\\partial$-上同调（若 $\\mathcal{M}$ 的一般点有自同构群 $H$，则取 $H$-不变部分）；本情形 $\\mathcal{M}$ 是一点且无自同构，故 $\\MH=R^\\vee$。",
            "notation": "$\\mathcal{M}$：方程 (2.3) 的解模空间；$\\bar\\partial$-上同调：以 $R^\\vee$ 为纤维的丛的上同调；$H$：自同构群。",
        },
        "key_points": [
            "「唯一且不可约」是关键：唯一性来自正则 Nahm 极（§3.4 会证明），不可约性保证没有规范自同构，于是不需要对模作量子化。",
            "原文强调这不只是 Nahm 方程的性质：把 Nahm 方程嵌回完整的 (2.3) 系统后仍无模，理由正是正则极解的不可约性。",
            "标记点不是装饰：它把纤维 $R^\\vee$ 挂到模空间上，$\\MH$ 才能是 $R^\\vee$ 而不是 $\\C$。",
            "由此得到对偶的核心陈述：$\\MH_{\\wh B}=R^\\vee$ 与 $\\MH_{\\wh A}=H^*(\\bar\\NN(\\rho))$ 之间有一个自然映射，全文其余部分是把这个映射显式计算出来。",
        ],
        "formulas": [
            r"$\MH_{\wh B}=R^\vee$（有标记点）",
            r"$\MH_{\wh B}=\C$（无标记点）",
        ],
        "pitfalls": [
            "不要把 $\\MH=\\C$ 的无标记点结论与有标记点混用：$R^\\vee$ 完全来自标记点处的『t Hooft 奇点所标的表示。",
            "自同构群的正规化不能省：原文括注说明若一般点有自同构群 $H$，必须取 $H$-不变部分，否则态空间算错。",
        ],
        "related": [
            "wit09/concept/physical-states-ba",
            "wit09/concept/regular-nahm-pole",
            "wit09/concept/ghost-number",
        ],
        "sources": [
            source("§2.8 $\\wh B$-模型中的物理态空间", 13,
                   "with no gauge automorphisms and no moduli that must be quantized",
                   "ch-04.tex", 1, 6, "Nahm 方程的解唯一且不可约"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.8（印 13–14）改写；$\\bar\\partial$-上同调与自同构群的括注见印 14；原注 5 给出丛 $E\\to\\MM\\times W$ 的几何说明。",
    },
    {
        "id": "wit09/concept/ghost-number",
        "type": "concept",
        "track": "§2.8",
        "title": "鬼数与 $\\Spin(6)\\to\\Spin(2)$ 的破缺",
        "aliases": ["鬼数", "ghost number", "R-对称群", "Spin(2) 分级"],
        "summary": "$\\mathcal{N}=4$ 超 Yang-Mills 有 $\\Spin(6)$ R-对称群，扭化把它破缺成 $\\Spin(2)$；这个 $\\Spin(2)$ 在拓扑场论语境里就叫鬼数，它给出 $\\wh A$-模型态空间的次数分级。在 $\\wh B$-模型里 $\\Spin(2)$ 转动 $X_1-X_2$ 平面，$\\sigma^\\vee$ 的鬼数为 $2$，所以分级要伴随一个规范变换才落到 $R^\\vee$ 上。",
        "question": "同一个分级，在 $\\wh A$ 侧是「上同调的次数」，在 $\\wh B$ 侧是「$\\sigma^\\vee$ 的旋转」——这两者凭什么一致？",
        "definition": {
            "text": "扭化把 $\\Spin(6)$ R-对称群破缺到 $\\Spin(2)$；在拓扑场论中这个 $\\Spin(2)$ 称为鬼数。$\\sigma^\\vee$ 的鬼数为 $2$，等价地 $\\Spin(2)$ 生成元在 $X_1-X_2$ 平面上作用为 $2(X_1\\partial/\\partial X_2-X_2\\partial/\\partial X_1)$。在 $\\wh B$-模型里，正则 Nahm 极解 $\\vec X=\\vec t/y$ 只在「$X_1-X_2$ 平面转动 + 由 $t_3$ 生成的规范变换」的联合作用下不变，因此 $R^\\vee$ 上的分级来自 $t_3$。",
            "notation": "$\\Spin(6)$：R-对称群；$\\Spin(2)$：扭化后残余的 R-对称群；$t_3$：主 $\\SL_2$ 的 Cartan 生成元（生成其极大环面）。",
        },
        "key_points": [
            "$\\vec X=\\vec t/y$ 显然不被 $X_1-X_2$ 平面的转动单独保持，所以 $\\wh B$-模型的 $\\Spin(2)$ 分级必须靠「转动 + 规范变换」的联合作用；原文以此回答「为什么 $\\wh B$ 侧仍有分级」。",
            "转动部分不作用在 $R^\\vee$ 上，规范变换部分作用；因此 $R^\\vee$ 上的分级完全来自 $t_3$，而 $t_3$ 生成主 $\\SL_2$ 的极大环面。",
            "这就把 §1.3 的现象解释清楚了：$H^*(\\bar\\NN(\\rho))$ 按次数分级 $\\leftrightarrow$ $R^\\vee$ 上主 $\\SL_2$ 极大环面的作用，同一是通过 $\\Spin(2)$ 鬼数实现的。",
            "原文说这条评注及下一段的相关评注在 §3 有更充分的解释（那里扭化被逐条写出）。",
        ],
        "formulas": [
            r"$2\big(X_1\partial/\partial X_2-X_2\partial/\partial X_1\big)$（$\\Spin(2)$ 生成元）",
            r"$\text{鬼数}(\sigma^\vee)=2$",
        ],
        "pitfalls": [
            "不要以为 $\\wh B$-模型的 $\\Spin(2)$ 是未破缺的对称性：$\\vec X=\\vec t/y$ 破坏它，能保住的只是联合作用。",
            "不要把它与 §1.3 的 $h$ 当成两个不同的对象：$t_3$ 与 $h$ 生成同一个主 $\\SL_2$ 的极大环面，只是所在群不同（$G$ 侧与 $G^\\vee$ 侧）。",
        ],
        "related": [
            "wit09/concept/principal-sl2",
            "wit09/concept/physical-states-bb",
            "wit09/deriv/degree-grading-to-t3",
        ],
        "sources": [
            source("§2.8 鬼数与分级", 14,
                   "this Spin(2) symmetry is usually called",
                   "ch-04.tex", 12, 20, "Spin(2) 在拓扑场论中称鬼数"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.8（印 14）改写；$\\vec X=\\vec t/y$ 破坏 $\\Spin(2)$ 的观察与 $t_3$ 的作用见同页。",
    },
    {
        "id": "wit09/concept/descent-procedure",
        "type": "concept",
        "track": "§2.9",
        "title": "下降程序与 $\\mathcal{P}_i^{(2)}$",
        "aliases": ["下降程序", "descent procedure", "$\\mathcal{P}_i^{(2)}$", "Donaldson 理论的借用"],
        "summary": "从不变多项式 $P_i$ 出发，除了 $\\mathcal{P}_i(\\sigma)=P_i(\\sigma(z))$ 这个 $2d_i$ 次算子，还能沿「下降」造出一族取值于 $r$-形式、次数为 $2d_i-r$ 的算子，条件是 $(d+[Q,\\cdot])\\wh{\\mathcal{P}}_i=0$。其中二形式分量 $\\mathcal{P}_i^{(2)}$ 最重要：沿二维闭链积分给出与 $Q$ 交换的可观测量 $x_i(\\mathcal{S})$。",
        "question": "「下降」到底在造什么？为什么只有二形式分量在本文里被用到？",
        "definition": {
            "text": "设 $P_i$ 是 $\\mathfrak{g}$ 上 $d_i$ 次不变多项式，$\\sigma$ 是次数（鬼数）为 $2$ 的伴随丛值场。令 $\\wh{\\mathcal{P}}_i=\\mathcal{P}_i^{(0)}+\\cdots+\\mathcal{P}_i^{(4)}$，$\\mathcal{P}_i^{(0)}=\\mathcal{P}_i(\\sigma)$，$\\mathcal{P}_i^{(r)}$ 取值于 $r$-形式，并要求 $(d+[Q,\\cdot])\\wh{\\mathcal{P}}_i=0$。",
            "notation": "$d$：$M$ 上的外微分；$Q$：拓扑超对称生成元；$\\psi$：$\\mathfrak{g}$ 值费米一形式（鬼数 $1$）。",
        },
        "key_points": [
            "$\\mathcal{P}_i(\\sigma)=P_i(\\sigma(z))$ 与拓扑超对称交换，因为 $\\sigma$ 本身不变；这是下降的起点而不是全部。",
            "下降给出次数为 $2d_i-r$ 的 $r$-形式算子，$r$ 从 $1$ 到 $4$（四维为止）；原文称之为「物理学家称为下降程序」的推广。",
            "二形式分量 $\\mathcal{P}_i^{(2)}=\\langle\\partial P_i/\\partial\\sigma,F\\rangle+\\langle\\partial^2P_i/\\partial\\sigma^2,\\psi\\wedge\\psi\\rangle$；因为 $d\\mathcal{P}_i^{(2)}=-\\{Q,\\mathcal{P}_i^{(3)}\\}$，沿闭链的积分只依赖同调类并与 $Q$ 交换。",
            "这条构造是从 Donaldson 理论直接搬来的：原文说把四维 Donaldson 理论里的瞬子方程换成 $F-\\phi\\wedge\\phi=\\star d_A\\phi$ 即可，故「借用」[17] 的构造。",
        ],
        "formulas": [
            r"$(d+[Q,\cdot])\wh{\mathcal{P}}_i=0$",
            r"$\mathcal{P}_i^{(2)}=\langle\partial P_i/\partial\sigma,F\rangle+\langle\partial^2P_i/\partial\sigma^2,\psi\wedge\psi\rangle$",
            r"$x_i(\mathcal{S})=\int_{\mathcal{S}}\mathcal{P}_i^{(2)}$",
        ],
        "pitfalls": [
            "不要把 $P_i$（不变多项式，正体）与 $\\mathcal{P}_i$（量子场论算子，花体）混为一个符号，底本在两者之间是有意区分的。",
            "下降不是「再取一个多项式」：$\\mathcal{P}_i^{(r)}$ 是局部算子，其存在性由 $(d+[Q,\\cdot])$-闭性唯一确定，原文强调这一点。",
        ],
        "related": [
            "wit09/concept/thooft-part-of-state",
            "wit09/concept/characteristic-classes",
            "wit09/deriv/descent-from-donaldson",
        ],
        "sources": [
            source("§2.9 $\\wh A$-模型中的普遍特征类", 15,
                   "This has an important generalization, which physicists call the descent procedure",
                   "ch-04.tex", 30, 36, "下降程序的定义"),
            source("§2.9 二形式分量", 16,
                   "So the integral of P(2) i over a two-cycle",
                   "ch-04.tex", 44, 52, "$x_i(\\mathcal{S})$ 与 $Q$ 交换"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.9（印 15–16）与式 (2.8)(2.9)(2.10) 改写；借用 Donaldson 构造的说明见印 15。",
    },
    {
        "id": "wit09/concept/thooft-part-of-state",
        "type": "concept",
        "track": "§2.9",
        "title": "评注 2.1：'t Hooft 算子是态的一部分，不是作用在态上的算子",
        "aliases": ["评注 2.1", "Remark 2.1", "算子的时间定域性", "态与算子"],
        "summary": "因为 $x_i(\\mathcal{S})$ 支撑在固定时刻、在时间上定域，它是作用在某一时刻量子态上的算子；而 't Hooft 算子（更一般地 Wilson 算子）沿时间方向延伸，处处存在，因此它是态的定义的一部分，而不是作用在态上的算子。这条区分决定了后文如何把 $x_i$ 与 $R^\\vee$ 上的作用对齐。",
        "question": "同样是一条「算子」，为什么一个算作用、一个算态的定义？这个区分在计算上有什么后果？",
        "definition": {
            "text": "评注 2.1 的内容是：$\\mathcal{S}$ 在时间上定域，故 $x_i(\\mathcal{S})$ 是作用在某一时刻量子态上的算子（拓扑场论里具体时刻不重要，但算子的次序一般重要）；'t Hooft 算子的支撑是 $w\\times\\R$，贯穿全部时间，因此它是态的定义的一部分。",
            "notation": "$\\mathcal{S}$：支撑在固定时刻的二维闭链（$\\mathcal{S}=S\\times t_0$ 的简写）；$w\\times\\R$：'t Hooft 算子的支撑。",
        },
        "key_points": [
            "在拓扑场论里「时刻」不影响结果，但「算子是否可交换」影响次序；原文特意用括注说明这一点。",
            "这条区分让 $x_i$ 成为作用在 $H^*(\\bar\\NN(\\rho))$ 上的算子：把 $\\mathcal{S}$ 沿时间移动到无穷远，$x_i$ 就变成作用在态上的乘法。",
            "反过来说，'t Hooft 算子不能写成作用在 $H^*(\\bar\\NN(\\rho))$ 上的算子，因为它已经是态的一部分；这就是为什么后文要把 $x_i$ 而不是 't Hooft 算子与 $R^\\vee$ 上的作用对齐。",
            "$\\mathcal{S}$ 的选取后来又简化为「$W$ 的左边界」或「围绕 $w$ 的小二维球面」，这两者同调，所以 $x_i(\\mathcal{S})$ 相同。",
        ],
        "formulas": [
            r"$x_i(\mathcal{S})=\int_{S\times t_0}\mathcal{P}_i^{(2)}$（时间定域的算子）",
            r"$\mathrm{supp}(\text{'t Hooft})=\{w\}\times\R$（贯穿时间的态定义）",
        ],
        "pitfalls": [
            "不要把「态的一部分」读成「边界条件」：'t Hooft 算子是可以移动、可以取不同表示的对象，只是它沿时间整条存在。",
            "原文说「精确的时刻不重要」，不要据此认为 $x_i$ 与时间无关：时间定域性正是它能作为算子的理由。",
        ],
        "related": [
            "wit09/concept/descent-procedure",
            "wit09/concept/wilson-thooft-operators",
            "wit09/concept/dual-classes-formula",
        ],
        "sources": [
            source("§2.9 评注 2.1", 16,
                   "commutes with the generator Q of the topological supersymmetry",
                   "ch-04.tex", 50, 60, "$x_i(\\mathcal{S})$ 与 $Q$ 交换，故为可观测量"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.9 评注 2.1（印 16）改写；$\\mathcal{S}$ 取左边界的论证见印 16 末至印 17 首。",
    },
]

if __name__ == "__main__":
    emit(CARDS)
