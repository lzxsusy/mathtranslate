---
id: ags/correction/p11-qcoh-f-typo
type: correction
track: I
---

# p.11 §1.3.9(a)：$\mathrm{QCoh}(\mathcal{F})$应为$\mathrm{QCoh}(Z)$

> 底本 §1.3.9(a) 把层变量$\mathcal{F}$误当概形，印作$\mathcal{F}\in\mathrm{QCoh}(\mathcal{F})$；由紧随其后的「这是定理 4.2.6」与全节语境，右端应为$\mathrm{QCoh}(Z)$。

**问题**：底本 p.11 的$\mathcal{F}\in\mathrm{QCoh}(\mathcal{F})$是笔误还是另有含义？应以什么为准？

## 位置

§1.3.9(a)，p.11 第 21 行（该条 (a) 的等价式）

## 原文

`$\mathcal{F}\in\mathrm{QCoh}(\mathcal{F})\Leftrightarrow\mathrm{SingSupp}(\mathcal{F})=\{0\};$`

## 更正

`$\mathcal{F}\in\mathrm{QCoh}(Z)\Leftrightarrow\mathrm{SingSupp}(\mathcal{F})=\{0\};$`

## 理由

两条独立证据。(i) 同一句紧接着写「this is Theorem 4.2.6」，而定理 4.2.6（底本 p.34）的陈述是：$\mathrm{IndCoh}_{\{0\}}(Z)\subset\mathrm{IndCoh}(Z)$与$\mathrm{QCoh}(Z)$经$\Xi_Z$的本质像重合。该定理里出现的概形是$Z$，$\mathcal{F}$只是$\mathrm{IndCoh}(Z)$中的对象；本句正是该定理的摘要形式。(ii) 全节的对象都在$Z$上：$Y\mapsto\mathrm{IndCoh}_Y(Z)$、$\mathrm{SingSupp}$都定义在$\mathrm{IndCoh}(Z)$上，$\mathcal{F}$是层变量，$\mathrm{QCoh}(\mathcal{F})$既没有定义，也与上下文无关。故右端应为$Z$。

## 备注

译文 s01-intro.tex:L331–L337 已径改为$\mathrm{QCoh}(Z)$，并在 L336 加译注（\yizhu，标注「底本 p.11」）。定理 4.2.6 的正式陈述在底本 p.34 本身是正确的，故本笔误只影响 §1.3.9(a) 这一句摘要，不改变任何结论。

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§1.3.9(a)，p.11，`源码/sections/s01-intro.tex:L331-L337`
  > As was mentioned before, F ∈QCoh(F) ⇔SingSupp(F) = {0}; this is Theorem 4.2.6.

## 制作说明

原文据 AG_work/pages/p011.txt 第 20–22 行逐字核对；译文与译注位置据 s01-intro.tex 复核。

## 关联

- `ags/concept/singular-support`
- `ags/concept/indcoh-with-support`
