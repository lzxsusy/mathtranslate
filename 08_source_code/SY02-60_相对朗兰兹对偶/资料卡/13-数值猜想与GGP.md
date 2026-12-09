---
卡号: 13
主题: 数值猜想（ch14）与 Gan–Gross–Prasad
英文原题: The global numerical conjecture; the reductive case and the Ichino–Ikeda conjecture
底本: arXiv:2409.04677v1（474 页）
页码: p24, p293, p297–298, p308
可信度: B（猜想；Ichino–Ikeda 常数作者自注"未核"）
---

# 13 数值猜想（ch14）与 Gan–Gross–Prasad

## 一句话主旨

把整体几何猜想取 Frobenius 迹，得到**周期值 = $L$-值**的数值猜想：$P_X^{\mathrm{norm}}(f)=q^{-b_G/2}\sum_i L^{\mathrm{norm}}(0,(T_{x_i}\check X)^{\mathrm{shear}})$；$X=H\backslash G$ 时它退化为 Ichino–Ikeda / Gan–Gross–Prasad 型公式。

## 定义 / 陈述

**设定（p293）**：函数域上的 everywhere unramified 自守形式；$f=f_\phi$ 为 Langlands 参数 $\phi$ 对应的球向量，取 $f^{\mathrm{d}}=f$（tempered）。

**Conjecture（tempered 情形，§14.2，p297–298）**：
1. 若 $\check M=T^*\check X$ 极化无 twist，且 $\phi_{\mathbb F}$ 在 $\check M$ 上不动点有限，则
$$P_X^{\mathrm{norm}}(f)\overset{?}{=}q^{-b_G/2}\sum_i L^{\mathrm{norm}}\big(0,(T_{x_i}\check X)^{\mathrm{shear}}\big);$$
star 版本
$$P_X^{*\mathrm{norm}}(f)\overset{?}{=}(-1)^s q^{-b_G/2}\sum_i L^{\mathrm{norm}}\big(1,\phi^{\mathrm{d}},(T_{x_i}\check X)^{\vee\mathrm{shear}}\big).$$
2. 不假设 $\check M=T^*\check X$ 时，用 $L$-函数的平方根：
$$P_X^{\mathrm{norm}}(f)\overset{?}{=}q^{-b_G/2}\sum_i \sqrt{L^{\mathrm{norm}}\big(0,(T_{m_i}\check M)^{\mathrm{shear}}\big)}.$$

**$X=H\backslash G$（reductive 情形, p308）**：$\check G_X\subset\check G$，$S_X$ 为辛表示、$\mathrm{SL}_2$ 平凡，则
$$q^{b_G/2-b_H}\frac{\big|\int_{[H]}f_\phi\big|^2}{\int_{[G]}|f_\phi|^2}=\frac{q^{b_G/2-b_{G_X}}\,L(1/2,S_X)L(1,\check{\mathfrak g}/\check{\mathfrak g}_X)}{\#Z_\phi\,L(1,\check{\mathfrak g}_X)},$$
即 Ichino–Ikeda 公式的相对版本。

**Gan–Gross–Prasad**：$X=\mathrm{SO}_{2n}\times\mathrm{SO}_{2n+1}/\mathrm{SO}_{2n}$ 型周期，对偶侧 $\mathrm{SO}_{2n}\times\mathrm{Sp}_{2n}$、表示 $\mathrm{std}\otimes\mathrm{std}$，周期为 Rallis 内积（p24 表；p6 提及"the duality between the Gan–Gross–Prasad period …"）。

## 与本书主线的关系

- 它是整体几何猜想（[[11-整体几何猜想]]）的**数值影子**，也是作者最主要的"证据"来源：许多经典公式（Tate、Godement–Jacquet、Rankin–Selberg、Gross–Prasad、Ichino–Ikeda）都能对上（p293–321）。
- 它把第 8 章的 Plancherel 代数（$\mathrm{PL}_X$ 的迹）与第 10–11 章的层（周期层/ $L$-层）连到经典自守形式。
- 它是 Part 4 的"局部—整体"要解释的对象：为什么局部 Hecke 约束会给出这些数值公式。

## 证据（英文原文 + 中文对照）

> "Here we shall explicitly formulate, as conjectures in their own right, the numerical consequences suggested by the global conjectures, and compare them to known statements in the theory of automorphic forms."（p293）
>
> 中文：这里我们把整体猜想所提示的数值推论明确地作为独立猜想陈述，并与自守形式理论中的已知陈述比较。

> "$P_X^{*\mathrm{norm}}(f)=(-1)^s q^{-b_G/2}\sum_i L^{\mathrm{norm}}\big(1,\phi^{\mathrm{d}},(T_{x_i}\check X)^{\vee}\big)$"（p298, 式 14.8）
>
> 中文：非尖点情形的归一化 star-周期等于 $(-1)^s q^{-b_G/2}$ 乘以对偶化参数在各不动点处 $L(1)$-值的和。

> "The paper of Ichino and Ikeda [II] was particularly influential. One must check the constants, which we do not do here."（p308）
>
> 中文：Ichino–Ikeda 的文章 [II] 影响尤其大。必须核对常数，而我们在这里没有做。

## 与 GGP 的对应（p24 表）

| 项 | 内容 |
|---|---|
| 空间 | $\mathrm{SO}_{2n}\times\mathrm{SO}_{2n+1}/\mathrm{SO}_{2n}$ |
| 对偶群 | $\mathrm{SO}_{2n}\times\mathrm{Sp}_{2n}$ |
| 表示 | $\mathrm{std}\otimes\mathrm{std}$ |
| 周期 | Rallis 内积 |

## caveat（适用范围 / 未决点 / 不确定处）

- **假设强**：everywhere unramified、tempered、函数域；特征 $>2$ 等未逐条列出（p293 起）。
- **常数未核**：p308 明说 "One must check the constants, which we do not do here"；$q^{-b_G/2}$、$\#Z_\phi$、$(-1)^s$ 的符号/幂次在换归一化时会变。
- **star 版本非平凡**：$f$ 非尖点时须用 $P_X^{*\mathrm{norm}}$（p298）；两种版本的差别正是 $L(0)$ vs $L(1)$。
- **不动点假设**：情形 (i) 要求 $\phi_{\mathbb F}$ 在 $\check M$ 上不动点有限；若有无穷多不动点（如 $\check M$ 有正维数环面因子），求和发散，猜想需重述。
- **GGP 的匹配**：p24 表只给"周期 ↔ 对偶表示"的对应行，不是定理；GGP 猜想本身在本文只是被引用的已知猜想。

## 关联卡

- [[11-整体几何猜想]] — 数值版的来源
- [[12-P1算例]] — 几何版的验证
- [[09-周期三件套]] — 周期泛函的归一化
- [[14-局部整体图表]] — 为什么这些数值应由局部推出

## 延伸

- §14.2（p296 起）猜想的陈述与 star 版本。
- §14.3（p301）非 tempered 表示；§14.5（p306）tempered 例子（Whittaker、Gross–Prasad、Eisenstein、Tate）。
- §14.8（p315）star 周期与渐近；§14.9（p318）Arthur 函子性。
