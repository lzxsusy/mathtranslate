# 三维流形算子与 functoriality

> `witten09/concept/three-dimensional-operators` · 轨道 §2 · 状态 dev

> **先自测**：余维 1 缺陷怎样实现“规范群跳变”，它为什么与 functoriality 有关？

## 一句话

三维流形算子是支撑在余维 1 子流形 $W\subset M$ 上的缺陷，局部把 $M$ 分成两块。跨过 $W$ 规范群可以从 $G$ 跳到子群 $H$，这种构造与 Langlands 的 functoriality 相关；几何 Langlands 的“万有核”也属于这类构造。

## 定义

设 $M$ 四维、$W\subset M$ 三维（余维 1），$W$ 局部把 $M$ 分成两块。三维流形算子允许两侧的理论不同：一侧是 $G$ 规范理论，另一侧是 $H$ 规范理论；当 $H\subset G$ 时，可以构造与 Langlands functoriality 相关的界面。原文指出这类构造极其丰富，即使要求保留一半超对称也有很多例子；几何 Langlands 的万有核（实现对偶的核）同样与超对称三维流形算子有关。

**记号**：$W\subset M$：余维 1 子流形；$G,H$：两侧规范群，$H\subset G$；$\mathcal K$：几何 Langlands 的万有核。

## 要点

1. 余维 1 缺陷把四维流形切成两块，两侧可挂不同规范理论。
2. 群跳变 $G\to H$（$H\subset G$）与 functoriality 相关。
3. 即使要求一半超对称，这类构造仍很多（[13,14]）。
4. 几何 Langlands 的万有核可用这类算子实现。

## 核心公式

$$
W\subset M,\ \mathrm{codim}\,W=1;\qquad G\ \text{一侧},\ H\subset G\ \text{另一侧}
$$

## 常见误解

- 三维流形算子不是三维理论，而是四维理论中的界面。
- “群跳变”需要 $H$ 是 $G$ 的子群并配以适当的边界条件，不能任意换群。

## 相关卡

- [不同维数的缺陷算子](../concepts/defects-of-various-dimension.md)
- [面算子与几何 Langlands 的分歧](../concepts/surface-operators.md)

## 出处（印刷页）

- §2 三维流形算子（p.5） / p.6（`工程文件/work/pages/p006.txt:L27-L27`）
  > The next case are operators supported on a three-manifold W ⊂M.

> 说明：据 §2（p.5）重写；术语按工程 glossary.tsv（三维流形算子、functoriality、万有核）。
