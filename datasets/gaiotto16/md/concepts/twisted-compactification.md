# 扭化紧化

> `gaiotto16/concept/twisted-compactification` · 轨道 §1.1 · 状态 dev

> **先自测**：怎样从四维 $\mathcal N=4$ 理论得到二维 $(4,4)$ 系统，两种扭化（BAA 与 BBB）分别如何作用于半 BPS 边界条件？

## 一句话

把四维 $\mathcal N=4$ 规范理论沿黎曼面 $C$ 扭化紧化，得到二维 $(4,4)$ 超对称系统：扭化用 $\mathrm{SO}(6)_R$ 的 $\mathrm{SO}(2)_V$ 因子，$\mathrm{SO}(4)_A$ 存活为二维 R-对称。把 $\mathrm{SO}(2)_V$ 嵌入半 BPS 边界条件保留的 $\mathrm{SO}(3)_H$ 或 $\mathrm{SO}(3)_C$，分别得到 BAA 或 BBB 膜。

## 定义

取四维 $\mathcal N=4$ 规范理论，其 R-对称群为 $\mathrm{SO}(6)_R$，含块对角子群 $\mathrm{SO}(2)_V \times \mathrm{SO}(4)_A$。沿 $C$ 紧化时用 $\mathrm{SO}(2)_V$ 因子作扭化（twist）；$\mathrm{SO}(4)_A$ 在扭化后存活，成为二维理论的 R-对称。所得二维理论保 $(4,4)$ 超对称。把 $\mathrm{SO}(2)_V$ 嵌入边界条件所保留的 $\mathrm{SO}(3)_H \times \mathrm{SO}(3)_C$ 的任一 $\mathrm{SO}(3)$ 因子，就分别得到 BAA 或 BBB 膜。

**记号**：$\mathrm{SO}(6)_R$：四维 R-对称；$\mathrm{SO}(2)_V$：扭化所用因子；$\mathrm{SO}(4)_A$：扭化后存活的 R-对称；$C$：紧化黎曼面；$B$：四维半 BPS 边界条件；$\mathrm{BAA}(B),\mathrm{BBB}(B)$：其两种二维像。

## 要点

1. 四维 R-对称是 $\mathrm{SO}(6)_R$，含块对角子群 $\mathrm{SO}(2)_V \times \mathrm{SO}(4)_A$；沿 $C$ 的扭化只用到 $\mathrm{SO}(2)_V$ 因子（p.2）。
2. $\mathrm{SO}(4)_A$ 在扭化后存活，成为二维理论的 R-对称（p.2）。
3. 扭化紧化保 $(4,4)$ 二维超对称（p.2）。
4. 四维半 BPS 边界条件自然保留 $\mathrm{SO}(3)_H \times \mathrm{SO}(3)_C \subset \mathrm{SO}(6)_R$；把 $\mathrm{SO}(2)_V$ 嵌入其中一个 $\mathrm{SO}(3)$，分别得到 BAA 或 BBB 膜（p.5）。
5. 例：四维 Dirichlet 边界条件 $D$ 的 BAA 扭化给 $F_p$ 膜，BBB 扭化给 Dirichlet 边界条件 $D_\mu$（p.5）。

## 核心公式

$$
\mathrm{SO}(6)_R \;\supset\; \mathrm{SO}(2)_V \times \mathrm{SO}(4)_A
$$

$$
\text{4d }\mathcal N=4 \;\xrightarrow{\ \text{twist on } C\ }\; \text{2d }(4,4)
$$

$$
\mathrm{SO}(2)_V \subset \mathrm{SO}(3)_H \ \text{or}\ \mathrm{SO}(3)_C \;\Rightarrow\; \text{BAA or BBB}
$$

## 常见误解

- $(4,4)$ 来自扭化紧化，不要把它算在半 BPS 边界条件本身的超对称上（p.2）。
- BAA 与 BBB 是同一扭化紧化下把 $\mathrm{SO}(2)_V$ 嵌入不同 $\mathrm{SO}(3)$ 因子的两种选择，不是两种不同的紧化（p.5）。
- 不要弄反两个因子的角色：扭化用 $\mathrm{SO}(2)_V$，存活为二维 R-对称的是 $\mathrm{SO}(4)_A$（p.2）。

## 相关卡

- [S-对偶与四维 N=4 规范理论](../concepts/s-duality-n4.md)
- [BAA 膜](../concepts/baa-brane.md)
- [BBB 膜](../concepts/bbb-brane.md)

## 出处（印刷页）

- §1.1 The twisted compactification of half-BPS boundary conditions / p.2（`工程文件/work/pages/p003.txt:L38-L38`）
  > The twisted compactiﬁcation preserves (4, 4) two-dimensional supersymmetry.
- §1.1.4 Twisted compactification / p.5（`工程文件/work/pages/p006.txt:L9-L11`）
  > A natural way to produce BBB and BAA branes in the two-dimensional theory is to adapt the twisted compactiﬁcation along C to standard half-BPS boundary conditions for the four-dimensional gauge theory.

> 说明：据原文 §1.1（p.2）与 §1.1.4（p.5）中文重写；术语按工程 glossary.tsv（扭化紧化、BAA 膜、BBB 膜、R-对称）。
