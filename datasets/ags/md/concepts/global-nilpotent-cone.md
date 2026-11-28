---
id: ags/concept/global-nilpotent-cone
type: concept
track: G
---

# 整体幂零锥$\mathrm{Nilp}^{\mathrm{glob}}$

> 在Arthur叠$\mathrm{Arth}_{G^\vee}=\mathrm{Sing}(\mathrm{LocSys}_{G^\vee})$中，取联络$\nabla$的水平截面$A$处处幂零的三元组$(\mathcal{P},\nabla,A)$，得到Zariski闭子集$\mathrm{Nilp}^{\mathrm{glob}}$；它给出几何Langlands猜想谱侧所需的$\mathrm{IndCoh}$支撑条件。

**问题**：如何把「$A$在每点幂零」这一局部条件提升为$\mathrm{Arth}_{G^\vee}$中的整体闭子集？它与逐点幂零锥$\mathrm{Nilp}(\mathfrak{g}^{\vee,*})$是什么关系？

## 定义

设$G$约化，$\mathrm{Arth}_{G^\vee}=\mathrm{Sing}(\mathrm{LocSys}_{G^\vee})$参数化三元组$(\mathcal{P},\nabla,A)$，其中$\mathcal{P}$是$X$上的$G^\vee$-丛，$\nabla$是联络，$A$是$\mathfrak{g}^{\vee,*}_{\mathcal{P}}$的水平截面。定义Zariski闭子集
$$\mathrm{Nilp}^{\mathrm{glob}}\subset\mathrm{Arth}_{G^\vee}$$
为$A$幂零的三元组全体：对$\mathcal{P}$的每个局部平凡化，把$A$局部视为映射$S\times X\to\mathfrak{g}^{\vee,*}$时，其像落入幂零元轨迹$\mathrm{Nilp}(\mathfrak{g}^{\vee,*})\subset\mathfrak{g}^{\vee,*}$（11.1.1）。等价地（引理11.1.4），$A$幂零当且仅当对某个从而任意$x\in X$，$A|_{S\times\{x\}}$是$\mathfrak{g}^{\vee,*}_{\mathcal{P}_x}$的幂零截面。

*记号*：$\mathfrak{g}^\vee=\mathrm{Lie}(G^\vee)$，$\mathfrak{g}^{\vee,*}$是其对偶空间；$c(\mathfrak{g}^\vee)=\mathrm{Spec}(\mathrm{Sym}(\mathfrak{g}^\vee)^{G^\vee})$是特征簇，$\varpi:\mathfrak{g}^{\vee,*}\to c(\mathfrak{g}^\vee)$是Chevalley映射；$\mathrm{Arth}_{G^\vee}=\mathrm{Sing}(\mathrm{LocSys}_{G^\vee})$。

## 要点

- 局部判别（引理11.1.4）：$A$幂零当且仅当它在某一点（从而每一点）$x\in X$的取值幂零。证明用$A$水平$\Rightarrow$$\varpi(A)$沿$X$无穷小常值，再由$X$连通得$\varpi(A)$常值。
- 原像描述：由(10.16)的闭嵌入$\mathrm{Arth}_{G^\vee}\hookrightarrow\mathfrak{g}^{\vee,*}/G^\vee\times_{\mathrm{pt}/G^\vee}\mathrm{LocSys}_{G^\vee}$，$\mathrm{Nilp}^{\mathrm{glob}}$是$\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee\times_{\mathrm{pt}/G^\vee}\mathrm{LocSys}_{G^\vee}$沿该嵌入的原像（11.1.1）。
- 谱侧范畴$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$是$\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee})$的满子范畴，包含$\Xi_{\mathrm{LocSys}_{G^\vee}}(\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee}))$的本质像（11.1.5）；它是紧生成的（11.1.6，用推论9.2.7与命题10.6.6）。
- 张量积描述（11.1.6）：$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$等于$\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee})$与$\mathrm{QCoh}(\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/(G^\vee\times\mathbb{G}_m))$在$\mathrm{QCoh}(\mathfrak{g}^{\vee,*}/(G^\vee\times\mathbb{G}_m))$上的张量积；该模结构依赖点$x\in X$的选取。
- 与逐点幂零锥的关系：$\mathrm{Nilp}^{\mathrm{glob}}$不是$\mathfrak{g}^{\vee,*}$中的锥，而是$X$上整体水平截面的条件；只有把$\mathrm{Arth}_{G^\vee}$的$S$-点限制到单点$x$并固定平凡化时，它才退化为逐点锥$\mathrm{Nilp}(\mathfrak{g}^{\vee,*})$中的条件。

## 关键公式

- $\mathrm{Nilp}^{\mathrm{glob}}\subset\mathrm{Arth}_{G^\vee}$
- $\mathrm{Nilp}^{\mathrm{glob}}=\mathrm{Arth}_{G^\vee}\times_{\mathfrak{g}^{\vee,*}/G^\vee\times_{\mathrm{pt}/G^\vee}\mathrm{LocSys}_{G^\vee}}\bigl(\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee\times_{\mathrm{pt}/G^\vee}\mathrm{LocSys}_{G^\vee}\bigr)$
- $\varpi(A)\,\text{分解通过}\,\{0\}\subset c(\mathfrak{g}^\vee)$
- $\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})\simeq\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee})\otimes_{\mathrm{QCoh}(\mathfrak{g}^{\vee,*}/(G^\vee\times\mathbb{G}_m))}\mathrm{QCoh}\bigl(\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/(G^\vee\times\mathbb{G}_m)\bigr)$

## 定理与证明

### 引理11.1.4（幂零性的逐点判别）（要点（有缺口））

对$\mathrm{Arth}_{G^\vee}$的$S$-点$(\mathcal{P},\nabla,A)$，元素$A$幂零，当且仅当对某个（从而任意）$x\in X$，$A|_{S\times\{x\}}$作为$\mathfrak{g}^{\vee,*}_{\mathcal{P}_x}$的截面幂零。


> 缺口：原文证明只用一句：$A$水平$\Rightarrow$$\varpi(A)$沿$X$无穷小常值，$X$连通$\Rightarrow$常值；本卡未展开「无穷小常值截面在连通$X$上常值」的形式化细节。

*出处*：arXiv:1201.6343v4, Lemma 11.1.4（p.103）

### 命题11.1.6（紧生成与张量积）（引用）

$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$紧生成，且满足张量积描述；$\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee})$是其上的$\mathrm{QCoh}(\mathfrak{g}^{\vee,*}/(G^\vee\times\mathbb{G}_m))$-模。


> 缺口：紧生成引自推论9.2.7与命题10.6.6；张量积描述引自推论9.3.3与引理11.1.4，本卡不重证。

*出处*：arXiv:1201.6343v4, 11.1.6（p.104）


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），11.1，p.103，`源码/sections/s11-global-nilpotent.tex:L14-L22`
  > We define a Zariski-closed subset (11.1) Nilpglob ⊂Arth ˇG to correspond to triples (P, ∇, A) with nilpotent A.

## 制作说明

定义取11.1.1（p.103）；Chevalley判别取11.1.2（p.103）；逐点引理取引理11.1.4（p.103）；原像表述在p.103末；紧生成与张量积取11.1.6（p.104）。原书用带 check 的上标记号记对偶群，本卡按本集规范写作$G^\vee$。

## 关联

- `ags/concept/locsys-stack`
- `ags/concept/singular-support`
- `ags/concept/categorical-langlands-conjecture`
- `ags/concept/eisenstein-functor-spectral`
