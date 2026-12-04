# 39 Ben-Zvi–Nadler, *Loop Spaces and Langlands Parameters*

## 0. 书目与版本

- arXiv:0706.0322v1，2007-06-03，47 页，math.RT；comment：*Preliminary version. Comments welcome!*
- 只有 1 个版本；INSPIRE 未收录；PDF 页 = 印刷页（p.2 页眉 2，目录标 Introduction p2）。
- 本篇的性质：研究性长文 + 纲领性概述。§2 是概述（结论多引自 [V, ABV]、[So]、[BN1–BN3]），§4–§7 才是本文自己的推导；凡是 "in preparation" 的引用（[BN1] [BN2] [BN3]），卡片一律不当作已证定理。

## 1. 骨架（节 → 一句话）

| 节 | 页 | 一句话 |
|---|---|---|
| 1 Introduction | 2 | 把 $S^1$-等变局部化用到导出圈空间，用 Steinberg 空间与 Langlands 参数空间重写等变 $D$-模与 Vogan 对偶。 |
| 1.1 Acknowledgments | 3 | 致谢 Bezrukavnikov、Ginzburg、Nadler 等。 |
| 2 Overview | 4 | 全篇结论的目录式罗列（定理 2.1–2.8 与猜想 2.4）。 |
| 2.1 Derived loop spaces | 4 | $LX=\mathrm{RHom}(S^1,X)$，$LX=T_X[-1]$ 与 $L(BG)=G/G$ 两种极限。 |
| 2.2 Sheaves on loop spaces | 6 | $S^1$-等变拟相干层 $\simeq$ de Rham 模；周期化后 $\simeq D_X$-模。 |
| 2.3 Equivariant D-modules on flag varieties | 8 | 等变 $D$-模 $\leftrightarrow$ Hecke 作用 $\leftrightarrow$ Koszul 对偶（[BGS]）。 |
| 2.4 Equivariant coherent sheaves on Steinberg varieties | 10 | $\mathrm{Lcoh}(St/G)^{S^1}_{per}\simeq D_B(B)\otimes C[u,u^{-1}]$ 及一般 $\alpha,w$ 版。 |
| 2.4.1 Langlands parameter spaces | 11 | 用对合 $\eta$ 定义参数空间 $St^\eta/G$。 |
| 2.5 Langlands parameters as loop spaces | 11 | 参数空间 = 对称旗空间的路径空间（定理 2.7）。 |
| 3 Applications | 13 | 三个应用：P1 分歧、实群、几何 base change。 |
| 3.1 Ramified geometric Langlands on P1 | 14 | 旋转 P1 的 $\mathbb{C}^\times$ 作用 + 单值化层 = 仿射 Hecke 模。 |
| 3.2 Geometric Langlands for real groups | 15 | 对径复合 $\theta$ 的实形式；$U(1)$-不动点与 Harish-Chandra 层。 |
| 3.3 Geometric base change | 17 | base change 猜想 ⇒ Soergel 猜想；仿射 Vogan 对偶。 |
| 4 Loop and Hochschild Spaces | 18 | 圈空间、小圈空间、Artin 叠情形、Lie 结构。 |
| 4.1 Loop spaces | 19 | $LX:=R\mathrm{Hom}(S^1,X)$，$LX\simeq X\times^R_{X\times X}X$。 |
| 4.2 The Hochschild space | 21 | $HX=\hat{LX}_X$，小圈空间；$HX\simeq\hat T_X[-1]$。 |
| 4.3 Case of Artin stacks | 21 | 下降与导出结构判据（命题 4.2）。 |
| 4.4 Lie structure and Hochschild | 23 | $HX$ 与奇切丛的 Lie 结构、完备化。 |
| 5 Sheaves on loop spaces | 24 | 全篇技术核心：定理 5.4 与推论 5.7。 |
| 5.1 Quasicoherent sheaves on a derived stack | 24 | $L$-理论层范畴的基本性质。 |
| 5.2 Models for equivariant sheaves | 25 | 等变层 = $C^*(S^1)$-余模（命题 5.1）。 |
| 5.3 Equivariant sheaves and de Rham modules | 27 | 定理 5.4：$\mathrm{Lqcoh}(HX)^{S^1}\simeq\Omega^{-\bullet}_X[d]$-mod。 |
| 5.4 Koszul dual description | 28 | 平移 Rees 代数 $R_X$ 与 $\Omega^{-\bullet}_X[d]$ 的 Koszul 对偶（定理 5.5）。 |
| 5.5 Periodic sheaves and D-modules | 29 | 周期化：推论 5.7，$D_X\otimes k[u,u^{-1}]$。 |
| 6 Steinberg varieties as loop spaces | 30 | $St/G\simeq L((B\times B)/G)$ 及 $S^1$-等变层结论。 |
| 6.1 The Steinberg space | 30 | 定理 6.1 与推论 6.3。 |
| 6.2 Harish-Chandra bimodules | 32 | 引理 6.4、定理 6.5、推论 6.6；顺便警告朴素 dg HC 双模不等价。 |
| 6.3 General monodromicities | 34 | 一般 $\alpha,w$：定理 6.8、6.9，推论 6.10。 |
| 7 Langlands parameter spaces | 36 | 带对合 $\eta$ 的版本：定理 7.1–7.4。 |
| 7.1 The Langlands space | 37 | $St^\eta/G$ 的定义、rigidification、路径解释。 |
| 7.2 Harish-Chandra modules for real groups | 39 | 定理 7.2：$D_{B/K_\iota}\otimes C[u,u^{-1}]$。 |
| 7.3 General monodromicities | 40 | 定理 7.3/7.4：带 $\alpha$ 的版本。 |
| 8 Appendix: Derived stacks | 41 | 导出叠的术语与动机（8.2 定义 8.2/8.4）。 |
| References | 45 | 45 条左右；[Be] 重号、[Ta] 拼写有误（见 §4）。 |

## 2. 主定理清单（编号 + PDF 页 + 一句话）

| 编号 | 页 | 一句话 |
|---|---|---|
| 定理 2.1 | 7 | $\mathrm{Lqcoh}(HX)^{S^1}\simeq\mathrm{Lqcoh}(X,\Omega^{-\bullet}_X[d])$，保 coherent（= 定理 5.4）。 |
| 推论 2.2 | 7 | 等变相干层 $\simeq\mathrm{Lcoh}(X,R_X)$；周期版 $\simeq\mathrm{Lcoh}(X,D_X)_{per}$（= 推论 5.6/5.7）。 |
| 定理 2.3 | 9 | [V, ABV]：$\bigoplus_\theta K(HC_{\theta,[\lambda]})\leftrightarrow\bigoplus_\sigma K(D_{K_{\alpha,\sigma}}(B_\alpha))$ 完美配对，保 Hecke 对称。 |
| 猜想 2.4 | 10 | [So]：上述配对的范畴化 $\bigoplus_\theta D(HC^{pro}_{\theta,[\lambda]})\simeq\bigoplus_\sigma D_{K_{\alpha,\sigma}}(B_\alpha)$。**未证**。 |
| 定理 2.5 | 12 | $St/G\simeq L((B\times B)/G)\simeq L(B\backslash G/B)$，作为 $(B\times B)/G$ 上的 group spaces。 |
| 定理 2.6 | 12 | $\mathrm{Lcoh}(St_{e,e}/G)^{S^1}_{per}\simeq D_B(B)\otimes C[u,u^{-1}]$；一般 $\alpha,w$ 为 $D_{B_\alpha}(B_\alpha)\otimes C[u,u^{-1}]$。 |
| 定理 2.7 | 13 | $St^\eta/G$ 是 $G\backslash(B\times B)$ 中满足边界方程的路径空间（圈空间第二分支 + rigidification）。 |
| 定理 2.8 | 13 | $\mathrm{Lcoh}(St^\eta_\alpha/G)^{S^1}_{per}\simeq\bigoplus_{\sigma\in\Sigma(\eta,\alpha)}D_{K_{\alpha,\sigma}}(B_\alpha)\otimes C[u,u^{-1}]$。 |
| 观察 3.1 | 14 | $\mathrm{Bun}^{mon}$ 的 $\mathbb{C}^\times$-不动点 = 平凡 $G$-丛带抛物结构的开集 $\mathrm{Bun}^\circ_{mon}$。 |
| 观察 3.2 | 16 | $\mathrm{Bun}^{\theta,mon}$ 的 $U(1)$-不动点 = 底层 $G$-丛平凡的开集 $\mathrm{Bun}^\circ_{\theta,mon}$。 |
| 定理 3.3 | 17 | [BN1] 仿射 Vogan 对偶：$K(\mathrm{Sh}(\mathrm{Bun}_\theta)_\alpha)\leftrightarrow K(\mathrm{Lcoh}(St^{\vee,\eta}_\alpha/G^\vee))$。 |
| 推论 3.4 | 17 | Vogan 特征对偶 = 对定理 3.3 作 $S^1$-等变局部化。 |
| 定理 3.5 | 18 | [BN3]：P1 上几何 base change ⇒ Hecke 等变的 Soergel 猜想。 |
| 命题 4.2 | 22 | $LX$ 导出结构平凡 $\iff$ $X$ 的对象同构类离散（证明是维数计数）。 |
| 命题 4.3 | 22 | $HX\cong\hat{T_X[-1]}$（完备奇切丛）。 |
| 推论 4.4 | 23 | $HX$ 导出结构平凡 $\iff$ 每个不可约分支含稠密同构类。 |
| 命题 5.1 | 26 | $\mathrm{Lqcoh}(Z/S^1)$ = $\mathrm{Lqcoh}(Z)$ 上 coalgebra $p_*act_*$ 的余模；即 $C^*(S^1)$-余模。 |
| 推论 5.2 | 27 | $A$ cyclic 交换 $\Rightarrow\mathrm{Lqcoh}(\mathrm{Spec}A)^{S^1}\simeq A[\Lambda]$-mod。 |
| 命题 5.3 | 27 | $\pi:HX_\bullet\to HX$ 诱导 $S^1$-等变拟等价 $\mathrm{Lqcoh}(HX)\simeq\mathrm{Lqcoh}(HX_\bullet)$，保 coherent。 |
| 定理 5.4 | 27 | $\mathrm{Lqcoh}(HX)\simeq\Omega^{-\bullet}_X$-mod，$\mathrm{Lqcoh}(HX)^{S^1}\simeq\Omega^{-\bullet}_X[d]$-mod。 |
| 定理 5.5 | 29 | $F_X:\mathrm{Lcoh}(X,R_X)\to\mathrm{Lcoh}(X,\Omega^{-\bullet}_X[d])$ 与 $G_X$ 互逆。 |
| 推论 5.6 | 29 | $\mathrm{Lcoh}(HX)^{S^1}\simeq\mathrm{Lcoh}(X,R_X)$。 |
| 推论 5.7 | 29 | 周期版 $\mathrm{Lcoh}(HX)^{S^1}_{per}\simeq\mathrm{Lcoh}(X,D_X)\otimes_k k[u,u^{-1}]$。 |
| 定理 6.1 | 31 | $St/G\simeq L((B\times B)/G)$，见定理 2.5（带完整证明）。 |
| 推论 6.3 | 32 | $\hat{St}_{e,e}/G\simeq H((B\times B)/G)\simeq H(B\backslash G/B)$。 |
| 引理 6.4 | 33 | 限制 $\mathrm{Lcoh}(St_{e,e}/G)\to\mathrm{Lcoh}(\hat{St}_{e,e}/G)$ 是 $S^1$-等变等价。 |
| 定理 6.5 | 33 | $\mathrm{Lcoh}(St_{e,e}/G)^{S^1}\simeq\mathrm{Lcoh}(R_{(B\times B)/G})$。 |
| 推论 6.6 | 33 | 周期化 $\simeq\mathrm{Lcoh}(D_{(B\times B)/G})\otimes C[u,u^{-1}]$（= 定理 2.6）。 |
| 引理 6.7 | 34 | $St_{\alpha,\beta}/G$ 非空 $\iff$ $\exists w\in W,\beta=w\alpha$。 |
| 定理 6.8 | 34 | $St_{\alpha,w\alpha}/G\simeq St^{(\alpha)}_{\alpha,\alpha}/G^{(\alpha)}$（$S^1$-等变）。 |
| 定理 6.9 | 35 | $\mathrm{Lcoh}(St^{(\alpha)}_{e,e}/G^{(\alpha)})^{S^1}_{per}\simeq\mathrm{Lcoh}(St^{(\alpha)}_{\alpha,\alpha}/G^{(\alpha)})^{S^1}_{per}$：$L$-理论层面把 $\alpha$ 的情形化归到单位元情形。 |
| 推论 6.10 | 36 | 一般 $\alpha,w$ 的周期局部化 = $D_{(B^{(\alpha)}\times B^{(\alpha)})/G^{(\alpha)}}\otimes C[u,u^{-1}]$。 |
| 定理 7.1 | 38 | $H(B/K_\iota)\cong\hat{St}^\iota_e/G$。 |
| 定理 7.2 | 39 | $\mathrm{Lcoh}(St^\iota_e/G)^{S^1}_{per}\simeq\mathrm{Lcoh}(D_{B/K_\iota})\otimes C[u,u^{-1}]$。 |
| 定理 7.3 | 40 | $H(B^{(\alpha)}/K^{(\alpha)}_\iota)\cong\hat{St}^\iota_\alpha/G$。 |
| 定理 7.4 | 41 | $\mathrm{Lcoh}(St^\iota_\alpha/G)^{S^1}_{per}\simeq\mathrm{Lcoh}(D_{B_\alpha/K_{\alpha,\iota}})\otimes C[u,u^{-1}]$。 |

证成状态（与卡片一致）：定理 5.4、5.5、6.5、推论 5.7、6.6、定理 6.1 有话可跟（5.5 与 6.1 的部分步骤仍属说明性）；定理 2.3、2.7、3.3、7.1 只给陈述或思路；猜想 2.4 是 gap。凡标 sketch/gap 者卡片都写了 gap_note，不把 "we will explain" 的纲领当已证定理。

## 3. 与库内篇目的接口

- **01 Kapustin–Witten（`datasets/kw06`）**：本文 §3.1 的 P1 分歧几何（$\mathbb{C}^\times$ 旋转 + 单值化局部系统）与 KW 的扭化参数、't Hooft 算子同属几何 Langlands 的物理侧；本文 §3.2 的实形式与 KW 的 electric-magnetic duality 在 $S^1$-等变层面呼应（本文用 Vogan 对偶，KW 用 S-对偶）。措辞可借 kw06 的「扭化」「特征层」译名。
- **02 Gukov–Witten（SY02-06）**：分歧几何 Langlands 的 tame/wild 分歧 ↔ 本文 §3.1 在 $0,\infty$ 两点加抛物结构；Hecke 范畴 ↔ 分歧参数。本文只做 tame（抛物型）侧。
- **06 Witten, Mirror Symmetry, Hitchin's Equations, and Langlands Duality（SY05-25）**：实形式 Langlands（$SL(2,\mathbb{R})$ 型）↔ 本文 §3.2 的对径复合 $\theta$ 与 $U(1)$-不动点；两边都把「实结构」实现成对合。
- **11 Witten, A New Look at the Path Integral of QM（SY03-01）**：路径空间/圈空间直觉 ↔ 本文 §4 的导出圈空间（同名词、不同层面：Witten 是量子力学路径积分，本文是导出代数几何的映射叠）；$S^1$-作用的定域化公式 ↔ 本文 §5 的代数局部化。
- **16 Frenkel–Witten, Geometric Endoscopy and Mirror Symmetry（SY01-07）**：内视（endoscopy）与对偶群 ↔ 本文 §6 的 Harish-Chandra 双模与 $D_B(B)$；Springer 对应在两边都出现（本文 p.9 的 Hecke 作用 vs FW 的内视匹配）。
- **23 Gaiotto–Witten, Knot Invariants from 4d Gauge Theory（SY05-01）**：3d 边界条件与 $K$-理论构造 ↔ 本文定理 2.3 的 $K$-群配对（都是 $K$-理论层面的 Langlands 对偶）；本文定理 3.3 明说不需要 Bezrukavnikov 的范畴等价，可与 GW 的 $K$-理论路线对照。
- **28 Beilinson–Drinfeld, Quantization of Hitchin's Integrable System（SY02-14）**：本文 §5.4 的平移 Rees 代数 $R_X=\bigoplus D_{X,\le i}[-2i]$ 与 BD 的 Rees 代数只差分次约定；量子化 Hitchin 哈密顿量的中心 ↔ $R_X$ 的中心。译名「Rees 代数」「量子化」以 BD 卡为准。
- **36 Frenkel, Lectures on the Langlands Program and CFT（SY03-21）**：本文 §3.1 的 P1 tame 分歧 ↔ Frenkel 讲的仿射 Hecke 代数与仿射 Kac–Moody 表示；本文 §6 的 $D_B(B)$ ↔ 第 6 讲的 Iwahori 部分；「仿射 Hecke 代数」译名沿用 36。

## 4. 核对与勘误

### 外部来源

| 来源 | 定位 | 核了什么 |
|---|---|---|
| Ben-Zvi–Nadler, *Loop Spaces and Connections*, arXiv:1002.3636（J. Topology 5 (2012) 362–384） | 摘要 | 本篇推论 5.7 只到 **periodic** 版；该文用「$S^1$ 上链的形式性给出 Hodge 滤过」把结论精确化为 $D_X$-模。这是本包最重要的一条外校：本篇的「周期」不是笔误，是阶段性结果。 |
| Ben-Zvi–Nadler, *The Character Theory of a Complex Group*, arXiv:0904.1247v3 | 摘要 | 确认 $D_B(B)$（旗流形上 Borel-等变 $D$-模）= 平凡中心特征的 Harish-Chandra 双模 = Hecke 范畴；Hecke 范畴的 Koszul 对偶给出 unipotent 特征层的 Langlands 对偶。支持 §6 与 §2.3 的链条。 |
| nLab, *derived loop space* | 条目正文 | 确认 $\mathcal{O}_{LX}$ 的函子复形 = Hochschild 同调，经 HKR = Kähler 微分；$S^1$ 不动点 = 闭形式，de Rham 微分来自 odd line 的自同构。支持定理 5.4 的 $\Omega^{-\bullet}_X$ 图像。 |
| Braverman–Gaitsgory, *Geometric Eisenstein series*, arXiv:math/9912097 | 题录 | 任务提示里的「BG02」按 arXiv 号解析即此文（v1 1999-12，v2 2000-12），不是 Ben-Zvi–Ginzburg；本篇文献表亦无 [BG02]。 |
| Frenkel–Gaitsgory, *Local geometric Langlands correspondence and affine Kac-Moody algebras*, arXiv:math/0508382v3 | 题录 | 确认本篇 [FG] 即此文（2005，v3 2006-07，156 页），§3.1 的仿射 Hecke 侧引用无误。 |

### 勘误

三条，全部记入 `errata.tsv`（E1 medium、E2 low、E3 medium；无 high——本篇的疑点都只有本篇内部证据，凑不出两处独立出处）：

| 编号 | 位置 | 问题 | 置信度 | 影响卡片 |
|---|---|---|---|---|
| E1 | p.16 §3.2 | 正文 "Using Observation 3.1, one can show that the fixed points are a union of real quotients…" 讲的是 $\mathrm{Bun}^{\theta,mon}$ 的 $U(1)$-不动点，对应的是**观察 3.2**（p.16）；观察 3.1（p.14）讲的是 $\mathrm{Bun}^{mon}$ 的 $\mathbb{C}^\times$-不动点。属交叉引用错，结论不受影响。 | medium | `ggl39/concept/vogan-duality-k`（已加 `corrections`） |
| E2 | p.46 参考文献 | 两个条目标号同为 `[Be]`——K. Behrend, *DG Schemes II*（第 12–13 行）与 R. Bezrukavnikov, *Noncommutative counterparts…*（第 26–27 行）。正文 p.2、p.11 引 [Be] 指的是 Bezrukavnikov，语义可辨但标号歧义；只有本篇内部证据，判 low。 | low | - |
| E3 | p.47 参考文献 | `G. Tabauda … Comptes Rendus A.S.P. 340 (2005) 15–19`；作者名应为 Tabuada，期刊应为 C. R. Acad. Sci. Paris（Ser. I）。 | medium | - |

其余已核一致（不记 errata）：

- 定理 2.1 与定理 5.4、推论 2.2 与推论 5.6/5.7 的陈述逐字一致（p.7 vs p.27–29）。
- 定理 2.5 与定理 6.1、定理 2.6 与推论 6.6、定理 2.8 与定理 7.4 的指标（$\alpha,\sigma,K_{\alpha,\sigma}$）一致。
- 摘要说 "recover the category of D-modules … as a localization of … $S^1$-equivariant coherent sheaves"，与 §2.2、§5.5 的「周期版」一致（摘要用词较松，§5.5 才精确到 periodic）。
- $St^\eta/G$ 在 p.11 写作 $\{g\eta(g)\in B\}$、p.38 写作 $\{\eta(g)g\in B\}$：相差共轭 $g^{-1}(\cdot)g$，是同一个叠，不算错（卡片 notes 里标了）。
- 定理 7.2 的证明（p.40）与定理 7.4 的证明（p.41）结构平行，指标一致。

## 5. 不懂

1. **引理 6.4 的「$\mathbb{G}_m$-有限向量取逆」**：p.33 只说先用 $\mathbb{G}_m$ 收缩 unipotent 方向、比较 $\mathrm{Lcoh}(\hat BU/B)$ 与 $\mathrm{Lcoh}(\hat B/B)$，再用有限向量取逆；具体如何从 $\mathbb{G}_m$-等变结构反推出限制函子的逆，没看懂。
2. **定理 6.9 的「中心元可连到单位」**：$m_\alpha=m_e\circ\phi_{\tilde\alpha}$ 与 $D$-模刚性如何一起用，p.35 只有几句，无法判断对任意 $\alpha$ 是否都成立。
3. **rigidification 的几何实现**：$Y^{rigid}=Y\times_{\mathrm{pt}/G^\eta}\mathrm{pt}/G$ 只给了定义；$\mathbb{Z}/2$-torsor 平凡化在 $L((B\times B)/G^\eta)$ 上具体怎么做到，p.37 一带而过。
4. **定理 3.5 的蕴含方向**：几何 base change ⇒ Soergel 猜想，哪边更强、为什么 base change 更难，p.18 没展开。
5. **[BN1] [BN2] [BN3] 的下落**：三篇都标 "in preparation"，无法核验；其中 [BN1] 的仿射 Vogan 对偶与 [BN2] 的 P1 几何 Langlands 是否就是后来的 0904.1247 或其它论文，不确定。
6. **$\Theta(\eta)$ 与 $\Sigma(\eta,\alpha)$ 的例子**：p.9/p.12 只给定义式，没有具体群（如 $G=SL_2$）的例子，无法自查指标集大小。
