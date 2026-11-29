#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 witten09 第三批 10 张资料卡（§5.4–§5.5）。"""
import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from cardlib import mk, src, dump  # noqa: E402

R = "witten09/concept/"
cards = []

cards.append(mk(
    "taub-nut", "§5.4", "Taub-NUT 空间：超凯勒度规与三全纯 $U(1)$",
    ["Taub-NUT space", "TN", "triholomorphic U(1)"],
    "Taub-NUT 是一个拓扑为 $\\mathbb R^4$ 的超凯勒四流形，带一个三全纯 $U(1)$ 等距；度规在无穷远不是平坦 $\\mathbb R^4$ 的度规，而是以周长 $2\\pi R$ 的圆为纤维的 Hopf 纤维化。它是 §5 全部构造的几何基座。",
    "Taub-NUT 度规为什么在无穷远离平坦 $\\mathbb R^4$ 很远，三全纯 $U(1)$ 又怎样选出 $\\mathbb R^3$ 的坐标？",
    r"""Taub-NUT 空间 $\mathrm{TN}$ 是拓扑为 $\mathbb R^4$ 的超凯勒四流形，带三全纯 $U(1)$ 等距。度规取 Gibbons–Hawking 形式 $\mathrm{d}s^2=U\,\mathrm{d}\vec x\cdot\mathrm{d}\vec x+U^{-1}(\mathrm{d}\theta+\omega\cdot\mathrm{d}\vec x)^2$（5.7），其中 $\vec x\in\mathbb R^3$、$\theta$ 周期 $2\pi$，$U$ 在 $\mathbb R^3$ 上调和、$\mathrm{d}\omega=\star\,\mathrm{d}U$。单中心取 $U=1/R^2+1/(2|\vec x|)$（5.9）：在无穷远 $U\to1/R^2$，圆纤维周长趋于 $2\pi R$；在原点附近则像 $\mathbb R^4$。因此 TN 在无穷远的度规与平坦 $\mathbb R^4$ 相当不同。""",
    r"""$U$：调和函数；$\vec x\in\mathbb R^3$：基空间坐标；$\theta$：纤维坐标，周期 $2\pi$；$R$：无穷远圆周长参数；$\omega$：连接 1-形式。""",
    [
        "拓扑 $\\mathbb R^4$，但度规非平坦；超凯勒结构有三个复结构。",
        "三全纯 $U(1)$：度规 (5.7)，$U$ 调和、$\\mathrm{d}\\omega=\\star\\mathrm{d}U$。",
        "单中心 $U=1/R^2+1/(2|x|)$（5.9）：无穷远圆周长 $2\\pi R$。",
        "纤维化 $\\mu:\\mathrm{TN}\\to\\mathbb R^3$ 在 §5.4.1–5.4.2 反复使用。",
    ],
    [
        r"$\mathrm{d}s^2=U\,\mathrm{d}\vec x^{\,2}+U^{-1}(\mathrm{d}\theta+\omega\cdot\mathrm{d}\vec x)^2$",
        r"$U=\frac{1}{R^2}+\frac{1}{2|\vec x|}\qquad(\text{单中心})$",
    ],
    [
        "TN 不是 $\\mathbb R^4$ 的平坦度规；无穷远的圆纤维是它区别于 $\\mathbb R^4$ 的关键。",
        "三全纯 $U(1)$ 不是任意等距：它在三个复结构下都全纯。",
    ],
    [R + "multi-taub-nut", R + "concrete-argument", R + "hyperkahler-compactification"],
    [src(21, "§5.4 Taub-NUT（p.20）",
         "Accordingly, the hyper-Kahler metric on TN is quite diﬀerent at infinity from the usual ﬂat hyper-Kahler metric on R4.")],
    provenance="据 §5.4（p.20–21）重写；术语按工程 glossary.tsv（Taub-NUT、三全纯、超凯勒）。",
))

cards.append(mk(
    "multi-taub-nut", "§5.4", "多 Taub-NUT 空间 $\\mathrm{TN}_k$",
    ["multi-Taub-NUT", "TNk", "ALE resolution"],
    "$\\mathrm{TN}_k$ 是 $k$ 个中心的 Taub-NUT 空间：$U=1/R^2+\\sum_j 1/(2|\\vec x-\\vec x_j|)$，是 $A_{k-1}$ 奇性的超凯勒消解，拓扑上为 $\\mathbb R^4$ 加 $k-1$ 个 2-圈。$k$ 个中心重合时退化为轨形 $\\mathbb R^4/\\mathbb Z_k$。",
    "$\\mathrm{TN}_k$ 与 $A_{k-1}$ 奇性的消解是什么关系，为什么它带有 $k-1$ 个额外的 2-圈？",
    r"""取 $k$ 个中心 $\vec x_1,\dots,\vec x_k\in\mathbb R^3$，令 $U=1/R^2+\sum_{j=1}^k\frac{1}{2|\vec x-\vec x_j|}$，得到完备超凯勒流形 $\mathrm{TN}_k$（5.11），即多 Taub-NUT 空间。它可视为 $A_{k-1}$ 奇性 $\mathbb C^2/\mathbb Z_k$ 的超凯勒消解：中心分开时奇异点被 $k-1$ 个 2-圈替换；用仿射坐标可写 $\mathrm{TN}_k$ 的复结构为 $uv=f(w)$（5.10），$f$ 的零点给出 $k$ 个中心。$k$ 个中心重合时回到轨形极限。""",
    r"""$\vec x_j$：$k$ 个中心；$U$：多中心调和函数；$\mathrm{TN}_k$：多 Taub-NUT；$A_{k-1}$：奇性类型；$f(w)=\prod_j(w-w_j)$。""",
    [
        "$k$ 个中心：$U=1/R^2+\\sum_j 1/(2|\\vec x-\\vec x_j|)$（5.11）。",
        "是 $A_{k-1}$ 奇性的超凯勒消解；$k$ 个中心分开时出现 $k-1$ 个 2-圈。",
        "复结构 $uv=f(w)$（5.10），$f$ 的零点即中心。",
        "中心重合时退化为 $\\mathbb R^4/\\mathbb Z_k$ 轨形（§5.5.4）。",
    ],
    [
        r"$U=\frac{1}{R^2}+\sum_{j=1}^{k}\frac{1}{2|\vec x-\vec x_j|}$",
        r"$uv=f(w),\qquad f(w)=\prod_{j=1}^{k}(w-w_j)$",
    ],
    [
        "$\\mathrm{TN}_k$ 与 ALE 消解在复辛意义下相同，但超凯勒度规不同；这一点在 §5.5.2 比较两种描述时很重要。",
        "$k=1$ 时 $\\mathrm{TN}_1=\\mathrm{TN}$，没有额外的 2-圈。",
    ],
    [R + "taub-nut", R + "gamma-k", R + "dual-cycles"],
    [src(21, "§5.4 多 Taub-NUT（p.20）",
         "This gives a complete hyper-Kahler manifold, originally constructed in [33], that we call the multi-Taub-NUT space and denote as TNk.")],
    provenance="据 §5.4（p.20–21）重写；术语按工程 glossary.tsv（多 Taub-NUT、ALE 消解、轨形）。",
))

cards.append(mk(
    "gamma-k", "§5.4.1", "$\\Gamma_k$：二阶上同调的替代物",
    ["Gamma_k", "second cohomology", "H2(TNk,Z)"],
    "$\\Gamma_k$ 是 $\\mathrm{TN}_k$ 上“在无穷远平凡”的线丛类组成的离散群，代替通常的 $H^2(\\mathrm{TN}_k,\\mathbb Z)$；它带整值二次型 $(L,L)=-\\int F\\wedge F/4\\pi^2$，同构于 $\\mathbb Z^k$，对应 $U(k)$ 的权格。$\\tilde H^3(W\\times\\mathrm{TN}_k,\\mathbb Z)=H^1(W,\\mathbb Z)\\otimes\\Gamma_k$。",
    "为什么 $H^2(\\mathrm{TN}_k,\\mathbb Z)$ 不够用，$\\Gamma_k$ 的二次型与 $U(k)$ 权格怎样对应？",
    r"""对 $\mathrm{TN}_k$，通常的 $H^2(\mathrm{TN}_k,\mathbb Z)$ 没有正确反映无穷远的行为；正确的替代物是 $\\Gamma_k$：由“在无穷远平凡”的线丛类组成，定义为反自对偶且平方可积曲率的线丛 $L$，二次型 $(L,L)=-\int_{\mathrm{TN}_k}F\wedge F/4\pi^2$。$\\Gamma_k\cong\mathbb Z^k$，二次型对应 $k$ 个变量的平方和 $y_1^2+\cdots+y_k^2$，因此 $\\Gamma_k$ 对应 $U(k)$ 的权格。对 $M_6=W\times\mathrm{TN}_k$（$W$ 为 Riemann 面），共形块所需的群是 $\tilde H^3(W\times\mathrm{TN}_k,\mathbb Z)=H^1(W,\mathbb Z)\otimes\Gamma_k$（5.12）。""",
    r"""$\Gamma_k$：无穷远平凡的线丛类群；$F$：线丛曲率；$(L,L)$：整值二次型；$W$：Riemann 面；$\tilde H^3$：替代上同调。""",
    [
        "$\\Gamma_k$ 的元素是无穷远平凡、反自对偶、$L^2$ 曲率的线丛。",
        "二次型 $(L,L)=-\\int F\\wedge F/4\\pi^2$ 整值；$\\Gamma_k\\cong\\mathbb Z^k$，对应 $U(k)$ 权格。",
        "$H^2(\\mathrm{TN}_k,\\mathbb Z)$ 不反映无穷远行为，不能直接用。",
        "(5.12)：$\\tilde H^3(W\\times\\mathrm{TN}_k,\\mathbb Z)=H^1(W,\\mathbb Z)\\otimes\\Gamma_k$。",
    ],
    [
        r"$(L,L)=-\int_{\mathrm{TN}_k}\frac{F\wedge F}{4\pi^2},\qquad \Gamma_k\cong\mathbb Z^k$",
        r"$\tilde H^3(W\times\mathrm{TN}_k,\mathbb Z)=H^1(W,\mathbb Z)\otimes\Gamma_k$",
    ],
    [
        "$\\Gamma_k$ 不是 $H^2$ 的子群，而是“带无穷远条件”的替代物；原文强调这一点。",
        "二次型是负定的（取决于定向约定），不要漏掉负号。",
    ],
    [R + "multi-taub-nut", R + "dual-cycles", R + "conformal-blocks"],
    [src(22, "§5.4.1 二阶上同调（p.21）",
         "In many string theory problems involving Taub-NUT spaces, one must use Γk as a substitute for H2(TNk, Z), which does not properly take into account the behavior at infinity.")],
    provenance="据 §5.4.1（p.21–22）重写；术语按工程 glossary.tsv（上同调、二次型、权格）。",
))

cards.append(mk(
    "dual-cycles", "§5.4.2", "$\\Gamma_k$ 的基与对偶非紧 2-圈",
    ["basis of Gamma_k", "dual cycles", "noncompact two-cycles"],
    "$\\Gamma_k$ 有自然基，对应 $\\mathrm{TN}_k$ 的 $k$ 个 $U(1)$ 固定点 $\\vec x_j$。构造对偶基：取从 $\\vec x_j$ 到无穷远的路径 $\\ell_j$，令 $C_j=\\mu^{-1}(\\ell_j)$，这是拓扑为 $\\mathbb R^2$ 的非紧 2-圈；线丛 $L_r$ 满足 $\\int_{C_j}c_1(L_r)=\\delta_{jr}$。",
    "非紧 2-圈 $C_j$ 怎样定义，为什么 $\\int_{C_j}c_1$ 能给出 $\\Gamma_k$ 的基？",
    r"""对每个 $j=1,\dots,k$，取 $\mathbb R^3$ 中从 $\vec x_j$ 到无穷远、避开其它中心的路径 $\ell_j$，令 $C_j=\mu^{-1}(\ell_j)$。由于 $L\in\Gamma_k$ 在无穷远平凡，$C_j$ 上的和乐/曲率可积，$\int_{C_j}c_1(L)$ 是整数。可以选线丛 $L_r$（$r=1,\dots,k$）使 $\int_{C_j}c_1(L_r)=\delta_{jr}$，它们构成 $\\Gamma_k$ 的基（显式构造见 [36]）。于是 $H^1(W,\mathbb Z)\otimes\Gamma_k$ 分解为 $\\bigoplus_j H^1_{(j)}(W,\mathbb Z)$（5.13），每个固定点贡献一个拷贝。""",
    r"""$\ell_j$：$\vec x_j\to\infty$ 的路径；$C_j=\mu^{-1}(\ell_j)$：非紧 2-圈；$L_r$：基线丛；$c_1$：第一 Chern 类。""",
    [
        "$C_j=\\mu^{-1}(\\ell_j)$ 拓扑为 $\\mathbb R^2$，非紧但在无穷远可积。",
        "$\\int_{C_j}c_1(L_r)=\\delta_{jr}$ 定义对偶基 $L_r$。",
        "(5.13)：$\\tilde H^3=\\bigoplus_j H^1_{(j)}(W,\\mathbb Z)$。",
        "每个固定点 $\\vec x_j$ 贡献一个 $H^1(W)$ 拷贝，对应一个级 1 WZW 因子。",
    ],
    [
        r"$C_j=\mu^{-1}(\ell_j)\cong\mathbb R^2,\qquad \int_{C_j}c_1(L_r)=\delta_{jr}$",
        r"$\tilde H^3(W\times\mathrm{TN}_k,\mathbb Z)=\bigoplus_{j=1}^{k}H^1_{(j)}(W,\mathbb Z)$",
    ],
    [
        "$C_j$ 非紧，$\\int_{C_j}c_1$ 仍为整数是因为 $L$ 在无穷远平凡；换别的线丛可能不整。",
        "路径 $\\ell_j$ 的选择改变 $C_j$，但不改变配对（同调类固定）。",
    ],
    [R + "gamma-k", R + "multi-taub-nut", R + "description-ii"],
    [src(22, "§5.4.2 基（p.21）",
         "Cj is a noncompact two-cycle that is topologically R2.")],
    provenance="据 §5.4.2（p.21–22）重写；术语按工程 glossary.tsv（非紧 2-圈、Chern 类、对偶基）。",
))

cards.append(mk(
    "two-ways-bps", "§5.5", "两种方法计算 BPS 态空间",
    ["two ways to compute BPS states", "Description I and II"],
    "取 $M_6=\\mathbb R\\times S^1\\times\\mathrm{TN}_k$，用两种极限计算 BPS 态空间：$S\\to0$（描述 I，四维规范理论侧）与 $R\\to0$（描述 II，二维 WZW 侧）。由于共形不变性只依赖 $R/S$，两种结果必须等价；这个等价就是几何 Langlands 在曲面情形的主张。",
    "两种描述分别在什么极限下有效，为什么它们的结果必须相同？",
    r"""在 $M_6=\mathbb R\times S^1\times\mathrm{TN}_k$ 上（5.14），$S^1$ 周长 $2\pi S$，$\mathrm{TN}_k$ 无穷远纤维周长 $2\pi R$。理论有 $U(1)\times U(1)'$ 对称性：$U(1)$ 转动 $S^1$，$U(1)'$ 是 $\mathrm{TN}_k$ 的三全纯等距。BPS 态由 $\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(H-P)$（5.15）中的 $H-P$ 零模给出。取 $S\to0$ 得到描述 I（$G$ 规范理论在 $\mathbb R\times\mathrm{TN}_k$ 上）；取 $R\to0$ 得到描述 II（$\mathrm{TN}_k\to\mathbb R^3$，每个固定点上出现级 1 WZW）。因为六维理论共形不变，只有比值 $R/S$ 有意义，两种极限描述同一组 BPS 态。""",
    r"""$S$：$S^1$ 半径；$R$：$\mathrm{TN}_k$ 纤维半径；$U(1),U(1)'$：两个旋转对称；$P$：$U(1)$ 生成元；$H$：能量。""",
    [
        "$M_6=\\mathbb R\\times S^1\\times\\mathrm{TN}_k$（5.14），参数 $R,S$。",
        "描述 I：$S\\to0$，$G$ 规范理论在 $\\mathbb R\\times\\mathrm{TN}_k$ 上。",
        "描述 II：$R\\to0$，$\\mathrm{TN}_k\\to\\mathbb R^3$，固定点上出现级 1 WZW。",
        "共形不变 ⇒ 只依赖 $R/S$ ⇒ 两种描述等价。",
    ],
    [
        r"$M_6=\mathbb R\times S^1\times\mathrm{TN}_k,\qquad q=e^{-2\pi R/S}$",
        r"$\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(H-P)$",
    ],
    [
        "两种描述不是“两个理论”，而是同一六维理论在两个极限下的有效描述。",
        "描述 I 与 II 保留的超对称不同（见 §5.5.2 末），因此不能把瞬子直接搬进 II。",
    ],
    [R + "description-i", R + "description-ii", R + "bps-algebra-isomorphism"],
    [src(23, "§5.5 两种算法（p.22）",
         "Now we are going to study in two diﬀerent ways the space of BPS states of the (0, 2) model formulated on")],
    provenance="据 §5.5（p.22–23）重写；术语按工程 glossary.tsv（BPS 态、极限、共形不变）。",
))

cards.append(mk(
    "description-i", "§5.5.1", "描述 I：瞬子模空间的 $L^2$ 调和形式",
    ["Description I", "instanton moduli space", "L2 harmonic forms"],
    "在 $S\\to0$ 极限，BPS 态由 $\\mathbb R\\times\\mathrm{TN}_k$ 上 $G$ 规范理论的瞬子给出：瞬子是时间无关、在 $\\mathrm{TN}_k$ 上反自对偶的联络。其模空间 $M_n$ 的 $L^2$ 调和形式给出 BPS 态：$V=\\bigoplus_n H^*_{L^2\\mathrm{harm}}(M_n)$（5.16），$P$ 作用为瞬子数。",
    "为什么瞬子给出 BPS 态，模空间的 $L^2$ 调和形式又怎样计数它们？",
    r"""描述 I 是 $S\to0$ 的极限：六维理论约化为 $\mathbb R\times\mathrm{TN}_k$ 上的 $G$ 规范理论，无穷远和乐为 $U$。BPS 态对应时间无关、反自对偶的瞬子；给定瞬子数 $n$，瞬子模空间记为 $M_n$。量子化该模空间，BPS 态空间为 $V=\bigoplus_n H^*_{L^2\mathrm{harm}}(M_n)$（5.16），其中 $P$ 作用为瞬子数 $n$。由于 $\mathrm{TN}_k$ 非紧，瞬子数不必整，而是 $\hat I=I+\text{磁荷的线性组合}\in r+\mathbb Z$；$r$ 由特征类 $a$ 决定。""",
    r"""$M_n$：瞬子模空间；$H^*_{L^2\mathrm{harm}}$：$L^2$ 调和形式上同调；$I$：瞬子数；$r$：由 $a$ 决定的常数；$U$：无穷远和乐。""",
    [
        "描述 I：$S\\to0$，$G$ 规范理论在 $\\mathbb R\\times\\mathrm{TN}_k$ 上，和乐 $U$。",
        "BPS = 时间无关反自对偶瞬子；模空间 $M_n$。",
        "$V=\\bigoplus_n H^*_{L^2\\mathrm{harm}}(M_n)$（5.16），$P$ = 瞬子数。",
        "非紧导致瞬子数平移：$\\hat I\\in r+\\mathbb Z$。",
    ],
    [
        r"$V=\bigoplus_{n}H^*_{L^2\mathrm{harm}}(M_n),\qquad P\big|_{H^*(M_n)}=n$",
        r"$\hat I=I+\text{(magnetic charges)}\in r+\mathbb Z$",
    ],
    [
        "$\\mathrm{TN}_k$ 非紧，瞬子模空间也非紧；必须用 $L^2$ 调和形式，而非普通上同调。",
        "瞬子数不整不是错误：磁荷平移给出 $r+\\mathbb Z$。",
    ],
    [R + "two-ways-bps", R + "description-ii", R + "bps-algebra-isomorphism"],
    [src(24, "§5.5.1 描述 I（p.23）",
         "What are BPS states in this description? Classically, the minimum energy ﬁelds of given instanton number are the instantons – that is the gauge ﬁelds that are independent of time and are anti-selfdual connections on TNk.")],
    provenance="据 §5.5.1（p.23–25）重写；术语按工程 glossary.tsv（瞬子、模空间、L² 调和形式）。",
))

cards.append(mk(
    "description-ii", "§5.5.2", "描述 II：级 1 仿射 Kac–Moody 模",
    ["Description II", "affine Kac-Moody", "level one WZW"],
    "在 $R\\to0$ 极限，$\\mathrm{TN}_k\\to\\mathbb R^3$，每个固定点 $\\vec x_j$ 上出现级 1 全纯 WZW 模型。BPS 态由仿射 Kac–Moody 代数（在 $U$ 扭化下）的级 1 可积表示给出；$P$ 作用为 $L_0$，其本征值在真空表示中为整数，一般表示则模 $\\mathbb Z$ 同余于常数 $r$。",
    "级 1 仿射 Kac–Moody 的表示怎样与描述 I 的瞬子数对应，$U$ 扭化改变了什么？",
    r"""描述 II 是 $R\to0$ 的极限：$\mathrm{TN}_k$ 的纤维收缩，得到 $\mathbb R^3$ 上 $k$ 个点 $\vec x_j$，每个点承载一个级 1 全纯 WZW 模型（等价的仿射 Kac–Moody 代数）。无穷远和乐 $U$ 使这些代数被扭化：$J(\theta+2\pi)=UJ(\theta)U^{-1}$。级 1 的扭化 Kac–Moody 表示构成 $\\mathbb Z$ 的一个扭子（与注 5.2 同一个扭子）。在真空表示中 $L_0$（即 $P$）本征值为整数；一般表示中本征值模 $\\mathbb Z$ 等于常数 $r$，与描述 I 的 $r+\\mathbb Z$ 一致。""",
    r"""$U$：无穷远和乐；$J$：流代数生成元；$L_0$：$S^1$ 旋转生成元；$r$：最高权决定的常数；$W_j$：第 $j$ 个点的表示空间。""",
    [
        "描述 II：$R\\to0$，$\\mathrm{TN}_k\\to\\mathbb R^3$，$k$ 个点上出现级 1 WZW。",
        "和乐 $U$ 扭化 Kac–Moody：$J(\\theta+2\\pi)=UJ(\\theta)U^{-1}$。",
        "级 1 表示是 $\\mathbb Z$ 的扭子；$P=L_0$ 在真空中整，一般表示模 $\\mathbb Z$ 为 $r$。",
        "与描述 I 的 $\\hat I\\in r+\\mathbb Z$ 精确对应。",
    ],
    [
        r"$J(\theta+2\pi)=UJ(\theta)U^{-1},\qquad P=L_0$",
        r"$L_0\big|_{W_j}\in r+\mathbb Z$",
    ],
    [
        "描述 II 里没有瞬子：$R\\to0$ 后曲率消失，保留的超对称与描述 I 不同。",
        "$U\\neq1$ 时不能只用真空表示；扭化把表示集变成扭子。",
    ],
    [R + "two-ways-bps", R + "description-i", R + "dual-group"],
    [src(26, "§5.5.2 描述 II（p.25）",
         "The representations of this twisted Kac-Moody algebra at level 1 are a torsor for Z – the same torsor that we met in Remark 5.2.")],
    provenance="据 §5.5.2（p.25–26）重写；术语按工程 glossary.tsv（仿射 Kac–Moody、级 1、扭子）。",
))

cards.append(mk(
    "dual-group", "§5.5.3", "对偶群：单链假设与非单链的 $\\lambda$ 扭化",
    ["dual group", "non-simply-laced", "outer automorphism"],
    "前面的比较默认 $G$ 单链，此时 $G$ 与 $G^\\vee$ 同 Lie 代数。对非单链群 $H$，取单链 $G$ 与其外自同构 $\\lambda$，使 $H$ 由 $(G,\\lambda)$ 描述；六维理论绕 $S^1$ 用 $\\lambda$ 扭化，低能给出 $H$ 规范理论，对偶侧是 $\\lambda$-扭化的 Kac–Moody。",
    "非单链群为什么必须用 $(G,\\lambda)$ 描述，扭化在两种描述里分别变成什么？",
    r"""原文的比较限制在 $G$ 单链：此时 $G$ 与 $G^\vee$ 有相同 Lie 代数，故可用 $G_{\mathrm{ad}}$ 丛加特征类 $a$ 统一处理。对非单链的单 Lie 群 $H$，取单链 $G$ 与 $H$ 对应的外自同构 $\\lambda$，把 $H$ 写成 $(G,\\lambda)$；六维 $(0,2)$ 型 $G$ 理论在 $M_5\times S^1$ 上绕 $S^1$ 用 $\\lambda$ 扭化，低能极限给出 $H$ 规范理论（$\\tau=iR/S$）。取 $M_6=\mathbb R\times S^1\times\mathrm{TN}_k$ 时，小 $S$ 给 $H^\\vee$ 瞬子，小 $R$ 给 $\\lambda$-扭化 Kac–Moody；GNO 对偶把 $H^\\vee$ 的 Kac–Moody 群送到 $G$ 的 $\\lambda$-扭化版本。""",
    r"""$H$：非单链群；$G$：对应的单链群；$\lambda$：外自同构；$H^\vee$：对偶群；$\tau=iR/S$。""",
    [
        "单链：$G$ 与 $G^\\vee$ 同 Lie 代数，比较 $G_{\\mathrm{ad}}$ 丛 + $a$ 即可。",
        "非单链：$H\\leftrightarrow(G,\\lambda)$，绕 $S^1$ 用 $\\lambda$ 扭化。",
        "小 $S$：$H^\\vee$ 瞬子；小 $R$：$\\lambda$-扭化 Kac–Moody。",
        "GNO 对偶：$H^\\vee$ 的 KM 群 ↔ $G$ 的 $\\lambda$-扭化 KM 群（[24]）。",
    ],
    [
        r"$H\ \longleftrightarrow\ (G,\lambda),\qquad \lambda\in\mathrm{Out}(G)$",
        r"$\text{小 }S:\ H^\vee\ \text{instantons};\qquad \text{小 }R:\ \lambda\text{-twisted KM}(G)$",
    ],
    [
        "不要把 $\\lambda$ 扭化与 $U$ 扭化混淆：前者是绕 $S^1$ 的外自同构，后者是无穷远和乐。",
        "注 5.4：$\\mathrm{TN}_k$ 无穷远圆可缩，故没有对应的 $\\lambda$ 扭化类比。",
    ],
    [R + "description-ii", R + "bps-algebra-isomorphism", R + "six-dimensional-theory"],
    [src(27, "§5.5.3 对偶群（p.26）",
         "The reason for this is that for simplicity, we have limited ourselves to the case that G is simply-laced.")],
    provenance="据 §5.5.3（p.26–27）重写；术语按工程 glossary.tsv（对偶群、外自同构、GNO 对偶）。",
))

cards.append(mk(
    "points-with-multiplicity", "§5.5.4", "带重数的点：$A_{r-1}$ 轨形与级 $r$ WZW",
    ["points with multiplicity", "orbifold singularity", "level r WZW"],
    "若 $\\mathrm{TN}_k$ 的 $r$ 个中心重合，出现 $A_{r-1}$ 轨形奇性 $\\mathbb R^4/\\mathbb Z_r$；在描述 I 中 BPS 态按同态 $\\varphi:\\mathbb Z_r\\to G$ 分次，在描述 II 中 $r$ 个级 1 WZW 合并为级 $r$ 的 WZW，其可积模按 $\\varphi$ 分解。$E_8$ 的例子给出与三维 Chern–Simons 的对应。",
    "中心重合时两种描述各自发生什么，$\\varphi:\\mathbb Z_r\\to G$ 的分次从哪里来？",
    r"""设 $r$ 个中心 $\\vec x_j$ 重合。描述 I 中 $\\mathrm{TN}_k$ 退化为 $A_{r-1}$ 轨形奇性，局部模型 $\\mathbb R^4/\\mathbb Z_r$；在 $\\mathbb R^4/\\mathbb Z_r$ 上定义规范理论需要选择 $\\mathbb Z_r$ 在 $G$ 丛纤维上的作用，即同态 $\\varphi:\\mathbb Z_r\\to G$，BPS 态空间 $V$ 按 $\\varphi$ 分次。描述 II 中 $r$ 个级 1 全纯 WZW 模型在同一点合并为级 $r$ 的 WZW 模型；级 $r$ 的可积表示分解为按 $\\varphi$ 标注的块，与描述 I 的分次一致。$E_8$ 情形下这对应三维 Chern–Simons 理论中级 $r$ 的 Wilson 圈与 $r$ 阶单值。""",
    r"""$r$：重合中心数；$\mathbb R^4/\mathbb Z_r$：轨形；$\varphi:\mathbb Z_r\to G$：分次同态；级 $r$ WZW。""",
    [
        "$r$ 个中心重合 ⇒ $A_{r-1}$ 轨形 $\\mathbb R^4/\\mathbb Z_r$。",
        "描述 I：需要 $\\varphi:\\mathbb Z_r\\to G$，$V$ 按 $\\varphi$ 分次。",
        "描述 II：$r$ 个级 1 WZW 合并为级 $r$ WZW，可积模按 $\\varphi$ 分解。",
        "$E_8$ 例：对应 3d Chern–Simons 级 $r$ 的 Wilson 圈与 $r$ 阶单值。",
    ],
    [
        r"$\mathbb R^4/\mathbb Z_r,\qquad \varphi:\mathbb Z_r\to G$",
        r"$\bigotimes_{j=1}^{r}W_j\ \longrightarrow\ \text{level }r\ \mathrm{WZW}$",
    ],
    [
        "轨形上的规范理论不是“把群换成 $\\mathbb Z_r$”：$\\mathbb Z_r$ 作用在 $G$ 丛的纤维上，选择 $\\varphi$ 是额外数据。",
        "级 $r$ WZW 不是 $r$ 个独立级 1 因子的直积；重合后只有一个模型。",
    ],
    [R + "multi-taub-nut", R + "description-ii", R + "bps-algebra-isomorphism"],
    [src(28, "§5.5.4 带重数点（p.27）",
         "In Description I, when this happens, TNk develops a Ar−1 singularity, which is an orbifold singularity, locally modeled by R4/Zr.")],
    provenance="据 §5.5.4（p.27–28）重写；术语按工程 glossary.tsv（轨形、带重数点、级 r WZW）。",
))

cards.append(mk(
    "bps-algebra-isomorphism", "§5.5.2", "两套计算的相等：(5.17) 与几何 Langlands",
    ["equation (5.17)", "BPS algebra isomorphism", "geometric Langlands for surfaces"],
    "两种描述给出同一 BPS 态空间：$\\bigotimes_{j=1}^k W_j\\cong\\bigoplus_n H^*_{L^2\\mathrm{harm}}(M_n)$（5.17）。右边按瞬子数与磁荷分次，左边按 $L_0$ 与电荷分次；这个等价与 [24,25,26] 的核心主张平行，是本文对“曲面上的几何 Langlands”的物理论证。",
    "(5.17) 两边各自按什么分次，为什么这个等价算几何 Langlands 的“曲面版本”？",
    r"""把描述 I 与描述 II 的 BPS 态空间等同，得到 $\bigotimes_{j=1}^k W_j\cong\bigoplus_n H^*_{L^2\mathrm{harm}}(M_n)$（5.17）：左边是 $k$ 个级 1 仿射 Kac–Moody 模的张量积，右边是 $\mathrm{TN}_k$ 上瞬子模空间的 $L^2$ 调和形式上同调。右边按瞬子数与磁荷分次，左边按 $L_0$ 与电荷分次，两个分次在等价下对应。原文指出这与 [24,25,26] 的核心主张密切平行；差别在于本文用 $L^2$ 调和形式、用 $\mathrm{TN}_k$ 的超凯勒度规而非 $A_{k-1}$ 消解，并且多出一些在消解上没有对应物的瞬子模空间分支。""",
    r"""$W_j$：第 $j$ 个级 1 模；$M_n$：瞬子模空间；$n$：瞬子数；$L_0$：左边分次；磁荷/电荷：右边分次。""",
    [
        "(5.17)：$\\bigotimes_j W_j\\cong\\bigoplus_n H^*_{L^2\\mathrm{harm}}(M_n)$。",
        "右边分次 = 瞬子数 + 磁荷；左边分次 = $L_0$ + 电荷。",
        "与 [24,25,26] 的数学结果平行，但工具不同（$L^2$ vs 其它上同调；$\\mathrm{TN}_k$ vs ALE 消解）。",
        "描述 II 没有额外 BPS 态，因为那里瞬子不保超对称（曲率 vs 耦合 (5.2)）。",
    ],
    [
        r"$\bigotimes_{j=1}^{k}W_j\;\cong\;\bigoplus_{n}H^*_{L^2\mathrm{harm}}(M_n)$",
        r"$\text{grading}:\ (n,\text{magnetic charge})\ \longleftrightarrow\ (L_0,\text{electric charge})$",
    ],
    [
        "这是物理等价/论证，不是数学定理；(5.17) 的严格版本仍需数学证明。",
        "两边分次对应，但不能由此推出每个分量的维数相等而忽略多余分支。",
    ],
    [R + "description-i", R + "description-ii", R + "two-ways-bps", R + "geometric-langlands-correspondence"],
    [src(27, "§5.5.2 两套计算相等（p.26）",
         "The right hand side is graded by instanton number and magnetic charge, and the left hand side by L0 and electric charge.")],
    provenance="据 §5.5.2–§5.5.3（p.26–27）重写；术语按工程 glossary.tsv（BPS 态空间、分次、几何 Langlands）。",
))

dump(cards)
