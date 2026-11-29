# 圆丛：从乘积到一般纤维化

> `witten09/concept/circle-fibration` · 轨道 §5.1 · 状态 dev

> **先自测**：圆丛的扭化怎样进入六维理论的作用量，为什么它对应几何 Langlands 中的“参数”？

## 一句话

最基本的推广是不取乘积 $M_5\times S^1$，而取以 $S^1$ 为纤维的圆丛 $S^1\to M_6\to M_5$。纤维化的扭化由第一 Chern 类（或等价的 $f\in H^2(M_5)$）刻画，它给作用量增加一项 $\Delta I=\frac{i}{2\pi}\int f\wedge\mathrm{CS}(A)$。

## 定义

把 $M_6$ 取成圆丛 $S^1\to M_6\xrightarrow{\pi}M_5$（5.1），其扭化由第一 Chern 类 $c_1\in H^2(M_5,\mathbb Z)$ 或曲率 $f$ 刻画。与乘积情形相比，六维理论的作用量多出一项拓扑/边界项 $\Delta I=\frac{i}{2\pi}\int_{M_6}f\wedge\mathrm{CS}(A)$（5.2），其中 $\mathrm{CS}(A)$ 是五维 Chern–Simons 三形式。这一项使约化后的四维理论带上“扭转参数”，正是几何 Langlands 中出现的参数。

**记号**：$\pi:M_6\to M_5$：圆丛；$f\in\Omega^2(M_5)$：纤维化曲率；$c_1$：第一 Chern 类；$\mathrm{CS}(A)$：Chern–Simons 三形式。

## 要点

1. 乘积是 $c_1=0$ 的特例；一般圆丛由 $c_1$（或 $f$）分类。
2. 扭化给作用量加 $\Delta I=\frac{i}{2\pi}\int f\wedge\mathrm{CS}(A)$（5.2）。
3. 约化后这一项变成四维理论的扭转参数，对应几何 Langlands 的参数。
4. 圆丛的观点是 §5 处理曲面情形的基本设定。

## 核心公式

$$
S^1\to M_6\xrightarrow{\pi}M_5,\qquad c_1\in H^2(M_5,\mathbb Z)
$$

$$
\Delta I=\frac{i}{2\pi}\int_{M_6}f\wedge\mathrm{CS}(A)
$$

## 常见误解

- 圆丛不是“把圆逐点粘起来”的平凡构造：不同点的圆可以整体扭转。
- $\Delta I$ 是拓扑项，不改变局部方程，但改变量子化/参数。

## 相关卡

- [共形块空间：六维理论的“配分函数”](../concepts/conformal-blocks.md)
- [允许奇性：$U(1)$ 作用不自由时的商](../concepts/allowing-singularities.md)
- [几何 Langlands 对应：两个范畴的等价](../concepts/geometric-langlands-correspondence.md)

## 出处（印刷页）

- §5.1 圆丛（p.14） / p.15（`工程文件/work/pages/p015.txt:L12-L13`）
  > The simplest generalization8 of this is to consider not a product M5 × S1, but a ﬁbration over M5 with S1 ﬁbers:

> 说明：据 §5.1（p.14–15）重写；术语按工程 glossary.tsv（圆丛、Chern–Simons、扭转参数）。
