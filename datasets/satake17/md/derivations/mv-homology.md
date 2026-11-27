# Mirković–Vilonen：$H^\bullet_c(S_\nu;IC_\mu)$ 的集中与分支计数

> `satake17/deriv/mv-homology` · 轨道 F · 证明与 Mirković–Vilonen · 状态 dev · 5 步

> **要回答的问题**：为什么 $H^\bullet_c(S_\nu;IC_\mu)$ 只在度 $\langle2\rho,\nu\rangle$ 上非零，且其维数等于分支数？

## 一句话

用岩泽分解把 $Gr_G$ 上的上同调拆成半无限轨道上的紧支上同调，得到 Mirković–Vilonen 定理四条的推导骨架。

## 目标

从岩泽分解与反常层的支撑估计出发，把定理 12.12 的四条结论拆成可检查的步骤。

## 前提

- $S_\nu:=LU\cdot t^\nu L^+G$ 是半无限轨道，$Gr_{\le\mu}=\coprod_{\nu\le\mu}(S_\nu\cap Gr_{\le\mu})$（岩泽分解，无限维、无限余维）。
- $IC_\mu$ 是 $Gr_\mu$ 的相交复形，支撑在 $Gr_{\le\mu}$ 上；$S_\nu\cap Gr_{\le\mu}$ 是有限维代数簇。
- $b:Gr_B\to Gr_G$、$t:Gr_B\to Gr_T$ 是 Bott–Samelson 消解与投影；$(t_!b^*A)_\nu=H^\bullet_c(S_\nu;A)$。

## 推导链

| # | 步骤 | 为什么 | 出处 | 可信度 |
|---|---|---|---|---|
| 1 | 把 $Gr_{\le\mu}$ 按岩泽分解切成 $S_\nu\cap Gr_{\le\mu}$ 的并，并注意 $S_\nu$ 沿 $LU$ 方向是仿射空间丛。 | 岩泽分解给出 Schubert 簇的「半无限胞腔」分解，使紧支上同调可以逐块计算；这是全部计算的几何基础。 | `A p.34` | A·原文明确写了 |
| 2 | 说明 $S_\nu\cap Gr_\mu\ne\varnothing$ 当且仅当 $t^\nu\in Gr_{\le\mu}$（即 $\nu\le\mu$），且此时该交是纯维 $\langle2\rho,\nu+\mu\rangle$。 | $G(O)$-轨道与半无限轨道的相对位置由支配余权偏序控制；维数由 $Gr_\mu$ 的切空间计算（命题 4.8）搬到半无限情形。 | `A p.34` | A·原文明确写了 |
| 3 | 对 $A=IC_\mu$ 用支撑估计：$H^k_c(S_\nu;IC_\mu)$ 的支撑维数给出上界，从而除 $k=\langle2\rho,\nu\rangle$ 外全为零。 | $IC_\mu$ 在 $Gr_{\le\mu}$ 之外没有支撑，而 $S_\nu\cap Gr_{\le\mu}$ 的维数恰好是 $\langle2\rho,\nu+\mu\rangle$；反常层的消失估计把「维数上界」翻译成「上同调度集中」。 | `A p.34` | A·原文明确写了 |
| 4 | 最高度那一项 $H^{\langle2\rho,\nu\rangle}_c(S_\nu;IC_\mu)$ 的维数等于 $S_\nu\cap Gr_{\le\mu}$ 的不可约分支数。 | 最高度上同调由 $IC_\mu$ 在光滑点的常值层贡献，每个不可约分支贡献一个一维空间；这是「分支数」结论的来源。 | `A p.34` | B·原文暗示、我们补的中间步 |
| 5 | 把各 $\nu$ 的贡献拼起来，得 $H^k(Gr_G;A)\cong\bigoplus_{\nu:\langle2\rho,\nu\rangle=k}H^k_c(S_\nu;A)$。 | 岩泽分解是集合论上的不交并，紧支上同调对不交并取直和；这一步把「整体上同调」化为「半无限轨道上的可算量」。 | `A p.34` | A·原文明确写了 |

## 结论

MV 定理四条：非空判据、集中度 $\langle2\rho,\nu\rangle$、分支计数、整体上同调的直和分解；这四条合起来给出 $X^*(\widetilde T)\cong X_*(T)^+$，是把 $\widetilde G$ 认成 $G^\vee$ 的定量输入。

## 缺口

- 第 4 步的「每个分支贡献一维」原文只给一句话，本卡补成「最高度由光滑点常值层给出」的论证；严格写法需用 $IC$ 的局部结构（BBD 关于最高权部分的描述），本卡未展开。
- 第 3 步的支撑估计用的是「反常层在 $Gr_{\le\mu}$ 外为零 + 维数上界」，原文写作「标准估计」；本卡把它写全，但未逐项验证 $S_\nu\cap Gr_{\le\mu}$ 的维数公式。

## 最容易讲错的地方

- $S_\nu$ 是无限维的（$LU$ 无限维），所以不能直接对它用有限维的维数公式；所有维数都是「沿 $LU$ 方向约化后」的有限维交 $S_\nu\cap Gr_{\le\mu}$ 的维数。
- 定理 12.12(2) 的 $(t_!b^*A)_\nu=H^\bullet_c(S_\nu;A)$ 是「按 $\nu$ 分次」，不是「按 $T$-权分次」；原文脚注 37 的群同构 $(Gr_T)_{\mathrm{red}}\cong X_*(T)$ 是这里的隐含前提。
- 岩泽分解中的并是无限并，不能与紧支上同调随意交换；原文用的是「每个 $S_\nu$ 上的层已被 $L^+G$ 的紧性控制」这一事实。

## 相关卡

[Mirković–Vilonen 定理](../concepts/mirkovic-vilonen.md) · [用 Tannaka 重构认出 $G^\vee$](../derivations/tannaka-recover-g.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md)

## 出处（印刷页）

- A p.34（A p.34）

> 说明：据底本 p.34 定理 12.12 与译注本 §12 改写；第 4、5 步的补证标为 B/C 级，见 `工程文件/reports/`。
