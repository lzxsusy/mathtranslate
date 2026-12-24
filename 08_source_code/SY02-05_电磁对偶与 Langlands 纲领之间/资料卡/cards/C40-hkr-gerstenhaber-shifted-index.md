---
id: C40
title: "易错：Hochschild 上同调、Gerstenhaber 括号与“k-移位对应 ℙₖ₊₁”"
type: "易错点"
sources:
  - "PDF pp.246–248，(14.20)–(14.33)"
  - "PDF p.260，(15.46)–(15.49)；p.267，(16.16)"
  - "吸收自原料_R3 C04；指标校正见 review_R3 A07/N14-1"
related: [C23, C31, C39, C41, C42, C44, C46]
status: "已核；终稿对齐：p248 正文改 P_{n+1}/E_{n+1}+R3 N14-1；p254 改 P_{n+1}+N15-0；旧移位辛注重写"
---

# C40｜易错：Hochschild 上同调、Gerstenhaber 括号与“$k$-移位对应 $\mathbb P_{k+1}$”

## 一句话

对结合代数 $A$，$\mathrm{HH}^*(A)=\operatorname{End}_{A\text{-}\mathbf{mod}\text{-}A}(A)$ 带 Gerstenhaber 代数结构（$E_2$，交换乘法 + 次数 $-1$ 的 Poisson 括号）；对光滑 $X$，HKR 给 $\mathrm{HH}^*(X)\simeq\operatorname{Sym}T_X[-1]\simeq\wedge^\bullet T_X$。一般通则是：$k$-移位辛流形的函数带次数 $-k$ 的括号，属 $\mathbb P_{k+1}$，所以 $T^*[1]M$（$k=1$）的函数是 $\mathbb P_2$，不是 $\mathbb P_1$；$T^*[3]$（$k=3$）是 $\mathbb P_4$，不是 $\mathbb P_3$。

## 精确内容

- **Hochschild 上同调**：$\mathrm{HH}^*(A):=\operatorname{End}_{A\text{-}\mathbf{mod}\text{-}A}(A)$（p.246 (14.20)）。结合代数乘法与双模/tensor 给出的第二方向乘法使其成为 Gerstenhaber 代数；Deligne 猜想（由上同调/E2 表述）说 Hochschild 链复形天然 $E_2$，作者用 Dunn–Lurie 可加性解释为 $E_2$ 的实例。
- **HKR 定理（Theorem 15，p.247）**：光滑 $M$ 上 $\mathrm{HH}^*(C^\infty(M))\simeq\wedge^\bullet TM=\operatorname{Sym}T[-1]$（(14.30)，原文 Theorem 名拼作 Konstant-Rosenburg 是排印；正文应 Kostant–Rosenberg）；Schouten–Nijenhuis 括号对应 Gerstenhaber 括号。其导出版本满足
  $$\operatorname{Spec}\mathrm{HH}^*(M)=T^*[1]M,\qquad \mathrm{HH}^*(M)=\operatorname{Sym}T[-1]\qquad (14.32)\text{–}(14.33),(15.46).$$
- **指标约定**：复形移位 $(V[m])^i=V^{i+m}$，故 $T[-1]$ 把向量场放在次数 $+1$；$\mathbb P_n$-代数定义是交换乘法＋次数 $1-n$ 的 Poisson 括号（p.246–247）。因此 $1$-移位辛的 $T^*[1]M$ 函数括号次数 $-1$，是 $\mathbb P_2$（Gerstenhaber）。$3$-移位辛的 $T^*[3](\mathrm{pt}/G^\vee)$ 括号次数 $-3$，是 $\mathbb P_4/\mathbb E_4$（p.267 自证）。
- **原书校正**：p.248 紧跟 (14.33) 的句子说“$n$-shifted symplectic 的函数应是 $\mathbb P_n$”。若 $n$ 是辛移位量，应改为 $\mathbb P_{n+1}$；若照字面取 $n=1$ 会得次数 $0$ 的普通 Poisson，与 $\mathrm{HH}^*$ 的次数 $-1$ 矛盾。**终稿对齐：R3 已直接把 p.248 正文的 $\mathbb P_n$ 校为 $\mathbb P_{n+1}$、相应 $\mathbb E_n$ 校为 $\mathbb E_{n+1}$，并附 N14-1 可见注；同源 p.254 的 $\mathbb P_n$ 也直接校为 $\mathbb P_{n+1}$ 并加 N15-0（review_R3_stage2 §3.2）。** 另 $n=1$ 的 $H_*(E_1)$ 是结合操作子，HKR 的光滑交换情形不能外推到任意 $E_1$；此边界保留为审慎说明。

## 为何重要

几乎所有第14–16章的符号移位（$T^*[1]$、$T^*[3]$、$\mathfrak g^{\vee*}[2]$、$\mathbb P_4$、$E_4$）都靠这一套编号；差一位会让第16章的 $M^1$ 被误称“2-移位辛”（C44、C46），也会把 Atiyah 类放进错误的负次数（C41）。这是最值得在讨论班白板重算的约定。

## 前置

微分形式/多向量场与外代数、Hochschild 上同调定义、分次交换与 Gerstenhaber 括号；C39。若只求计算，记“向量场生成元次数 $+1$，括号次数 $-1$，所以是 $\mathbb P_2$”。

## 常见混淆

- **把 $\operatorname{Sym}T[-1]$ 写成 $\operatorname{Sym}T[1]$。** 后者生成元在次数 $-1$，不但不是 $\mathrm{HH}^*$ 的正分次，也不能把向量场送到 $\operatorname{Ext}^1$（C41）。
- **把 $[2]$ 在上同调移位中当“2-移位辛”。** 如 $\mathfrak g^{\vee*}[2]/G^\vee$ 的 $[2]$ 只是 $\mathfrak g^{\vee*}$ 的 cohomological shift；其辛移位实际为 $3$，见 $T^*[3](\mathrm{pt}/G^\vee)$（C44、C46）。
- **把 $\mathbb P_n$ 下标与辛移位量混。** 定义是括号次数 $1-n$，通式“$k$-shifted ⇒ $\mathbb P_{k+1}$”；例外/低维边界应单独检查，不能机械外推。

## 讨论题

直接由 $\operatorname{Sym}T[-1]$ 的次数约定验证：它对 $\mathrm{HH}^*$ 的 degree $+1$ 生成元给出 Gerstenhaber 括号次数 $-1$。若把定义改成“次数 $+k$ 的括号”，$\mathbb P$ 下标应怎样调整？为什么 $T^*[1]M$ 不是普通辛流形（$0$-shifted）？以 $M=\mathrm{pt}$ 或 $G=S^1$ 做最小校验。

相关卡：C23、C31、C39、C41、C42、C44、C46。
