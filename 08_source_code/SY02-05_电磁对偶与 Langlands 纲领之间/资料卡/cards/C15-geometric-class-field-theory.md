---
id: C15
title: "几何类域论：Pic 上乘性局部系统 ↔ C 上秩 1 局部系统"
type: "结果"
sources:
  - "PDF pp.92–93，(7.34)–(7.41)"
  - "PDF p.90，(7.15)–(7.16)；p.93 Remark 31"
related: [C09, C12, C13, C14, C17, C18]
status: "已核；经典几何类域论（Deligne/Bhatt 证明路线，原文为概要）"
---

# C15｜几何类域论：$\operatorname{Pic}$ 上乘性局部系统 ↔ $C$ 上秩 1 局部系统

## 一句话

沿 Abel–Jacobi 拉回 $\chi\mapsto L_\chi=\operatorname{AJ}^*\chi$ 给出等价：$\{\operatorname{Pic}(C)\text{ 上乘法/特征局部系统}\}\simeq\{\operatorname{Loc}_1(C)\}$；逆方向由 Deligne 的对称积/除子延拓证明。

## 精确内容

- 特征局部系统的定义：$\chi\in\operatorname{Loc}(\operatorname{Pic})$ 配备结合约束的乘法同构 $\mu^*\chi\xrightarrow{\sim}\chi\boxtimes\chi$，等价地逐点 $\chi(L\otimes M)\simeq\chi(L)\otimes\chi(M)$（(7.21)–(7.24)、(7.29)）。它自动秩 1；总空间是 $k^\times$-挠子，对应扩张 $0\to k^\times\to A_\chi\to\operatorname{Pic}\to0$，即 $\chi\in\operatorname{Ext}^1(\operatorname{Pic},G_m)$ 或同态 $\operatorname{Pic}\to BG_m$（(7.26)–(7.28)）。
- 主定理：
  $$\chi\longmapsto L_\chi=\operatorname{AJ}^*\chi\quad\text{给出}\quad \{\text{character local systems on }\operatorname{Pic}\}\simeq\{\text{rank 1 local systems on }C\}.\qquad (7.34)\text{–}(7.35)$$
- **证明路线（概要）**：从 $L\in\operatorname{Loc}_1(C)$ 出发，在对称积上定义 $L^{(d)}(x_1+\cdots+x_d)=\bigotimes_iL(x_i)$（(7.38)）；更形式地取 $(\pi_*L^{\boxtimes d})^{S_d}$（(7.39)）。Abel–Jacobi $\operatorname{Sym}^dC\to\operatorname{Pic}^d$ 的纤维对 $d\gg0$ 是 $\mathbb P^{d-g}$（由 Riemann–Roch，$\dim\Gamma(L)=d-g+1$，见 (7.15) 前后），单连通，故 $\pi_1$ 同构使 $L^{(d)}$ 下降为 $\operatorname{Pic}^d$ 上 $\chi_L^{(d)}$（(7.40)）。再对任意除子 $D=D_1-D_2$（有效除子次数 $d\gg0$）令 $\chi(D)=\chi(D_1)\otimes\chi(D_2)^{-1}$（(7.41)），得到唯一乘法延拓。
- 反向是先拉回：$\operatorname{AJ}^*(L_\chi)$ 显然给出 $C$ 上秩一局部系统；两方向互逆由构造与乘法性保证。Remark 31 说同法可推广到带分歧的 $C\setminus S\hookrightarrow\operatorname{Pic}(C,S)$（原印 $S\subset\sigma$ 应为 $S\subset C$）。

## 为何重要

它是交换几何 Langlands 的完全定理，也是之后非交换猜想的“$GL_1$ 检验”：把 $\operatorname{Pic}$ 换成 $\operatorname{Bun}_G$、把乘法局部系统换成 Hecke 本征层、把 $\operatorname{Loc}_1$ 换成 $\operatorname{Loc}_{G^\vee}$（C30、C35）。同时它解释了第12章中“球面 Hecke 范畴交换性”的几何来源——交换情形确实有完整 Fourier 对偶。

## 前置

Riemann–Roch、对称积、局部系统与基本群；C13–C14。若要严格读 (7.39)–(7.40) 还需有限群不变量的层论下降。

## 常见混淆

- **把“rank 1 local system on C”误写成“Pic 的角色层”的对象同一。** 等价式的一边是带乘法结构的全局对象 $\chi$，另一边是 $C$ 上局部系统；只在 $GL_1$ 情形有这种意外刚性，非交换时需更丰富对象。
- **把几何 CFT 当作代数/数域类域论的直接证明。** 这里工作于复曲线/任意域上的几何对象，使用了 $\operatorname{Sym}^d$ 纤维的代数拓扑；数域版本是另一套 Artin 互反律（C09）。
- **忘记 $\chi$ 自动秩 1。** 由 $\chi(0+a)=\chi(a)$ 得 $\chi(0)$ 一维；$a-a$ 的可逆性迫使每个纤维一维，不能随意取高秩乘法局部系统。

## 讨论题

为何 $\operatorname{AJ}:\operatorname{Sym}^dC\to\operatorname{Pic}^d$ 的纤维是射影空间而不是环面？在下降中若 $d$ 太小会发生什么？把 $L$ 换成秩 $r>1$ 局部系统，应该把 $\operatorname{Sym}^d$ 换成交互的 Hecke 模空间吗？

相关卡：C09、C12、C13、C14、C17、C18。
