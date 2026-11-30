# 边界条件与实核

> `gaiotto21/concept/boundary-conditions` · 轨道 §2.8 · 状态 dev

> **先自测**：有边界时非手征理论怎样定义？为什么结果是一个 $\theta(\det M)$ 型的实核？

## 一句话

非手征辛玻色子理论可放在带边界或不可定向的曲面上；最简单的边界条件为 $\bar Z^a=\pm iZ^a$，用加倍技巧把盘/十字帽关联函数化为球面上的手征关联函数，给出实核。

## 定义

沿实轴取边界条件 $\bar Z^a(z)=\pm iZ^a(z)$。把手征与反手征两半合成为 $2k$ 维向量 $\tilde z_{2j-1}=z_j,\tilde z_{2j}=\bar z_j$ 等 (2.44)，盘关联函数写成高斯积分 (2.43)。两种符号给出的答案互为复共轭，其和给出实的、可能为零的 $\theta(\det M)/\sqrt{\det M}$。更一般地可允许 $\bar Z^a=\pm ig^a{}_bZ^b$，$gg^*=1$。

**记号**：$\theta$ 为 Heaviside 函数；$M$ 为加倍后的 $2k\times2k$ 矩阵；$g\in Sp(2n,\mathbb C)$，$gg^*=1$。

## 要点

1. 边界条件成对出现，相关地 $Z^a\to Z^a$、$\bar Z^a\to-\bar Z^a$。
2. 边界改变算子插值于两类边界条件之间，性质类比 Ramond 算子。
3. 十字帽情形取 $\tilde z_{2j}=-\bar z_j^{-1}$。
4. 最终处方取两种选择的关联函数之和，以获更好的实性。

## 核心公式

$$
\bar Z^a(z)=\pm iZ^a(z)
$$

$$
\langle\prod_iV_{v_i}(z_i,\bar z_i)\rangle_{D,\pm}=\int\prod_{i=1}^{2k}d\tilde\lambda_i\,e^{\tilde\lambda_i\tilde\lambda_jM^{ij}[\tilde v;\tilde z]}
$$

## 常见误解

- $\pm i$ 的前因子来自手征/反手征作用量与 OPE 的符号约定。
- 单个边界条件的答案只是 $1/\sqrt{\det M}$ 的一个分支；取和才得到实核。

## 相关卡

- [非手征核与实核](../concepts/nonchiral-and-real-kernels.md)
- [辛玻色子](../concepts/symplectic-bosons.md)
- [Ramond 顶点算子](../concepts/ramond-vertex-operators.md)

## 出处（印刷页）

- §2.8 / p.18（`工程文件/work/pages/p019.txt:L47-L49`）
  > With some extra structure, the non-chiral theory can also be placed on Riemann surfaces which have a boundary and/or are unorientable.

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
