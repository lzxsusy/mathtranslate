---
id: ags/concept/support-in-triangulated-category
type: concept
track: B
---

# 三角范畴中对象的支撑

> 固定交换分次代数$A$在三角范畴$\mathbf{T}$上的作用后，每个对象$\mathbf{t}$都有支撑$\operatorname{supp}_A(\mathbf{t})$——使$\mathbf{t}\in\mathbf{T}_Y$的最小锥状Zariski闭子集，它是$\mathbf{t}$的「奇异位置」的范畴化。

**问题**：在没有几何空间、只有范畴与作用的情况下，「一个对象支撑在哪里」应当怎样定义才自然？

## 定义

沿用3.1的设定：$A$偶分次地作用在可余完备三角范畴$\mathbf{T}$上。对锥状Zariski闭子集$Y\subset\mathrm{Spec}(A)$，令$\mathbf{T}_Y:=\bigcap_a\mathbf{T}_{Y_a}$，其中$a$遍历在$Y$上取零的齐次元（3.3.1），并记$\mathbf{T}_{Y_1\cap Y_2}=\mathbf{T}_{Y_1}\cap\mathbf{T}_{Y_2}$（式(3.4)）。称$\operatorname{supp}_A(\mathbf{t})\subset Y$，如果$\mathbf{t}\in\mathbf{T}_Y$（定义3.3.3）；并定义$\operatorname{supp}_A(\mathbf{t})$为使$\mathbf{t}\in\mathbf{T}_Y$的最小锥状Zariski闭子集$Y\subset\mathrm{Spec}(A)$（定义3.3.4）。

*记号*：$\operatorname{supp}_A(\mathbf{t})$总是一个锥状Zariski闭子集（可以是$\varnothing$或整个$\mathrm{Spec}(A)$）；$\mathbf{T}_Y$是关于$Y$的「支撑含于$Y$」的满子范畴。

## 要点

- 存在性由3.3.6给出：$\operatorname{supp}_A(\mathbf{t})=\bigcap_{a:\,\mathbf{t}\in\mathbf{T}_{Y_a}}Y_a$，右端是锥状Zariski闭子集的交，故最小元确实存在。
- 基本性质：$\operatorname{supp}_A(0)=\varnothing$；$\operatorname{supp}_A(\mathbf{t}[1])=\operatorname{supp}_A(\mathbf{t})$；对三角$\mathbf{t}'\to\mathbf{t}\to\mathbf{t}''$有$\operatorname{supp}_A(\mathbf{t})\subset\operatorname{supp}_A(\mathbf{t}')\cup\operatorname{supp}_A(\mathbf{t}'')$；直和取并。
- 与[BIK]的关系（注3.3.5）：当$\mathbf{T}$紧生成时，本文的支撑是[BIK]支撑的Zariski闭包，故是一个更粗的不变量。
- 有限性：若$Y$的补集拟紧，则$\mathbf{T}_Y\hookrightarrow\mathbf{T}$有连续右伴随，且$\mathbf{T}_Y$与$\mathbf{T}_{\mathrm{Spec}(A)-Y}$拼成短正合序列（引理3.3.7、3.3.8）；$A$Noether时拟紧自动成立。
- 并的生成性（推论3.3.9）：若$Y_1,Y_2$的补集均拟紧，则$\mathbf{T}_{Y_1\cup Y_2}$由$\mathbf{T}_{Y_1}$与$\mathbf{T}_{Y_2}$生成——支撑在并上由两块决定。
- 函子性（3.3.10）：连续三角且$A$-线性的$F$满足$\operatorname{supp}_A(F(\mathbf{t}))\subset\operatorname{supp}_A(\mathbf{t})$，$F$保守时取等；换代数$\varphi\colon A'\to A$时有$\operatorname{supp}_{A'}(\mathbf{t})=\overline{\varphi(\operatorname{supp}_A(\mathbf{t}))}$（3.3.11–3.3.12）。

## 关键公式

- $\mathbf{T}_Y=\bigcap_{a\in A,\,a|_Y=0}\mathbf{T}_{Y_a}$
- $\mathbf{T}_{Y_1\cap Y_2}=\mathbf{T}_{Y_1}\cap\mathbf{T}_{Y_2}$
- $\operatorname{supp}_A(\mathbf{t})\subset Y\iff\mathbf{t}\in\mathbf{T}_Y$
- $\operatorname{supp}_A(\mathbf{t})=\bigcap_{a:\,\mathbf{t}\in\mathbf{T}_{Y_a}}Y_a$

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），3.3，p.26，`源码/sections/s03-support.tex:L257-L264`
  > Given a conical Zariski-closed subset Y ⊂Spec(A) and t ∈T, we say that suppA(t) ⊂Y if t ∈TY .
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），3，p.22，`源码/sections/s03-support.tex:L8-L10`
  > This construction is a variant of that from [BIK]. Unlike [BIK], we do not assume that the categories are compactly generated. Also, we use a coarser notion of support; see Remark 3.3.5.

## 制作说明

3.3.1（$\mathbf{T}_Y$与式3.4）、定义3.3.3/3.3.4、3.3.6、引理3.3.7、推论3.3.9、3.3.10–3.3.12据底本p.25–27与译本s03行重建；引文取自底本OCR文本。

## 关联

- `ags/concept/localization-with-respect-to-action`
- `ags/concept/dg-support`
- `ags/concept/singular-support`
- `ags/deriv/support-is-zariski-local`
