---
id: C55
title: "拓扑量子力学：H=[Q,Q*] 使时间在 Q-上同调上平凡，而不是字面上把 H 设成 0"
type: "概念"
sources:
  - "PDF pp.55–56，(4.57)–(4.67)"
  - "PDF p.56, Remark 18；吸收自原料_R1 C07；原 (4.66) 次数疑误见 R1-10"
related: [C08, C39, C40, C42, C56]
status: "已核；终稿对齐：(4.66)原式 H^0 保留+R1 N7 审慎校记，本卡按 H^• 读；R1 N8 解释 H 在 Q-上同调为零"
---

# C55｜拓扑量子力学：$H=[Q,Q^*]$ 使时间在 $Q$-上同调上平凡，而不是字面上把 $H$ 设成 $0$

## 一句话

对黎曼流形 $X$，取 Hilbert 空间为微分形式 $\mathcal H=\Omega^\bullet(X)$，$Q=d$、$Q^*=d^*$、$H=[Q,Q^*]=\Delta=dd^*+d^*d$（A-型 TQM）。若 $\omega$ 闭，则 $H\omega=(QQ^*+Q^*Q)\omega=Q(Q^*\omega)$ 为 $Q$-恰当，故在 $Q$-上同调上 $H$ 作用为零；复形 $(\Omega^\bullet(X),d)$ 的 $Q$-上同调为 de Rham 上同调 $H^\bullet_{dR}(X)$。这是 Witten “超对称/拓扑扭转”量子力学的原型：不是把每个态的特征值置零，而是取上同调杀掉非基态/时间演化。

## 精确内容

- **A-型 TQM**（p.56）：$\mathcal H=\Omega^\bullet(X)$（(4.63)）；$Q=d$，$Q^*=d^*$，$H=\Delta=dd^*+d^*d$；$Q^2=0$，$Q^*=(Q)^*$（适当黎曼度量），$H=[Q,Q^*]$。$Q$-上同调
  $$H^\bullet(\mathcal H)=H^\bullet_{dR}(X)\qquad (4.64).$$
  对闭形式 $\omega$：$H\omega=QQ^*\omega+Q^*Q\omega=Q(Q^*\omega)\in\operatorname{Im}Q$，故 $[\omega]$ 在上同调中零能量；调和代表是每个上同调类的基态代表。
- **B-型 TQM**（p.56）：取复流形 $X$，$\mathcal H=\Omega^{0,\bullet}(X)$（(4.65)），$Q=\bar\partial$、$Q^*=\bar\partial^*$、$H=\Delta_{\bar\partial}$；上同调为 Dolbeault 上同调 $H^{0,\bullet}(X)=R\Gamma(\mathcal O_X)$（(4.66)）。**原印校记**：原书 (4.66) 左端印 $H^0(\mathcal H)$，按右端分次复形 $H^{0,\bullet}$ 及 (4.64) 平行性应为 $H^\bullet(\mathcal H)$；只取 $H^0$ 会只剩 $H^{0,0}$。R1-10/N7 列为原文疑误，本卡按 $H^\bullet$。**终稿对齐：原式 (4.66) 的 $H^0$ 保留不改，紧邻附 R1 N7 审慎可见注写明“原文如此、疑为笔误，应订正为 $H^\bullet$”及理由（review_R1 §7.1）；N8 另可见解释 $H$ 在 $Q$-上同调为零。**
- **拓扑性的第二步**：能量动量（应力）张量 $T$ 也是 $Q$-恰当的，$T=[Q,-]$，故在上同调中度量依赖消失；$H=0$ 在同调中正对应演化 $e^{-tH}$ 平凡（p.57）。这是“kill time/geometry”的准确含义，不可读为 $H$ 作为算子恒零或只保留 $\ker H$ 子空间。
- **高阶超对称**（Remark18 与 p.56）：$N=1$ TQM/Landau–Ginzburg/de Rham 型；$N=2$ Kähler 情形用 $\Omega^{\bullet,\bullet}$，Lefschetz 作用给 $\mathfrak{sl}_2$（硬 Lefschetz 定理）；$N=4$ hyperkähler 给 $\operatorname{Spin}(5)$ 作用。超荷数：$N=1$ 2个、$N=2$ 4个、$N=4$ 8个、$N=8$ 16个。这些是物理/表示论解释，不是额外的上同调计算定理。

## 为何重要

第4章从普通路径积分转向“拓扑性质由 $Q$-上同调控制”，是后面把普通超 Maxwell 做 A/B GL-扭转、得到第8章 A/B 拓扑理论（C08）的机制源头；它也把 Hodge 理论（de Rham/Dolbeault/调和形式）写成超对称代数，预示第14章局部算子的 $E_n$/BRST 形式与第15章可观测量/态的量子化区分。

## 前置

微分形式、外微分/余微分、Hodge 理论、Dolbeault 复形；对超对称只需记“奇数生成元 $Q$ 平方零、上同调取 $\ker Q/\operatorname{Im}Q$”。C08 是它在 Maxwell 的应用。

## 常见混淆

- **“拓扑=TQM 中 H=0”字面化。** 作者说 working topologically where H=0 是取 $Q$-上同调后；$H$ 算子有非零本征值，非调和形式与 $H$ 非零部分在 $Q$-上同调中成为边界/零化，不是从 Hilbert 空间删掉它们。
- **把 $Q$-上同调当所有闭形式。** 须模去恰当形式；只闭不商去恰当会保留无穷多非基态，得不到有限维 de Rham/Dolbeault 群。
- **B-型与 A-型混。** A 型是 $(\Omega^\bullet,d)$ 给 de Rham；B 型是 $(0,\bullet)$-形式与 $\bar\partial$ 给 Dolbeault $H^{0,\bullet}(X)=R\Gamma(\mathcal O_X)$；复流形/Kähler 才两种都自然。
- **把原印 $H^0(\mathcal H)$ 当正确整体上同调。** 只有 $q=0$ 的 Dolbeault 群会丢所有高次信息；R1 已确认是原文疑误。
- **把 $T=[Q,-]$ 当所有物理量都 $Q$-恰当。** 是应力张量 $T$（度规变分）恰当；上同调类/拓扑不变量不因 $Q$ 恰当而消失。

## 讨论题

对 $X=S^1$ 写出 $\Omega^0\xrightarrow{d}\Omega^1$，验证 $H^0,H^1$ 上的 $Q=0$，而 $d$ 的非零边界/非闭形式不在上同调。为什么 $\Delta$ 的非零本征形式对 $Q$-上同调没有贡献？若把 $Q=d$ 换成 $\bar\partial$，$X$ 需什么复结构，$R\Gamma(\mathcal O_X)$ 是什么？$N=2$ 的 Lefschetz $\mathfrak{sl}_2$ 如何对应硬 Lefschetz？

相关卡：C08、C39、C40、C42、C56。
