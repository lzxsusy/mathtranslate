# BBB 膜

> `gaiotto16/concept/bbb-brane` · 轨道 §1.1.2 · 状态 dev

> **先自测**：BBB 膜的定义、原型与它在几何 Langlands 中的基本对象是什么？

## 一句话

在 $M_H(C,G)$ 的每个复结构下都与 B 型扭化相容的边界条件。原型是 $M_H(C,G)$ 上带超全纯联络的 Chan–Paton 丛，更一般应为超全纯凝聚层复形；几何 Langlands 的基本 BBB 对象是 Dirichlet 边界条件 $D_\mu$：把边界场固定在 Hitchin 模空间的点 $\mu$，并由 $\mathrm{Loc}(C,G)$ 的点标号。

## 定义

BBB 膜是 $M_H(C,G)$ 的每个复结构下都与 B-模型扭化相容的边界条件。原型：$M_H(C,G)$ 上的 CP 丛加超全纯联络（曲率在每个复结构下为 $(1,1)$ 型）。几何 Langlands 的基本 BBB 对象是 Dirichlet 边界条件 $D_\mu$：把边界场固定在 Hitchin 模空间的点 $\mu$，并由 $\mathrm{Loc}(C,G)$ 的点标号。

**记号**：$D_\mu$：Dirichlet 边界条件；$\mu$：$M_H(C,G)$ 中的点；$D_\mu$ 由 $\mathrm{Loc}(C,G)$ 的点标号；$V(C,G,B)$：BBB 膜层；$I,J,K$：复结构。

## 要点

1. 原文定义：BBB 膜在每个复结构下都兼容 B 扭化（p.4）。
2. 原型由 $M_H$ 上带超全纯联络的 CP 丛给出；更一般的 BBB 膜应为超全纯版凝聚层复形（p.4）。
3. 几何 Langlands 的基本 BBB 对象是 $D_\mu$：把边界场固定在 Hitchin 模空间的点 $\mu$，由 $\mathrm{Loc}(C,G)$ 的点标号（p.4）。
4. 经典讨论在复结构 $I$ 最简单，但标准 GL 应用中其他复结构的描述变得重要（p.4）。

## 核心公式

$$
\text{BBB}:\quad I,J,K: B
$$

$$
D_\mu \;\leftrightarrow\; \mu \in \mathrm{Loc}(C,G) \subset M_H(C,G)
$$

## 常见误解

- 「每个复结构」指整族 $\mathbb P^1$ 复结构，不只是 $I,J,K$ 三个（p.4）。
- $D_\mu$ 是 BBB 膜，而 $F_p$ 是 BAA 膜；两者不要混（p.5）。
- 一般 BBB 膜的充要条件原文未知，不要把它当作已给出的判据（p.4）。

## 相关卡

- [S-对偶与四维 N=4 规范理论](../concepts/s-duality-n4.md)
- [扭化紧化](../concepts/twisted-compactification.md)
- [超全纯丛](../concepts/hyperholomorphic-bundle.md)
- [BAA 膜](../concepts/baa-brane.md)
- [本征膜](../concepts/eigenbrane.md)

## 出处（印刷页）

- §1.1.2 BBB branes / p.4（`工程文件/work/pages/p005.txt:L23-L25`）
  > The basic BBB objects in Geometric Langlands are Dirichlet boundary conditions Dµ, which constrain the ﬁelds at the boundary to lie at a speciﬁc point µ in the Hitchin moduli space.
- §1.1.2 BBB branes / p.4（`工程文件/work/pages/p005.txt:L10-L11`）
  > BBB branes are boundary conditions which are compatible with the B-model twist in every complex structure of MH(C, G).

> 说明：据原文 §1.1.2（p.4）与 §1.1.4（p.5）中文重写；术语按工程 glossary.tsv（BBB 膜、超全纯、Dirichlet 边界条件、局部系统）。
