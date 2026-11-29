# 电磁对偶（S-对偶）作为几何 Langlands 的物理来源

> `witten09/concept/electric-magnetic-duality` · 轨道 §1 · 状态 dev

> **先自测**：四维电磁对偶具体交换什么，它为什么足以“解释”几何 Langlands 的范畴等价？

## 一句话

几何 Langlands 通常表述为 Riemann 面上的范畴等价；维滕把它看成四维 $\mathcal N=4$ 超杨–Mills 电磁对偶的推论，再把四维对偶看成六维 $(0,2)$ 理论存在的推论。本文的主线就是这条“降维解释链”。

## 定义

四维 $\mathcal N=4$ 超对称杨–Mills 有电磁对偶：它交换规范群 $G$ 与 Langlands 对偶群 $G^\vee$、交换强耦合与弱耦合（$\tau\mapsto-1/(n_g\tau)$，单链情形 $n_g=1$）、并交换 Wilson 算子与 't Hooft 算子。沿 Riemann 面 $C$ 扭化紧化后，四维对偶变成 $C$ 上两个二维理论的镜像对称；后者正是几何 Langlands 的物理形式。

**记号**：$G$：规范群；$G^\vee$：Langlands 对偶群；$\tau=\theta/2\pi+4\pi i/e^2$：复耦合；$n_g$：单链群的 lacing 数（单链为 1）。

## 要点

1. 解释链：六维 $(0,2)$ 理论 → 四维 $\mathcal N=4$ 电磁对偶 → 二维镜像对称 → 几何 Langlands。
2. 对偶交换 $G\leftrightarrow G^\vee$ 与 $\tau\leftrightarrow-1/(n_g\tau)$，并交换 Wilson 与 't Hooft 算子。
3. 几何 Langlands 的 Hecke 特征层、D 模因此获得物理解释，而不是新的数学证明。
4. 同一框架还给出复曲面上“几何 Langlands 类比”的解释（§5）。

## 核心公式

$\tau\longmapsto-\frac{1}{n_g\,\tau}$（单链 $G$ 的 S-对偶）

## 常见误解

- 这是“理解/解释”，不是数学证明：原文明确把几何 Langlands 的数学陈述与物理解释分开。
- 对偶群 $G^\vee$ 只在单链时与 $G$ 同 Lie 代数；非单链要用外自同构扭化（§5.5.3）。

## 相关卡

- [量子场论的三层输出：配分函数、态空间、态向量](../concepts/qft-three-layers.md)
- [几何 Langlands 对应：两个范畴的等价](../concepts/geometric-langlands-correspondence.md)
- [六维 (0,2) 型超共形理论](../concepts/six-dimensional-theory.md)

## 出处（印刷页）

- 摘要（p.1） / p.1（`工程文件/work/pages/p001.txt:L5-L7`）
  > Geometric Langlands duality is usually formulated as a statement about Riemann surfaces, but it can be naturally understood as a consequence of electric-magnetic duality of four-dimensional gauge theory.

> 说明：据摘要（p.1）与 §1（p.1–2）重写；术语按工程 glossary.tsv（电磁对偶、S-对偶、对偶群）。
