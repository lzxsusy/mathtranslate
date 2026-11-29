# 共形块空间：六维理论的“配分函数”

> `witten09/concept/conformal-blocks` · 轨道 §4.1 · 状态 dev

> **先自测**：为什么六维理论的配分函数必须换成“共形块空间里的向量”，这个空间怎样随粘合变化？

## 一句话

六维 $(0,2)$ 理论没有单一的配分函数：给定 $M_6$ 上的共形结构，得到的是共形块空间中的一个向量。空间的维数依赖 $M_6$ 的拓扑，粘合对应张量积与缩并；S-对偶交换两组循环，作用为 Fourier 变换。

## 定义

对六维 $(0,2)$ 型理论，固定 $M_6$ 上的共形结构后，理论给出的不是一个数，而是共形块空间 $\mathcal H(M_6)$ 中的一个向量；不同的“边界条件/插入”给出不同的向量。共形块空间对 $M_6$ 的粘合是乘性的：沿共同边界粘合两块时，对相应的态空间作张量积并缩并。S-对偶在 $M_6$ 上交换两组循环（A 环与 B 环），在共形块空间上实现为 Fourier 变换（4.11）–（4.12）。

**记号**：$\mathcal H(M_6)$：共形块空间；$Z_a(\tau)$：第 $a$ 个共形块；$\tau$：$M_6$ 的模参数；$A,B$：两组循环。

## 要点

1. 配分函数是向量：$Z\in\mathcal H(M_6)$，不是数。
2. 共形块空间随 $M_6$ 的共形结构变化；粘合给张量积/缩并。
3. S-对偶交换 $A$ 环与 $B$ 环，在共形块上作用为 Fourier 变换。
4. 四维 $\mathcal N=4$ 的配分函数可由六维共形块约化得到。

## 核心公式

$$
Z\in\mathcal H(M_6),\qquad \mathcal H(M_6)\ \text{依赖}\ M_6\ \text{的共形结构}
$$

$$
Z_b(-1/\tau)=C\sum_a e^{2\pi i\langle b,a\rangle}Z_a(\tau)
$$

## 常见误解

- 共形块空间不是“所有配分函数的集合”这么简单：它是理论在线性意义上给出的向量空间，粘合规则是其中的结构。
- 原文用 $Z_a$ 表示共形块，容易与普通配分函数 $Z$ 混淆，注意下标。

## 相关卡

- [$M_5\times S^1$ 约化与四维 $\mathcal N=4$ 的来源](../concepts/m5-reduction.md)
- [Heisenberg 群扩张与共形块的自由度](../concepts/heisenberg-extension.md)
- [圆丛：从乘积到一般纤维化](../concepts/circle-fibration.md)

## 出处（印刷页）

- §4.1 共形块（p.11） / p.12（`工程文件/work/pages/p012.txt:L16-L17`）
  > Rather, it has a vector space of possible partition functions, known as the space of conformal blocks.

> 说明：据 §4.1（p.11–14）重写；术语按工程 glossary.tsv（共形块、粘合、Fourier 变换）。
