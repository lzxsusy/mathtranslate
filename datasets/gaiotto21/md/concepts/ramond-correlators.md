# Ramond 关联函数与行列式 ansatz

> `gaiotto21/concept/ramond-correlators` · 轨道 §2.6 · 状态 dev

> **先自测**：$2k$ 个 Ramond 算子的球面关联函数是什么？

## 一句话

单对 $\beta\gamma$ 的 $2k$ 点 Ramond 关联函数由零模条件猜出：$\prod_{i<j}(z_i-z_j)^{1/4}/\sqrt{\det P}$，再由谱流 Ward 恒等式验证。

## 定义

设 $R_v$ 被 $\gamma_0+v\beta_0$ 湮灭，在 $SL(2)$ 下按 $R_v=(cv+d)^{-1/2}R_{(av+b)/(cv+d)}$ 变换（$\mathcal O(-\tfrac12)$ 截面）。经典解 $\beta=B_{k-1}/\sqrt{\prod(z-z_i)}$，$\gamma=C_{k-1}/\sqrt{\prod(z-z_i)}$，零模条件 $C_{k-1}(z_i)+v_iB_{k-1}(z_i)=0$ 给出 $2k\times2k$ 矩阵 $P$，$\det P=0$ 时出现零模与 $1/\sqrt{\det P}$ 型发散。由此提出 ansatz $\langle\prod_{i=1}^{2k}R_{v_i}(z_i)\rangle=\dfrac{\prod_{i<j}(z_i-z_j)^{1/4}}{\sqrt{\det P}}$。

**记号**：$P(v_*;z_*)$ 为 $2k\times2k$ 矩阵，前 $k$ 列 $z_i^{j-1}$、后 $k$ 列 $v_iz_i^{j-1-k}$；$R_v$ 的标度维数为 $-\tfrac18$。

## 要点

1. $SL(2)$ 在 $v$ 上的作用带 metaplectic 反常，故 $R_v$ 是 $\mathcal O(-\tfrac12)$ 的截面。
2. ansatz 的分母给出正确的零模发散，分子保证整体共形协变。
3. 正确性由谱流 Ward 恒等式 (2.41) 与 $SL(2)$ 对称性递归验证。

## 核心公式

$$
R_v=(cv+d)^{-1/2}R_{(av+b)/(cv+d)}
$$

$$
\langle\prod_{i=1}^{2k}R_{v_i}(z_i)\rangle=\dfrac{\prod_{i<j}(z_i-z_j)^{1/4}}{\sqrt{\det P}}
$$

## 常见误解

- 原文称此 ansatz 为“tentative”，验证靠 Ward 恒等式而非直接计算。
- $P$ 的行列式为零时发散，不要把它当成恒非零。

## 相关卡

- [Ramond 顶点算子](../concepts/ramond-vertex-operators.md)
- [谱流](../concepts/spectral-flow.md)
- [关联函数与行列式公式](../concepts/correlation-determinant.md)

## 出处（印刷页）

- §2.6 / p.15（`工程文件/work/pages/p016.txt:L34-L34`）
  > We can elaborate on the example of a single pair of symplectic bosons.

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
