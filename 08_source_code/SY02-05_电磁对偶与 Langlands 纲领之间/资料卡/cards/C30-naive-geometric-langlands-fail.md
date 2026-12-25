---
id: C30
title: "朴素几何 Langlands 猜想的失败，与已经证明的因子化定理"
type: "猜想"
sources:
  - "PDF pp.202–203，(11.149)–(11.155)，Theorems 10–12"
  - "PDF pp.203–205，(11.156)–(11.171)，Remarks 84–85"
related: [C27, C32, C35, C36, C45, C48]
status: "已核；原文明确：朴素表述为假，完整正确对应仍开放；三因子化定理分设定"
---

# C30｜朴素几何 Langlands 猜想的失败，与已经证明的因子化定理

## 一句话

把局部球面 Hecke 作用谱分解到 $\operatorname{Loc}_{G^\vee}(C)$ 是深度定理，但最朴素的 $\operatorname{Shv}(\operatorname{Bun}_G(C))\simeq\operatorname{QC}(\operatorname{Loc}_{G^\vee}(C))$ 按字面为**假**：奇点/稳定子使谱侧纤维不是单点，正确版本应限制到不可约（尖点）参数或采用导出/幂零奇异支撑。

## 精确内容

- **已证部分**：$\operatorname{Shv}(\operatorname{Bun}_G(C))$ 上有 $\bigotimes'_{x\in C}\operatorname{Rep}(G^\vee)$（局部球面 Hecke）作用，期望因子化为 $\operatorname{Loc}_{G^\vee}(C)$ 上的整体作用（(11.149)–(11.150)）。原文列三个不同版本的因子化/谱分解定理（p.202）：Theorem 10（Gaitsgory vanishing theorem）de Rham 设定；Theorem 11（Nadler–Yun）Betti 设定、带幂零奇异支撑的 $\operatorname{Shv}_N(\operatorname{Bun}_G(C))$；Theorem 12（Arinkin–Gaitsgory–Kazhdan–Raskin–Rozenblyum–Varshavsky）限制设定/有限域。三者证明的是相应范畴上的 Hecke 作用通过整体对象因子化，不是把所有层范畴都与 $\operatorname{QC}(\operatorname{Loc})$ 等价。
- 整体本征对象定义：对 $E\in\operatorname{Loc}_{G^\vee}(C)$，$E$-Hecke 本征层 $F\in\operatorname{Shv}(\operatorname{Bun}_G(C))$ 带 $\mathcal V_x*F\simeq (\mathcal V_x)_E\otimes F$（p.202 (11.151)）。**朴素猜想**：每个 $E$ 有唯一（差标量）本征层，且张成整个范畴，即
  $$\mathcal A_G(C)=\operatorname{Shv}(\operatorname{Bun}_G(C))\simeq\operatorname{QC}(\operatorname{Loc}_{G^\vee}(C)),\qquad (11.152)$$
  等价于 $\operatorname{Shv}(\operatorname{Bun}_G)$ 是上自由秩 1；摩天层 $\mathcal O_E\mapsto\mathcal A_E$（(11.153)–(11.154)）。
- **为何假**：$\operatorname{Loc}_{G^\vee}(C)$ 是奇异/不稳的叠。最坏的点是平凡局部系统 $E=\mathrm{triv}$（(11.158)）；它同时来自任意 Levi $L$ 的平凡 $L$-局部系统，抛物诱导/Eisenstein 系列给出多个不同的 $\mathcal A_{\mathrm{triv},L^\vee}$ 都要求同一本征值（(11.159)）；常数层给 Arthur 型本征层。因此“唯一本征层＋张成”不成立。
- **修正方向**：去掉分歧处/限制到不可约局部系统 $\operatorname{Loc}^{\mathrm{irr}}_{G^\vee}$（对 $GL_n$ 即不可约平坦向量丛），它是光滑开密子叠；相应 A 侧对象是抛物限制为零的尖点（cuspidal）层。作者说此时猜想预期成立，$G=SL_2$ 的 Drinfeld、$G=GL_n$ 的 Gaitsgory 情形有结果（p.203）。或者用导出/幂零奇异支撑版本。

## 为何重要

它把“几何 Langlands 已证明/未证明”的边界钉死：**局部几何 Satake 是定理，整体朴素等价是假猜想，已证的是特定范畴的因子化/谱分解**。后面第13章 V. Lafforgue 的“sheafification”对应的正是这里因子化后的 sheaf of categories，而“纤维是哪一个 sheaf”仍未知（C35）。同时解释了为什么需要导出/奇异支撑（C43–C48）。

## 前置

C27 几何 Satake、C16 Tannakian、紧致连接与叠的基本语言；C35 可对照读。技术名词可只把握“因子化已证≠完整识别已证”。

## 常见混淆

- **把 Theorem 10–12 当成 (11.152) 的证明。** 不：定理保证 Hecke 作用分解/谱分解的存在版本，朴素猜想的“唯一本征层且张成全部”仍是假的；R2 也提醒不要把某版本的全子范畴/幂零支撑删掉。
- **把 $\operatorname{Loc}^{\mathrm{irr}}$ 与整个 $\operatorname{Loc}$ 混。** 前者开密、光滑、自同构中心化小；后者的平凡表示/可约参数有稳定自同构和非唯一本征对象。
- **把“去掉分歧”就自动得到完整对应。** 即使非分歧情形，局部本征层存在性/唯一性/张成也非平凡；作者指出对具体 $E$ 先不知道是否存在本征层（p.202）。

## 讨论题

对 $E=\mathrm{triv}$，给出至少两个似乎都应为“对应本征层”的对象（常数层/由 Levi 抛物诱导），并说明它们为何不能被 (11.152) 的单一摩天层容纳。为什么尖点（parabolic restriction=0）在谱侧恰好对应“不可约参数”？若把 $\operatorname{QC}$ 换成 IndCoh/幂零奇异支撑，会补回哪些被 (11.152) 丢掉的奇点信息？

相关卡：C27、C32、C35、C36、C45、C48。
