---
id: ags/concept/categorical-langlands-conjecture
type: concept
track: G
---

# 几何 Langlands 猜想（范畴形式）

> 几何Langlands猜想断言自守侧$\mathrm{Dmod}(\mathrm{Bun}_G)$与谱侧$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$之间存在DG范畴等价；谱侧必须用带整体幂零支撑的$\mathrm{IndCoh}$，而不能用$\mathrm{QCoh}$。

**问题**：几何Langlands猜想的精确表述是什么？两侧分别是哪个范畴，为什么谱侧是$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}$而不是$\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee})$？

## 定义

设$X$是连通光滑射影曲线，$G$约化。猜想11.2.2断言存在DG范畴的等价
$$\mathrm{Dmod}(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee}).$$
由于两侧都紧生成，它等价于紧对象（非余完备DG范畴）的等价
$$\mathrm{Dmod}(\mathrm{Bun}_G)^c\simeq\mathrm{Coh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$$
（猜想11.2.3）。这里$\mathrm{Dmod}(\mathrm{Bun}_G)$是$\mathrm{Bun}_G$上的D-模范畴，$\mathrm{LocSys}_{G^\vee}$是$G^\vee$-局部系统叠，$\mathrm{Nilp}^{\mathrm{glob}}\subset\mathrm{Arth}_{G^\vee}$是整体幂零锥。

*记号*：$\mathrm{Bun}_G$是$X$上$G$-丛的叠；$G^\vee$是$G$的Langlands对偶群；$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$是$\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee})$中奇异支撑含于$\mathrm{Nilp}^{\mathrm{glob}}$的满子范畴；$\mathrm{Coh}_{\mathrm{Nilp}^{\mathrm{glob}}}$是其紧对象子范畴。

## 要点

- 猜想的形式（11.2.2）：$\mathrm{Dmod}(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$；它与引言中的猜想1.1.6是同一断言，只是把谱侧范畴写成带支撑的形式。
- 紧版本（11.2.3）：两侧紧生成，故等价可同义反复地改写为$\mathrm{Dmod}(\mathrm{Bun}_G)^c\simeq\mathrm{Coh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$，这是非余完备DG范畴的等价，不可省略上标$c$。
- 温性部分：$\mathrm{Dmod}_{\mathrm{temp}}(\mathrm{Bun}_G)$定义为$\Xi_{\mathrm{LocSys}_{G^\vee}}(\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee}))$在该等价下的本质像（11.2.4），它对应谱侧由$\mathrm{QCoh}$来的部分，而不是整个$\mathrm{IndCoh}$。
- 唯一性尚未确定：要唯一确定等价还需要更多数据；本文只处理三种相容性——$G$为环面、与几何Satake的相容（§12）、与Eisenstein级数的相容（§13）（11.2.5）。
- 历史动机：朴素「best hope」把谱侧取为$\mathrm{QCoh}(\mathrm{LocSys}_G)$，它对$G$为环面成立，但对$G=\mathrm{SL}_2$、$X=\mathbb{P}^1$已失效；正确的谱侧必须换成$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}$。

## 关键公式

- $\mathrm{Dmod}(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$
- $\mathrm{Dmod}(\mathrm{Bun}_G)^c\simeq\mathrm{Coh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$
- $\mathrm{Dmod}_{\mathrm{temp}}(\mathrm{Bun}_G):=\Xi_{\mathrm{LocSys}_{G^\vee}}\bigl(\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee})\bigr)\subset\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$

## 定理与证明

### 猜想11.2.2（几何Langlands等价）（未给）

存在DG范畴的等价$\mathrm{Dmod}(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$。


> 缺口：这是猜想而非定理：底本只给出表述与若干相容性检验（环面、Satake、Eisenstein），一般情形未证。

*出处*：arXiv:1201.6343v4, Conjecture 11.2.2（p.104；亦见§1.1.6，p.5）

### 猜想11.2.3（紧对象版本）（未给）

存在非余完备DG范畴的等价$\mathrm{Dmod}(\mathrm{Bun}_G)^c\simeq\mathrm{Coh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$。


> 缺口：与猜想11.2.2同义反复地等价（两侧紧生成），故同样未证。

*出处*：arXiv:1201.6343v4, Conjecture 11.2.3（p.104）


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），11.2，p.104，`源码/sections/s11-global-nilpotent.tex:L88-L96`
  > There exists an equivalence of DG categories D-mod(BunG) ≃IndCohNilpglob(LocSys ˇG).

## 制作说明

表述取猜想11.2.2与11.2.3（p.104）；温性部分取11.2.4；唯一性与三种相容性取11.2.5；同一猜想在§1.1.6（p.5）首次出现。$\check G$已按本集规范改写为$G^\vee$。

## 关联

- `ags/concept/global-nilpotent-cone`
- `ags/concept/locsys-stack`
- `ags/concept/tempered-d-modules`
- `ags/concept/eisenstein-functor-spectral`
- `ags/concept/compatibility-geometric-satake`
- `ags/deriv/why-naive-conjecture-fails`
