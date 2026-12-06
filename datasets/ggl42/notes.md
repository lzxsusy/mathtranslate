# 42 · Ben-Zvi–Nadler《Nonlinear Traces》通读笔记

## 0. 这篇是什么

- 出处：[arXiv:1305.7175v4](https://arxiv.org/abs/1305.7175)，37 页；2013-05-30 v1，2019-06-05 v4（最终版），收于 *États de la Recherche: Derived Algebraic Geometry*（Panoramas et Synthèses, Société Mathématique de France）。
- 一句话：把高阶代数里的「迹 / 维数」与导出代数几何的「层论」拼在一起，证明对偶化范畴的维数就是 Hochschild 同调、字符就是圈空间上的体积形式，并把 GRR、Atiyah–Bott–Lefschetz、Frobenius–Weyl 字符公式统一成「迹沿圈映射的积分」。
- 页码说明：本篇 PDF 页 = 印刷页（p002 页脚印 2，p036 起参考文献），全文页码一律用 PDF 页序。
- 读法提醒：技术密度高，但 §2 是全篇的「概念地图」，可以先读；§3（范畴论迹）与 §4（几何迹）是两条平行路线，§5 才把两者接到 sheaf theory 上收口。公式编号很少，论证主要靠交换图，读时建议同时对照 p.10 与 p.25 两张「对应=双模」的图。

## 1. 骨架（节标题 → 一句话）

| 节 | 页 | 一句话 |
| --- | --- | --- |
| §1 Introduction | p2 | 提出「非线性迹」纲领：维数=Hochschild、字符=沿圈空间的积分。 |
| §1.1 Summary | p2 | 铺陈 Setting 1.1、圈空间、两个 sheaf theory（Q!、D），并陈述主定理 Theorem 1.4。 |
| §1.2 Motivation | p6 | 把迹放进 TFT / cobordism hypothesis 的传统，说明为何要一般化到任意对偶对象。 |
| §1.3 Acknowledgments | p7 | 致谢与基金。 |
| §2 Overview | p7 | 用最少的范畴论把「迹—维数—圈空间—积分」讲一遍。 |
| §2.1 Categorical traces | p7 | 对偶对象、求值/余求值、Tr(Φ)、dim(A)，以及 dgCat 的例子。 |
| §2.1.1 Functoriality of traces | p8 | continuous 态射、dim(f)、抽象 GRR、字符 [V]。 |
| §2.2 Geometric traces | p9 | 对应范畴 Corr_k 中叠自对偶，dim(X)=LX，自对应迹=不动点。 |
| §2.3 Sheaf-theoretic traces | p12 | sheaf theory 作为对应范畴的表示，Prop 2.16 给出 HH_*(S(X))≃ω(LX)。 |
| §2.3.1 Examples | p14 | Q!、D、Q 三种理论的体积形式长什么样。 |
| §2.3.2 Integration formulas | p15 | Thm 2.21：dim(f_*)≃∫_{Lf}，相对迹≃沿不动点积分。 |
| §3 Categorical traces | p16 | 抽象地、在任意对称幺半 (∞,2)-范畴里重做一遍迹与维数。 |
| §3.1 Preliminaries | p16 | 固定 A，取 ΩA=End(1_A)，例子 Alg(C)、dgCat_k。 |
| §3.2 Dualizability | p17 | 对偶数据、态射的三种打包、左/右 dualizable 态射。 |
| §3.3 Traces and dimensions | p19 | Def 3.9 定义 Tr、dim；Thm 3.14 给 S¹-作用；Prop 3.15 循环性。 |
| §3.3.1 Cyclic symmetry | p20 | 循环性 m(Φ,Ψ) 与 BV homotopy，是 S¹-作用的最低层。 |
| §3.4 Functoriality of dimensions | p21 | continuous 态射给出 dim(Ψ)，Prop 3.21 与复合相容。 |
| §3.5 Functoriality of traces | p23 | Def 3.24 相对迹 Tr(Ψ,ψ)，Prop 3.27 复合相容，Remark 3.28 loop category。 |
| §4 Geometric traces | p24 | 在 Corr_k 中把上一节的抽象构造几何化。 |
| §4.1 The correspondence category | p24 | Corr_k 与 Corr^prop_k 的定义、2-态射的选择。 |
| §4.2 Traces of correspondences | p25 | Prop 4.1：叠自对偶，迹=相对圈空间，图迹=不动点。 |
| §4.3 Functoriality of dimensions | p27 | Prop 4.3 图对应的伴随，Lemma 4.4 循环性，Prop 4.5 dim(F)≃Lf。 |
| §4.4 Functoriality of traces | p29 | Prop 4.8 相对迹≃τ(f,s)。 |
| §5 Sheaf-theoretic traces | p29 | 把 §4 的几何结论经 sheaf theory 送到 dgCat。 |
| §5.1 1-categorical consequences | p30 | Prop 5.2：自对偶、!-张量、投影公式、积分核。 |
| §5.2 Integration formulas | p31 | Prop 5.3（HH≃ω(LX)）、Prop 5.4—5.6（积分=伴随的余单位）。 |
| §5.3 Ind-coherent sheaves and D-modules | p33 | Thm 5.7（[GR2]）、Thm 5.9（[DG] QCA）、Thm 5.10（QCA 版主定理）。 |
| References | p36 | 参考文献（含两条同标 [BN10b]，见勘误 E3）。 |

## 2. 主定理清单

| 编号 | 页 | 一句话 |
| --- | --- | --- |
| Setting 1.1 | p2 | stack 取 QCA 导出叠或 ind-inf-scheme；proper=proper+schematic，可换成 ind-proper。 |
| **Theorem 1.4** | p4 | 主定理：(1) HH_*(S(X))≃ω(LX)；(2) proper f 的推前=沿 Lf 的积分；(3) GRR：[f_*M]≃∫_{Lf}[M]；(4) ABL：[f_*M]\|_g≃∫_{Lf}[M]\|_{X^g}。 |
| Prop 2.4 | p8 | continuous f 给 dim(f)，且与复合相容（抽象 GRR）。 |
| Cor 2.5 | p8 | 对象 V 的字符 [V]=dim(V)，满足 [f_*V]=dim(f)∘[V]。 |
| Prop 2.10 | p10 | Corr_k 中任意叠可对偶，dim(X)=LX；f 作为对应 continuous ⟺ f proper，dim(f)=Lf。 |
| Prop 2.14 | p12 | 自对应迹=Z\|∆；自映射迹=不动点；相对迹=τ(f,α)。 |
| Def 2.15 | p13 | sheaf theory=对称幺半 (∞,2)-函子 Corr^prop_k→dgCat_k。 |
| Prop 2.16 | p13 | dim(S(X))≃ω(LX)，Tr(S(Z))≃ω(Z\|∆)，S¹-等变。 |
| **Thm 2.21** | p15 | dim(f_*)≃∫_{Lf}；相对迹 Tr(f_*,α)≃∫_{τ(f,α)}。 |
| Def 3.3 / 3.7 / 3.9 | p17/p19/p19 | 对偶对象；左/右 dualizable 态射；Tr(Φ)、dim(A)。 |
| **Thm 3.14** | p20 | 任意对偶对象 A 的 dim(A) 上带 canonical S¹-作用。 |
| Prop 3.15 | p20 | 循环性 m(Φ,Ψ):Tr(ΦΨ)≃Tr(ΨΦ)，最低层循环对称。 |
| Def 3.19 | p21 | continuous Ψ 给 dim(Ψ):dim(A)→dim(B)（四段复合）。 |
| Prop 3.21 | p22 | dim(Ψ∘Φ)≃dim(Ψ)∘dim(Φ)。 |
| Cor 3.22 | p23 | 抽象 GRR：dim(π_*V)=dim(π_*)dim(V)。 |
| Def 3.24 / Prop 3.27 | p23/p24 | 相对迹 Tr(Ψ,ψ) 及其复合相容性。 |
| Prop 4.1 | p25 | 叠自对偶；对应转置=反向；迹=相对圈空间；图迹=不动点。 |
| Prop 4.3 / Lemma 4.4 | p27 | 图对应的右伴随与循环性 m 的几何等同。 |
| Prop 4.5 | p28 | proper f 的 dim(F)≃Lf（S¹-等变）。 |
| Prop 4.8 | p29 | 相对迹 Tr(f,s)≃τ(f,s)。 |
| Prop 5.2 | p30 | S(X) 自对偶；f^! 与 f_* 互转置；!-张量、投影公式、积分核。 |
| Prop 5.3 | p31 | 重述 Prop 2.16，并给 HH_*(S(X))≃Lπ_*Lπ^!k 的证明。 |
| Prop 5.4 / 5.5 / 5.6 | p32/p32/p33 | 单位/余单位=积分；dim(f_*)≃∫_{Lf}；相对迹=∫_{τ(f,s)}。 |
| Thm 5.7 | p33 | [GR2] Q! 是 right-lax 对称幺半函子，在 ind-inf-scheme 上 strict。 |
| Thm 5.9 | p34 | [DG] QCA 叠的 Q!、D 自对偶；重整化推前 f_• 及其 base change。 |
| **Thm 5.10** | p35 | QCA 版：Thm 1.4 的三条结论对 QCA 叠成立。 |

## 3. 与已译 01/02/06/11/16/23/28/36 的接口

- **01 Kapustin–Witten（电磁对偶与几何 Langlands）**：接口弱。本文只在 §1.2（p6）把 [KP] 列为「显式计算 Atiyah–Bott 的 derived 贡献」的文献，没有展开 Kapustin–Witten 的对偶论证；若要用，只能把本文的「字符=沿圈空间积分」当作 KW 那套 S-对偶的抽象骨架。
- **02 Gukov–Witten（规范理论、分歧与几何 Langlands）**：无直接接口。本文不讨论分歧（ramification）与曲面上的规范理论。
- **06 Witten（镜像对称、Hitchin 方程与 Langlands 对偶）**：有。p6 明说应用之一是「曲线上 Hecke 函子的迹 = Hitchin 空间的上同调」；§5 的 D-模 sheaf theory 正是这条线路的技术底座。与 06 的 Hitchin 侧可对接：Hitchin 空间的整体体积形式 ↔ 圈空间上的 ω。
- **11 Witten（量子力学路径积分新视角）**：接口是思想性的。本文的「迹=圈空间上的积分」与路径积分里「trace=对圈空间积分」同构，但本文是纯代数几何陈述，没有路径积分测度；可当作 11 的严格化 toy model。
- **16 Frenkel–Witten（几何内窥与镜像对称）**：有。Theorem 1.4(4) 的 Frobenius–Weyl 特例（p5）就是内窥/字符公式的几何版：G 仿射、X=G/K 或 G/B，字符在 g∈G 处的值=不动点簇上的积分；这正是 16 里 endoscopic character 的几何对应物。
- **23 Gaiotto–Witten（四维规范场论中的纽结不变量）**：无直接接口。本文不涉及纽结同调或三维流形。
- **28 Beilinson–Drinfeld（Hitchin 可积系统的量子化与 Hecke 特征层）**：有，且是本文的技术目标之一。p6 的「Hecke 函子的迹」、§5.3 的 D-模（crystals、safe D-模）、p3 的 Q! 与 D 的对比，都是 BD 框架里的对象；本文给的是「Hecke 特征层的字符=沿 Hitchin 纤维化圈映射的积分」这一抽象定理。
- **36 Frenkel（朗兰兹纲领与共形场论讲义）**：有。本文的 Weyl 字符公式（p5）与几何 Langlands 的「字符层」是同一现象的两个面向；与 36 的 CFT 侧接口在「维数上的 S¹-作用=循环对称=共形场论的旋转」这条线上。

另：本库 39/40/41 三篇（Ben-Zvi–Nadler 的 Loop spaces and Langlands parameters、The character theory of a complex group、Elliptic Springer theory）是本文的直接姊妹篇，术语与卡片（导出圈空间、范畴的迹、特征层）应互相引用。

## 4. 核对与勘误

### 外部来源

| # | 来源 | 定位 | 核对内容 | 结论 |
| --- | --- | --- | --- | --- |
| 1 | nLab "derived loop space" | https://ncatlab.org/nlab/show/derived+loop+space | derived loop space 的定义、与 Hochschild 同调复形的关系 | 与 p.3/p.13 一致（LX 上的函数复形=HH 复形） |
| 2 | nLab "Hochschild homology" | https://ncatlab.org/nlab/show/Hochschild+homology | 公式 𝒪(X×_{X×X}X)≃𝒪(ℒX) | 与 p.13 ω(LX) 的读法一致 |
| 3 | nLab "dualizable object" | https://ncatlab.org/nlab/show/dualizable+object | 对偶对象、迹、笛卡尔幺半范畴中只有终对象可对偶 | 与 p.7–p.8 的定义一致；并解释 Corr_k 的自对偶为何不矛盾（对偶发生在 Corr_k 内部） |
| 4 | Ben-Zvi–Nadler, *Loop spaces and connections*, arXiv:1002.3636 | 源文件 §2（已下载到 external/conns） | LX=Map(S¹,X)、光滑时 LX≃T_X[−1]、L(BG)=G/G | 与 p.3 Example 1.2 逐条一致 |
| 5 | 库内 39/40 号包卡片 | out/39_ggl39、out/40_ggl40 的 concept 卡 | 中文定名（导出圈空间）、「自函子迹=Hochschild」、「范畴的迹」 | 定名与本文一致；39 已把 LX 写成 X×_{X×X}X |
| 6 | arXiv abs 页 1305.7175 | https://arxiv.org/abs/1305.7175 | 版本日期、文集信息、页数 | 与 META 一致（v4 2019-06-05，États de la Recherche） |

### 版本差异（v1–v4）

四版源文件（external/v1–v4/main.tex，gzip 单文件）diff 结果：v1↔v2 只差 2 行、v2↔v3 差 27 行，而 v3↔v4 差 989 行、v1↔v4 差 992 行——**v4 不是小修，而是一次改写**，v1–v3 之间基本只动笔误与表述。实质改动集中在三处：

1. **新增 Setting 1.1 与 §1.1 Summary 的框架句**：v4 把「stack」明确限定为 QCA 导出叠或 ind-inf-scheme 二选一，并补上「all proper maps 可换成 ind-proper」的说明；v1–v3 没有这个 setting 环境，QCA 一词全文只出现 1 次（v4 出现 14 次）。
2. **§1.1 的层论段落改写**：v1–v3 说 Q! 与 D 的构造「by Gaitsgory」，v4 改为「ind-coherent sheaves and D-modules constructed by Gaitsgory–Rozenblyum [GR]」，并同步更新 §5.3 的定理归因。
3. **§5.3 整体重写**：v1–v3 的 "Gaitsgory's Theorem"（引 [indcoh,finiteness,crystals,nickbook]）在 v4 变成 Theorem 5.7（引 [GR2, Thm III.3.5.4.3, III.3.6.3]），并新增 Theorem 5.9（[DG] 的 QCA 自对偶与重整化推前 f_• 汇编）与 Theorem 5.10（QCA 版主定理）。这是本文从 2013 预印本到 2019 定稿最重要的实质变化：**主定理的适用范围从「有完整 sheaf theory 的叠」扩到「QCA 叠」**。

四处勘误（E1–E4）在四版中都已存在（E4 除外，它是 v4 新增段落里的拼写），故都不是 OCR 抽取错误，而是作者源文件里的笔误。

### 勘误

**E1（medium）p.12，Prop 2.14(1)**：印作 `Tr(Γg) ≃ X^f = Γ_f ×_{X×X} X`，其中 `Γg` 应为 `Γf`。同一句前半已写「for the graph Γf → X × X of a self-map f : X → X」，且 p.25 Prop 4.1(2) 把同一断言写作 `Tr(f) ≃ Γf|∆X = Γf ×_{X×X} X ≃ X^f`。四版 TeX 同文（v4 main.tex:1092），故为作者笔误而非抽取错误。卡片 `fixed-point-formula` 按订正后写法引用；原文未改，状态记 fixed（指卡片已按订正采用）。

**E2（medium）p.15，Theorem 2.21(2)**：印作 `Tr(f∗, α) ≃ ∫_{τ(f,s)}`，其中 `s` 应为 `α`。同段只给出 `α : Z ≃ X ×_Y W`，而 `τ(f, α)` 的定义在 p.12；字母 `s` 直到 §4.4（p.29）才被定义为「f-态射」。四版同文（v4 main.tex:1340）。卡片 `volume-forms-and-integration` 按 `τ(f,α)` 引用。

**E3（high）p.36，参考文献**：两条不同文献共用标签 `[BN10b]`——`\bibitem[BN10b]{conns}`（*Loop Spaces and Connections*，arXiv:1002.3636）与 `\bibitem[BN10b]{reps}`（*Loop Spaces and Representations*，arXiv:1004.5120）。两篇标题已在 arXiv abs 页分别核实，且 p.3 用 `[BN10b]` 指切复形那篇（conns）。这是**标签重复**，正文按 key 引用仍能编译，但印刷标签会误导；订正为两条各用不同标签（如 [BN10b] 与 [BN10c]）。卡片 `derived-loop-space` 记此条。

**E4（medium）p.34，§5.3.1**：`Corollarys 3.7.14, 4.2.3, and 4.4.7`（同段另有 `Corollarys 8.3.4`）应为 `Corollaries`。该段是 v4 新增（v1–v3 无此句），故为 v4 引入的拼写错误。卡片 `sheaf-theory` 记此条。

另有两类**不列为勘误**的观察：(a) p.5 的 `B/B ≃ eG/G` 中 `e` 应是 `\tilde`（OCR 丢掉了波浪号），不是笔误；(b) p.36 的 `3466`、`97?154` 是页码范围 OCR 噪声（应为 346–366、97–154），也不计入。

## 5. 不懂

1. **Thm 5.7 的 right-lax 到底哪里不够用**：§5.3.1 说「本文明只需 local 结构」，但 §5.2 的 base change 与积分核（Prop 5.2(4)）看起来用了 strict 幺半性。right-lax 的 coherence 在哪些步骤被真正调用，我没能在文本里定位。
2. **QCA 的「重整化推前」f_• 与经典推前的差别**：p.35 说对 Q! 它就是标准推前，对 D 在非 safe 对象上不同于 de Rham 推前；[DG, Example 9.1.6] 把等变上同调换成等变同调的「移位」具体怎么移位，我没算过。
3. **Prop 5.2(4) 的积分核等价**是 1-范畴层面的 `Hom(S(X),S(Y))≃S(X×Y)`；到了 2-范畴（要记录非可逆 2-态射）核该怎么表述，文中没有展开。
4. **Remark 2.23 的 categorification**（stack theories、Harish-Chandra 范畴、dim(Q(X)-mod)=Q(LX)）明确标为「留待未来」，只是猜想；我无法判断它对本文主定理是否必要。
5. **Example 2.8 的 Dennis trace** 与本文的迹（`Tr(Φ)=ǫ∘(Φ⊗id)∘η`）是什么关系？文中只用它说明 dgCat 的例子，没有比较两个 trace。
6. **p.3 的 `[BN10b]` 到底指哪篇**：虽然 E3 已定位为标签重复，但正文每一处 `[BN10b]` 需逐处判断是 conns 还是 reps；我只核了 p.3 切复形一处（应为 conns），其余未逐一核。

## 6. 术语与卡片地图

| 术语 | 定名 | 卡片 |
| --- | --- | --- |
| correspondence category | 对应范畴 | concept/correspondence-category |
| derived loop space | 导出圈空间（别名：自由圈空间） | concept/derived-loop-space |
| trace / dimension | 迹 / 维数 | concept/trace-and-dimension |
| continuous (right dualizable) morphism | 可对偶态射 | concept/dualizable-morphism |
| sheaf theory | 层论（Q!/D-模的六函子层论） | concept/sheaf-theory |
| character [M] | 特征（Chern 字符） | concept/hochschild-character |
| fixed point formula | 不动点迹公式 | concept/fixed-point-formula |
| global volume forms | 整体体积形式 | concept/volume-forms-and-integration |
| cyclic symmetry | 循环对称 | concept/s1-action-and-cyclic-symmetry |
| dim(X)=LX | 维数即圈空间 | deriv/dimension-is-loop-space |
| HH_*(S(X))≃ω(LX) | Hochschild=体积形式 | deriv/hochschild-is-volume-forms |
| GRR | 推前字符=积分 | deriv/character-of-pushforward |
| ABL | 不动点积分 | deriv/abl-from-base-change |

### 术语撞名处理（term_index）

- `derived-loop-space`：去掉别名 `derived loop space` 与 `圈空间`（sy02-31 的 loop-space 卡保留 canonical 名），只留 `导出圈空间`/`自由圈空间`；本卡讲 DAG 中 LX=Map(S¹,X) 的自交，不重复造 sy02-31 的卡。
- `sheaf-theory`：去掉别名 `sheaf theory`（whittaker 的 prelim-shv-functor 保留总名）与 `ind-coherent sheaves`，改留 `层论`/`对应范畴的表示`；本卡只讲 Q! 与 D-模这两套层论作为对应范畴的表示。
- 两处改后 `term_index.py check` 0 撞名；未删卡、未动正文数学。
