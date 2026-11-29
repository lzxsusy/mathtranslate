# Hitchin 模空间

> `gaiotto16/concept/hitchin-moduli-space` · 轨道 §1.1.1 · 状态 dev

> **先自测**：$M_H(C,G)$ 的复结构如何随扭量参数 $\zeta$ 变化，S-对偶在几何上对应什么？

## 一句话

$M_H(C,G)$ 是 Hitchin 方程的解模规范变换所得的超凯勒模空间，带由扭量球 $\mathbb P^1$ 参数化的一族复结构。复结构 $I$（$\zeta=0$）下它是 Higgs 丛模空间，其他复结构下是复化平坦联络模空间 $\mathrm{Loc}(C,G)$；S-对偶对应 $M_H(C,G)$ 与 $M_H(C,{}^{\vee}G)$ 的 SYZ 镜像。

## 定义

$M_H(C,G)$ 为 $C$ 上 $G$ Hitchin 方程的解模规范变换所得模空间。它是超凯勒流形，带一族由扭量球 $\mathbb P^1$（复参数 $\zeta$）标号的复结构。$\zeta=0$ 的复结构 $I$ 下 $M_H(C,G)$ 等同于 Higgs 丛模空间；其他复结构下等同于复化 $G$ 平坦联络模复化规范变换的空间 $\mathrm{Loc}(C,G)$；$\zeta=\infty$ 的 $\bar I$ 是共轭描述。

**记号**：$M_H(C,G)$：Hitchin 模空间；$\zeta$：$\mathbb P^1$ 上的复参数；$I,\bar I,J,K$：复结构；$\mathrm{Loc}(C,G)$：复化平坦联络模空间；$D_\zeta,\bar D_\zeta$：Lax 联络；$\mathrm{Bun}(C,G)$：$G$ 丛模空间。

## 要点

1. 原文：$M_H(C,G)$ 是超凯勒流形，带 $\mathbb P^1$ 的一族复结构（扭量球），由复变量 $\zeta$ 参数化（p.3）。
2. $\zeta=0$（复结构 $I$）时 $M_H(C,G)$ 等同于 Higgs 丛模空间，即 $(\bar\partial_A,\Phi)$ 满足 $\bar\partial_A\Phi=0$、模复化规范变换（p.3）。
3. 其他复结构下 $M_H(C,G)$ 等同于 $\mathrm{Loc}(C,G)$，映射由 Lax 联络给出（p.3）。
4. S-对偶对应 $M_H(C,G)$ 与 $M_H(C,{}^{\vee}G)$ 的 SYZ 镜像；二者是以复结构 $I$ 下同一底（由 $\Phi$ 与 ${}^{\vee}\Phi$ 的规范不变多项式参数化）的复可积系统，非奇异纤维为对偶阿贝尔簇（p.3–4）。

## 核心公式

$$
M_H(C,G) \;\cong\; \text{Higgs bundles moduli} \quad (\zeta=0,\ I)
$$

$$
D_\zeta = \partial_A + \zeta^{-1}\Phi,\qquad \bar D_\zeta = \bar\partial_A + \zeta\bar\Phi
$$

$$
M_H(C,G) \;\longleftrightarrow\; M_H(C,{}^{\vee}G) \quad (\text{SYZ mirror})
$$

## 定理与证明（或缺口）

### 原文未编号（S-对偶与 SYZ 镜像）

四维 $G$ 与 ${}^{\vee}G$ 理论的 S-对偶对应 $M_H(C,G)$ 与 $M_H(C,{}^{\vee}G)$ 的 SYZ 镜像；二者是复结构 $I$ 下同一底的复可积系统，非奇异纤维为对偶阿贝尔簇。

> 证明状态：**cited**。原文 p.3–4 陈述并归因于 [10]；这是物理对偶的几何表述，不是本文的数学证明。

出处：`§1.1.1 / p.3–4`

## 常见误解

- $\zeta=0$ 对应复结构 $I$、$\zeta=\infty$ 对应 $\bar I$，不要弄反（p.3）。
- 其他复结构下等同的是 $\mathrm{Loc}(C,G)$（复化平坦联络模复化规范变换），不是 $G$ 局部系统本身（p.3）。
- SYZ 镜像的底由 $\Phi$ 与 ${}^{\vee}\Phi$ 的规范不变多项式参数化，非奇异纤维是对偶阿贝尔簇；不要把它与复结构 $I$ 下的 Higgs 丛底混淆（p.4）。
- 原文 p.3 的 an hyper-Kähler 是笔误，保留原文即可，不要模仿。

## 相关卡

- [Hitchin 方程](../concepts/hitchin-equations.md)
- [复拉格朗日子流形](../concepts/complex-lagrangian.md)

## 出处（印刷页）

- §1.1.1 Hitchin equations / p.3（`工程文件/work/pages/p004.txt:L18-L18`）
  > The moduli space MH(C, G) is an hyper-K¨ahler manifold.
- §1.1.1 Hitchin equations / p.3（`工程文件/work/pages/p004.txt:L38-L39`）
  > The S-duality relation between G and ∨G four-dimensional gauge theories maps to a mirror symmetry relation between MH(C, G) and MH(C, ∨G).

> 说明：据原文 §1.1.1（p.3–4）中文重写；术语按工程 glossary.tsv（Hitchin 模空间、超凯勒、扭量球、复可积系统、SYZ 镜像）。
