# 乘法核 $K_3$

> `gaiotto21/concept/multiplication-kernel` · 轨道 §1 · 状态 dev

> **先自测**：$K_3$ 的显式形式是什么，为什么它同时被三组 Gaudin 哈密顿量annihilate？

## 一句话

$K_3=1/\sqrt{\det A}$ 是三组变量 $x,x',x''$ 的多值函数，作为 $\mathcal V_{\mathfrak{sl}_2,3}$ 的球面关联函数实现三组 Gaudin 哈密顿量的交织。

## 定义

设 $z_1,\dots,z_n$ 互异，$A$ 为 $n\times n$ 矩阵：$A_{ij}=\dfrac{(x_i-x_j)(x'_i-x'_j)(x''_i-x''_j)}{z_j-z_i}\ (i\ne j)$，$A_{ii}=0$。乘法核定义为 $K_3(x_*,x'_*,x''_*;z_*)=1/\sqrt{\det A}$。它满足 (1.3) 的三组交织关系与 (1.4) 的整体 $\mathfrak{sl}_2$ 不变性。

**记号**：$x_i,x'_i,x''_i$ 三组坐标；$z_i$ 为 $n$ 个互异复参数；$A$ 为 $n\times n$ 矩阵；$K_3$ 为三变量核。

## 要点

1. $K_3$ 是“手征核”，多值，带平方根符号歧义。
2. $A_{ij}$ 关于 $z_i-z_j$ 反对称，$A_{ii}=0$。
3. 它是 §1.2 中顶点算子 $V(x,x',x'';z)$ 的球面关联函数 (1.14)。
4. 非手征版本把 $1/\sqrt{\det A}$ 换成 $1/|\det A|$。

## 核心公式

$$
K_3=\dfrac{1}{\sqrt{\det A}}
$$

$$
A_{ij}=\dfrac{(x_i-x_j)(x'_i-x'_j)(x''_i-x''_j)}{z_j-z_i}
$$

## 常见误解

- $K_3$ 不是单值函数；符号歧义在非手征理论中才消失。
- 原文的 $A$ 是 $n\times n$ 矩阵，指标 $i=1,\dots,n$，不要与三组变量的上标混淆。

## 相关卡

- [$\mathfrak{sl}_2$ Gaudin 哈密顿量](../concepts/gaudin-hamiltonians.md)
- [核的交织关系](../concepts/kernel-intertwining.md)
- [关联函数与行列式公式](../concepts/correlation-determinant.md)

## 出处（印刷页）

- §1 / p.2（`工程文件/work/pages/p003.txt:L73-L73`）
  > We will refer to this solution as the “chiral kernel”.

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
