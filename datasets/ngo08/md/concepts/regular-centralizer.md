# 正则中心化子（centralisateur régulier $J$）

> `ngo08/concept/regular-centralizer` · 轨道 §2.1 · 状态 dev

> **先自测**：中心化子群概形 $I\to\mathfrak g$ 在正则点之外维数跳动、并不平坦；能否把它沿 Chevalley 映射下降成 $\mathfrak c$ 上一个光滑交换的群概形？

## 一句话

正则中心化子 $J$ 是 $\mathfrak c$ 上唯一的光滑交换群概形，把「特征多项式相同的正则点有共轭的中心化子」这一现象族化：$(\chi^*J)|_{\mathfrak g^{reg}}\cong I|_{\mathfrak g^{reg}}$ 且该同构延拓为 $\chi^*J\to I$；等价地 $J=\epsilon^*I$，即 Kostant 截面的拉回。它是 Hitchin 纤维对称群 $J_a=h_a^*J$ 的来源。

## 定义

设 $I\to\mathfrak g$ 为 $G$ 的中心化子群概形，纤维 $I_x=\{g\in G\mid\operatorname{ad}(g)x=x\}$。$I$ 在 $\mathfrak g$ 上不平坦，但限制 $I^{reg}=I|_{\mathfrak g^{reg}}$ 是相对维数 $r$ 的光滑群概形。引理 2.1.1 断言：存在唯一的 $\mathfrak c$ 上光滑交换群概形 $J$ 及 $G$-等变同构 $(\chi^*J)|_{\mathfrak g^{reg}}\xrightarrow{\sim}I|_{\mathfrak g^{reg}}$，且此同构延拓为同态 $\chi^*J\to I$。等价定义是 $J:=\epsilon^*I$，$\epsilon:\mathfrak c\to\mathfrak g$ 为 Kostant 截面。

**记号**：$\chi:\mathfrak g\to\mathfrak c=\mathfrak g/\!/G$ 为 Chevalley 特征映射，$\mathfrak g^{reg}$ 为正则点开集，$r=\operatorname{rank}G$，$\epsilon$ 为 Kostant 截面（1.2）。

## 要点

1. $I$ 在 $\mathfrak g$ 上不平坦：$\dim I_x$ 随 $x$ 跳变；只有限制到 $\mathfrak g^{reg}$ 才光滑、相对维数 $r$。所以 $J$ 不能简单理解为「$I$ 沿 $\chi$ 的下降」。
2. 存在性用 fppf 下降：$\chi^{reg}:\mathfrak g^{reg}\to\mathfrak c$ 上的 $G$-等变结构给出下降数据 $\sigma_{12}$，其余项条件由 $I^{reg}$ 的交换性给出。
3. $J=\epsilon^*I$ 是第二个（更可算的）定义：在 Kostant 截面上取中心化子，就得到 $\mathfrak c$ 上的群概形。
4. $J$ 带 $\mathbb G_m$-等变结构（按 exponents 作用），可下降到 $[\mathfrak c/\mathbb G_m]$，这对 §4 的整体化是必需的。
5. 命题 2.2.1：$[\mathfrak g^{reg}/G]\to\mathfrak c$ 是以 $J$ 为链（band）的中性 gerbe，Kostant 截面 $[\epsilon]$ 给出平凡化；Hitchin 纤维的 $\mathcal P_a$-torsor 结构由此而来。

## 核心公式

I_x=\{g\in G\mid \operatorname{ad}(g)x=x\}

J:=\epsilon^*I,\qquad (\chi^*J)|_{\mathfrak g^{reg}}\cong I|_{\mathfrak g^{reg}}

\dim J=r=\operatorname{rank}G

## 定理与证明（或缺口）

### 引理 2.1.1（$J$ 的存在唯一性）

存在唯一的 $\mathfrak c$ 上光滑交换群概形 $J$，连同 $G$-等变同构 $(\chi^*J)|_{\mathfrak g^{reg}}\xrightarrow{\sim}I|_{\mathfrak g^{reg}}$；该同构唯一延拓为同态 $\chi^*J\to I$。

> 证明状态：**sketch**。原文把余项条件的验证留给读者；延拓一步只给「余维三 $+$ $I$ 仿射」的论证。

出处：`§2.1，原书 p.31–32`

### 命题 2.2.1（$\mathfrak g^{reg}$ 的 $J$-gerbe 结构）

$[\chi^{reg}]:[\mathfrak g^{reg}/G]\to\mathfrak c$ 是以 $J$ 为链的中性 gerbe；Kostant 截面 $[\epsilon]$ 给出它的一个平凡化。

> 证明状态：**sketch**。原文由引理 2.1.1 直接推出，未展开 gerbe 语言下的验证。

出处：`§2.2，原书 p.33`

## 常见误解

- $J$ 是 $\mathfrak c$ 上的群概形，不是 $\mathfrak g$ 上的；不要把它与中心化子群概形 $I$ 混同——$I$ 既不光滑也不平坦。
- $(\chi^*J)|_{\mathfrak g^{reg}}\cong I|_{\mathfrak g^{reg}}$ 只在正则点成立；在非正则点 $I$ 的纤维可能更大，$J$ 记录的是「正则中心化子」这一族。
- 「正则中心化子」的「正则」修饰 $x\in\mathfrak g^{reg}$（正则半单），不是群 $G$ 的正则性，也不是正则函数。

## 相关卡

- [仿射 Springer 纤维（fibre de Springer affine）](../concepts/affine-springer-fiber.md)
- [Kostant 截面](../concepts/kostant-section.md)

## 出处（印刷页）

- §2.1 正则中心化子的定义 / p.32（`工程文件/work/pages/p032.txt:L41-L42`）
  > Nous appelons J le centralisateur régulier. On peut en fait prendre comme définition J := ǫ∗ I où ǫ est la section de Kostant de 1.2.
- §2.1 引理 2.1.1 / p.32（`工程文件/work/pages/p032.txt:L8-L13`）
  > Il existe un unique schéma en groupes lisse commutatif J sur c muni d’un isomorphisme G-équivariant ∼ (χ∗ J)|greg − → I|greg . De plus, cet isomorphisme se prolonge en un homomorphisme

> 说明：依据工程 pages/p031.txt–p033.txt（BOOK PAGE 31–33）与 §2.1–§2.2 译文；页码取 pages 文件的 BOOK PAGE，SCHEMA §3 B 表所列 25–28、37–39 属不同版次编页。
