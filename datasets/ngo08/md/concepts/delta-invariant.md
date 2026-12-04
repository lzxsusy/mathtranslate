# δ 不变量（invariant δ）

> `ngo08/concept/delta-invariant` · 轨道 §3.6, §4.9, §7.1 · 状态 dev

> **先自测**：$\mathcal P_a$ 不是有限型时，它的整点计数会多出无穷多个参数；如何给这部分一个与模型选择无关、又能由局部数据相加得到的数值不变量？

## 一句话

$\delta_a$ 度量 Hitchin 纤维的对称群 $\mathcal P_a$ 中「仿射部分」的维数：局部 $\delta_{\bar v}(a)=\dim P_{\bar v}(J_a)=\dim(B^{\flat}/B)$，整体 $\delta_a=\dim\mathcal R_a=\sum_v\delta_v(a)$。它不是 $\mathcal M_a$ 的维数，而是 $\mathcal M_a$ 的整点计数中多余参数的维数；闭式 $2\delta_a=\sharp\Phi\deg(D)-\sum_i c_i$ 与 cameral 覆盖的正规化公式使它在支撑定理（§7.1）中成为「支集大小」的度量。

## 定义

局部（§3.6）：$a\in\mathfrak c^{\heartsuit}(\mathcal O_v)$，线性情形下 $B=\mathcal O_v[t]/P(a,t)$ 是有限 $\mathcal O_v$-代数（$P(a,t)$ 为 $a$ 的特征多项式，$B^{\flat}$ 为其正规化），定义 $\delta_{\bar v}(a)=\dim_k(B^{\flat}/B)=\dim P_{\bar v}(J_a)$，并等于 $(d_{\bar v}(a)-c_{\bar v}(a))/2$，其中 $c_{\bar v}(a)=r-s$ 是环面秩降。整体（§4.9）：令 $\mathcal R_a=\ker[\mathcal P_a\to\mathcal P_a^{\flat}]$，定义 $\delta_a=\dim\mathcal R_a$，则 $\delta_a=\sum_v\delta_v(a)$。一般框架（§7.1）：对 Chevalley 分解 $1\to R_s\to P_s\to A_s\to1$，令 $\delta_s=\dim R_s$，并称 $S$ 是 $\delta$-正则的，若对一切 $\delta$ 有 $\operatorname{codim}_S(S_\delta)\ge\delta$。

**记号**：$d_{\bar v}(a)=\deg(a^*\mathcal D_G)$ 是局部判别式的次数；$c_{\bar v}(a)=r-s$；$c_i$ 是 $\pi_a$ 在分歧点的重数；$\delta_Z=\min_{z\in Z}\delta_z$ 是支集上的最小值（§7.1）。

## 要点

1. 三种等价刻画：$\dim P_{\bar v}(J_a)$（格商的维数）、$\dim(B^{\flat}/B)$（线性情形的坐标环差）、$\dim\mathcal R_a$（整体核的维数）。三者相等是 §3.6 与 §4.9 的内容。
2. $\delta$ 是「多余参数」的维数：$\mathcal P_a$ 的每个连通分支的维数由 $\delta_a$ 控制，而 $\mathcal M_a$ 自身的维数由 $\dim\mathcal P_a$（§4.4）给出，两者不能混。
3. 局部-整体相加：$\delta_a=\sum_v\delta_v(a)$（4.9.1）。这是因为 $\mathcal P_a$ 与 $\prod_v\mathcal P_v(J_a)$ 的核分解为各 $v$ 的 $\mathcal R_v(a)$ 之积。
4. 闭式：$2\delta_{\bar v}(a)=d_{\bar v}(a)-c_{\bar v}(a)$，从而 $2\delta_a=\sharp\Phi\deg(D)-\sum_i c_i$（Prop 4.9.3）；$\sharp\Phi\deg(D)$ 是「正则点的数量」，$\sum c_i$ 是分歧造成的亏损。
5. cameral 形式：$\delta_a=\dim H^0(\bar X,\mathfrak t\otimes(\pi^{\flat}_{a*}\mathcal O_{\widetilde X_a^{\flat}}/\pi_{a*}\mathcal O_{\widetilde X_a}))^{W}$（Prop 4.9.2），即正规化前后整体截面的差——这把 $\delta$ 变成可算的量。
6. $\delta_a=0$ 时 $\mathcal R_a$ 是有限群、$\mathcal P_a\to\mathcal P_a^{\flat}$ 是有限态射，$\mathcal P_a$ 仍有限型；$\delta_a>0$ 表示存在正维的仿射稳定化子，$\mathcal P_a$ 不是固有 DM 叠。
7. §7.1 的 $\delta_s=\dim R_s$ 是同一思想的一般化：它度量稳定化子的仿射部分，并被用来给支集的余维定界（7.1.5）。

## 核心公式

\delta_a=\dim\mathcal R_a=\sum_{v}\delta_v(a),\qquad \mathcal R_a=\ker[\mathcal P_a\to\mathcal P_a^{\flat}]

\delta_{\bar v}(a)=\dim_k(B^{\flat}/B)=\dim P_{\bar v}(J_a)

2\delta_a=\sharp\Phi\deg(D)-\sum_i c_i

\delta_a=\dim H^0\big(\bar X,\mathfrak t\otimes(\pi^{\flat}_{a*}\mathcal O_{\widetilde X_a^{\flat}}/\pi_{a*}\mathcal O_{\widetilde X_a})\big)^{W}

\delta_s=\dim R_s,\qquad S\ \text{是}\ \delta\text{-正则的}\iff \forall\delta:\ \operatorname{codim}_S(S_\delta)\ge\delta

## 定理与证明（或缺口）

### Corollaire 4.9.2

$\delta_a=\dim H^0\big(\bar X,\mathfrak t\otimes(\pi^{\flat}_{a*}\mathcal O_{\widetilde X_a^{\flat}}/\pi_{a*}\mathcal O_{\widetilde X_a})\big)^{W}$。

> 证明状态：**sketch**。证明由 4.8.2 的 Néron 模型公式与 3.8.3 的维数公式拼合，见 p.76 正文；本卡不重述。

出处：`§4.9，原书 p.76`

### Proposition 4.9.3

$2\delta_a=\sum_{i=1}^n(d_i-c_i)=\sharp\Phi\deg(D)-\sum_{i=1}^n c_i$，其中 $a^*\mathcal D_{G,D}=\sum_i d_i v_i$（$v_i$ 两两不同），$c_i$ 是 $J_a^{\flat}$ 在 $v_i$ 处环面秩的下降量。

> 证明状态：**sketch**。由 3.7.5（局部情形）逐点求和推出，见 p.77 正文；本卡只记陈述。

出处：`§4.9，原书 p.77`

### §7.1 定义（$\delta_s$ 与 $\delta$-正则性）

对 $\operatorname{Stab}$ 的 Chevalley 分解 $1\to R_s\to P_s\to A_s\to1$，令 $\delta_s=\dim R_s$；称 $S$ 为 $\delta$-正则，若对所有 $\delta$ 都有 $\operatorname{codim}_S(S_\delta)\ge\delta$。

> 证明状态：**none**。这是定义，无证明；其用途见 7.1.5 与 7.1.6。

出处：`§7.1，原书 p.123`

## 常见误解

- $\delta_a$ 不是 $\dim\mathcal M_a$：$\dim\mathcal M_a$ 由 $\dim\mathcal P_a$（§4.4）给出，含 $\delta_a$ 之外的整体部分；把两者等同会让 4.9.3 与 4.4 的公式互相矛盾。
- $c_i$ 是 $\pi_a$ 在分歧点的重数之和，不是 Chern 类，也不是 $\mathcal D_{G,D}$ 的次数；$d_{\bar v}(a)=\deg(a^*\mathcal D_G)$ 才是局部判别式的次数。
- $\delta_a$（Hitchin 纤维的不变量）与 §7.1 的 $\delta_Z$（支集上 $\delta$ 的最小值）同字母但对象不同：前者是数，后者是函数 $\delta:S\to\mathbb N$ 在 $Z$ 上的最小值。
- $\delta_a=0$ 不等于 $\mathcal P_a$ 有限：$\mathcal P_a$ 的连通分支仍可能是正维环面（由 $A_s$ 部分控制）；$\delta_a$ 只度量仿射部分 $R_s$。

## 相关卡

- [cameral 覆盖（revêtement caméral）](../concepts/cameral-cover.md)
- [Néron 模型（modèle de Néron）](../concepts/neron-model.md)

## 出处（印刷页）

- §4.9 δ 不变量的整体定义 / p.76（`工程文件/work/pages/p076.txt:L21-L22`）
  > La conjonction de 4.8.2 et de la formule de dimension du groupe des symétries locales 3.8.3 donne une formule pour l’invariant δ global.
- §4.9 $\mathcal R_a$ 的模刻画 / p.76（`工程文件/work/pages/p076.txt:L7-L8`）
  > Il classifie les Ja -torseurs sur X dont le Ja♭ -torseur qui s’en déduit est muni d’une trivialisation.
- §7.1 局部 δ 与 δ-正则性 / p.123（`工程文件/work/pages/p123.txt:L26-L27`）
  > Pour tout point géométrique s ∈ S, notons δs = dim(Rs ) la dimension de la partie affine de Ps .

> 说明：依据工程 pages/p050.txt、p076.txt–p077.txt、p123.txt（BOOK PAGE 50、76–77、123）与 §3.6、§4.9、§7.1 译文；页码取 pages 文件的 BOOK PAGE，与 SCHEMA §3 B 表所列 52、96–102 属不同版次编页。
