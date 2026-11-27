# 岩泽分解作为分层

> `satake17/deriv/iwasawa-stratification` · 轨道 F · 证明与 Mirković–Vilonen · 状态 dev · 6 步

> **要回答的问题**：为什么把 $\mathrm{Gr}_{\le\mu}$ 按半无限轨道切开之后，纤维函子就变成「按 $\nu$ 分次取紧支上同调」？

## 一句话

岩泽分解把 $\mathrm{Gr}_{\le\mu}$ 写成半无限轨道 $S_\nu=LU\cdot t^\nu L^+G$ 的不交并；本卡说明它为何是另一类几何，并据此把 $\omega$ 重解为按 $\nu$ 分次取紧支上同调。

## 目标

用岩泽分层把 $\omega=H^\bullet(\mathrm{Gr}_G;-)$ 分解成各 $H^\bullet_c(S_\nu;-)$，为 MV 定理与 $\widetilde T\cong T^\vee$ 提供几何基础。

## 前提

- $T\subset B\subset G$，$U$ 为 $B$ 的单能根；$b\colon\mathrm{Gr}_B\to\mathrm{Gr}_G$、$t\colon\mathrm{Gr}_B\to\mathrm{Gr}_T$。
- $S_\nu:=LU\cdot t^\nu L^+G$（$\nu\in X_*(T)$），$\mathrm{Gr}_{\le\mu}=\coprod_{\nu\le\mu}(S_\nu\cap\mathrm{Gr}_{\le\mu})$ 为岩泽分层。
- $\omega$ 重解为 $\mathrm{Sat}_G\xrightarrow{b^*}\mathrm{Sat}_B\xrightarrow{t_!}\mathrm{Sat}_T\simeq\mathrm{Vect}^{X_*(T)}\xrightarrow{\text{forget}}\mathrm{Vect}$，即 (12.9)。

## 推导链

| # | 步骤 | 为什么 | 出处 | 可信度 |
|---|---|---|---|---|
| 1 | 把 $\mathrm{Gr}_{\le\mu}$ 按岩泽分解切成半无限轨道的交：$\mathrm{Gr}_{\le\mu}=\coprod_{\nu\le\mu}(S_\nu\cap\mathrm{Gr}_{\le\mu})$，每一块是有限维代数簇。 | 岩泽分解给出集合论不交并，故紧支上同调可按块取直和；这是所有计算的几何基础。 | `A p.34` | A·原文明确写了 |
| 2 | 指标由支配序控制：$S_\nu\cap\mathrm{Gr}_\mu\neq\varnothing$ 当且仅当 $t^\nu\in\mathrm{Gr}_{\le\mu}$（即 $\nu\le\mu$），此时 $\dim(S_\nu\cap\mathrm{Gr}_{\le\mu})=\langle2\rho,\nu+\mu\rangle$。 | $L^+G$-轨道与半无限轨道的相对位置由 $t^\nu$ 落在哪个 Schubert 簇决定；维数由切空间计算给出（命题 4.8 的半无限版本）。 | `A p.34` | A·原文明确写了 |
| 3 | 注意这是与 Schubert 胞腔完全不同的几何：$S_\nu$ 沿 $LU$ 方向无限维、沿 $U^-$ 方向无限余维，不能沿用 §4 的「几乎有限维」维数计算。 | 正因为无限维，才需要 MV 的支撑估计（而不是通常的 Schubert 簇维数公式）来得到集中度。 | `A p.34` | A·原文明确写了 |
| 4 | 逐块算：$(t_!b^*\mathcal{A})_\nu=H^\bullet_c(S_\nu;\mathcal{A})$，且由 MV 定理它集中在度 $\langle2\rho,\nu\rangle$。 | $t_!$ 按 $\nu$ 分次正是「沿 $S_\nu$ 取紧支上同调」；集中度是把 §5 的支撑估计搬到半无限情形，这一步借用了定理 12.12。 | `A p.34` | A·原文明确写了 |
| 5 | 拼回整体：$H^k(\mathrm{Gr}_G;\mathcal{A})\cong\bigoplus_{\langle2\rho,\nu\rangle=k}H^k_c(S_\nu;\mathcal{A})$，故 $\omega$ 与 $\mathrm{Sat}_T\simeq\mathrm{Vect}^{X_*(T)}$ 的分次结构对齐。 | 不交并上的紧支上同调取直和；分次与 $\nu$ 的配对值一致，故 (12.9) 的复合就是 $\omega$。 | `A p.34` | A·原文明确写了 |
| 6 | 由此 12.10 成立、12.11 给出 $\widetilde T\cong T^\vee\hookrightarrow\widetilde G$ 为极大环面：$\lambda\in X^*(\widetilde T)=X_*(T)$ 至少在 $L_\mu=H^\bullet(\mathrm{Gr}_G;IC_\mu)$ 中出现一次，且 $\dim\widetilde T=\operatorname{rank}G=\operatorname{rank}\widetilde G$。 | 单射性由「$\lambda$ 出现在某个 $L_\mu$ 中」给出；极大性由秩相等，而 $\operatorname{rank}\widetilde G=\operatorname{tr.deg}(\mathbb{Q}(K_0(\mathrm{Rep}\,\widetilde G)/\mathbb{Q}))=\operatorname{rank}_{\mathbb{Z}}X_*(T)$。 | `A p.34` | A·原文明确写了 |

## 结论

岩泽分层把 $\mathrm{Gr}_{\le\mu}$ 换成半无限轨道上的可算并，MV 定理在其上给出 $\omega$ 的分次刻画；于是 $\widetilde T\cong T^\vee$、$X^*(\widetilde T)\cong X_*(T)^+$，最终 $\widetilde G\cong G^\vee$。

## 缺口

- 第 2 步的维数公式与第 4 步的集中度原文只陈述（引 MV 定理 12.12），未给证明；严格化需 MV 原文「$S_\nu$ 沿 $LU$ 是仿射空间丛」的论证，骨架见 satake17/deriv/mv-homology。
- 第 6 步的 $\dim\widetilde T=\operatorname{rank}G$ 与 $\operatorname{rank}\widetilde G$ 的比较原文只给结论（12.11 证明），本卡未展开 $K_0$ 的超越次数计算。
- 第 3 步「无限维、无限余维」的对比是原文一句评论的展开（B 级），未逐项验证 $U^-$ 方向的余维。

## 最容易讲错的地方

- 这里的「岩泽分解」是 $\mathrm{Gr}$ 按半无限轨道的分层，不是群论里的 $G=KAN$；底本借名，不要按紧群分解理解。
- $\nu$ 取遍 $X_*(T)$（所有余权），只有 $\mu\in X_*(T)^+$ 才给 Schubert 簇 $\mathrm{Gr}_\mu$；两者不要混。
- $S_\nu$ 无限维且无限余维，不能对它用有限维维数公式；维数说的是有限维交 $S_\nu\cap\mathrm{Gr}_{\le\mu}$。
- 维数 $\langle2\rho,\nu+\mu\rangle$ 与集中度 $\langle2\rho,\nu\rangle$ 差一个 $\langle2\rho,\mu\rangle$，抄公式时最容易混。

## 相关卡

[Mirković–Vilonen：$H^\bullet_c(S_\nu;IC_\mu)$ 的集中与分支计数](../derivations/mv-homology.md) · [Mirković–Vilonen 定理](../concepts/mirkovic-vilonen.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [用 Tannaka 重构认出 $G^\vee$](../derivations/tannaka-recover-g.md)

## 出处（印刷页）

- A p.34（A p.34）

> 说明：按底本 p.34 岩泽分层一段、(12.9)、MV 定理 12.12 与推论 12.11 证明重排；第 3 步的对比与第 5 步的直和解释为本卡展开（B 级），第 2、4 步的定量内容一律归到 MV 定理，未另证。
