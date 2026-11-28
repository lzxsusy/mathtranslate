---
id: ags/concept/hochschild-cochains-dg-scheme
type: concept
track: I
---

# Hochschild 上链$\mathrm{HC}(Z)$

> 对 DG 概形$Z$，$\mathrm{HC}(Z):=\mathrm{HC}(\mathrm{QCoh}(Z))$是恒等函子自同态的$\mathbb{E}_2$-代数，与$\mathrm{IndCoh}(Z)$的版本$\mathrm{HC}^{\mathrm{IndCoh}}(Z)$典范同构；其分次上同调$\mathrm{HH}^{\bullet}(Z)$接收$\Gamma(Z,\mathcal{O}_Z^{cl})$与$\Gamma(Z,H^1(T(Z)))$的典范映射。

**问题**：为什么由$\mathrm{QCoh}(Z)$与由$\mathrm{IndCoh}(Z)$定义的 Hochschild 上链$\mathbb{E}_2$-代数会同构？$\mathrm{HH}^{\bullet}(Z)$与$\Gamma(Z,\mathcal{O}_Z)$又是什么关系？

## 定义

设$Z$为拟紧 DG 概形。置$\mathrm{HC}(Z):=\mathrm{HC}(\mathrm{QCoh}(Z))$，其中对紧生成 DG 范畴$\mathbf{C}$，$\mathrm{HC}(\mathbf{C}):=\mathrm{Maps}_{\mathrm{Funct}_{\mathrm{cont}}(\mathbf{C},\mathbf{C})}(\mathrm{Id}_{\mathbf{C}},\mathrm{Id}_{\mathbf{C}})$（E.3.1）；类似地$\mathrm{HC}^{\mathrm{IndCoh}}(Z):=\mathrm{HC}(\mathrm{IndCoh}(Z))$（F.1）。命题 F.1.5 断言存在唯一的$\mathbb{E}_2$-代数同构$\Psi_{\mathrm{HC}}:\mathrm{HC}(Z)\to\mathrm{HC}^{\mathrm{IndCoh}}(Z)$，使图(F.5)与$\Psi_Z$、$\Upsilon_Z$相容。记$\mathrm{HH}^{\bullet}(Z):=\bigoplus_nH^n(\mathrm{HC}(Z))$为$Z$的 Hochschild 上同调（分次结合代数，§4.1.1）。由推论 G.2.7 得到交换代数映射$\Gamma(Z,\mathcal{O}_Z^{cl})\to\mathrm{HH}^0(Z)$与$\Gamma(Z,\mathcal{O}_Z^{cl})$-模映射$\Gamma(Z,H^1(T(Z)))\to\mathrm{HH}^2(Z)$，合起来诱导分次代数同态$\Gamma(\mathrm{Sing}(Z),\mathcal{O}_{\mathrm{Sing}(Z)})\to\mathrm{HH}^{\mathrm{even}}(Z)$（(4.2)，§4.1.2）。

*记号*：$\Psi_Z:\mathrm{IndCoh}(Z)\to\mathrm{QCoh}(Z)$是$\mathrm{Coh}(Z)\hookrightarrow\mathrm{QCoh}(Z)$的 ind-延拓，$\Upsilon_Z$为其对偶，$\Upsilon_Z(\mathcal{F})=\mathcal{F}\otimes\omega_Z$；$\mathcal{A}_{\mathcal{G}}:=\mathrm{Maps}_{\mathrm{QCoh}(\mathcal{G})}(\mathrm{unit}_*\mathcal{O}_Z,\mathrm{unit}_*\mathcal{O}_Z)$。

## 要点

- 命题 F.1.5 的存在唯一性归约到引理 F.2.2：$\Upsilon_Z:\mathrm{QCoh}(Z)\to\mathrm{IndCoh}(Z)$在紧对象上全忠实、其对偶也全忠实，故(F.5)交换且$\Psi_{\mathrm{HC}}$是同构（§F.2）。
- 对偶性：$\mathrm{QCoh}(Z)^{\vee}\simeq\mathrm{QCoh}(Z)$（朴素对偶）给出$\mathrm{HC}(Z)\simeq\mathrm{HC}(Z)^{\mathrm{ext-op}}$（F.1.2）；Serre 对偶$\mathrm{IndCoh}(Z)^{\vee}\simeq\mathrm{IndCoh}(Z)$给出$\mathrm{HC}^{\mathrm{IndCoh}}(Z)\simeq\mathrm{HC}^{\mathrm{IndCoh}}(Z)^{\mathrm{ext-op}}$（F.1.3）。
- 群胚描述：对群胚$\mathcal{G}\rightrightarrows Z$，$\mathcal{A}_{\mathcal{G}}$是$\mathbb{E}_2$-代数，且有典范映射$\mathcal{A}_{\mathcal{G}}\to\mathrm{HC}(Z)$；取$\mathcal{G}=Z\times Z$（单位$\Delta_Z$）得$\mathcal{A}_{Z\times Z}=\mathrm{HC}(Z)$（F.4.1、F.4.6、F.4.8）。
- $\mathrm{HH}^{\mathrm{even}}(Z)$交换，并映入$\mathrm{Ho}(\mathrm{IndCoh}(Z))$的分次中心（§4.1.1）；这正是奇异支撑理论中$\Gamma(\mathrm{Sing}(Z),\mathcal{O})$-模结构的来源。
- 命题 F.4.4：比较同态$\mathcal{A}_{\mathcal{G}}\to\mathcal{A}^{\mathrm{IndCoh}}_{\mathcal{G}}$是典范同构；其证明（§F.5）化到引理 F.5.8 的同构$\Gamma(Z,\mathcal{F})\to\mathrm{Maps}_{\mathrm{IndCoh}(Z)}(\omega_Z,\mathcal{F}\otimes\omega_Z)$。

## 关键公式

- $\mathrm{HC}(Z):=\mathrm{HC}(\mathrm{QCoh}(Z)),\qquad \mathrm{HC}^{\mathrm{IndCoh}}(Z):=\mathrm{HC}(\mathrm{IndCoh}(Z))$
- $\Psi_{\mathrm{HC}}:\mathrm{HC}(Z)\xrightarrow{\sim}\mathrm{HC}^{\mathrm{IndCoh}}(Z)$
- $\mathrm{HH}^{\bullet}(Z):=\bigoplus_nH^n(\mathrm{HC}(Z))$
- $\Gamma(\mathrm{Sing}(Z),\mathcal{O}_{\mathrm{Sing}(Z)})=\Gamma(Z,\mathrm{Sym}_{\mathcal{O}_Z^{cl}}(H^1(T(Z))))\to\mathrm{HH}^{\mathrm{even}}(Z)$

## 定理与证明

### 命题 F.1.5（$\mathrm{HC}(Z)\simeq\mathrm{HC}^{\mathrm{IndCoh}}(Z)$）（引用）

存在唯一的$\mathbb{E}_2$-代数同构$\Psi_{\mathrm{HC}}:\mathrm{HC}(Z)\to\mathrm{HC}^{\mathrm{IndCoh}}(Z)$，它与$\Psi_Z$、$\Upsilon_Z$相容，即图(F.5)交换。


*出处*：F.1.5，p.140


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），App. F.1，p.139-140-141，`源码/sections/sF-hochschild.tex:L9-L30`
  > HC(Z) := HC(QCoh(Z)). The main result of this subsection is that we can equivalently realize HC(Z) as the E2-algebra of Hochschild cochains of the category IndCoh(Z).
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§4.1，p.33-34，`源码/sections/s04-indcoherent.tex:L14-L38`
  > we can regard T (Z)[−1] as a Lie algebra in QCoh(Z), see Corollary G.2.7

## 制作说明

以底本 §4.1（p.33–34）与 App. F.1（p.139–141）为准；F.1.5 的证明归约到 §F.2，本卡只陈述结论。

## 关联

- `ags/concept/e2-algebra`
- `ags/concept/singular-support`
- `ags/concept/indcoh-with-support`
