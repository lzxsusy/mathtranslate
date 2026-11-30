# 亏格零关联函数与抛物丛

> `gaiotto21/concept/parabolic-bundles` · 轨道 §3.1 · 状态 dev

> **先自测**：$K_3$ 怎样从 tri-fundamental 顶点算子的关联函数得到？它的几何意义是什么？

## 一句话

$V(x,x',x'';z)$ 是纯向量 $v^{\alpha\beta\gamma}=x^\alpha x'^\beta x''^\gamma$ 的 $\delta$ 函数算子，构成 $\mathbb{CP}^1\times\mathbb{CP}^1\times\mathbb{CP}^1$ 上 $\mathcal O(-1,-1,-1)$ 的一族；其球面关联函数即 $K_3$，并解释为抛物丛模空间上的半密度。

## 定义

取纯向量 $v^{\alpha\beta\gamma}=x^\alpha x'^\beta x''^\gamma$，记 $V(x,x',x'';z)=V_v(z)$。它对 $x,x',x''$ 的缩放协变，是 $\mathcal O(-1,-1,-1)$ 的截面，且对三套 $\mathfrak{sl}(2)_{-2}$ 为最高权。其 OPE 为 $J(z)V(x,x',x'';0)\sim L\circ V(x,x',x'';0)/z$，其中 $L^{\alpha\beta}$ 是 $\mathfrak{sl}_2$ 在 $\mathcal O(1)$ 截面上的矢量场。$n$ 点球面关联函数即 $K_3=1/\sqrt{\det A}$，$A_{ij}=(x_i,x_j)(x'_i,x'_j)(x''_i,x''_j)/(z_i-z_j)$，$(x_i,x_j)=\epsilon_{\alpha\beta}x_i^\alpha x_j^\beta=x_i-x_j$。

**记号**：$(x_i,x_j)=x_i-x_j$ 为非齐次坐标下的差；$A_{ii}=0$；$L^{\alpha\beta}$ 为 $\mathfrak{sl}_2$ 生成元。

## 要点

1. 对任一 $x_i$ 齐次缩放 $\eta$，$\det A\to\eta^2\det A$，故 $K_3\to\eta^{-1}K_3$，确为 $\mathcal O(-1)$ 截面。
2. 插入 $:\det J:(z)$ 给微分算子 $H(z)=\sum_iH_i/(z-z_i)$，$H_i=\sum_{j\ne i}L_i\cdot L_j/(z_i-z_j)$ 即 Gaudin 哈密顿量。
3. 小 $n$ 已显式验证 $K_3$ 交织三组 Gaudin。
4. 加权变体 $V_\alpha$ 使算子成为 $\mathcal O(\alpha,\alpha,\alpha)$ 的截面，改变 Gaudin  puncture 的最高权。

## 核心公式

$$
A_{ij}=\dfrac{(x_i,x_j)(x'_i,x'_j)(x''_i,x''_j)}{z_i-z_j}
$$

$$
H_i=\sum_{j\ne i}\dfrac{L_i\cdot L_j}{z_i-z_j}
$$

## 常见误解

- 原文 (3.5) 中 $L^{\alpha\beta}$ 的第二项下标写作 $\partial_{x_\gamma}$，按 $\mathfrak{sl}_2$ 结构应为 $\partial_{x_\alpha}$。
- $K_3$ 的多值性与 $\mathcal O(-1)$ 截面的平方根分支是同一件事。

## 相关卡

- [Tri-fundamental 辛玻色子](../concepts/trifundamental-bosons.md)
- [Gaudin 哈密顿量与量子 Hitchin 哈密顿量](../concepts/hitchin-hamiltonians.md)
- [乘法核 $K_3$](../concepts/multiplication-kernel.md)

## 出处（印刷页）

- §3.1 / p.21（`工程文件/work/pages/p022.txt:L14-L14`）
  > Our first example of vertex operator is the Neveu-Schwarz delta-function vertex

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
