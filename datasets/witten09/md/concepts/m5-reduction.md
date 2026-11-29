# $M_5\times S^1$ 约化与四维 $\mathcal N=4$ 的来源

> `witten09/concept/m5-reduction` · 轨道 §4 · 状态 dev

> **先自测**：为什么六维理论约化出的五维耦合是 $1/R$，四维的 S-对偶又为什么是交换两个圆？

## 一句话

六维理论放在 $M_5\times S^1$ 上，沿圆约化得到五维 $G$ 规范理论，作用量 $\propto 1/R$；再把五维理论沿另一个圆约化到四维，得到 $\mathcal N=4$ 超杨–Mills，其复耦合 $\tau=iR/S$ 或 $iS/R$。S-对偶于是等价于交换两个圆。

## 定义

令 $M_6=M_5\times S^1$，度规取乘积 $g_6=g_5\oplus g_1$。把六维 $(0,2)$ 型 $G$ 理论沿圆约化，长距离下得到五维 $G$ 规范理论，其作用量为 $I_5=\frac{1}{8\pi R}\int_{M_5}\mathrm{Tr}\,F\wedge\star F$，即 $1/g_5^2\sim 1/R$。若五维流形再取 $M_4\times S^1$（半径 $S$），进一步约化到四维 $M_4$，得到 $\mathcal N=4$ 超杨–Mills，复耦合 $\tau=iS/R$（或按另一约定 $iR/S$）。S-对偶 $\tau\mapsto-1/\tau$ 正好对应把两个圆 $R\leftrightarrow S$ 交换。

**记号**：$R$：$S^1$ 半径；$S$：第二圆的半径；$g_5$：五维耦合；$\tau=iS/R$：四维复耦合；$I_5$：五维作用量。

## 要点

1. 六维 → 五维：$1/g_5^2\sim 1/R$，半径越小耦合越强。
2. 五维 → 四维：$\tau=iS/R$（或 $iR/S$），两个半径的比给出复耦合。
3. S-对偶 $\tau\mapsto-1/\tau$ = 交换 $R$ 与 $S$ = 交换两个紧化圆。
4. 这条链解释了为什么四维电磁对偶“来自”六维理论。

## 核心公式

$$
I_5=\frac{1}{8\pi R}\int_{M_5}\mathrm{Tr}\,F\wedge\star F,\qquad \frac{1}{g_5^2}\sim\frac{1}{R}
$$

$$
\tau=i\frac{S}{R}\ \text{或}\ i\frac{R}{S},\qquad \tau\longmapsto-\frac{1}{\tau}
$$

## 常见误解

- 原文的 $\tau$ 有两种约定（$iS/R$ 与 $iR/S$），读公式时要看上下文，不要混用。
- 约化得到的是五维/四维规范理论，不是把六维理论“等同”于规范理论；只在长距离极限成立。

## 相关卡

- [六维 (0,2) 型超共形理论](../concepts/six-dimensional-theory.md)
- [电磁对偶（S-对偶）作为几何 Langlands 的物理来源](../concepts/electric-magnetic-duality.md)
- [共形块空间：六维理论的“配分函数”](../concepts/conformal-blocks.md)

## 出处（印刷页）

- §4 约化（p.9） / p.10（`工程文件/work/pages/p010.txt:L9-L10`）
  > Let M6 = M5 × S1 be the product of a ﬁve-manifold M5 with a circle; we endow it with a product metric g6 = g5 ⊕g1.

> 说明：据 §4（p.9–11）重写；术语按工程 glossary.tsv（紧化、五维规范理论、复耦合）。
