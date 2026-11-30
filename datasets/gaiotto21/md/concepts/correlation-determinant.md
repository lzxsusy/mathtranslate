# 关联函数与行列式公式

> `gaiotto21/concept/correlation-determinant` · 轨道 §2.2 · 状态 dev

> **先自测**：含 $\delta(v_aZ^a)$ 型算子的关联函数怎样算？为什么会出现行列式？

## 一句话

指数型顶点算子的球面关联函数化为高斯积分，结果为 $1/\sqrt{\det M}$；$M$ 的零本征向量对应经典零模，使关联函数发散。

## 定义

对 $k$ 个 $V_{v_i}(z_i)$，先用 $\delta$ 函数的积分表示把关联函数写成对 $\lambda_i$ 的积分，再做 Wick 收缩，得到高斯积分 $\langle\prod_iV_{v_i}(z_i)\rangle=\int\prod_id\lambda_i\,e^{\lambda_i\lambda_jM^{ij}[v;z]}=\dfrac{1}{\sqrt{\det M^{ij}[v;z]}}$，其中 $M^{ij}=\dfrac{\omega_{ab}v^i_av^j_b}{z_i-z_j}$（$i\ne j$）是对称非对角矩阵。非手征理论中同一计算给 $1/|\det M|$。

**记号**：$M^{ij}[v;z]$ 为 $k\times k$ 对称矩阵，指标 $i,j$ 标记插入点；$\omega_{ab}$ 为辛形式；$\lambda_i$ 为辅助积分变量。

## 要点

1. $\lambda$ 积分在关联函数算完之后才做，围道选择对应共形块的选择。
2. $M$ 的零本征向量使积分发散，物理上对应 $Z^a$ 的零模。
3. 非手征版本把 $1/\sqrt{\det M}$ 换成 $1/|\det M|$。
4. 这是 $K_3=1/\sqrt{\det A}$ 的原型：把 $M$ 具体化到 tri-fundamental 情形即得 $A$。

## 核心公式

$$
\langle\prod_iV_{v_i}(z_i)\rangle=\dfrac{1}{\sqrt{\det M^{ij}[v;z]}}
$$

$$
M^{ij}[v;z]=\dfrac{\omega_{ab}v^i_av^j_b}{z_i-z_j}\quad(i\ne j)
$$

## 常见误解

- $M$ 的指标是插入点指标，不是 $Sp(2n)$ 指标，两者容易混淆。
- $\det M$ 的平方根有分支；单值化要转到非手征理论。

## 相关卡

- [Neveu-Schwarz 顶点算子 $V_v$](../concepts/ns-vertex-operators.md)
- [经典解、零模与 $V_v$ 的模](../concepts/classical-solution.md)
- [乘法核 $K_3$](../concepts/multiplication-kernel.md)

## 出处（印刷页）

- §2.2 / p.10（`工程文件/work/pages/p011.txt:L36-L38`）
  > The correlation function of the exponential vertex operators is readily computed and we are left with a Gaussian integral

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
