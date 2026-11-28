---
id: ags/concept/compatibility-geometric-satake
type: concept
track: H
---

# 与几何 Satake 的相容性

> 几何Satake等价把球面Hecke范畴$\mathrm{Sph}(G,x)$与$\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke}(G^\vee)_{\mathrm{spec}})$等同；后者作用在$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$上。猜想12.7.6断言这两个作用在几何Langlands等价下相容。

**问题**：Hecke范畴$\mathrm{Sph}(G,x)$在自守侧的作用，与谱侧$\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{Hecke})$的作用如何对应？这一相容性对奇异支撑给出什么约束？

## 定义

设$\mathrm{Sph}(G,x):=\mathrm{Dmod}(\mathrm{Gr}_{G,x})^{G(\widehat{\mathcal{O}}_x)}$是球面Hecke范畴，并令$\mathrm{Hecke}(G^\vee)_{\mathrm{spec}}:=\mathrm{pt}/G^\vee\times_{\mathfrak{g}^\vee/G^\vee}\mathrm{pt}/G^\vee$。几何Satake等价为
$$\mathrm{Sat}:\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}\bigl(\mathrm{Hecke}(G^\vee)_{\mathrm{spec}}\bigr)\simeq\mathrm{Sph}(G,x)$$
（推论12.5.5）。$\mathrm{Sph}(G,x)$经Hecke作用在$\mathrm{Dmod}(\mathrm{Bun}_G)$上，而$\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke})$作用在$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$上（命题12.7.3）。猜想12.7.6断言：在几何Langlands等价$\mathrm{Dmod}(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$下，这两个作用经$\mathrm{Sat}$对应。

*记号*：$\mathrm{Gr}_{G,x}$是$x$处的仿射Grassmannian；$\widehat{\mathcal{O}}_x$是$\mathcal{O}_{X,x}$的完备化；$\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee$是逐点幂零锥商；$\mathrm{Hecke}(G^\vee)_{\mathrm{spec}}$是谱Hecke叠；$\mathrm{Sing}(\mathrm{Hecke}(G^\vee)_{\mathrm{spec}})\simeq\mathfrak{g}^{\vee,*}/G^\vee$。

## 要点

- Satake等价的来源：定理12.3.3给出$\mathrm{Coh}(\mathrm{Hecke}(G^\vee)_{\mathrm{spec}})\simeq\mathrm{Sph}(G,x)^{\mathrm{loc.c}}$，推论12.3.4将其扩充为$\mathrm{Sat}^{\mathrm{ren}}:\mathrm{IndCoh}(\mathrm{Hecke})\simeq\mathrm{Sph}^{\mathrm{ren}}$；定理12.5.3进一步把$\Xi^{\mathrm{Sph}}:\mathrm{Sph}\hookrightarrow\mathrm{Sph}^{\mathrm{ren}}$等同于包含$\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke})\hookrightarrow\mathrm{IndCoh}(\mathrm{Hecke})$。
- 两类作用的区别：$\mathrm{Sph}(G,x)$经Hecke作用在$\mathrm{Dmod}(\mathrm{Bun}_G)$上（所有对象）；只有$\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke})$的作用才把$\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee})$送入$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$（命题12.7.3(b)），而整个$\mathrm{IndCoh}(\mathrm{Hecke})$的作用只保持一般的$\mathrm{IndCoh}_Y$。
- 先验的相容性（推论12.7.4）：$\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke})$在$\mathrm{IndCoh}(\mathrm{LocSys}_{G^\vee})$上的作用与幺半结构相容；这是不需要几何Langlands猜想的陈述。
- 猜想12.7.6的内容：$\mathrm{Sph}(G,x)$在$\mathrm{Dmod}(\mathrm{Bun}_G)$上的作用，经$\mathrm{Sat}$与几何Langlands等价，对应谱侧的作用；它是「与几何Satake相容」的精确形式（参见§12.1.2）。
- 对奇异支撑的推论：由12.8.1，$\mathrm{SingSupp}(M)\subset\mathrm{Nilp}^{\mathrm{glob}}$；由12.8.3，$\mathrm{supp}^x(M)$是$\mathrm{SingSupp}(M)$在$(\mathcal{P},\nabla,A)\mapsto A(x)$下像的Zariski闭包。因此Hecke作用若与$\mathrm{SingSupp}$相容，就必须把幂零支撑沿$\mathfrak{g}^{\vee,*}$的$G^\vee$-轨道移动。
- 完整陈述需要可分解结构：注12.7.7指出，$x$固定时得到的只是单点版本；完整版需让$x$沿$X$移动，并用可分解（factorizable）结构把各点的$\mathrm{Sph}(G,x)$粘起来。

## 关键公式

- $\mathrm{Sph}(G,x):=\mathrm{Dmod}(\mathrm{Gr}_{G,x})^{G(\widehat{\mathcal{O}}_x)}$
- $\mathrm{Sat}:\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke}(G^\vee)_{\mathrm{spec}})\simeq\mathrm{Sph}(G,x)$
- $\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke})\curvearrowright\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$
- $\mathrm{SingSupp}(M)\subset\mathrm{Nilp}^{\mathrm{glob}}$，$M\in\mathrm{Dmod}(\mathrm{Bun}_G)$

## 定理与证明

### 定理12.5.3（Satake与幂零支撑）（要点（有缺口））

在$\mathrm{Sat}^{\mathrm{ren}}$下，$\Xi^{\mathrm{Sph}}:\mathrm{Sph}\rightleftarrows\mathrm{Sph}^{\mathrm{ren}}:\Psi^{\mathrm{Sph}}$等同于$\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke})\rightleftarrows\mathrm{IndCoh}(\mathrm{Hecke})$。


> 缺口：证明用Koszul对偶(12.4)与奇异支撑的显式描述(12.7)；本卡不展开$\mathrm{Sym}(\mathfrak{g}^\vee[-2])$-模的推导。

*出处*：arXiv:1201.6343v4, Theorem 12.5.3（p.112）

### 猜想12.7.6（Hecke作用与几何Langlands的相容性）（未给）

在几何Langlands等价下，$\mathrm{Sph}(G,x)$在$\mathrm{Dmod}(\mathrm{Bun}_G)$上的作用经$\mathrm{Sat}$对应于$\mathrm{IndCoh}_{\mathrm{Nilp}(\mathfrak{g}^{\vee,*})/G^\vee}(\mathrm{Hecke})$在$\mathrm{IndCoh}_{\mathrm{Nilp}^{\mathrm{glob}}}(\mathrm{LocSys}_{G^\vee})$上的作用。


> 缺口：这是相容性猜想，依赖尚未证明的几何Langlands等价本身；底本只给出表述与若干推论（12.8.1–12.8.3）。

*出处*：arXiv:1201.6343v4, Conjecture 12.7.6（p.116）


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），12.8，p.116，`源码/sections/s12-satake.tex:L590-L594`
  > It turns out that Conjecture 12.7.6 implies certain relation between SingSupp(M) and the action of the Hecke category Sph(G, x) on M.

## 制作说明

Satake等价取§12.1.1与推论12.5.5（p.106、112）；作用取12.1.2与命题12.7.3（p.115）；猜想12.7.6与注12.7.7取p.116；支撑关系取12.8.1、12.8.3（p.116–117）。

## 关联

- `ags/concept/locsys-stack`
- `ags/concept/global-nilpotent-cone`
- `ags/concept/categorical-langlands-conjecture`
- `ags/concept/tempered-d-modules`
- `ags/deriv/satake-compatibility-check`
