# PHYS-GLC-SURVEY 独立审校报告 · REVIEW_ROUND1

> 审校：reviewer｜日期：2026-12-15（约 09:30 快照）
> 本报告只报告问题，不修改任何章节、sources 或工程文件。行号以本次读取时的章节文件为准；若写手随后改稿，请按“文件＋节名/段落”定位。

## 0. 审校范围与总体判断

### 0.1 覆盖范围

- 已完整或重点审读：`chapters/00_front.md`、`01_start_duality.md`、`02_hitchin_mirror.md`、`03_branes.md`、`04_physics_to_glc.md`、`05_quantum_6d_status.md`、`06_ramification_appendices.md`、`07_appendix_lit_figs.md`（共 8 个文件，覆盖 §1–§11、附录 A–F）。
- 规范与底账：`PLAN.md`、`STYLE.md`、`ACCEPTANCE.md`、`FACT_CHECK.md`、`SOURCES.md`、`PAGE_RULES.md`、`sources.tsv`、`EXTERNAL_SOURCES.md`、`EXTERNAL_LEDGER.tsv`、`qa.py`、`FIGURE_CREDITS.md`、`figure_map.tsv`。
- 原始文献核验：对 KW06（v3，231 PDF 页）、W08、F09、W15（v3）、W09N、W09-6D、K08QGL、GW21（v4）、G16、GW08B、GW08SD、W07、KSV10、FG20、MW13 等下载 PDF 并回印刷页核对；对 Scholze1252、Ben-Zvi26、W11、W14 也做了直接核对。仓库译本与资料卡仅作查找入口，不作为最终页码依据。
- 核验计数：共登记核验 **135 条关键断言**；其中 **71 条直接回原 PDF/原页锚核对**，其余通过原论文摘要、仓库译本页锚、资料卡与外部元数据交叉核对。逐章分布约为：00（9）、01（32）、02（18）、03（14）、04（22）、05（21）、06（11）、07（8）。
- 图版：逐图目视核对了 glp-01 至 glp-07、glp-11、glp-13（共 9 张）；其余 27 张做了图注/图源文字与 `figure_map.tsv` 核对，未逐图像素级审读。图版问题因此可能在未目视的图中遗漏（见 §3）。

### 0.2 总体判断

**当前不可直接交付；建议按 blocker/major 修改后复检。**  
核心论证链条、分级意识、对 KW06 膜类型冲突与 2024 年证明范围的处理总体较好，尤其是 §6/§7 对 KW06 p.77/125/184/198 冲突和 F09“未严格化”说明的交代；但仍有 3 个 blocker 级问题和若干 major 级事实/归属/页码/源间冲突问题：

1. **所有 36 张图的 Markdown 相对路径在章节与最终 deliverables 目录下不可解析**；`qa.py` 的图片检查指向 `datasets/encyclopedia/assets`，因此误报通过（R1-001）。
2. **§5.1 对 S² 作用的表述是错误的**：S²=-I 在 Ψ 上恒等，对电荷是整体变号，不是带 n_g 的变换，也不是整数平移（R1-002）。
3. **KW06 p.207 的“c.c. 膜及其镜像都是 (A,B,A)”这一源内冲突未登记**，且 §7.2 将 p.207 误写成“c.c. 膜的镜像 Hitchin 纤维为 (B,A,A)”（R1-003）。

其余 major 主要是：把 KW06 §3.2 的四维模空间 Y_M(G) 写成曲线上的 Y(G,C)（R1-004）；GL 扭化后一形式的维数/舞台说错（R1-005）；作用量不等式写错（R1-006）；Sp(k)/Spin(2k+1) 对偶对与本章表格自相矛盾（R1-007）；W15 §5.1 与 §1/§4.2 的本征膜侧别冲突未标注（R1-008）；n_g 把“单边”写成“单连通”（R1-009）；KW06 §9 p.125 多次写成 §5.6 p.125（R1-010）；K08QGL 公式页码错 1 页（R1-011）；以及若干 Scholze 页码/归属问题（R1-012 至 R1-014）。

### 0.3 机械检查结果（qa.py）

- 8 章均存在；每章均有“本章小结与易错点”与“关键断言核对表”；`$` 奇偶均为偶数；图版引用 36 张齐全。
- `UNKNOWN ABBREV`：`AFO25, GLC, GT24, MW13, SOURCES, STYLE, W11, W14, W6`。其中 W11/W14/MW13 在附录 D.7.1 有登记，但不在 `sources.tsv`，见 R1-015；`GLC` 为正文泛称（非单篇简称），建议统一写成 “GLC I–V”；`SOURCES/STYLE` 是文件 pointer 被当成了引用；`W6` 未定位到正文明确简称，需写手确认。
- 图片路径检查存在**假阴性**：`qa.py` 检查 `datasets/encyclopedia/pages/../assets/...`（存在），但章节与 `deliverables/` 的 `../assets/`（`papers/PHYS-GLC-SURVEY/assets/`）不存在；LaTeX 构建靠 `build/main.tex` 的 `\graphicspath{{../../assets/figures/}}` 才找到图。见 R1-001。
- 40 字窗口重合检查：与 `geometric-langlands.md`、`kapustin-witten.md` 各命中 10 个窗口，抽查均为公式/路径字符串（如 Ψ 公式、DMod/IndCoh 记号、源文件路径），**未发现叙述性长段照抄**；建议终检时排除公式与路径后再跑一次。
- 图版/图片来源：`FIGURE_CREDITS.md` 与图注一致；封面与 1-36 页使用范围、39 页总页数、作者/报告场合的记载与外部核对一致。
- 自动检查未发现“缺小结/核对表”或图片数量不符。

---

## 1. 问题表（按严重度与章节）

### 1.1 Blocker

| ID | severity | 位置 | 原文摘引（≤60字） | 问题 | 依据 | 建议改法 |
|---|---|---|---|---|---|---|
| R1-001 | **blocker** | 所有 `chapters/*.md` 图注；`qa.py` 图片检查；`figure_map.tsv` | `![图 0-1 ...](../assets/glp-01.jpg)` | 36 张图的 Markdown 相对路径在章节目录和最终 `deliverables/` 下都指向 `papers/PHYS-GLC-SURVEY/assets/glp-XX.jpg`，该目录不存在；实际文件在 `assets/figures/`（LaTeX 靠 graphicspath 找到，Markdown 与预览会断图）。`qa.py` 查的是 `datasets/encyclopedia/assets`，因而误报通过。 | `ls papers/PHYS-GLC-SURVEY/assets` 只有 `figures/`；`assemble.py` 的 Markdown 输出不做路径重写；`build/main.tex` graphicspath 为 `../../assets/figures/` | 将 36 张图复制/移动到 `papers/PHYS-GLC-SURVEY/assets/`，或把章节、`figure_map.tsv`、`assemble.py` 与 `qa.py` 统一改为 `../assets/figures/glp-XX.jpg` 并按“章节/最终 md 所在目录”解析；`qa.py` 必须相对章节文件路径检查，而不是 `datasets/encyclopedia`。 |
| R1-002 | **blocker** | `02_hitchin_mirror.md` §5.1，l.280、l.290 | “$S$ 的平方在 $\Psi$ 上是 $\Psi\mapsto n_g\Psi$ 一类的变换……$S^2$ 在电/磁荷上不是恒等，而是带整数平移” | 错。$S$ 在 $\Psi$ 上是 $\Psi\mapsto-1/(n_g\Psi)$，$S^2$ 在 $\Psi$ 上恒等；在电/磁荷上 $S^2=-I$ 给出 $(m,n)\mapsto(-m,-n)$ 的整体变号，不是 $n_g\Psi$，也不是整数平移（整数平移由 $T$ 或混合变换产生）。 | KW06 §2.2 p.11–13、§3.5 p.37：$S$ 的 Möbius 作用；$S=\begin{pmatrix}0&1/\sqrt{n_g}\\-\sqrt{n_g}&0\end{pmatrix}$，平方为 $-I$ | 改为：“$S$ 在 $\Psi$ 上的作用是二阶的（$S^2$ 在 $\Psi$ 上为恒等；在电/磁荷上相当于整体乘以 $-1$，即 $(-1)^F$ 型符号），真正产生整数平移的是 $T$ 及其与 $S$ 的复合”；删除“$\Psi\mapsto n_g\Psi$”和“整数平移”。 |
| R1-003 | **blocker** | `04_physics_to_glc.md` §7.2 l.68（又见 l.72/453/472）；`03_branes.md` l.70/200/248；`07_appendix_lit_figs.md` F.2/F.3 | “KW06 §12 又把它的镜像 Hitchin 纤维写成 $(B,A,A)$ 型，以对照两者的型别〔KW06 §12 p.207〕” | 对源文献的归属错误，并漏记一个重要的源内冲突。KW06 p.207 明说 c.c. 膜是 $(A,B,A)$，**“and so is its mirror”**（其镜像也是 $(A,B,A)$）；同页 $(B,A,A)$ 的“Hitchin fiber”是**零维膜的镜像**，不是 c.c. 膜的镜像。按 Table 2，S 把 $(A,B,A)$ 送到 $(A,A,B)$，故 p.207 的“and so is its mirror”是又一个与 Table 2 冲突的源内表述，但各章冲突清单只列了 p.77/p.184/p.198，没有列 p.207。 | 回 KW06 v3 PDF：p.207 “The canonical coisotropic brane is an (A, B, A)-brane, and so is its mirror.”；p.207 同页“Its mirror is a fiber of the Hitchin fibration ... (B,A,A)”指的是 zerobrane。 | 把 l.68 改为：“KW06 §12 p.207 明确说 c.c. 膜及其镜像都是 $(A,B,A)$；同页说零维膜的镜像是 Hitchin 纤维 $(B,A,A)$。p.207 的‘and so is its mirror’与 Table 2 的 $(A,B,A)\mapsto(A,A,B)$ 冲突，应加入冲突登记。”并在 §6.3、§7.2、附录 F.2 同步登记 p.207。 |
| R1-004 | **major** | `01_start_duality.md` §3.3 l.247 | “$t=\pm i$ 的解空间正是平坦 $G_{\mathbb C}$-丛的模空间 $\mathcal Y(G,C)$（KW06 记作 $\mathcal Y_M(G)$ 或 $\mathcal Y(G)$）” | 此时 KW06 §3.2 p.25 的 $M$ 是一般四维流形，解空间是 $\mathcal Y_M(G)=\operatorname{Hom}(\pi_1(M),G_{\mathbb C})/\text{conj}$；曲线 $C$ 上的平坦 $G_{\mathbb C}$-丛模空间 $\mathcal Y(G,C)$ 是在 §3.3 取 $M=\Sigma\times C$、并利用平坦丛分解后才出现的。此处把四维模空间写成了曲线上的模空间。 | KW06 §3.2 p.25–26（$\mathcal Y_M$ 或 $\mathcal Y_M(G)$）；§3.3 p.30（取 $M=\Sigma\times C$ 后得到 $C$ 上的平坦丛） | 改为“$\mathcal Y_M(G)$（$M$ 上）”；若要写 $\mathcal Y(G,C)$，应放在 §3.3 紧化段并说明是在 $M=\Sigma\times C$、取 $E_i'$ 平凡之后。同步把“几何 Langlands 谱侧”的句子移到紧化之后。 |
| R1-005 | **major** | `01_start_duality.md` §3.2 l.219；并见 l.63 后段 | “第三种嵌入留下的标量场恰好可以组成 $C$ 上的 adjoint 值一形式……〔…；F09 §3 p.13〕” | GL 扭化在四维做的分解给出的是**四维**的 adjoint 值一形式 $\phi=\sum_{\mu=0}^{3}\phi_\mu dx^\mu$；只有紧化到 $M=\Sigma\times C$ 后才取 $C$ 分量作为 Higgs 场。同段末尾已正确写“四个标量自然地成为四维的一形式”，前后矛盾。且 F09 的扭化讨论在 §4 p.13，不在 §3。 | KW06 §3.1 p.19（four-dimensional one-form）；F09 §4 p.12–13（glTwist） | 改为“四维的 adjoint 值一形式；紧化到 $C$ 后其 $C$ 分量为 Higgs 场”，并删除“$C$ 上的”；把该处 F09 引文改为 §4 p.13（l.63 对 S-对偶地位的 F09 引文同样应是 §4 p.13）。 |
| R1-006 | **major** | `01_start_duality.md` §3.3 图 3-2 段，l.275 | “它是一组平方和加拓扑项，因此 $S\ge S_\Sigma(A,\phi)+S_C(A,\phi)\ge0$” | 不成立。扭化作用量是（正的）平方和**加**拓扑项；拓扑项在四维扭化理论中一般是复的/可正可负的，$S$ 可以小于 $S_\Sigma+S_C$。手绘图本身写的是“$=S_\Sigma+S_C\ge0$”，正文改成“$\ge$”是不正确的“修正”。 | KW06 §3.4 p.33–35 的 $I_0+I_1+I_2$ 结构；图 3-2 原文；“平方和⇒局域化”论证依赖的是平方项而非不等式 | 改为“$S=S_\Sigma+S_C+S_{\rm top}$，其中 $S_\Sigma,S_C$ 为正平方和；$S_\Sigma+S_C\ge0$ 在经典层面把路径积分局域到 $S_C=0$”；不要写 $S\ge S_\Sigma+S_C$。 |
| R1-007 | **major** | `01_start_duality.md` l.64、l.140、l.148、核对表 l.354 | “对 $Sp(k)$ 与 $\mathrm{Spin}(2k+1)$ 这两个 Lie 代数不同的对偶对，也取 $n_g=2$” | 本章表格 l.43–44 自己写的是 $Sp(k)\leftrightarrow SO(2k+1)$、$\mathrm{Spin}(2k+1)\leftrightarrow Sp(k)/\mathbb Z_2$；精确的 Langlands 对偶不是 $Sp(k)\leftrightarrow\mathrm{Spin}(2k+1)$。KW06 p.12 之所以把二者并提，是因为它只按**Lie 代数**讨论 $B_k$ 与 $C_k$（二者共享 Lie 代数），并加了“及其 $\mathbb Z_2$ 商”的注。正文把它写成“对偶对”，与本章表格矛盾。 | KW06 Table 1 p.3；KW06 §2.2 p.12；本章表格 l.39–46 | 改为“$Sp(k)$ 与 $SO(2k+1)$（按 Lie 代数 KW06 也写 $\mathrm{Spin}(2k+1)$；精确群对偶以 Table 1 为准）”，并在核对表中同步；保留 $n_g=2$ 是针对 $B_k/C_k$ 的 Lie 代数事实。 |
| R1-008 | **major** | `03_branes.md` §6.3.2 l.168–176；`04_physics_to_glc.md` §7.2 l.72；`07_appendix_lit_figs.md` F.2.6 | “几何 Langlands 的电本征膜是 $\mathcal M_H({}^LG,C)$ 上的零维膜……磁本征膜在 $\mathcal M_H(G,C)$ 上” | 项目采用的侧别是正确的（与 W15 §1 p.2、§4.2 pp.37–39 一致），但 **W15 自身 §5.1 p.54 写了相反的侧别**：“electric eigenbranes ... zero-branes supported at $x\in \mathcal M_H(G,C)$”，并把对偶膜放在 $\mathcal M_H({}^LG,C)$；§5.2 p.56 又把 $F$ 说成 $\mathcal M_H({}^LG,C)$ 的复 Lagrangian。这是 W15 的源内冲突；各章只引 §4.2，未注明 §5.1/5.2 的相反表述，容易被读者用 W15 §5 反驳。 | 回 W15 v3 PDF：§5.1 p.54 首段；§5.2 p.56；§1 p.2；§4.2 pp.37–39 | 在 §6.3.2 与 §7.2 各加一段“源间冲突”说明：W15 §1/§4.2 采用“电在 $\mathcal M_H({}^LG)$、磁在 $\mathcal M_H(G)$”，但 §5.1/§5.2 的记号相反/不一致；本文采用前者并在引用时写清节/页。附录 F.2.6 同步登记。 |
| R1-009 | **major** | `04_physics_to_glc.md` §7.2 l.74 | “其中 $n_g$ 在 $G$ 单连通时为 $1$，否则为 $2$ 或 $3$” | 把“单边（simply-laced）”误写成“单连通（simply-connected）”。$n_g$ 由 Lie 代数的 lacing 决定；$SU(N)$、$Spin$ 等单连通群可以是单边（$n_g=1$），而 $G_2$、$F_4$ 等非单边群也可有单连通整体形式。与 §2/§3 的“单边”定义冲突。 | F09 §4 p.12 (4.1)；KW06 §2.2 p.11–12；`01_start_duality.md` l.64；`02_hitchin_mirror.md` l.266 | 改为“$n_g$ 是 lacing 数：单边（simply-laced）为 1，非单边为 2 或 3，并列举 $B_n,C_n,F_4$ 与 $G_2$”。 |
| R1-010 | **major** | `04_physics_to_glc.md` l.13、l.72、l.453、l.472 | “KW06 §5.6 p.125” | 节/页错配：KW06 §5.6 在 pp.77–78；p.125 属于 §9（§9 首段明确写 $F$ 型为 $(B,A,A)$）。同一章 4 次把这个引文写成 §5.6 p.125，会让人以为 §5.6 有该陈述。 | KW06 目录与 PDF：§5.6 p.77–78；§9 p.125 | 全部改为 `KW06 §9 p.125`（或更精确地引 `§5.5 p.76`、`§8.2 p.122`）；核对表一并改。 |
| R1-011 | **major** | `05_quantum_6d_status.md` §9.1 l.27、核对表 l.253、l.247 | “〔K08QGL §1 (1) p.2〕” | 页码错 1 页。K08QGL 的页码规则是印刷 0–17、PDF=印刷+1；公式 (1) 在**印刷 p.1**（PDF p.2），不在印刷 p.2。 | 下载 K08QGL v1 PDF：PDF 第 2 页页眉“1”，公式 (1) 在该页；PAGE_RULES K08QGL 条 | 改为 `§1 (1) p.1`（涉及 §1 旧推导/新推导的引文若跨 pp.1–2，写 `pp.1–2`）。 |
| R1-012 | **major** | `02_hitchin_mirror.md` §5.3 l.338 | “F09 明确指出这一步的物理论证尚未在数学上严格化……〔F09 §5.2 pp.17–18〕” | 这个 caveat 在 F09 §5.3 p.19（“While this argument has not yet been made mathematically rigorous…”），不在 §5.2 pp.17–18。§5.2 只给三角、镜像与 Nadler–Zaslow 的语境。 | F09 p.19 原文；F09 §5.3 标题 | 把引文改为 `F09 §5.3 p.19`；保留 Nadler–Zaslow 的引文也在 p.19。 |
| R1-013 | **major** | `00_front.md` l.80；`01_start_duality.md` l.343；`04_physics_to_glc.md` l.3/157/169/245/421/459；`05_quantum_6d_status.md` l.161/173 | “该证明……并不以 KW06 的物理推导为前提〔SCHOLZE1252 §2 p.19〕” | 结论正确，但 p.19 的 Scholze 只列 Kac–Moody 局部化等数学工具，并未写“不以 KW06 为前提/与物理无关”。把“未引用 KW06”这一否定判断直接归给 Scholze，属于归属过强。 | Scholze1252 §2 p.19 原文只列工具；p.18 只写定理范围 | 改成“从 §2 p.18–19 所列证明工具可见，此证明为纯数学路线（未见引用 KW06）；‘逻辑独立’是本文的编者判断”。或另引 Ben-Zvi 2026 §6.2 的下游关系，但不要写成 Scholze 明言。 |
| R1-014 | **major** | `00_front.md` l.80；`01_start_duality.md` 核对表 l.362；`04_physics_to_glc.md` l.157/421/459 | “数域情形并未被这套证明覆盖〔SCHOLZE1252 §2 pp.18–19〕” | 页码不对：§2 pp.18–19 讨论特征 $p$ 与证明策略；数域情形“此策略第一步即断裂”在 §1 Remark 1.9 **p.10**。05、06 已正确引 p.10，00/01/04 仍错。 | Scholze1252 原文 Remark 1.9 p.10（PDF 11 页前）；05/06 的正确引文 | 全部补/改为 `SCHOLZE1252 §1 Remark 1.9 p.10`；ch04 l.157 的“数域”句与 l.421/459 同步。 |
| R1-015 | **major** | `06_ramification_appendices.md` l.5；`07_appendix_lit_figs.md` D.7.1；`sources.tsv`；`qa.py` | “W11、W14、MW13……尚未列入 sources.tsv，合稿时应由文献表吸纳” | 主表 35 条未收 W11/W14/MW13，但 §11 正文直接引用；qa.py 因此报 UNKNOWN ABBREV。ACCEPTANCE §3.A 要求 sources.tsv 覆盖正文全部简称。附录 D.7.1 有补充表，但仍不满足“机械检查通过”。 | `sources.tsv` 35 行；qa.py 的 allowed set 只加 SCHOLZE/BENZVI/GLC/GR25/CL23；06 l.5 与 07 D.7.1 自述 | 由 lead 在 sources.tsv 增加 3 条（并把“35 条”口径与附录 A/F 同步），或明确修改验收口径并让 qa.py 显式允许 D.7.1 的 6 个简称；至少不能留 UNKNOWN。 |
| R1-016 | **major** | `04_physics_to_glc.md` §7.5 l.199 | “第二条是数学定理……前两条是物理推导” | 自相矛盾：同段前文已把 (ii) 范畴化几何 Langlands 定为“数学定理”，后文 l.221 又明确“第一条物理、第二条数学、第三条物理”。“前两条是物理推导”应为“第一、三条是物理推导”。 | 本章 l.199 与 l.221 的对应；F09 §5.3 | 把“前两条”改为“第一、三条”；建议把三边分别标成“物理/数学定理/物理启发”，避免用序数造成歧义。 |
| R1-017 | **major** | `07_appendix_lit_figs.md` F.2.5/F.3 表；`03_branes.md` §6.3 l.198–200 | “p.77、p.125、p.184、p.198 的内部冲突” | p.125 并不冲突：KW06 p.125 明确说 $F$ 型是 $(B,A,A)$，与本文约定一致。把它列入“冲突处”会误导。真正的冲突至少包括 p.77（与 Table 2）、p.184/p.198（与 §9 p.125/§12 p.207 的 $(B,A,A)$），以及 R1-003 指出的 p.207（与 Table 2）。 | KW06 p.125 v3 原文；“A-branes of type F ... (B,A,A)”；p.207 原文 | 把 p.125 从“冲突”改为“一致证据”；补入 p.207；F.2.5 与核对表同步。 |
| R1-018 | **major** | `05_quantum_6d_status.md` §9.1 l.20、核对表 l.245 | “$n_g$ 是 $G$ 的 lacing 数……〔KW06 §3.5 p.37；KW06 §2.2 p.14〕” | 引文页码错：lacing 数在 KW06 §2.2 **pp.11–12**（F09 §4 p.12），p.14 是 BPS 荷/中心荷。另本章用“单链”，其余章用“单边”，术语不统一（STYLE 未冻结此词，但应统一）。 | KW06 §2.2 pp.11–12；F09 §4 p.12；STYLE 术语冻结表 | 引文改为 `KW06 §2.2 p.11–12`（或 `F09 §4 p.12`）；全章“单链”统一为“单边（simply-laced）”。 |
| R1-019 | **major** | `02_hitchin_mirror.md` §4.1 l.11 | “〔KW06 §4 p.37；W15 §2.1 pp.2–3〕” | KW06 §4 从 p.38 开始（目录：Compactification ... p.38），p.37 仍在 §3.5/§3.6；此处页码错 1 页，且与同章 l.15 的 `§4 p.38` 不一致。 | KW06 目录 p.1（印刷页）；KW06 §4 起始 p.38 | 改为 `KW06 §4 p.38`。 |
| R1-020 | **major** | `07_appendix_lit_figs.md` F.5 参考文献；`06_ramification_appendices.md` §11.3 | “W11 是 2011 年首发的会议报告短篇（arXiv:1108.3103，18 页，v2 2012）” | 书目/版权信息基本正确，但正文 §11 把 W11/W14/MW13 当作“直接引用”却未在 sources.tsv 登记；且 F.5 把 W11 归入“补”，而主表统计“35 条”与附录 D 自述“6 条补充”之间的口径需要在合稿时统一（这属于 R1-015 的展示面）。另 W11 的 arXiv 分类是 math.GT 而标题为物理数学讲稿，引用时写 “Witten, arXiv:1108.3103v2” 即可。 | 下载 W11 v2：18 页；W14 v1：26 页；MW13 v2：61 页 | 以 lead 的 sources.tsv 增补为准；统一“35 主表+6 补充”的计数口径；如不增补，则在正文与附录明确标注“补充简称，非 sources.tsv 主表”。 |

### 1.2 Minor（可在合稿时统一）

| ID | severity | 位置 | 原文摘引/问题 | 依据 | 建议 |
|---|---|---|---|---|---|
| R1-021 | minor | `00_front.md` l.15 | “并证明（在物理意义上）它在两步之后变成……”；“证明”与本文反复强调的“物理推导，非证明”措辞冲突。 | STYLE §2 的边界；KW06 全篇是物理推导 | 改为“并论证（在物理意义上）”或“推出”。 |
| R1-022 | minor | `01_start_duality.md` l.116、l.218（图 1-1、图 3-1 说明） | 图 1-1 说“中间用双向箭头标出 Hecke 特征层”，但图上的两条箭头分别标 “Hecke e.fns”（特征函数）与 “Hecke Eigensheaf”；图 3-1 说“把高能与低能维度分开画成两个方向”，图上只写 “High & Low energy dimensions”，未画两个方向。 | 目视 glp-02、glp-04 | 图 1-1 改为“上层 Hecke e.fns、下层 Hecke Eigensheaf”；图 3-1 删除“两个方向”或改为“用文字区分高/低能尺度”。 |
| R1-023 | minor | `01_start_duality.md` l.148 | “$F_4$ 的自对偶性由根数据定义直接检验（KW06 的表未列 $F_4$）〔KW06 §1 p.3；F09 §1 p.5〕” | KW06 Table 1 与 F09 p.5 都未列 $F_4$；列 $F_4$ 的是 W21 slide 13 的表。既已注明 KW06 未列，再以它作依据不当。 | W21 slide 13（译文表含 E8,F4,G2 自对偶）；KW06 p.3；F09 p.5 | 改引 `W21 slide 13`，或明说“由根数据直接检验，W21 slide 13 列表”。 |
| R1-024 | minor | `03_branes.md` §6.3.3 l.190 | “KW06 自己在 p.182 说……将在别处详细给出（[26]），也就是 Witten 2015 年的文章” | KW06 参考文献 [26] 的条目是 “E. Witten, Gauge Theory And The Geometric Langlands Program, to appear”；W15 的题名不同。W15 §1 确实履行了该承诺（直接验证最简磁本征膜），但“也就是”这一身份等同未有直接文献证据。 | KW06 参考 [26] p.230；W15 §1 p.2 | 改为“W15 §1 所履行的，正是 KW06 p.182 在这里承诺的‘别处详细证明’；KW06 [26] 的书目题名与 W15 不同，二者是否同一计划中的文稿待作者确认”。 |
| R1-025 | minor | `05_quantum_6d_status.md` l.20、l.60、l.75、l.207、l.211 等 | 全章把 simply-laced 写成“单链”，其余章写“单边”。术语不统一，可能导致读者误以为是不同概念。 | 01/02/03 用“单边”；STYLE 未列该词但要求术语统一 | 统一为“单边（simply-laced）”，或全稿统一为“单链”并在术语表定义（后者改动更大，推荐前者）。 |
| R1-026 | minor | `04_physics_to_glc.md` l.13/72/453/472 | 与 R1-010 同一处；另有 p.184 引文：p.184 原文先把磁本征膜称为 type F，随后又说“(A,B,A)”，引用 p.184 支持 F 型为 (B,A,A) 不严谨。 | KW06 p.184 原文自相矛盾 | 优先引 `§9 p.125`、`§5.5 p.76`、`§8.2 p.122`；引 p.184 时必须同时标注冲突（与 p.125/p.207 不一致）。 |
| R1-027 | minor | `07_appendix_lit_figs.md` F.3 “W09-6D 路径” | 附录自己说 `sources.tsv` 与 `SOURCE_INDEX.json` 的 W09-6D 路径/译名写旧了，附录已按实际路径改正，但未同步工程底账。 | 07 F.3 表；sources.tsv W09-6D 行；SOURCE_INDEX.json | lead 合稿时同步 `sources.tsv`、`SOURCE_INDEX.json` 的 W09-6D 路径；否则 qa 的路径类检查仍会失败或被误读。 |
| R1-028 | minor | `02_hitchin_mirror.md` l.11/138/170 等 | 若干图注/正文对图的解释较细，但部分图（如 glp-08、09、10、12、14、15–36）本次未逐图目视；可能存在小标签不一致（本次未能确认，不计为已证问题）。 | 审校范围限制 | 合稿前由 W2/W3/W4/W7 按 `figure_map.tsv` 逐图目视复核，尤其 §6/§7 的 21 张图。 |
| R1-029 | minor | `06_ramification_appendices.md` l.5 | W11/W14/MW13 未列 sources.tsv；见 R1-015。另 06 说“三个简称尚未列入……合稿时应由文献表吸纳”，但 07 已经把它们放入 D.7.1/F.5；建议两章措辞一致（是“待吸纳”还是“已补充”）。 | 06 l.5 vs 07 D.7.1/F.5 | 统一为“已列入附录 D.7.1 补充表，但不在 sources.tsv 主表；合稿时由 lead 决定增补主表或保留补充表”。 |
| R1-030 | minor | `07_appendix_lit_figs.md` F.2.5/核对表；`03_branes.md` l.200 | 标题/行文把 KW06 的冲突总结为 “p.77、p.125、p.184、p.198” 的“内部冲突”，但 p.125 实际一致；且未列 p.207。 | 同 R1-003/R1-017 | 改为“p.77（与 Table 2）、p.184/p.198（与 §9 p.125/§12 p.207）、p.207（与 Table 2）”，p.125 作一致证据。 |

---

## 2. 已核通过的重点（供 lead 判断返修优先级）

以下为本次回原文献后认为**基本准确**的关键点，不建议返修时改坏：

1. **KW06 六条主要想法与两个缺口**（§1 p.4–5）：条数、内容、两缺口均与原文一致；各章对“物理推导/非证明”的总体定位正确。
2. **GNO/Langlands 对偶表**：SU(N)↔PSU(N)、Sp(k)↔SO(2k+1)、Spin(2k+1)↔Sp(k)/Z2、Spin(2k)↔SO(2k)/Z2、G2/F4/E8 自对偶均正确（除 R1-007 的正文/表格口径冲突）。
3. **τ、S、n_g 的定义与 BPS 中心荷**：τ 公式、S 矩阵、n_g 的 1/2/3 数值、T 与 θ 周期、非单连通群 T 周期、SU(N)/PSU(N) 的整体形式与 Wilson/'t Hooft 标签交换均准确（R1-002/009/018 除外）。
4. **GL 扭化与 Ψ**：三种 twist、Spin(4) 嵌入、φ 为一形式、σ/σ̄、Q_l/Q_r、t∈CP1、Ψ 公式、Ψ(±i)=∞、Ψ(±1)=Reτ、Ψ 的 S 作用与逆式、t=±i B_J / t=±1 A_K、Table 2 均准确（R1-005/006/002 为局部表述错误）。
5. **Hitchin 模空间**：复维 (2g−2)dim G、超凯勒商、I/J/K、非阿贝尔 Hodge、Hitchin 纤维化底/纤维维数 (g−1)dim G、谱曲线亏格与 Prym、SU(N)/PSU(N) 纤维对偶、T*Bun 只是开集等均准确。
6. **镜像对称**：B_J(G) ≃ A_K(^LG) 与 W08/F09 的 B_J(^LG) ≃ A_K(G) 只是群的重命名；I 移出四维 CP1 族；I_B 不属于四维 CP1 族；SYZ 非已证定理等均准确。
7. **膜与本征膜**：四类半 BPS 膜及 (B,B,A)/(A,A,A) 不可能；F=(B,A,A)、c.c.=(A,B,A)；本征值 V 是向量空间/局部系统；电本征膜在 M_H(^LG)、磁本征膜在 M_H(G)；W15 不假设 S-对偶但限于 minuscule/generic fiber/unramified；F09 竖边未严格化；Nadler–Zaslow 替代路线——这些均与 W15/F09 原文一致（除 R1-003/R1-008 指出的 source conflicts）。
8. **c.c. 膜**：支撑整个 M_H、秩一、F=(Imτ)ω_J、(ω⁻¹F)²=-1、(A,B,A)、Ψ=h 时普通 D-模、一般 Ψ 时 D_{K^{1/2}⊗L^Ψ}、F09 §5.3 p.19 caveat——均准确（除 R1-003 的 p.207 处理）。
9. **2024 证明范围**：char 0、everywhere unramified、global、de Rham/Betti/étale、char p partial LocSys'、ramified open、number field not covered——05/06 的陈述与 Scholze Theorem 2.11/2.12、Remark 1.9、Ben-Zvi §6 一致；00/01/04 仅页码/引文需修。
10. **GW21 自我定位**：摘要原文 “a gauge-theoretic interpretation”，§1 p.4 “place the analytic version ... in the gauge theory framework”，不是 proof；Hitchin 量子化、oper、Hecke 算符、BAA/corner、chiral algebra、附录 B 正定性等物理推导/猜想的定位准确。

---

## 3. 未核 / 无法判定清单

1. **余下 27 张图版未逐图像素审读**：仅目视 glp-01–07、11、13；glp-08、09、10、12、14–36 仅根据正文图注、`figure_map.tsv` 与 `FIGURE_CREDITS.md` 做文字核对。图注是否逐点对应图上文字（尤其 §6/§7 的 21 张图）仍可能遗漏，合稿前必须补一次目视审读。
2. **W21 原幻灯片**不在库中；本次仅通过 `papers/WIT-2021-ATIYAH-LANG` 的幻灯片译本与 `底本对应表.tsv` 核验 slide 号与内容，未对原 PDF/录像逐页比对。slide 号若与底本有偏移，引用可能错位。
3. **GLC I–V 原文**：仓库只有译本/资料卡，本次未下载其 PDF；只核了 Scholze/Ben-Zvi 转述与 `sources.tsv` 的版本号，未逐一定位 GLC I–V 的节/定理。正文只引“§1”等，若最终需要引主定理编号，必须补核。
4. **GW21 附录 B/C/D 的细节**：只核了 §1、§2、§3.1、§5、§7、§9 的关键页与附录 B 的部分内容；附录 C 的 oper 截面恒等式、附录 D 的奇异波函数局部模型未逐式核对。
5. **G21、FG20、G16、W09-6D 的页码**：只抽查了 05 的若干引用（K08、GW21、Scholze、Ben-Zvi、GW08B 开头）；FG20/G21/G16 的大量页引（尤其 §7.1 p.56–57、§8 p.64–75、G21 §3.1–3.4 p.21–27 等）未逐页回原 PDF。若这些页引对最终页码表重要，需 W5 自行回核。
6. **KW06 [26] 与 W15 是否同一文稿**：KW06 参考 [26] 的题名与 W15 不同；W15 在内容上履行了该承诺，但无法从 KW06 直接证明“也就是 W15”。见 R1-024。
7. **`sources.tsv` 的 35 条与附录 D.7.1 的 6 条补充**：未由 lead 最终裁决是否并入主表；本轮未改动任何源文件。
8. **外部 GT24、AFO25、BZN16**：只根据 arXiv 摘要/仓库说明核对元数据与“提案/已证/综述”定位，未逐页读全文；05 对它们的定位（GT24 proposal、AFO25 单链已证变形块同构、BZN16 Betti 综述）与摘要一致，但具体页引未逐条核。
9. **W11/W14/MW13 的正文页引**：已核 MW13 61 PDF 页/印刷 1–60、W11 18 页、W14 26 页；W07/W11/W14 的具体节/页仅抽查（如 W07 维数公式 p.16），未全部回核。
10. **`qa.py` 的 “W6”**：在章节正文中未找到明确的 `W6` 引用；可能是引用解析/全角符号误切，需写手确认是否有残留简称。

---

## 4. 未见问题但高风险，需作者注意

1. **p.207 的冲突必须与 p.77/p.184/p.198 一并处理**：这是本轮新发现的源内冲突（R1-003）。若只在 §6.3 修文字、不在 §7.2 与附录 F.2 登记，读者按 Table 2 会认为“c.c. 膜与其镜像同型”是本文的定理，而不是 KW06 的原文冲突。
2. **W15 的侧别冲突**：W15 §5.1/§5.2 与 §1/§4.2 的表述不一致（R1-008）。本稿的“电在 ^LG、磁在 G”选择正确，但必须让读者看到 W15 原文也有相反写法，否则会被指为“只引对自己有利的页”。
3. **2024 证明的“逻辑独立”**：正确，但目前的引文把否定判断归给 Scholze p.19（R1-013），并漏了 number-field 的 Remark 1.9 p.10（R1-014）。这是全稿最常被外部检查的两句话，建议统一为“Scholze 列出的证明工具 + 本文编者判断”。
4. **n_g 与对偶群的整体形式**：01/02/03 大体正确，但 04 出现“单连通→n_g=1”的硬错（R1-009），01 的 Sp/Spin 对偶对与本章表格冲突（R1-007）。这两处都可能被数学读者直接抓。
5. **图片资产布局**：LaTeX 构建能过不代表 Markdown 交付能过；`qa.py` 的图片检查、`assemble.py` 的路径重写、`figure_map.tsv` 三处需同时修（R1-001）。若只复制到 `assets/figures` 而不改检查，最终 QA 仍会误报。
6. **`sources.tsv` 覆盖**：W11/W14/MW13 是 §11 正文直接引用，不能长期只放在附录补充表；验收 A 明确要求 sources.tsv 覆盖全部正文简称（R1-015）。
7. **图注 vs 图内容**：已目视的 9 张图中，glp-02、glp-04 的图注有“Hecke 特征层/两个方向”的轻微不精确（R1-022）；余下 27 张未目视，尤其图 6-7 至 6-13、7-1 至 7-4 涉及膜型/本征膜/三角，建议逐图对照原图文字。
8. **K08QGL 的页码**：全稿大量引用 K08QGL，但 PAGE_RULES 的偏移（PDF=印刷+1）容易被忽略；本报告只抓了公式 (1) 的 p.2→p.1（R1-011），其他 K08 页引（如 §4 p.7–8、§5 p.10–12、§6.3 p.14–16）未逐页核，作者应整体复核。
9. **GW21 的“interpretation”定位**：05 处理得很好；但 04 在 §8 末尾引 GW21 §1 p.4 时只作接口，若后续把 GW21 的“gauge-theoretic interpretation”写成“证明”，仍会违背 FACT_CHECK。建议把 05 的表述定为全稿统一口径。
10. **附录 F 的审查回填**：F.3 目前明确留了“待 lead 提供 REVIEW*.md 后回填”的唯一行；本报告生成后应据此回填 issue 编号与关闭情况，不能把“尚未生成”留在终稿。

---

## 5. 对 lead 的处理建议（按顺序）

1. **先修 R1-001（图片路径）与 R1-015（sources.tsv 简称）**：这是机械门与交付门，改完重跑 `qa.py` 并确认 `UNKNOWN ABBREV` 清零、图片在章节/final md 下均可解析。
2. **再修 R1-002（S²）、R1-003（p.207）、R1-004/005/006（§3 的核心物理叙述）**：这些涉及事实/公式/归属，优先于文字润色。
3. **统一全稿四个“跨章一致性”问题**：n_g 的“单边/单连通”（R1-007/009/018）、Sp/Spin 对偶对（R1-007）、W15 侧别冲突（R1-008）、Scholze 页码/独立性表述（R1-013/014）。
4. **清理重复的错误引文**：`KW06 §5.6 p.125`（R1-010，4 处）、F09 caveat 页（R1-012）、K08 p.2（R1-011）、KW06 §4 p.37（R1-019）、F09 §3 p.13（R1-005）。
5. **补充/修正冲突登记**：p.207（R1-003）、p.125 不应列为冲突（R1-017）、W15 §5.1/5.2（R1-008）。
6. **最后做图版目视审计**：至少覆盖 glp-08 至 glp-36（29 张），特别是图 6-7 至 6-13 与 7-1 至 7-4；图注与图内容不一致属于 blocker 级。
7. **修订后跑第二轮**：本报告生成后，请将 issue 编号、修订状态与 reviewer 复验结论填入附录 F.3；未关闭的 blocker/major 不应进入交付。

---

*报告完。所有依据均来自公开 arXiv/作者主页 PDF、仓库内原始工程文件与用户提供的工程底账；未使用新闻稿或二手网页摘要作为事实依据。*
