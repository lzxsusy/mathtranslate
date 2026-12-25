---
id: C56
title: "易错：有源 Maxwell 仍成对交换电磁源；破缺来自 j_B=0 与 F=dA"
type: "易错点"
sources:
  - "PDF pp.46–47，(4.6)–(4.15)，(4.19)"
  - "吸收自原料_R1 C08；旧译 §4.2 概括误说见 review_R1-04/N6"
related: [C07, C08, C55]
status: "已核为经典电磁/形式框架；终稿对齐：§4.2 旧概括已直接改正、R1 N6 可见；非量子 Maxwell/几何 Langlands 的证明"
---

# C56｜易错：有源 Maxwell 仍成对交换电磁源；破缺来自 $j_B=0$ 与 $F=dA$

## 一句话

在四维 Minkowski 时空把场强写成 $F=B-dt\wedge E$（$B$ 为空间 2-形式、$E$ 为空间 1-形式），则 $\star F=B^\vee-dt\wedge E^\vee$，其中 $B^\vee=-\star_3E$、$E^\vee=\star_3B$。真空方程 $dF=0,d\star F=0$ 对称于 $F\mapsto\star F$；有源方程 $dF=j_B,d\star F=j_E$ 也把电、磁两类源成对互换（Lorentz 号差使 $\star^2=-1$，至多差一负号）。真正打破明显对称的是物理设定：不存在磁单极子所以 $j_B=0$，并引入势 $F=dA$，于是 $dF=0$ 自动成立，只剩电流作为基本源。

## 精确内容

- **场强统一写法**（(4.6)）：$E\in\Omega^1(\mathbb R^3)$、$B\in\Omega^2(\mathbb R^3)$（空间形式），$F=B-dt\wedge E\in\Omega^2(M^4)$。四维 Lorentz 2-形式上的 Hodge 星满足 $\star^2=-1$（在 Minkowski 号差约定下；标量/三阶星 $\star_3^2=+1$）。
- **对偶场强**（(4.8)–(4.10)）：$\star F=B^\vee-dt\wedge E^\vee$，$B^\vee=-\star_3E$，$E^\vee=\star_3B$。所以“$E\leftrightarrow B$”应读作 $(E,B)\mapsto(-\star_3E,\star_3B)$ 再加时间方向定义；不同星号约定会同时改符号，物理解读不变。
- **方程**：真空 $\{dF=0,d\star F=0\}$（(4.7)）；有源 $\{dF=j_B,d\star F=j_E\}$（(4.11)），$j_B,j_E\in\Omega^3(M^4)$，通量 $\int_{M^3}j_B=Q_B,\int_{M^3}j_E=Q_E$（(4.12)）。$F\mapsto\star F$ 交换两式并把 $(j_B,j_E)$ 成对互换（可能一负号）。因此“**有源本身**破坏电—磁对称”不正确；有源理论仍是电—磁互换对称的（只是电/磁角色按源配置对称）。
- **何时明显破缺**：假设无磁单极子 $j_B=0$，则 $dF=0$ 自动，可（局部/恰当线丛）写 $F=dA$。这时基本变量只剩 $U(1)$ 联络 $A$；$F\leftrightarrow\star F$ 不再是 $A$ 的对称，而应表述为 $A$ 与对偶规范势之间的对偶（S-对偶/dual photon 型），需非局域变量/不同作用量。另一方面，$j_B=0$ 只是物理选择（或拓扑/量子化限制），不是 Maxwell 方程本身要求。
- **通量量子化/Dirac**（(4.19) 等）：$b_\Sigma=\frac1{2\pi i}\int_\sigma F=\langle c_1(L),[\Sigma]\rangle\in\mathbb Z$；电荷谱与磁通量子化由线丛 Chern 类与 Dirac 条件给出。势 $A$ 的 holonomy 是 Wilson 观测（Bohm–Aharonov）；平坦联络依赖 holonomy 而非 $F$（C07）。
- **校史**：旧译 §4.2 sectionkey 称“有源情形下电、磁流的引入会破坏对称，而势 $F=dA$ 正是破坏来源”——R1-04 确认旧概括失准：有源时 e/m 仍成对互换；破缺来自 $j_B=0$ 与只用 $A$ 的描述。旧稿正文 (4.15) 后本身正确（R1 N6）。**终稿对齐：R1 已直接重写 §4.2 的旧自撰概括（保留 $F\leftrightarrow\star F$ 对称，补 $B^\vee=-\star_3E,E^\vee=\star_3B$，说明成对交换源及破缺来自 $j_B=0$、$F=dA$），并在 (4.15) 后附 N6 可见注（review_R1 §7.1）。**

## 为何重要

这是第4章从“经典方程对称”通向“量子电磁对偶/拓扑理论”的概念分水岭：若误以为有源就破坏对称，会看不懂为什么规范势/线丛/Dirac 量子化反而是对偶的拓扑核心；也会把后面的 A/B 扭转、Wilson/’t Hooft 线算子的物理意义讲反。它校准“物理启发≠证明”：即使把经典方程的无源/有源对称讲清，量子 Maxwell 的严格对偶仍需 C07–C08 的形式框架与更多工作。

## 前置

微分形式/Hodge 星、Maxwell 方程、线丛联络与 Chern 类；C07 的场空间部分。只需经典电磁，不要求 QFT 路径积分。

## 常见混淆

- **“有源→方程不同→对称破缺。”** 错：$(j_B,j_E)$ 成对交换，有源方程组仍协变对称；破缺是 $j_B=0$ 的物理选择/势描述。
- **把 $\star F$ 的 $(E^\vee,B^\vee)$ 说成字面 $(B,E)$。** 空间 1-形式与 2-形式维度不同，必须用 $\star_3$ 把 $E$ 变 2-形式、$B$ 变 1-形式，并注意 Lorentz 号的负号。
- **把 $F=dA$ 说成 Maxwell 方程加了额外定律。** 无磁单极子/适当拓扑下 $dF=0$ 自动成立、Poincaré 引理/线丛联络给 $A$；这是变量选择的后果而非独立动力学方程。
- **忘记 $\star^2$ 号差。** 4d Lorentz 2-形式 $\star^2=-1$，不是 $+1$；用欧氏号差或换约定时符号变化，但“源成对互换”的结论依约定作相应修正。
- **把 $c_1(L)$ 与 $2\pi i$ 归一化混。** 原文 (4.19) 用 $\frac1{2\pi i}\int F$；若用 $\int F/2\pi$ 或 $\int F$ 需调整，整数性才是物理内容。

## 讨论题

若存在基本磁单极子（$j_B\neq0$），Maxwell 方程的对偶对称会以什么形式恢复？为什么取 $F=dA$ 后 (4.13) 的 $Q_{B,\Sigma}$ 必须为0，而 Dirac 量子化对电荷谱的限制从哪里来？对 $U(1)$ 线丛，无源真空中 $F$ 的 de Rham 类与 $A$ 的 holonomy 各自测什么？把这一段与 C07 的场空间 $\mathcal C\simeq\Lambda\times T\times V$ 对应，磁格与电环分别是哪条物理量？

相关卡：C07、C08、C55。
