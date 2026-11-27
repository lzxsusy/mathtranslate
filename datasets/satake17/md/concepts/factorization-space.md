# 分解空间

> `satake17/concept/factorization-space` · 轨道 E · 卷积与对称幺半 · 状态 dev

> **先自测**：分解空间的两条公理为什么恰好把「点可以相撞、也可以分开」编码成一个几何对象？

## 一句话

曲线 $X$ 上一族定义在 $X^I$ 上的 ind-概形，配以对满射 $J\twoheadrightarrow I$ 的典范同构，公理地表达「重复一点只算一次」与「无交并等于逐点乘积」；Beilinson–Drinfeld Grassmann 簇是基本例子。

## 定义

$X$ 上的分解空间 $\mathcal{G}_X$ 由以下数据组成：对每个有限集 $I$，一个 $X^I$ 上的 ind-概形 $\mathcal{G}_{X^I}$；以及对每个满射 $p\colon J\twoheadrightarrow I$ 的函子性同构，表达两件事：(i) 把某点重复若干次与只取该点一次给出同一对象（对角方向的幂等性）；(ii) 若干互不相交的点给出对应诸点对象的乘积。底本把严格定义留给听众（原文：Sorry Arun, I am going to let you insert the technical definition later），故本卡只到公理层面。

**记号**：$\mathcal{G}_{X^I}$ 为 $\mathcal{G}_X$ 在 $X^I$ 上的版本；$p^{-1}(i)=J_i$ 时公理说 $\mathcal{G}_{X^J}\cong\prod_{i\in I}\mathcal{G}_{X^{J_i}}$（在 $X^I$ 上）。基本例子是 BD Grassmann 簇 $\mathcal{G}r(G,X)$。

## 要点（为什么需要它）

1. 两条公理分别管「对角」与「分离」：满射 $p\colon J\twoheadrightarrow I$ 的纤维 $J_i=p^{-1}(i)$ 给出 $X^{J_i}$，公理说 $\mathcal{G}_{X^J}$ 与诸 $\mathcal{G}_{X^{J_i}}$ 的乘积在 $X^I$ 上典范同构。
2. 基本例子是 Beilinson–Drinfeld Grassmann 簇：$R\mapsto\{(D,\mathcal{F},\beta)\}$，$D$ 是相对有效 Cartier 除子，$\mathcal{F}$ 是 $X_R$ 上的 $G$-torsor，$\beta\colon\mathcal{F}|_{X_R\setminus D}\cong\mathcal{F}_0|_{X_R\setminus D}$ 与平凡 torsor 在除子外的同构。
3. 用途是整体化：把 $\mathrm{Sat}_G$ 换成 $X$ 上的分解版本 $\mathrm{Sat}_X$，在其上造外卷积与融合积；融合积的交换性再反过来证明 $\star$ 是对称幺半的。
4. 与 ULA 的接口：$\mathrm{Sat}_{X^I}$ 取的是相对 $\mathcal{G}r_{X^I}\to X^I$ 的 ULA 对象全子范畴，命题 11.4 才保证「开集上取外积、沿对角线中间延拓」仍得反常层。
5. 底本脚注 34 说明 fusion 之名来自「曲线上两个不同点相撞（融合）」，这是命名的来历，不是公理的一部分。

## 核心公式

$$
\mathcal{G}_X=\{\mathcal{G}_{X^I}\}_{I\ \text{有限}},\qquad p\colon J\twoheadrightarrow I\ \Longrightarrow\ \mathcal{G}_{X^J}\cong\prod_{i\in I}\mathcal{G}_{X^{J_i}}\mathcal{G}r(G,X)(R)=\{(D,\mathcal{F},\beta)\},\qquad \beta\colon\mathcal{F}|_{X_R\setminus D}\xrightarrow{\ \sim\ }\mathcal{F}_0|_{X_R\setminus D}\Sigma=\coprod_{n\ge0}X^n/S_n,\qquad \mathcal{G}r_x\cong\mathrm{Gr}_G\ \ (x\in X\ \text{对应}\ D_x\in\Sigma)
$$

$$
\mathcal{G}r(G,X)(R)=\{(D,\mathcal{F},\beta)\},\qquad \beta\colon\mathcal{F}|_{X_R\setminus D}\xrightarrow{\ \sim\ }\mathcal{F}_0|_{X_R\setminus D}
$$

$$
\Sigma=\coprod_{n\ge0}X^n/S_n,\qquad \mathcal{G}r_x\cong\mathrm{Gr}_G\ \ (x\in X\ \text{对应}\ D_x\in\Sigma)
$$

## 常见误解

- 公理是一族同构（对每个满射 $p$），不是一个乘法映射 $m\colon\mathcal{G}_X\times\mathcal{G}_X\to\mathcal{G}_X$；读成幺半群会丢掉「重复点只算一次」那一条。
- $X$ 必须是光滑几何连通曲线（§10 开头的假设）；换到一般概形，BD Grassmann 簇的分解性质不再显然，底本也未处理。
- 分解空间是 ind-概形族而不是单个概形：每个 $\mathcal{G}_{X^I}$ 都是 ind-概形，直接谈「$\mathcal{G}_X$ 的维数」没有意义。

## 相关卡

[融合积](../concepts/fusion-product.md) · [泛局部无环（ULA）层](../concepts/ula.md) · [Beilinson–Drinfeld Grassmann 簇](../concepts/bd-grassmannian.md) · [反常层的卷积 $\star$](../concepts/convolution.md)

## 出处（印刷页）

- A p.30–31（A p.30）

> 说明：据底本 §11 定义 11.2、例 11.3 与 §10 定义 10.10 改写；「两族同构分别管对角与分离」的解读为本卡整理（B 级），底本把技术定义留给听众，未给出完整公理。
