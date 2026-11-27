# Hecke 对应与几何 Langlands

> `satake17/concept/hecke-correspondence` · 轨道 G · 物理、Hecke 算子与导出 Satake · 状态 dev

> **先自测**：为什么「$x$ 与 $x$ 处的算子交换」这件小事，会推出 $\mathrm{Bun}_G C$ 上一大批对称性并通向几何 Langlands？

## 一句话

在 $x$ 外同构的一对主 $G$-丛构成的对应 $\mathcal{H}_x\rightrightarrows\mathrm{Bun}_G C$；$V\in\mathrm{Sat}_G$ 沿它给出 $\mathrm{Bun}_G C$ 上的 Hecke 算子，而几何 Langlands 就是把这批算子同时对角化。

## 定义

设 $C$ 是 Riemann 面，$\mathrm{Bun}_G C$ 是 $C$ 上主 $G$-丛的模空间。对 $x\in C$，Hecke 对应是 $\mathcal{H}_x\rightrightarrows\mathrm{Bun}_G C$，其中 $\mathcal{H}_x$ 是「在 $C\setminus x$ 外同构的一对对主 $G$-丛」构成的空间；它是结构群为 $L^+G$ 的 $\mathrm{Gr}_G$-丛。于是 $V\in\mathrm{Sat}_G$ 沿 $\mathcal{H}_x\to\mathrm{Bun}_G C$ 给出层 $\mathcal{K}_V$，得函子 $\mathrm{Sat}_G\to\operatorname{End}(\mathrm{Shv}(\mathrm{Bun}_G C))$（这里的层实指 D-模）。

**记号**：$\mathcal{H}_x$ 带两次投影 $\mathcal{H}_x\rightrightarrows\mathrm{Bun}_G C$；$\mathrm{Shv}$ 在此实指 D-模范畴，$D\text{-}\mathrm{Mod}(\mathrm{Bun}_G C)$。

## 要点（为什么需要它）

1. $\mathcal{H}_x$ 是 $\mathrm{Gr}_G$-丛且结构群为 $L^+G$：这正是「$L^+G$-等变的对象（$V\in\mathrm{Sat}_G$）能落成 $\mathcal{H}_x$ 上的层」的原因。
2. 几何 Satake 把 $\mathrm{Sat}_G$ 认成 $\mathrm{Rep}\,G^\vee$，于是这批算子有了名字：$V$ 给出 Hecke 算子 $T_V$；$x\neq x^{\prime}$ 时 $T_V$ 与 $T_W$ 交换，因为 $\mathrm{Sat}_G$ 对称幺半。
3. 几何 Langlands 的目标是把 $\prod_{x\in C}\mathrm{Rep}\,G^\vee$ 的作用同时对角化，即 $\mathrm{QCoh}(\mathrm{Loc}_{G^\vee}C)\simeq D\text{-}\mathrm{Mod}(\mathrm{Bun}_G C)$，且保 Hecke 算子。
4. 严格化走 Tannakian 视角：$X:=\operatorname{Spec}\bigl(\bigotimes_{x\in C}\mathrm{Rep}\,G^\vee\bigr)$ 应理解为「$C$ 上 $G^\vee$-作用的连续数据」，即 $\mathrm{Loc}_{G^\vee}C$；Wilson 线是其中「沿 $x$ 取值」的向量丛。
5. 物理版本：$\mathcal{H}_x$ 是「意大利饺」$C\amalg_{C\setminus x}C$ 上的 $\mathrm{Bun}_G$，即 $\mathrm{Bun}_G C\times_{\mathrm{Bun}_G(C\setminus x)}\mathrm{Bun}_G C$——静态的对应被解释成带时间的线算子。

## 核心公式

$$
\mathcal{H}_x\rightrightarrows\mathrm{Bun}_G C,\qquad \mathcal{H}_x=\mathrm{Bun}_G C\times_{\mathrm{Bun}_G(C\setminus x)}\mathrm{Bun}_G C\mathrm{Sat}_G\longrightarrow\operatorname{End}\bigl(\mathrm{Shv}(\mathrm{Bun}_G C)\bigr),\qquad V\mapsto\mathcal{K}_V\mathrm{QCoh}(\mathrm{Loc}_{G^\vee}C)\ \simeq\ D\text{-}\mathrm{Mod}(\mathrm{Bun}_G C)
$$

$$
\mathrm{Sat}_G\longrightarrow\operatorname{End}\bigl(\mathrm{Shv}(\mathrm{Bun}_G C)\bigr),\qquad V\mapsto\mathcal{K}_V
$$

$$
\mathrm{QCoh}(\mathrm{Loc}_{G^\vee}C)\ \simeq\ D\text{-}\mathrm{Mod}(\mathrm{Bun}_G C)
$$

## 常见误解

- 底本明说 by sheaves we really mean D-modules：$\operatorname{End}(\mathrm{Shv})$ 要读成 D-模自同态，不要当构造层（constructible sheaves）处理。
- $\mathcal{H}_x$ 是 $\mathrm{Gr}_G$-丛（结构群 $L^+G$），不是 $LG$-丛；只有 $L^+G$-等变的对象才能下降成 $\mathcal{H}_x$ 上的层。
- 图 (13.1) 是 correspondence：$\mathcal{H}_x$ 到 $\mathrm{Bun}_G C$ 有两次投影，不是单一映射；把它读成态射会丢掉「在 $x$ 外同构」的数据。
- 交换性来自 $\mathrm{Sat}_G$ 对称幺半（定理 11.6），不是显然的；这正是几何 Satake 定理的推论，也是几何 Langlands 的起点。

## 相关卡

[Wilson 线与算子](../concepts/wilson-line.md) · [几何 Satake 定理](../concepts/geometric-satake.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [反常层的卷积 $\star$](../concepts/convolution.md)

## 出处（印刷页）

- A p.35（A p.35）

> 说明：据底本 §13.1（p.35）(13.1)、(13.2) 与 Hecke 算子一段改写；「correspondence 不是映射」「Shv 实为 D-模」两条按原文措辞点明；物理版本的意大利饺来自 §13.2（p.36）(13.3)。
