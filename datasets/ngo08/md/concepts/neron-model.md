# Néron 模型（modèle de Néron）

> `ngo08/concept/neron-model` · 轨道 §3.8, §4.8 · 状态 dev

> **先自测**：$J_a$ 在坏纤维处退化，但 Hitchin 纤维的整点计数需要一个「整点的群」；如何选出正确的光滑有限型模型，使它的整点恰是有界子群，并且整体上由 cameral 覆盖显式算出？

## 一句话

$J_a$ 是 $X$ 上一般纤维为环面（$T$ 的扭化）的交换群概形，在坏纤维处退化。Néron 模型 $J_a^{\flat}$ 是 $\bar X$ 上唯一的光滑有限型群概形，与 $J_a$ 同一般纤维且极大；它把 $J_a(F)$ 中「有界」的整点挑出来：$J_a(\mathcal O)\subset J_a^{\flat}(\mathcal O)\subset J_a(F)$。局部由 BLB 的存在唯一性给出，整体由 4.8 的显式公式 $(\prod T\times\widetilde X_a^{\flat})^{W}$ 给出；$\delta_a$ 与 $\mathcal P_a$ 的各向异性都靠它度量。

## 定义

局部情形（§3.8）：设 $a\in\mathfrak c^{\heartsuit}(\mathcal O_v)$，$J_a$ 为 $X_v$ 上的正则中心化子。由 Bosch–Lutkebohmert–Raynaud [9]，存在唯一的 $\bar X_{\bar v}$ 上光滑有限型群概形 $J_a^{\flat}$，与 $J_a$ 有相同一般纤维，且在这一类模型中极大（任何光滑有限型模型都映射到它）。在整点上它给出 $J_a(\mathcal O_{\bar v})\subset J_a^{\flat}(\mathcal O_{\bar v})\subset J_a(F_{\bar v})$，且 $J_a^{\flat}(\mathcal O_{\bar v})$ 是 $J_a(F_{\bar v})$ 的最大有界子群。整体情形（§4.8）：$J_a\to J_a^{\flat}$ 在 $U$ 上是同构，$J_a^{\flat}$ 由 $\widetilde X_a^{\flat}$ 上的 $W$-不变环面丛给出。

**记号**：$\mathcal O_v$、$F_v$ 为 $v$ 的完备化；$\bar v$ 为 $v$ 的几何点；$P_{\bar v}(J_a)=J_a(F_{\bar v})/J_a(\mathcal O_{\bar v})$；$J_a^{\flat}$ 为有限型 Néron 模型；$\mathcal P_a^{\flat}$ 为相应的 Picard 叠；$\mathcal R_a=\ker[\mathcal P_a\to\mathcal P_a^{\flat}]$。

## 要点

1. 存在唯一性来自 BLB [9] 的一般定理，不是初等构造；极大性的准确含义：任何与 $J_a$ 同一般纤维的光滑有限型模型都唯一地映射到 $J_a^{\flat}$。
2. 整点刻画：$J_a^{\flat}(\mathcal O)$ 是 $J_a(F)$ 的最大有界子群。于是 $P_{\bar v}(J_a^{\flat})$ 有限生成自由（Lemme 3.8.1），$\mathcal P_a^{\flat}$ 的整点计数变成「格」的计数。
3. 两种 Néron 模型必须区分：本文的 $J_a^{\flat}$ 是 BLB 的「有限型」模型；BLB 另有「局部有限型」的 Néron 模型，后者更大、整点含有无界元素。
4. 显式公式：$J_a^{\flat}=\big(\prod_{\widetilde X_a^{\flat}/\bar X}(T\times\widetilde X_a^{\flat})\big)^{W}$（Prop 3.8.2 局部、4.8.1 整体），其中 $\widetilde X_a^{\flat}$ 是 cameral 覆盖的正规化。
5. 核 $\mathcal R_a=\ker[\mathcal P_a\to\mathcal P_a^{\flat}]$ 是有限型仿射群之积（Prop 4.8.2(3)），且 $\delta_a=\dim\mathcal R_a$（4.9.1）——这是 $\delta$ 的第三种等价刻画。
6. $\dim P_{\bar v}(J_a)=\dim_{\bar k}(\mathfrak t\otimes\bar{\mathcal O}/\widetilde{\mathcal O}^{\flat})^{W}$（Cor 3.8.3），即环面秩降 $c_{\bar v}(a)$；它把局部 Néron 模型的维数与 $a$ 的退化程度直接挂钩。
7. 整体上 $(\mathcal P_a^{\flat})^0$ 是阿贝尔叠（Prop 4.8.2(2)），故 $\mathcal P_a^{\flat}$ 的连通分支由 $J_a^{\flat}$ 的环面秩控制，这是 §4.10 描述 $\pi_0(\mathcal P_a)$ 的入口。

## 核心公式

J_a(\mathcal O_{\bar v})\subset J_a^{\flat}(\mathcal O_{\bar v})\subset J_a(F_{\bar v})

J_a^{\flat}=\Big(\prod_{\widetilde X_a^{\flat}/\bar X}(T\times\widetilde X_a^{\flat})\Big)^{W}

\dim P_{\bar v}(J_a)=\dim_{\bar k}\big(\mathfrak t\otimes\bar{\mathcal O}/\widetilde{\mathcal O}^{\flat}\big)^{W}

\mathcal R_a=\ker[\mathcal P_a\to\mathcal P_a^{\flat}],\qquad \delta_a=\dim\mathcal R_a

## 定理与证明（或缺口）

### Lemme 3.8.1

$P_{\bar v}(J_a^{\flat})$ 是有限生成自由 $\mathbb Z$-模；自然映射 $P_{\bar v}(J_a)\to P_{\bar v}(J_a^{\flat})$ 满，且其核 $R_{\bar v}(a)$ 是有限型仿射群概形。

> 证明状态：**sketch**。原文用 BLB 的 Néron 模型性质与仿射 Grassmann 形的格描述推出；此处只记结论。

出处：`§3.8，原书 p.52`

### Proposition 3.8.2

$J_a^{\flat}\cong\big(\prod_{\widetilde X_a^{\flat}/\bar X}(T\times\widetilde X_a^{\flat})\big)^{W}$，其中 $\widetilde X_a^{\flat}$ 是 cameral 覆盖的正规化。

> 证明状态：**sketch**。证明由 §2.4 的环面丛描述与正规化的泛性质得到；本卡不重述。

出处：`§3.8，原书 p.53`

### Proposition 4.8.2

整体 Néron 模型满足：(1) $P_a(k)\to P_a^{\flat}(k)$ 本质满射；(2) $(\mathcal P_a^{\flat})^0$ 是阿贝尔叠；(3) $\mathcal R_a$ 是有限个有限型仿射群之积。

> 证明状态：**sketch**。由 4.8.1 的显式公式与阿贝尔叠的定义逐项验证；本卡只记陈述。

出处：`§4.8，原书 p.74`

## 常见误解

- $J_a^{\flat}$ 只在 $\bar X$（或 $X_v$）上定义、且只与 $J_a$ 同一般纤维；坏纤维处 $J_a^{\flat}$ 可能不连通，其连通分支不一定是环面。
- 「极大」是关于光滑有限型模型的偏序，不是关于所有模型的：局部有限型的 Néron 模型更大，但它的整点含无界元素，不能用来计数。
- $\mathcal R_a$ 是 $\mathcal P_a\to\mathcal P_a^{\flat}$ 的核（kernel），不是 $\mathcal P_a$ 的连通分支；把 $\delta_a=\dim\mathcal R_a$ 读成「连通分支的维数」会得到错误的 $\pi_0$ 描述。
- $\delta_a=\dim\mathcal R_a$ 只在 $\mathcal P_a$ 已定义为 Picard 叠时成立；在 $\mathcal A^{\mathrm{ani}}$ 之外 $\mathcal P_a$ 可能不是代数叠，需先取约化。

## 相关卡

- [δ 不变量（invariant δ）](../concepts/delta-invariant.md)
- [Hitchin 纤维化（fibration de Hitchin）](../concepts/hitchin-fibration.md)

## 出处（印刷页）

- §3.8 Néron 模型的存在唯一性与整点刻画 / p.52（`工程文件/work/pages/p052.txt:L21-L23`）
  > D’après Bosch, Lutkebohmer et Raynaud [9], il existe un unique schéma en groupes lisse de type fini Ja♭ sur X̄v̄ de même fibre générique que Ja et maximal pour cette propriété
- §3.8 与 BLB 术语的区分 / p.52（`工程文件/work/pages/p052.txt:L30-L32`）
  > Remarquons que dans la terminologie de [9], Ja♭ sera appelé le modèle de Néron de type fini à distinguer avec leur modèle de Néron qui est seulement localement de type fini.
- §4.8 整体 Néron 模型 / p.73（`工程文件/work/pages/p073.txt:L38-L39`）
  > C’est un schéma en groupes lisse de type fini au-dessus de X̄ muni d’un homomorphisme Ja → Ja♭ qui est un isomorphisme au-dessus de U.

> 说明：依据工程 pages/p052.txt、p053.txt、p073.txt–p074.txt（BOOK PAGE 52–53、73–74）与 §3.8、§4.8 译文；页码取 pages 文件的 BOOK PAGE，与 SCHEMA §3 B 表所列 89 属不同版次编页。
