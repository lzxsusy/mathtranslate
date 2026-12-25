---
id: C54
title: "二维 T-对偶：R↔1/R 是绕数分次与点值（对偶环面）分次的互换"
type: "结果"
sources:
  - "PDF p.54，(4.55)–(4.56)"
  - "PDF pp.42–43，(3.124)–(3.126)；pp.80–83，(6.41)–(6.49)"
  - "吸收自原料_R1 C06"
related: [C06, C07, C12, C17, C53]
status: "已核为阿贝尔 T-对偶/自由场形式结果；非交换推广另论"
---

# C54｜二维 T-对偶：$R\leftrightarrow1/R$ 是绕数分次与点值（对偶环面）分次的互换

## 一句话

二维阿贝尔对偶的场空间是映射空间 $\operatorname{Maps}(S^1,S^1_R)$，其群结构来自**靶空间** $S^1$ 的逐点乘法；Hilbert 空间 $L^2$ 按绕数 $H^1(S^1,\mathbb Z)$ 分次。对偶理论 $L^2(\operatorname{Maps}(S^1,S^1_{1/R}))$（对偶圆）按 $H^0(S^1,U(1))$ 的点值分次；前者平移绕数的算子（’t Hooft 类似物）与另一侧在一点取值的算子（Wilson 类似物）互换，即 T-对偶/镜像对称，$R\leftrightarrow1/R$。

## 精确内容

- 场空间 $\mathcal F=\operatorname{Maps}(S^1,S^1_R)$ 在逐点乘法下是交换 Lie 群（用靶 $S^1$ 的群结构，不是源的群结构）。Hilbert 空间 $\mathcal H=L^2(\mathcal F)$（p.54 (4.55)）。按绕数分次：$\pi_0$ 分量由 $[S^1,S^1_R]\simeq H^1(S^1,\mathbb Z)\simeq\mathbb Z$ 给；一个态的绕数即 $u=d\phi$ 的周期。
- 对偶场空间 $\operatorname{Maps}(S^1,(S^1_R)^\vee)\simeq\operatorname{Maps}(S^1,S^1_{1/R})$（(4.56)）。其分次改为 $\pi_0 H^0(S^1,U(1))\simeq U(1)$（点值/对偶环面）；更一般格子版本是 $H^1(S^1,\Lambda)=[S^1,T]$ 对 $H^0(S^1,T_{\mathbb C}^\vee)$（p.43 (3.124)–(3.126)），$T=\Lambda\otimes_{\mathbb Z}S^1$ 是紧环面。
- 两侧同伦/群论上都是圆（所以“同构为群”不奇怪），但分次结构不同：一侧是拓扑绕数/动量格，另一侧是点值/对偶环面。半径 $R$ 进入靶圆度量；对偶半径为 $1/R$（$\alpha'=1$ 约定），作用量二次型的动量模与绕数模互换。作者把二维场论的这一阿贝尔对偶称 T-对偶/镜像对称（p.54）；第3章量子力学例子是“一维（世界线）阿贝尔对偶”的版本（p.37 (3.70) 后），不要混称维度。
- **范畴化**（第6章，pp.80–83 (6.41)–(6.49)）：把点上的输出换为层/范畴，必须保留 $\mathbb C^\times$ 自同构，$B\mathbb C^\times$ 的分次向量空间与 $\operatorname{Rep}(\mathbb C^\times)\simeq\mathrm{Vect}^{\mathbb Z\text{-gr}}$ 匹配（C12）；Fourier–Mukai 版本 $\operatorname{Fuk}^{wr}(T^*S^1)\simeq\operatorname{Loc}(S^1)\simeq\operatorname{QC}(\mathbb C^\times)$（(6.49)）是 homological mirror symmetry 的圆例。

## 为何重要

它把 $R\leftrightarrow1/R$ 从“半径反演”的术语变成可数、可算的分次互换，是第4章量子 Maxwell 电磁对偶在最低维的玩具模型；同时它给出第3章 Pontryagin–Poincaré 对偶如何从有限/离散角色变成“绕数格 vs 对偶环面”。后面第6章的余维2对偶、第8章的 FM 都把它范畴化；所以这是从 Fourier 到几何 Langlands 的第一级台阶。

## 前置

$S^1$ 上的绕数/映射度、Fourier 级数与对偶环面；C06。不要求共形场论或 $\sigma$-模型量子化细节；原文是自由场形式的物理论证。

## 常见混淆

- **把场空间群结构取成源圆的加法/复合。** $\operatorname{Maps}(X,G)$ 的逐点群结构来自靶 $G$；这里 $S^1$ 为靶时用逐点乘法，映射的绕数只是分次标签。
- **以为 $H^1(S^1,\mathbb Z)$ 与 $H^0(S^1,U(1))$ 同构就分次一样。** 作为抽象群都可数/圆，但分次来源不同：一个绕数格 $\mathbb Z$，一个点值环面 $U(1)$；半径反演来自作用量对偶的格交换，不只是群的同构。
- **把 T-对偶的“二维”与“一维阿贝尔对偶”混。** 二维量子场论世界面（靶圆）的 T-对偶 $R\leftrightarrow1/R$；一维量子力学 $L^2(\mathbb R_x)\simeq L^2(\mathbb R_p)$ 是位置/动量 Fourier；两者同属 abelian duality 但对象不同。
- **把它当成所有半径/所有量子场论的严格定理。** 这里只做自由紧玻色子/圆靶；有相互作用、非阿贝尔 group、除 T-对偶外还可能有 generalized dualities，不能仅凭此断言多圈/非微扰精确性。

## 讨论题

对 $S^1$ 上的自由标量写出动量模 $p=n/R$ 与绕数 $w=mR$（按 $\alpha'$ 约定），验证质量平方 $(n/R)^2+(mR)^2$ 在 $R\to1/R$、$n\leftrightarrow m$ 下不变。为什么 $R$ 反演要同时交换绕数与动量格？在 $\operatorname{Maps}(S^1,S^1)$ 上“平移绕数”的算子在 Fourier 侧变成什么乘法算子？

相关卡：C06、C07、C12、C17、C53。
