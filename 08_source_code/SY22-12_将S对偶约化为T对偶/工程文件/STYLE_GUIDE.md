# SY22-12 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md`、`17_仓库理念与上传规范.md` 与任务书；本篇差异以本文件为准。底本：Jeffrey A. Harvey, Gregory Moore, Andrew Strominger, *Reducing $S$-Duality to $T$-Duality*, arXiv:hep-th/9501022v2 [hep-th]，1995-03-02，14 页。术语冻结表 `工程文件/work/glossary.tsv`（156 条），定义 `work/definitions.tsv`（26 条），疑点 `work/疑点清单.tsv`（20 条），通读笔记 `work/通读笔记.md`。

## 一、底本、版本与页码

- 唯一底本：`source/main.pdf`（14 页，173,489 字节；PDF 元数据 arXiv:hep-th/9501022v2 2 Mar 1995；p1 题名/摘要，p2–p10 正文，p11–p13 Appendix A，p14 References）。原始 PDF 的印刷页码从 p2 的「1」起，**本工程所有「底本 PDF pN」= PDF 物理页 1–14**。
- 原始源：arXiv e-print `hep-th/9501022` → `arxiv_src/src.tar.gz`（13,076 字节 gzip 单文件）→ `arxiv_src/9501022.tex`（919 行，33,360 字节，harvmac）。原始源、PDF、抽取页文 `work/pages/`、页图 `work/orig_pages/`、规范源 `work/src_chunks/` 均 L4，不入库、不粘贴进译文或资料卡。
- `tools_split.py` 已仅做显示／引用层规范化并写出 `work/src_chunks/chNN_src.tex`：\eqn→equation+label，\eqalign/\pmatrix/\matrix→aligned/pmatrix/matrix、深度 0 的 \cr→\\，\foot→\footnote，{\it ...}→\emph{...}，引用键与公式引用→\cite/\eqref，\appendix 后设 A.n 编号。**数学逐字未改**；原始源不动。译手只以规范源为准，不直接改原始 source。

## 二、文体与语言

1. 现代汉语数学物理书面语，准确、简洁、逻辑重心清楚；可拆英文长句，但不删条件、不增删论证、不改变作者语气强弱。原文是 1995 年理论物理论文，不是严格数学证明：`we will propose and confirm -- with some assumptions` 译「我们将提出并确认——在若干假设下」，`conjecture`=猜测／猜想，`plausibility arguments`=似然论证／合理性论证，`we strongly suspect`=我们强烈怀疑，`assumptions`=假设，`is required`=仍需，`suggests`=提示，`natural to conjecture`=自然猜测，`perhaps`=也许，`promises`=有望／可望，`apparently`=看来／似乎，`further work`=进一步工作。绝不升格「证明」「必然」「显然是」。
2. 消灭翻译腔：「被……所……」「进行……的讨论／计算／研究」「对于……而言」「使得……得以……」改主动简洁中文；连续「的」不超三个；一句过长（>70 汉字，公式列举可放宽）要断句。原文明显英文小疵（如 p2 `symmetries of theory` 漏冠词、p11 `the the` 重字）按中文语义自然译出，不复制病句；仅改语言，不改任何数学或命题。
3. 英文术语、拉丁人名、群名、希腊字母与汉字间留半角空格。中文全角标点：，。；：？！（）「」“”《》——。英文引号 ``…'' 或 "…" 在正文译成中文全角引号“……”。
4. 人名保留拉丁：Montonen、Olive、Goddard、Nuyts、Goddard–Olive、Harvey、Moore、Strominger、Kutasov、Martinec、Nekrasov、Witten、Seiberg、Weyl、Cartan、Killing、Langlands、Frenkel、Kac、Moody、Bourbaki、Humphreys、Shatashvili、Verlinde、Freed、Garland、Johansen、Sadov、Vafa、Girardello、Giveon、Porrati、Zaffaroni、Bershadsky 等；未出现者不添。`Yang–Mills`、`Landau–Ginzburg`、`Frenkel–Kac`、`Kac–Moody`、`Montonen–Olive`、`Killing`、`Cartan`、`Weyl` 保留拉丁。译文用中文破折号时按中文标点。
5. 保留 `(4,4)`、`D=2`、`N=4`、`SU(n)`、`SL(2,Z)`、`SO(3)`、`GNO`、`hep-th/9501096` 等数学／文献字面，不译汉字。$S$-对偶、$T$-对偶在中文叙述中统一写作「S-对偶」「T-对偶」（S／T 后可接中文）；形容词「S-对偶的」「T-对偶的」；名词 its S-dual 译「其 S-对偶理论」或「它的 S-对偶理论」。
6. 希腊字母在正文必须置于数学模式（`$\tau$`、`$\theta$`、`$\rho$`、`$\alpha$`、`$\mathbb Z_2$` 等），不能裸写 Unicode 以免缺字；源中的 `--` 在英文引号内可保留，中文句中的破折号用「——」。

## 三、数学零改动（硬规则）

1. 所有 `$...$`、`equation`（内含 `aligned`/`pmatrix`/`matrix`）及脚注中 `$$...$$` 的记号逐字符照 `work/src_chunks/chNN_src.tex`：上下标、`\vec`、`\tilde`、`\hat`、`\bar`、`\partial`/`\p`、`\frac`/`\over`、`\sum`、`\int`、`\prod`（本稿未用）、`\biggl/\biggr`、`\left/\right` 不用的保持不用、`\mid`、`\cdot`、`\wedge`、`\oplus`、`\otimes`、`\cong`、`\equiv`、`\sim`、`\subset`、`\leq`、`\langle/\rangle`、`\alpha`、`\upsilon`、`\check`、`\hat c`、`\operatorname{Tr}` 等一律照抄。可重新缩进／断行但不可改记号，不可增删 `$`，不可把行内改成行间或反之。
2. plain-TeX 的 `\eqalign`/`\pmatrix`/`\matrix` 已在规范源转成 `aligned`/`pmatrix`/`matrix`；`aligned` 中每行用 `\\` 分隔，最后一行后规范源已去掉尾随 `\\`；`&` 对齐位置照抄。不要改环境名、不要在 equation 内嵌套 equation 或新增 `split`、`array`。
3. 原稿保留的旧写法：`\over`、`\bf`、`\rm`、`Tr`（式 (4) 未用 `\Tr`，不要统一）、`{\rm rank}`、`{\rm Minkowskian}`、`{\rm su(n)}` 等照规范源；`\half`、`\lieg`、`\liet`、`\IR`、`\IC`、`\IZ`、`\Tr`、`\p` 由主前导区定义，照抄不要展开成新 token。不纠正疑似笔误（如式 (17) 的 `\vec X_j` 必须保留；原文 \upsilon 照抄，不换成 v）。
4. `\label`、`\eqref`、`\cite` 的键与数量不可增删改；`\cite{a,b}` 原样；不要把 `\cite` 改成硬编码 [n]。本稿标签订阅号：ch01 `tgt,stu`；ch03 `ii,metlie,llml,flds,vi,metric`；ch04 `xiii`；ch05 `gts,crooti,dfcroot,xxix,xxixb,xiv`；ch06 `lieeuc,cfti,cftii,dualgpii`；ch07 `cftiii,cftiiv,compare,xxiii,qdfrm,qdfrmi,rotation`；ch08 `estt,mstt,wndg,wndgi`；ch10 `genmet`；ch11 `crtiii`；ch12 `csas,dulgpiii`；ch13 `abgss,finalstp`。
5. 引用命令、脚注均在规范源指定位置：`\cite{...}` 与 `\eqref{...}` 必须保留；脚注为黑色 `\footnote{...}`（原文）或蓝色 `\zhnote{...}`（Lead 规定的译注），各自不增不减（除合同明确要求的三条蓝注）；原脚注若含 cite／数学，原样保留。
6. 源文 {\it ...} 在规范源为 `\emph{...}`；译文中中文强调可写 `\emph{强调词}`，只改花括号内人话，不改数学。`\section*{Acknowledgements}` 固定译 `\section*{致谢}`；`\emph{Note added}` 译 `\emph{补记}`。

## 四、结构与标题（冻结）

- 成品 article + ctex(Fandol) 11pt A4 单栏、2.3cm 边距、1.15 行距。主文无编号节；不得增加 `\section`/`\subsection` 或定理环境。唯一附录由 ch10 开头四个控制语句启动：
  `\appendix`／`\renewcommand{\theequation}{A.\arabic{equation}}`／`\setcounter{equation}{0}`／`\section{任意紧群的推广}`；不要改动或删去前三行。
- 标题固定译法：
  - ch10 `\section{任意紧群的推广}`；`\subsection{作用量的归一化}`。
  - ch11 `\subsection{回顾对偶群}`。
  - ch13 `\subsection{检验 S-对偶}`。
  - ch09 `\section*{致谢}`；`\emph{补记}`（在 Note added 原位置，不建成标题）。
- 公式编号：正文 (1)–(30)，附录 (A.1)–(A.6)；编译后核定。不要把 `\label{...}` 放进标题；不要用 `\tag` 硬编码。
- `源码/refs.tex` 由 `tools_split.py` 按 p14 印刷顺序列 14 条英文文献；译手不要改 `refs.tex`、`frontmatter.tex`、`main.tex`、前导区、共享表。

## 五、术语冻结（摘要；完整 156 条见 `work/glossary.tsv`）

- **对偶族**：S-duality=S-对偶；T-duality=T-对偶；S-dual=S-对偶的／S-对偶理论；T-dual=T-对偶的；complex coupling constant=复耦合常数；coupling constant=耦合常数；Montonen–Olive duality=Montonen–Olive 对偶；dual gauge group=对偶规范群；dual group=对偶群；magnetic group=磁对偶群（首现附 magnetic group）；Langlands dual=Langlands 对偶群；GNO 保留；electric charge=电荷；magnetic charge=磁荷；electric state／magnetic state=电态／磁态；magnetic monopole=磁单极子；electric flux=电通量；magnetic flux=磁通量；Dirac 量子化条件=Dirac 量子化条件。
- **场论与弦**：Yang–Mills theory=Yang–Mills 理论；supersymmetric Yang–Mills=超对称 Yang–Mills 理论；supersymmetry=超对称；gauge theory=规范理论；gauge group=规范群；compact gauge group=紧规范群；gauge field=规范场；gauge transformation=规范变换；gauge freedom=规范自由度；theta angle=$\theta$ 角；soliton=孤子；instanton=瞬子；instanton number=瞬子数；anti-self-dual instanton=反自对偶瞬子；BPS saturated state=BPS 饱和态；correlation function=关联函数；finite-momentum=有限动量的；zero-momentum=零动量的；topologically twisted=拓扑扭曲的；four-manifold=四维流形；compactification=紧致化；dimensional reduction=维数约化；effective theory=有效理论；effective action=有效作用量；conformal field theory=共形场论；superconformal field theory=超共形场论；orbifold=轨形；orbifold theory=轨形理论；maximal torus=极大环面；antisymmetric tensor field=反对称张量场；string theory=弦论；lattice model=格点模型。
- **几何与群**：line element=线元；metric=度量；modular parameter=模参数；internal torus=内环面；Cartan subalgebra=Cartan 子代数；coweight=余权；coweight lattice=余权格；coweight vector=余权向量；weight lattice=权格；root lattice=根格；root system=根系；dual root system=对偶根系；simple root=单根；highest root=最高根；Weyl group=Weyl 群；simply connected covering group=单连通覆盖群；universal cover=万有覆盖；semisimple=半单的；abelian factor=阿贝尔因子；character=特征标；representation=表示；orthonormal basis=标准正交基；Euclidean metric=欧几里得度量；antihermitian matrix=反厄米矩阵；bilinear form=双线性型；nondegenerate=非退化的；Killing form=Killing 型；induced form=诱导型；exponential map=指数映射；Serre presentation=Serre 呈报；Cartan matrix=Cartan 矩阵；transposition=转置；reciprocal lattice=对偶格；integer pairing=整数配对；canonically=典范地。
- **CFT／谱**：Gaussian model=高斯模型；complexified Kähler form=复化 Kähler 形式；complex structure=复结构；quadratic form=二次型；nondegenerate quadratic form=非退化二次型；target space=靶空间；hyperkähler manifold=超凯勒流形；central charge=中心荷；rank=秩；fermion=费米子；bosonic action=玻色作用量；fermionic term=费米子项；vertex operator=顶点算子；momentum state=动量态；momentum mode=动量模；winding state=绕态；winding mode=绕模；winding number=绕数；winding sector=绕数扇区；'t Hooft-type boundary condition='t Hooft 型边界条件；worldsheet=世界面；left/right-moving=左行／右行的；fundamental group=基本群。
- **猜想／展望**：Frenkel–Kac construction=Frenkel–Kac 构造；current algebra=流代数；enhanced symmetry=增强的对称性；Kac–Moody symmetry=Kac–Moody 对称性；strong-coupling point=强耦合点；self-dual=自对偶；degenerate=简并的；continuous symmetry=连续对称性；isotropy group=迷向群；gauge boson=规范玻色子。
- **其他**：Landau–Ginzburg model=Landau–Ginzburg 模型；potential=势；mass gap=质量隙；minimal model=最小模型；moduli space=模空间；vacuum=真空态；abelian gauge theory=阿贝尔规范理论；non-renormalization theorem=非重整化定理；S-duality/T-duality 词形全篇一致；未列新词保留英文并在报告登记，不擅改共享 glossary/TERMS。

## 六、译注（\zhnote）与原文脚注

1. 原文 11 条脚注照译为黑色 `\footnote{...}`：ch01（1 条，G^v 定义预告）；ch03（1 条，归一化见 (A.1)）；ch04（1 条，感谢 Kutasov、Martinec、Nekrasov）；ch05（2 条，早见 [10]；靶空间超凯勒的复化环面式，含原 `$$...$$`）；ch06（1 条，Langlands dual）；ch07（1 条，Minkowski 符号差无相对 $i$）；ch09（1 条，本文联系与 [9] 无关）；ch10（1 条，$V^*$ 与对偶二次型）；ch11（1 条，倒格定义）；ch12（1 条，Cartan 矩阵转置与 $G_2$）。其余块无原脚注。
2. 蓝色 `\zhnote{...}` 由 Lead 冻结为本篇仅 3 条，文本与位置见各契约：ch03（y05 指标简写）、ch04（y09 式 (9) 是猜想）、ch06（y13 式 (17) 疑似下标笔误）。每条已有 `[依据：...]` 标记。其他块**不新增**任何 `\zhnote`，不新增 `\footnote`。
3. 译注／脚注都在中文行内、句末标点前（原脚注具体位置照规范源）；绝不把 `\zhnote` 放进 `$...$`、`equation`、`aligned`、`pmatrix`、`$$...$$` 内。不要删除式后或段内注码；如果注码插在词之间应保持中文自然。
4. 禁止 TODO、待补、待核、???、XXX；禁止半角中文逗号分号冒号问号；禁止「见原文」；不编造来源、页码、链接、访问日期；不引任何二手网络资料（本篇译注只用原书内部依据）。

## 七、逐块自检与交付（译手）

1. 每译手只写自己的：`源码/chunks/chNN.tex`（直接写译文）、`工程文件/work/handoff/chNN.md`（约 200 字交接，含假定、存疑、给 Lead 的复核点）、`工程文件/work/reports/chNN.md`（≥5 行：块号、完成、公式／引用保留、自检结果、术语新见与存疑）。**不得**改 `源码/main.tex`、`refs.tex`、`frontmatter.tex`、其他 chunks、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`contracts/`、`src_chunks/`、施工表或任何仓级文件；不做 git；不运行 xelatex；不删文件。
2. 开写前用 read 完整读：`work/src_chunks/chNN_src.tex`、`work/contracts/chNN.md`、`work/通读笔记.md` 的相关节、`work/glossary.tsv` 相关行。公式疑惑回 `work/orig_pages/orig_pN.png` 页图或 `work/pages/pNNN.txt`；不要读大模型幻觉，不调用外部网络。
3. 写完后在工程目录用 `C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe 工程文件/work/tools_checkchunks.py chNN -v` 自检，必须 `PASS chNN` 且失败项 0；Lead 另会用 `tools_matheq.py` 做全篇行间／行内公式交叉比对。若 FAIL，按提示改自己的 chunk 直到 PASS；不要改检查器或源块。Lead 之后还会重跑全部机器门并逐块人工复核。
4. 交付须是**完整中文全译**：不能保留整句英文、机器翻译草稿或占位；准确术语、冻结体例、标点规范，汉字数量与块大小相称；数学体照源；引用、标签、脚注、环境计数完全一致。
5. `.tex` 只放正文（含原文标题命令如 \section/\subsection/\appendix 等按规范源译）；不放导言、`\begin{document}`、参考文献 \bibitem、译手说明；分块开始/结尾不添空 section、不添引用。handoff/report 用 UTF-8 无 BOM 纯 Markdown。

## 八、Lead 后续验收（非译手职责）

Lead 将逐块对读源与页图、重编译三遍、跑 checkchunks/matheq/translate_kit gate+check/check_delivery、另派只读独立审校、做资料卡与论证地图、登记并提交推送。译手自述不作为验收证据；最终以 Lead 报告、施工表与仓库提交为准。
