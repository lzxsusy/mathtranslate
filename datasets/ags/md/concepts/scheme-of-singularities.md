---
id: ags/concept/scheme-of-singularities
type: concept
track: A
---

# 奇点概形Sing(Z)

> 奇点概形$\mathrm{Sing}(Z)$是附在拟光滑DG概形上的经典概形，度量$Z$离光滑有多远：它由$H^1(T(Z))$生成、带$\mathbb{G}_m$-作用，其$k$-点是「点加奇异余向量」。

**问题**：怎样把「$Z$在某点非光滑」这件事本身变成一个可以谈支撑的几何对象？

## 定义

对拟光滑DG概形$Z$，定义经典概形$\mathrm{Sing}(Z):={}^{cl}\bigl(\mathrm{Spec}_Z(\mathrm{Sym}_{\mathcal{O}_Z}(T(Z)[1]))\bigr)$，称为$Z$的奇点概形。由于取的是底层经典概形，它与$\mathrm{Spec}_{{}^{cl}Z}(\mathrm{Sym}_{\mathcal{O}_{{}^{cl}Z}}(H^1(T(Z))))$相同，其中$H^1(T(Z))$看作${}^{cl}Z$上的凝聚层（2.3.3）。

*记号*：前置上标${}^{cl}$表示底层经典概形；$\mathrm{Sing}(Z)$沿投影$\mathrm{Sing}(Z)\to{}^{cl}Z$带有典范$\mathbb{G}_m$-作用，对应$\mathrm{Sym}$上的自然分次；$k$-点记为$(z,\xi)$，$\xi\in H^{-1}(T^*_z(Z))$（2.3.4）。

## 要点

- 定义只用到$H^1(T(Z))$：取${}^{cl}$时$H^0(T(Z))$的贡献消失（奇度数生成元在分次交换代数中平方为零），故$\mathrm{Sing}(Z)$是经典概形而非DG概形。
- 光滑情形退化：$Z$光滑当且仅当$T(Z)$集中在0度，即$H^1=0$，即$\mathrm{Sing}(Z)={}^{cl}Z$；所以$\mathrm{Sing}(Z)\to{}^{cl}Z$的纤维度量了非光滑程度。
- 锥状：$\mathbb{G}_m$-作用沿纤维伸缩，故每个纤维是锥；这正是支撑理论只对锥状Zariski闭子集定义的原因。
- $k$-点：$(z,\xi)$，$\xi\in H^{-1}(T^*_z(Z))$（2.3.4）；由对偶这是$H^1(T_z(Z))$的对偶中的元素，即奇异余向量。
- 整体完全交：$Z=\mathrm{pt}\times_{\mathcal{V}}\mathcal{U}$时，满射$V\otimes\mathcal{O}_{{}^{cl}Z}\twoheadrightarrow H^1(T(Z))$给出$\mathbb{G}_m$-等变闭嵌入$\mathrm{Sing}(Z)\hookrightarrow{}^{cl}(V^*\times Z)$（式2.1），把$\mathrm{Sing}(Z)$实现为$V^*\times Z$中的锥。
- 函子性：拟光滑映射$f\colon Z_1\to Z_2$给出奇异余微分$\mathrm{Sing}(f)\colon\mathrm{Sing}(Z_2)_{Z_1}\to\mathrm{Sing}(Z_1)$，且$f$拟光滑当且仅当$\mathrm{Sing}(f)$是闭嵌入（引理2.4.3）。

## 关键公式

- $\mathrm{Sing}(Z):={}^{cl}\bigl(\mathrm{Spec}_Z(\mathrm{Sym}_{\mathcal{O}_Z}(T(Z)[1]))\bigr)$
- $\mathrm{Sing}(Z)\simeq\mathrm{Spec}_{{}^{cl}Z}\bigl(\mathrm{Sym}(H^1(T(Z)))\bigr)$
- $\mathrm{Sing}(Z)\hookrightarrow{}^{cl}(V^*\times Z)$（整体完全交，式2.1）
- $\mathrm{Sing}(Z_2)_{Z_1}:={}^{cl}\bigl(\mathrm{Sing}(Z_2)\times_{Z_2}Z_1\bigr)$

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），2.3，p.20，`源码/sections/s02-quasismooth.tex:L241-L251`
  > For a quasi-smooth DG scheme Z we define the classical scheme Sing(Z) which we will refer to as “the scheme of singularities of Z”
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），2.3，p.20，`源码/sections/s02-quasismooth.tex:L253-L253`
  > By definition, k-points of Sing(Z) are pairs (z, ξ), where z ∈Z(k) and ξ ∈H−1(T ∗ z (Z)).

## 制作说明

定义2.3.3、$k$-点2.3.4、整体完全交2.3.5与奇异余微分2.4.1据底本p.20–21与译本s02行重建；OCR把定义式拆成多行，公式按译本TeX复原，引文按底本OCR拼合。

## 关联

- `ags/concept/tangent-complex`
- `ags/concept/quasi-smooth-dg-scheme`
- `ags/concept/singular-support`
- `ags/concept/indcoh-with-support`
