# 几何 Langlands 对应：两个范畴的等价

> `witten09/concept/geometric-langlands-correspondence` · 轨道 §1.2 · 状态 dev

> **先自测**：两个范畴各是什么，Hecke 算子与 Hecke 特征层在等价下如何对应？

## 一句话

对 Riemann 面 $C$ 与单链复约化群 $G$，几何 Langlands 说 $\mathrm{Coh}(Y_{G^\vee}(C))$ 与 $Z_G(C)$ 上的 D 模范畴等价；Hecke 算子作用对应点支撑凝聚层，Hecke 特征层是“本征”对象。维滕用四维对偶解释这一等价，而不证明它。

## 定义

几何 Langlands 对应断言：$\mathrm{Coh}(Y_{G^\vee}(C))$（$G^\vee$ 的模空间上的凝聚层）与 $D\text{-}\mathrm{mod}(Z_G(C))$（$G$ 的模空间上的 D 模）等价。Hecke 算子对应“点支撑”的凝聚层；在该等价下，点支撑层所对应的 D 模称为 Hecke 特征层。原文用四维电磁对偶解释这一等价：两侧分别是 S-对偶两边的对象。

**记号**：$C$：Riemann 面；$Y_{G^\vee}(C)$：$G^\vee$ 的模空间；$Z_G(C)$：$G$ 的模空间（Hitchin 模空间的组成部分）；$\mathrm{Coh}$：凝聚层范畴；$D\text{-}\mathrm{mod}$：D 模范畴。

## 要点

1. 等价的两侧：$\mathrm{Coh}(Y_{G^\vee}(C))\simeq D\text{-}\mathrm{mod}(Z_G(C))$。
2. Hecke 算子（在 $C$ 上某点改造丛）对应凝聚层侧的点支撑对象。
3. Hecke 特征层是 Hecke 算子的本征对象，是“本征”性质的几何化。
4. 物理上，两侧来自四维 $\mathcal N=4$ 理论 S-对偶的两边；原文只作解释，不给证明。

## 核心公式

$$
\mathrm{Coh}\big(Y_{G^\vee}(C)\big)\;\simeq\;D\text{-}\mathrm{mod}\big(Z_G(C)\big)
$$

## 常见误解

- 不要把 $G$ 与 $G^\vee$ 写反：凝聚层在 $G^\vee$ 一侧，D 模在 $G$ 一侧。
- 原文记号 $Y_{G^\vee}$、$Z_G$ 在文本层被压平，读原文 PDF 时注意上下标。

## 相关卡

- [电磁对偶（S-对偶）作为几何 Langlands 的物理来源](../concepts/electric-magnetic-duality.md)
- [Wilson 算子与 't Hooft 算子](../concepts/wilson-t-hooft-operators.md)

## 出处（印刷页）

- §1.2 几何 Langlands（p.2） / p.3（`工程文件/work/pages/p003.txt:L18-L19`）
  > Indeed, the basic statement is that two categories associated to C are equivalent to each other.

> 说明：据 §1.2（p.2–4）重写；术语按工程 glossary.tsv（Hecke 特征层、凝聚层、D 模）。
