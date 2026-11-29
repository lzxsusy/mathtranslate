# 不同维数的缺陷算子

> `witten09/concept/defects-of-various-dimension` · 轨道 §2 · 状态 dev

> **先自测**：为什么缺陷要按维数分类，四维里为什么到三维流形算子就“到头了”？

## 一句话

§2 按支撑维数组织缺陷：一维线算子（Wilson/'t Hooft）、二维面算子（$d-2$ 维流形算子，$d=4$ 时为曲面）、三维流形算子（余维 1，把 $M$ 分成两块）。维滕说，四维里“沿子流形修改理论”到三维为止。

## 定义

在 $d$ 维规范理论中，可以沿子流形 $L\subset M$ 挖去一块并规定其上的奇性/和乐，得到缺陷算子。支撑维数决定它在几何 Langlands 中的对应物：一维线算子给 Wilson/'t Hooft 算子；$d-2$ 维流形算子（$d=4$ 时是曲面）给面算子；余维 1 的三维流形算子把 $M$ 分成两块，跨过它规范群可以跳变。原文说，四维中再往下修改就等于换一个理论，所以这条链在三维流形算子处停止。

**记号**：$M$：四维流形；$L\subset M$：缺陷的支撑；$\mathrm{codim}\,L$：余维；$W\subset M$：三维流形（余维 1）。

## 要点

1. 线算子：支撑是一维曲线，对应 Wilson 与 't Hooft 算子。
2. 面算子：支撑是余维 2 曲面（$d=4$），对应几何 Langlands 的分歧。
3. 三维流形算子：支撑余维 1，跨过它规范群可从 $G$ 跳到子群 $H$，与 functoriality 相关。
4. 四维里链在三维处终止：再改就是另一个理论，故要往上走到六维。

## 核心公式

$$
\dim L=d-2\ \Longrightarrow\ \text{面算子};\qquad \dim W=d-1\ \Longrightarrow\ \text{三维流形算子}
$$

## 常见误解

- “缺陷”不是把理论整体换掉，而是沿子流形规定奇性；局部仍用同一个理论。
- 三维流形算子不等于“三维理论”：它是四维理论中的余维 1 缺陷。

## 相关卡

- [Wilson 算子与 't Hooft 算子](../concepts/wilson-t-hooft-operators.md)
- [面算子与几何 Langlands 的分歧](../concepts/surface-operators.md)
- [三维流形算子与 functoriality](../concepts/three-dimensional-operators.md)

## 出处（印刷页）

- §2 缺陷（p.3） / p.4（`工程文件/work/pages/p004.txt:L46-L46`）
  > In the title of this talk, I promised to get up to six dimensions, not just four.

> 说明：据 §2（p.3–5）重写；术语按工程 glossary.tsv（缺陷、线算子、面算子）。
