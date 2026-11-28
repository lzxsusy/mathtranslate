---
id: ags/correction/p94-xn-formal-completion
type: correction
track: I
---

# p.94 §10.3.5：$X^i$应为$X^n$

> 底本 §10.3.5 的证明在描述$(X^n)^{\wedge}_X$时把上标印成$X^i$；由同句「沿主对角线的形式完备化」以及紧邻的$(X^n)^{\wedge}_X$，应为$X^n$。

**问题**：$(X^n)^{\wedge}_X$沿主对角线取形式完备化时，被完备化的对象是$X^n$还是$X^i$？

## 位置

§10.3.5，p.94 第 56 行（引理 10.3.5 的证明末句）

## 原文

`where $(X^n)^{\wedge}_X$ is the DG indscheme equal to the formal completion of $X^i$ along the main diagonal.`

## 更正

`where $(X^n)^{\wedge}_X$ is the DG indscheme equal to the formal completion of $X^n$ along the main diagonal.`

## 理由

同一句的主语已经是$(X^n)^{\wedge}_X$，而沿主对角线（$X\hookrightarrow X^n$）取形式完备化的对象正是$X^n$：$(X^n)^{\wedge}_X$按定义就是$X^n$沿对角线的形式完备化。$i$在此处没有定义——本证明中的指标只有$n$（余单纯对象的$n$-单形），且上一句刚写出$(X^n)^{\wedge}_X$。故$X^i$是$X^n$的排印错误。

## 备注

译文 s10-locsys.tex:L185–L189 已径改为$X^n$，并在 L189 加译注（\yizhu，标注「底本 §10.3.5」）。此句只说明$\Gamma(S\times X_{\mathrm{dR}},\mathcal{M}\otimes\mathfrak{g}_{\mathcal{P}})$的余单纯描述中的$n$-单形，引理 10.3.5 的结论（相对 pro-余切空间连通）不受影响。

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§10.3.5，p.94，`源码/sections/s10-locsys.tex:L185-L193`
  > where (Xn)∧X is the DG indscheme equal to the formal completion of Xi along the main diagonal.

## 制作说明

原文据 AG_work/pages/p094.txt 第 55–56 行逐字核对；译文与译注位置据 s10-locsys.tex 复核。

## 关联

- `ags/deriv/deformation-theory-of-maps`
