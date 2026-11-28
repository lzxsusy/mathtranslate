---
id: ags/concept/indcoh-y-z-functoriality
type: concept
track: C
---

# 带支撑范畴的函子性：$f^!$与$f^{\mathrm{IndCoh}}_*$

> 对拟光滑 DG 概形之间的映射$f:Z_1\to Z_2$，命题 7.1.3 用奇异余微分$\mathrm{Sing}(f)$给出两个方向的支撑估计：若$\mathrm{Sing}(f)(Y_2\times_{Z_2}Z_1)\subset Y_1$则$f^!$保持带支撑范畴；若$\mathrm{Sing}(f)^{-1}(Y_1)\subset Y_2\times_{Z_2}Z_1$则$f^{\mathrm{IndCoh}}_*$保持带支撑范畴。这是引言定理 1.3.11，也是§7 三条主结果中最基本的一条。

**问题**：$f^!$与$f^{\mathrm{IndCoh}}_*$何时把$\mathrm{IndCoh}_{Y_2}(Z_2)$与$\mathrm{IndCoh}_{Y_1}(Z_1)$互相送出？判据为什么必须写成$\mathrm{Sing}(f)$上的两个不同条件，而不能合并成一条？

## 定义

设$f:Z_1\to Z_2$是拟光滑 DG 概形之间的映射，$Y_i\subset\mathrm{Sing}(Z_i)$是锥状 Zariski 闭子集。记
$$\mathrm{Sing}(Z_2)_{Z_1}:={}^{cl}\bigl(\mathrm{Sing}(Z_2)\times_{Z_2}Z_1\bigr),$$
即$\mathrm{Sing}(Z_2)\times_{Z_2}Z_1$在$Z_1$中的闭化；奇异余微分是映射$\mathrm{Sing}(f):\mathrm{Sing}(Z_2)_{Z_1}\to\mathrm{Sing}(Z_1)$。命题 7.1.3 的两个断言分别是：(a) 若$\mathrm{Sing}(f)$把$Y_2\times_{Z_2}Z_1$送进$Y_1$，则$f^!$把$\mathrm{IndCoh}_{Y_2}(Z_2)$送到$\mathrm{IndCoh}_{Y_1}(Z_1)$；(b) 若$f$拟紧且$\mathrm{Sing}(f)^{-1}(Y_1)\subset Y_2\times_{Z_2}Z_1$，则$f^{\mathrm{IndCoh}}_*$把$\mathrm{IndCoh}_{Y_1}(Z_1)$送到$\mathrm{IndCoh}_{Y_2}(Z_2)$。

*记号*：$f^!$（异乎寻常的拉回）、$f^{\mathrm{IndCoh}}_*$（归纳凝聚层的推前）、$\mathrm{Sing}(f)$（奇异余微分）、$\mathrm{IndCoh}_Y(Z)$（奇异支撑含于$Y$的子范畴）。

## 要点

- 两个条件的几何含义不同：(a) 只要求$Y_2$的「$Z_1$-部分」在$\mathrm{Sing}(f)$下的像落在$Y_1$内，是「像含于」型条件；(b) 要求$Y_1$在$\mathrm{Sing}(f)$下的整个原像落在$Y_2\times_{Z_2}Z_1$内，是「原像含于」型条件。二者不可互换。
- (a) 不需要$f$的任何有限性假设，因为$f^!$总存在；(b) 只要求$f$拟紧，因为$f^{\mathrm{IndCoh}}_*$的存在性只需要这一条。紧合性只在需要伴随$(f^{\mathrm{IndCoh}}_*,f^!)$时才出现（7.1.1）。
- 证明的关键是把两个函子都翻译成$\mathrm{IndCoh}(Z_1\times Z_2)$中的同一个对象：由 Serre 对偶，连续函子$f^!$对应$\Gamma(f)^{\mathrm{IndCoh}}_*(\omega_{Z_1})$，而$f^{\mathrm{IndCoh}}_*$在同一等同下对应同一个对象；于是两个断言都化归为命题 3.5.9 与引理 7.1.4 的支撑计算。
- 断言 (a)(b) 合起来给出$f^!$与$f^{\mathrm{IndCoh}}_*$在带支撑范畴上的伴随对（$f$紧合时），这是§7 后续所有函子性结论（凝聚性、有限态射的正像、Drinfeld 对凝聚层奇异支撑的显式刻画）的出发点。
- 7.1.5 指出在 Serre 对偶下$(f^!)^{\veeee}\simeq f^{\mathrm{IndCoh}}_*$；命题 7.1.6 把这一对偶性写成两个$\Psi$交换图，说明支撑估计可以逐层经$\Psi^{Y,\mathrm{all}}$验证。
- 编号对应：§7 的主结果在引言中叙述为定理 1.3.11、1.3.12、1.3.13，分别对应当前的命题 7.1.3、推论 7.6.2、定理 7.8.2——引用时应能同时给出两套编号。

## 关键公式

- $$\mathrm{Sing}(Z_2)_{Z_1}:={}^{cl}\bigl(\mathrm{Sing}(Z_2)\times_{Z_2}Z_1\bigr)\simeq{}^{cl}\Bigl(\mathrm{Spec}_{Z_1}\bigl(\mathrm{Sym}_{\mathcal{O}_{Z_1}}(f^*(T(Z_2)[1]))\bigr)\Bigr).$$
- $$\mathrm{Sing}(f)\bigl(Y_2\times_{Z_2}Z_1\bigr)\subset Y_1\;\Longrightarrow\;f^!\bigl(\mathrm{IndCoh}_{Y_2}(Z_2)\bigr)\subset\mathrm{IndCoh}_{Y_1}(Z_1).$$
- $$\mathrm{Sing}(f)^{-1}(Y_1)\subset Y_2\times_{Z_2}Z_1\;\Longrightarrow\;f^{\mathrm{IndCoh}}_*\bigl(\mathrm{IndCoh}_{Y_1}(Z_1)\bigr)\subset\mathrm{IndCoh}_{Y_2}(Z_2).$$
- $$(f^!)^{\veeee}\simeq f^{\mathrm{IndCoh}}_*\quad(\text{Serre duality}).$$

## 定理与证明

### 命题 7.1.3（= 引言定理 1.3.11）（要点（有缺口））

设$Y_i\subset\mathrm{Sing}(Z_i)$是锥状 Zariski 闭子集。(a) 若$\mathrm{Sing}(f)(Y_2\times_{Z_2}Z_1)\subset Y_1$，则$f^!$把$\mathrm{IndCoh}_{Y_2}(Z_2)$送到$\mathrm{IndCoh}_{Y_1}(Z_1)$。(b) 若$f$拟紧且$\mathrm{Sing}(f)^{-1}(Y_1)\subset Y_2\times_{Z_2}Z_1$，则$f^{\mathrm{IndCoh}}_*$把$\mathrm{IndCoh}_{Y_1}(Z_1)$送到$\mathrm{IndCoh}_{Y_2}(Z_2)$。

- 把$Z_1,Z_2$化到仿射：(a) 对$Z_1,Z_2$都是局部的；(b) 对$Z_2$局部，对$Z_1$用推论 4.5.6(b) 与 Čech 消解计算$f^{\mathrm{IndCoh}}_*$。
- 由 Serre 对偶$\mathrm{IndCoh}(Z_2)^{\vee}\otimes\mathrm{IndCoh}(Z_1)\simeq\mathrm{IndCoh}(Z_1\times Z_2)$，连续函子$f^!$对应该范畴中的对象$\Gamma(f)^{\mathrm{IndCoh}}_*(\omega_{Z_1})$。
- $f^{\mathrm{IndCoh}}_*$在相应的等同下对应同一个对象。
- 对这两个对象分别用命题 3.5.9 与引理 7.1.4 计算奇异支撑，得到两个包含关系。

> 缺口：卡内只保留骨架；引理 7.1.4 的支撑计算（把$Y_1,Y_2$换成它们在$\mathrm{Sing}(Z_1\times Z_2)$中的相应原像）未展开。

*出处*：命题 7.1.3，p.60


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§7 引言，p.59，`源码/sections/s07-functorial.tex:L5-L5`
  > The main results of this section are stated in the introduction as Theorems 1.3.11, 1.3.12, and 1.3.13, corresponding to Proposition 7.1.3, Corollary 7.6.2, and Theorem 7.8.2 below.
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§7.1，p.60，`源码/sections/s07-functorial.tex:L12-L22`
  > Recall also that if f is proper, the above functors (f IndCoh ∗ , f !) are naturally adjoint.

## 制作说明

据底本§7（p.59–62）与译本 s07-functorial.tex:L5-L48 改写；编号照底本（命题 7.1.3 = 引言定理 1.3.11）；status=dev，尚未复核。

## 关联

- `ags/concept/indcoh-with-support`
- `ags/concept/singular-support`
- `ags/concept/singular-support-on-stacks`
- `ags/deriv/global-complete-intersection-form`
