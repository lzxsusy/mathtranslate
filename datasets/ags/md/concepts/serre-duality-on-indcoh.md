---
id: ags/concept/serre-duality-on-indcoh
type: concept
track: C
---

# 带支撑范畴上的 Serre 对偶$\mathbb{D}^{\mathrm{Serre}}_Z$

> 凝聚层范畴上的 Serre 对偶是反合$\mathbb{D}^{\mathrm{Serre}}_Z$；§4.7 证明它保持带支撑子范畴$\mathrm{Coh}_Y(Z)$、不改变奇异支撑，并由此得到$\mathrm{IndCoh}_Y(Z)$与其对偶范畴的等价。这条对偶性后来在§7 里成为$(f^!)^{\veeee}\simeq f^{\mathrm{IndCoh}}_*$的来源。

**问题**：Serre 对偶为什么能在带支撑的层次上「什么都不改变」？它究竟作用在$\mathrm{Coh}$上还是$\mathrm{IndCoh}$上？

## 定义

Serre 对偶是凝聚层范畴上的反合$\mathbb{D}^{\mathrm{Serre}}_Z:\mathrm{Coh}(Z)^{\mathrm{op}}\to\mathrm{Coh}(Z)$。命题 4.7.2 断言它保持带支撑子范畴：$\mathbb{D}^{\mathrm{Serre}}_Z(\mathrm{Coh}_Y(Z))=\mathrm{Coh}_Y(Z)$；推论 4.7.3 断言奇异支撑不变；4.7.4 断言它给出$\bigl(\mathrm{IndCoh}_Y(Z)\bigr)^{\vee}\simeq\mathrm{IndCoh}_Y(Z)$。引理 4.7.5 进一步把这一对偶性写成$\Xi$与$\Psi$之间的互换。

*记号*：$\mathbb{D}^{\mathrm{Serre}}_Z$（Serre 对偶反合）、$\mathrm{Coh}_Y(Z)=\mathrm{Coh}(Z)\cap\mathrm{IndCoh}_Y(Z)$、$(-)^{\vee}$（DG 范畴的对偶）。

## 要点

- Serre 对偶原本是$\mathrm{Coh}(Z)$上的反合，而不是$\mathrm{IndCoh}(Z)$上的；它先作用在凝聚层上，再经$\mathrm{IndCoh}$与$\mathrm{Coh}$的关系延伸到$\mathrm{IndCoh}_Y(Z)$的自对偶（4.7.4）。
- 命题 4.7.2 的证明走 Koszul 对偶（§5.5）：在整体完全交的表示下，Serre 反等价对应$V$上作用$-1$的自同构（引理 5.5.3 的交换图），这一步把「几何的对偶」翻译成「群作用的对偶」。
- 推论 4.7.3 说明奇异支撑在 Serre 对偶下不变——这是把「支撑」当作内蕴不变量、而不是某个函子的偶然性质的依据。
- 4.7.4 给出$\mathrm{IndCoh}_Y(Z)$在同一个小范畴意义下自对偶，这是命题 7.1.5 中$(f^!)^{\veeee}\simeq f^{\mathrm{IndCoh}}_*$的来源。
- 注 4.7.6：当$Y=\{0\}$时，这个自对偶与「朴素」自对偶（把$\mathrm{IndCoh}_{\{0\}}\simeq\mathrm{QCoh}$的对偶搬过来）相差一个$\otimes\omega_Z$——差别是一根线丛，而不是函子本身。

## 关键公式

- $$\mathbb{D}^{\mathrm{Serre}}_Z:\mathrm{Coh}(Z)^{\mathrm{op}}\xrightarrow{\sim}\mathrm{Coh}(Z).$$
- $$\mathbb{D}^{\mathrm{Serre}}_Z\bigl(\mathrm{Coh}_Y(Z)\bigr)=\mathrm{Coh}_Y(Z),\qquad\mathrm{SingSupp}\bigl(\mathbb{D}^{\mathrm{Serre}}_Z(\mathcal{F})\bigr)=\mathrm{SingSupp}(\mathcal{F}).$$
- $$\bigl(\mathrm{IndCoh}_Y(Z)\bigr)^{\vee}\simeq\mathrm{IndCoh}_Y(Z).$$
- $$\bigl(\Psi^{Y_1,Y_2}\bigr)^{\vee}\simeq\Xi^{Y_1,Y_2}.$$

## 定理与证明

### 命题 4.7.2（引用）

Serre 对偶$\mathbb{D}^{\mathrm{Serre}}_Z$把$\mathrm{Coh}_Y(Z)$送到$\mathrm{Coh}_Y(Z)$。


*出处*：命题 4.7.2，p.40（证明在§5.5，p.49）

### 推论 4.7.3（引用）

对$\mathcal{F}\in\mathrm{Coh}(Z)$有$\mathrm{SingSupp}(\mathcal{F})=\mathrm{SingSupp}(\mathbb{D}^{\mathrm{Serre}}_Z(\mathcal{F}))$。


*出处*：推论 4.7.3，p.40


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§4.7，p.40，`源码/sections/s04-indcoherent.tex:L469-L474`
  > Recall (see, e.g., [IndCoh, Sect. 9.5]) that the category Coh(Z) carries a canonical anti-involution given by Serre duality, denoted DSerre Z .

## 制作说明

据底本§4.7（p.40–41）与§5.5 的证明改写，锚点见译本 s04-indcoherent.tex:L469-L474；quote 中的「DSerre Z」按卡内记号写作$\mathbb{D}^{\mathrm{Serre}}_Z$；status=dev。

## 关联

- `ags/concept/indcoh-y-z-functoriality`
- `ags/concept/indcoh-with-support`
- `ags/concept/koszul-duality-gci`
- `ags/concept/singular-support`
