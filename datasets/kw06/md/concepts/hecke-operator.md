# Hecke 算子

> `kw/concept/hecke-operator` · 轨道 E · Langlands 与翻译器 · 状态 dev

> **先自测**：Hecke 算子怎样修改丛，它为什么等于 't Hooft 算子的作用？

## 一句话

Hecke 算子：在曲线一点 $z$ 处把丛按权 $^Lw$ 修改，对应 $\mathrm{Bun}_G\times\mathrm{Bun}_G$ 中的 Hecke 对应；本文说明 't Hooft 算子的作用就是它。

## 定义

Hecke 算子在 $C$ 的点 $z$ 处修改 $G$-丛：给定型 $^Lw$，取在 $z$ 外与 $E_-$ 同构、只在 $z$ 处允许奇异的 $E_+$，这些配对构成 Hecke 对应 $Q(^Lw,z)\subset\mathrm{Bun}_G\times\mathrm{Bun}_G$。对层的作用由拉回、张量、前推三步构成，称 Hecke 函子。

**记号**：$^Lw$：$^L G$ 的权（修改型）；$z$：修改点；$Q(^Lw,z)$：Hecke 对应。

## 要点（为什么需要它）

1. 它是 §9 的主角：'t Hooft 算子插在一点，正好做一次 Hecke 修改。
2. 它把几何 Langlands 两端连起来：Hecke 特征层就是 Hecke 算子的本征层。
3. $U(1)$ 情形整个论证是初等的：$c_1$ 守恒迫使 $L_+=L_-\otimes\mathcal O(p_0)^m$。
4. 修改只在一点发生，丛在 $C\setminus\{z\}$ 上保持同构。

## 核心公式

$E'\big|_{C\setminus z}\cong E\big|_{C\setminus z}$

$L_+\cong L_-\otimes\mathcal O(p_0)^m\quad (G=\mathrm U(1))$

## 定理与证明（或缺口）

### 't Hooft 算子等于 Hecke 算子

在 $\mathbb R\times C$ 上插入 't Hooft 算子 $T(^Lw)$ 等价于在对应点对丛做型 $^Lw$ 的 Hecke 修改；$U(1)$ 时 $T(m)$ 就是扭 $\mathcal O(p_0)^m$。

> 证明状态：**sketch**。原文对 $U(1)$ 给出完整论证（p.130–131），$U(N)$ 经极大环面逐项作用（p.132）；一般 $G$ 只以 ${}^LG$ 的表示与 Hecke 修改相对照，未在 §9.1 逐步证明。

出处：`B p.130–131 eq (9.10)`

## 常见误解

- 把 Hecke 算子当成有限维矩阵或丛的自同态；它作用在层/膜范畴上，是函子。
- 以为 Hecke 修改是换一个完全不同的丛；修改只在一点，外部保持同构。
- 弄错权所在的群：$^Lw$ 是 $^L G$ 的权，不是 $G$ 的。

## 相关卡

[Hecke 特征层](../concepts/hecke-eigensheaf.md) · ['t Hooft 算子](../concepts/thooft-operator.md) · [仿射 Grassmannian](../concepts/affine-grassmannian.md) · ['t Hooft 算子的 Hecke 修改：U(1) 到 U(N)](../derivations/toofty-hecke.md)

## 出处（印刷页）

- B p.128–131（B p.128–131 eq (9.10)）
- B p.149（B p.149）

> 说明：A=原文 p.128–131 给 U(1) 的完整论证与 p.149 的 Hecke 对应；B='t Hooft 与 Hecke 的一般对应；C=层论版的 Hecke 函子取自数学文献，非原文。
