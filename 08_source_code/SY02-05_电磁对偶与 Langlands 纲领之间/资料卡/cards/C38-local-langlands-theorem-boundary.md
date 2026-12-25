---
id: C38
title: "局部 Langlands 的证明边界：GLₙ 的 Weil–Deligne 双射 vs L-包与完整范畴"
type: "易错点"
sources:
  - "PDF pp.237–241，(13.98)–(13.118)"
  - "R3 校记 A03/N13-1：原印 Galois 应读 Frobenius 半单 Weil–Deligne；吸收 R3 C12/C01 相关"
related: [C34, C35, C37, C45, C48, C49]
status: "已核；终稿对齐：Theorem13 正文已改为 Weil–Deligne 并 R3 N13-1 可见（原用 Galois 失准）；一般 G/L包/完整范畴仍按纲领"
---

# C38｜局部 Langlands 的证明边界：$GL_n$ 的 Weil–Deligne 双射 vs $L$-包与完整范畴

## 一句话

对局部域 $K$，Harris–Taylor/Henniart 的 $GL_n$ 局部 Langlands 对应是“不可约光滑表示 ↔ $n$ 维 Frobenius 半单 Weil–Deligne 表示（等价地相应半单 Weil 群参数）”的双射；对一般 $G$，已知的是到 Langlands 参数/L-包的对应而非一一双射，完整的范畴形式 $\operatorname{Shv}(\operatorname{Bun}_G)\simeq\operatorname{QC}(\operatorname{Loc}_{G^\vee})$ 是预期纲领而非本讲已证定理。

## 精确内容

- 光滑 $G(K)$-表示：每个向量被某个开子群固定（p.236）。局部 Langlands 的谱侧应是参数空间 $\operatorname{Loc}_{G^\vee}(D^\times)$ 型，而非仅同构类；带有分歧时链环 $S^1$ 给环面，$S^2$ 的态是端点/线算子（p.237–238 (13.98)–(13.102)）。
- **Theorem 13（p.238）** 原书表述：$GL_n(K)$ 的不可约光滑表示与秩 $n$ Galois 表示同构类双射。R3 核对标准定理指出：正确参数对象是 $n$ 维 Frobenius 半单 **Weil–Deligne** 表示（或相应半单 Weil 群表示），不能读作 $\operatorname{Gal}(K)\to GL_n(\mathbb C)$ 的连续表示（后者必有限像，远不足）。这是原文用语失准/旧注错误。**终稿对齐：R3 已把 Theorem 13 正文直接改为“$K$ 上 $n$ 维 Frobenius 半单 Weil–Deligne 表示（等价地半单 Weil 群表示）”并在原位附 N13-1 可见注写明原书用 Galois 不宜按字面读及理由（review_R3_stage2 §3.2）。** 本卡采用与终稿相同的校准版。
- 对一般 $G$：V. Lafforgue–Genestier（函数域）与 Fargues–Scholze（数域）给“不可约表示→Langlands 参数”的映射；纤维称 L-packets，可能非单点，刻画 $L$-不可区分表示（p.238）。因 $\operatorname{Loc}$ 是带自同构的叠，参数 $\rho$ 处应附中心化子 $Z(\rho)$ 的表示；精化猜想说 L-包是 $\operatorname{Rep}(\pi_0(Z(\rho)))$ 的子集（(13.102)）。由全子范畴
  $$\operatorname{Rep}(G(K))\hookrightarrow\operatorname{Coh}(\operatorname{Loc}_{G^\vee})\qquad (13.103)$$
  推广；$GL_n$ 的此版本引 [BZCHN21]。
- **完整范畴形状**（p.240–241）：若取合适的（拓扑）层范畴，则预期
  $$\operatorname{Shv}(\operatorname{Bun}_G)\simeq\operatorname{QC}(\operatorname{Loc}_{G^\vee}),\qquad (13.118)$$
  其中原书脚注提醒 $\operatorname{QC}$ 应为带幂零支撑的 $\mathrm{IndCoh}_{\mathrm{Nilp}}$，且局部域对应 Fargues–Fontaine 曲线上的几何 Langlands（Fargues–Scholze 方向）；这是把局部 Langlands 读成“某个特定曲线上的几何 Langlands”的深层纲领，不应作为本讲已证等式引用。

## 为何重要

第13章是全书最容易把“定理名”说得过满的地方：这里清楚区分（i）$GL_n$ 的经典局部对应（定理，但要 Weil–Deligne 参数）；（ii）一般 $G$ 的参数映射/L-包（多为定理/构造，非双射）；（iii）完整范畴等价（预期，需导出/幂零支撑校正）。R3 的整份报告与第16–17章都建立在这个区分上。

## 前置

局部域、Weil/Weil–Deligne 群的名称和惰性/WD 表示直观；$L$-包与中心化子；C34 的环面稳定子例子是为何“仅粗参数不够”的最小模型。GLₙ 定理本身可先接受。

## 常见混淆

- **把 Theorem 13 写成通常的 $\operatorname{Gal}(K)$ 连续复表示。** 错：$\operatorname{Gal}(K)$ 到 $\mathrm{GL}_n(\mathbb C)$ 的连续表示有限像；必须用 Weil–Deligne 参数（含单值算子 $N$ 与 Frobenius 半单部分），这是 R3 A03 的校准重点。
- **把“有 Langlands 参数”当作“一一对应”。** 一般群有 L-包；即便 GLₙ 的不可约表示双射，也要说明参数是哪一类（Frobenius 半单/相应 Weyl 包），且不能自动推广到所有可约对象。
- **把 $\operatorname{Rep}(G(K))$ 与 $\operatorname{Coh}(\operatorname{Loc})$ 当已证等价。** 前者只是全子范畴；完整对应要放大自守侧到 $\operatorname{Shv}(\operatorname{Bun}_G)$ 并修正谱侧为 IndCoh$_{\mathrm{Nilp}}$，是猜想/Fargues–Scholze 纲领的严格版本。
- **忽视稳定自同构。** 把谱侧粗化为同构类集合 $\operatorname{Loc}/\sim$ 会漏 L-包与 $\pi_0(Z(\rho))$ 的作用；环面例子（C34）已显示多出的 $\operatorname{Rep}(T^\vee)$ 因子不可丢。

## 讨论题

为什么 $\operatorname{Gal}(\mathbb Q_p)\to GL_n(\mathbb C)$ 的连续表示必有限像，而 $W_{\mathbb Q_p}$ 可以允许无限像？对 $GL_2$，同一个局部参数可能对应什么稳定自同构与 L-包数据？若把 (13.118) 的 $\operatorname{QC}$ 换成原书脚注的 $\mathrm{IndCoh}_{\mathrm{Nilp}}$，它补回了哪个方向的纤维（对照 C30 的朴素猜想失败）？

相关卡：C34、C35、C37、C45、C48、C49。
