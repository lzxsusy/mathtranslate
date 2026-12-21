# SY22-08 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md`、`17_仓库理念与上传规范.md` 与任务书；本文件只写本篇差异与裁决。术语冻结表见 `工程文件/work/glossary.tsv`（71 条），定义见 `definitions.tsv`（24 条），原文问题见 `疑点清单.tsv`（26 条）。

## 一、文体

1. 现代汉语学术物理语体，一句一个逻辑重心，主谓尽量早出现；英文长句可拆分，但不增删论证、不改变条件与结论的强弱。
2. 不用「被……所……」「进行……的讨论/计算/研究」「对于……而言」等翻译腔；避免单句过长（公式列举句从宽）。
3. 英文术语、人名、数学符号与汉字之间留半角空格；中文用全角标点；行内公式句末标点放在公式之后。
4. 人名保留拉丁不音译：Tachikawa（仅作者署名保留）、Kodaira、Langlands、Dynkin、Kähler、Cartan（未出现）、Wilson、Chern、Simons、Ramond、Ramond–Ramond、Hori、Morrison、Esole、Cherkis、Ohmori、Tomasiello、Kachru、Klemm、Oz、Schwarz、Sen、Braun、Vafa、Del Zotto、Heckman、Hanany、Troost、Landsteiner、Lopez、García-Etxebarria、Heidenreich、Wrase 等。
5. **语气**（逐词锁定）：`strongly suggests`=「强烈提示」（摘要）；`We see`=「我们看到」；`probably`=「大概」；`It might be less-known`=「较少人知道的是」；`should`/`is expected`=「应当」；§3 `strongly likely`=「极有可能」；`necessarily`=「必然是」；§4 `extremely unlikely`=「极不可能」；`The author hopes`=「作者希望」；`may be the time`=「也许现在是时候」；`This begs a natural question`=「这自然引出一个问题」。不升格、不弱化。
6. 原文强调 `\emph{…}` 用 `\emph{…}` 保留（如 \emph{三元组}、\emph{F 理论的 7-膜是否还有其他…}、\emph{不存在其他…}、\emph{一个半 BPS…必然…}、\emph{不}允许）。

## 二、数学零改动（硬规则）

1. 行内 `$...$`、`equation`、`\[...\]`、table 内 array/matrix **逐字符照源**（比较器只折叠连续空白、屏蔽 `\text/\mbox/\hbox` 内人话）。不改上下标、字体、字号、符号、括号、`\frac`、`\mod`、`\bmod`、`\bZ_d`、`\fsp`、`\fso`、`\fsu`、`\ff_4`、`\fg_2`、`\psmallmatrix` 等。
2. 仅允许的改动：在 table 环境内、数学体外加 `\small`／`\footnotesize`／`\setlength{\tabcolsep}{…}`；`\text{...}` 内英文人话译中文（Table 2 `\text{sample equation}`→`\text{示例方程}`；Table 3 `\text{alg.}`→`\text{代数}`、`\text{outer}`→`\text{外自同构}`、`\text{fixed}`→`\text{不动子代数}`；ch06 提升式 `\text{(an elliptic fibration $X_{g^d}$ over $\bC_z$)}`→`\text{（$\bC_z$ 上的椭圆纤维化 $X_{g^d}$）}`，内嵌数学保留）。不得把 `*` 改成 `0`/`\emptyset`，不得把 `x^2` 改成 `x^3`，不得把 `\mod 1` 改成别的写法。
3. 源宏在导言逐字重定义（`\bC,\bR,\bZ,\SU,\SL,\ff,\fg,\fh,\fk,\fsu,\fso,\fsp,\fe,\cM,\cG,\cN?…`；`\Nequals`、`\ord`、`\gcd`、`\mid`、`\iia,\iib,\II,\III,\IV`）；`\psmallmatrix` 由 mathtools 提供。译文块直接使用源宏，不展开替换。
4. `\label` 集合 `{r,M,F,B}` 与源一致；`\ref` 多重集 `{M×2,F×1}`；`\eqref` `{r×1}`（仅 §1 p3／成品 p3；§2 p4 是无编号重述）；`\cite` 16 次调用/21 个键，全部保留原键与顺序（cite 包自动排序显示）；不新增/删除引用。
5. 源 `\footnote` 7 条照译为 `\footnote{}`，不改写为 `\zhnote`；来源标注用 `\zhnote`。原文脚注 5 里的 4 个引用、脚注 6/7 的引用照旧。

## 三、结构与公式编号

- 成品：article + ctex(Fandol) 11pt A4 单栏，2.5cm 边距，1.15 行距，`\raggedbottom`，`\allowdisplaybreaks`。题名页（ch01）用 `titlepage` 环境（`flushright` 报告号、`center` 题名/作者/单位/摘要、`tabular` 单位；不复制 eps），其后正文从印刷页 1 开始；`main.tex` 不用 `\title`/`\maketitle`。
- 节：`\section{引言与小结}`、`\section{M 理论中的冻结奇点及其 F 理论对偶}`、`\section{冻结的 F 理论 7-膜及其 M 理论对偶}`、`\section{讨论}`、`\section*{致谢}`；与源 4 节 + `\section*{Acknowledgements}` 对应。参考文献由 `refs.tex` 的 `thebibliography` 自动排「参考文献」（`\renewcommand{\refname}{参考文献}`），不编号。
- 公式编号：`\numberwithin{equation}{section}`＋`\renewcommand{\theequation}{\arabic{section}.\arabic{equation}}`；全篇仅 (1.1)（标签 `r`）。无编号 `\[...\]`：Table 1、Table 2 的 array、ch06 提升构型式（共 3 条）；Table 3 为 `\centerline{$\begin{array}...\end{array}$}`（行内 array）。
- 表：`\begin{table}[tbp]` + `\centering` + `\caption{中文\label{…}}`；三表自动编号 1/2/3，标签 `M`,`F`,`B`；Table 2/3 的原 `\label` 位于 caption 内，保留。Table 3 题注 `\label{B}` 原文无 `\ref` 引用，不新增。
- 原始 `\numberwithin{equation}{section}` 与 section 计数：只有 §1 有编号式，故 (1.1)。
- 标题页/正文版式：中文题名《M 理论与 F 理论中的冻结奇点》；作者 Yuji Tachikawa；单位英文（允许保留）；摘要与「译者拟关键词」；题注给原题、arXiv、日期、报告号。关键词 10 个，避用 `$...$` 数学以确保 inline 数学计数只来自摘要的 `O7$^+$`。

## 四、译注（`\zhnote`）12 条

1. 导言定义：`\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}`，蓝色脚注自动编号；放在中文散文后，绝不放进数学环境、`$...$`、caption 或浮动体内（浮动体内的 `\footnote` 会丢注文，见 R08-02）。
2. 每条必须带 `[依据：原书 …]` 或 `[译者按…]` 开头/结尾（本工程 11 条依据、1 条译者按）；`tools_checkchunks.py` 与 `translate_kit check` 都会查。`tools_checkchunks.py` 对 zhnote 的要求是 `[来源：`、`[译者按`、`[依据：` 之一。
3. 只注真卡住处：约定/记号/源注释/表内 `*`/命名约定/源写法张力。12 条：Z01 $\fsp(2)=\fsu(2)$ 读表；Z02 Table 1 `*`；Z03 Table 2 `*`；Z04 O$^\pm$ 约定；Z05 triple 专义；Z06 $y^2=x^2+z^{2k}$ 照源；Z07 Cherkis 源注释；Z08 Table 3 `*`（附于表后 ch06 正文同页）；Z09 RR 缩写；Z10 prong；Z11 $\widetilde{\mathrm{O7}}^+$/stuck $\frac12$ D7；Z12 Table 1 穷尽假设。
4. 注中不得出现半角中文标点（`，；：！？` 用全角；数学内除外）、`待补/待核/TODO/???`、黑名单词；不杜撰外部来源；不把原文脚注改写成译注。
5. 密度：12 注 / 3837 汉字 ≈ 3.1 条/千字（`translate_kit check` 报 2.3 条/千字「正常」；`tools_checkchunks.py` 无偏高提示，因按块汉字计）。注文不进入数学比对。

## 五、术语冻结（摘录；完整 71 条见 `glossary.tsv`）

- M-theory=M 理论；F-theory=F 理论；frozen singularity=冻结奇点；ALE singularity=ALE 奇点；7-brane=7-膜；D7-brane=D7-膜；D6-brane=D6-膜；O7$^\pm$ plane=O7$^\pm$ 平面；O6$^\pm$ plane=O6$^\pm$ 平面。
- type IIA/IIB=IIA/IIB 型；perturbative=微扰的；string theory=弦论；axiodilaton=轴子-伸缩子（axiodilaton，首现括注英文）；monodromy=单值性/单值变换；opening angle=开角；elliptic fibration=椭圆纤维化；singular fiber=奇异纤维；central fiber=中心纤维；blow up=吹起；conical=锥形的；Kodaira=Kodaira。
- simply-laced=单链（simply-laced，首现括注英文）；commuting triple=对易三元组；triple=三元组；Langlands dual=Langlands 对偶；outer automorphism=外自同构；commutant=交换子；minimal algebra=极小代数；Chern–Simons invariant=Chern–Simons 不变量；flat $G$ bundle=平坦 $G$ 丛。
- orientifold=定向折叠（orientifold）；orientifolding action=定向折叠作用；shift-orientifold=移位定向折叠（shift-orientifold）；orbifold=轨形；fixed point=不动点；discrete flux=离散流；completely/partially frozen=完全/部分冻结。
- gauge algebra=规范代数；gauge symmetry=规范对称性；super Yang–Mills=超 Yang–Mills；supercharge=超荷；half-BPS=半 BPS；codimension-4=余维 4；M5-branes=M5-膜；fractionation of M5-branes=M5-膜的分数化；instanton=瞬子。
- Dynkin diagram=Dynkin 图；affine Dynkin diagram=仿射 Dynkin 图；finite Dynkin diagram=有限 Dynkin 图；prong=分支（prong）；Wilson line=Wilson 线；Kähler parameter=Kähler 参数；non-split singularity=非分裂奇点；fixed subalgebra=不动子代数；T-dual=T 对偶；double T-dual=双 T 对偶；RR 3-form/1-form=RR 3-形式/1-形式；lift=提升。
- genus-one fibration=亏格一纤维化；section=截面；holomorphically varying=全纯变化的；hitherto-unknown=迄今未知的。
- **不译的专名/记号**：Kodaira、Langlands、Dynkin、Kähler、Chern、Simons、Wilson、Ramond、Yang、Mills、Cartan、BPS、RR、K3、ALE、M5、D7/D6/O7/O6、$I_k$、$I_k^*$、$\IV,\III,\II$、$\fg_2$、$\ff_4$、$\bZ_d$、$\theta_g$、$\psi$ 等；全部照源。
- **不沿用/差异**：orientifold 不用 TERMS T1403 的「定向轨形」而取「定向折叠」（任务允许，已登记）；不写「圈群」「单值群」「轨道流形」「卡拉比–丘」等；「轴子-伸缩子」为部分依据的工程拟定（dilaton=伸缩子 T0511；axion 通行），已注英文。

## 六、逐块自检与交接

1. 本工程由主控（本 agent）一人完成翻译与自检，未派译手 subagent；每块写 `源码/chunks/chNN.tex` 并跑 `python 工程文件/work/tools_checkchunks.py chNN -v`、`python 工程文件/work/tools_matheq.py -v` 应 PASS。`work/handoff/` 目录未使用（可留空）。
2. 先读 `work/src_chunks/<块>_src.tex`、`contracts/<块>.md`、`通读笔记.md`、`glossary.tsv`、`definitions.tsv`；公式/歧义对照 `work/orig_pages/orig_pN.png`（底本 PDF 页序 p1–p9）。
3. 写后：`tools_finalize.py` 三遍 xelatex + 拷贝成品；`tools_render.py`（mutool draw 150 dpi）出 `work/pages_png/p01–p08.png` 目检；`tools_make_refs.py`、`tools_build_main.py` 可重建 `refs.tex`/`main.tex`。
4. Lead 验收时会逐块对照源与原图复核；本工程自行审校记录见 `reports/审校.md`，仓级独立审校由 Lead 负责。
5. 禁止：改动 `source/`、`arxiv_src/`、他人工程、全局术语表、施工表/登记/清单；破坏性 git 操作；放宽任何审计器（本工程未改 `tools_*.py` 的比对逻辑）。
