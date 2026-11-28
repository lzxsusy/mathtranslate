---
id: ags/concept/localization-with-respect-to-action
type: concept
track: B
---

# 相对于齐次元的局部化

> 给定交换分次代数$A$在三角范畴$\mathbf{T}$上的作用，一个齐次元$a$给出「$a$可逆」的开子范畴与「支撑在$Y_a$」的闭子范畴，二者由局部化自函子$\operatorname{Loc}_a$及其对偶拼成短正合序列。

**问题**：「在开集上局部化」这一几何操作，怎样在只有三角结构的范畴里实现？

## 定义

设$\mathbf{T}$可余完备，$A$按偶数次分次并配有到$\mathbf{T}$分次中心的同态，即对每个$\mathbf{t}$有分次代数同态$A\to\bigoplus_n\operatorname{Hom}_{\mathbf{T}}(\mathbf{t},\mathbf{t}[2n])$，且与态射相容（3.1.1）。对$a\in A$齐次、$\deg a=2k$，令$Y_a\subset\mathrm{Spec}(A)$为$a$截出的锥状Zariski闭子集，令$\mathbf{T}_{\mathrm{Spec}(A)-Y_a}$由使$a\colon\mathbf{t}\to\mathbf{t}[2k]$为同构的对象组成。它是厚子范畴、对直和封闭，包含函子有左伴随$\operatorname{Loc}_a$，显式$\operatorname{Loc}_a(\mathbf{t})=\operatorname{hocolim}(\mathbf{t}\xrightarrow{a}\mathbf{t}[2k]\xrightarrow{a}\cdots)$（3.1.2）。左正交$\mathbf{T}_{Y_a}:={}^{\perp}(\mathbf{T}_{\mathrm{Spec}(A)-Y_a})$给出短正合序列$\mathbf{T}_{Y_a}\rightleftarrows\mathbf{T}\rightleftarrows\mathbf{T}_{\mathrm{Spec}(A)-Y_a}$，复合$\mathbf{T}\to\mathbf{T}_{Y_a}\to\mathbf{T}$记作$\operatorname{co-Loc}_a$（3.1.6）。

*记号*：$\mathbf{T}_{\mathrm{Spec}(A)-Y_a}$是开侧（$a$可逆），$\mathbf{T}_{Y_a}$是闭侧；$\operatorname{Loc}_a$、$\operatorname{co-Loc}_a$分别是从$\mathbf{T}$出发的投影自函子；$Y_a$由单个齐次元截出，是$\mathrm{Spec}(A)$中的锥状闭子集。

## 要点

- $A$必须偶分次：作用把$\mathbf{t}$送到$\mathbf{t}[2n]$，故齐次元$a$给出$\mathbf{t}\to\mathbf{t}[2k]$，$k=\deg a/2$；奇分次元没有这种解释。
- $\mathbf{T}_{\mathrm{Spec}(A)-Y_a}$对应开集$D(a)=\mathrm{Spec}(A)-Y_a$上「$a$可逆」，$\operatorname{Loc}_a$是沿$a$-塔的同伦余极限；三角范畴中$\operatorname{hocolim}$只到非典范同构，但作为左伴随它是典范的（注3.1.3）。
- 闭侧：$\mathbf{T}_{Y_a}$是左正交，对应「支撑含于$Y_a$」（在$a$上取零）；$\operatorname{co-Loc}_a$是落在闭子范畴上的投影，与$\operatorname{Loc}_a$配对给出短正合序列（3.1.4–3.1.6）。
- 函子性（3.1.7）：连续三角的$A$-线性函子保持两侧子范畴，并给出交换图；这是§3.2把局部化拼成Zariski局部化的技术基础。
- 组合规则（3.2.5）：$\mathbf{T}_{\mathrm{Spec}(A)-Y_{a_1}}\cap\mathbf{T}_{\mathrm{Spec}(A)-Y_{a_2}}=\mathbf{T}_{\mathrm{Spec}(A)-Y_{a_1a_2}}$，对应开集$D(a_1)\cap D(a_2)=D(a_1a_2)$，于是单个元素的局部化真的组织成Zariski拓扑上的局部化。

## 关键公式

- $A\to\bigoplus_n\operatorname{Hom}_{\mathbf{T}}(\mathbf{t},\mathbf{t}[2n])$
- $\mathbf{T}_{\mathrm{Spec}(A)-Y_a}=\{\mathbf{t}\in\mathbf{T}\mid a\colon\mathbf{t}\xrightarrow{\sim}\mathbf{t}[2k]\}$
- $\operatorname{Loc}_a(\mathbf{t})=\operatorname{hocolim}\bigl(\mathbf{t}\xrightarrow{a}\mathbf{t}[2k]\xrightarrow{a}\cdots\bigr)$
- $\mathbf{T}_{Y_a}={}^{\perp}\bigl(\mathbf{T}_{\mathrm{Spec}(A)-Y_a}\bigr)$

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），3.1，p.22，`源码/sections/s03-support.tex:L27-L33`
  > Let a ∈A be a homogeneous element. We let Ya ⊂Spec(A) be the conical (i.e., Gm-invariant) Zariski-closed subset of Spec(A) cut out by a.
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），3.1，p.22，`源码/sections/s03-support.tex:L47-L50`
  > the expression in (3.2) is canonical by virtue of being a left adjoint.

## 制作说明

3.1.1（A作用）、3.1.2（$Y_a$与$\operatorname{Loc}_a$）、3.1.4–3.1.6（左容许与短正合序列）、3.2.5（乘积组合）据底本p.22–23与译本s03行重建；引文取自底本OCR文本。

## 关联

- `ags/concept/support-in-triangulated-category`
- `ags/concept/dg-support`
- `ags/deriv/support-is-zariski-local`
