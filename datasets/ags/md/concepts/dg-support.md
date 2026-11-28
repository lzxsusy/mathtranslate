---
id: ags/concept/dg-support
type: concept
track: B
---

# DG范畴中的支撑

> 当三角范畴来自DG范畴$\mathbf{C}$、且$E_2$-代数$\mathcal{A}$作用于$\mathbf{C}$时，支撑升级为DG子范畴$\mathbf{C}_Y$；命题3.5.5把它写成泛情形$\mathcal{A}\text{-}\mathrm{mod}$经基变换的拉回，从而使支撑可算。

**问题**：三角范畴中的支撑定义，怎样在DG层面实现，并与奇点概形$\mathrm{Sing}(Z)$接上？

## 定义

设$\mathbf{T}=\mathrm{Ho}(\mathbf{C})$，$\mathbf{C}$是DG范畴，带有$E_2$-代数$\mathcal{A}$的作用（§3.5）。令$\underline{A}:=\bigoplus_n H^{2n}(\mathcal{A})$；$E_2$-结构使$\underline{A}$交换，作用给出$\underline{A}\to$分次中心的同态（3.5.1）。对锥状Zariski闭子集$Y\subset\mathrm{Spec}(\underline{A})$，令$\mathbf{C}_Y\subset\mathbf{C}$为$\mathbf{T}_Y\subset\mathbf{T}$在$\mathbf{C}$中的原像，即满DG子范畴（3.5.2）。命题3.5.5断言：若$Y$的补集拟紧，则对任何带$\mathcal{A}$作用的DG范畴$\mathbf{C}$有$\mathbf{C}_Y=\mathcal{A}\text{-}\mathrm{mod}_Y\otimes_{\mathcal{A}\text{-}\mathrm{mod}}\mathbf{C}$（作为$\mathbf{C}$的满子范畴）。

*记号*：$\mathcal{A}$是$E_2$-代数（DG层面），$\underline{A}=\bigoplus_nH^{2n}(\mathcal{A})$是其上同调环（经典交换分次代数）；$\mathrm{Spec}(\underline{A})$是支撑的底空间。

## 要点

- 为什么必须$E_2$：只有$E_2$-结构才使$\underline{A}=\bigoplus_nH^{2n}(\mathcal{A})$交换，并把作用整理成分次中心同态$\underline{A}\to\bigoplus_n\operatorname{Hom}_{\mathbf{T}}(\mathbf{t},\mathbf{t}[2n])$；$E_1$时这套定义失效。
- 支撑是DG层面的：$\mathbf{C}_Y$直接定义为$\mathbf{T}_Y$的原像，是$\mathbf{C}$的满DG子范畴，故可以在取同伦之前操作（张量积、函子）。
- 泛情形：取$\mathbf{C}=\mathcal{A}\text{-}\mathrm{mod}$时，$\mathcal{A}\text{-}\mathrm{mod}_Y$是双边幺半理想（3.5.3），因为$\mathcal{A}\text{-}\mathrm{mod}$由单位对象$\mathcal{A}$生成。
- 命题3.5.5的意义：一般$\mathbf{C}$的$\mathbf{C}_Y$是泛情形沿$\mathcal{A}\text{-}\mathrm{mod}\to\mathbf{C}$的基变换，因此关于支撑的问题可归到$\mathcal{A}\text{-}\mathrm{mod}$这一个万有例子上。
- 与$\mathrm{Sing}(Z)$接上（§3.6）：在分次平移的框架下记$S_{\underline{A}}=\mathrm{Spec}(\underline{A}^{\mathrm{shift}}/\mathbb{G}_m)$，支撑化为$S_{\underline{A}}$上的锥状子集；取$\mathbf{C}=\mathrm{IndCoh}(Z)$且$\underline{A}$由$T(Z)$生成时$S_{\underline{A}}=\mathrm{Sing}(Z)$，DG支撑即奇异支撑。
- 逐点判据（推论3.6.8）：$c\in\mathbf{C}_Y$当且仅当对所有$s\notin Y$的几何点有$i_s^*(c)=0$；于是$\operatorname{supp}_{\underline{A}}(c)$是$\{s\mid i_s^*(c)\neq0\}$的闭包。

## 关键公式

- $\underline{A}:=\bigoplus_n H^{2n}(\mathcal{A})$
- $\mathbf{C}_Y\subset\mathbf{C}$为满DG子范畴，$\mathrm{Ho}(\mathbf{C}_Y)=\mathbf{T}_Y$
- $\mathbf{C}_Y=\mathcal{A}\text{-}\mathrm{mod}_Y\otimes_{\mathcal{A}\text{-}\mathrm{mod}}\mathbf{C}$
- $S_{\underline{A}}=\mathrm{Spec}(\underline{A}^{\mathrm{shift}}/\mathbb{G}_m)$

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），3.5，p.29，`源码/sections/s03-support.tex:L449-L451`
  > From now on we will assume that T is the homotopy category of a DG category C, equipped with an action of an E2-algebra A
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），3.5，p.29，`源码/sections/s03-support.tex:L473-L479`
  > Let Y be such that its complement is quasi-compact. Then for any DG category C equipped with an action of A, we have

## 制作说明

3.5.1–3.5.3、命题3.5.5、§3.6的$S_{\underline{A}}$与推论3.6.8据底本p.29–32与译本s03行重建；引文取自底本OCR文本，跨行断词已拼合。

## 关联

- `ags/concept/support-in-triangulated-category`
- `ags/concept/localization-with-respect-to-action`
- `ags/concept/scheme-of-singularities`
- `ags/concept/singular-support`
- `ags/concept/indcoh-with-support`
