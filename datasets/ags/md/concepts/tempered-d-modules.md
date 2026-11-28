---
id: ags/concept/tempered-d-modules
type: concept
track: H
---

# 温性 D-模$\mathrm{Dmod}_{\mathrm{temp}}(\mathrm{Bun}_G)$

> $\mathrm{Dmod}_{\mathrm{temp}}(\mathrm{Bun}_G)$是$\mathrm{Dmod}(\mathrm{Bun}_G)$中对应谱侧$\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee})$的那部分：它既是$\Xi(\mathrm{QCoh})$在猜想等价下的本质像，也可由逐点条件$\mathrm{supp}^{x}(\mathcal{M})=\{0\}$刻画（12.8.4），其与$x$无关是猜想12.8.5。

**问题**：如何在自守侧刻画「温性」D-模？它与谱侧的$\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee})$、以及逐点支撑$\mathrm{supp}^{x}$是什么关系？

## 定义

谱侧定义（11.2.4）：$\mathrm{Dmod}_{\mathrm{temp}}(\mathrm{Bun}_G)$是$\Xi_{\mathrm{LocSys}_{G^\vee}}(\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee}))$在几何Langlands等价下的本质像。自守侧的逐点版本（12.8.4）为
$$\mathrm{Dmod}^{x}_{\mathrm{temp}}(\mathrm{Bun}_G):=\{\mathcal{M}\in\mathrm{Dmod}(\mathrm{Bun}_G):\mathrm{supp}^{x}(\mathcal{M})=\{0\}\},$$
等价地由张量积定义
$$\mathrm{Dmod}^{x}_{\mathrm{temp}}(\mathrm{Bun}_G)=\mathrm{Dmod}(\mathrm{Bun}_G)\otimes_{\mathrm{QCoh}(\mathfrak{g}^{\vee,*}/(G^\vee\times\mathbb{G}_m))}\mathrm{QCoh}(\mathfrak{g}^{\vee,*}/(G^\vee\times\mathbb{G}_m))_{0}.$$

*记号*：$\mathrm{supp}^{x}(\mathcal{M})\subset\mathfrak{g}^{\vee,*}/(G^\vee\times\mathbb{G}_m)$是由推论12.4.6给出的$\mathrm{Dmod}(\mathrm{Bun}_G)$的$\mathrm{QCoh}(\mathfrak{g}^{\vee,*}/(G^\vee\times\mathbb{G}_m))$-模结构所确定的支撑（12.8.3）；下标$0$表示在原点$\{0\}$处的局部化。

## 要点

- 支撑$\mathrm{supp}^{x}$的来源：由推论12.4.6，$\mathrm{Dmod}(\mathrm{Bun}_G)$是$\mathrm{QCoh}(\mathfrak{g}^{\vee,*}/(G^\vee\times\mathbb{G}_m))$上张成的范畴，故每个$\mathcal{M}$有Zariski闭支撑$\mathrm{supp}^{x}(\mathcal{M})$（12.8.3）；上标$x$记它对点$x\in X$的依赖。
- $\mathrm{supp}^{x}$与奇异支撑的关系：猜想11.2.2与12.7.6蕴含$\mathrm{supp}^{x}(\mathcal{M})$是$\mathrm{SingSupp}(\mathcal{M})$在$(\mathcal{P},\nabla,A)\mapsto A(x)$下像的Zariski闭包（12.8.3，用引理3.3.12）。
- 两种定义的吻合：在猜想11.2.2下，$\mathrm{Dmod}^{x}_{\mathrm{temp}}(\mathrm{Bun}_G)$对应$\mathrm{IndCoh}_{\{0\}}(\mathrm{LocSys}_{G^\vee})=\Xi(\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee}))$的本质像，故应当等于11.2.4的$\mathrm{Dmod}_{\mathrm{temp}}(\mathrm{Bun}_G)$（12.8.4）。
- 与$x$无关是猜想12.8.5：先验地$\mathrm{Dmod}^{x}_{\mathrm{temp}}$依赖$x$；无条件下只能证明$\mathrm{Dmod}(\mathrm{Bun}_G)$作为$\mathfrak{g}^{\vee,*}/(G^\vee\times\mathbb{G}_m)$上的范畴支撑在$\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/(G^\vee\times\mathbb{G}_m)$上（12.8.8）。
- 显式紧对象判据（推论12.8.7）：对$\mathcal{M}\in\mathrm{Dmod}(\mathrm{Bun}_G)^c$，$\mathcal{M}\in\mathrm{Dmod}^{x}_{\mathrm{temp}}(\mathrm{Bun}_G)$当且仅当$\alpha_n\star\mathrm{id}_{\mathcal{M}}$对某个$n\ge0$为零，当且仅当对所有充分大的$n$为零。
- 常层不温：$k_{\mathrm{Bun}_G}$不属于$\mathrm{Dmod}^{x}_{\mathrm{temp}}(\mathrm{Bun}_G)$（推论12.8.11），因为$k_{\mathrm{Bun}_G}[-2n]\to\mathrm{Sat}^{\mathrm{naive}}(\mathrm{Sym}^n(\mathfrak{g}^{\vee,*}))\star k_{\mathrm{Bun}_G}$是直和项的包含（12.8.10）。

## 关键公式

- $\mathrm{Dmod}^{x}_{\mathrm{temp}}(\mathrm{Bun}_G):=\{\mathcal{M}\in\mathrm{Dmod}(\mathrm{Bun}_G):\mathrm{supp}^{x}(\mathcal{M})=\{0\}\}$
- $\mathrm{Dmod}^{x}_{\mathrm{temp}}(\mathrm{Bun}_G)=\mathrm{Dmod}(\mathrm{Bun}_G)\otimes_{\mathrm{QCoh}(\mathfrak{g}^{\vee,*}/(G^\vee\times\mathbb{G}_m))}\mathrm{QCoh}(\mathfrak{g}^{\vee,*}/(G^\vee\times\mathbb{G}_m))_{0}$
- $\mathrm{supp}^{x}(\mathcal{M})=\overline{\{A(x)\mid(\mathcal{P},\nabla,A)\in\mathrm{SingSupp}(\mathcal{M})\}}$
- $\mathrm{Dmod}^{x}_{\mathrm{temp}}(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\{0\}}(\mathrm{LocSys}_{G^\vee})=\Xi(\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee}))$

## 定理与证明

### 推论12.8.7（温性的紧对象判据）（要点（有缺口））

对$\mathcal{M}\in\mathrm{Dmod}(\mathrm{Bun}_G)^c$，$\mathcal{M}\in\mathrm{Dmod}^{x}_{\mathrm{temp}}(\mathrm{Bun}_G)$当且仅当$(\alpha_n\star\mathrm{id}_{\mathcal{M}}):\mathrm{Sat}^{\mathrm{naive}}(\mathrm{Sym}^n(\mathfrak{g}^{\vee,*}))\star\mathcal{M}[-2n]\to\mathcal{M}$对某个$n\ge0$为零，且等价于对所有充分大的$n$为零。


> 缺口：底本用引理3.4.4(c)与(12.12)的紧生成性；本卡不复述$\mathrm{Sat}^{\mathrm{naive}}$在紧对象上的具体计算。

*出处*：arXiv:1201.6343v4, Corollary 12.8.7（p.118）

### 推论12.8.11（常层不温）（要点（有缺口））

常层$k_{\mathrm{Bun}_G}\in\mathrm{Dmod}(\mathrm{Bun}_G)$不属于$\mathrm{Dmod}^{x}_{\mathrm{temp}}(\mathrm{Bun}_G)$。


> 缺口：证明用12.8.10的判别：$k_{\mathrm{Bun}_G}[-2n]\to\mathrm{Sat}^{\mathrm{naive}}(\mathrm{Sym}^n(\mathfrak{g}^{\vee,*}))\star k_{\mathrm{Bun}_G}\simeq H(\mathrm{Gr}_{G,x},\mathrm{Sat}^{\mathrm{naive}}(\mathrm{Sym}^n(\mathfrak{g}^{\vee,*})))\otimes k_{\mathrm{Bun}_G}$是直和项包含；直和项论证的细节未展开。

*出处*：arXiv:1201.6343v4, Corollary 12.8.11（p.119）

### 猜想12.8.5（与$x$无关）（未给）

子范畴$\mathrm{Dmod}^{x}_{\mathrm{temp}}(\mathrm{Bun}_G)\subset\mathrm{Dmod}(\mathrm{Bun}_G)$不依赖点$x\in X$的选取。


> 缺口：这是猜想：底本只证明它由猜想11.2.2与12.7.6蕴含，未独立证明。

*出处*：arXiv:1201.6343v4, Conjecture 12.8.5（p.117）


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），12.8，p.117，`源码/sections/s12-satake.tex:L631-L660`
  > In particular, consider the full subcategory D-modx temp(BunG) := {M ∈D-mod(BunG) : suppx(M) = {0}}.

## 制作说明

谱侧定义取11.2.4（p.104）；逐点定义与(12.12)取12.8.4（p.117）；$\mathrm{supp}^{x}$的解释取12.8.3（p.116–117）；紧对象判据取推论12.8.7（p.118）；常层不温取12.8.9–12.8.11（p.119）；无条件支撑结果取12.8.8（p.118）。

## 关联

- `ags/concept/categorical-langlands-conjecture`
- `ags/concept/global-nilpotent-cone`
- `ags/concept/compatibility-geometric-satake`
- `ags/deriv/why-naive-conjecture-fails`
