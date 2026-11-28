---
id: ags/deriv/action-of-commutative-algebra
type: derivation
track: D
---

# 推导：用交换代数作用判定并构造$\mathrm{IndCoh}_Y(Z)$的对象

> 群 DG 概形$\mathcal{G}_{\mathrm{pt}/\mathcal{V}}$作用在$Z$上，作用映射$\mathrm{act}$紧合，于是$(\mathbf{F},\mathbf{G})=(\mathrm{act}^{\mathrm{IndCoh}}_*,\mathrm{act}^!)$是一对伴随且$\mathbf{G}$保守；由此把「$\mathcal{F}\in\mathrm{IndCoh}_Y(Z)$」化归为「$\mathbf{G}(\mathcal{F})$落在$A=\mathrm{Sym}(V)\otimes\Gamma(\mathcal{U},\mathcal{O}_{\mathcal{U}})$的支撑子范畴内」（推论 5.6.7），并用$\mathbf{F}$的像生成$\mathrm{IndCoh}_Y(Z)$。

**问题**：怎样用一个交换代数$A=\mathrm{Sym}(V)\otimes\Gamma(\mathcal{U},\mathcal{O}_{\mathcal{U}})$上的模支撑，来判定并构造$\mathrm{IndCoh}_Y(Z)$中的对象？这个判据的适用范围到哪里为止？

## 目标

证明：在整体完全交$Z=\mathrm{pt}\times_{\mathcal{V}}\mathcal{U}$的情形，作用映射$\mathrm{act}:\mathcal{G}_{\mathrm{pt}/\mathcal{V}}\times Z\to Z$诱导的伴随对$(\mathbf{F},\mathbf{G})$给出等价$\mathcal{F}\in\mathrm{IndCoh}_Y(Z)\iff\mathbf{G}(\mathcal{F})\in(\mathrm{IndCoh}(\mathcal{G})\otimes\mathrm{IndCoh}(Z))_Y$，且$\mathbf{F}$在$Y$上的像生成$\mathrm{IndCoh}_Y(Z)$。

## 设定

- $Z$拟光滑、表为(5.6)：$Z=\mathrm{pt}\times_{\mathcal{V}}\mathcal{U}$，$\mathcal{U},\mathcal{V}$光滑仿射，$V=T_{\mathrm{pt}}(\mathcal{V})$。群 DG 概形$\mathcal{G}_{\mathrm{pt}/\mathcal{V}}=\mathrm{pt}\times_{\mathcal{V}}\mathrm{pt}$典范作用在$Z$上并保持$Z\to\mathcal{U}$（5.7），作用映射记$\mathrm{act}=\mathrm{act}_{\mathcal{G}_{\mathrm{pt}/\mathcal{V}},Z}:\mathcal{G}_{\mathrm{pt}/\mathcal{V}}\times Z\to Z$，它紧合。记$\mathbf{F}:=\mathrm{act}^{\mathrm{IndCoh}}_*$，$\mathbf{G}:=\mathrm{act}^!$，并等同$\mathrm{IndCoh}(\mathcal{G}\times Z)\simeq\mathrm{IndCoh}(\mathcal{G})\otimes\mathrm{IndCoh}(Z)$。取$A:=\mathrm{HC}(\mathrm{pt}/\mathcal{V})\otimes\Gamma(\mathcal{U},\mathcal{O}_{\mathcal{U}})=\mathrm{Sym}(V)\otimes\Gamma(\mathcal{U},\mathcal{O}_{\mathcal{U}})$。

## 步骤

1. act 紧合，故$(\mathbf{F},\mathbf{G})$是伴随对$\mathrm{IndCoh}(\mathcal{G}_{\mathrm{pt}/\mathcal{V}}\times Z)\rightleftarrows\mathrm{IndCoh}(Z)$。  
   *为什么*：紧合映射的$(\mathrm{act}^{\mathrm{IndCoh}}_*,\mathrm{act}^!)$自然伴随（7.1.1）；这正是(5.10)。
2. $\mathbf{G}$保守：沿单位$\mathrm{pt}\to\mathcal{G}_{\mathrm{pt}/\mathcal{V}}$的拉回给出$\mathbf{G}\circ\mathbf{F}$到$\mathrm{id}$的一个收缩（retract），因此$\mathbf{G}$保守。  
   *为什么*：5.6.1：正因为有这样一个收缩（由沿$\mathcal{G}_{\mathrm{pt}/\mathcal{V}}$的单位的拉回给出），$\mathbf{G}$才保守；保守性随后用来把$\mathbf{G}(\mathcal{F})$上的条件翻译回$\mathcal{F}$。
3. 于是$\mathbf{F}$的本质像生成$\mathrm{IndCoh}(Z)$。  
   *为什么*：保守右伴随的左伴随，其本质像生成整个范畴（5.6.1 末）。
4. 把$\mathrm{IndCoh}(\mathcal{G})\otimes\mathrm{IndCoh}(Z)$看作$\mathrm{IndCoh}(\mathcal{G})\otimes\mathrm{QCoh}(\mathcal{U})$-模，得到$\mathrm{supp}_A$与满子范畴$(\mathrm{IndCoh}(\mathcal{G})\otimes\mathrm{IndCoh}(Z))_Y$。  
   *为什么*：5.6.2 的作用经由(5.8) 的幺半同态$\mathrm{IndCoh}(\mathcal{G})\otimes\mathrm{QCoh}(\mathcal{U})\to\mathrm{IndCoh}(\mathcal{G}_{Z/\mathcal{U}})$；$A$是它的$\mathbb{E}_2$-代数层，故可定义支撑。
5. $\mathbf{G}$与作用的相容性是严格的（引理 5.6.5），故$\mathbf{F},\mathbf{G}$限制为伴随对$(\mathrm{IndCoh}(\mathcal{G})\otimes\mathrm{IndCoh}(Z))_Y\rightleftarrows\mathrm{IndCoh}_{Y\cap\mathrm{Sing}(Z)}(Z)$。  
   *为什么*：引理 5.6.5 用$\mathrm{IndCoh}(\mathcal{G})\otimes\mathrm{QCoh}(\mathcal{U})$的刚性把 lax 相容性升级为严格相容；再用 §3.3.10 的支撑函子性得到限制。
6. 由$\mathbf{G}$保守得到判据与生成性：$\mathcal{F}\in\mathrm{IndCoh}_Y(Z)\iff\mathbf{G}(\mathcal{F})\in(\mathrm{IndCoh}(\mathcal{G})\otimes\mathrm{IndCoh}(Z))_Y$，且$\mathbf{F}$的像生成$\mathrm{IndCoh}_Y(Z)$（推论 5.6.7）。  
   *为什么*：$\mathcal{F}\in\mathrm{IndCoh}_Y(Z)\iff\Psi^{Y,\mathrm{all}}_Z(\mathcal{F})\to\mathcal{F}$是同构；$\mathbf{G}$保守使这与$\mathbf{G}$作用后的同构等价，而后者由推论 5.6.6 的交换图控制。

## 结果

得到一条可操作的判据：把$Z$的对象经保守函子$\mathbf{G}=\mathrm{act}^!$送到$\mathrm{IndCoh}(\mathcal{G})\otimes\mathrm{IndCoh}(Z)$，在那里的$A=\mathrm{Sym}(V)\otimes\Gamma(\mathcal{U},\mathcal{O}_{\mathcal{U}})$支撑决定原对象是否属于$\mathrm{IndCoh}_Y(Z)$；同时$\mathbf{F}=\mathrm{act}^{\mathrm{IndCoh}}_*$在$Y$上的像给出$\mathrm{IndCoh}_Y(Z)$的一组生成元。§1.3.6 把同一判据用(1.3) 的嵌入$\mathrm{Sing}(Z)\hookrightarrow V^*\times Z$重述，并指向推论 5.6.7(a)；§9.4 把(5.10)–推论 5.6.7 整体搬到叠上（命题 9.4.2）。

## 缺口

- $\mathrm{supp}_A$只是「粗糙」支撑：$\mathrm{IndCoh}(\mathcal{G}\times Z)$自身的奇异支撑落在$V^*\times V^*\times\mathcal{U}$，而$\mathrm{supp}_A$对应的是投影$p_{13}$下的闭包（5.6.3 的警告），因此该判据只在$\mathrm{supp}_A$能区分的范围内有效。
- 引理 5.6.5 的刚性论证引自 [GL:DG] §6，卡内未复述「刚性幺半范畴上右伴随的 lax 相容性自动严格」这一步。
- E₂-代数版本的翻译(5.11) 与叠版本（§9.4 命题 9.4.2）未在卡内展开；后者需要§9.2 的(9.4) 子范畴与引理 9.2.6。

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§5.6，p.50，`源码/sections/s05-gci-koszul.tex:L563-L584`
  > The functor G is conservative because it admits a retract (given by the pullback along the unit of Gpt /V).
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§5.6，p.51，`源码/sections/s05-gci-koszul.tex:L676-L695`
  > Both claims formally follow from the conservativeness of G.

## 制作说明

据底本§5.6（p.50–52）与译本 s05-gci-koszul.tex:L557-L721 改写；quote 中的「G」「Gpt /V」按卡内记号写作$\mathbf{G}$与$\mathcal{G}_{\mathrm{pt}/\mathcal{V}}$；§1.3.6 的对应见 s01-intro.tex:L284-L310；status=dev。

## 关联

- `ags/concept/koszul-duality-gci`
- `ags/concept/pointwise-singular-support`
- `ags/deriv/global-complete-intersection-form`
- `ags/concept/singular-support-on-stacks`
