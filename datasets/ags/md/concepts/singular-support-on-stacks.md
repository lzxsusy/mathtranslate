---
id: ags/concept/singular-support-on-stacks
type: concept
track: F
---

# 拟光滑 Artin 叠上的奇异支撑

> §8 把奇异支撑从 DG 概形搬到拟光滑 Artin 叠：$\mathrm{Sing}(\mathcal{Z})$用光滑图册逐块定义为$\mathrm{Sing}(Z)$并下降，带支撑范畴$\mathrm{IndCoh}_Y(\mathcal{Z})$则用光滑仿射图册上的极限定义（8.4）。全部函子性结论经图册归约到概形情形；唯一遗留的缺口是紧生成性（注 8.2.13），它要等§9 的整体完全交假设才补上。

**问题**：在叠上「奇异支撑」该怎么定义才不依赖图册？用图册逐块定义再取极限，会丢掉哪些信息、又为什么恰好不丢？

## 定义

设$\mathcal{Z}$是拟光滑 Artin 叠。对光滑图册$Z\to\mathcal{Z}$定义$\mathrm{Sing}(\mathcal{Z})\times_{\mathcal{Z}}Z:=\mathrm{Sing}(Z)$（引理 2.4.4 保证该定义在光滑下降下不变），等价地$\mathrm{Sing}(\mathcal{Z})={}^{cl}\bigl(\mathrm{Spec}_{\mathcal{Z}}(\mathrm{Sym}_{\mathcal{O}_{\mathcal{Z}}}(T(\mathcal{Z})[1]))\bigr)$。对锥状 Zariski 闭子集$Y\subset\mathrm{Sing}(\mathcal{Z})$，带支撑范畴用光滑图册上的极限定义：$\mathrm{IndCoh}_Y(\mathcal{Z})\simeq\lim_{Z\in\mathrm{DGSch}^{\mathrm{aff}}_{/\mathcal{Z},\mathrm{smooth}}}\mathrm{IndCoh}_{Y\times_{\mathcal{Z}}Z}(Z)$（8.4）。

*记号*：$\mathrm{Sing}(\mathcal{Z})$（奇点叠）、$T(\mathcal{Z})$（切复形）、$\mathrm{DGSch}^{\mathrm{aff}}_{/\mathcal{Z},\mathrm{smooth}}$（光滑仿射图册范畴）、$\mathrm{IndCoh}_Y(\mathcal{Z})$。

## 要点

- 定义策略是「在光滑图册上逐块定义、再取极限」：$T(\mathcal{Z})[1]$与$\mathrm{Sing}(\mathcal{Z})$都不是叠上的通常对象，但它们在每个光滑仿射图册上的拉回有意义，且由引理 2.4.4 与光滑下降粘得起来。
- (8.3)/(8.4) 的极限既可以用$!$-拉回、也可以用$(\mathrm{IndCoh},*)$-拉回计算，两者相差一个平移线丛的扭——这是 §8.2 一开始就交代的技术细节。
- 函子性完全照搬概形情形：$f^!$与$f^{\mathrm{IndCoh}}_*$保支撑的判据（引理 8.4.2、8.4.5）经图册归约到命题 7.1.3；光滑态射给出的下降（命题 8.3.4）是等价而不仅是全忠实。
- 紧生成性在叠上不是自动的：QCA 叠上$\mathrm{IndCoh}(\mathcal{Z})$紧生成、$\mathrm{IndCoh}_Y(\mathcal{Z})$可对偶化（推论 8.2.12），但底本明确说不知道$\mathrm{IndCoh}_Y(\mathcal{Z})$是否紧生成（注 8.2.13）——这正是§9 要补的缺口。
- §8 的核心信息是「叠上一切照旧」：局部化、凝聚性、短正合列、伴随这些概形上的结论都有对应的叠版本，证明只是把图册搬来搬去。

## 关键公式

- $$\mathrm{Sing}(\mathcal{Z})\times_{\mathcal{Z}}Z:=\mathrm{Sing}(Z),\qquad\mathrm{Sing}(\mathcal{Z})={}^{cl}\Bigl(\mathrm{Spec}_{\mathcal{Z}}\bigl(\mathrm{Sym}_{\mathcal{O}_{\mathcal{Z}}}(T(\mathcal{Z})[1])\bigr)\Bigr).$$
- $$\mathrm{IndCoh}(\mathcal{Z})\simeq\lim_{Z\in\mathrm{DGSch}^{\mathrm{aff}}_{/\mathcal{Z},\mathrm{smooth}}}\mathrm{IndCoh}(Z).$$
- $$\mathrm{IndCoh}_Y(\mathcal{Z})\simeq\lim_{Z\in\mathrm{DGSch}^{\mathrm{aff}}_{/\mathcal{Z},\mathrm{smooth}}}\mathrm{IndCoh}_{Y\times_{\mathcal{Z}}Z}(Z).$$

## 定理与证明

### 命题 8.3.4（光滑下降）（引用）

设$f:\mathcal{Z}_1\to\mathcal{Z}_2$光滑且在$k$-点上满射，$Y_1:=\mathrm{Sing}(f)(Y_2\times_{\mathcal{Z}_2}\mathcal{Z}_1)$。则$\mathrm{IndCoh}_{Y_2}(\mathcal{Z}_2)\to\mathrm{Tot}\bigl(\mathrm{IndCoh}_{Y_1^{\bullet}}(\mathcal{Z}_1^{\bullet})\bigr)$是等价。


*出处*：命题 8.3.4，p.79

### 推论 8.2.4（引用）

$\mathrm{QCoh}(\mathcal{Z})$在$\mathrm{IndCoh}(\mathcal{Z})$上的作用保持$\mathrm{IndCoh}_Y(\mathcal{Z})$。


*出处*：推论 8.2.4，p.77


## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§8 引言，p.75，`源码/sections/s08-stacks.tex:L5-L9`
  > Essentially, all this section amounts to is showing that for Artin stacks things work just as well as for DG schemes.

## 制作说明

据底本§8（p.75–84）与译本 s08-stacks.tex:L5-L260 改写；target 中的 (8.1)/(8.3)/(8.4) 编号照底本；status=dev。

## 关联

- `ags/concept/singular-support`
- `ags/concept/indcoh-y-z-functoriality`
- `ags/concept/indcoh-with-support`
- `ags/deriv/global-complete-intersection-form`
