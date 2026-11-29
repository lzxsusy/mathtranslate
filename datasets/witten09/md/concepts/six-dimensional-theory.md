# 六维 (0,2) 型超共形理论

> `witten09/concept/six-dimensional-theory` · 轨道 §4 · 状态 dev

> **先自测**：这个六维理论为什么必须存在，它没有拉氏量又如何定义？

## 一句话

对每个单链李群 $G$，存在一个六维共形场论，其 gerbe 的“类型”是 $G$。它是 M5 膜的世界体理论，没有已知拉氏量；紧化到五维给 $G$ 的 5d 规范理论，紧化到四维给 $\mathcal N=4$ 超杨–Mills。这是全文“六维来源”的基石。

## 定义

对每个单链李群 $G$，存在一个六维共形场论，原文称其与“$G$ 型 gerbe”相关联。它的物理来源是 M 理论中 M5 膜的世界体理论（$A_{N-1}$ 型对应 $G=SU(N)$），具有 $(0,2)$ 超对称；至今没有已知的拉氏量描述。把其中一个方向紧化成圆，得到五维 $G$ 规范理论；再紧化到四维，得到 $\\mathcal N=4$ 超杨–Mills。原文在 §4 用它解释四维电磁对偶的来源。

**记号**：$G$：单链李群；$M_6$：六维时空；$M_5\times S^1$：紧化；$R$：圆半径；$\mathcal N=4$：四维超对称代数。

## 要点

1. 存在性来自弦论/M 理论，不是由拉氏量定义的。
2. 紧化 $S^1$：六维 → 五维 $G$ 规范理论，耦合 $\sim 1/R$。
3. 再紧化：五维 → 四维 $\mathcal N=4$ 超杨–Mills，$\tau=iR/S$ 或 $iS/R$。
4. 非单链群要用外自同构 $\lambda$ 扭化（§5.5.3）。

## 核心公式

$$
S^1\ \text{紧化}:\quad \frac{1}{g_5^2}\sim\frac{1}{R}
$$

$$
\tau=i\frac{R}{S}\ \text{或}\ i\frac{S}{R}
$$

## 常见误解

- 原文说“in some sense associated with gerbes of type $G$”，这是定性说法，不是把理论等同于 gerbe。
- 六维理论本身不是规范理论；规范场只在紧化后出现。

## 相关卡

- [电磁对偶（S-对偶）作为几何 Langlands 的物理来源](../concepts/electric-magnetic-duality.md)
- [$M_5\times S^1$ 约化与四维 $\mathcal N=4$ 的来源](../concepts/m5-reduction.md)
- [六维自对偶 gerbe 理论](../concepts/selfdual-gerbe.md)

## 出处（印刷页）

- §4 非 Abel 情形（p.8） / p.9（`工程文件/work/pages/p009.txt:L35-L36`）
  > For every simply-laced Lie group G, there is a six-dimensional conformal ﬁeld theory that in some sense is associated with gerbes of type G.

> 说明：据 §4（p.8–9）重写；术语按工程 glossary.tsv（(0,2) 理论、M5 膜、紧化）。
