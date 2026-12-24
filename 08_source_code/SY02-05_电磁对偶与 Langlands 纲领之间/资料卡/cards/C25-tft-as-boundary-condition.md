---
id: C25
title: "谱分解的物理版：TFT 是高一维 B-模型通向其局部算子代数的边界条件"
type: "论证桥"
sources:
  - "PDF pp.158–159，(10.141)–(10.155)"
  - "吸收自原料_R2 C09"
related: [C03, C11, C24, C31, C43, C47]
status: "已核为原文的截断 TFT 表述；注意是边界/线性化而非理论相等"
---

# C25｜谱分解的物理版：TFT 是高一维 B-模型通向其局部算子代数的边界条件

## 一句话

对 $n$ 维 TFT $\mathcal Z$，局部算子代数 $R=\mathcal Z(S^{n-1})$ 作用在态空间上，所以 $\mathcal Z(M)$ 是 $\operatorname{Map}(M,\operatorname{Spec}R)$ 上的拟凝聚对象；更精确地，$\mathcal Z$ 本身不是一个普通 $n$ 维 B-模型的复制品，而是高一维 B-模型 $\mathcal B^{n+1}_{\operatorname{Spec}R}$ 的边界条件。

## 精确内容

- 截断 $n$ 维 B-模型 $B_X^n$（$X=\operatorname{Spec}R$）由局部常值映射的场 $\operatorname{Map}_{lc}(M,X)$ 定义：给 $(n-1)$-流形 $M$ 赋 $B_X^n(M)=\mathcal O(\operatorname{Map}(M,X))=R\otimes\mathbb C^{\pi_0(M)}$（p.158 (10.144)），给 $(n-2)$-流形赋 $\operatorname{QC}(\operatorname{Map}(N,X))$（(10.145)）。
- 对一个 $n$ 维 TFT，$R=\mathcal Z(S^{n-1})$ 交换。每个点 $x$ 的局部算子作用给出 $\mathcal Z(M)$ 是 $\pi_0(M)$ 份 $R$ 的模，即
  $$\mathcal Z(M)\in\operatorname{QC}\bigl(\operatorname{Spec}R\bigr)^{\pi_0(M)}=\operatorname{QC}\bigl(\operatorname{Map}(M,\operatorname{Spec}R)\bigr).\qquad (10.150)\text{–}(10.151)$$
  同理 $\mathcal Z(N)$ 是上的范畴线性。这里得到的只是“模/作用”，一般不得到与 $R$ 的同构。
- 因此可写成 $\mathcal Z(-)\in\mathcal B^{n+1}_{M_Z^0}(-)$（(10.152),(10.154)），其中 $M_Z^0=\operatorname{Spec}\mathcal Z(S^{n-1})$。作者的解释：$\mathcal Z$ 是高一维 B-模型（其真空模空间为 $M_Z^0$）的一个边界条件，由图 $\mathcal Z\to B^{n+1}$ 的边界表示（(10.155)）。朴素的“$\mathcal Z\simeq B^n_{M_Z^0}$”通常过强；例有限群二维 Yang–Mills 给出 $R=\operatorname{Fun}(G/G)$、$\mathcal Z(\mathrm{pt})=\operatorname{Rep}(G)$ 是模而非相等（(10.148)–(10.149)与紧随的修正）。

## 为何重要

这是第2章“模沿 $\operatorname{Spec}R$ 谱分解”的场论实现，也解释为何仅取局部算子代数的谱只能给经典/截断近似：要保留张量结构/范畴信息，必须把理论作为高一维边界对象；这正是第15–16章导出版本、量子化与奇异支撑的动机。

## 前置

C03、C11；局部算子与真空模空间；$\operatorname{QC}(\operatorname{Map}(M,X))$ 是 $X$ 上 $\pi_0(M)$ 份函数的模。有限群表示的基本事实可作例子。

## 常见混淆

- **把“是模”误读为“是自由模/等于函数环”。** $\mathcal Z(M)$ 有 $R$-作用但不必是 $R$ 本身；有限群例子 $\operatorname{Rep}(G)$ 与 $\operatorname{Fun}(G/G)$ 的维数/结构就不同。
- **把 B-模型写成同维而非高一维。** (10.152) 的 $B^{n+1}$ 对应把 $R$ 当作函数环后沿 $M$ 的模/层展开；若写同维 $B^n$，既漏了边界条件也常在同调/奇点上失败。
- **把 (10.152) 的 $\in$ 当范畴等价。** 它只表达对象上的作用/线性；真正重构需导出版、几何量子化或更强的 Tannakian 假设（C43）。

## 讨论题

对二维有限群 Yang–Mills，为什么 $\operatorname{Rep}(G)$ 是 $R=\mathbb C[G/G]$ 的模而不是与 $R$ 相等？请把 $G=C_2$ 的 $R$ 维数、$\operatorname{Rep}(G)$ 的简单对象数与 $\operatorname{QC}(\operatorname{Spec}R)$ 的对象比较。若 $\mathcal Z$ 的局部算子代数只有一个生成元，它所决定的真空空间是什么，是否足以恢复理论？

相关卡：C03、C11、C24、C31、C43、C47。
