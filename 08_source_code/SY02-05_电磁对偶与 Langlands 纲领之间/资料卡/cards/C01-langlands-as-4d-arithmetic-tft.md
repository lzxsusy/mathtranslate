---
id: C01
title: "Langlands 作为四维算术 TFT 的两侧等价"
type: "论证桥"
sources:
  - "PDF p.14，(1.22)；p.15，表1.1"
  - "PDF p.19，(1.30)；p.20，(1.31)–(1.34)，Remark 10"
related: [C02, C06, C30, C35, C36]
status: "已核；主论题是猜想性组织框架（原作者明言）"
---

# C01｜Langlands 作为四维算术 TFT 的两侧等价

## 一句话

全书的路线是：把 Langlands 纲领读成两个四维算术拓扑场论之间的“电磁对偶” $\mathcal A_G\simeq\mathcal B_{G^\vee}$，其中 $\mathcal A_G$ 是自守/磁侧，$\mathcal B_{G^\vee}$ 是谱/电侧。

## 精确内容

- 四维 TFT 对四维闭流形给数，对三维流形给向量空间（或链复形），对二维流形给范畴；本课程的四维对象都形如 $M^3\times I$ 或 $M^3\times S^1$（p.15 表1.1，p.18 表1.3）。
- 输入“算术三维流形” $M=\operatorname{Spec}\mathcal O_F$ 时，自守侧的输出是
  $$\mathcal A_G(M)=\mathcal A_G(\operatorname{Spec}\mathcal O_F)=L^2(\mathcal M_{G,F})\quad\text{或}\quad H^*(\mathcal M_{G,F}),\qquad (1.30)$$
  其中 $\mathcal M_{G,F}=\Gamma\backslash G(\mathbb R)/K$ 是算术局部对称空间（更准确地说是相应 $G$-丛模空间）。
- 谱侧取局部系统空间
  $$\operatorname{Loc}_{G^\vee}M=\{\pi_1(M)\to G^\vee\},\qquad \mathcal B_{G^\vee}(M^3)=\mathbb C[\operatorname{Loc}_{G^\vee}M],\qquad (1.32)\text{–}(1.33)$$
  在数域情形用 Galois 群替代 $\pi_1$。
- 猜想性的总包是
  $$\boxed{\mathcal A_G\simeq\mathcal B_{G^\vee}}.\qquad (1.34)$$
  作者把它列为一条“magnetic/electric”对偶：A 侧自守形式被谱分解成 B 侧的 Galois 表示（p.14 图1.3）。

## 为何重要

这是所有后续章节的坐标：谱分解、Fourier 对偶、类域论、几何 Satake 分别提供这条等价在交换情形、算术情形、非交换几何情形的可计算影子。它还给出“结构—缺陷”字典：分歧对应余维 2 缺陷，Hecke 算子对应余维 3 线缺陷，周期对应边界条件，函子性对应畴壁（p.19）。

## 前置

有限维谱分解（C03）；四维 TFT 的逐维输出；自守形式/L-函数的基本语言。读后文前不必先接受 (1.34) 为定理。

## 常见混淆

- **把纲领当定理。** Remark 10 紧接 (1.34) 说：几何情形证明得更多，但连紧 Riemann 面上的几何 Langlands 仍开放；整句话是“把一组猜想组织起来的猜想性方式”。
- **把两侧的“容易”混为一谈。** 在数论中 B 侧（Galois 表示）才是困难的问题，A 侧给“答案”；在几何中基本群简单，方向反过来（p.19）。
- **把 $\mathcal A_G$ 的 $L^2$ 与 $H^*$ 当成同一个线性化。** 它们是两种不同的输出/层论选择，分别通向解析与上同调自守形式。

## 讨论题

为什么四维 TFT 最自然的输出是三维流形上的向量空间，而不是一个数？若把 (1.30) 的 $L^2$ 换成 $H^*$，你会丢失或获得哪些结构？作者在 Remark 10 给“猜想性框架”留了多大余地？

相关卡：C02、C06、C30、C35、C36。
