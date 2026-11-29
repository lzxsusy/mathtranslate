# Hecke 特征层

> `gaiotto16/concept/hecke-eigensheaf` · 轨道 §1.1 · 状态 dev

> **先自测**：Hecke 特征层在本文中如何出现？它与 Hecke 对应、't Hooft 线、Dirichlet 边界条件以及 S-对偶分别是什么关系？

## 一句话

Hecke 特征层是几何 Langlands 中「在 Hecke 函子作用下成为本征对象」的那一类层/D-模。本文不给数学定义，只用物理语言刻画它：'t Hooft 线经 Hecke 对应作用，而 S-对偶的 Dirichlet 边界条件 $\vee D$ 正是 't Hooft 线的本征膜，也就是 Hecke 特征层。

## 定义

数学背景（原文未写）：设 $G$ 为复化约化群，$\mathrm{Bun}_G(C)$ 为 $C$ 上 $G$-丛的模空间，$\mathcal H_V$ 为对应 $G$-模 $V$ 的 Hecke 函子，作用于 $\mathrm{Bun}_G(C)$ 上的（扭化）D-模。Hecke 特征层指带上同构 $\mathcal H_V F\simeq V\otimes F$ 的对象 $F$（本征值取某个局部系统 $E$ 在相应点的纤维）。本文的物理刻画是：'t Hooft 算符以 Hecke 对应作用；Dirichlet 边界条件 $D$ 固定边界处的联络与标量场，而 Wilson 线正是这些场的路径有序指数，所以 $D$ 是 Wilson 线的「本征膜」；S-对偶交换 Wilson 线与 't Hooft 线，于是 $\vee D$ 是 't Hooft 线的本征膜，原文由此直接称其为 Hecke 特征层。

**记号**：$C$：紧 Riemann 面；$G$：复化约化群；$\mathrm{Bun}_G(C)$（原文 $\mathrm{Bun}(C,G)$）：$G$-丛模空间；$\mathrm{Loc}_G(C)$（原文 $\mathrm{Loc}(C,G)$）：局部系统模空间；$D$：Dirichlet 边界条件；$\vee D$：其 S-对偶像；$D_\mu$：以 $\mu\in\mathcal M_H$ 为标签的 BBB Dirichlet 条件；$\mathcal H_V$：Hecke 函子。

## 要点

1. 原文对 Hecke 对应的唯一说明是：'t Hooft 算符通过 Hecke 对应作用，「functors which play a key role in Geometric Langlands」（p.2）。
2. 本征膜的物理机制被写得很直白：Dirichlet 条件固定边界处的联络与进入 Wilson 线路径有序指数的标量场，因此 $D$ 是 Wilson 线的本征膜；S-对偶交换 Wilson 线与 't Hooft 线，故 $\vee D$ 是 't Hooft 线的本征膜，「i.e. Hecke eigensheaves」（p.2）。这是全文对 Hecke 特征层仅有的定义性语句。
3. 在 p.5 的镜像图像中，$\vee D$ 经 BAA 扭化给出的正是与 BBB Dirichlet 条件 $\vee D_\mu$ 对偶的 Hecke 特征层；同一段里 $\vee D$ 经 BBB 扭化给出的是提供「核」的 $\vee F_p$，两者不要混淆（p.5）。
4. 对偶侧的对象在 §10.1 有显式构造：$\mathrm{Loc}(C,G)$ 上的层由 Dirac–Higgs 丛在复结构 $J$ 下的 de Rham 上同调给出（p.33）；而 Hecke 函子所作用的 D-模一侧由 §9.1 的路径积分给出——无零模时手征辛玻色子的共形块给出一个（扭化）秩 1 D-模（p.32）。

## 核心公式

$\mathcal H_V F\;\simeq\;V\otimes F$（Hecke 本征条件；数学背景，原文未写公式）

$\text{'t Hooft line}\;=\;\text{Hecke 对应}\ \Longrightarrow\ \text{本征膜}\;=\;\text{Hecke 特征层}$（p.2 的物理刻画）

## 定理与证明（或缺口）

### 原文未编号（'t Hooft 线的本征膜即 Hecke 特征层）

四维 $\mathcal N=4$ 规范理论中，'t Hooft 算符经 Hecke 对应作用；Dirichlet 边界条件 $D$ 是 Wilson 线的本征膜，其 S-对偶像 $\vee D$ 是 't Hooft 线的本征膜，即 Hecke 特征层。

> 证明状态：**none**。原文只给物理论证（路径有序指数被 Dirichlet 条件固定 + S-对偶交换 Wilson/'t Hooft 线），未给数学定义或证明，也未编号。

出处：`§1 / 原书 p.2`

## 常见误解

- 常见误读：把 Hecke 特征层与「本征膜」当成两个不同对象。原文用「i.e. Hecke eigensheaves」把二者等同：前者是数学侧的名字，后者是物理侧的刻画（p.2）。
- 原文没有定义 Hecke 函子，也没有写出本征值条件；本卡 definition 里的 $\mathcal H_V F\simeq V\otimes F$ 是数学背景，不能当作原文内容引用（p.2–p.5）。
- 常见误读：以为 §9–§10（p.32–33）给出了 Hecke 特征层的定义。这两节讲的是 D-模与 $\mathrm{Loc}(C,G)$ 上层的构造，全文并未在那里出现 Hecke 一词；引用时不要把二者说成一回事。
- 本文没有构造一般的 Hecke 特征层：作者明说有效 UV 拉氏描述的要求「prevents us from, say, constructing generic Hecke eigensheaves directly from $\vee D$」（p.2）。

## 相关卡

- ['t Hooft 线](../concepts/thooft-line.md)
- [几何 Langlands 对应](../concepts/geometric-langlands-correspondence.md)
- [本征膜](../concepts/eigenbrane.md)

## 出处（印刷页）

- §1 Introduction and conclusions / p.2（`工程文件/work/pages/p003.txt:L2-L3`）
  > ’T Hooft operators act by Hecke correspondences, functors which play a key role in Geometric Langlands.
- §1 Introduction and conclusions / p.2（`工程文件/work/pages/p003.txt:L4-L8`）
  > Dirichlet boundary conditions D produce “eigenbranes” for the action of Wilson lines, simply because they ﬁx the value at the boundary of the connection and scalar ﬁelds which enter the Wilson line path-ordered exponential. S-duality exchanges Wilson lines and ’t Hooft lines. As a consequence, the S-dual boundary condition ∨D will produce “eigenbranes” for the action of ’t Hooft lines, i.e. Hecke eigensheaves.
- §1.1.4 Twisted compactiﬁcation / p.5（`工程文件/work/pages/p006.txt:L19-L21`）
  > Each pair (B, ∨B) of S-dual four-dimensional boundary conditions will map to two pairs of mirror 2d boundary conditions: the BAA twist of B is dual to the BBB twist of ∨B and vice-versa.
- §10.1 Hypermultiplets / p.33（`工程文件/work/pages/p034.txt:L6-L9`）
  > The analysis of the Dirac-Higgs bundle in complex structure J is rather straightforward: it gives us the sheaf H∗ deRahm(C, G, M) over Loc(C, G) of de Rahm cohomology for forms on C valued in M (seen as a local system over C).
- §9.1 Hypermultiplets and symplectic bosons / p.32（`工程文件/work/pages/p033.txt:L17-L18`）
  > In the absence of zeromodes, conformal blocks for these chiral symplectic bosons provides an interesting (twisted) rank 1 D-module

> 说明：据原书 §1（p.2）、§1.1.4（p.5）与 §10.1（p.33）重写；术语按工程 glossary.tsv（Hecke 特征层、本征膜、D-模、局部系统）。Hecke 函子的数学定义是本卡补充的背景，原文未给。
