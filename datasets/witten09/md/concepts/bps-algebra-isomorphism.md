# 两套计算的相等：(5.17) 与几何 Langlands

> `witten09/concept/bps-algebra-isomorphism` · 轨道 §5.5.2 · 状态 dev

> **先自测**：(5.17) 两边各自按什么分次，为什么这个等价算几何 Langlands 的“曲面版本”？

## 一句话

两种描述给出同一 BPS 态空间：$\bigotimes_{j=1}^k W_j\cong\bigoplus_n H^*_{L^2\mathrm{harm}}(M_n)$（5.17）。右边按瞬子数与磁荷分次，左边按 $L_0$ 与电荷分次；这个等价与 [24,25,26] 的核心主张平行，是本文对“曲面上的几何 Langlands”的物理论证。

## 定义

把描述 I 与描述 II 的 BPS 态空间等同，得到 $\bigotimes_{j=1}^k W_j\cong\bigoplus_n H^*_{L^2\mathrm{harm}}(M_n)$（5.17）：左边是 $k$ 个级 1 仿射 Kac–Moody 模的张量积，右边是 $\mathrm{TN}_k$ 上瞬子模空间的 $L^2$ 调和形式上同调。右边按瞬子数与磁荷分次，左边按 $L_0$ 与电荷分次，两个分次在等价下对应。原文指出这与 [24,25,26] 的核心主张密切平行；差别在于本文用 $L^2$ 调和形式、用 $\mathrm{TN}_k$ 的超凯勒度规而非 $A_{k-1}$ 消解，并且多出一些在消解上没有对应物的瞬子模空间分支。

**记号**：$W_j$：第 $j$ 个级 1 模；$M_n$：瞬子模空间；$n$：瞬子数；$L_0$：左边分次；磁荷/电荷：右边分次。

## 要点

1. (5.17)：$\bigotimes_j W_j\cong\bigoplus_n H^*_{L^2\mathrm{harm}}(M_n)$。
2. 右边分次 = 瞬子数 + 磁荷；左边分次 = $L_0$ + 电荷。
3. 与 [24,25,26] 的数学结果平行，但工具不同（$L^2$ vs 其它上同调；$\mathrm{TN}_k$ vs ALE 消解）。
4. 描述 II 没有额外 BPS 态，因为那里瞬子不保超对称（曲率 vs 耦合 (5.2)）。

## 核心公式

$$
\bigotimes_{j=1}^{k}W_j\;\cong\;\bigoplus_{n}H^*_{L^2\mathrm{harm}}(M_n)
$$

$$
\text{grading}:\ (n,\text{magnetic charge})\ \longleftrightarrow\ (L_0,\text{electric charge})
$$

## 常见误解

- 这是物理等价/论证，不是数学定理；(5.17) 的严格版本仍需数学证明。
- 两边分次对应，但不能由此推出每个分量的维数相等而忽略多余分支。

## 相关卡

- [描述 I：瞬子模空间的 $L^2$ 调和形式](../concepts/description-i.md)
- [描述 II：级 1 仿射 Kac–Moody 模](../concepts/description-ii.md)
- [两种方法计算 BPS 态空间](../concepts/two-ways-bps.md)
- [几何 Langlands 对应：两个范畴的等价](../concepts/geometric-langlands-correspondence.md)

## 出处（印刷页）

- §5.5.2 两套计算相等（p.26） / p.27（`工程文件/work/pages/p027.txt:L4-L5`）
  > The right hand side is graded by instanton number and magnetic charge, and the left hand side by L0 and electric charge.

> 说明：据 §5.5.2–§5.5.3（p.26–27）重写；术语按工程 glossary.tsv（BPS 态空间、分次、几何 Langlands）。
