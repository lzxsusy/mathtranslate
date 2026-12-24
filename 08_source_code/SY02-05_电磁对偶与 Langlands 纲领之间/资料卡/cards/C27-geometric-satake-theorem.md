---
id: C27
title: "几何 Satake 定理：球面 Hecke 范畴 ≃ Langlands 对偶群的表示范畴"
type: "结果"
sources:
  - "PDF pp.179–181，(11.1)–(11.24)"
  - "PDF p.197，Theorem 9/(11.124)；pp.195–197 纤维函子构造"
related: [C17, C20, C26, C29, C30, C33, C45]
status: "已核；原文所列核心定理（Lusztig–Ginzburg–Drinfeld–Mirković–Vilonen）"
---

# C27｜几何 Satake 定理：球面 Hecke 范畴 ≃ Langlands 对偶群的表示范畴

## 一句话

几何 Satake 是带等变层的 Fourier 对偶：$\mathcal S\mathrm{ph}_G:=\operatorname{Shv}_{G(\mathcal O)}(\mathrm{Gr}_G)$ 在卷积下等价于 $\operatorname{Rep}(G^\vee)$，其中 $G^\vee$ 是由该张量范畴的纤维函子自同构构造的 Langlands 对偶群；卷积对应张量积。

## 精确内容

- 对局部域 $K$、环 $\mathcal O$，仿射 Grassmann 形
  $$\mathrm{Gr}_G=G(K)/G(\mathcal O)=LG/LG^+,\qquad (11.5)\text{–}(11.6)$$
  可理解为圆盘上平凡 $G$-丛在点处的修正/在圆盘外平凡化的 $G$-丛（(11.10)–(11.11)）。它带 $G(\mathcal O)$ 左作用；球面 Hecke 范畴是
  $$\mathcal S\mathrm{ph}_G:=\operatorname{Shv}_{G(\mathcal O)}(\mathrm{Gr}_G)=\operatorname{Shv}(G(\mathcal O)\backslash G(K)/G(\mathcal O)).\qquad (11.24)$$
  卷积来自重叠两个修正；它通过 Hecke 对应作用于 $\operatorname{Shv}(\operatorname{Bun}_G(C))$（(11.4)、(11.23)）。
- **Theorem 9（p.197）**：$\mathcal S\mathrm{ph}_G\simeq\operatorname{Rep}(G^\vee)$，其中 $G^\vee$ 是 Langlands 对偶群，由纤维函子的自同构群给出。它是约化代数群，含对偶极大环面 $T^\vee\subset G^\vee$，Weyl 群相同，根 datum 对偶；并且
  $$Z(G^\vee)\simeq\pi_1(G)^\vee=\pi_0(\mathrm{Gr}_G)^\vee.\qquad (11.124)$$
  例 $(\mathrm{GL}_n)^\vee=\mathrm{GL}_n$；中心 $G_m$ 对偶于 $\pi_1(\mathrm{GL}_n)=\mathbb Z$。
- **纤维函子的来源**：用抛物限制/诱导对应 $\mathrm{pt}/G\leftarrow\mathrm{pt}/B\to\mathrm{pt}/T$（C29）。先取 $!$-限制到 $N(K)$-轨道的上同调（半无限 MV 轨道），得 $\mathcal S\mathrm{ph}_G\to\operatorname{Rep}(T^\vee)$ 的张量函子，再忘到 $\mathrm{Vect}$；由 Tannakian 重构，其自同构就是 $G^\vee$（p.196 (11.123)）。作者注明这是 $G^\vee$ 的构造而非预先把 $G^\vee$ 当作抽象群。
- 来源归属（p.196）：Gr 的几何由 Lusztig 识别，Ginzburg 表述为今日定理并给证明梗概，Drinfeld 给因子化图景，Mirković–Vilonen 用半无限轨道完成证明。

## 为何重要

它证明“交换性可以来自几何”：虽然 Hecke 双陪集定义不自动交换，$\mathcal S\mathrm{ph}_G$ 的交换张量结构给出对偶群 $G^\vee$。物理上它是四维 A 理论线算子（’t Hooft 型）与 B 理论 Wilson 线的匹配（C50）；数学上它是几何 Langlands 谱侧/本征层的局部引擎（C30、C33、C35）。

## 前置

仿射 Grassmann 形、等变/perverse 层与卷积、Tannakian 重构 C16；C29 的抛物限制。若只取骨架，可先记“卷积↔张量、局部修正↔表示”。

## 常见混淆

- **把 $\operatorname{Shv}$ 当任意系数。** 定理原文在 Abel 层/特征零语境；p.197 Remark 81 说球谱版本只期望 $E_3$，不是这个对称幺半等价（C26）。
- **把 $G^\vee$ 当 $G$ 的 Cartier 对偶。** $G^\vee$ 是根 datum 对偶的约化群（同一 Weyl 群、环面/根交换）；$G^\vee$ 由几何 Satake 范畴重构，复系数域可换为 $\mathbb Z$（Remark79）。
- **只记 $\mathcal S\mathrm{ph}_G\simeq\operatorname{Rep}(G^\vee)$ 而忘构造方向。** 范畴等价包含张量积/卷积相容与纤维函子；仅一个环同构不够（C33）。
- **把几何 Satake 当成全局 Langlands 对应。** 这是局部/线算子的定理；全局需本征层、Hecke 作用因子化与 $L$-函数（C30、C35、C37）。

## 讨论题

对 $G=T$ 环面验证 $\mathrm{Gr}_T\simeq X_*(T)$、$\operatorname{Shv}_{T(\mathcal O)}(\mathrm{Gr}_T)$ 是分次向量空间，为什么对偶是 $\operatorname{Rep}(T^\vee)$？为什么中心公式 (11.124) 对 $\mathrm{GL}_n$ 给 $G_m$？若去掉 $G(\mathcal O)$-等变而只取全层范畴，会遇到什么非交换障碍？

相关卡：C17、C20、C26、C29、C30、C33、C45。
