# 泛局部无环（ULA）层

> `satake17/concept/ula` · 轨道 E · 卷积与对称幺半 · 状态 dev

> **先自测**：为什么「$f$-ULA 且开集上反常」就足以推出整体反常，并且恰是开集限制的中间延拓？

## 一句话

相对 $f\colon T\to S$ 的泛局部无环复形，是对任意基变换都保持「局部无环」的层论条件；命题 11.4 用它把「开集上反常」升级为「整体反常且为中间延拓」。

## 定义

设 $f\colon T\to S$ 是有限型概形态射。复形 $\mathcal{A}\in D^b_c(T)$ 称为 $f$-ULA（universally locally acyclic，泛局部无环），若对每个基变换方块（由 $S^{\prime}\to S$ 的拉回给出）拉回后的复形相对 $f$ 局部无环；直观地说，$\mathcal{A}$ 与「沿 $f$ 的紧支上同调」的基变换相容。底本只给缩写并写作 universally locally acyclic (ULA) objects with respect to $\mathcal{G}r_{X^I}\to X^I$，未展开定义。

**记号**：$\mathrm{Sat}_X\subset\mathrm{P}_{(L^+G)_X}(\mathcal{G}r_X)$ 是相对 $\mathcal{G}r_X\to X$ 的 ULA 对象全子范畴。

## 要点（为什么需要它）

1. ULA 是「局部无环」的基变换稳定版本：对一切基变换 $S^{\prime}\to S$，拉回复形在 $T\times_S S$ 上仍局部无环；因此六函子的基变换公式在此变成可计算的性质。
2. 命题 11.4：$D\subset S$ 是光滑 Cartier 除子，$\mathcal{A}$ 是 $f$-ULA 且 $\mathcal{A}|_U$（$U=S\setminus D$）反常，则 $\mathcal{A}$ 反常且 $\mathcal{A}\cong j_{!*}(\mathcal{A}|_U)$，并有 $i^*[-1]\mathcal{A}\simeq i^![1]\mathcal{A}$（两者都反常）。
3. 这正是融合积需要的：外积在 $U^I$ 上（分离情形）是 ULA，中间延拓后由命题 11.4 保证仍反常，故定义 11.5 合法。
4. $\mathrm{Sat}_X$ 不是「$X$ 上的反常层」，而是「相对 $X$ 的 ULA 且逐纤维反常」：分层随 $X$ 移动，这是全节的技术支点。
5. 在一点处取纤维，ULA 条件退化为通常的反常性；所以 $\mathrm{Sat}_X$ 是 $\mathrm{Sat}_G$ 的整体化，而不是另一个范畴。

## 核心公式

$$
\mathrm{ULA}\colon\ \forall\,(S^{\prime}\to S),\quad \mathcal{A}|_{T\times_S S}\ \text{相对}\ f\ \text{局部无环}\mathcal{A}\ f\text{-ULA},\ \mathcal{A}|_U\ \text{反常}\ \Longrightarrow\ \mathcal{A}\cong j_{!*}(\mathcal{A}|_U)i^*[-1]\mathcal{A}\simeq i^![1]\mathcal{A}
$$

$$
\mathcal{A}\ f\text{-ULA},\ \mathcal{A}|_U\ \text{反常}\ \Longrightarrow\ \mathcal{A}\cong j_{!*}(\mathcal{A}|_U)
$$

$$
i^*[-1]\mathcal{A}\simeq i^![1]\mathcal{A}
$$

## 常见误解

- ULA 不是局部常值：局部无环允许非平凡单值性，比局部系统弱；把 ULA 当 local system 会误判 $\mathrm{Sat}_X$ 的对象。
- $i^*[-1]\simeq i^![1]$ 两边的移位方向相反（一边 $[-1]$、一边 $[1]$），记反就变成同一次数上的恒等，性质全丢。
- 命题 11.4 要求 $D\subset S$ 是光滑 Cartier 除子（不是任意闭子集），且 $\mathcal{A}|_U$ 必须反常；两条缺一不可。

## 相关卡

[分解空间](../concepts/factorization-space.md) · [融合积](../concepts/fusion-product.md) · [反常层](../concepts/perverse-sheaf.md) · [相交上同调与相交复形](../concepts/intersection-cohomology.md)

## 出处（印刷页）

- A p.31（A p.31）

> 说明：命题 11.4 与 $\mathrm{Sat}_X$ 的定义据底本 p.31 改写；ULA 的基变换式定义底本未给，为本卡按 Beilinson 的通行定义补出（B 级），故 pitfalls 只点名原文能核对的部分。
