#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""wit09 概念卡 C 组（§2.10–§3.5，pp.17–36，9 张）。

运行：python datasets/wit09/tools/_gen_concepts_c.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _gen_common import emit, source  # noqa: E402

CARDS = [
    {
        "id": "wit09/concept/dual-quadratic-forms",
        "type": "concept",
        "track": "§2.10",
        "title": "两侧的不变二次型与 $n_{\\mathfrak g}$ 因子",
        "aliases": ["不变二次型", "dual quadratic forms", "$n_{\\mathfrak g}$", "Weyl 不变多项式"],
        "summary": "$\\mathfrak{t}$ 与 $\\mathfrak{t}^\\vee$ 互为对偶向量空间且 Weyl 群相同，因此 $\\mathfrak{t}$ 上的不变二次型 $\\gamma$ 对应 $\\mathfrak{t}^\\vee$ 上的 $\\gamma^\\vee$，形式上写成 $\\gamma^\\vee=\\gamma^{-1}$。但两侧之间真正自然的关系还要多一个因子 $n_{\\mathfrak g}$（长根与短根长度平方之比），因此原文最终写 $\\gamma^\\vee=\\frac{1}{n_{\\mathfrak g}}\\gamma^{-1}$。",
        "question": "$\\gamma^\\vee=\\gamma^{-1}$ 与 $\\gamma^\\vee=\\frac{1}{n_{\\mathfrak g}}\\gamma^{-1}$ 差在哪里？这个因子从哪儿冒出来？",
        "definition": {
            "text": "设 $\\gamma$、$\\gamma^\\vee$ 分别是 $\\mathfrak{g}$、$\\mathfrak{g}^\\vee$ 上的不变二次型；限制到 $\\mathfrak{t}$、$\\mathfrak{t}^\\vee$ 时互为逆矩阵，故形式地写 $\\gamma^\\vee=\\gamma^{-1}$。把两侧的二次型按 Killing 型归一后，自然关系里多出 $n_{\\mathfrak g}$，即 $\\gamma^\\vee=\\frac{1}{n_{\\mathfrak g}}\\gamma^{-1}$。",
            "notation": "$n_{\\mathfrak g}$：长根与短根长度平方之比；$\\mathcal{P}_i$：$\\mathfrak{g}$ 上 $d_i$ 次不变多项式；$\\mathcal{P}^\\vee_i$：$\\mathfrak{g}^\\vee$ 上的对应物。",
        },
        "key_points": [
            "「互为逆矩阵」只在限制到极大环面时成立：$\\gamma|_{\\mathfrak t}$ 与 $\\gamma^\\vee|_{\\mathfrak t^\\vee}$ 是互逆矩阵，因此形式记号 $\\gamma^\\vee=\\gamma^{-1}$ 是可以理解的简写。",
            "多出的 $n_{\\mathfrak g}$ 不是归一化的任意选择：它来自长根/短根长度平方比，是两侧 Killing 型之间的固有比例。",
            "对应关系是 $P_i\\leftrightarrow(\\gamma^\\vee)^{d_i}P^\\vee_i$：把 $\\mathfrak{g}$ 上的 $d_i$ 次不变多项式送到 $\\mathfrak{g}^\\vee$ 上同次的多项式，幂次 $d_i$ 就是为此而设。",
            "在 $G=SU(N)$ 这类单根情形 $n_{\\mathfrak g}=1$，因子不显；只有在 $B_n,C_n,G_2,F_4$ 这类有长短根分裂的群里它才起作用。",
        ],
        "formulas": [
            r"$\gamma^\vee=\gamma^{-1}$（限制到 $\mathfrak t$、$\mathfrak t^\vee$ 时为互逆矩阵）",
            r"$\gamma^\vee=\frac{1}{n_{\mathfrak g}}\gamma^{-1}$",
            r"$P_i\ \leftrightarrow\ (\gamma^\vee)^{d_i}P^\vee_i$",
        ],
        "pitfalls": [
            "不要在 $n_{\\mathfrak g}=1$ 的例子里验证这条公式后就以为因子恒为 $1$：原文特意强调两侧的自然关系「确实含有」这个因子。",
            "不要把 $\\gamma^{-1}$ 当成矩阵逆作用于每个分量：它是把 $\\mathfrak{t}^\\vee$ 上的二次型与 $\\mathfrak{t}$ 上的二次型配对，作用在多项式的系数上。",
        ],
        "related": [
            "wit09/concept/characteristic-classes",
            "wit09/concept/dual-classes-formula",
            "wit09/concept/principal-sl2",
        ],
        "sources": [
            source("§2.10 一段群论插曲", 18,
                   "restrict to a Weyl-invariant polynomial on t",
                   "ch-05.tex", 10, 20, "从 $\\mathfrak g$ 过渡到 $\\mathfrak t$ 再回到 $\\mathfrak g^\\vee$"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.10（印 18–19）与式 (2.11)(2.13) 改写；$n_{\\mathfrak g}$ 的说明见印 18 末；原注 6 给出 $\\tau$ 与 $\\gamma$ 的归一。",
    },
    {
        "id": "wit09/concept/dual-classes-formula",
        "type": "concept",
        "track": "§2.11",
        "title": "对偶侧的特征类公式 (2.14)–(2.18)",
        "aliases": ["式 (2.18)", "对偶特征类公式", "dual characteristic class", "$x_i$ 的 $\\wh B$-模型表达式"],
        "summary": "把 (2.14) 的 $P_i(\\sigma)=(\\sqrt{n_{\\mathfrak g}}\\,\\gamma^\\vee)^{d_i}P^\\vee_i(\\sigma^\\vee)$ 代进 $\\wh B$-模型的特征类，并利用 $\\sigma^\\vee$ 幂零故 $P^\\vee_i(\\sigma^\\vee)=0$，得到 $\\int_{\\mathcal S}\\mathcal{P}^{\\vee(2)}_i=(\\gamma^\\vee)^{-1}\\partial P^\\vee_i/\\partial\\sigma^\\vee$；再乘上 $d_i$ 次幂就得到最终公式 $x_i=n_{\\mathfrak g}^{d_i/2}(\\gamma^\\vee)^{d_i-1}\\partial P^\\vee_i(\\sigma^\\vee)/\\partial\\sigma^\\vee$，即 $x_i$ 在 $\\wh B$-模型里作用于 $R^\\vee$ 的方式。",
        "question": "$x_i$ 在 $\\wh B$-模型里究竟是谁？为什么它恰好落在 $\\mathfrak{g}^\\vee$ 上、从而能作用在 $R^\\vee$ 上？",
        "definition": {
            "text": "由 (2.14)，$\\mathfrak{g}$ 上的 $P_i$ 对应 $\\mathfrak{g}^\\vee$ 上的 $(\\sqrt{n_{\\mathfrak g}}\\gamma^\\vee)^{d_i}P^\\vee_i$。在 $\\wh B$-模型里 $\\sigma^\\vee$ 幂零，故 $P^\\vee_i(\\sigma^\\vee)=0$；下降给出 $\\mathcal{P}^{\\vee(2)}_i=\\langle\\partial P^\\vee_i/\\partial\\sigma^\\vee,\\star F\\rangle+\\langle\\partial^2P^\\vee_i/\\partial\\sigma^{\\vee2},\\psi\\wedge\\psi\\rangle$，沿 $\\mathcal S$ 积分得 (2.17)，再合并即得 (2.18)。",
            "notation": "$\\star F$：$\\wh B$-模型里代替曲率二形式的对象；$(\\gamma^\\vee)^{-1}$：把 $(\\mathfrak{g}^\\vee)^*$ 的元素送回 $\\mathfrak{g}^\\vee$ 的映射。",
        },
        "key_points": [
            "$\\sigma^\\vee$ 幂零是整条推导的枢纽：它让 $P^\\vee_i(\\sigma^\\vee)=0$，于是 $\\mathcal{P}^{\\vee(2)}_i$ 里只剩 $\\partial P^\\vee_i/\\partial\\sigma^\\vee$ 与 $\\partial^2P^\\vee_i/\\partial\\sigma^{\\vee2}$ 两项。",
            "原文对 (2.17) 的解释：$\\partial P_i/\\partial\\sigma^\\vee$ 是 $(\\mathfrak{g}^\\vee)^*$ 的元素，$(\\gamma^\\vee)^{-1}$ 把 $(\\mathfrak{g}^\\vee)^*$ 送回 $\\mathfrak{g}^\\vee$，所以右边是 $\\mathfrak{g}^\\vee$ 的元素，也就是作用在 $\\MH=R^\\vee$ 上的算子。",
            "取 $P_i$ 为 $2$ 次（即不变二次型）时，$\\partial P/\\partial\\sigma^\\vee$ 是 $\\sigma^\\vee$ 的线性倍，而 $\\sigma^\\vee$ 在 Nahm 解里是主 $\\SL_2$ 的升算子；于是「次数为 $2$ 的类 $x$ 映到主 $\\SL_2$ 的升算子」这条 §1.3 的陈述被算出来了。",
            "结果对 $\\gamma^\\vee$ 的选取无关：右边对 $\\sigma^\\vee$ 是 $d_i-1$ 次齐次的，改变 $\\gamma^\\vee$ 可由重标度 $\\sigma^\\vee$ 吸收，而同一个重标度对所有 $i$ 通用。",
        ],
        "formulas": [
            r"$P_i(\sigma)=(\sqrt{n_{\mathfrak g}}\,\gamma^\vee)^{d_i}P^\vee_i(\sigma^\vee)$",
            r"$\int_{\mathcal S}\mathcal{P}^{\vee(2)}_i=(\gamma^\vee)^{-1}\dfrac{\partial P^\vee_i}{\partial\sigma^\vee}$",
            r"$x_i=n_{\mathfrak g}^{d_i/2}(\gamma^\vee)^{d_i-1}\dfrac{\partial P^\vee_i(\sigma^\vee)}{\partial\sigma^\vee}$",
        ],
        "pitfalls": [
            "底本式 (2.15) 左端印作 $P^{(2)}_i$ 而漏了 $\\vee$，按上下文应为 $\\mathcal{P}^{\\vee(2)}_i$；译文照录字形并加译者注（疑点 Q-19）。",
            "不要以为 $x_i$ 是「$\\wh A$-模型的对象」：$x_i$ 原本由 $\\wh A$ 侧定义，这里给出的是它在 $\\wh B$ 侧的表达式，两者由对偶等同，不是同一个构造。",
        ],
        "related": [
            "wit09/concept/dual-quadratic-forms",
            "wit09/concept/characteristic-classes",
            "wit09/deriv/dual-class-formula",
        ],
        "sources": [
            source("§2.11 余下的步骤", 20,
                   "An illuminating special case of this result",
                   "ch-05.tex", 85, 95, "$d_i=2$ 时 $x$ 映到主 $\\SL_2$ 升算子"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.11（印 19–21）与式 (2.14)–(2.18) 改写；$\\gamma^\\vee$ 无关性的说明见印 21。",
    },
    {
        "id": "wit09/concept/compatibility-with-fusion",
        "type": "concept",
        "track": "§2.12",
        "title": "与融合的相容性",
        "aliases": ["与融合的相容性", "compatibility with fusion", "融合", "式 (2.19)(2.20)"],
        "summary": "把单标记点推广到多点 $w_\\alpha$ 时，$\\wh A$ 侧的态空间是张量积 $\\MH=\\otimes_\\alpha H^*(\\bar\\NN(\\rho_\\alpha))$，$\\wh B$ 侧是 $\\otimes_\\alpha R^\\vee_\\alpha$；而 $x_i$ 的作用在把若干 $w_\\alpha$ 融合（即取算子积展开）之后不变。因此 $x_i$ 的作用与 Wilson/'t Hooft 算子的算子积展开可交换，这正是 §1.5 要补的相容性。",
        "question": "为什么「融合」这种几何操作不会改变 $x_i$ 的作用？",
        "definition": {
            "text": "对多点 $w_\\alpha\\in W$（各标以 $R^\\vee_\\alpha$），$\\wh A$-模型态空间为 $\\MH=\\otimes_\\alpha H^*(\\bar\\NN(\\rho_\\alpha))$，$\\wh B$-模型为 $\\MH=\\otimes_\\alpha R^\\vee_\\alpha$。取包住全部 $w_\\alpha$ 的固定时刻二维球面 $\\mathcal S$，拓扑不变性允许把它推到过去（作用在 $n$ 个独立点上）或推到未来（点已按若干组融合），两种算法给出同一 $x_i(\\mathcal S)$。",
            "notation": "$\\alpha$：标记点指标；$\\rho_\\alpha$：对应的型；$\\mathcal S$：包住所有 $w_\\alpha$ 的二维球面（同调于各 $\\mathcal S_\\alpha$ 之和）。",
        },
        "key_points": [
            "融合不改变 $x_i$ 的理由是拓扑的：$\\mathcal S$ 的位置可以移动，而 $x_i(\\mathcal S)$ 只依赖同调类；原文说「把某些点融合后 $x_i$ 什么都不发生」。",
            "$\\mathcal S$ 同调于各 $\\mathcal S_\\alpha$（只包住单个 $w_\\alpha$ 的二维闭链）之和，因此 $\\int_{\\mathcal S}\\mathcal{P}_i^{(2)}=\\sum_\\alpha\\int_{\\mathcal S_\\alpha}\\mathcal{P}_i^{(2)}$；$\\wh B$ 侧同理，于是 $x_i$ 的作用是「分别作用再相加」。",
            "这正是 §1.4 里 $\\mathcal{T}$ 作用与 (1.8) 相容的规范理论解释：$\\mathcal{T}$ 是来自主 $\\SL_2$ 极大环面的对称性，而 $x_i$ 生成它的作用。",
            "图 6 把 OPE 画成随时间变化的过程：过去 $n$ 个独立点，未来按若干组融合；$\\mathcal S$ 放在任一处都给出同一个算子。",
        ],
        "formulas": [
            r"$\MH=\otimes_\alpha H^*(\bar\NN(\rho_\alpha))$",
            r"$\MH=\otimes_\alpha R^\vee_\alpha$",
            r"$\int_{\mathcal S}\mathcal{P}_i^{(2)}=\sum_\alpha\int_{\mathcal S_\alpha}\mathcal{P}_i^{(2)}$",
        ],
        "pitfalls": [
            "不要以为融合是「物理过程」：它是算子积展开的几何图像，在拓扑场论里移动 $\\mathcal S$ 不改变可观测量。",
            "不要把 $\\mathcal S$ 与 $\\mathcal S_\\alpha$ 混为一谈：$\\mathcal S$ 包住全部点，$\\mathcal S_\\alpha$ 只包住一个；两者同调关系是整条论证的关键。",
        ],
        "related": [
            "wit09/concept/ope-decomposition",
            "wit09/concept/thooft-part-of-state",
            "wit09/deriv/degree-grading-to-t3",
        ],
        "sources": [
            source("§2.12 与融合的相容性", 21,
                   "nothing happens to xi if we fuse together some of the points",
                   "ch-05.tex", 115, 122, "融合不改变 $x_i$"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §2.12（印 21–23）与式 (2.19)(2.20) 改写；图 5、图 6 见印 22。",
    },
    {
        "id": "wit09/concept/twisting",
        "type": "concept",
        "track": "§3.1",
        "title": "扭化：从 $\\mathcal{N}=4$ 超 Yang-Mills 到拓扑场论",
        "aliases": ["扭化", "twisting", "拓扑扭化", "拓扑超对称"],
        "summary": "扭化把超对称代数里的旋转群与 R-对称群做一个对角嵌入，使得一部分超对称变成标量（从而在任意流形上定义）；$\\mathcal{N}=4$ 情形下 $\\Spin(6)/\\Z_2$ 里的 $SO(4)\\times SO(2)$ 给出所需嵌入，扭化后的超对称 $Q$ 满足 $Q^2=0$，于是可以取上同调得到拓扑场论。",
        "question": "扭化到底改变了理论的什么？为什么必须要求 $Q$ 在扭化后是标量？",
        "definition": {
            "text": "取欧氏 $\\R^4$ 上的 $\\mathcal{N}=4$ 超 Yang-Mills。旋转群为 $\\Spin(4)$，R-对称群为 $\\Spin(6)$。$SO(6)=\\Spin(6)/\\Z_2$ 有明显子群 $SO(4)\\times SO(2)$；取 $\\lambda:\\Spin(4)\\to\\Spin(6)$ 为该子群中 $\\Spin(4)$ 因子的同构，用 $(1\\times\\lambda)$ 把旋转与 R-对称对角化，即得扭化。扭化后某个超对称 $Q$ 成为标量，$Q^2=0$，取 $Q$-上同调即得拓扑场论。",
            "notation": "$V_\\pm$：$\\Spin(4)$ 的两个二重覆盖旋量表示（各二维）；$U_\\pm$：$\\Spin(6)$ 的旋量表示（各四维）；$Q$：扭化后的标量超对称。",
        },
        "key_points": [
            "扭化的判据是「$Q$ 必须是标量」：只有标量超对称才能在任意（而非平行化）流形上定义，从而得到真正拓扑的场论。",
            "对 $\\mathcal{N}=4$，超对称按 $V_+\\otimes U_+\\oplus V_-\\otimes U_-$ 变换；在 $\\Spin(4)\\times\\Spin(2)$ 下 $U_\\pm$ 分解为 $U_+=V_+^{1}\\oplus V_-^{-1}$、$U_-=V_+^{-1}\\oplus V_-^{1}$，故不变超对称是 $V_+\\otimes V_+^{1}$ 与 $V_-\\otimes V_-^{1}$ 里的单态。",
            "由此得到两个独立的标量超对称 $Q_+,Q_-$，任意复线性组合 $Q=uQ_++vQ_-$（$u,v$ 不全为零）都满足扭化条件，且都给出拓扑场论；不同 $(u,v)$ 给出不同理论，包括 $\\wh A$、$\\wh B$ 与「量子几何 Langlands」那一个。",
            "$\\mathcal{N}=4$ 的共形不变性是扭化可行的原因：原文指出，若必须用到共形不变性，就构造不出与 $\\mathcal{N}=2$ 扭化类似的东西，因为 $\\mathcal{N}=2$ 在量子层面并不共形不变。",
        ],
        "formulas": [
            r"$\mathcal{Y}=V_+\otimes U_+\oplus V_-\otimes U_-$",
            r"$U_+=V_+^{1}\oplus V_-^{-1}$，$U_-=V_+^{-1}\oplus V_-^{1}$",
            r"$Q=uQ_++vQ_-$",
        ],
        "pitfalls": [
            "不要把扭化当成「改换流形」：它改的是理论的场内容与超对称的作用方式，流形不变。",
            "不要以为任选 $Q$ 都一样：原文说 $Q$ 满足扭化条件（应力张量可写成 $T=\\{Q,\\Lambda\\}$），但不同 $Q$ 给出不同拓扑场论，$\\wh A$ 与 $\\wh B$ 就是两个极端。",
        ],
        "related": [
            "wit09/concept/ahat-bhat-models",
            "wit09/concept/twisted-scalars",
            "wit09/concept/ghost-number",
        ],
        "sources": [
            source("§3 引论与 §3.1 扭化", 23,
                   "The original example involved starting with N = 2 super Yang-Mills theory",
                   "ch-06.tex", 8, 18, "最初的例子：从 $\\mathcal N=2$ 出发"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §3 引论与 §3.1（印 23–25）改写；式 (3.1)(3.4)(3.5)(3.7) 见印 23–25。",
    },
    {
        "id": "wit09/concept/twisted-scalars",
        "type": "concept",
        "track": "§3.2",
        "title": "扭化理论中的标量场 $\\Phi_I$",
        "aliases": ["扭化理论中的标量场", "六个标量场", "$\\Phi_I=A_{4+I}$", "twisted scalars"],
        "summary": "扭化后，$\\mathcal{N}=4$ 的规范场与六个标量场被打包成一个「一形式」 $\\wh A=\\sum_I A_I dx_I+\\sum_J A_J dx_J$，六个标量场 $\\Phi_I=A_{4+I}$ 按 $\\SO(6)$ 的向量表示变换。按 $SO(4)\\times SO(2)$ 分裂，其中四个是 $M$ 上的一形式，两个是标量；在三维约化下 $\\Spin(2)$ 又被提升为 $\\Spin(3)$，得到 $X_1,X_2,X_3$，而 $X_3$ 就是 $\\phi_y$。",
        "question": "扭化后标量场为什么与一形式混在一起？六个标量分成「上」与「下」的依据是什么？",
        "definition": {
            "text": "扭化后写成 $\\wh A=\\sum_{I=1}^{4}A_I dx_I+\\sum_{J=1}^{6}A_J dx_J$，并把标量场记作 $\\Phi_I=A_{4+I}$（$I=1,\\dots,6$），它们在 $\\SO(6)$ 的向量表示里。按 (3.3) 的 $SO(4)\\times SO(2)$ 分块，$\\Phi$ 分裂为在 $SO(4)$ 下变换的「上」分量（$M$ 上的一形式，即 $\\phi$）与在 $SO(2)$ 下变换的「下」分量（两个标量，组合成 $\\sigma$）。",
            "notation": "$\\wh A$：扭化后的「联络」；$\\Phi_I$：六个标量场；$\\sigma=(X_1+iX_2)/\\sqrt2$：荷为 $2$ 的复标量；$X_3=\\phi_y$。",
        },
        "key_points": [
            "把标量与一形式合写成一个对象，是扭化后超对称代数的新组织方式：$\\wh A$ 的各个分量在扭化后的超对称下互相变换。",
            "在四维模型里只有 $SO(2)$ 部分可见（就是鬼数）；在 $M=M_3\\times M_1$ 的约化里，$M_1$ 的余切丛平凡，故那个「上」分量变成标量，于是 $\\Spin(2)$ 被提升为 $\\Spin(3)$。",
            "原文特别指出第四个「上」分量在 $M_1$ 上是一形式，但 $M_1$ 的余切丛完全平凡（拓扑、度量、Riemann 联络三重意义上），所以扭化对这个方向没有内容。",
            "由此 $X_3=\\phi_y$，而 $\\sigma$ 的荷为 $2$：这两条事实是 §2.6 把 Nahm 方程读成 $\\wh B$-模型方程的根据。",
        ],
        "formulas": [
            r"$\wh A=\sum_{I=1}^{4}A_I\,dx_I+\sum_{J=1}^{6}A_J\,dx_J$",
            r"$\Phi_I=A_{4+I}\quad(I=1,\dots,6)$",
            r"$\sigma=(X_1+iX_2)/\sqrt2$，$X_3=\phi_y$",
        ],
        "pitfalls": [
            "不要把这六个标量当成六个独立自由度：扭化把它们与规范场的分量组织进同一个 $\\wh A$，物理自由度数目由超对称固定。",
            "不要把 $\\Spin(2)\\to\\Spin(3)$ 的提升当成对称性的扩大：它是约化到 $M_3\\times M_1$ 之后才出现的，四维理论里只有 $\\Spin(2)$。",
        ],
        "related": [
            "wit09/concept/twisting",
            "wit09/concept/nahm-equations",
            "wit09/concept/ghost-number",
        ],
        "sources": [
            source("§3.2 扭化理论中的标量场", 27,
                   "The Spin(2) global symmetry of N = 4 twisted super Yang-Mills theory on a generic M is now promoted to Spin(3), rotating X1, X2, X3.",
                   "ch-06.tex", 106, 115, "$\\Spin(2)$ 提升为 $\\Spin(3)$"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §3.2（印 27–28）改写；六个标量在 $\\SO(6)$ 向量表示里的事实见印 27 首。",
    },
    {
        "id": "wit09/concept/three-dimensional-construction",
        "type": "concept",
        "track": "§3.3",
        "title": "三维中更一般的构造：$M=M_3\\times S^1$",
        "aliases": ["三维构造", "$M_3\\times S^1$", "three-dimensional construction", "新拓扑场论"],
        "summary": "取 $M=M_3\\times S^1$ 且只要求 $Q$ 有 $\\Spin'(3)$ 而不要求 $\\Spin'(4)$ 不变性，就得到一族新的拓扑场论：超对称按 $\\mathcal{Y}=V\\otimes V_1\\otimes V_2\\otimes\\C^2$ 变换，其中 $V$ 是 $S^1$ 旋转生成元，$\\{Q_\\alpha,Q_\\beta\\}=\\delta_{\\alpha\\beta}V$。于是 $Q^2=V\\ne0$，只在 $V$-不变态上才有 $Q^2=0$，上同调仍然定义得出来。",
        "question": "$Q^2\\ne0$ 时怎么还能取上同调？这个三维理论跟几何 Langlands 有什么关系？",
        "definition": {
            "text": "设 $M=M_3\\times S^1$，只要求 $Q$ 在把 $\\lambda$ 限制到 $\\Spin(3)$ 所得的 $\\Spin'(3)$ 下不变。此时 $J\\cong V_2\\otimes\\C^2$（四维），$\\mathcal{Y}=V\\otimes V_1\\otimes V_2\\otimes\\C^2$；$Q$ 位于 $\\C^2$ 因子，故 $\\{Q_\\alpha,Q_\\beta\\}=\\delta_{\\alpha\\beta}V$。在 $V$-不变子空间上 $Q^2=0$，可取上同调。",
            "notation": "$V$：$S^1$ 旋转的生成元（也是 $\\Spin'(3)$ 的生成元）；$V_1,V_2$：$\\Spin_1(3)$、$\\Spin_2(3)$ 的二维旋量表示；$F_\\C=\\SL(2,\\C)$。",
        },
        "key_points": [
            "关键松动是「只要求 $\\Spin'(3)$ 不变」：在四维必须要求 $\\Spin'(4)$ 不变才能扭化，降到三维后条件变弱，于是多出一整族解。",
            "超对称代数的中心荷变成了 $V$（$S^1$ 旋转），所以 $Q^2\\ne0$；这本来会毁掉上同调，但因为 $V$ 是紧生成元、谱离散，可以只在 $V=0$ 的本征态上取上同调。",
            "由此得到的三个理论：$\\CP^1$ 族的两个端点分别等价于 $G^\\vee$ 的 $\\wh B$/ $G$ 的 $\\wh A$（即普通的 $\\wh A$/$\\wh B$），generic 点是量子几何 Langlands，另外还有一个只带 $\\Z_2$ 分级、不区分 $G$ 与 $G^\\vee$ 的新理论。",
            "新理论只区分 $\\Z_2$：$\\CP^1$ 族的二次超曲面上的补集被 $F_\\C\\times\\C^*$ 传递地作用，稳定子为 $\\{\\pm1\\}$，故不再有 $\\C^*$ 分级。",
        ],
        "formulas": [
            r"$\mathcal{Y}=V\otimes V_1\otimes V_2\otimes\C^2$",
            r"$\{Q_\alpha,Q_\beta\}=\delta_{\alpha\beta}V$",
            r"$P(J)\cong\CP^3$，二次超曲面 $Q\cong\CP^1\times\widetilde{\CP}^1$",
        ],
        "pitfalls": [
            "不要以为 $Q^2\\ne0$ 就做不出拓扑场论：原文的做法是先把 $V$ 对角化、限制到 $V=0$ 的部分，再取 $Q$-上同调。",
            "不要把「三维」读成「把四维理论紧化」：原文明确说这是**约化**（reduction，丢掉 $S^1$ 方向的依赖）而不是紧化，紧化会保留无穷多 Kaluza-Klein 模。",
        ],
        "related": [
            "wit09/concept/twisting",
            "wit09/concept/theta-descent",
            "wit09/deriv/q2-torsion-normalization",
        ],
        "sources": [
            source("§3.3 三维中更一般的构造", 28,
                   "We will now make a digression aimed at making contact with some recent mathematical work [8].",
                   "ch-07.tex", 1, 10, "§3.3 的缘起：与 [8] 的数学工作接轨"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §3.3（印 28–31）改写；式 (3.8)(3.9) 与 $\\CP^1$ 族的三分见印 29–30。",
    },
    {
        "id": "wit09/concept/theta-descent",
        "type": "concept",
        "track": "§3.3.1",
        "title": "某个上同调元素的消失：$\\Theta$、$\\nu$ 与 $\\widetilde\\nu$",
        "aliases": ["某个上同调元素的消失", "$\\Theta$ 与 Chern-Simons", "式 (3.14)", "vanishing of a cohomology element"],
        "summary": "在三维构造里，瞬子数 $\\nu=\\int_M\\mathcal{P}^{(4)}$ 与 $\\widetilde\\nu=\\int_M\\mathcal{P}^{(3)}\\wedge dy$ 这两个量与超对称 $Q,Q'$ 构成超代数 $\\{Q,Q'\\}=V$；用 Chern-Simons 三形式造出 $\\Theta=\\int_M\\mathrm{CS}(A)\\wedge dy$ 后得到 $[V,\\Theta]=\\nu$、$[Q,\\Theta]=\\widetilde\\nu$，从而使 $\\nu-\\{Q,[Q',\\Theta]\\}$ 是 $Q$-交换子，于是 $\\nu$ 在 $Q$-上同调里为零（在 $\\widetilde\\nu$ 为零的扇区）。",
        "question": "$\\nu$（瞬子数）为什么会在 $Q$-上同调里消失？$\\Theta$ 是怎么被找到的？",
        "definition": {
            "text": "$\\nu=\\int_M\\mathcal{P}^{(4)}=\\frac{1}{8\\pi^2}\\int_M\\Tr F\\wedge F$ 是瞬子数；$\\widetilde\\nu=\\int_M\\mathcal{P}^{(3)}\\wedge dy$（$\\int_{S^1}dy=1$）。取 $\\Theta=\\int_M\\mathrm{CS}(A)\\wedge dy$，其中 $\\mathrm{CS}(A)=\\frac{1}{8\\pi^2}\\Tr(A\\wedge dA+\\frac23A\\wedge A\\wedge A)$ 取值于 $\\R/\\Z$。",
            "notation": "$\\mathcal P^{(r)}$：下降算子（略去下标 $i$）；$\\mathrm{CS}$：Chern-Simons 三形式；$Q'$：另一个标量超对称。",
        },
        "key_points": [
            "整条论证的形状是标准的上同调消去：若能写成 $[V,\\Theta]=\\nu$ 且 $[Q,\\Theta]=\\widetilde\\nu$，则由 $\\{Q,Q'\\}=V$ 得 $\\{Q',\\widetilde\\nu\\}=\\nu-\\{Q,[Q',\\Theta]\\}$，故在 $\\widetilde\\nu=0$ 的扇区 $\\nu$ 是 $Q$-交换子。",
            "$\\Theta$ 的来源是 Chern-Simons 的「绕圆跳变」：$f(y)=\\int_{M_3\\times y}\\mathrm{CS}(A)$ 绕 $S^1$ 一圈跳 $\\nu$，这解释了为什么 $[V,\\Theta]=\\nu$。",
            "物理上这意味着瞬子数在三维理论里不是独立的拓扑荷，而被 $S^1$ 上的平移（$V$）吸收；原文由此说新理论「只带 $\\Z_2$ 分级」。",
            "原文的注 3.3 补充：若把 $\\int_M\\mathcal{P}_i^{(4)}$ 的扰动也算进来，会得到 $\\Z_{2d_i-4}$ 分级，因此这个「消失」是 $\\Z_2$ 情形下的说法。",
        ],
        "formulas": [
            r"$\nu=\frac{1}{8\pi^2}\int_M\Tr F\wedge F$",
            r"$[V,\Theta]=\nu$，$[Q,\Theta]=\widetilde\nu$",
            r"$\{Q',\widetilde\nu\}=\nu-\{Q,[Q',\Theta]\}$",
        ],
        "pitfalls": [
            "不要把 $\\Theta$ 当成一个普通的可观测量：它只定义到 $\\R/\\Z$，因此 $[V,\\Theta]=\\nu$ 是「跳变」意义下的等式。",
            "不要忽略 $\\widetilde\\nu=0$ 的前提：$\\nu$ 只在 $\\widetilde\\nu$ 为零的扇区才是 $Q$-交换子，这就把理论按 $\\Z_2$ 分级。",
        ],
        "related": [
            "wit09/concept/three-dimensional-construction",
            "wit09/concept/descent-procedure",
            "wit09/concept/uniqueness-nahm",
        ],
        "sources": [
            source("§3.3.1 某个上同调元素的消失", 31,
                   "Vanishing Of A Certain Element Of Cohomology.",
                   "ch-07.tex", 54, 62, "§3.3.1 标题：某个上同调元素的消失"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §3.3.1（印 31–32）与式 (3.11)–(3.14) 改写；注 3.3 的 $\\Z_{2d_i-4}$ 分级见印 32。",
    },
    {
        "id": "wit09/concept/uniqueness-nahm",
        "type": "concept",
        "track": "§3.4",
        "title": "Nahm 方程解的唯一性：Kronheimer 的模空间",
        "aliases": ["Nahm 方程解的唯一性", "Kronheimer 模空间", "Slodowy 切片", "$X(G^\\vee)$"],
        "summary": "在正则 Nahm 极的边界条件下，Nahm 方程在 $[0,L]$ 上的解就是 $\\vec X=\\vec t/y$（模正则项），而正则项又被 $y=L$ 端的边界条件固定，故解唯一。背后的数学是 Kronheimer 的构造：$\\vec X$ 在无穷远的行为给出矩映射 $\\vec\\mu=X(0)$，模空间在 $\\vartheta=0$ 时是超 Kähler 流形 $X(G^\\vee)$，在任一复结构下同构于幂零锥；一般 $\\vartheta$ 时是 Slodowy 切片。",
        "question": "为什么“解唯一”这件事需要一个模空间定理来支撑？",
        "definition": {
            "text": "Nahm 方程的奇异解 $\\vec X=\\vec t/y$ 给出 $y=0$ 端的边界条件；解在 $y\\to\\infty$ 的渐近行为定义矩映射 $\\vec\\mu=\\vec X(0)$。Kronheimer 证明：$\\vec X$ 在 $[L,\\infty)$ 上以 $X(\\vec t^\\vee)$ 为模空间，其中 $X(G^\\vee)$ 是超 Kähler 流形，任一复结构下同构于幂零锥，$G^\\vee$ 的作用为 $\\vec X\\mapsto g\\vec Xg^{-1}$，矩映射为 $\\vec\\mu=\\vec X(0)$。",
            "notation": "$\\vec t^\\vee$：$\\mathfrak{su}(2)$ 三元组的像；$X(G^\\vee)$：Kronheimer 的模空间；$[L,\\infty)$：半直线；$\\vec\\mu$：矩映射。",
        },
        "key_points": [
            "唯一性分两步：先由 $y=0$ 端的奇异行为定出 $\\vec X=\\vec t/y$（模正则项），再由 $y=L$ 端的边界条件把正则项钉死；原文在 §2.7 就说了这个结论，§3.4 给出证明。",
            "$\\vartheta=0$（即 $\\vec t^\\vee=0$）时模空间是 $X(G^\\vee)$，它超 Kähler 且在任一复结构下同构于 $\\mathfrak{g}^\\vee_\\C$ 的幂零锥；这是 Kronheimer 的定理 [14]。",
            "一般 $\\vartheta$ 时模空间是幂零元 $t_1+it_2$ 处的 Slodowy 切片：这正是原文能声称“对任意 $\\vartheta$ 都唯一”的依据。",
            "原注 9 补充：Kronheimer 的推广允许 $\\vec X$ 在无穷远与 $\\vec t^\\vee$ 的指定三元组共轭，这解释了 $\\vec t^\\vee$ 的选取自由度。",
        ],
        "formulas": [
            r"$\vec X=\vec t/y$（$y\to0$ 的奇异行为）",
            r"$\vec X(L)=\vec\mu$（矩映射）",
            r"$\vec\mu=\vec X(0)$（在 $[L,\infty)$ 上）",
        ],
        "pitfalls": [
            "不要把 $X(G^\\vee)$ 与 $\\bar\\NN(\\rho)$ 弄混：前者是 Nahm 方程在四维设定下的模空间（超 Kähler），后者是 Hecke 修正的模空间（Schubert 闭链）；两者在本文里通过态空间对上。",
            "不要以为 $\\vec X=\\vec t/y$ 是“唯一解”的完整表述：它只是 $y\\to0$ 的渐近形式，正则项与 $y=L$ 端条件才一起定出唯一解。",
        ],
        "related": [
            "wit09/concept/regular-nahm-pole",
            "wit09/concept/nahm-equations",
            "wit09/deriv/nahm-pole-principal-sl2",
        ],
        "sources": [
            source("§3.4 Nahm 方程解的唯一性", 33,
                   "Uniqueness Of The Solution Of Nahm’s Equation.",
                   "ch-07.tex", 100, 110, "§3.4 标题：解的唯一性"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §3.4（印 33–34）与式 (3.15)(3.16) 改写；Slodowy 切片与原注 9 见印 33–34。",
    },
    {
        "id": "wit09/concept/universal-kernel",
        "type": "concept",
        "track": "§3.5",
        "title": "几何 Langlands 的普遍核与 brane 的折叠构造",
        "aliases": ["普遍核", "universal kernel", "brane 构造", "$\\widetilde{\\mathcal{B}}$"],
        "summary": "几何 Langlands 的普遍核在规范理论里被描述为一个 brane：它住在乘积理论 $\\wh A(G)\\times\\wh B(G^\\vee)$ 里，具有特定的整体对称性。原文的思路是把 $\\R^4$ 分成两半、各放一个理论，再要求 $\\OSp(4|4)\\subset\\PSU(2,2|4)$ 不变性，通过“折叠”得到这个 brane；Dirichlet 边界条件的对偶正是它的一个成分。",
        "question": "为什么“普遍核”要用 brane 的语言写？折叠构造在做什么？",
        "definition": {
            "text": "在乘积理论 $\\wh A(G)\\times\\wh B(G^\\vee)$ 里，普遍核是满足特定整体对称性条件的 brane $\\widetilde{\\mathcal{B}}$。构造上把 $\\R^4$ 沿一个三维超平面分成两半，一半放 $\\wh A(G)$、另一半放 $\\wh B(G^\\vee)$，并要求联合系统在 $\\OSp(4|4)\\subset\\PSU(2,2|4)$ 下不变，再把两半对接起来。",
            "notation": "$\\wh A(G)$、$\\wh B(G^\\vee)$：两侧的拓扑场论；$\\OSp(4|4)\\subset\\PSU(2,2|4)$：超共形对称性；$\\widetilde{\\mathcal{B}}$：普遍核 brane。",
        },
        "key_points": [
            "核而不是函数：几何 Langlands 的对偶不是把每个对象逐个配对，而是一个“核”把 $\\wh A(G)$ 的对象送到 $\\wh B(G^\\vee)$ 的对象；brane 就是核的规范理论实现。",
            "fold 构造的必要性在于两侧理论定义在同一个四维流形上：只在同一时空里放两个理论并施加联合超对称，才谈得上“核”。",
            "Dirichlet 边界条件的对偶是核的一个成分：原文说只要理解了描述该对偶的主要成分——三维超共形场论 $T(G^\\vee)$——就理解了核；$T(G)$ 与 $T(G^\\vee)$ 的镜对称（原注 10）是关键工具。",
            "结论的强度是“框架级”的：原文并没有给出核的完整显式描述，而是指出它应当由这套 brane 构造给出；这与 §3.4 的唯一性结论合起来支撑全文。",
        ],
        "formulas": [
            r"$\widetilde{\mathcal{B}}\ \subset\ \wh A(G)\times\wh B(G^\vee)$",
            r"$\OSp(4|4)\subset\PSU(2,2|4)$（fold 构造要求的不变性）",
        ],
        "pitfalls": [
            "不要把普遍核当成 §3.4 的模空间：前者是 brane（理论的边界条件/对象），后者是解的模空间；两者在文中通过 Dirichlet 对偶相连但不是同一物。",
            "不要以为原文给出了核的显式公式：它给的是构造框架与若干特例（如 $T(SU(2))$），把细节留给后续工作。",
        ],
        "related": [
            "wit09/concept/uniqueness-nahm",
            "wit09/concept/mixed-boundary-conditions",
            "wit09/concept/dual-classes-formula",
        ],
        "sources": [
            source("§3 引论末：§3.5 的预告", 23,
                   "Finally, in section 3.5, we explain the relation of the dual of Dirichlet boundary conditions to the universal kernel of geometric Langlands.",
                   "ch-06.tex", 15, 20, "§3.5 的任务：Dirichlet 对偶与普遍核"),
        ],
        "rights": "rewritten",
        "status": "dev",
        "provenance_note": "据底本 §3 引论（印 23）与 §3.5（印 35–36）改写；原注 10 的三维镜对称见印 35–36。",
    },
]

if __name__ == "__main__":
    emit(CARDS)
