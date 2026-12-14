# a4 分篇笔记：Chaudouard, *Introduction to the (relative) trace formula*

- 作者：Pierre-Henri Chaudouard
- 底本：*The Langlands Program III: Periods, L-Functions, and the Relative Trace Formula*, PSPM 112.3 (2025)
- 印刷页：235–311；PDF 页：248–324（PDF = 印刷 + 13）
- 卡集合：`datasets/sy02-158/cards/` 中所有 `a4-*` 卡（15 concept + 2 derivation）

## 1. 结构图（节号 → 印刷页 → 内容）

| 节号 | 印刷页 | 内容 |
|---|---|---|
| 1. Introduction | 235 | 迹公式背景（Selberg、Langlands、Arthur）；本文从零复习截断、用半稳定性替代约化理论 |
| 1.1 What you will (not) find | 236 | 不讨论高级理论、Kuznetsov 公式、Weil 表示/下降；正文路线图 |
| 1.2 Automorphic representations and distinction | 238 | $L^2([G])$ 的离散/连续、尖点/剩余分解；$H$-区分定义 |
| 1.3 Automorphic kernel | 239 | 右卷积积分核 $K(x,y)=\sum_{\gamma\in G(F)}f(x^{-1}\gamma y)$ 与尖点核 |
| 1.4 Distinguished cuspidal spectrum | 240 | 双积分 $\int_{[H']}\int_{[H]}K_{\mathrm{cusp}}$；相对特征 $J_\pi(f)$ |
| 1.5 Relative trace formula (anisotropic case) | 240 | 各向异性 $G$ 的双余集展开、相对轨道积分、几何/谱侧等式；theta 级数观点；Arthur–Selberg 特例 |
| 1.6 A simple relative trace formula | 244 | 非各向异性时的三类障碍；尖点函数测试限制与 $G^{rss}$ 上的简单几何展开 |
| 2. Semi-stability and partition of adelic classes | 245 | 半稳定性与 adèle 分拆的总体路线 |
| 2.1 Vector bundles on a curve | 245 | 斜率、（半）稳定、Harder–Narasimhan 滤过；$\mathbb P^1$ 情形；群胚质量、扩张群胚质量、Siegel 公式；destabilizing flags 与 Langlands–Arthur 交替和 |
| 2.2 G-torsors on a curve | 250 | $G$-丛、约化、定义 2.2.8.1、Ramanathan 典范约化（存在性、唯一性、正性引理、有限性引理） |
| 2.3 Weil dictionary | 255 | 向量丛/$G$-丛的 adèle 描述；$Bun_G(k)\simeq\lfloor G(F)\backslash X\rfloor$；$F^G$、$F^P$、定理 2.3.5.1、命题 2.3.5.2；质量积分计算 |
| 2.4 Semi-stability of lattices | 259 | 格的定义、次数/斜率、子格、HN 滤过、格版本的 Weil 字典与紧性 |
| 2.5 Semi-stability of adèles | 263 | 好极大紧子群、$T_0$（引理 2.5.2.1）、$(Q,T)$-半稳定、$T$-典范对、$F^G$ 交替和、紧支集与有限体积 |
| 2.6 Relative semi-stability | 267 | 相对半稳定（$E'$ 的 $G$-丛 $E$ 半稳定）；$(GL(m)\times GL(n),GL(m+n))$ 判据；$\theta$-不变子群与相对分拆；$(U(n+1),U(n))$、对角嵌入、$\mathrm{Int}(\varepsilon_n)$ 例 |
| 3. Setting for a relative trace formula | 271 | 函数域相对迹公式的总体设定 |
| 3.1 The problem | 271 | 积分 (3.1.2.1) 的发散性、三对 $(E,E',\theta)$ 的相对稳定性、$a_G=0$ 假设、启发式 (3.1.6.1) |
| 3.2 A modified kernel | 273 | $P$-截断核 $K_P$；修改核 $K^T$；定理 3.2.3.1（$K^T=F^G K$）、紧支/收敛推论；引理 3.2.4.1/3.2.4.3 与证明 |
| 3.3 Behaviour in T and invariance properties | 279 | $\Gamma_P^R$ 分解、$J^{T+T'}$ 的抛物分解、$p^{T,\iota}$ 的指数多项式性、左平移非不变性 |
| 3.4 Geometric expansion | 283 | 分类商 $c:G\to A$、纤维 $G_a$、定理 3.4.2.1 的绝对收敛、粗几何展开（推论 3.4.2.2） |
| 3.5 Spectral expansion | 284 | 尖点数据、Langlands 分解、相对截断算子 $\Lambda^T$、定理 3.5.2.2、命题 3.5.2.4 粗谱展开、截断相对特征（§3.5.3） |
| 3.6 The usual trace formula | 289 | 数域设定；$G=H\times H$ 对角嵌入、$\Phi$、Arthur 通常迹公式；$T$ 多项式性、非不变性；几何项（轨道积分/加权轨道积分/下降）；谱展开 |
| 3.7 Jacquet–Guo trace formula | 293 | $(GL(2n),GL(n)\times GL(n))$；相对抛物子群与 ${}_PW_H$；修改核；指数多项式与非不变常数项；特征多项式分类；粗 Jacquet–Guo 公式；定理 3.7.3.1 |
| 3.8 Jacquet–Rallis trace formula | 296 | 酉群对 $(U(V_{n+1}),U(V_n))$；Zydor 修改核；$\mu_Q$ 与不变分布 $J$；粗公式；$A^{rss}$ 上的全局轨道积分；谱项 |
| Appendix A Notations and basic facts | 300 | A.1 代数群与锥；A.2 组合引理（Langlands 组合引理、$\sigma$、正交正族分拆）；A.3 adèle 与好极大紧子群 |
| Appendix B Weil dictionaries | 305 | 向量丛、$G$-丛、格三张 adèle 字典表 |
| Acknowledgment | 307 | 致谢 |
| References | 307–311 | 文献表 |

## 2. 编号条目清单

（原文第 1 节只有段落编号，无编号定理/定义；以下为 2–4 节及附录的全部编号条目。）

### §2
- Theorem 2.1.4.1（p.246）：向量丛的 Harder–Narasimhan 滤过存在唯一（证明为 sketch）。
- Lemma 2.1.4.2（p.247）：子丛次数有上界。
- Lemma 2.1.10.1（p.249）：destabilizing 子丛只有有限个。
- Lemma 2.1.10.2（p.250）：给定次数的子丛只有有限个。
- Lemma 2.1.10.3（p.250，Langlands–Arthur）：destabilizing flags 的 $(-1)^{\ell-1}$ 求和，半稳定时为 1、否则为 0。
- Definition 2.2.8.1（p.252，Ramanathan）：$G$-丛半稳定定义（$-\deg(E_P)\in{}^{+}\mathfrak a_P$）。
- Remark 2.2.8.2（p.252）：只需对极大抛物子群检验。
- Remark 2.2.8.3（p.252）：$GL(n)$ 情形与向量丛半稳定一致。
- Definition 2.2.8.4（p.252）：$P$-约化 $E_P$ 半稳定指 $M=P/N_P$ 丛半稳定。
- Remark 2.2.8.5（p.252）：等价的 $Q$-约化简单权不等式条件。
- Theorem 2.2.9.1（p.252，Ramanathan）：$G$-丛有唯一标准抛物子群与 $P$-约化，使 $E_P$ 半稳定且 $\deg(E_P)\in\mathfrak a_P^+$。
- Proposition 2.2.10.1（p.253）：用不稳定性次数与极大性刻画典范 $P$-约化。
- Remark 2.2.10.2（p.253）：上述两条件与定理 2.2.9.1 的条件等价。
- Corollary 2.2.10.3（p.253）：满足两条件的 $P$-约化存在。
- Lemma 2.2.11.1（p.254）：$\deg^{B_2}(E)-\deg^{B_1}(E)$ 为正系数简单余根组合。
- Lemma 2.2.13.1（p.255）：次数落在 $T+{}^{+}\mathfrak a_P$ 的 $P$-约化只有有限个。
- Theorem 2.3.5.1（p.257）：$\sum_{B\subset P\subset G}\sum_{\delta}F^P(\delta g)\tau_P(H_P(\delta g))=1$（典范约化的 adèle 分拆）。
- Proposition 2.3.5.2（p.257）：$F^Q$ 的交替和表达式 (2.3.5.1)。
- Lemma 2.4.5.1（p.261）：次数大于 $d$ 的子格只有有限个。
- Definition 2.4.5.2（p.261）：$\mu_{\max}(L)$ 与半稳定格。
- Theorem 2.4.6.1（p.261）：格的 Harder–Narasimhan 滤过存在唯一。
- Lemma 2.4.6.2（p.261）：最大斜率子格中秩最大者唯一。
- Proposition 2.4.7.1（p.262）：格的 Weil 字典：$G(\mathbb Q)\backslash Y$ 闭、$G(\mathbb Q)\backslash Y_d$ 紧。
- Lemma 2.5.2.1（p.263，Arthur）：存在 $T_0\in\mathfrak a_0$（模 $\mathfrak a_G$ 唯一）使 $H_{P_0}(w)=T_0-w\cdot T_0$。
- Definition 2.5.3.1（p.264）：$(Q,T)$-半稳定与 $F^Q(\cdot,T)$。
- Theorem 2.5.3.2（p.264）：$T$-典范对 $(P,\delta)$ 的存在唯一。
- Remark 2.5.3.3（p.264）：分拆 (2.5.3.1)/(2.5.3.2)。
- Lemma 2.5.3.4（p.264）：$H_P(\delta g)$ 有下界/落在平移正锥中的 $\delta$ 有限。
- Remark 2.5.3.5（p.264）：有限集基数估计的文献。
- Lemma 2.5.4.1（p.266）：构造出的 $Y$ 为正交正族。
- Proposition 2.5.5.1（p.266）：$F^G(g,T)$ 的交替和公式 (2.5.5.1)。
- Proposition 2.5.6.1（p.267）：$F^Q(\cdot,T)$ 是紧子集的示性函数。
- Remark 2.5.6.2（p.267）：积分 (2.5.6.1) 有限并恢复有限体积。
- Proposition 2.6.1.1（p.267）：$E_n\oplus E_m$ 的极大斜率子丛与半稳定判据。
- Remark 2.6.3.1（p.269）：与 Zydor 相对分拆的差别（$H_P$ 相对于 $G$ 而非 $H$）。
- Proposition 2.6.3.2（p.269）：$H=G^\theta$ 时 $F^G(y,T)$ 的 $\theta$-不变交替和。

### §3
- Theorem 3.2.3.1（p.274）：修改核 $K^T_f(x,y)=F^G(x,T)K_f(x,y)$。
- Corollary 3.2.3.2（p.274）：$K^T_f$ 在 $[G^\theta]\times[G^\theta]$ 上紧支。
- Corollary 3.2.3.3（p.274）：$J^T(f)$ 的积分绝对收敛。
- Lemma 3.2.4.1（p.275）：$F^1(g,T)\sigma^2_1(H_{P_1}(g)-T)(\varphi(g)-\varphi_{P_1}(g))=0$。
- Remark 3.2.4.2（p.275）：充分正只依赖 $K'$。
- Lemma 3.2.4.3（p.276）：支撑条件与紧集条件推出 $\gamma\in P_1(F)$。
- Lemma 3.2.5.1（p.277）：支撑条件下 $K_P(g,y)=\sum_{\delta\in P_1(F)\backslash P(F)}K_{P_1}(g,\delta y)$。
- Lemma 3.2.5.2（p.278）：$\theta$-不动 $\delta_2$ 求和化为 $P_1$ 项求和。
- Lemma 3.3.1.1（p.279）：$\hat\tau$ 的 $\Gamma$ 分解与局部有限性。
- Theorem 3.4.2.1（p.283）：$\sum_{a\in A(F)}\int_{[H]^2}|K^T_a|<\infty$。
- Corollary 3.4.2.2（p.284）：粗几何展开 $J^T(f)=\sum_{a\in A(F)}J^T_a(f)$。
- Remark 3.5.2.1（p.286）：$\theta=\mathrm{id}$ 时回到 Arthur 截断；与 JLR 混合截断的关系。
- Theorem 3.5.2.2（p.286）：$\Lambda^T\varphi(h)=F^G(h,T)\varphi(h)$。
- Remark 3.5.2.3（p.286）：$h\mapsto\Lambda^T\varphi(h)$ 紧支。
- Proposition 3.5.2.4（p.287）：粗谱展开 $J^T(f)=\sum_{\chi\in X(G)}J^T_\chi(f)$ 与绝对收敛。
- Theorem 3.7.3.1（p.296）：$\sum_\chi\int_{[H]^G\times[H]}|K^T_\chi-\Lambda^T K_\chi|\le c\exp(-r\|T\|)$（引 [CL]）。
- Remark 3.8.2.1（p.297）：$J^{\tilde Q,T,T'}$ 的积分可解释为较低秩修改核的积分。
- Proposition 3.8.2.2（p.297）：$T\mapsto J^T(f)$ 为指数多项式，纯多项式部分 $J(f)$ 为常数。

### 附录
- Lemma A.2.1.1（p.301）：$\tau_P^Q\le\hat\tau_P^Q$、$\tau_P^Q\hat\tau_Q^R\le\hat\tau_P^Q\hat\tau_Q^R\le\hat\tau_P^R$。
- Lemma A.2.1.2（p.302）：矩阵 $\tau,\hat\tau$ 互逆（Langlands 组合引理）。
- Lemma A.2.2.1（p.302）：$\tau_{P_1}^P\hat\tau_P=\sum_{P\subset P_2}\sigma_{P_1}^{P_2}$；$\sigma_{P_1}^{P_1}=0$ 除 $P_1=G$。
- Definition A.2.3.1（p.302）：正交（正）族。
- Theorem A.2.3.2（p.303，Arthur）：正交正族给出 $\mathfrak a_0$ 的分拆 $(C_P(Y))$。

## 3. 本篇卡片清单

| slug | 类型 | 标题 | 印刷页 | 一句话 |
|---|---|---|---|---|
| a4-automorphic-kernel | concept | 自守核与谱分解 | 239 | $R(f)$ 的积分核及 $K=K_{\mathrm{cusp}}+K_{\mathrm{res}}+K_{\mathrm{cont}}$ 分解 |
| a4-distinguished-cuspidal-spectrum | concept | 区分尖点谱与相对特征 | 240 | $H$-区分、相对特征 $J_\pi(f)$ 与展开 (1.4.1.1) |
| a4-anisotropic-rtf | concept | 各向异性相对迹公式 | 240–243 | 双余集展开、相对轨道积分、几何侧=谱侧 |
| a4-simple-rtf | concept | 简单相对迹公式 | 244–245 | 尖点函数测试与 $G^{rss}$ 上的简单几何展开 |
| a4-vector-bundles-g-torsors | concept | 曲线上的向量丛与 G-丛半稳定性 | 245–255 | HN 滤过、$G$-丛半稳定与 Ramanathan 典范约化 |
| a4-weil-dictionary | concept | Weil 字典：丛与 adèle 商 | 255–259 | $Bun_G(k)\simeq\lfloor G(F)\backslash X\rfloor$、分拆与质量 |
| a4-lattices-adelic-semi-stability | concept | 格与 adèle 的半稳定性 | 259–267 | 格的 HN 理论、$T$-典范对、$F^G$ 交替和与紧支 |
| a4-relative-semi-stability | concept | 相对半稳定性与 θ-不变子群 | 267–271 | $E'\times^H G$ 半稳定、相对分拆与 $\theta$-不变公式 |
| a4-modified-kernel | concept | 修改核及其紧支性与收敛 | 271–277 | 修改核 $K^T$ 与定理 3.2.3.1 |
| a4-behaviour-in-T | concept | T 方向行为与不变性 | 279–283 | $\Gamma$ 分解、指数多项式、左平移非不变 |
| a4-geometric-spectral-expansions | concept | 粗几何展开与粗谱展开 | 283–289 | 纤维分解与 $\Lambda^T$、粗几何/粗谱展开 |
| a4-usual-trace-formula | concept | 通常迹公式：对角嵌入情形 | 289–293 | $G=H\times H$ 对角嵌入特化到 Arthur 通常迹公式 |
| a4-jacquet-guo | concept | Jacquet–Guo 迹公式 | 293–296 | $GL(2n)$ 情形：相对抛物子群、指数多项式、特征多项式分类 |
| a4-jacquet-rallis | concept | Jacquet–Rallis 迹公式 | 296–300 | 酉群对、Zydor 修改核、不变分布与粗公式 |
| a4-appendix-combinatorial-lemmas | concept | 附录：基本记号与组合引理 | 300–306 | 锥函数、Langlands 组合引理、正交正族分拆 |
| a4-kernel-to-anisotropic-rtf | derivation | 从自守核到各向异性相对迹公式 | 240–242 | 谱展开与双余集展开比较的推导 |
| a4-adelic-partition-to-alternating-sum | derivation | 从 adèle 半稳定分拆到交替和公式 | 266–267 | 由 (2.5.3.2)+组合引理推出 $F^G$ 交替和 |

## 4. 术语对照（英 → 中）

| 英文 | 中文 | 备注 |
|---|---|---|
| automorphic kernel | 自守核 | 正式 |
| distinguished (H-distinguished) | （$H$-）区分 | 正式 |
| period | 周期 | 正式 |
| relative character | 相对特征 | 正式 |
| anisotropic | 各向异性 | 正式（无真抛物子群） |
| cuspidal function | 尖点函数 | 含 Harish-Chandra 式局部定义；与 Arthur 的 cuspidal 函数不同 |
| double coset | 双余集 | 正式 |
| orbital integral | 轨道积分 | 正式 |
| relative orbital integral | 相对轨道积分 | 正式 |
| geometric side / spectral side | 几何侧 / 谱侧 | 正式 |
| vector bundle | 向量丛 | 正式 |
| $G$-torsor | $G$-丛 | 正式 |
| semi-stable / stable | 半稳定 / 稳定 | 正式 |
| slope | 斜率 | 暂译（底本 $\mu$） |
| Harder–Narasimhan filtration | Harder–Narasimhan 滤过 | 人名保留 |
| canonical reduction | 典范约化 | 正式 |
| destabilizing flag | 不稳定化旗（destabilizing flag） | 底本术语，保留英文便于检索 |
| mass (of a groupoid) | （群胚的）质量 | 正式 |
| Weil dictionary | Weil 字典 | 正式 |
| lattice | 格 | 正式（Arakelov 向量丛） |
| $T$-canonical pair | $T$-典范对 | 暂译 |
| sufficiently positive | 充分正 | 正式 |
| modified kernel | 修改核 | 正式 |
| relative truncation operator | 相对截断算子 | 正式 |
| coarse geometric expansion | 粗几何展开 | 正式 |
| coarse spectral expansion | 粗谱展开 | 正式 |
| cuspidal datum | 尖点数据 | 正式 |
| exponential polynomial | 指数多项式 | 正式 |
| invariant distribution | 不变分布 | 正式 |
| descent | 下降 | 正式 |
| weighted orbital integral | 加权轨道积分 | 正式 |
| relative parabolic subgroup | 相对抛物子群 | 正式 |
| regular cuspidal datum | 正则尖点数据 | 正式 |
| $(G,H)$-regular | $(G,H)$-正则 | 正式 |

## 5. 存疑、勘误与未覆盖

### 5.1 文本层/记号问题
1. **复共轭上划线丢失**：底本 PDF 文本层在 (1.3.1) 的 $K_\pi$ 与 (1.4.1.3) 的 $J_\pi$ 等公式中不显示上划线，抽出的文本作 $(R(f)\varphi)(x)\varphi(y)$、$P_{H'}(R(f)\varphi)P_H(\varphi)$。按 $L^2$ 内积约定应为 $\overline{\varphi(y)}$ 与 $\overline{P_H(\varphi)}$；卡 `a4-automorphic-kernel`、`a4-distinguished-cuspidal-spectrum` 已按标准约定补上并在 pitfalls 说明。
2. **§2.5 与 §3 的底域**：§2.5.2 开头作 “Let $F$ be a number field”，§2.6.5 也明确切换到数域；而 §3.1.1 声明 §3.1–§3.6 沿用 §2.1–§2.3 的函数域设定。两处并不矛盾（§2.5 独立在数域上陈述），但读时须按节切换，卡 `a4-lattices-adelic-semi-stability` 的 pitfalls 已记。
3. **矩阵符号约定**：引理 A.2.1.2 的矩阵定义 $\tau_{P,Q}=(-1)^{\dim\mathfrak a_P^Q}\tau_P^Q$ 在文本层中上标 $Q$ 丢失（显示为 $\dim(\mathfrak a_P)$）；由互逆恒等式反推应为 $\dim\mathfrak a_P^Q$，卡 `a4-appendix-combinatorial-lemmas` 按此写，建议对照纸本复核。
4. **引理 A.2.2.1 的 $\tau_{P_1}^P\hat\tau_P$** 的上下标顺序以文本层与 (2.6.3.3)/(3.2.5) 互证，按 $\tau_{P_1}^P\hat\tau_P$ 记录。
5. **§2.2.10 存在性证明中的不稳定性次数**：底本对 $P$-约化写 $\deg_i(E_P)=\max\deg(\mathrm{Ad}_Q(E_Q))$；与命题 2.2.10.1 的条件 1（$\deg(\mathrm{Ad}_P(E_P))=\deg_i(E)$）配合使用，未另作修正。
6. **§2.6.1 命题 2.6.1.1 证明**中 “By abuse of notations, we set $E=E_n\oplus E_m$” 等表述按原文保留；不影响陈述。

### 5.2 未覆盖/仅提及的内容
- §1.1 的历史背景讨论、§1.2 中 Langlands 谱分解的构造细节（只用作引用事实）。
- §1.3 中 Eisenstein 级数的一般谱分解、剩余谱 $K_{\mathrm{res}}$ 的构造。
- §2.1.6–2.1.9 的群胚质量、扩张群胚质量、Siegel 公式与 $Bun_{n,C}(k)$ 的完整质量计算（卡中只保留公式与结论）。
- §2.2.10–2.2.12 中 Ramanathan 定理的完整证明（卡中概述，原文本身为 sketch 并引 [Beh95]）。
- §2.3.6 质量积分的详细收敛估计与 Siegel 公式证明（未逐项卡化）。
- §3.2.5 的完整证明（卡中给步骤，原文 p.276–279 细节未逐条转述）。
- §3.3.2–3.3.3 的 $p^{T,\iota}$ 显式计算、§3.5.3 的精细谱展开（只作为背景/引用点）。
- §3.6.3 中 Arthur 的“下降到半单部分中心化子”与幂幺贡献的详细构造（只保留结论）。
- §3.7、§3.8 中 [CL]、[Zyd16]、[Zyd20]、[CZ21]、[BPC23] 的具体证明（卡中标为 cited/sketch）。
- 附录 A.3 的 adèle、Iwasawa 分解等完整定义只作背景，卡 `a4-appendix-combinatorial-lemmas` 重点在 A.1–A.2 记号与组合引理；附录 B 三张表只作概述。

## 6. 复核记录

- 2026-12-15 | sy02-158/concept/a4-appendix-combinatorial-lemmas | 矩阵符号 $\tau_{P,Q},\hat\tau_{P,Q}$ 的因子应为 $(-1)^{\dim\mathfrak a_P}$（总维数，p.302），非 $(-1)^{\dim\mathfrak a_P^Q}$；与引理 A.2.1.2 互逆恒等式一致（原 5.1 条 3 的推断有误）。summary “证明”→“陈述”。
- 2026-12-15 | sy02-158/deriv/a4-adelic-partition-to-alternating-sum | 第 4 步改用引理 A.2.1.2 的第一个恒等式（非第二个），并补 $\dim\mathfrak a_P^G=\dim\mathfrak a_P^Q+\dim\mathfrak a_Q^G$；p.266、p.302。
- 2026-12-15 | sy02-158/concept/a4-lattices-adelic-semi-stability | Theorem 2.5.3.2 原文 p.265–266 有完整证明，status sketch→complete。
- 2026-12-15 | sy02-158/concept/a4-geometric-spectral-expansions | Proposition 3.5.2.4 原文 p.287–288 有完整证明，status sketch→complete。
- 2026-12-15 | sy02-158/concept/a4-anisotropic-rtf | summary “稳定子紧”改为“稳定子为各向异性约化群（商紧）”（p.241）。
- 2026-12-15 | sy02-158/concept/a4-jacquet-guo | pitfalls “反而”改“相反”。
- 2026-12-15 | sy02-158/concept/a4-vector-bundles-g-torsors | 澄清 ${}^{+}\mathfrak a_P$（简单权）与 $\mathfrak a_P^+$（简单根）是不同锥且符号相反（p.252、p.301）。
- 2026-12-15 | a2/a4 相关卡（术语统一） | 依 TERMS.tsv：Eisenstein→艾森斯坦；未改 slug/引文。
