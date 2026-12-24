---
id: C29
title: "抛物限制取最高权向量：不是把 G 的表示朴素限制到环面"
type: "论证桥"
sources:
  - "PDF pp.194–195，(11.111)–(11.118)"
  - "吸收自原料_R2 C12；与 review_R2 S06 的记法保留"
related: [C20, C27, C28, C33, C47]
status: "已核；有限维表示论与几何版本的函子构造"
---

# C29｜抛物限制取最高权向量：不是把 $G$ 的表示朴素限制到环面

## 一句话

对 $V\in\operatorname{Rep}(G)$，沿对应 $\mathrm{pt}/G\leftarrow\mathrm{pt}/B\to\mathrm{pt}/T$ 先限制到 Borel 再取幂零根 $N=[B,B]$ 的不变量，给抛物限制 $(V|_B)^N\in\operatorname{Rep}(T)$：它保留的是最高权（线）向量，而不是把 $V$ 朴素限制到对角环面 $T\subset G$ 的全部权。

## 精确内容

- 取 $B=TU\supset T$，$U=N$ 为幂零根。对 $V\in\operatorname{Rep}(G)$，拉回到 $\mathrm{pt}/B$ 得表示 $V|_B$（(11.111)）；沿 $B\to T$ 推回原书说等价于取 $N$-不变量：
  $$(V|_B)^N\in\operatorname{Rep}(T).\qquad (11.112)\text{–}(11.113)$$
  对不可约 $V$ 的最高权 $\lambda$，$V^N$ 是一维最高权空间（由最高权向量张成），$T$ 按 $\lambda$ 作用；一般分解为最高权向量直和。
- 其左伴随是抛物诱导：对角色 $\lambda\in X^*(T)$ 的一维表示 $\mathbb C_\lambda$，拉成 $G/B$ 上的等变线丛 $\mathcal L_\lambda$，推前得
  $$\Gamma(G/B,\mathcal L_\lambda)\in\operatorname{Rep}(G)\qquad (11.114)\text{–}(11.115)$$
  即最高权表示的 Borel–Weil 构造。复合诱导/限制的对称代数由 $B\backslash G/B$（Bruhat 胞，集合上标号 Weyl 群）给出（(11.116)）。
- **几何版本**：对 $\mathrm{Gr}_G\leftarrow\mathrm{Gr}_B\to\mathrm{Gr}_T\simeq\Lambda$ 用 $q_*p^!$ 得张量函子
  $$\mathcal S\mathrm{ph}_G\to\mathcal S\mathrm{ph}_T\simeq\operatorname{Rep}(T^\vee),\qquad (11.117)\text{–}(11.118)$$
  再复合遗忘到 $\mathrm{Vect}$，就是 C27 中几何 Satake 的纤维函子（原文在 p.195–197 将其细化到 MV 轨道上同调）。作者提醒：比较 $G$ 与 $T$ 时“永远用抛物限制，不要朴素限制”（Remark 78）。

## 为何重要

这是把非交换 $G$ 的表示论降到可计算的环面/格上的桥梁；没有它，几何 Satake 只有范畴的抽象表述而无法具体构造 $G^\vee$ 与中心等数据。它也统一解释 Harish-Chandra 同构、球函数、局部 Langlands 中的“最高权参数”，以及 Why $\operatorname{Spec}$ 的纤维函子能恢复对偶环面。

## 前置

Borel 子群、最高权表示、$G/B$ 线丛的上同调（Borel–Weil）；C27；几何版本需 $!$-推前/限制。

## 常见混淆

- **把 $V|_T$ 的全部权当 $(V|_B)^N$。** 例如 $GL_2$ 标准表示朴素限制有 $\varepsilon_1,\varepsilon_2$ 两个权，但 $N$-不变量只有最高权向量（权 $\varepsilon_1$）一维；把双重权都留下就丢了抛物限制的关键。
- **把 $(V|_B)^N$ 误作 $G$-不变。** 它保留 $T$-作用，是 $\operatorname{Rep}(T)$ 对象；取 $T$-不变才进一步到数/平凡线。
- **把几何 $q_*p^!$ 当作朴素限制。** 原文的 $p,q$ 是从 $\mathrm{Gr}_B$ 到 $\mathrm{Gr}_G,\mathrm{Gr}_T$ 的对应；$!$ 与 $*$ 的方向/半无限轨道上同调都关键，不是函子 $\mathrm{Gr}_G\to\mathrm{Gr}_T$ 的直接拉回。

## 讨论题

对 $G=GL_3$ 标准表示，$(V|_B)^N$ 的维数与 $T$-权是什么？对 $\operatorname{Sym}^2V$ 又如何？若你误用朴素限制，所得 $T$-权各有多少个？在几何中为什么纤维函子要经过 $\mathrm{Gr}_B$ 的 $!$-限制到 MV 轨道的上同调，而不只是取 $T$-等变整体截面？

相关卡：C20、C27、C28、C33、C47。
