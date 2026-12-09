---
卡号: 08
主题: Plancherel 代数与 Plancherel 公式（含 S_X 的选取）
英文原题: The Plancherel algebra and the Plancherel formula for spherical functions
底本: arXiv:2409.04677v1（474 页）
页码: p171–173, p179–180, p189–190, p199
可信度: B（Conjecture 8.1.8 未证；有限维描述依赖 §7.2 的层论形式化，作者自注"not well-documented"）
---

# 08 Plancherel 代数与 Plancherel 公式

## 一句话主旨

把"基本对象上的 Hecke 自同态"装成一个 Hecke 范畴中的代数 $\mathrm{PL}_X$（相对 Coulomb 分支），它的 Frobenius 迹（特征）就是球函数的 Plancherel 测度 $\mu$——即 **Plancherel 代数 categorify Plancherel 测度**。

## 定义 / 陈述

**定义（§8.3，p171 与 p179）**：在 $\mathrm{Gr}_X$ 上取基本对象（$!$-扩张的常层/对偶化层的适当剪切），令
$$\mathrm{PL}_X:=\mathrm{End}_{\mathcal H_X}(\text{basic object}),$$
它是 Hecke 范畴中的代数对象，乘法为卷积 $\star$。等价地，按 $\check G$-表示展开：
$$\mathrm{PL}_X=\bigoplus_{V\in \mathrm{Irr}(\check G)} V\otimes \mathrm{PL}_X^{(V)},$$
其中 $V\mapsto T_V$ 是 Satake 函子，$\mathrm{PL}_X^{(V)}$ 是重数空间。

**与 Plancherel 测度的关系（Conjecture 8.1.8 的数值影子）**：对球向量 $e$ 与 Hecke 算子 $T_V$，
$$\langle T_V e,T_W e\rangle=\int_{\check T/W}\chi_V(t)\overline{\chi_W(t)}\,d\mu(t),$$
右边即球函数的 Plancherel 公式；左边是 $\mathrm{PL}_X$ 上的迹。于是 $\mathrm{PL}_X$ 的"特征"给出 $\mu$。

**$S_X$ 的选取**：$S_X$ 是 $\check G_X\rtimes\Gamma$ 的辛表示（Definition 4.4.3, p94 附近），由 $X$ 的球根数据决定；当 $X$ 是向量空间时 $\mathrm{PL}_X$ 恰是 BFN 的相对 Coulomb 分支代数（p172）。$S_X$ 的取法不唯一处由唯一性命题（p111）保证同构意义下唯一。

## 与本书主线的关系

- 它是局部猜想（Conjecture 7.5.1）的"可计算影子"：几何侧难以直接验证，但 Plancherel 代数可在有限维截断上算出（§8.3.4 "essential finite-dimensionality", p179）。
- 它是第 9 章"主要证据"的来源：已知的 Plancherel 公式数值计算反过来支持范畴猜想（p189）。
- 它是第 15–18 章"局部—整体"的接口：$\mathrm{PL}_X\simeq \mathcal O_{\check M}$（Conjecture 8.1.8）与周期层/L-层的模结构相容（p330）。

## 证据（英文原文 + 中文对照）

> "The key object here is what we call the Plancherel algebra (or relative Coulomb branch): $\mathrm{PL}_X=$ 'endomorphisms of the basic object inside the Hecke category'."（p171）
>
> 中文：这里的关键对象是我们所称的 Plancherel 代数（或相对 Coulomb 分支）：$\mathrm{PL}_X=$「Hecke 范畴中基本对象的自同态」。

> "We describe the Plancherel algebra as a direct sum $\mathrm{PL}_X=\bigoplus_V V\otimes \mathrm{PL}_X^{(V)}$ of multiplicity spaces for irreducible representations $V$ of $\check G$."（p179）
>
> 中文：我们把 Plancherel 代数描述为直和 $\mathrm{PL}_X=\bigoplus_V V\otimes \mathrm{PL}_X^{(V)}$，其中 $V$ 取遍 $\check G$ 的不可约表示，$\mathrm{PL}_X^{(V)}$ 为重数空间。

> "the Plancherel algebra categorifies the Plancherel measure."（p189）
>
> 中文：Plancherel 代数 categorify（范畴化）Plancherel 测度。

> "The Plancherel measure encodes the inner products of all Hecke operators applied to the basic vector, while the Plancherel algebra encodes the Hom spaces between all Hecke functors applied to the basic object."（p189）
>
> 中文：Plancherel 测度编码所有 Hecke 算子作用于基本向量的内积；Plancherel 代数则编码所有 Hecke 函子作用于基本对象之间的 Hom 空间。

## 图

![](figs/fig-plancherel.png)

图 2　Plancherel 代数按 Ǧ-表示分解 PL_X = ⊕_V V⊗PL_X^{(V)}；取 Frobenius 迹（特征）即得球函数的 Plancherel 测度 μ，故称「PL_X categorifies μ」。

## caveat（适用范围 / 未决点 / 不确定处）

- **未证**：Conjecture 8.1.8（$\mathrm{PL}_X\simeq\mathcal O_{\check M}$）未证明；第 9 章只把它与已知 Plancherel 公式对照，属"主要证据"而非证明。
- **层论前提**：有限维描述是从 §7 的层论形式化"推导"出来的，而该形式化 "is not well-documented in the literature at the current time"（p172）；作者给出退路："可以把有限维表述当作定义"。
- **$X$ 非向量空间时**：$\mathrm{PL}_X$ 只是相对版本；与 [BFN19] 的 Coulomb 分支一致仅在 $X$ 为向量空间时（p172）。
- **$S_X$ 的选取**：若 $X$ 的球根出现 type $T$（ valuations $\check v_1,\check v_2$），$S_X$ 的定义依赖额外选择；唯一性（p111）以 Conjecture 4.8.8 为前提。

## 关联卡

- [[07-剪切与几何Satake]] — Satake 函子 $V\mapsto T_V$ 的来源
- [[09-周期三件套]] — 对偶侧的对象与 $\mathrm{PL}_X$ 的作用
- [[14-局部整体图表]] — $\mathrm{PL}_X\simeq\mathcal O_{\check M}$ 如何整体化
- [[00-速览]] — 第 2 步"对偶构造"与第 4 步

## 延伸

- §8.4（p183）例子：$X=$ 向量空间、$X=T^*H\backslash G$ 等。
- §9.3（p193）已知计算：$\mu$ 的显式公式与比对。
- §8.3.6（p180）与 [BFN19] 的逐项比较（式 8.12）。
