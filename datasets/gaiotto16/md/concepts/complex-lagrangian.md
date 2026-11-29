# 复拉格朗日子流形

> `gaiotto16/concept/complex-lagrangian` · 轨道 §1.1.3 · 状态 dev

> **先自测**：BAA 膜的几何支撑是什么，为什么它是复拉格朗日的？

## 一句话

BAA 膜的几何支撑：Hitchin 模空间（在复结构 $I$ 下等同 Higgs 丛模空间）中的一个复拉格朗日子流形，带一个在 $I$ 下既平坦又全纯的 Chan–Paton 联络。全文把与四维边界条件 $B$ 关联的 BAA 膜经典描述记为 $L(C,G,B)$。

## 定义

在 $M_H(C,G)$ 的复结构 $I$ 下（等同 Higgs 丛模空间），一个复子流形 $L$ 若其复切空间在复辛形式下各向同性且为半维，称为复拉格朗日子流形。BAA 膜的原型支撑在这样一个 $L$ 上，并带 CP 丛；CP 联络在 $I$ 下既平坦又全纯。

**记号**：$L(C,G,B)$：$B$ 对应的复拉格朗日支撑；$I$：$\zeta=0$ 的复结构；$\mathrm{Bun}(C,G)$：$G$ 丛模空间；$T^*\mathrm{Bun}(C,G)$：其余切丛；$M_H(C,G)$：Hitchin 模空间；$\omega_I$：复结构 $I$ 下的复辛形式。

## 要点

1. 原文：BAA 膜的原型支撑在 Higgs 丛模空间内的复拉格朗日子流形上，并带一个在复结构 $I$ 下既平坦又全纯的 CP 联络（p.4）。
2. 标准 GL 应用中把 $M_H(C,G)$ 大致等同于 $T^*\mathrm{Bun}(C,G)$，BAA 膜被「量子化」为 $\mathrm{Bun}(C,G)$ 上的（扭）D-模（p.4）。
3. 全文用 $L(C,G,B)$ 记与 $B$ 关联的 BAA 膜的经典描述（复拉格朗日流形），与 BBB 膜的层 $V(C,G,B)$ 并列（p.5）。
4. 复拉格朗日支撑是「经典」描述；量子化由 [1] 的典范余各向同性膜解释（p.4）。

## 核心公式

$$
L(C,G,B) \;\subset\; M_H(C,G)
$$

$$
M_H(C,G) \;\sim\; T^*\mathrm{Bun}(C,G)
$$

$$
\omega_I|_L = 0,\qquad \dim_{\mathbb C} L = \tfrac{1}{2}\dim_{\mathbb C} M_H
$$

## 定理与证明（或缺口）

### 原文未编号（BAA 膜的量子化）

支撑在复拉格朗日子流形上的 BAA 膜，在标准 GL 应用中被量子化为 $\mathrm{Bun}(C,G)$ 上的（扭）D-模。

> 证明状态：**cited**。原文 p.4 引用 [1] 的标准 GL 应用；本卡不复述量子化构造。

出处：`§1.1.3 / p.4`

## 常见误解

- 复拉格朗日性是相对复结构 $I$ 的；BAA 膜在其他复结构（$J,K$）下是 A-膜，不要无条件地说它在所有复结构下拉格朗日（p.4）。
- $L(C,G,B)$ 是经典描述，不是量子 BAA 膜本身；量子化后是 $\mathrm{Bun}(C,G)$ 上的（扭）D-模（p.4–5）。
- 原文说 $M_H(C,G)$ 与 $T^*\mathrm{Bun}(C,G)$ 的等同是 roughly identifies，不是严格同构（p.4）。

## 相关卡

- [Hitchin 模空间](../concepts/hitchin-moduli-space.md)
- [BAA 膜](../concepts/baa-brane.md)
- [典范余各向同性膜](../concepts/canonical-coisotropic-brane.md)

## 出处（印刷页）

- §1.1.3 BAA branes / p.4（`工程文件/work/pages/p005.txt:L29-L32`）
  > A prototypical BAA brane is supported on a complex Lagrangian submanifold in the moduli space of Higgs bundles, equipped with a Chan-Paton bundle with a connection which is both ﬂat and holomorphic in complex structure I.
- §1.1.4 Twisted compactification / p.5（`工程文件/work/pages/p006.txt:L28-L30`）
  > In most of the paper we will discuss the “classical” descriptions of the BAA and BBB branes associated to B as complex Lagrangian manifolds L(C, G, B) and sheaves V(C, G, B) in the moduli space of Higgs bundles.

> 说明：据原文 §1.1.3（p.4）与 §1.1.4（p.5）中文重写；术语按工程 glossary.tsv（复拉格朗日子流形、BAA 膜、Chan–Paton 丛、D-模）。
