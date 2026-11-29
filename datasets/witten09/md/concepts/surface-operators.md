# 面算子与几何 Langlands 的分歧

> `witten09/concept/surface-operators` · 轨道 §2 · 状态 dev

> **先自测**：余维 2 缺陷怎样定义，为什么几何 Langlands 的分歧需要额外的量子参数？

## 一句话

面算子是 $d$ 维规范理论中支撑在余维 2 子流形 $L$ 上的缺陷：挖去 $L$，要求绕 $L$ 的和乐落在固定共轭类。$d=4$ 时 $L$ 是曲面。几何 Langlands 中它对应“分歧”，但要得到电磁对偶不变的类，还须加入量子参数。

## 定义

一般地，在 $d$ 维规范理论中定义 $d-2$ 维流形算子：从 $M$ 中挖去余维 2 的子流形 $L$，固定 $G$ 的一个共轭类，考虑 $M\setminus L$ 上绕 $L$ 的和乐落在该共轭类中的规范场。$d=4$ 时 $L$ 是曲面。Kronheimer–Mrowka 在 Donaldson 理论中研究过这类奇性的经典规范理论。在几何 Langlands 中，要得到电磁对偶不变的二维流形算子类，除和乐外还必须纳入某些量子参数 [12]；这样做之后，就得到理解“分歧”（数论分歧的几何类比）的自然框架。

**记号**：$L\subset M$：余维 2 子流形；$C\subset G$：共轭类；$\mathrm{Hol}_L(A)\in C$：绕 $L$ 的和乐条件；$\eta$：额外量子参数。

## 要点

1. 定义是“挖去 + 固定共轭类 + 限制和乐”，不是插入一个局部算子。
2. $d=4$ 时余维 2 即曲面，故称面算子。
3. 经典情形由 Kronheimer–Mrowka 在 Donaldson 理论中研究。
4. 要电磁对偶不变，必须加入量子参数；加完后对应几何 Langlands 的分歧。

## 核心公式

$$
\mathrm{Hol}_{L}(A)\in C\subset G,\qquad L\subset M,\ \mathrm{codim}\,L=2
$$

## 常见误解

- 面算子不是“二维理论”：它是四维理论中沿曲面的奇性条件。
- 只固定共轭类还不够；原文强调必须加量子参数才得到对偶不变的类。

## 相关卡

- [不同维数的缺陷算子](../concepts/defects-of-various-dimension.md)
- [三维流形算子与 functoriality](../concepts/three-dimensional-operators.md)

## 出处（印刷页）

- §2 面算子（p.5） / p.6（`工程文件/work/pages/p006.txt:L14-L15`）
  > In general, in d-dimensional gauge theory, one can deﬁne a d −2-manifold operator as follows.

> 说明：据 §2（p.5）重写；术语按工程 glossary.tsv（面算子、共轭类、分歧）。
