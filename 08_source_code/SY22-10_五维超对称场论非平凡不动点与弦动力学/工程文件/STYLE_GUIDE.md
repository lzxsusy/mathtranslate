# SY22-10 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md`、`17_仓库理念与上传规范.md` 与任务书；本篇差异以本文件为准。底本：Nathan Seiberg, *Five Dimensional SUSY Field Theories, Non-trivial Fixed Points and String Dynamics*, arXiv:hep-th/9608111v2, 1996，13 页。术语冻结表 `work/glossary.tsv`，定义 `work/definitions.tsv`，疑点 `work/疑点清单.tsv`，通读笔记 `work/通读笔记.md`。

## 一、底本、版本与页码

- 唯一底本：`source/main.pdf`（13 页，SHA-256 `41b490b674f23ded2ac6625fadc711ee8acf9d01d89506525191a25e26d5f7a4`）；arXiv e-print `arxiv_src/hep-th9608111.tex`（770 行 harvmac，38,149 字符，gzip 单文件，下载于 2026-12-23）；`arxiv_src/src.tar.gz` 为原始 gzip，解压后即该 tex。两者均为 L4，不入库。
- **页码约定**：PDF p1 为题名＋摘要＋日期（arXiv 戳记），PDF p2 = 印刷页 1（§1 起），…，PDF p13 = 印刷页 12（References）。所有卡片、报告里的「底本页」均写 **PDF 页码 pN**；括注印刷页时写「PDF pN（印刷 pN−1）」。PDF p1–p13 与 `work/pages/p001–p013.txt` 一一对应。
- 底本为旧式 harvmac；本工程 `tools_split.py` 只做显示／引用层规范化（详见该脚本 docstring 与疑点 y01–y04），数学逐字不动。原 tex 留在 `arxiv_src/`，规范源 `work/src_chunks/chNN_src.tex` 是译手唯一参照源。所有 `label`、`cite`、`eqref`、`eqn` 编号与 PDF 对齐。

## 二、文体与语言

1. 现代汉语数学物理书面语；一句一个逻辑重心；可拆长句但不删条件、不增删论证、不改变作者的强弱语气（如 ``we will argue'' 作「我们将论证」而非「已证明」；``It is interesting to note'' 作「值得注意的是」；``easy to see'' 作「容易看出」）。
2. 消灭翻译腔：「被……所……」「进行……的讨论／计算／研究」「对于……而言」「使得……得以……」一律改主动、简洁中文；连续「的」不超三个；一句超 60–70 汉字（公式列举可放宽到 90）要断句。
3. 英文术语、拉丁人名、群名、$E_n$、D-膜编号与汉字之间留半角空格；中文全角标点（，。；：？！（）「」“”《》——）；行内公式句末标点放在公式之外。英文引号 ``…'' 改为中文全角引号“……”（数学环境内不动）。`\emph{...}` 内文字可译但保留命令。
4. 原文有明显语法笔误（Particle are…、the the、Their the…）按语义自然表达并记入 `reports/chNN.md`；不改任何数学。原文字面歧义（three vectors、dilation zero mode）按通读笔记与 glossary 的统一处理（三维矢量；dilation 照字面并括注英文）。
5. 人名一律保留拉丁：Seiberg、Witten、Polchinski、Wilson、Cartan、Lorentz、Poincaré、Narain 等；标准译名「Kähler」作「凯勒」（超凯勒），「Minahan–Nemeschansky」只出现在参考文献不译。

## 三、数学零改动（硬规则）

1. 所有 `$...$`、`\begin{equation}...\end{equation}`、`\begin{cases}...\end{cases}` 内记号逐字符照 `src_chunks/chNN_src.tex`：上下标、$\mathcal A^i$、$\phi_D$、$\phi_{eff}$、$g_{eff}$、$\lambda_I$、$\lambda_{I'}$、$R_{0h}$、$M_s$、$B_{\mu\nu}$、$A\wedge F\wedge F$、${}^*$、$\epsilon(\phi)$、`\sqrt 2`、`\not=`、`\ge`、`\le`、`\pm` 等照抄。可重新断行、缩进，**不可**改任何符号、增删 `$`、改 `\left/\right` 配对、改环境名或 `\label` 位置。
2. 公式内人话：`\text{for }` 可译为 `\text{当 }`（checkchunks 屏蔽 `\text{}` 内容）；cases 的 `&` 对齐符与 `\\` 行分隔符必须保留。`\mathbb` 等未在源中出现的命令不要新增。
3. `\section{...}` 标题译法已冻结：Introduction→引言；Review of Five dimensional SUSY→五维超对称回顾；Perturbative Dynamics→微扰动力学；String considerations→弦论考量；Strong coupling fixed points→强耦合不动点。`\subsection*{A Peculiar $U(1)$ Symmetry}`→`\subsection*{一个奇特的 $U(1)$ 对称性}`；`\subsection*{Acknowledgements}`→`\subsection*{致谢}`。
4. **不许**改 `\label{...}`、`\ref`/`\eqref{...}`、`\cite{...}` 的键或增删数量；不许改 `\CA \CF \CT \CN` 宏；不许把 `\cite{nclp}` 拆成 `\cite{nclp} 等`；不要自行补文献年份、卷页或新引用（zhnote 中可给 arXiv 号，如 [18]）。
5. 原书疑似笔误照排并就近 `\zhnote` 说明；本工程已知项：y10（式 (3.2) 的 $\epsilon(\phi)$ 照源）、y11（文献 [18] arXiv 号 9808047 疑为 9608047）在 ch09 的 `[18]` 处加译注（文本见契约）；其余不主动新增公式级改动。
6. 原文 2 条 `\footnote{...}`（§2 PDF p3 预势定义脚注；§3 PDF p6 瞬子零模脚注）照译，保留 `\footnote{...}`；脚注在公式外，注意 `\footnote` 后原文继续的行内数学要保持原位。译者可另加 **蓝色** 译注 `\zhnote{...}`，仅限确实卡住处，每条必须带 `[来源：...]`、`[依据：原书 pN ...]` 或 `[译者按（上下文推断，无外部依据）...]` 标记；禁止 TODO/待补/待核/???；禁止知乎、百度百科、CSDN、简书、公众号、博客等黑名单来源（乃至不写这些词）。

## 四、术语冻结（摘要；完整表见 `work/glossary.tsv`）

- 超对称；超对称场论；五维；预势（prepotential）；库仑分支；Higgs 分支；超多重态（hypermultiplet）；半超多重态；矢量多重态（vector multiplet）；张量多重态；引力多重态；超凯勒流形；规范超场；矢量超场；背景场／背景规范场；单圈；手征的；反常；ＢＰＳ 饱和态／BPS 束缚态；磁单极子；磁荷弦。
- 不可重整化的；可重整化性；重整化群；截断；有效规范耦合；裸耦合；味（flavor；N_f flavors 作「$N_f$ 个味」）；电子／夸克（原文带引号照引）；相关算符；无关参数（irrelevant parameter，照源括注）；形变；Cartan 子代数。
- 瞬子；瞬子数；瞬子荷；小瞬子；模空间；模（modulus）；整体对称性；整体阿贝尔对称性；增强的整体／规范对称性；例外整体对称性；强耦合；强耦合极限；非平凡不动点；平凡不动点；重整化群不动点；相互作用不动点。
- 膜：brane=膜；D-brane=D-膜；D4-膜；D8-膜；3-膜；4-膜；5-膜；2-膜；0-膜（zero brane）；背景 D8-膜；探针；卷绕（wrap）；紧致化；紧致圆周；对偶化；半径；弦尺度；Wilson 线；杂化弦；绕模（winding mode）；绕数（winding number）；环形图（annulus diagram）；交叉通道；树级；速度相关力；伸缩子场（dilaton field）。
- 弦论类型：type I theory=I 型理论；type I′ theory=I′ 型理论（LaTeX 写作 `I$'$ 型理论`，勿作 I 型或 I-prime）；type IIA theory=IIA 型理论；heterotic string=杂化弦；orientifold=定向折叠（orientifold，首现括注英文，其后「定向折叠」；TERMS T1403 候选作「定向轨形」，本工程按 SY22-08 冻结为「定向折叠」，在 04 说明，不改全局表）。
- 规范耦合常数；有效规范耦合；$g_{eff}$；$g_0$；$g(0)$；$n_L,p,n_R$；$N_f$；$E_n$ 理论：一律照源数学记号，不得把 $g_0$ 与 $g_{eff}$、$n_L$ 与 $N_f$、$m_i$ 与 $M_s$ 混。
- 其他：超引力；规范玻色子；左行的；自对偶半径；三维矢量；辅助空间；Lorentz 不变的；超 Poincaré 对称性；紫外自由场论；局域量子场论；长程动力学；短距离物理；超对称伙伴；无量纲的；模去（modded out）；奇点。

## 五、结构与公式编号

- 成品 article + ctex(Fandol) 11pt A4 单栏，边距 2.3cm，行距 1.15；`\numberwithin{equation}{section}` 使公式与底本同号（§2 2.1–2.6，§3 3.1–3.8，§4 4.1–4.5）；`\theequation` 默认节.序号。正文 5 个 `\section`（自动 1–5）、2 个 `\subsection*`；19 个 `\begin{equation}`（含 `\label`），其中 (3.1)(4.2) 含 `cases`；2 个 `\footnote`；`\cite` 36 次（20 个 bibitem）；`\eqref` 12 次（引用 cfinf、cfinfo、intterm、bpse、bpsm、intterme、newcurrent、effg 等标签，具体以规范源为准）。正文不新增定理／定义环境（底本无）。
- `源码/refs.tex` 为 20 条英文参考文献照录（`thebibliography`）；含 `\CN` 宏（由主前导区定义）。参考文献不译。
- 唯一「奇特 $U(1)$ 对称性」小节用 `\subsection*`；致谢用 `\subsection*{致谢}`；作者名、单位、邮箱、报告号与前言的 RTN 在 `源码/frontmatter.tex`（Lead 已写，不属 chunks）。

## 六、逐块自检与交付

1. 每译手只写自己一个块：`源码/chunks/chNN.tex`、`工程文件/work/handoff/chNN.md`（200 字衔接）、`工程文件/work/reports/chNN.md`（≥5 行：块、完成、公式/引用保留、自查或疑点、术语新见）。**不得**改 main/preamble/共享 glossary/契约/其他块；不做 git；不编译（src_chunks 由 Lead 管）。
2. 交稿前自检：对照 `src_chunks/chNN_src.tex` 逐段检查无漏句、无漏脚注/公式；`$...$`/环境/label/cite/eqref 原样；中文间无半角 `,;:!?`；无 TODO/待补/待核/???；`\zhnote` 不缺来源标记；`\\` 行分隔符与 `&` 保留；`\text{for }` 译文在 `\text{...}` 内且不含 `$`。
3. Lead 之后跑 `tools_checkchunks.py -v`、`tools_matheq.py -v`、`tools_finalize.py`、`translate_kit.py gate/check/contract`、`check_delivery.py`，并另派独立只读审校。
4. 红线：不改 `source/`、`arxiv_src/`、他人工程、全局术语表、施工表/登记；不提交 L4（`source/`、`arxiv_src/`、`pages`、`pages_png`、`src_chunks`、`normalized_full` 等本机派生）；不编造来源。

## 七、译注体例

- 蓝色脚注命令：`\zhnote{...}`（Lead 已在 main 前导区定义）。放在需要说明的词组后、句末标点前；同块最好不超过 1–2 条，整篇约 5–9 条。格式例：`\zhnote{原文此处把预势的三次项系数 $c$ 称为“反常”，取与四维标准反常类比之意。[依据：原书 PDF p4；并见 PDF p8。]}`。
- 原文脚注用 `\footnote{...}`（黑色），`\zhnote` 为蓝色【译注】，两者不混。`\footnote{}` 里若含美元符号/数学，照源保留。
- 不要写无依据的解释性长注；能用上下文说清的就不注。来源只引 A／B／I 或 `[依据：原书 pN]`；外部来源优先 arXiv 摘要页等原始文献页（A 级），写明访问日期 2026-12-23。

## 八、已知原文问题（详见疑点清单）

- y01 源文两式同用 \eqn\effgs：规范源第一式 `\label{effgs}`、第二式（SU(2) 多夸克式 (3.5)）`\label{effgsb}`；任何块都不要改这两个标签。正文无对它们的 `\eqref`，但清单/索引按 (3.4)(3.5) 登记。
- y05/y06/y07 英文语法小疵按中文语义自然译出，不保留病句，不增删信息。
- y08 `dilation zero mode` 照字面译「非紧的伸缩（dilation）零模」，不擅改 dilaton；y09 `three vectors` 译「三维矢量」。
- y10 式 (3.2) `\epsilon(\phi)` 与 `|\phi|(\partial\phi)^2` 照源；y11 参考文献 [18] 的 `hep-th/9808047` 经 arXiv 外核为笔误（对应题名作者的是 hep-th/9608047，1996-08-08）；`refs.tex` 照底本，ch09 须在 `[18]`/`\cite{minnem}` 处用 `\zhnote` 说明，并写入 04。
- y14 `anomaly -- the constant c` 在 ch05 首次出现处可酌情加 `\zhnote` 说明「原文把预势三次项系数 $c$ 称为反常，与四维标准反常及 [5] 的三维反常类比」；若加，须带 `[依据：原书 PDF p4、p8；并见疑点 y14。]`
