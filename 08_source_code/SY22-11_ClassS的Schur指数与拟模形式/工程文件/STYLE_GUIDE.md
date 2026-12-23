# SY22-11 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md`、`17_仓库理念与上传规范.md` 与任务书；本篇差异以本文件为准。底本：Christopher Beem, Palash Singh, Shlomo S. Razamat, *Schur Indices of Class $\mathcal S$ and Quasimodular Forms*, arXiv:2112.10715v1 [hep-th]，2021-12-20，14 页。术语冻结表 `工程文件/work/glossary.tsv`（127 条）、定义 `work/definitions.tsv`（22 条）、疑点 `work/疑点清单.tsv`（18 条 y01–y18：已解 11、存档 7、未解 0）、通读笔记 `work/通读笔记.md`。

## 一、底本、版本与页码

- 唯一底本：`source/main.pdf`（14 页，302,196 字节；arXiv:2112.10715v1，PDF p1 题名/摘要/正文开头；p14 文献末尾）。arXiv e-print 下载为 `arxiv_src/src.tar.gz`（25,720 字节，gzip 单文件）；解压得 `arxiv_src/Quasimodular.tex`（1157 行，90,436 字节，revtex4-2 双栏）。两者 L4，被工程 `.gitignore` 排除，不入库。
- **页码约定**：所有卡片、报告里的「底本页」均写 **PDF 页码 pN**（1–14）；正文印刷页与 PDF 页相同（p1–p14）。`work/pages/p001–p014.txt` 为 mutool 抽取。
- 规范源 `work/src_chunks/chNN_src.tex` 是译手唯一依据。`tools_split.py` 只做显示层规范化（去注释、去 widetext、acknowledgments→`\section*`、剥 `\texorpdfstring`、`\cal`→`\mathcal`、附录公式编号重置、抽参考文献）；**数学逐字未改**。原始 `arxiv_src/Quasimodular.tex` 保留不动。
- 公式编号：正文 (1)–(57)，附录 (A1)–(A18)。主前导区 `源码/preamble.tex` 已定义 `\mtbE`、`\colonequals`、`\half` 等宏；`ch13` 首行 `\appendix` 后的两行命令由规范源加入，必须原样保留。编译后由 Lead 逐号核对。

## 二、文体与语言

1. 现代汉语数学物理论文语体：准确、简洁、逻辑重心清楚；可拆英文长句，但不删条件、不增删论证、不改变作者语气强弱。`we find / we propose / it is natural to expect / we conjecture` 分别译「我们发现／我们提出／自然预期／我们猜测」，不得升级为「证明了」「必然是」。`conjectural Ansatz` 作「猜想性拟设」；`empirically` 作「经验上」。
2. 消灭翻译腔：「被……所……」「进行……的讨论／计算／研究」「对于……而言」「使得……得以……」改主动简洁中文；一句过长（>70 汉字，公式列举可放宽）应断句；连续「的」不超三个。
3. 英文术语、拉丁人名、群名与汉字间留半角空格。中文全角标点：，。；：？！（）「」“”《》——。英文引号 ``…'' 改中文全角引号“……”（数学环境/`\text{}`/`\cite` 内不动）。行内公式句末标点放公式外。不要用中文直角引号混 ASCII 引号。
4. 人名一律保留拉丁：Beem、Singh、Razamat、Schur、Dedekind、Eisenstein（术语表中译「艾森斯坦级数」，人名语境保留）、Bernoulli、Fourier、Jacobi、Möbius、Ramanujan、Serre、Frobenius、Wronskian、Argyres、Douglas、Pan、Peelaers、Zagier、Zwegers、Kontsevich、Soibelman、Dabholkar、Shao、Perelstein、Mathur、Mukhi、Sen、Eguchi、Ooguri、Franc、Mason、Bourdier 等。`Yang--Mills` 译「Yang–Mills」保留拉丁；`Kac--Moody` 保留；`quasi-Lisse`、`Ansatz`、`mock`、`TQFT`、`VOA`、`MLDE`、`BPS`、`qYM` 按 glossary。
5. 数学公式中的人话不译；正文提及英文术语时按 glossary。首次出现的缩写可括注：如「顶点算子代数（VOA）」「模线性微分方程（MLDE）」「无味的（unflavoured）」「拟设（Ansatz）」「mock 模形式（mock modular form）」。

## 三、数学零改动（硬规则）

1. 所有 `$...$`、`\begin{equation}...\end{equation}`、`\begin{aligned}...\end{aligned}`、`\begin{cases}...\end{cases}`、`\begin{pmatrix}`、`\begin{bmatrix}` 内记号逐字符照 `src_chunks/chNN_src.tex`：上下标、撇号、`\tilde`、`\widetilde`、`\overline`、`\mathfrak`、`\mathcal`、`\mathbb`、`\mathrm`、`\rm`、`\tfrac`、`\dfrac`、`\frac`、`\lfloor`、`\rfloor`、`\left/\right`、`\Big`、`\oplus`、`\bigoplus`、`\otimes`、`\sim`、`\equiv`、`\colonequals`、`\lesssim` 等全部照抄。可重新缩进/断行，**不可**改任何符号、增删 `$`、改环境名或 `\label` 位置、加 `\tag`/`\nonumber`。
2. 源文公式中并无含人话的 `\text{}`；见到 `\text{...}`、`\mbox{...}`、`\rm` 一律原样。绝不要「顺手修正」原文疑似笔误（特别是 y06 重复的 $P^{(2)}_{2,0,1}$、y09 的 $2k+2\lfloor t/2\rfloor$、y08 的 $\widetilde{\mathcal M}$）：照源排。定稿共 2 条新增蓝色 `\zhnote`：ch10 的 y06（译手按契约写入）与 ch01 的 y15（Lead 复核时加入，说明 LMDE 疑为 MLDE 笔误）；其余块不新增。
3. `\label`、`\ref`、`\eqref`、`\cite` 的键与数量不可改、不可增删。`\cite{A,B}` 原样；不要把 `\cite` 改为硬编码 `[n]`。标题里的 `\label{...}` 保留在标题参数内原位置。`\footnote{...}` 原文 9 条照译保留（ch01 2 条、ch07 3 条、ch12 4 条）；定稿 `\zhnote` 共 2 条（ch01 y15、ch10 y06），其余块不新增。
4. 公式外的数学宏 `\mtbE`、`\Theta`、`\Gamma`、`\eta`、`\tau`、`\mathcal I`、`\mathfrak a_1` 等不能在正文丢失 `$`；行内数学分隔符成对。`\eta`-剥离指数里的连字符、源中 `q$-series` 等恢复为正常 `$q$-级数`。
5. `\section`／`\subsection` 的标题译法已冻结（保留各自 `\label`）：
   - `\section{\label{sec:exact_schur_indices}Exact Schur Indices}` → `\section{\label{sec:exact_schur_indices}精确的 Schur 指数}`
   - `\subsection{\label{subsec:class_S_a1_experiment}Class ... indices of type ...}` → `\subsection{\label{subsec:class_S_a1_experiment}$\mathfrak a_1$ 型的 class $\mathcal S$ 指数}`
   - `\subsection{\label{subsec:a2_class_S}...}` → `$\mathfrak a_2$ 型的 class $\mathcal S$ 指数`
   - `\subsection{\label{subsec:a3_class_s_results}...}` → `$\mathfrak a_3$ 型的 class $\mathcal S$ 指数`
   - `\subsection{\label{subsec:n4_results}...}` → `$SU(N)$ $\mathcal N=4$ 超 Yang--Mills 理论`
   - `\section{\label{sec:structure_and_lessons}...}` → `结果的一般结构与一般启示`
   - `\subsection{\label{subsec:quasimodular_mlde}...}` → `拟模形式与 MLDE`
   - `\subsection{\label{subsec:schur_quasimodular}...}` → `Schur 指数与拟模形式`
   - `\subsection{\label{subsec:class_S_a1_quasimodualr}...}` → `$\mathfrak a_1$ 型 class $\mathcal S$`
   - `\subsection{\label{subsec:higher_rank_quasimodular}...}` → `高秩 class $\mathcal S$ 与 $\mathcal N=4$`
   - `\section{\label{sec:summary_dicussion}Further Comments}` → `\section{\label{sec:summary_dicussion}进一步评论}`
   - `\section{\label{app:modular_forms}Modular Forms and MLDEs}` → `\section{\label{app:modular_forms}模形式与 MLDE}`
   - `\section*{Acknowledgments}` → `\section*{致谢}`
   标题内的 `\texorpdfstring` 已由规范源剥除；不要加回。`\appendix` 后两行编号设置命令不要改写或删去。
6. 源文 `\cite` 涉及 48 条参考文献（英文照录）；不要自行补年份/卷页/DOI。`\footnote` 内若有 `\cite`、数学等照源保留。

## 四、术语冻结（摘要；完整见 `work/glossary.tsv`）

- **指数族**：Schur index=Schur 指数（全篇统一「指数」，不写指标）；superconformal index=超共形指数；unflavoured=无味的（首现括注 unflavoured）；flavour=味；Schur limit=Schur 极限；superconformal field theory (SCFT)=超共形场论（SCFT）；vacuum character=真空特征标；η-stripped index=η-剥离指数；quasimodular form=拟模形式（不写「准模」）；Eisenstein series=艾森斯坦级数（全篇统一；不写 Eisenstein 级数或爱森斯坦）；twisted Eisenstein series=扭艾森斯坦级数；mock modular form=mock 模形式（保留 mock，不写「假模」）；mock modularity=mock 模性。
- **模形式与 MLDE**：modular form=模形式；holomorphic modular form=全纯模形式；full modular group=全模群；congruence subgroup=同余子群；principal congruence subgroup=主同余子群；weight=权；depth=深度；mixed-weight=混合权重的；weight k and depth at most p=权 $k$、深度至多 $p$；modular transformation=模变换；anomalous transformation=反常变换；second Eisenstein series=第二艾森斯坦级数；modular discriminant=模判别式；Dedekind eta function=Dedekind η 函数；Ramanujan–Serre derivative=Ramanujan–Serre 导数；Ramanujan identities=Ramanujan 恒等式；Wronskian index=Wronskian 指标；indicial root=指标根；monic=首一的（monic）／monic；modular linear differential equation (MLDE)=模线性微分方程（MLDE）；weight zero=权零；modular vector=模向量；vector-valued modular function/form=向量值模函数／模形式；logarithmic=对数的；Frobenius solution=Frobenius 解；filtered ring=滤过环；graded filtered ring=分次滤过环。
- **群与级数**：$\Gamma_1=\mathrm{PSL}(2,\mathbb Z)$ 照源；$\Gamma(N)$、$\Gamma_0^0(3)$（源如此）、$\Gamma(2)$、$\Gamma^0(2)$ 照源不改；$\Theta_{r,s}$、$\theta_2,\theta_3$、$\mtbE_{2k}$、$\Delta(\tau)$、$\eta(\tau)$ 照源。theta constant=θ 常数；Jacobi theta function=Jacobi θ 函数；Bernoulli number/polynomial=Bernoulli 数／多项式；elliptic modulus=椭圆模数；complete elliptic integral of the first/second kind=第一类／第二类完全椭圆积分；hypergeometric function=超几何函数；elliptic integral=椭圆积分。
- **场论与 class S**：class $\mathcal S$=class $\mathcal S$（不写「类 S」）；4d $\mathcal N=2$ SCFT=四维 $\mathcal N=2$ 超共形场论；$\mathcal N=4$ super Yang–Mills=$\mathcal N=4$ 超 Yang–Mills；puncture=穿刺点；maximal puncture=极大穿刺点；minimal puncture=极小穿刺点；regular puncture=正则穿刺点；irregular puncture=不规则穿刺点；twisted puncture=扭穿刺点；genus=亏格；unpunctured=无穿刺点的；trinion=trinion（三穿刺球面，首现括注，保留英文）；three-punctured sphere=三穿刺球面；torus=环面；punctured sphere=带穿刺点的球面；gauge algebra=规范代数；gauge group=规范群；rank=秩；free hypermultiplet=自由超多重态；fundamental hypermultiplet=基本超多重态；line defect=线缺陷；surface defect=面缺陷；contour integral=轮廓积分；Lagrangian=拉格朗日的；asymptotically free=渐近自由的；strongly coupled=强耦合的；twisted class S=扭折 class $\mathcal S$（首现括注 twisted class $\mathcal S$）；2d/4d correspondence=2d/4d 对应；topological string theory=拓扑弦理论；A-model=A-模型；UV curve=紫外曲线；qYM=qYM；BPS state=BPS 态；wall-crossing=穿墙；β function=β 函数。
- **其他**：TQFT=拓扑量子场论（TQFT），TQFT form=TQFT 形式；partition function=配分函数；zero-area limit=零面积极限；q-Pochhammer symbol=q-Pochhammer 符号；q-deformed two-dimensional Yang–Mills=q-形变二维 Yang–Mills；quasi-Lisse vertex operator algebra=拟 Lisse 顶点算子代数（VOA）；rational VOA=有理顶点算子代数；admissible level affine Kac–Moody VOA=可容许水平仿射 Kac–Moody 顶点算子代数；central charge=中心荷；Ansatz=拟设（Ansatz）；closed form=闭式；q-series=q-级数；leading behaviour=领头行为；constant term=常数项；eta-stripped index=η-剥离指数。
- 术语表未列的新词：优先沿用相邻 SY22-03/05/07/10 已冻结译名；仍无把握则保留英文并在 `reports/chNN.md` 记「术语新见」；不擅改共享 glossary/TERMS。

## 五、结构与公式编号

- 成品 article + ctex(Fandol) 11pt A4 单栏，2.3cm 边距，1.15 行距；`源码/preamble.tex` 固定。正文 3 个 `\section`（自动 1–3）、8 个 `\subsection`（§1.1–§1.4、§2.1–§2.4）、1 个附录 `\appendix` 后 `\section`（自动 A）、1 个 `\section*{致谢}`；全部 14 块共 75 个 `equation`（正文 57 + 附录 18），与底本同号；无图、无表、无定理环境，不新增。
- `源码/refs.tex` 为 48 条英文参考文献照录（`thebibliography`），不译不改。源中 ``…'' 引号在正文译成中文引号，在参考文献/公式内保留。
- 所有 `\begin{...}`/`\end{...}` 环境名与个数必须与规范源块一致（含 `equation`、`aligned`、`bmatrix`、`pmatrix`、`cases`、`small` 不是环境等）；不能新增 `center`、`quote`、`itemize`、`proof` 等环境。标题中的 `\section`/`\subsection` 条数也必须一致。

## 六、逐块自检与交付

1. 每译手只写自己的一块：`源码/chunks/chNN.tex`、`工程文件/work/handoff/chNN.md`（约 200 字衔接）、`工程文件/work/reports/chNN.md`（≥5 行：块、完成、公式/引用保留、自查或疑点、术语新见）。不得改 main/preamble/共享 glossary/definitions/疑点/契约/其他块；不做 git；不跑 xelatex；不改 `source/`、`arxiv_src/`、全局术语表、施工表。
2. 交稿前逐段对读 `work/src_chunks/chNN_src.tex`：无漏句、漏段、漏脚注；每个 `\begin{equation}...\end{equation}`、`\begin{aligned}...\end{aligned}`、`\begin{cases}...\end{cases}`、`\begin{pmatrix}...\end{pmatrix}`、`\begin{bmatrix}...\end{bmatrix}` 公式体逐字符照抄；`$...$` 行内数学逐字符照抄（顺序可随中文语序调整，但不能丢/改）。`\label`、`\cite`、`\ref`、`\eqref` 键原样；`\footnote` 原文照译保留。
3. 中文间无半角 `,;:!?`；无 TODO/待补/待核/???；无残留英文整句（术语/人名/缩写按规则保留）；无「见原文」；不新增 `\zhnote`（定稿仅有 ch10 的 y06 与 Lead 在 ch01 加的 y15，且都用确切文本与 `[依据：...]`）。
4. `ch10` 在式 (46) 后必须插入：
   `\zhnote{原文此处连续两个分解式的左端均印作 $P^{(2)}_{2,0,1}$；第二式疑为 $(2,0,2)$ 或 $(2,1,0)$ 之误，译文照源未改。[依据：原书 PDF p9 式 (46)；疑点 y06。]}`
   定稿插入位置为下一段行内「继续增加极小穿刺点时」之后（Lead 版式微调，使注码不单独成行）；不改变公式体。其余块不新增 `\zhnote`（ch01 y15 由 Lead 复核时加入）。
5. Lead 之后跑 `tools_checkchunks.py -v`、`tools_matheq.py -v`、`tools_finalize.py`、`translate_kit.py gate/check/contract`、`check_delivery.py`，并另派独立只读审校。翻译交付后由 Lead 逐块对读、修术语/标点/漏译，并补全 BRIEF/HANDOFF/check_report。

## 七、原文脚注与译注体例

- 原文 9 条脚注全为黑色 `\footnote{...}`，照译保留：ch01（2 条：附录定义特殊函数；全模群按 MLDE 不变群理解）、ch07（3 条：亏格二 VOA 近况文献；η 幂剥离约定；最小 MLDE 可带非零 Wronskian 指标）、ch12（4 条：第二叶记法；线缺陷模向量＝面缺陷模向量；S.S.R. 致谢 Dabholkar/Shao/Oren Perelstein；$\mathcal N=1$ 推广）。注意：$N_f<4$ 非共形与 Kontsevich–Soibelman 穿墙是**正文**（带 `\cite{Cordova:2016uwk,DFDZ}`、`\cite{Kontsevich:2008fj}`），不是脚注。不要删并、不要改成 `\zhnote`。
- `\zhnote{...}` 为蓝色【译注】脚注，定稿共 2 条：ch10 y06（带 `[依据：原书 PDF p9 式 (46)；疑点 y06。]`，成品注 7）与 ch01 y15（`原文此处作 LMDE，疑为 MLDE（模线性微分方程）的笔误；译文照源保留。[依据：原书 PDF p1–p2 源行 83；疑点 y15。]`，成品注 3）。不写无依据的解释性长注；不写黑名单来源。

## 八、已知原文问题（详见 `work/疑点清单.tsv`）

- y01：revtex 显示层规范化（widetext/acknowledgments/texorpdfstring/\cal）；数学未改。
- y02：编号正文 (1)–(57)、附录 (A1)–(A18)，由 `ch13` 的编号设置实现。
- y04：p3 "in given" 按 "is given" 语义译，不保留病句。
- y05：p7 "the Schur as a whole" 按「Schur 指数整体上」译。
- y06：p9 式 (46) 连续两行左端都是 $P^{(2)}_{2,0,1}$——照源保留，ch10 加蓝注说明。
- y15：p1–p2 行 83 的 `LMDE` 系 `MLDE` 笔误——照源保留，ch01 加蓝注说明（Lead 复核添加）。
- y16：p3 行 152 正文 $a_{g-1}^{(g,0)}$ 与式 (10) 的 $\mathfrak a_{g-1}^{(g,0)}$ 花体不一致——照源。
- y17：p6 式 (26) 的常数项 $5/7618$ 分母可疑——照源存疑。
- y18：p4 行 280 `we present only address` 语法小疵——按语义自然译出。
- y07：p7 一处英文括号未闭合，译文用完整中文括号。
- y08：p10 式 (53) $\widetilde{\mathcal M}$ 与 $\widetilde M$ 混用，照源不改。
- y09：p9 式 (47) 末项权 $2k+2\lfloor t/2\rfloor$ 照源，不改。
- y10：p7 $\eta(q)$ 与 $\eta(\tau)$ 混用，照源不改。
- y11：p8 $n=0$ 导数的 $\widetilde M_0^0$ 写法照源。
- y12：48 条参考文献只作机械键核对，未逐条外部元数据核验；照录不译。
- y13：p11「$\mtbE_2$ 是 mock 模形式的简单例子」照原文译；mock 与拟模形式区分。
- y14：p11 关于指标 $4-N_f$ 与 β 函数的物理陈述照译，不展开、不重算。


## 九、定稿复核补记（2026-12-24，review11 后）

- 定稿术语/文风仍按本指南；review11 提出的 R11-01（ch07 $\eta^2\mtbE_2$ 说明句）、R11-02（ch11 分解式指代）、R11-03（注 11 锚点分页）已由 Lead 修订并复核：ch07 改为「$\eta(\tau)^2\mtbE_2(\tau)$（即把 $\eta(\tau)^4$ 乘到式 (32) 左端的 $\eta(\tau)^{-2}\mtbE_2(\tau)$ 上所得）」；ch11 改为「第一、第三个分解式（$P^{(3)}_{2,0}$ 与 $P^{(3)}_{3,0}$）／第二个分解式（$P^{(3)}_{0,3}$）」；ch12 最后一句的脚注 11 标记移到句号前用 `\nobreak` 与句相连（成品 p14 页脚 8–11，不再孤立 p15 页首）。R11-07（theta→θ）已采纳：ch05/ch12 正文用 `\ensuremath{\theta}` 排印，不改公式 token；R11-06（英文序数词尾）按「数学零改动」保留源行内数学照排。
- 定稿计数：14 块、**9504** 汉字、75 编号式、451 行内数学、9 原脚注、2 蓝注、48 文献；成品 **19 页、469,628 字节、SHA-256 `5586c11748f6297b1a199d106fea33329ee7301afa660b8bdbc9fc35ab9519a3`**（以最终 `work/check_report.md` 与 `HANDOFF.md` 为准）。
- 译手阶段的 `work/handoff/*`、`work/reports/chNN.md` 是各译手交稿时的历史快照（例如 ch01 当时未加 y15，ch10 当时把 y06 写在式后）；终验事实以 Lead 定稿、`work/check_report.md`、`reports/Lead验收记录.md` 与本指南第九节为准。
