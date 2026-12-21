# SY22-05 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md` 与 `17_仓库理念与上传规范.md`；本文件只写本篇的差异与裁决。与上位文件冲突以上位文件为准。术语冻结表见 `工程文件/work/glossary.tsv`，定义见 `definitions.tsv`，疑点见 `疑点清单.tsv`。

## 一、文体

1. 现代汉语学术物理语体，一句一个逻辑重心，主谓尽量早出现；英文长句拆开，但不增删论证、不改变条件与结论的强弱。
2. 不用「被……所……」「进行……的讨论/计算/研究」「对于……而言」「使得……得以……」「关于……的讨论」等翻译腔；避免一句话超过 60–70 汉字，公式列举句从宽。
3. 英文术语、人名、基金号、机构名与汉字之间留半角空格；M 理论、M5-膜、S^4 丛、class $\mathcal S$ 理论、Taub-NUT 空间、ALF 超凯勒空间等按冻结表。
4. 人名保留拉丁，不音译：Bah、Bonetti、Minasian、Nardoni、Gaiotto、Maldacena、Chacaltana、Distler、Tachikawa、Bott、Cattaneo、Pontryagin、Taub、NUT、Cartan、Poincaré、Young、Kaluza、Klein、Bäcklund、Gibbons、Pope、Romer 等。
5. 原文的论断语气照译：present/propose/derive/compute 等不升格也不弱化；of course/remarkably 等作者的评语可译「当然」「值得注意的是」「引人注目的是」，不删。

## 二、数学零改动（硬规则）

1. 行内 `$...$`、行间 `equation`/`eqnarray`/`align`/`gather` 环境全部逐字符照源（含空格、换行、`\qquad`、`\,`、`\textstyle`、`\nonumber`、`\label` 位置）。唯一可改的是公式中 `\text{...}`/`\mbox{...}`/`\hbox{...}` 内的人话整词（如 `for`→`当`、`in cohomology`→`在上同调中`），数学符号、`\text{inf}`、`\text{hol}` 等不译。
2. `\label`、`\ref`、`\eqref`、`\cite` 的参数与多重集不变：不增删引用、不合并/拆分 `\cite` 组、不把 `\cite` 改成文字编号。花括号、环境名、`\\` 行数、`\nonumber` 位置照源。
3. 正文中不得新增原文没有的行内数学（解释文字放 `\zhnote{...}`；比对脚本会先删译注）。不得把普通英文词改成数学符号（如 11d 不写成 `$11d$`，除非源已有）。
4. 视觉相近符号逐字核：`\hat n` 与 `\hat t`；`c_1^r`（上标 r）与 `c_2^R`（上标 R）；`\ell` 与 `l`；`\mathcal I` 与 `I`；`\mathcal C` 与 `C`；`\widetilde G_4`、`\widetilde{\rm TN}_{k_a}`；负号、分式系数、上下标、求和限。
5. 原书疑似笔误/记号张力照排，在就近 `\zhnote{...}` 标明「原文如此」，并写入 handoff；绝不静默改数。

## 三、结构与节标题（全篇统一）

底本为 revtex4-1/prl 双栏 6 页；成品用 article + ctex(Fandol) A4 单栏 11pt。节号仍为罗马数字 I–VI（`\thesection=\Roman{section}`），参考文献由 Lead 生成。各块只含自己的正文，不写导言、不写 `\begin{document}`、不写参考文献。

| 源节标题 | 成品标题（含原 `\label`） |
|---|---|
| Introduction | `\section{引言 \label{intro}}` |
| Setup and Inflow | `\section{设定与流入}` |
| Bulk contribution to inflow | `\section{流入的体贡献}` |
| Puncture geometry and flux | `\section{穿刺点几何与通量}` |
| Inflow answer and cft comparison | `\section{流入结果及与 CFT 的比较}` |
| Conclusion and applications to holography | `\section{结论与在全息中的应用}` |
| `\begin{acknowledgments}...\end{acknowledgments}` | 原样保留环境；环境自动排出不编号「致谢」小节；不另写 `\section*{致谢}`，删去 `\emph{Acknowledgments.}` 英文标题词 |

每个 chunk 首行加 `% chNN 译稿（源：src_chunks/chNN_src.tex，源 tex 行 a–b）`；注释不计入比对。不得改 `chunks.json`。

## 四、译注（`\zhnote`）

1. 统一用导言已定义的 `\zhnote{...}`（蓝色脚注，自动编号），放在所注中文词句之后、句末标点之前或之后均可，不留半角空格；不得放入行间公式内部改变数学。
2. 每条必须以来源标记开头：`[依据：原书 §X pN ……]`（依据底本自身，A 级）或 `[译者按：……]` / `[译者按（上下文核对，无外部依据）：……]`（纯上下文说明）。`translate_kit check` 只认块内出现 `[来源：`、`[译者按`、`[依据：` 或 `\cite{`；本工程统一用 `[依据：`/`[译者按：`。
3. 只注真会卡住的地方：关键记号/约定、容易误读的符号、原文疑似笔误、语境中必要的一两句解释。每块 0–4 条（ch07 至少 2 条，含式 (33) 的说明），全篇目标约 16–24 条；不写「很重要」「值得注意」类空话，不引用未核实的页码或定理号。
4. 解释性注不得谎称外部来源。引用原书自身位置是 A 级；模型记忆不算来源。不可引用黑名单来源（本工程无需外部网页）。
5. 译注本身不计入正文汉字与数学比对，但 `translate_kit check` 会扫中文半角标点、TODO/待补/待核/XXX/??? 与黑名单词；注中也不得出现这些词（例如不要写「待核」二字）。

## 五、术语冻结（摘录，详见 glossary.tsv）

- anomaly=反常；anomaly polynomial=反常多项式；anomaly inflow=反常流入；anomaly cancellation=反常抵消；'t Hooft anomaly='t Hooft 反常；decoupling modes=解耦模。
- class $\mathcal S$ theory=class $\mathcal S$ 理论；regular puncture=正则穿刺点；irregular puncture=非正则穿刺点；puncture=穿刺点；punctured Riemann surface=带穿刺点的黎曼面；non-Lagrangian=非拉格朗日。
- bulk=体；bulk contribution=体贡献；11d bulk=11 维体；M-theory=M 理论；M5-brane=M5-膜；M5-brane stack=M5-膜堆叠；worldvolume=世界体积；normal bundle=法丛；structure group=结构群。
- hyper-Kähler=超凯勒；partial topological twist=部分拓扑扭曲；R-symmetry=R-对称性；Chern root=陈根；first/second Chern class=第一/第二陈类；Euler characteristic=欧拉示性数；cotangent bundle=余切丛。
- flavor symmetry=味对称性；flavor group=味对称群；flavor central charge=味中心荷；central charge=中心荷；vector multiplet=矢量多重态；hypermultiplet=超多重态；effective numbers=有效数目；tensor multiplet=张量多重态；free tensor multiplet=自由张量多重态。
- supergravity=超引力；effective action=有效作用量；diffeomorphism=微分同胚；local anomaly=局部反常；chiral massless degrees of freedom=手征无质量自由度；magnetic source=磁源；delta 函数；光滑化；管状邻域；bump function=鼓包函数；descent=下降构造；characteristic class=特征类；wedge product=楔积；Pontryagin class=Pontryagin 类；flux=通量；four-form flux=四形式通量；magnetic charge=磁荷。
- **不要译的专名/记号**：M-theory 的 M、M5、M5-brane 的 M5、SO(5)、SO(2)、SO(3)、U(1)、SU(2)、symmetric 群符号、$\mathcal S$、$\mathcal N$、$G_4$、$E_4$、$I_8$、$\mathcal I_{12}$、$D\phi$、$D\chi$、$D\beta$、$e_2^\Omega$、$S^1_\phi$、$S^2_\Omega$、$S^1_\beta$、$S^1_\chi$、$T^*\Sigma_{g,n}$、${\rm TN}_{k_a}$、$\widetilde{\rm TN}_{k_a}$、$\mathrm{AdS}_5$、$M_6^{\rm hol}$、$G_4^{\rm hol}$、$\overline E_4$ 等。Chern–Simons 等不在本篇，若出现按源。
- quantum field theory (QFT)=量子场论（QFT）；superconformal field theory (SCFT)=超共形场论（SCFT）；renormalization group (RG) flow=重整化群（RG）流；holomorphy? 无。holography=全息；AdS/CFT correspondence=AdS/CFT 对应；gravity dual=引力对偶；Kaluza–Klein reduction=Kaluza–Klein 约化；warped product=翘曲乘积；vacuum=真空；higher-derivative corrections=高阶导数修正；exact anomaly coefficients=精确反常系数；topological data=拓扑数据；isometry=等距；monopole=单极子；monopole source=单极源；charge=电荷/荷；orbifold singularity=轨形奇点；resolution=消解；Poincaré dual=Poincaré 对偶；intersection pairing=相交配对；Cartan matrix=Cartan 矩阵；Cartan subgroup=Cartan 子群；non-Abelian=非阿贝尔；flux quantization=通量量子化；Young diagram=Young 图；partition（整数 N）=分拆；center-of-mass mode=质心模。

## 六、逐块自检与交接

1. 只写 `源码/chunks/<自己块>.tex` 与 `工程文件/work/handoff/<自己块>.md`；不改 `main.tex`、`refs.tex`、`figures/`、其他块、本指南、glossary、definitions、疑点、contracts、chunks.json、页图/原文、不跑 git、不跑 xelatex、不写仓库级文件。
2. 写前完整读 `work/src_chunks/<块>_src.tex`、`contracts/<块>.md`、`通读笔记.md`、`glossary.tsv` 相关行；遇到关键公式和歧义看底本页图 `work/pages/orig_pN.png`（本机渲染，已是 L4 派生，不入库）。
3. 写后可运行 `python 工程文件/work/tools_checkchunks.py chNN -v`（只读自检，不编译）应 PASS；交付的 handoff 写：块 id、源行与页、实际汉字/译注数、自检结果、术语使用、原文疑点/新增疑点候选、给 Lead 的复核点（不超过 1 页，不贴全文）。
4. 若受工具限制无法运行自检，也要手工逐项确保 `\label/\ref/\cite`、环境、行内数学与源一致，汉字全角标点、译注有标记。Lead 会最终逐块复核并重跑全部门。
