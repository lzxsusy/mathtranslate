# 半小映射

> `satake17/concept/semismall` · 轨道 C · 反常层、导出范畴与分解定理 · 状态 dev

> **先自测**：半小条件为什么恰好是让 $Rf_*\mathbb Q_X[\dim X]$ 成为反常层、并使分解定理简化为「相关层直和」的临界条件？

## 一句话

满足 $\dim X\times_Y X=\dim X$ 的紧合映射：纤维「不够胖」，使常值层直像移位后成为反常层，分解定理简化为相关层的直和。Springer 消解与爆破都是其例。

## 定义

称映射 $f:X\to Y$ 半小，若 $\dim(X\times_Y X)=\dim X$。由于 $X\times_Y X$ 可约、其每个不可约分支的维数至少是 $\dim X$，该条件等价于说所有分支都取到最小可能的维数。按纤维维数分层 $S_k:=\{y\in Y\mid\dim f^{-1}(y)=k\}$ 时，$f$ 半小当且仅当对所有 $k$ 有 $\dim S_k+2k\le\dim X$（命题 8.8）。

**记号**：$S_k$ 为纤维维数恰为 $k$ 的层；$A_{\mathrm{rel}}$ 为相关层集合（定义 8.11）；$St:=X\times_Y X$ 称 Steinberg 簇（$f$ 为 Springer 消解时）。

## 要点（为什么需要它）

1. 几何含义：半小要求纤维不能太胖——若某个层的余维为 $c$，则其上的纤维维数至多 $c/2$；这就是不等式 $\dim S_k+2k\le\dim X$ 的读法。
2. 判据（命题 8.8）依赖 Chevalley 定理（8.7）：$\{y\mid\dim f^{-1}(y)\ge k\}$ 是 $Y$ 的闭子簇（原文误印 of $X$），故按纤维维数分层是代数分层，半小成为可检验的不等式。
3. 与分解定理的接口：$X$ 光滑且 $f$ 半小时 $Rf_*\mathbb Q_X[\dim X]$ 是反常层（而非只是可构造复形），于是分解定理的直和项只剩相关层，且 $\mathrm{End}_{\mathrm{Perv}(Y)}(Rf_*\mathbb Q_X[\dim X])$ 半单。
4. 三个可算的例：爆破 $\mathbb P^2$ 于一点（8.5）、$\mathbb C^m\subset\mathbb C^n$ 的爆破半小当且仅当 $n-m\le2$（8.9）、$SL_2$ 的 Springer 消解（8.10，$X\times_Y X$ 有两个不可约分支）。

## 核心公式

$$
f\ \text{半小}\iff \dim(X\times_Y X)=\dim X\dim S_k+2k\le\dim X\quad\text{对一切 }k,\qquad S_k=\{y\in Y\mid\dim f^{-1}(y)=k\}Rf_*\mathbb Q_X[\dim X]\in\mathrm{Perv}(Y),\qquad Rf_*\mathbb Q_X[\dim X]\cong\bigoplus_{\alpha\in A_{\mathrm{rel}}}IC_{S_\alpha}(L_\alpha)
$$

$$
\dim S_k+2k\le\dim X\quad\text{对一切 }k,\qquad S_k=\{y\in Y\mid\dim f^{-1}(y)=k\}
$$

$$
Rf_*\mathbb Q_X[\dim X]\in\mathrm{Perv}(Y),\qquad Rf_*\mathbb Q_X[\dim X]\cong\bigoplus_{\alpha\in A_{\mathrm{rel}}}IC_{S_\alpha}(L_\alpha)
$$

## 定理与证明（或缺口）

### 半小的分层判据（命题 8.8）

设 $S_k=\{y\in Y\mid\dim f^{-1}(y)=k\}$，它给出 $Y$ 的分层；则 $f$ 半小当且仅当对所有 $k$ 有 $\dim S_k+2k\le\dim X$。

> 证明状态：**cited**。原文只陈述，直观解释是「纤维太胖则 $X\times_Y X$ 出现高于 $\dim X$ 的分支」；严格证明要用 Chevalley 定理与维数计数。

出处：`A p.24`

## 常见误解

- 「半小」不是「小」：小映射（small map）要求 $\dim X\times_Y X\le\dim X$ 且各纤维维数有界，半小只取等号这一条；书中只用半小，别把两者混称。
- 等式中的 $X\times_Y X$ 可约，必须逐不可约分支看维数；只算整体维数会把非半小的映射误判为半小。
- 「$Rf_*\mathbb Q_X[\dim X]$ 反常」需要 $X$ 光滑这一条；$X$ 奇异时要用 $IC_X$ 并回到一般分解定理，不能直接引用半小结论。
- 定理 8.7（Chevalley）原文把 $\{y\mid\dim f^{-1}(y)\ge k\}$ 说成 $X$ 的闭子簇，应为 $Y$；照原文会把分层画在错误的簇上。

## 相关卡

[反常分解定理](../concepts/decomposition-theorem.md) · [Springer 消解与 Steinberg 簇](../concepts/springer-resolution.md) · [反常层](../concepts/perverse-sheaf.md)

## 出处（印刷页）

- A p.24（A p.24）
- A p.24（A p.24）
- A p.24（A p.24）

> 说明：据底本 p.24（§8 例 8.5、定义 8.6、定理 8.7、命题 8.8、例 8.9–8.11）改写；Chevalley 的 of $X$ 笔误按 `工程文件/reports/s07-s08-tannakian-decomposition.md` ③-3 处理。
