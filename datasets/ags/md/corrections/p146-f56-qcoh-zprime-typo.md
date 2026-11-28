---
id: ags/correction/p146-f56-qcoh-zprime-typo
type: correction
track: I
---

# p.146 §F.5.6：$\mathrm{QCoh}(Z')^{\mathrm{bdd.Tor}/Z}\subset\mathrm{QCoh}(Z)$应为$\subset\mathrm{QCoh}(Z')$

> 底本 F.5.6 在定义子范畴$\mathrm{QCoh}(Z')^{\mathrm{bdd.Tor}/Z}$时把右端印成$\mathrm{QCoh}(Z)$；下一行「由那些$\mathcal{F}'\in\mathrm{QCoh}(Z')$组成」与 p.147 的同一记号都表明右端应为$\mathrm{QCoh}(Z')$。

**问题**：$\mathrm{QCoh}(Z')^{\mathrm{bdd.Tor}/Z}$究竟是$\mathrm{QCoh}(Z)$还是$\mathrm{QCoh}(Z')$的子范畴？底本 p.146 的印刷是否有误？

## 位置

§F.5.6，p.146 第 34 行（子范畴$\mathrm{QCoh}(Z')^{\mathrm{bdd.Tor}/Z}$的定义式）

## 原文

`$\mathrm{QCoh}(Z')^{\mathrm{bdd.Tor}/Z}\subset\mathrm{QCoh}(Z),$`

## 更正

`$\mathrm{QCoh}(Z')^{\mathrm{bdd.Tor}/Z}\subset\mathrm{QCoh}(Z'),$`

## 理由

三重证据。(i) 紧随其后的同位语写「consisting of objects $\mathcal{F}'\in\mathrm{QCoh}(Z')$, for which the functor $\mathcal{F}\mapsto\mathcal{F}'\otimes f^*(\mathcal{F})$, $\mathrm{QCoh}(Z)\to\mathrm{QCoh}(Z')$ is of bounded cohomological amplitude on the left」：既然这是由$\mathcal{F}'\in\mathrm{QCoh}(Z')$组成的子范畴，其所在范畴只能是$\mathrm{QCoh}(Z')$。(ii) 若右端真是$\mathrm{QCoh}(Z)$，则定义中的$\mathcal{F}'\in\mathrm{QCoh}(Z)$与同位语矛盾，且$\mathcal{F}'\otimes f^*(\mathcal{F})$无定义，子范畴定义自相矛盾。(iii) p.147 的证明在引用同一记号时写作$\mathrm{QCoh}(Z')^{\mathrm{bdd.Tor}/Z}$（「The assumption that F′ ∈QCoh(Z′)bdd.Tor /Z implies that...」），且 F.5.6 后文$\Phi:\mathrm{QCoh}(Z')^{\mathrm{bdd.Tor}/Z}\to\mathrm{IndCoh}(Z')$的定义域也要求这一点。

## 备注

译文 sF-hochschild.tex:L404–L412 已径改为$\mathrm{QCoh}(Z')$，并在 L412 加译注（\yizhuw）。本笔误只影响 F.5.6 的记号；命题 F.5.7 与 F.4.4 的陈述与证明不受影响。

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§F.5.6，p.146，`源码/sections/sF-hochschild.tex:L404-L412`
  > QCoh(Z′)bdd.Tor /Z ⊂QCoh(Z), consisting of objects F′ ∈QCoh(Z′), for which the functor

## 制作说明

原文据 AG_work/pages/p146.txt 第 32–39 行逐字核对，并与 p147 第 9 行的同记号用法对照；译文与译注位置据 sF-hochschild.tex 复核。

## 关联

- `ags/concept/hochschild-cochains-dg-scheme`
