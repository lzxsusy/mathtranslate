---
id: ags/concept/eisenstein-functor-spectral
type: concept
track: H
---

# 谱侧 Eisenstein 函子$\mathrm{Eis}^{P}_{\mathrm{spec}}$

> 对抛物子群$P\subset G$，谱侧Eisenstein函子$\mathrm{Eis}^{P}_{\mathrm{spec}}=(p^{P}_{\mathrm{spec}})^{\mathrm{IndCoh}}_{*}\circ(q^{P}_{\mathrm{spec}})^{!}$把$\mathrm{IndCoh}(\mathrm{LocSys}_{M^\vee})$送到$\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee})$，并保持整体幂零支撑；它与D-模侧$\mathrm{Eis}^{P}_{!}$的交换性是猜想13.2.9。

**问题**：谱侧的Eisenstein函子如何定义？它为什么保持整体幂零支撑，又怎样用来刻画几何Langlands猜想谱侧范畴的最小性？

## 定义

固定抛物子群$P\subset G$，其Levi商为$M$；对应地有对偶抛物子群$P^\vee\subset G^\vee$，Levi商$M^\vee$。考虑交换图(13.2)：$\mathrm{LocSys}_{P^\vee}$经$p^{P}_{\mathrm{spec}}$到$\mathrm{LocSys}_{G^\vee}$，经$q^{P}_{\mathrm{spec}}$到$\mathrm{LocSys}_{M^\vee}$。定义
$$\mathrm{Eis}^{P}_{\mathrm{spec}}:=(p^{P}_{\mathrm{spec}})^{\mathrm{IndCoh}}_{*}\circ(q^{P}_{\mathrm{spec}})^{!}:\mathrm{IndCoh}(\mathrm{LocSys}_{M^\vee})\to\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee}).$$
这里$q^{P}_{\mathrm{spec}}$拟光滑、$p^{P}_{\mathrm{spec}}$是紧合概形态射（引理13.2.2），故$!$-拉回与$\mathrm{IndCoh}$-推前均有定义。

*记号*：$\mathrm{LocSys}_{P^\vee}$是$P^\vee$-局部系统叠；$p^{P}_{\mathrm{spec}}$、$q^{P}_{\mathrm{spec}}$是图(13.2)中的投影；$\mathrm{Nilp}^{G}_{\mathrm{glob}}$、$\mathrm{Nilp}^{M}_{\mathrm{glob}}$分别是$G^\vee$、$M^\vee$的整体幂零锥，$\mathrm{Nilp}^{P}_{\mathrm{glob}}$是抛物版本（13.2.4）。

## 要点

- 与D-模侧平行：$\mathrm{Eis}^{P}_{!}=(p^{P})_{!}\circ(q^{P})^{*}:\mathrm{Dmod}(\mathrm{Bun}_M)\to\mathrm{Dmod}(\mathrm{Bun}_G)$（13.1.1）；谱侧把$!$-推前换成$\mathrm{IndCoh}$-推前、$*$-拉回换成$!$-拉回，因为谱侧的自然范畴是$\mathrm{IndCoh}$而非$\mathrm{QCoh}$。
- 紧性：$\mathrm{Eis}^{P}_{\mathrm{spec}}$把$\mathrm{Coh}(\mathrm{LocSys}_{M^\vee})$送到$\mathrm{Coh}(\mathrm{LocSys}_{G^\vee})$（推论13.2.3），从而在紧对象层面也有定义。
- 保持支撑：$\mathrm{Eis}^{P}_{\mathrm{spec}}$把$\mathrm{IndCoh}_{\mathrm{Nilp}^{M}_{\mathrm{glob}}}(\mathrm{LocSys}_{M^\vee})$送入$\mathrm{IndCoh}_{\mathrm{Nilp}^{G}_{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$，并保持紧对象（命题13.2.6）。关键是引理13.2.5：$\mathrm{Nilp}^{P}_{\mathrm{glob}}$恰由$\mathfrak{m}^{*}_{P}\subset\mathfrak{p}^{*}_{P}$的幂零截面组成；反向地，$a\in\mathfrak{p}^{*}_{P}$若投影到$\mathfrak{m}^{*}_{P}$是幂零元，则$a$本身幂零（证明13.2.7）。
- 生成性：$\mathrm{IndCoh}_{(\mathrm{Nilp}^{G}_{\mathrm{glob}})_{\mathrm{LocSys}^{\mathrm{red}}}}(\mathrm{LocSys}_{G^\vee})$由所有真抛物子群的$\mathrm{Eis}^{P}_{\mathrm{spec}}$本质像生成（定理13.3.6）；连同$\mathrm{QCoh}(\mathrm{LocSys}_{G^\vee})$可生成整个$\mathrm{IndCoh}_{\mathrm{Nilp}^{G}_{\mathrm{glob}}}$（推论13.3.9、13.3.10）。
- 与自守侧的相容性（猜想13.2.9）：对每个$P$，方块$\mathrm{Eis}^{P}_{!}$与$\mathrm{Eis}^{P}_{\mathrm{spec}}$交换，至多相差一个「张量以线丛」的自等价；在13.3.11中，这一相容性迫使任何候选的$\mathrm{IndCoh}_{?}(\mathrm{LocSys}_{G^\vee})$都包含$\mathrm{IndCoh}_{\mathrm{Nilp}^{G}_{\mathrm{glob}}}$。

## 关键公式

- $\mathrm{Eis}^{P}_{\mathrm{spec}}:=(p^{P}_{\mathrm{spec}})^{\mathrm{IndCoh}}_{*}\circ(q^{P}_{\mathrm{spec}})^{!}$
- $\mathrm{Eis}^{P}_{!}=(p^{P})_{!}\circ(q^{P})^{*}$
- $\mathrm{Nilp}^{P}_{\mathrm{glob}}:=\mathrm{Sing}(q^{P}_{\mathrm{spec}})\bigl(\mathrm{Nilp}^{M}_{\mathrm{glob}}\times_{\mathrm{LocSys}_{M^\vee}}\mathrm{LocSys}_{P^\vee}\bigr)$
- $\mathrm{Eis}^{P}_{\mathrm{spec}}\bigl(\mathrm{IndCoh}_{\mathrm{Nilp}^{M}_{\mathrm{glob}}}(\mathrm{LocSys}_{M^\vee})\bigr)\subset\mathrm{IndCoh}_{\mathrm{Nilp}^{G}_{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$

## 定理与证明

### 命题13.2.6（Eisenstein函子保持幂零支撑）（要点（有缺口））

$\mathrm{Eis}^{P}_{\mathrm{spec}}$把$\mathrm{IndCoh}_{\mathrm{Nilp}^{M}_{\mathrm{glob}}}(\mathrm{LocSys}_{M^\vee})$送入$\mathrm{IndCoh}_{\mathrm{Nilp}^{G}_{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$；它把紧对象送到紧对象。


> 缺口：证明(13.2.7)用引理8.4.2、8.4.5把支撑化为$\mathrm{Sing}(q^{P}_{\mathrm{spec}})$上的条件，再用$\mathfrak{p}^{*}$中幂零元投影后仍幂零；本卡不复述§8.4的抽象函子性。

*出处*：arXiv:1201.6343v4, Proposition 13.2.6（p.121）

### 定理13.3.6（Eisenstein生成）（引用）

$\mathrm{IndCoh}_{(\mathrm{Nilp}^{G}_{\mathrm{glob}})_{\mathrm{LocSys}^{\mathrm{red}}}}(\mathrm{LocSys}_{G^\vee})$由所有真抛物子群$P$的$\mathrm{Eis}^{P}_{\mathrm{spec}}$的本质像生成。


> 缺口：底本证明用命题13.3.3、引理13.3.4与紧生成性；本卡只引结论，不展开$\mathrm{LocSys}^{\mathrm{irred}}$上的等号论证。

*出处*：arXiv:1201.6343v4, Theorem 13.3.6（p.122）


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），13.2，p.120，`源码/sections/s13-eisenstein.tex:L74-L89`
  > We define the functor EisP spec : IndCoh(LocSys ˇM) →IndCoh(LocSys ˇG), to be (pP spec)IndCoh ∗ ◦(qP spec)!.

## 制作说明

定义取13.2.1（p.120）；拟光滑/紧合性取引理13.2.2；紧性取推论13.2.3；抛物幂零锥取13.2.4–引理13.2.5（p.121）；保持支撑取命题13.2.6；生成性取定理13.3.6（p.122）；相容性猜想取13.2.9。$\check{}$记号已改写为$^\vee$。

## 关联

- `ags/concept/global-nilpotent-cone`
- `ags/concept/categorical-langlands-conjecture`
- `ags/deriv/why-naive-conjecture-fails`
- `ags/concept/locsys-stack`
