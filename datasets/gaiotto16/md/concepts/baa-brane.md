# BAA 膜

> `gaiotto16/concept/baa-brane` · 轨道 §1.1.3 · 状态 dev

> **先自测**：BAA 膜在三组复结构下的扭化类型是什么，其几何支撑与 Chan–Paton 数据是什么？

## 一句话

在复结构 $I$ 下与 B 型扭化相容、在正交复结构（$J,K$）下与 A 型扭化相容的边界条件。原型支撑在 Higgs 丛模空间内的复拉格朗日子流形上，带一个在 $I$ 下既平坦又全纯的 Chan–Paton 联络；S-对偶把它与 BBB 膜互换。

## 定义

设 $M_H(C,G)$ 带复结构 $I,J,K$。BAA 膜是：在 $I$ 下与 B-模型扭化相容，在 $J$、$K$ 下与 A-模型扭化相容的边界条件。原型为支撑在复拉格朗日子流形 $L \subset (M_H,I)$ 上、带 CP 丛的膜，CP 联络在 $I$ 下既平坦又全纯。

**记号**：$I,J,K$：$M_H(C,G)$ 的三个复结构；$L$：复拉格朗日支撑；$E,\nabla$：CP 丛与联络；$L(C,G,B)$：$B$ 对应的支撑。

## 要点

1. 原文定义：BAA 膜在复结构 $I$ 下兼容 B 扭化，在正交复结构（如 $J,K$）下兼容 A 扭化（p.4）。
2. 原型：支撑在 Higgs 丛模空间内的复拉格朗日子流形上，CP 联络在 $I$ 下既平坦又全纯（p.4）。
3. 标准 GL 应用把 $M_H$ 大致看作 $T^*\mathrm{Bun}(C,G)$，把 BAA 膜量子化为 $\mathrm{Bun}(C,G)$ 上的（扭）D-模（p.4）。
4. S-对偶把 $B$ 的 BAA 扭化与 ${}^{\vee}B$ 的 BBB 扭化互换，反之亦然（p.5）。

## 核心公式

$$
\text{BAA}:\quad I: B,\qquad J,K: A
$$

$$
\mathrm{supp}\,\mathcal B_{\mathrm{BAA}} = L(C,G,B) \subset M_H(C,G)
$$

## 定理与证明（或缺口）

### 原文未编号（S-对偶交换 BAA 与 BBB）

S-对偶把 $B$ 的 BAA 扭化与 ${}^{\vee}B$ 的 BBB 扭化互换，反之亦然。

> 证明状态：**cited**。原文 §1.1.4（p.5）陈述，来自 [4,5] 对半 BPS 边界条件 S-对偶的分析；本文不复述证明。

出处：`§1.1.4 / p.5`

## 常见误解

- 字母顺序对应 $(I:B,\ J:A,\ K:A)$；不要写成 BBA 或 BAB（p.4）。
- 复拉格朗日支撑是相对 $I$ 的；在其他复结构下 BAA 膜表现为 A-膜，谈「拉格朗日」时必须说明复结构（p.4）。
- S-对偶把 BAA 膜与 BBB 膜互换，而不是把 BAA 膜映为 BAA 膜（p.5）。

## 相关卡

- [S-对偶与四维 N=4 规范理论](../concepts/s-duality-n4.md)
- [扭化紧化](../concepts/twisted-compactification.md)
- [复拉格朗日子流形](../concepts/complex-lagrangian.md)
- [典范余各向同性膜](../concepts/canonical-coisotropic-brane.md)
- [BBB 膜](../concepts/bbb-brane.md)

## 出处（印刷页）

- §1.1.3 BAA branes / p.4（`工程文件/work/pages/p005.txt:L28-L29`）
  > BAA branes are boundary conditions which are compatible with B twist in complex structure I and A-twist in complex structures orthogonal to I, such as J and K.
- §1.1.4 Twisted compactification / p.5（`工程文件/work/pages/p006.txt:L28-L30`）
  > In most of the paper we will discuss the “classical” descriptions of the BAA and BBB branes associated to B as complex Lagrangian manifolds L(C, G, B) and sheaves V(C, G, B) in the moduli space of Higgs bundles.

> 说明：据原文 §1.1.3（p.4）与 §1.1.4（p.5）中文重写；术语按工程 glossary.tsv（BAA 膜、复拉格朗日子流形、B-模型、A-模型）。
