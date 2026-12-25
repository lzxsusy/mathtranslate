---
id: C35
title: "函数域非分歧 Langlands：已证的谱分解因子化，与仍未证的本征层识别"
type: "猜想"
sources:
  - "PDF pp.223–225，(13.8)–(13.19)，Question 8–9，Conjecture 1"
  - "PDF p.227，Remark 92，(13.29)–(13.30)"
related: [C30, C33, C37, C38, C49, C51]
status: "已核；V. Lafforgue 因子化是定理，Conjecture 1 的 ω-识别仍开放"
---

# C35｜函数域非分歧 Langlands：已证的谱分解因子化，与仍未证的本征层识别

## 一句话

对函数域 $C/\mathbb F_q$，经典 Satake 给 $\bigotimes'_{x\in C}|\operatorname{Rep}(G^\vee)|$ 作用在自守函数 $\operatorname{Aut}_C=\operatorname{Func}(\operatorname{Bun}_G(C))$ 上；V. Lafforgue 证明该作用沿 $\operatorname{Loc}_{G^\vee}(C)$ 谱分解（sheafifies），但精确识别为对偶化层 $\operatorname{Aut}_C\simeq\omega(\operatorname{Loc}_{G^\vee}(C))$ 是 Conjecture 1，仍开放。

## 精确内容

- 自守侧：Weil 描述 (13.8)–(13.9) 给 $\operatorname{Bun}_G(C)$ 每点局部对称，$\operatorname{Aut}_C$ 带全局 Hecke 代数作用 $\bigotimes'_{x\in C}|\operatorname{Rep}(G^\vee)|$（(13.10)–(13.11)）。谱侧：$\operatorname{Loc}_{G^\vee}(C)=\{\operatorname{Gal}(F)\to G^\vee\}/G^\vee$（应用 Weil 群/带 Frobenius 的参数，p.223 (13.12)），每个 $x$ 有 $\rho\mapsto\rho(F_x)$，对偶给 $\mathcal O(G^\vee/\!/G^\vee)=|\operatorname{Rep}(G^\vee)|\to\mathcal O(\operatorname{Loc}_{G^\vee}(C))$，即 Wilson 线函数（(13.13)–(13.17)）。
- 先问作用是否“内聚”为整体对象的拉回：$\operatorname{Aut}_C$ 是否沿 $\operatorname{Loc}_{G^\vee}(C)$ 分层（Question 9）。作者答：**是**，这是 Langlands 对应的“自守→Galois”方向，由 Vincent Lafforgue 证明；并有 AGK+ 的更抽象证明（p.225）。带分歧级别 $K_S$ 时，$\operatorname{Aut}_{C,S}$ 在 $S$ 外同样沿 $\operatorname{Loc}_{G^\vee}(C\setminus S)$ 分层，也是 V. Lafforgue 定理（p.227 (13.29)–(13.30)）。
- 但“纤维是哪个层”未知；**Conjecture 1（p.225 (13.19)）** 猜
  $$\boxed{\operatorname{Aut}_C\simeq\omega(\operatorname{Loc}_{G^\vee}(C))}$$
  作为 $\operatorname{Loc}_{G^\vee}(C)$ 上的层，其中 $\omega$ 是对偶化层（而非结构层 $\mathcal O$），反映 $\mathrm{IndCoh}$ 与 $\operatorname{QC}$ 的差别。作者明确说这仍开放。
- 分歧处 $S$ 的行为未定；要真正识别需要局部 Langlands（C38）。注意这与 C30 的“朴素几何等价为假”一致：这里的对象是函数层/自守表示，不是把 $\operatorname{Shv}(\operatorname{Bun}_G)$ 直接等同 $\operatorname{QC}(\operatorname{Loc})$。

## 为何重要

这是课程中“整体函数域 Langlands 已证到什么程度”的最精确坐标：**因子化（automorphic→Galois 方向，谱分解存在）是定理；具体纤维/对偶化层识别仍是猜想**。它也是第17章用 Hecke 本征函数构造 $L$-函数、周期—$L$ 猜想的整体背景。

## 前置

C33 的经典 Satake/表示环；C30 的几何因子化；局部系统叠与对偶化层 $\omega$ 的基本概念。Weil 群与 $\ell$-进/$\mathbb Q_\ell$ 系数只需接受其存在，不要求证明。

## 常见混淆

- **把 V. Lafforgue 的定理说成 Conjecture 1。** 前者只保证“存在谱分解/沿底叠的 sheaf of categories/vector spaces”，后者要求识别该 sheaf 为 $\omega$；Remark 92 明说“我们其实不知道它是什么层”。
- **把 $\omega$ 当普通的全纯体积形式或结构层。** $\omega$ 是 Grothendieck 对偶化层，选择它相当于谱侧用 $\mathrm{IndCoh}$ 型的“体积/分布”而非函数；不要把 $\mathcal O$ 换成 $\omega$ 当作小修饰。
- **把非分歧结果直接推到数域。** 作者在 p.227 紧接着说数域版本“同样答案不对”：数域缺少函数域的整体 Frobenius/曲线几何，需 Langlands 群（C36）。

## 讨论题

为什么 $\operatorname{Aut}_C$ 与 $\mathcal O(\operatorname{Loc})$ 都有同一个巨大 Hecke 代数作用，却仍不足以推出二者相等？$\omega$ 与 $\mathcal O$ 的差别在奇异点/稳定子处为何关键？若只关心非分歧处，局部 $L$-因子由哪些 Frobenius 共轭类决定（接 C37）？

相关卡：C30、C33、C37、C38、C49、C51。
