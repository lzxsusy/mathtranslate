---
id: ags/deriv/satake-compatibility-check
type: derivation
track: H
---

# 从$\mathrm{Sph}$作用到奇异支撑：Satake 相容性验证链

> 把几何Satake等价、Koszul对偶与Hecke作用串成一条验证链：$\mathrm{Sat}$把$\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke})$等同于$\mathrm{Sph}(G,x)$；该子范畴的作用无条件保持$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$；再经猜想12.7.6把这一作用与$\mathrm{Sph}(G,x)$在$\mathrm{Dmod}(\mathrm{Bun}_G)$上的Hecke作用对齐，从而解释$\mathrm{SingSupp}$与Hecke作用的相容性。

**问题**：$\mathrm{Sph}(G,x)$在自守侧的Hecke作用，如何一步步对应到谱侧$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$上的作用，并给出奇异支撑的约束？

## 目标

给出一条可逐步核对的论证链，说明Satake等价与幂零支撑条件如何共同保证Hecke作用不跑出$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}$，并指出哪一步依赖猜想12.7.6。

## 设定

- 固定$x\in X$。设$\mathrm{Hecke}(G^\vee)_{\mathrm{spec}}=\mathrm{pt}/G^\vee\times_{\mathfrak{g}^\vee/G^\vee}\mathrm{pt}/G^\vee$，$\mathrm{Sph}(G,x)=\mathrm{Dmod}(\mathrm{Gr}_{G,x})^{G(\widehat{\mathcal{O}}_x)}$。已知$\mathrm{Sing}(\mathrm{Hecke}(G^\vee)_{\mathrm{spec}})\simeq\mathfrak{g}^{\vee,*}/G^\vee$（12.5.1），且Koszul对偶$\mathrm{KD}$把奇异支撑换成$\mathrm{Sym}(\mathfrak{g}^\vee[-2])$-模的支撑（(12.7)）。

## 步骤

1. 用Satake等价识别两个幺半范畴：$\mathrm{Sat}:\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke}(G^\vee)_{\mathrm{spec}})\simeq\mathrm{Sph}(G,x)$（推论12.5.5）。  
   *为什么*：这一步把「谱侧的幂零Hecke范畴」与「自守侧的球面Hecke范畴」等同，使两个作用可以在同一个幺半范畴下比较。
2. 在该等价下，$\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke})$恰对应$\mathrm{Sph}(G,x)$中紧对象经$\Xi^{\mathrm{Sph}}$的像：定理12.5.3断言$\Xi^{\mathrm{Sph}}:\mathrm{Sph}\hookrightarrow\mathrm{Sph}^{\mathrm{ren}}$等同于$\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke})\hookrightarrow\mathrm{IndCoh}(\mathrm{Hecke})$。  
   *为什么*：这把「紧性/幂零支撑」翻译成范畴包含关系：$\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee$正是$\mathrm{Sing}(\mathrm{Hecke}_{\mathrm{spec}})$中的幂零锥，故这一步是Satake与奇异支撑理论的接口。
3. 验证谱侧作用保持幂零支撑：$\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke})$在$\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee})$上的作用把$\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee})$送入$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$（命题12.7.3(b)）。  
   *为什么*：这是整条链中唯一无条件的作用陈述：它说明「幂零Hecke」的作用不会把对象推出$\mathrm{Nilp}^{\mathrm{glob}}$，从而与猜想11.2.2的谱侧范畴匹配。
4. 把$\mathrm{Sph}(G,x)$在$\mathrm{Dmod}(\mathrm{Bun}_G)$上的Hecke作用与第3步的谱侧作用对齐：猜想12.7.6断言，在$\mathrm{Dmod}(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$下，两作用经$\mathrm{Sat}$对应。  
   *为什么*：这一步是唯一依赖几何Langlands等价本身的环节；它把无条件的谱侧作用「搬运」回自守侧，使Hecke作用获得谱侧解释。
5. 读出奇异支撑的约束：由12.8.1，$\mathrm{SingSupp}(\mathcal{M})\subset\mathrm{Nilp}^{\mathrm{glob}}$；由12.8.3，$\mathrm{supp}^{x}(\mathcal{M})$是$\mathrm{SingSupp}(\mathcal{M})$在$(\mathcal{P},\nabla,A)\mapsto A(x)$下像的Zariski闭包。结合第2–4步，Hecke作用必须把$\mathrm{SingSupp}$沿$\mathfrak{g}^{\vee,*}$的幂零方向移动。  
   *为什么*：这解释了为什么Satake相容性会给出「$\mathrm{SingSupp}$与Hecke作用的关系」（p.116）：Hecke核的支撑由$\mathrm{Nilp}(\mathfrak{g}^{\vee,*})$控制，作用后的支撑只能落在$\mathrm{Nilp}^{\mathrm{glob}}$内。

## 结果

得到一条分工明确的验证链：第1–3步（Satake等价、定理12.5.3、命题12.7.3(b)）无条件地说明幂零Hecke作用保持$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}$；第4步的猜想12.7.6把它与$\mathrm{Sph}(G,x)$在$\mathrm{Dmod}(\mathrm{Bun}_G)$上的Hecke作用对齐；第5步由此得到$\mathrm{SingSupp}\subset\mathrm{Nilp}^{\mathrm{glob}}$以及$\mathrm{supp}^{x}$与$A(x)$像的关系。因此「Satake相容」的实质是：Hecke作用的核被$\mathrm{Nilp}(\mathfrak{g}^{\vee,*})$界定，作用后的对象仍留在整体幂零锥内。

## 缺口

- 猜想12.7.6未证，故第4步只是条件性陈述；第1–3步虽无条件，但只给出谱侧作用，不能单独推出自守侧的Hecke相容性。
- 底本12.8.1只说猜想12.7.6蕴含$\mathrm{SingSupp}$与Hecke作用之间的「某种关系」，未给出$\mathrm{SingSupp}(\mathrm{Sat}(\mathcal{F})\star\mathcal{M})$的精确公式；第5步不应被读成等式。
- 定理12.5.3的证明用Koszul对偶与$\mathrm{Sym}(\mathfrak{g}^\vee[-2])$-模，本卡只引其结论，未复述(12.4)–(12.7)的计算。
- 完整陈述需要$x$沿$X$移动的可分解结构（注12.7.7）；本卡固定在单点$x$，不能替代完整版。

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），12.7，p.115，`源码/sections/s12-satake.tex:L507-L536`
  > The action of IndCohNilp(ˇg∗)/ ˇG(Hecke( ˇG)spec) sends IndCoh(LocSys ˇG) to the subcategory IndCohNilpglob(LocSys ˇG).

## 制作说明

Satake等价取§12.1.1与推论12.5.5（p.106、112）；Koszul对偶与(12.7)取12.5.1（p.112）；定理12.5.3取p.112；命题12.7.3(b)取p.115；猜想12.7.6与注12.7.7取p.116；支撑关系取12.8.1、12.8.3（p.116–117）。

## 关联

- `ags/concept/compatibility-geometric-satake`
- `ags/concept/categorical-langlands-conjecture`
- `ags/concept/locsys-stack`
- `ags/concept/global-nilpotent-cone`
- `ags/concept/tempered-d-modules`
