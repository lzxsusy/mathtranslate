# $\mathrm{SO}(2N+1)\subset\mathrm{SO}(2N+2)$ 对偶核

> `gaiotto21/concept/so-dual-kernel` · 轨道 §4 · 状态 dev

> **先自测**：$\mathrm{SO}(2N+1)\subset\mathrm{SO}(2N+2)$ 的对偶核怎样构造？

## 一句话

$Z^{\alpha a}$（$\alpha=1,\dots,2N$，$a=1,\dots,2N+2$）带辛形式 $\omega_{\alpha\beta}\delta_{ab}$ 的手征代数有临界水平 $\mathfrak{sp}(2N)\times\mathfrak{so}(2N+2)$ 子代数；两中心满足 Langlands 对偶于 $\mathrm{SO}(2N+1)\subset\mathrm{SO}(2N+2)$ opers 嵌入的关系。

## 定义

取辛玻色子 $Z^{\alpha a}$，辛形式 $\omega_{\alpha\beta}\delta_{ab}$，它含临界水平的 $\mathfrak{sp}(2N)\times\mathfrak{so}(2N+2)$ Kac-Moody 子代数；$N=1$ 即 tri-fundamental 情形。纯向量取 $x^\alpha v^a$（$x$ 一般、$v$ 为 $\mathbb C^{2N+2}$ 中零向量），得顶点算子 $V(x,v;z)$，标号 $[x]\in\mathbb{CP}^{2N-1}$ 与射影零锥 $[v]$。球面关联函数给 $K=1/\sqrt{\det A}$，$A_{ij}=(x_i,x_j)(v_i,v_j)/(z_i-z_j)$。

**记号**：$\omega_{\alpha\beta}$：$\mathrm{Sp}(2N)$ 辛形式；$\delta_{ab}$：$\mathrm{SO}(2N+2)$ 不变形式；$[v]$：射影零锥。

## 要点

1. $N=1$ 回到 $\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2$ 的 tri-fundamental 情形。
2. 两 Kac-Moody 中心不独立，其关系对偶于 $\mathrm{SO}(2N+1)$ opers 嵌入 $\mathrm{SO}(2N+2)$ opers。
3. $N=1$ 时就是三个二次 Casimir 相等。
4. 核满足表达该嵌入的微分约束（Gaudin 哈密顿量）。

## 核心公式

$$
K(x_*,v_*;z_*)=\dfrac{1}{\sqrt{\det A}}
$$

$$
A_{ij}=\dfrac{(x_i,x_j)(v_i,v_j)}{z_i-z_j}\quad(i\ne j)
$$

## 常见误解

- $v$ 必须是零向量，否则纯向量条件不成立。
- 脚注 5 的 S-对偶界面论证是“期望”而非证明，卡片中应如实标注。

## 相关卡

- [Tri-fundamental 辛玻色子](../concepts/trifundamental-bosons.md)
- [$\mathfrak{sl}_2$ Gaudin 哈密顿量](../concepts/gaudin-hamiltonians.md)
- [非手征 BRST 约化 $SbV/G$](../concepts/brst-reduction.md)

## 出处（印刷页）

- §4 / p.28（`工程文件/work/pages/p029.txt:L3-L3`）
  > In this section we consider the theory of symplectic bosons

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
