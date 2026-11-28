---
id: ags/concept/koszul-duality-gci
type: concept
track: D
---

# 整体完全交上的 Koszul 对偶$\mathrm{KD}_{\mathrm{pt}/\mathcal{V}}$

> 设$\mathrm{pt}\in\mathcal{V}$是光滑仿射概形上的标记点，群 DG 概形$\mathcal{G}_{\mathrm{pt}/\mathcal{V}}=\mathrm{pt}\times_{\mathcal{V}}\mathrm{pt}$的群胚代数记作$\mathrm{HC}(\mathrm{pt}/\mathcal{V})$。§5.1 证明$\mathrm{IndCoh}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})$与$\mathrm{HC}(\mathrm{pt}/\mathcal{V})^{\mathrm{op}}\text{-}\mathrm{mod}$幺半等价，其逆$\mathrm{KD}_{\mathrm{pt}/\mathcal{V}}$就是 Koszul 对偶函子；忘记$\mathbb{E}_2$-结构后它给出$\mathrm{IndCoh}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})\simeq\mathrm{Sym}(V[-2])\text{-}\mathrm{mod}$。

**问题**：为什么一个「点上的整体完全交」能把$\mathrm{IndCoh}$变成交换代数上的模范畴，而这一步又为什么只在一半的程度上成立（幺半 vs 非幺半）？

## 定义

设$\mathcal{V}$是光滑仿射概形，$\mathrm{pt}\in\mathcal{V}$是标记点，$V:=T_{\mathrm{pt}}(\mathcal{V})$。群 DG 概形$\mathcal{G}_{\mathrm{pt}/\mathcal{V}}:=\mathrm{pt}\times_{\mathcal{V}}\mathrm{pt}$的群胚代数记作$\mathrm{HC}(\mathrm{pt}/\mathcal{V}):=\mathcal{A}_{\mathcal{G}_{\mathrm{pt}/\mathcal{V}}}$。$(\Delta_{\mathrm{pt}})^{\mathrm{IndCoh}}_*(k)$是$\mathrm{IndCoh}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})$的紧生成元（5.1.5），于是有幺半等价$\mathrm{HC}(\mathrm{pt}/\mathcal{V})^{\mathrm{op}}\text{-}\mathrm{mod}\to\mathrm{IndCoh}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})$；其逆记作$\mathrm{KD}_{\mathrm{pt}/\mathcal{V}}$，显式地由$\mathrm{KD}_{\mathrm{pt}/\mathcal{V}}=\mathrm{Maps}_{\mathrm{IndCoh}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})}\bigl((\Delta_{\mathrm{pt}})^{\mathrm{IndCoh}}_*(k),-\bigr)$给出（5.3）。

*记号*：$\mathcal{G}_{\mathrm{pt}/\mathcal{V}}$、$\mathrm{HC}(\mathrm{pt}/\mathcal{V})$、$\mathrm{KD}_{\mathrm{pt}/\mathcal{V}}$、$V=T_{\mathrm{pt}}(\mathcal{V})$、$V^*=\mathrm{Spec}(\mathrm{Sym}(V))$、$\mathrm{HH}^{\bullet}(\mathrm{pt}/\mathcal{V})$。

## 要点

- 底层结构：$\mathrm{HC}(\mathrm{pt}/\mathcal{V})$的底结合 DG 代数典范同构于$\mathrm{Sym}(V[-2])$（引理 5.1.4），而$\mathrm{HH}^{\bullet}(\mathrm{pt}/\mathcal{V})\simeq\mathrm{Sym}(V)$，故$\mathrm{Spec}(\mathrm{HH}^{\bullet})\simeq V^*$；这就是「$V$放在次数 2」的来源。
- 幺半与非幺半：(5.2) 是幺半等价，但把它与$\mathrm{Sym}(V[-2])\text{-}\mathrm{mod}$等同只在忘记$\mathbb{E}_2$-结构之后成立（推论 5.1.10、注 5.1.11）；要保幺半结构必须用$\mathrm{HC}(\mathrm{pt}/\mathcal{V})^{\mathrm{op}}$，或在平行化后取提升（推论 5.4.3）。
- 支撑：$\mathrm{Sing}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})\simeq V^*$（注 5.1.8），而$\mathcal{F}$的支撑等于分次$\mathrm{Sym}(V[-2])$-模$\mathrm{Hom}^{\bullet}\bigl((\Delta_{\mathrm{pt}})^{\mathrm{IndCoh}}_*(k),\mathcal{F}\bigr)$的支撑，也就是$H^{\bullet}(\mathrm{KD}(\mathcal{F}))$的支撑（引理 5.1.7）。
- 紧生成元是全部技术前提：$\mathrm{pt}$上的群胚是群 DG 概形，$(\Delta_{\mathrm{pt}})^{\mathrm{IndCoh}}_*(k)$因而紧（推论 G.4.6 的特例），(5.2) 与(5.3) 才成立。
- 这一「点上的 Koszul 对偶」是§9 相对版本$\mathrm{KD}_{\mathcal{X}/\mathcal{V}}$的模板：把$\mathrm{pt}$换成光滑叠$\mathcal{X}$、把$V$换成$\mathcal{V}$在$\mathcal{X}$上的相对切空间，全部论证逐字搬运（9.1.4、推论 9.1.7）。

## 关键公式

- $$\mathcal{G}_{\mathrm{pt}/\mathcal{V}}:=\mathrm{pt}\times_{\mathcal{V}}\mathrm{pt},\qquad\mathrm{HC}(\mathrm{pt}/\mathcal{V}):=\mathcal{A}_{\mathcal{G}_{\mathrm{pt}/\mathcal{V}}}.$$
- $$\mathrm{HC}(\mathrm{pt}/\mathcal{V})^{\mathrm{op}}\text{-}\mathrm{mod}\;\simeq\;\mathrm{IndCoh}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}}).$$
- $$\mathrm{KD}_{\mathrm{pt}/\mathcal{V}}=\mathrm{Maps}_{\mathrm{IndCoh}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})}\bigl((\Delta_{\mathrm{pt}})^{\mathrm{IndCoh}}_*(k),-\bigr).$$
- $$\mathrm{IndCoh}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})\simeq\mathrm{Sym}(V[-2])\text{-}\mathrm{mod},\qquad\mathrm{Sing}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})\simeq V^*.$$

## 定理与证明

### 引理 5.1.4（引用）

$\mathrm{HC}^{\bullet}(\mathrm{pt}/\mathcal{V})$的底结合 DG 代数典范同构于$\mathrm{Sym}(V[-2])$（$V$在次数 2）。


*出处*：引理 5.1.4，p.41

### 推论 5.1.10（引用）

有 DG 范畴的等价$\mathrm{IndCoh}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}})\simeq\mathrm{Sym}(V[-2])\text{-}\mathrm{mod}$（非幺半，见注 5.1.11）。


*出处*：推论 5.1.10，p.42


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§5.1，p.42，`源码/sections/s05-gci-koszul.tex:L75-L86`
  > We will denote the inverse functor IndCoh(Gpt /V) →HC(pt /V)op-mod by KDpt /V, and refer to is as the Koszul duality functor.
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§5.1，p.42，`源码/sections/s05-gci-koszul.tex:L112-L114`
  > The DG scheme Gpt /V is quasi-smooth and V ∗= Sing(Gpt /V).

## 制作说明

据底本§5.1（p.41–42）与译本 s05-gci-koszul.tex:L75-L124 改写；quote 第二句的「Gpt /V」「V ∗」按卡内记号写作$\mathcal{G}_{\mathrm{pt}/\mathcal{V}}$与$V^*$；原文「refer to is as」为底本排印错误，逐字保留；status=dev。

## 关联

- `ags/concept/serre-duality-on-indcoh`
- `ags/concept/indcoh-with-support`
- `ags/deriv/global-complete-intersection-form`
- `ags/deriv/action-of-commutative-algebra`
