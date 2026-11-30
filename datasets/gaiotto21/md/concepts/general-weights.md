# 一般权与积分表示

> `gaiotto21/concept/general-weights` · 轨道 §1.3 · 状态 dev

> **先自测**：非零权（自旋 $j_i$）时核怎样表示？

## 一句话

把 $\mathfrak{sl}_2$ 生成元改成自旋 $j_i$ 的形式后，核由围道积分 $\int\prod_i\lambda_i^{-2j_i-1}d\lambda_i\,e^{-\lambda^tA\lambda}$ 给出；非手征单值核用复积分。

## 定义

取 $f_i=\partial_{x_i}$，$h_i=x_i\partial_{x_i}-j_i$，$e_i=-x_i^2\partial_{x_i}+2j_ix_i$。相应的手征核为 $K_3=\oint\prod_i\lambda_i^{-2j_i-1}d\lambda_i\,e^{-\lambda^tA\lambda}$；非手征单值核用复积分 $\int\prod_i\lambda_i^{-2j_i-1}d\lambda_i\,\bar\lambda_i^{-2\bar j_i-1}d\bar\lambda_i\,e^{-\lambda^tA\lambda+\mathrm{c.c.}}$。

**记号**：$j_i,\bar j_i$ 为自旋（权）；$\lambda_i$ 为积分变量；围道可多种选择。

## 要点

1. $j_i=1/2$ 时回到基本构造。
2. 围道选择给出不同的核；单值性要求对权加约束。
3. 非手征核要求 $\bar j_i$ 与 $j_i$ 相容。

## 核心公式

$$
h_i=x_i\partial_{x_i}-j_i,\quad e_i=-x_i^2\partial_{x_i}+2j_ix_i
$$

$$
K_3=\oint\prod_i\lambda_i^{-2j_i-1}d\lambda_i\;e^{-\lambda^tA\lambda}
$$

## 常见误解

- 积分表示是“示意性”的（schematic），围道与收敛性需逐例讨论。
- 不要把它当成对所有 $j_i$ 都成立的封闭公式。

## 相关卡

- [加权幂顶点算子](../concepts/weighted-powers.md)
- [乘法核 $K_3$](../concepts/multiplication-kernel.md)
- [分式线性协变](../concepts/fractional-linear-covariance.md)

## 出处（印刷页）

- §1.3 / p.6（`工程文件/work/pages/p007.txt:L9-L9`）
  > The construction we have just sketched can be extended naturally to allow for

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
