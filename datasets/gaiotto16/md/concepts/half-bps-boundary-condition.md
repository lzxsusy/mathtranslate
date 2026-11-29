# 半 BPS 边界条件

> `gaiotto16/concept/half-bps-boundary-condition` · 轨道 §1 · 状态 dev

> **先自测**：半 BPS 边界条件是什么，它为什么是本文把四维 S-对偶翻译成二维膜范畴对应的入口？

## 一句话

四维 $\mathcal N=4$ 规范理论中只保留一半超对称生成元的边界条件。本文把它们当作 S-对偶的载体：半 BPS Dirichlet 边界条件在二维一侧给出几何 Langlands 对偶中由 $G$ 局部系统标号的基本对象，其 S-对偶像 ${}^{\vee}D$ 则给出 Hecke 特征层。

## 定义

设四维理论具有 $\mathcal N=4$ 超对称。边界条件若在边界上只保留超对称代数的一半生成元，称为半 BPS 边界条件。本文考虑沿黎曼面 $C$ 扭化紧化后仍有定义的半 BPS 边界条件；S-对偶把它映为另一理论中的半 BPS 边界条件 ${}^{\vee}B$，最重要的例子是 Dirichlet 边界条件 $D$ 及其像 ${}^{\vee}D$。

**记号**：$B$：四维半 BPS 边界条件；${}^{\vee}B$：其 S-对偶像；$D$：Dirichlet 边界条件；${}^{\vee}D$：$D$ 的 S-对偶像；$C$：紧化用黎曼面；$\mathrm{Loc}(C,G)$：$C$ 上 $G$ 局部系统的模空间。

## 要点

1. 原文的出发点是先取四维 $\mathcal N=4$ 的局部边界条件、再沿 $C$ 紧化；半 BPS Dirichlet 边界条件映为 GL 对偶一侧由 $G$ 局部系统标号的最基本对象（p.1）。
2. S-对偶把 $D$ 映为 ${}^{\vee}D$，后者应映到这些对象的 GL 对偶像，即 Hecke 特征层（p.1）。
3. 机制：Wilson 线以张量积作用于膜的 Chan–Paton 丛，'t Hooft 线以 Hecke 对应作用；$D$ 固定边界场因而是 Wilson 线的本征膜，S-对偶交换两者后 ${}^{\vee}D$ 成为 't Hooft 线的本征膜，即 Hecke 特征层（p.2）。
4. 本文只处理具有有效 UV 拉氏描述的半 BPS 边界条件；${}^{\vee}D$ 本身由三维 $\mathcal N=4$ SCFT $T[G]$ 定义，而 $T[G]$ 缺简单的 UV 拉氏描述（p.2）。

## 核心公式

$$
D \;\longmapsto\; {}^{\vee}D \quad (\text{S-duality})
$$

$$
{}^{\vee}D \;\rightsquigarrow\; \text{Hecke eigensheaf}
$$

$$
\#\{\text{supercharges preserved}\} = \tfrac{1}{2}\,\#\{\text{supercharges}\}
$$

## 定理与证明（或缺口）

### 原文未编号（${}^{\vee}D$ 与 Hecke 特征层）

半 BPS Dirichlet 边界条件 $D$ 的 S-对偶像 ${}^{\vee}D$ 是 't Hooft 线的本征膜，因而对应几何 Langlands 中的 Hecke 特征层。

> 证明状态：**cited**。原文 p.1–2 陈述并归因于 [1]；本文只解释物理机制，不复述数学证明。

出处：`§1 / p.1–2`

## 常见误解

- 半 BPS 只指保留一半超对称；不要把它与沿 $C$ 扭化紧化后得到的二维 $(4,4)$ 超对称混为一谈，后者是紧化的结果（p.2）。
- ${}^{\vee}D$ 不是用通常规范场拉氏量构造的对象；原文明确说它由 $T[G]$ 定义，而 $T[G]$ 缺简单 UV 拉氏描述（p.2）。
- 原文对几何 Langlands 一侧用的是 should map、expected 一类语气；不要把本卡的对应读成已证定理（p.1、p.3）。

## 相关卡

- [S-对偶与四维 N=4 规范理论](../concepts/s-duality-n4.md)
- [Neumann 边界条件](../concepts/neumann-boundary-condition.md)
- [Dirichlet 边界条件](../concepts/dirichlet-boundary-condition.md)

## 出处（印刷页）

- §1 Introduction and conclusions / p.1（`工程文件/work/pages/p002.txt:L37-L39`）
  > half-BPS Dirichlet boundary conditions in the four-dimensional gauge theory map to the most basic objects on one side of the GL duality, labelled by a G local system on C.
- §1 Introduction and conclusions / p.2（`工程文件/work/pages/p003.txt:L14-L16`）
  > One conclusion of that work was that ∨D can be deﬁned with the help of a very special three-dimensional N = 4 SCFT T[G], which unfortunately lacks a simple UV Lagrangian description.

> 说明：据原文 §1（p.1–2）中文重写；术语按工程 glossary.tsv（半 BPS、Dirichlet 边界条件、Hecke 特征层、局部系统）。
