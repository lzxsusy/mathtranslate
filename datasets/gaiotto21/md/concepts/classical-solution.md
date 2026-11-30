# 经典解、零模与 $V_v$ 的模

> `gaiotto21/concept/classical-solution` · 轨道 §2.2 · 状态 dev

> **先自测**：为什么 $\det M=0$ 时关联函数发散？$V_v$ 背后的手征代数模长什么样？

## 一句话

关联函数发散的位置对应 $Z^a$ 的经典解（零模）；$V_v$ 生成的模由 $|v;m\rangle$ 张成，模式作用给出 $\mathbb{CP}^{2n-1}$ 上的 D 模结构。

## 定义

经典真空期望值取 $Z^a_{\mathrm{cl}}(z)=\sum_i\dfrac{\lambda_i\omega^{ab}v^i_b}{z-z_i}$，并要求在每个 $z_j$ 处与 $v^j_a$ 的有限部分收缩 $\sum_{i\ne j}\dfrac{\lambda_iv^j_a\omega^{ab}v^i_b}{z_j-z_i}$ 为零——这恰是 $\lambda_i$ 为 $M^{ij}$ 的零本征向量的条件。模方面，$|v;0\rangle$ 对应 $V_v$，$Z^a_n|v;m\rangle=0\ (m>\tfrac12)$，$Z^a_{1/2}|v;m\rangle=\omega^{ab}v_b|v;m+1\rangle$，$v_aZ^a_{-1/2}|v;m\rangle=-m|v;m-1\rangle$。

**记号**：$|v;m\rangle$ 为辅助积分中 $\lambda$ 的幂次对应的态；$m\ge0$；$\partial_{v_a}|v;m\rangle=Z^a_{-1/2}|v;m+1\rangle$。

## 要点

1. 零模条件 (2.15) 与 $\det M=0$ 等价。
2. $V_v$ 只依赖 $v$ 的方向（相差缩放），是 $\mathcal O(-1)$ 的截面。
3. $V_v$ 是维数 $-\tfrac12$ 的 Virasoro 初级，但不是 Kac-Moody 初级。
4. 平行移动方程 (2.17) 可看作 $\mathbb{CP}^{2n-1}$ 上手征代数模丛的 D 模结构。

## 核心公式

$$
Z^a_{\mathrm{cl}}(z)=\sum_i\dfrac{\lambda_i\omega^{ab}v^i_b}{z-z_i}
$$

$$
Z^a_{1/2}|v;m\rangle=\omega^{ab}v_b|v;m+1\rangle
$$

## 常见误解

- 原文 (2.16) 第三行写 $|v;n\rangle$，按上下文应为 $|v;m\rangle$。
- 发散不是“算错”，而是零模的物理信号；正规化后得到共形块。

## 相关卡

- [关联函数与行列式公式](../concepts/correlation-determinant.md)
- [Neveu-Schwarz 顶点算子 $V_v$](../concepts/ns-vertex-operators.md)
- [子代数初级与纯向量](../concepts/subalgebra-primaries.md)

## 出处（印刷页）

- §2.2 / p.11（`工程文件/work/pages/p012.txt:L21-L22`）
  > This is due to the existence of zeromodes for the Za fields.

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
