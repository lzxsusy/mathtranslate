# Hitchin 方程

> `gaiotto16/concept/hitchin-equations` · 轨道 §1.1.1 · 状态 dev

> **先自测**：Hitchin 方程是什么，它的解空间为什么是二维系统的靶空间？

## 一句话

$C$ 上规范联络 $A$ 与 Higgs 场 $\Phi$ 的一对二维方程 $\bar\partial_A\Phi=0$、$F_A+[\Phi,\bar\Phi]=0$。其解模规范变换给出 Hitchin 模空间 $M_H(C,G)$，即扭化紧化后二维系统真空模空间的一个重要分支和 sigma 模型的靶空间。

## 定义

设 $C$ 为黎曼面，$A$ 为 $C$ 上 $G$ 联络，$\Phi$ 为取值于伴随丛的 $(1,0)$ 型 Higgs 场。Hitchin 方程是 $\bar\partial_A\Phi=0$ 与 $F_A+[\Phi,\bar\Phi]=0$，其中 $\bar\partial_A$ 是 $(0,1)$ 型协变导数，$F_A$ 是 $A$ 的曲率，$\bar\Phi$ 是 $\Phi$ 的共轭。解模规范变换所得空间记为 $M_H(C,G)$。

**记号**：$A$：$G$ 联络；$\partial_A,\bar\partial_A$：其 $(1,0),(0,1)$ 分量协变导数；$\Phi,\bar\Phi$：Higgs 场的 $(1,0),(0,1)$ 分量；$F_A$：曲率；$M_H(C,G)$：解模规范变换。

## 要点

1. 原文 (1.1) 给出两式：$\bar\partial_A\Phi=0$ 与 $F_A+[\Phi,\bar\Phi]=0$（p.3）。
2. 解空间模规范变换记为 $M_H(C,G)$，它是二维系统真空模空间的一个重要分支（p.3）。
3. 原文指出 $M_H(C,G)$ 是超凯勒流形；在复结构 $I$（$\zeta=0$）下它等同于 Higgs 丛模空间，即满足 $\bar\partial_A\Phi=0$ 的 $(\bar\partial_A,\Phi)$ 模复化规范变换（p.3）。
4. 原文记号：$A$ 的 $(1,0)$、$(0,1)$ 分量协变导数为 $\partial_A$、$\bar\partial_A$，Higgs 场分量为 $\Phi$、$\bar\Phi$（p.3）。

## 核心公式

$$
\bar\partial_A \Phi = 0
$$

$$
F_A + [\Phi, \bar\Phi] = 0
$$

$$
\bar\partial_A \Phi = 0 \quad \text{mod complexified gauge transformations} \qquad (1.2)
$$

## 常见误解

- 不要把第二式简化为 $F_A=0$：Hitchin 方程含交换子项 $[\Phi,\bar\Phi]$，与平坦联络方程不同（p.3）。
- 原文 p.3 写作 is an hyper-Kähler，是不合语法的笔误（应为 a hyper-Kähler）；引用时保留原文，但不要据此改动数学陈述。
- Hitchin 方程的解空间只是二维真空模空间的一个分支，不是全部（p.3）。

## 相关卡

- [Hitchin 模空间](../concepts/hitchin-moduli-space.md)

## 出处（印刷页）

- §1.1.1 Hitchin equations / p.3（`工程文件/work/pages/p004.txt:L13-L14`）
  > Recall that Hitchin equations are two-dimensional diﬀerential equations for a connection and Higgs ﬁeld on C [8]:
- §1.1.1 Hitchin equations / p.3（`工程文件/work/pages/p004.txt:L11-L13`）
  > An important branch of the moduli space of 2d supersymmetric vacua of the system is given by the space of solutions MH(C, G) of G Hitchin equations on C modulo gauge transformations.

> 说明：据原文 §1.1.1（p.3）中文重写；术语按工程 glossary.tsv（Hitchin 方程、Higgs 场、Hitchin 模空间）。
