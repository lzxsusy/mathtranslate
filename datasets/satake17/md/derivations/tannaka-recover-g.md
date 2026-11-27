# 用 Tannaka 重构认出 $G^\vee$

> `satake17/deriv/tannaka-recover-g` · 轨道 D · Tannakian 重构 · 状态 dev · 6 步

> **要回答的问题**：为什么由 $\mathrm{Sat}_G$ 重构出的群 $\widetilde G$ 必定同构于 Langlands 对偶群 $G^\vee$？

## 一句话

从 $\mathrm{Sat}_G$ 的中性 Tannakian 结构与纤维函子 $\omega=H^\bullet$ 出发，经 Tannaka 重构得 $\widetilde G=\mathrm{Aut}^\otimes(\omega)$，再用半单性、张量生成元、Borel–环面塔与 MV 定理把它逐条认成 Langlands 对偶 $G^\vee$。

## 目标

把 §12 的命题 12.1–12.7、12.8、12.10、推论 12.11 与引理 12.13 串成「$\widetilde G\cong G^\vee$」的可检查推导链，并说明每一步用掉了 $\mathrm{Sat}_G$ 的哪条性质。

## 前提

- $\mathrm{Sat}_G:=\mathrm{P}_{L^+G}(\mathrm{Gr}_G)$，$\mathrm{Gr}_G=LG/L^+G$；卷积 $\star$、单位 $\mathbf 1=IC_{e_0}$、纤维函子 $\omega=H^\bullet(\mathrm{Gr}_G;-)$。
- $\widetilde G:=\mathrm{Aut}^\otimes(\omega)$；Tannaka 重构（定理 7.1）给 $\mathrm{Sat}_G\simeq\Rep\widetilde G$。
- $T\subset B\subset G$，$b:\mathrm{Gr}_B\to\mathrm{Gr}_G$、$t:\mathrm{Gr}_B\to\mathrm{Gr}_T$；$L^+G$ 作用的轨道 $\mathrm{Gr}_\mu:=L^+G\cdot t^\mu L^+G$（$\mu\in X_*(T)^+$）称 Schubert 胞腔，$\mathrm{Gr}_{\le\mu}:=\coprod_{\lambda\le\mu}\mathrm{Gr}_\lambda$。

## 推导链

| # | 步骤 | 为什么 | 出处 | 可信度 |
|---|---|---|---|---|
| 1 | $\mathrm{Sat}_G$ 半单，且单对象恰为 $IC_\mu$（$\mu\in X_*(T)^+$）：$\mathrm{Gr}_\mu$ 是 étale 单连通的（引理 12.2），故其上的局部系统常值，$IC_\mu=j_{!\mathbb Q}$。 | 半单性是后续「$\widetilde G$ 约化」「$\omega$ 正合」「存在张量生成元」全部论证的前提；没有它，重构出的只是某个代数群。 | `A p.32` | A·原文明确写了 |
| 2 | $\omega=H^\bullet$ 是加性、正合、忠实的（命题 12.3）：正合由半单性；忠实只需 $\omega(IC_\mu)\ne0$，而后者由分解定理给出——$IC(\mathbb P^n)$ 是 $f_*IC(X)$ 的直和项，故其上同调非零。 | 正合忠实正是 Tannaka 重构的假设；这一步把「几何上的非零」翻译成「范畴上的忠实」，是整条推导里唯一用到分解定理的地方。 | `A p.32` | A·原文明确写了 |
| 3 | $(\mathrm{Sat}_G,\star,\omega)$ 是中性 Tannakian 范畴（命题 12.4）：单位 $\mathbf 1=IC_{e_0}$ 满足 $\omega(\mathbf 1)\cong\mathbb C$，刚性与对称幺半来自卷积的性质。于是 $\mathrm{Sat}_G\simeq\Rep\widetilde G$ 对某个代数群 $\widetilde G=\mathrm{Aut}^\otimes(\omega)$ 成立。 | 这是重构定理的直接产物：$\widetilde G$ 的定义在此刻才落地，往后所有命题都是关于它的性质。 | `A p.33` | A·原文明确写了 |
| 4 | $\widetilde G$ 是代数、连通、约化的（命题 12.5–12.7）：代数性由 $\mathrm{Sat}_G$ 有张量生成元（支配余权 $\lambda_i$ 生成 $X_*(T)$，$m\|_{\mathrm{Gr}_{\le\lambda}}$ 双有理，分解定理使 $IC_\lambda$ 成为卷积的直和项）；连通性由 $\oplus$-闭子范畴的生成元 $IC_{k\mu}$；约化性由半单性（定理 9.8 的方向：$\Rep\widetilde G$ 半单 ⇒ $\widetilde G$ 约化）。 | 这三条把 $\widetilde G$ 锁进「约化群」类；剩下的工作只是证明其根系数据与 $G$ 的对偶一致。 | `A p.33` | A·原文明确写了 |
| 5 | 用 Borel–环面塔重写 $\omega$：$\omega\cong(\text{遗忘})\circ t_!b^*$（命题 12.10），其中 $\mathrm{Sat}_T\simeq\Vect_{X_*(T)}$（命题 12.8，用 $(\mathrm{Gr}_T)_{\mathrm{red}}\cong X_*(T)$）；由此 $\widetilde T\cong T^\vee$ 且是 $\widetilde G$ 的极大环面（推论 12.11）：$\dim\widetilde T=\mathrm{rank}\,G=\mathrm{tr.deg}(\mathbb Q(K_0(\Rep\widetilde G)/\mathbb Q))=\mathrm{rank}\,\widetilde G$。 | 这一步把「$\widetilde G$ 的环面」钉成「$G$ 的对偶环面」；$\phi:\widetilde T\cong T^\vee\hookrightarrow\widetilde G$ 是把两个群联系起来的第一根钉子。 | `A p.33` | A·原文明确写了 |
| 6 | 用 Mirković–Vilonen 定理（定理 12.12）定最高权：对 $\lambda\in X_*(T)^+$，$V:=H^\bullet(\mathrm{Gr}_G;IC_\lambda)$ 不可约，且 $\arg\max_{\mu\in\mathrm{wt}(V)}\langle2\rho,\mu\rangle=\lambda$（引理 12.13），故 $X^*(\widetilde T)\cong X_*(T)^+$：$\widetilde G$ 的支配权恰是 $G$ 的支配余权。 | 约化群由根系数据（环面 + 支配权/最高权）决定；$\widetilde T\cong T^\vee$ 与 $X^*(\widetilde T)\cong X_*(T)^+$ 同时成立即给出根系数据同构，从而 $\widetilde G\cong G^\vee$。 | `A p.34` | A·原文明确写了 |

## 结论

$\widetilde G=\mathrm{Aut}^\otimes(H^\bullet)$ 是约化群，$\widetilde T\cong T^\vee$ 是其极大环面，且 $X^*(\widetilde T)\cong X_*(T)^+$；由约化群由根系数据决定得 $\widetilde G\cong G^\vee$。合起来：$\mathrm{Sat}_G\simeq\Rep(G^\vee)$，且纤维函子 $H^\bullet$ 对应遗忘函子——这就是几何 Satake 定理（定理 1.1）的证明骨架。

## 缺口

- 命题 12.1 的证明原文只写「对所有余特征标 $\mu,\nu$，$\mathrm{Ext}^1(IC_\mu,IC_\nu)=0$ 是一个关于反常层与同调代数的有趣论证，我们没有展开」；本卡未补这个计算（需要对 Schubert 簇的奇点与 $\mathrm{Gr}_\mu$ 的 étale 单连通性做实质工作）。
- 命题 12.5 中「$\lambda=k_1\lambda_1+\dots+k_n\lambda_n$、$m|_{\mathrm{Gr}_{\le\lambda}}$ 双有理 ⇒ $IC_\lambda$ 是卷积的直和项」原文只给一句话；本卡按分解定理补成 B 级论述，但未验证 $k_i<0$ 时 $\mathrm{Gr}_{\le\lambda}$ 的选取。
- 最后一步用的是标准事实「特征 $0$ 上约化群由根系数据决定」，原文只以引理 12.13 收尾，未显式陈述根系数据同构；本卡把这一步写出来，但其证明属外部结果（C 级）。
- 命题 12.8 的 $(\mathrm{Gr}_T)_{\mathrm{red}}\cong X_*(T)$ 原文脚注 37 只说明「$\mathrm{Gr}_T$ 是交换群的双陪集，故有群结构」，未展开约化与群同构的细节。

## 最容易讲错的地方

- $\widetilde G$ 依赖 $\omega$：Tannaka 重构只说「存在」，本推导把 $\omega$ 取成 $H^\bullet$ 才得到 $G^\vee$；换纤维函子得到同构但不同的群（$\pi_1^{\mathrm{Tan}}$ 的记号总伴随选定的 $\omega$）。
- 推论 12.11 的维数论证用 $\mathrm{rank}\,\widetilde G=\mathrm{tr.deg}(\mathbb Q(K_0(\Rep\widetilde G)/\mathbb Q))$；这依赖 $\Rep\widetilde G$ 的张量结构（$K_0$ 是环），不能只把它当 abelian 范畴的 Grothendieck 群。
- 定理 12.12 的配对 $(2\rho,\nu)$ 是 $X^*(T)\times X_*(T)\to\mathbb Z$：$\nu$ 是余权、$2\rho$ 是权；方向搞反会让 $\arg\max$ 取错，进而把最高权认成最低权。
- 底本 p.33 脚注 35 对 $e_0$（最小余特征标）标注「couldn't read this part of the board; this is a guess and feels sketchy」；单位元的刻画应以 $\omega(\mathbf 1)\cong\mathbb C$ 为准，不要依赖该脚注。

## 相关卡

[Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [中性 Tannakian 范畴](../concepts/tannakian-category.md) · [Langlands 对偶群](../concepts/langlands-dual-group.md) · [Mirković–Vilonen：$H^\bullet_c(S_\nu;IC_\mu)$ 的集中与分支计数](../derivations/mv-homology.md)

## 出处（印刷页）

- A p.32（A p.32）
- A p.32–33（A p.32–33）
- A p.33（A p.33）
- A p.34（A p.34）

> 说明：据底本 pp.32–34（§12 命题 12.1–12.13、定理 12.12）改写；MV 定理的计算细节见 `satake17/deriv/mv-homology`，本卡只取它的两条定量结论（集中度与最高权）。
