# 反常分解定理

> `satake17/concept/decomposition-theorem` · 轨道 C · 反常层、导出范畴与分解定理 · 状态 dev

> **先自测**：分解定理为什么能保证紧合前推的相交复形分裂成相交复形的直和，而普通常值层的直像做不到？

## 一句话

紧合映射的相交复形直像在导出范畴中分裂成反常上同调复形的直和，且每项按目标的分层分解为相交复形的直和；它是「几何起源的层都半单」的 no-go 定理，也是几何 Satake 中卷积直和分解的来源。

## 定义

设 $f:X\to Y$ 是代数簇间的紧合映射。反常分解定理（定理 8.3）断言存在 quasi-isomorphism $Rf_*IC_X\cong\bigoplus_{i\ge0}{}^p\mathcal H^i(Rf_*IC_X)[-i]$，且 ${}^p\mathcal H^i(Rf_*IC_X)=\bigoplus_\beta IC_{S_\beta}(L_\beta)$，其中 $Y=\coprod_\beta S_\beta$ 是闭、光滑、不可约分层，$L_\beta$ 是 $S_\beta$ 上的局部系统。光滑情形（定理 8.1，Deligne）是它的原型。

**记号**：${}^p\mathcal H^i$ 为反常上同调（反常 t-结构下的 $H^i$）；$IC_X:=IC(X,\mathbb Q_X[\dim X])$；$A_{\mathrm{rel}}$ 为相关层的集合（定义 8.11）。

## 要点（为什么需要它）

1. 光滑情形（定理 8.1）：$Rf_*\mathbb Q_X\simeq\bigoplus_iR^if_*\mathbb Q_X[-i]$，即直像复形是形式型的；Deligne 的证明是 Leray–Serre 谱序列在 $E_2$ 退化——这是代数几何特有的现象。
2. 拓扑反例界定适用范围（例 8.2）：Hopf 纤维化 $S^3\to S^2$ 的 $R\pi_*\mathbb Q_{S^3}$ 在局部系统导出范畴中不分裂，因为 $\mathrm{Ext}^1(\mathbb Q[-1],\mathbb Q)\cong H^2(S^2;\mathbb Q)\ne0$；定理必须靠代数几何（Hodge 理论）而非一般拓扑。
3. 非光滑情形（定理 8.3）：只要求 $f$ 紧合，把常值层换成 $IC_X$、普通上同调换成反常上同调 ${}^p\mathcal H^i$；每一项再按 $Y$ 的分层写成 $IC_{S_\beta}(L_\beta)$。
4. 半小情形（定义 8.6、8.11）：只剩「相关层」（$\dim S_\alpha+2k_\alpha=\dim X$），$Rf_*\mathbb Q_X[\dim X]\cong\bigoplus_{\alpha\in A_{\mathrm{rel}}}IC_{S_\alpha}(L_\alpha)$，且 $\mathrm{End}_{\mathrm{Perv}(Y)}(Rf_*\mathbb Q_X[\dim X])$ 半单（Schur + Wedderburn 的类比）。
5. 两处关键使用：几何 Satake 里用它把 $IC_\mu$ 写成卷积的直和项、并让 $H^*(A_1\star A_2)\cong H^*(A_1)\otimes H^*(A_2)$ 成立；Springer 消解里用它把 $\pi_*\mathbb Q$ 分解成 $IC$ 的直和。

## 核心公式

$$
Rf_*\mathbb Q_X\ \simeq\ \bigoplus_{i\ge0}R^if_*\mathbb Q_X[-i]\qquad(f\ \text{光滑射影})Rf_*IC_X\ \cong\ \bigoplus_{i\ge0}{}^p\mathcal H^i(Rf_*IC_X)[-i],\qquad {}^p\mathcal H^i(Rf_*IC_X)=\bigoplus_\beta IC_{S_\beta}(L_\beta)Rf_*\mathbb Q_X[\dim X]\ \cong\ \bigoplus_{\alpha\in A_{\mathrm{rel}}}IC_{S_\alpha}(L_\alpha)\qquad(f\ \text{半小},\ X\ \text{光滑})
$$

$$
Rf_*IC_X\ \cong\ \bigoplus_{i\ge0}{}^p\mathcal H^i(Rf_*IC_X)[-i],\qquad {}^p\mathcal H^i(Rf_*IC_X)=\bigoplus_\beta IC_{S_\beta}(L_\beta)
$$

$$
Rf_*\mathbb Q_X[\dim X]\ \cong\ \bigoplus_{\alpha\in A_{\mathrm{rel}}}IC_{S_\alpha}(L_\alpha)\qquad(f\ \text{半小},\ X\ \text{光滑})
$$

## 定理与证明（或缺口）

### Deligne 分解定理（定理 8.1）

$f:X\to Y$ 是光滑射影流形间的光滑映射时，存在 quasi-isomorphism $Rf_*\mathbb Q_X\simeq\bigoplus_{i\ge0}R^if_*\mathbb Q_X[-i]$。

> 证明状态：**cited**。原文只给证明梗概：Leray–Serre 谱序列 $E_2^{p,q}=H^p(Y;R^qf_*\mathbb Q_X)$ 退化，再对 $\pi_1(Y)$ 的单值作用取不变量；完整证明属 Deligne。

出处：`A p.23`

### 反常分解定理（定理 8.3）

$f:X\to Y$ 紧合时 $Rf_*IC_X\cong\bigoplus_{i\ge0}{}^p\mathcal H^i(Rf_*IC_X)[-i]$，且每个 ${}^p\mathcal H^i(Rf_*IC_X)$ 是相交复形 $IC_{S_\beta}(L_\beta)$ 的直和。

> 证明状态：**cited**。原文只陈述（这是全书最深的定理之一，历史证明先经特征 $p$）；本卡只记录其形式与用法。

出处：`A p.23`

## 常见误解

- 分解是 quasi-isomorphism 而非典范同构：直和项的选取依赖证明，原文在 §10 明确说 $H^*(A_1\star A_2)\cong H^*(A_1)\otimes H^*(A_2)$ 只是「非典范同构」；不要把它当作自然同构使用。
- 假设不能放宽：光滑情形要求 $f$ 光滑射影；非光滑情形只保留「紧合」，但必须把 $\mathbb Q_X$ 换成 $IC_X$、把 $H^i$ 换成 ${}^p\mathcal H^i$；用普通上同调陈述会得到错误命题（例 8.2 即反例）。
- 定义 8.11 的 $L_\alpha$ 原文写作 TODO（讲者没记下），半小情形它应是 $S_\alpha$ 上的局部系统而非 $Y$ 上的常值层；把 $L_\alpha$ 当常值层会漏掉单值性。
- 定理 8.4 标题原文印「Harder Lefschetz theorem」，应为「硬 Lefschetz」（hard Lefschetz）；与 Harder–Narasimhan 无关。

## 相关卡

[反常层](../concepts/perverse-sheaf.md) · [半小映射](../concepts/semismall.md) · [Springer 消解与 Steinberg 簇](../concepts/springer-resolution.md) · [相交上同调与相交复形](../concepts/intersection-cohomology.md)

## 出处（印刷页）

- A p.23（A p.23）
- A p.23（A p.23）
- A p.24（A p.24）

> 说明：据底本 pp.22–24（§8 定理 8.1–8.4、例 8.2、定义 8.11）改写；定理 8.4 标题笔误按 `工程文件/reports/s07-s08-tannakian-decomposition.md` ③-4 处理。
