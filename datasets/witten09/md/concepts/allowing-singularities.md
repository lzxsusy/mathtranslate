# 允许奇性：$U(1)$ 作用不自由时的商

> `witten09/concept/allowing-singularities` · 轨道 §5.2 · 状态 dev

> **先自测**：非自由 $U(1)$ 作用会产生哪几类奇性，为什么必须允许它们？

## 一句话

圆丛的 $U(1)$ 作用未必自由：可以有固定点，也可以有稳定子为有限子群的非自由轨道。商 $M_5=M_6/U(1)$ 因此可能有奇性。维滕的做法不是避开奇性，而是把它们纳入几何 Langlands 的框架：奇性对应分歧与带重数的点。

## 定义

在圆丛 $S^1\to M_6\to M_5$ 中，$U(1)$ 的作用可能不自由：非自由轨道可出现在余维 2、4、6，既可以是整个群的固定点，也可以是稳定子为 $U(1)$ 的有限子群的非自由轨道（半自由轨道）。商空间 $M_5=M_6/U(1)$ 在这些轨迹的像上有奇性。原文 §5.2 明确允许这类奇性，因为几何 Langlands 的曲面情形本来就包含分歧点与带重数的点；把奇性纳入后，六维构造才能覆盖这些情形。

**记号**：$U(1)$：圆丛的结构群；$W\subset M_5$：固定点集的像；$\mathbb Z_r\subset U(1)$：有限稳定子；$M_5=M_6/U(1)$：商空间。

## 要点

1. 非自由轨道可出现在余维 2、4、6。
2. 两类：整群固定点，或稳定子为有限子群 $\mathbb Z_r$ 的半自由轨道。
3. 商空间 $M_5$ 有奇性；原文选择允许而不是消解。
4. 奇性对应几何 Langlands 的分歧点/带重数点（§5.2.2、§5.5.4）。

## 核心公式

$$
M_5=M_6/U(1),\qquad \text{奇性}\ \leftrightarrow\ \text{非自由轨道}
$$

## 常见误解

- “允许奇性”不是忽略奇性：量子理论在奇性附近仍有定义，但要用 WZW 项抵消反常（§5.2.1）。
- 余维 2 与余维 4 的固定点集行为不同，不能一律处理。

## 相关卡

- [圆丛：从乘积到一般纤维化](../concepts/circle-fibration.md)
- [固定点集 $W$ 与余维计数](../concepts/fixed-point-set-w.md)
- [规范反常与 $W$ 上的 WZW 项](../concepts/anomaly-cancellation.md)

## 出处（印刷页）

- §5.2 允许奇性（p.15） / p.16（`工程文件/work/pages/p016.txt:L12-L15`）
  > U(1) may have non-free orbits in codimension 2, 4, or 6, and these non-free orbits may be either ﬁxed points of the whole group, or semi-free orbits whose stabilizer is a ﬁnite subgroup of U(1).

> 说明：据 §5.2（p.15–16）重写；术语按工程 glossary.tsv（非自由作用、稳定子、商奇性）。
