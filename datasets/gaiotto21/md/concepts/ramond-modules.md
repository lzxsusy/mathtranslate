# Tri-fundamental 的 Ramond 模

> `gaiotto21/concept/ramond-modules` · 轨道 §3.3 · 状态 dev

> **先自测**：Tri-fundamental 手征代数的 Ramond 模怎样构造？为什么说它的存在“有点神奇”？

## 一句话

Tri-fundamental 辛玻色子有特殊的最高权 Ramond 模 $\bigoplus_{n\ge1}\mathbb C^n\otimes\mathbb C^n\otimes\mathbb C^n$，$SL(2)^3$ 在其上可积；循环向量 $|M\rangle$ 由 $\epsilon\epsilon(Z_0Z_0+Z_0Z_0)|M\rangle=0$ 递归确定全部结构。

## 定义

模 (3.13) 是无限直和，第 $n$ 项为三个 $n$ 维不可约表示的张量积，基记 $|M;\alpha_1\cdots\alpha_n;\beta_1\cdots\beta_n;\gamma_1\cdots\gamma_n\rangle$（各组指标全对称）。零模作用 (3.14) 含对称化项，系数 $c_n$ 由对易关系递归定出。循环向量满足 (3.15) $\epsilon_{\beta\beta'}\epsilon_{\gamma\gamma'}(Z^{\alpha\beta\gamma}_0Z^{\alpha'\beta'\gamma'}_0+Z^{\alpha'\beta\gamma}_0Z^{\alpha\beta'\gamma'}_0)|M\rangle=0$。

**记号**：$|M;\cdots\rangle$ 为模的基；$c_n$ 为递归系数；$\epsilon$ 为 $SL(2)$ 不变张量。

## 要点

1. 模对 $SL(2)^3$ 可积，这是“神奇”之处。
2. 破坏一个 $SL(2)$ 后，Weyl 代数可实现为 $Z^{+\beta\gamma}_0$ 的多项式微分算子。
3. 此时 $|M\rangle\simeq\delta(\det_{\beta\gamma}Z^{+\beta\gamma}_0)$，是形式分布。
4. (3.18)(3.19) 验证该分布满足全部零模关系。

## 核心公式

$$
\bigoplus_{n=1}^{\infty}\mathbb C^n\otimes\mathbb C^n\otimes\mathbb C^n
$$

$$
|M\rangle\simeq\delta\big(\det_{\beta\gamma}Z^{+\beta\gamma}_0\big)
$$

## 常见误解

- 模是无限直和，不是有限维张量积。
- $\delta$ 是形式分布，不能按普通函数求值；$c_n$ 必须递归确定，不能任取。

## 相关卡

- [Ramond 顶点算子](../concepts/ramond-vertex-operators.md)
- [Ramond 关联函数与行列式 ansatz](../concepts/ramond-correlators.md)
- [Oper 方程与极小 Hecke 算子](../concepts/oper-equation.md)

## 出处（印刷页）

- §3.3 / p.23（`工程文件/work/pages/p024.txt:L20-L20`）
  > The tri-fundamental symplectic bosons admit some highest weight Ramond modules

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
