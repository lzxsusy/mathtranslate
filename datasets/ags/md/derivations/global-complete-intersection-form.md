---
id: ags/deriv/global-complete-intersection-form
type: derivation
track: D
---

# 推导：$\mathrm{Sing}(Z)\hookrightarrow V^*\times Z$的完全交形式从何而来

> 把$Z$表成整体完全交$Z=\mathrm{pt}\times_{\mathcal{V}}\mathcal{U}$之后，切复形的余纤维积计算给出典范映射$V\otimes\mathcal{O}_Z\to T(Z)[1]$，它在$H^1$上满射，取$\mathrm{Spec}(\mathrm{Sym}(-))$即得闭嵌入$\mathrm{Sing}(Z)\hookrightarrow V^*\times Z$（2.1）。§9 把同一构造逐图册搬到叠上，得到(9.5)。

**问题**：$\mathrm{Sing}(Z)\subset V^*\times Z$这个嵌入到底是「选」出来的还是「算」出来的？为什么目标里必须出现$V^*$这个与$Z$无关的因子？

## 目标

证明：若$Z$由纤维积$Z=\mathrm{pt}\times_{\mathcal{V}}\mathcal{U}$给出（$\mathcal{U},\mathcal{V}$光滑，$V=T_{\mathrm{pt}}(\mathcal{V})$），则存在典范的$\mathbb{G}_m$-等变闭嵌入$\mathrm{Sing}(Z)\hookrightarrow{}^{cl}(V^*\times Z)\hookrightarrow V^*\times Z$；并说明该构造如何推广为叠上的(9.5)。

## 设定

- 固定整体完全交图表：$Z\xrightarrow{\iota}\mathcal{U}$、$\mathrm{pt}\to\mathcal{V}$，$Z=\mathrm{pt}\times_{\mathcal{V}}\mathcal{U}$，$\mathcal{U},\mathcal{V}$光滑仿射，$V:=T_{\mathrm{pt}}(\mathcal{V})$，$V^*=\mathrm{Spec}(\mathrm{Sym}(V))$。记$\mathrm{Sing}(Z):={}^{cl}\bigl(\mathrm{Spec}_Z(\mathrm{Sym}_{\mathcal{O}_Z}(T(Z)[1]))\bigr)$。

## 步骤

1. 计算切复形：$T(Z)\simeq\mathrm{Cone}\bigl(\iota^*(T(\mathcal{U}))\to V\otimes\mathcal{O}_Z\bigr)[-1]$。  
   *为什么*：$Z$是$\mathrm{pt}\to\mathcal{V}$与$\mathcal{U}\to\mathcal{V}$的余纤维积，切复形对纤维积取余纤维（相对余切复形$\mathbb{L}_{Z/\mathcal{U}}$被$V\otimes\mathcal{O}_Z$替换），再平移得到切复形。
2. 由该正合三角得到典范映射$V\otimes\mathcal{O}_Z\to T(Z)[1]$。  
   *为什么*：$V\otimes\mathcal{O}_Z$是锥的第二个因子；锥到平移的余纤维有典范映射，这正是「余切类打到切复形的一阶部分」。
3. 取$H^1$，得到凝聚层的满射$V\otimes\mathcal{O}_{{}^{cl}Z}\to H^1(T(Z))$。  
   *为什么*：$T(\mathcal{U})$只贡献$H^0$，故第 1 步的三角在$H^1$处只剩$V\otimes\mathcal{O}_Z\to H^1(T(Z))$的满射；经典化后即为$\mathcal{O}_{{}^{cl}Z}$上的满射。
4. 对满射取$\mathrm{Spec}(\mathrm{Sym}(-))$：$\mathrm{Sing}(Z)={}^{cl}\mathrm{Spec}_Z(\mathrm{Sym}(T(Z)[1]))\hookrightarrow{}^{cl}(V^*\times Z)\hookrightarrow V^*\times Z$。  
   *为什么*：$\mathrm{Sym}$把满射变成闭嵌入，$\mathrm{Spec}(\mathrm{Sym}(V))=V^*$；$\mathbb{G}_m$作用来自$\mathrm{Sym}$的分次结构，故嵌入是等变的。
5. 验证与图表选择无关，并对光滑图册取极限得叠版本(9.5)：$\mathrm{Sing}(\mathcal{Z})\hookrightarrow V^*\times_{\mathcal{X}}\mathcal{Z}$。  
   *为什么*：构造只用到纤维积的普遍性质与$V=T_{\mathrm{pt}}(\mathcal{V})$；叠上$\mathrm{Sing}(\mathcal{Z})$与$T(\mathcal{Z})$按光滑图册定义（8.1），逐块一致故下降。

## 结果

得到(2.1) 的典范$\mathbb{G}_m$-等变闭嵌入$\mathrm{Sing}(Z)\hookrightarrow V^*\times Z$，其中$V^*$是标记点处切空间的对偶；这就是引言(1.3) 与§9(9.5) 中同一个构造在概形与叠两个层面的形态。要点在于：嵌入是「算出来的」——由$V\otimes\mathcal{O}_Z\to T(Z)[1]$在$H^1$上的满射唯一决定，$V^*$这个因子来自环境的切空间，而不是$Z$自身的几何。

## 缺口

- 第 1 步的切复形计算（$T(Z)\simeq\mathrm{Cone}(\iota^*T(\mathcal{U})\to V\otimes\mathcal{O}_Z)[-1]$）在卡内只给出结论，未用相对余切复形逐项推导。
- 第 5 步「与图表选择无关」只作说明性论证；底本(2.1) 的$\mathbb{G}_m$-等变性来自$\mathrm{Sym}$的分次结构，卡内未逐项核对。
- 叠版本(9.5) 的下降细节（$T(\mathcal{Z})[1]$的图册相容性、$V^*\times_{\mathcal{X}}\mathcal{Z}$的取法）在§8.1 与§9.2 处理，卡内未复述。

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§2.3.5，p.21，`源码/sections/s02-quasismooth.tex:L257-L282`
  > In this situation, we say that Z is given as a global complete intersection.
- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），§9.2，p.86，`源码/sections/s09-gci-stacks.tex:L84-L95`
  > In this situation, we say that Z is presented as a global complete intersection stack.

## 制作说明

据底本§2.3.5（p.21，式(2.1)）与§9.2（p.86，式(9.2)/(9.5)）改写，并对照译本 s02-quasismooth.tex:L257-L282、s09-gci-stacks.tex:L84-L95；status=dev。

## 关联

- `ags/concept/koszul-duality-gci`
- `ags/concept/singular-support`
- `ags/concept/singular-support-on-stacks`
- `ags/deriv/action-of-commutative-algebra`
