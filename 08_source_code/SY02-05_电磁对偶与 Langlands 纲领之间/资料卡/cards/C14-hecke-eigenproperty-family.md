---
id: C14
title: "Hecke 本征性的逐纤维形式：μ_C^*χ ≃ L_χ ⊠ χ"
type: "论证桥"
sources:
  - "PDF p.93，(7.29)–(7.33)"
  - "吸收自原料_R2 C02；原印符号校正见 review_R2 S01"
related: [C13, C15, C17, C20, C26]
status: "已核；终稿对齐：(7.31)正文已直接校正为 ⊗ 并 R2 N02 可见；(7.33)原式 L 保留仅以 N02 校准，本卡族式用 Lχ⊠χ"
---

# C14｜Hecke 本征性的逐纤维形式：$\mu_C^*\chi\simeq L_\chi\boxtimes\chi$

## 一句话

若 $\chi$ 是 $\operatorname{Pic}(C)$ 上的乘性局部系统，$L_\chi=\operatorname{AJ}^*\chi$，则族上的 Hecke 本征性应读作 $\mu_C^*\chi\simeq L_\chi\boxtimes\chi$；逐纤维即 $\chi(L(x))\simeq (L_\chi)_x\otimes\chi(L)$。

## 精确内容

- 令 $\mu_C:C\times\operatorname{Pic}(C)\to\operatorname{Pic}(C)$ 为 $(x,L)\mapsto L(x)=L\otimes\mathcal O(x)$。乘法性逐点写为 $\chi(L(x))\simeq\chi(\mathcal O(x))\otimes\chi(L)$（(7.29)–(7.30)）；定义 $L_\chi=\operatorname{AJ}^*\chi\in\operatorname{Loc}_1(C)$，则 $\chi(\mathcal O(x))\simeq(L_\chi)_x$，于是
  $$\chi(L(x))\simeq(L_\chi)_x\otimes\chi(L).$$
- 把“逐点”提升为 $C\times\operatorname{Pic}$ 上局部系统的同构，即
  $$\boxed{\mu_C^*\chi\simeq L_\chi\boxtimes\chi}.\qquad\text{（校正后的 (7.31)/(7.33)）}$$
  作者称此为 Hecke eigenproperty，并说它足以完全决定 $\chi$ 的乘法性（p.93）。
- **原印校记与终稿状态**：原文 (7.31) 印作 $L_\chi|_x\to\chi(L)$（用 $\to$ 代替 $\otimes$），(7.33) 印作 $L\boxtimes\chi$。R2 把前者列为确定笔误、后者列为疑似记号滥用。**终稿已直接校正 (7.31)：正文为 $\chi(L(x))\simeq L_\chi|_x\otimes\chi(L)$，紧邻 R2 N02 可见注写明原印箭头及理由；(7.33) 原式 $L\boxtimes\chi$ 保留，仅由同一 N02 校准为 $L_\chi\boxtimes\chi$。** 本卡公式采用两处校正后的数学读法，不把 (7.33) 的 $L$ 当任意线丛。

## 为何重要

它把一个全局乘法对象的定义，重写成沿曲线逐点的“本征方程”：未知的 $\chi$ 被限制到 Abel–Jacobi 曲线后变成熟悉的 $L_\chi$，其余方向只差一个标量/线因子。这正是“几何 Satake 本征层”在交换情形的原型：Hecke 算子作用于层，本征对象是局部系统 $E$。

## 前置

C13、C15 的 $\operatorname{AJ}^*$；外张量积 $\boxtimes$ 与逐点张量积；局部系统的纤维。

## 常见混淆

- **把 $\boxtimes$ 与普通张量积混为一谈。** 左边是 $C\times\operatorname{Pic}$ 上的局部系统，右边分别来自 $C$ 与 $\operatorname{Pic}$；外张量 $\boxtimes$ 在每点 $(x,L)$ 的纤维是两边纤维的张量积，不是把一个局部系统拉到另一个空间上。
- **以为 $L$ 任意。** 右边 $L_\chi$ 是沿曲线的新因子；若写任意线丛 $L$，类型/自由度都不对（R2 S01）。
- **以为这是 $\chi(L(x))=\chi(L)\cdot\chi(L)$ 的平凡重述。** 多出的因子不是 $\chi(L)$ 而是 $\chi(\mathcal O(x))$；Hecke 本征值正是这个乘子。

## 讨论题

从 (7.33) 限制到纤维 $\{x\}\times\operatorname{Pic}$ 能得到什么？再限制到 $L=\mathcal O$ 时右边变成什么？为什么仅由 “$L_\chi$ 加上逐点 Hecke 本征性” 就能唯一确定 $\chi$ 在所有次数分量上的值？

相关卡：C13、C15、C17、C20、C26。
