# Mirković–Vilonen 定理

> `satake17/concept/mirkovic-vilonen` · 轨道 F · 证明与 Mirković–Vilonen · 状态 dev

> **先自测**：为什么 $H^\bullet_c(S_\nu;\mathcal{A})$ 只在度 $\langle2\rho,\nu\rangle$ 上非零，且最高度维数等于分支数？

## 一句话

用岩泽分解 $S_\nu=LU\cdot t^\nu L^+G$ 把 $H^k(\mathrm{Gr}_G;\mathcal{A})$ 拆成半无限轨道上的紧支上同调，给出非空判据、集中度、分支计数与整体分解四条结论。

## 定义

设 $\mu\in X_*(T)^+$、$\nu\in X_*(T)$，$S_\nu:=LU\cdot t^\nu L^+G$，$b\colon\mathrm{Gr}_B\to\mathrm{Gr}_G$ 与 $t\colon\mathrm{Gr}_B\to\mathrm{Gr}_T$ 为 Bott–Samelson 消解与投影。定理 12.12 断言：(1) $S_\nu\cap\mathrm{Gr}_\mu\neq\varnothing$ 当且仅当 $t^\nu\in\mathrm{Gr}_{\le\mu}$，且此时 $S_\nu\cap\mathrm{Gr}_{\le\mu}$ 纯维 $\langle2\rho,\nu+\mu\rangle$；(2) 对 $\mathcal{A}\in\mathrm{Sat}_G$，$(t_!b^*\mathcal{A})_\nu=H^\bullet_c(S_\nu;\mathcal{A})$ 且集中在度 $\langle2\rho,\nu\rangle$；(3) $\dim H^{\langle2\rho,\nu\rangle}_c(S_\nu;IC_\mu)$ 等于 $S_\nu\cap\mathrm{Gr}_{\le\mu}$ 的不可约分支数；(4) $H^k(\mathrm{Gr}_G;\mathcal{A})\cong\bigoplus_{\langle2\rho,\nu\rangle=k}H^k_c(S_\nu;\mathcal{A})$。

**记号**：$\langle\cdot,\cdot\rangle$ 是 $X^*(T)\times X_*(T)$ 的配对；$\rho$ 是正根半和；$IC_\mu=j^\mu_{!*}\mathbb{C}$。

## 要点（为什么需要它）

1. 岩泽分层：$\mathrm{Gr}_{\le\mu}=\coprod_{\nu\le\mu}(S_\nu\cap\mathrm{Gr}_{\le\mu})$，$S_\nu=LU\cdot t^\nu L^+G$；这些轨道既无限维又无限余维，与之前「几乎有限维」的 Schubert 胞腔几何完全不同。
2. 四条结论各管一件事：非空判据与维数、上同调集中、最高度=分支数、整体上同调按 $\langle2\rho,\nu\rangle$ 直和分解。
3. 用途：给出 $X^*(\widetilde T)\cong X_*(T)^+$，从而把 Tannaka 重构出的 $\widetilde G$ 认成 $G^\vee$（推论 12.11、引理 12.13）。
4. (4) 的整体分解说明纤维函子 $\omega$ 就是「按 $\nu$ 分次取紧支上同调」，这正是 MV 定理「刻画纤维函子」的意思。
5. 证明用 Bott–Samelson 消解 $b\colon\mathrm{Gr}_B\to\mathrm{Gr}_G$ 与 $t\colon\mathrm{Gr}_B\to\mathrm{Gr}_T$ 把问题搬到 $S_\nu$ 上，骨架见推导卡 mv-homology。

## 核心公式

$$
S_\nu:=LU\cdot t^\nu L^+G,\qquad \mathrm{Gr}_{\le\mu}=\coprod_{\nu\le\mu}\bigl(S_\nu\cap\mathrm{Gr}_{\le\mu}\bigr)(t_!b^*\mathcal{A})_\nu=H^\bullet_c(S_\nu;\mathcal{A}),\qquad \text{集中在度}\ \langle2\rho,\nu\rangleH^k(\mathrm{Gr}_G;\mathcal{A})\cong\bigoplus_{\substack{\nu\in X_*(T)\\ \langle2\rho,\nu\rangle=k}}H^k_c(S_\nu;\mathcal{A})
$$

$$
(t_!b^*\mathcal{A})_\nu=H^\bullet_c(S_\nu;\mathcal{A}),\qquad \text{集中在度}\ \langle2\rho,\nu\rangle
$$

$$
H^k(\mathrm{Gr}_G;\mathcal{A})\cong\bigoplus_{\substack{\nu\in X_*(T)\\ \langle2\rho,\nu\rangle=k}}H^k_c(S_\nu;\mathcal{A})
$$

## 定理与证明（或缺口）

### Mirković–Vilonen 定理（定理 12.12）

设 $\mu\in X_*(T)^+$、$\nu\in X_*(T)$，则定理 12.12 的四条成立：非空判据与 $\langle2\rho,\nu+\mu\rangle$ 维数、$(t_!b^*\mathcal{A})_\nu=H^\bullet_c(S_\nu;\mathcal{A})$ 集中于 $\langle2\rho,\nu\rangle$、最高度维数等于分支数、整体上同调按 $\langle2\rho,\nu\rangle$ 直和分解。

> 证明状态：**cited**。原文只陈述四条，证明在 Mirković–Vilonen, Ann. of Math. 166 (2007)；本讲把它当黑箱使用。推导骨架见 satake17/deriv/mv-homology。

出处：`A p.34`

## 常见误解

- 两个量差一个 $\langle2\rho,\mu\rangle$：维数是 $\langle2\rho,\nu+\mu\rangle$（含 $\mu$），集中度是 $\langle2\rho,\nu\rangle$（只含 $\nu$），抄公式时最容易混。
- $S_\nu$ 无限维、无限余维，不能对它直接用有限维维数公式；所有维数说的都是有限维交 $S_\nu\cap\mathrm{Gr}_{\le\mu}$。
- (1) 的判据是 $t^\nu\in\mathrm{Gr}_{\le\mu}$（等价于 $\nu\le\mu$），不是「$S_\nu\cap\mathrm{Gr}_\mu\neq\varnothing$ 的维数条件」。
- $2\rho$ 在这里同时是 $X^*(T)$ 的元素与（在对偶环面下）$X_*(T)$ 的元素；§12 末用它说明 $2\rho$ 关于对偶 Borel $\widetilde B$ 支配，记号不要跟着换。

## 相关卡

[Mirković–Vilonen：$H^\bullet_c(S_\nu;IC_\mu)$ 的集中与分支计数](../derivations/mv-homology.md) · [$\mathrm{Sat}_G$ 的半单性与单对象 $IC_\mu$](../derivations/satake-semisimple.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [反常层](../concepts/perverse-sheaf.md)

## 出处（印刷页）

- A p.34（A p.34）

> 说明：四条陈述据底本 p.34 定理 12.12 逐条改写；「每条各管一件事」的组织与分支计数的解释为本卡整理（B 级），证明一律标 cited，不冒充已证。
