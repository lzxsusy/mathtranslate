# Gaudin 哈密顿量与量子 Hitchin 哈密顿量

> `gaiotto21/concept/hitchin-hamiltonians` · 轨道 §3.2 · 状态 dev

> **先自测**：Gaudin 模型与 Hitchin 系统在亏格零情形怎样对应？$K_3$ 为什么是解析 Langlands 的对象？

## 一句话

在 $SL(2)$ 不变的半密度波函数上，$n$ 点 Gaudin 哈密顿量成为 $M_0(SL(2),\mathbb{CP}^1_n)$ 上的量子 Hitchin 哈密顿量；$K_3$ 因此是解析 Langlands 纲领的核。

## 定义

$M_0(SL(2),\mathbb{CP}^1_n)$ 是 $n$ 个抛物点、次数 $0$ 的 $SL(2)$ 抛物丛模空间，维数 $n-3$，带全纯顶形式 $dx$。其上的半密度 $\psi(x_i,z_i)\sqrt{dx}$ 在 Gaudin 哈密顿量 $H_i$ 作用下，恰是量子 Hitchin 哈密顿量的作用。手征核 $K_3$ 给全纯与反全纯 Hitchin 哈密顿量都交织的单值半密度；盘/十字帽关联函数给实形式 $M^R_0(PSL(2),\mathbb{CP}^1_n)$ 上的半密度。

**记号**：$M_0(SL(2),\mathbb{CP}^1_n)$：抛物丛模空间；$dx$：全纯顶形式；$\sqrt{dx}$：半密度。

## 要点

1. 维数为 $n-3$；$n=4$ 时是一维，对应交叉比。
2. 半密度正是几何量子化的自然对象，故 Gaudin 作用 = 量子 Hitchin 作用。
3. 手征核 $K_3$ 是全纯半密度，非手征核 $K^C_3$ 是单值半密度。
4. 实形式上的核 $K^R_3$ 对应实解析 Langlands。

## 核心公式

$$
H_i=\sum_{j\ne i}\dfrac{L_i\cdot L_j}{z_i-z_j}
$$

$$
K_3=\dfrac{1}{\sqrt{\det A}}
$$

## 常见误解

- Gaudin 是可积自旋链，Hitchin 是模空间上的可积系统；亏格零处两者一致，但不能无条件搬到高亏格。
- 量子化对象是半密度而非函数，忽略这个权会差一个共形因子。

## 相关卡

- [$\mathfrak{sl}_2$ Gaudin 哈密顿量](../concepts/gaudin-hamiltonians.md)
- [亏格零关联函数与抛物丛](../concepts/parabolic-bundles.md)
- [乘法核 $K_3$](../concepts/multiplication-kernel.md)
- [Lamé 算子](../concepts/lame-operator.md)

## 出处（印刷页）

- §3.2 / p.23（`工程文件/work/pages/p024.txt:L1-L2`）
  > The Gaudin Hamiltonians acting on such SL(2)-invariant wavefunctions become the quantum Hitchin Hamiltonians

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
