---
id: ags/concept/hochschild-lie-algebra
type: concept
track: I
---

# Hochschild 上链与 Lie 代数

> 由群胚得到的$\mathbb{E}_2$-代数$\mathcal{A}^{\mathrm{IndCoh}}_{\mathcal{G}}$的底层结合代数与$\Gamma(Z,U_{\mathcal{O}_Z}(\mathrm{unit}^*(T(\mathcal{G}/Z))[-1]))$典范比较；取$\mathcal{G}=Z\times Z$时，$\mathrm{HC}^{\mathrm{IndCoh}}(Z)$接收$T(Z)[-1]$上 Lie 代数结构的泛包络。

**问题**：为什么平移切复形$T(Z)[-1]$上会有 Lie 代数结构？它又怎样给出$\mathrm{HC}^{\mathrm{IndCoh}}(Z)$的显式描述？

## 定义

设$i:Z\to W$是仿射 DG 概形之间的紧合态射，带有收缩$s:W\to Z$（$s\circ i\simeq\mathrm{id}_Z$），并设$T^*(Z/W)$完美，记$T(Z/W)\in\mathrm{QCoh}(Z)^{\mathrm{perf}}$为其幺半对偶。则（命题 G.2.2）：(a)$T(Z/W)$具有$\mathrm{QCoh}(Z)$中 Lie 代数的结构；(b)存在典范的 DG 结合代数同态$\Gamma(Z,U_{\mathcal{O}_Z}(T(Z/W)))\to\mathrm{Maps}_{\mathrm{IndCoh}(W)}(i^{\mathrm{IndCoh}}_*(\omega_Z),i^{\mathrm{IndCoh}}_*(\omega_Z))$，当$Z$最终余连通时它是同构。对群胚$\mathcal{G}\rightrightarrows Z$取$W=\mathcal{G}$、$i=\mathrm{unit}$，得到$\mathrm{unit}^*(T(\mathcal{G}/Z))[-1]$上的 Lie 代数结构与同态$\Gamma(Z,U_{\mathcal{O}_Z}(\mathrm{unit}^*(T(\mathcal{G}/Z))[-1]))\to\mathcal{A}^{\mathrm{IndCoh}}_{\mathcal{G}}$（推论 G.2.4）。特别地取$\mathcal{G}=Z\times Z$：$T(Z)[-1]$是$\mathrm{QCoh}(Z)$中的 Lie 代数，且$\Gamma(Z,U_{\mathcal{O}_Z}(T(Z)[-1]))$典范映射到$\mathrm{HC}^{\mathrm{IndCoh}}(Z)$的底层结合 DG 代数（推论 G.2.7）。

*记号*：$U_{\mathcal{O}_Z}(\mathfrak{g})$表示对称幺半范畴$\mathrm{QCoh}(Z)$中 Lie 代数$\mathfrak{g}$的泛包络代数；$U(-)$表示$\mathrm{IndCoh}(Z)$（以$!\otimes$为幺半结构）中的泛包络；$\Upsilon_Z=-\otimes\omega_Z$。

## 要点

- 命题 G.1.2：对$Z$上的群 DG 概形$\mathcal{G}$，$\mathrm{unit}^*(T^*(\mathcal{G}/Z))\in\mathrm{QCoh}(Z)$具有 Lie 余代数结构；Serre 对偶给出$\mathrm{IndCoh}(Z)$中的 Lie 代数$T^{\mathrm{IndCoh}}(\mathcal{G}/Z)$（G.1.3）；G.1.2 与 G.1.5 在本小节不加证明地引自 [GR, 第 IV.3 部分, 第 3 节]。
- 命题 G.1.5：$p^{\mathrm{IndCoh}}_*(\omega^{\wedge}_{\mathcal{G}})\simeq U(T^{\mathrm{IndCoh}}(\mathcal{G}/Z))$，是$\mathrm{IndCoh}(Z)$中结合代数的同构（引自 [GR, Part IV.3, Sect. 3]）。
- 命题 G.2.2 用紧合基变换把单子$i^!\circ i^{\mathrm{IndCoh}}_*$等同于$(p_2)^{\mathrm{IndCoh}}_*\circ p_1^!$，再用 G.1.5 与$\Upsilon_Z$把两边接起来；$Z$最终余连通时$\Upsilon_Z$全忠实，比较同态成为同构。
- $T(Z)[-1]$上的 Lie 代数结构依赖收缩的选取：对一般的$\mathcal{G}\rightrightarrows Z$，取$p_1$或$p_2$作收缩给出不同的结构，一般没有在底层对象上为恒等的同构（注 G.2.5）。
- 群概形情形该结构「典范平凡」（命题 G.4.2）：此时$\Omega(L)$作为 Lie 代数交换且同构于$L[-1]$，但该同构不尊重 Lie 代数范畴中群对象的结构（G.4.3、G.4.4）。

## 关键公式

- $\Gamma(Z,U_{\mathcal{O}_Z}(T(Z/W)))\to\mathrm{Maps}_{\mathrm{IndCoh}(W)}(i^{\mathrm{IndCoh}}_*(\omega_Z),i^{\mathrm{IndCoh}}_*(\omega_Z))$
- $\mathrm{unit}^*(T(\mathcal{G}/Z))[-1]\simeq T(Z/\mathcal{G})$
- $\Gamma(Z,U_{\mathcal{O}_Z}(T(Z)[-1]))\to\mathrm{HC}^{\mathrm{IndCoh}}(Z)$
- $p^{\mathrm{IndCoh}}_*(\omega^{\wedge}_{\mathcal{G}})\simeq U(T^{\mathrm{IndCoh}}(\mathcal{G}/Z))$

## 定理与证明

### 命题 G.2.2（$T(Z/W)$上的 Lie 结构与 Hall 代数比较）（要点（有缺口））

设$i:Z\to W$紧合、带收缩$s$，且$T^*(Z/W)$完美。则(a)$T(Z/W)$具有$\mathrm{QCoh}(Z)$中 Lie 代数的结构；(b)有典范同态$\Gamma(Z,U_{\mathcal{O}_Z}(T(Z/W)))\to\mathrm{Maps}_{\mathrm{IndCoh}(W)}(i^{\mathrm{IndCoh}}_*(\omega_Z),i^{\mathrm{IndCoh}}_*(\omega_Z))$，当$Z$最终余连通时它是同构。


> 缺口：证明见 G.2.9：核心是紧合基变换(G.2)–(G.4)，末步用$\Upsilon_Z$在$Z$最终余连通时全忠实；本卡不复述基变换的逐项验证。

*出处*：G.2.2，p.149


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），App. G，p.147-148-149-150，`源码/sections/sG-hochschild-lie.tex:L74-L103`
  > In this appendix we connect E2-algebras arising from groupoids as in Sect. F to Lie algebras in the symmetric monoidal category IndCoh.

## 制作说明

按底本 App. G（p.147–150）重建；G.1.2 与 G.1.5 转引自 [GR, 第 IV.3 部分, 第 3 节]，本卡照录其结论并注明未证。

## 关联

- `ags/concept/hochschild-cochains-dg-scheme`
- `ags/concept/e2-algebra`
- `ags/concept/singular-support`
