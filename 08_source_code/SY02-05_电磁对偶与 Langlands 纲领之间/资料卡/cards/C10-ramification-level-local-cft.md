---
id: C10
title: "分歧的对偶：一边加级结构，一边加奇点"
type: "论证桥"
sources:
  - "PDF pp.70–74，(5.89)–(5.104)"
  - "PDF p.87，(6.95)–(6.100)；p.88，(6.102)–(6.104)"
  - "吸收自原料_R1 C12/N12：局部范畴右端应为 Loc₁(D_x^×)，见 (6.78)"
related: [C09, C11, C12, C19, C24, C49, C57]
status: "已核为类域论结构；终稿对齐：(6.100)原式保留 Loc₁(C)+R1 N12 审慎校记，本卡按局部 D_x^× 读法；帽号为记号约定(U1)未改公式"
---

# C10｜分歧的对偶：一边加级结构，一边加奇点

## 一句话

允许在有限集 $S$ 分歧时，Pontryagin 对偶的一侧是 $C\setminus S$ 上驯分歧的秩 1 局部系统，另一侧是在 $S$ 加平凡化级结构的线丛 $\operatorname{Pic}(C,S)$；局部由完备化后的局部类域论 $K_x^\times\xrightarrow{\sim}\operatorname{Gal}(K_x)^{\mathrm{ab}}$ 粘合。

## 精确内容

- 物理直觉：磁螺线管/电单极沿结加奇点或平凡化；对应地，$S$ 侧从 $C$ 去掉点得到 $\operatorname{Loc}_1(C\setminus S)^{\mathrm{tame}}$，对偶侧不是去掉点而是给线丛在 $S$ 加平凡化，记 $\operatorname{Pic}(C,S)$。p.72 (5.89) 写
  $$\operatorname{Loc}_1(C\setminus S)^{\mathrm{tame}}\quad\leftrightarrow\quad\operatorname{Pic}(C,S).$$
- 级结构：$S$ 上 $n_x$ 阶平凡化把 $GL_1(\mathcal O_x)$ 换成与 $1\pmod{t^{n_x}}$ 同余的子群，得到 $\operatorname{Pic}_S$ 及塔（(5.93)–(5.97)，(6.87)–(6.90)）。对 $n_x=1$，每点纤维模掉 $\mathcal O_x^\times/(1+t\mathcal O_x)\simeq k^\times$，得到额外 $\mathbb F_q^\times$ 因子（Example 31）。
- 局部类域论：对非阿基米德局部域 $K_x$，自然互反映射
  $$K_x^\times\longrightarrow \operatorname{Gal}(K_x)^{\mathrm{ab}}$$
  在投射有限完备化后是同构（p.87 (6.96)–(6.97) 清楚；p.74 (5.102)–(5.103) 的印刷帽子/箭头不清，见勘误 U 类）。它把 $K_x^\times/\mathcal O_x^\times\simeq\mathbb Z$ 的度数映射对齐 Frobenius，把 $\mathcal O_x^\times/(1+\mathfrak m^{n})$ 对齐驯惯性部分（p.73–74）。
- 几何范畴版本（p.87，R1 C12/N12 校准）：$K_x$ 的局部域对应**穿孔圆盘/局部曲线** $D_x^\times$，光滑 $K_x^\times$-表示（每向量被某个主单位群 $\mathcal O_x^{\times(N)}$ 固定）整体应与 $D_x^\times$ 上秩 1 局部系统栈上的拟凝聚层对应，示意为
  $$\operatorname{Rep}(K_x^\times)\simeq\operatorname{QC}(\operatorname{Loc}_1 D_x^\times)\qquad \text{（本卡采用的数学读法；终稿正文仍印原文 }\operatorname{Loc}_1(C)\text{，紧邻 R1 N12 审慎校记说原文如此、疑为 }D_x^\times\text{ 之混写）}.$$
  这里不是把 $K_x^\times$ 与有限群等同，而是“表示范畴↔叠上拟凝聚层”的 Fourier–Mukai 范式；有限级由 $K_x^\times/\mathcal O_x^{\times(n)}$ 作用（(6.90) 前后，R1 N11）。作者紧接着说“要把它说得技术精确需要很多工作”，并把 (6.99) 作为形式群代数对偶。故应读作启发式范畴对偶，而非把等号当成已证定理。**终稿状态**：高置信的 $D_x^\times$ 读法仅写入 N12 可见校记，原式未直接改；不能报告成“正文已改为 $D_x^\times$”。
- 数域版本把 $K_x$ 换成 $K_v=\mathbb Q_p$ 等，整体侧用 $\mathbb A$ 与在 $S$ 外的 $\mathcal O_v^\times$ 取商，函数上作用 $\prod_{v\in S}K_v^\times$（p.88 (6.102)–(6.104)）。

## 为何重要

它把“分歧”从障碍变为对偶数据：第13章的分歧 Langlands 正是把同一点 $x$ 的局部表示与局部 Galois 参数粘到整体；第16–17章又把边界条件/周期、局部 $L$-因子写成这个结构的非交换升级。

## 前置

C09；局部域与局部类域论的标准陈述（只需接受）；主丛的级结构/局部平凡化。

## 常见混淆

- **把 $\operatorname{Pic}(C,S)$ 说成去点曲线上的线丛。** 它仍是 $C$ 上（或相应模叠中）带 $S$ 处平凡化的对象；去掉点会丢掉整体紧性，见 p.72 的 $F^\times\backslash\prod'K^\times$ 描述。
- **忘记 tame。** 任意高阶分歧的局部参数不只由 $K_x^\times$ 的乘法角色读出；这里只控制驯分歧部分，野惯性要另处理。
- **把 $K_x^\times$ 本身与 $\operatorname{Gal}$ 同构而不完备化。** $K_x^\times$ 是局部紧 Abel 群，Galois 侧是投射有限完备化；应取 $\widehat{K_x^\times}\simeq\operatorname{Gal}(K_x)^{\mathrm{ab}}$。终稿对该处未改公式：p.74 原书用上划线、旧译统一 widehat 已记录；R1 视为等价的完备化记号约定（04 U1），不作数学错误追改。
- 把 (6.100) 直接用于非交换 $G$：这里只做了 GL1/Abel 情形，非交换需 Hecke/Satake（C27）。也别忘了终稿正文右端仍是原印 $\operatorname{Loc}_1(C)$；R1 N12 审慎校记解释按 (6.78) 应读局部 $D_x^\times$（Fourier–Mukai 的局部版本，C49 的整体因子化同调是另一层）。

## 讨论题

为什么“给线丛在 $S$ 平凡化”与“给局部系统在 $S$ 允许单值性”是对偶的？取 $n=1$ 时纤维 $\mathbb F_q^\times$ 的秩一角色如何对应惯性生成元的特征值？若要让局部类域论成为严格的范畴等价，$\operatorname{Rep}(K_x^\times)$ 应换成哪类光滑/连续表示？

相关卡：C09、C11、C12、C19、C24、C49。
