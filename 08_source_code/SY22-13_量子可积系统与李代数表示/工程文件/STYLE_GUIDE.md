# SY22-13 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md`、`17_仓库理念与上传规范.md` 与《P2022 自动推进任务书》；本篇差异以本文件为准。
> 底本：Pavel I. Etingof, *Quantum integrable systems and representations of Lie algebras*, arXiv:hep-th/9311132v1 [hep-th]，1993-11-22，17 页（PDF 物理页＝印刷页 1–17）。

## 一、唯一底本与源

- `source/main.pdf`（17 页）与 `arxiv_src/9311132.tex`（1,306 行，旧式 amsppt）为 L4，不入库。
- **译手只以 `工程文件/work/src_chunks/chNN_src.tex` 为唯一数学底本**（`tools_split.py` 等价规范化；数学 token 未改）。
- 有疑问时查 `work/pages/pNNN.txt` 或原页图；但页文公式不可信时回 `arxiv_src/9311132.tex` 与源块；页码写 PDF 物理页。

## 二、标题冻结（`\section`/`\section*` 数量、层级照源）

| 源块 | 原题 | 冻结中译 |
|---|---|---|
| ch01 | `\section*{Introduction}` | `\section*{引论}` |
| ch01 | `\section*{Acknowledgements}` | `\section*{致谢}` |
| ch02 | `\section{Diagonalization of the Sutherland operator}` | `\section{Sutherland 算子的对角化}` |
| ch04 | `\section{Quantum integrals of the Sutherland operator}` | `\section{Sutherland 算子的量子积分}` |
| ch07 | `\section{Affine Lie algebras, vertex operators, correlation functions, and regular expressions}` | `\section{仿射李代数、顶点算子、关联函数与正则表达式}` |
| ch07 末 | `\section{The mapping $\\chi$}` | `\section{映射 $\\chi$}` |
| ch10 | `\section{Sugawara operators and the integrability theorem}` | `\section{Sugawara 算子与可积性定理}` |

- 定理/证明/引理/注环境由主前导按节自动编号，照源即可；**不得改环境名、`\label`、编号或 `\tag`**。
- ch05 引理 2.3 嵌在命题 2.2 的 proof 内：`\textit{Proof.}` 译 `\textit{证明.}`，**不要另开 `proof` 环境**。
- ch07 的 definition（无编号）照译为 `definition` 环境，三段 1) 2) 3) 保留其层次。

## 三、数学与结构硬规则（机检按 token 比对）

1. **数学零改动**：所有 `$...$`、`equation`/`gather` 环境体、上下标、`\frac`、`\sum`、`\prod`、`\biggl`、`\left/\right`、`<...>`、`\glN`、`\Uloc`、`\hatglN`、`\Mlk`、`\Vm`、`\pslk`、`\sdeg`、`\ord` 及 `\text{...}` 等逐 token 照 `src_chunks`，包括数学环境里的英文词/算子名（`\text{Tr}`、`\text{sinh}`、`\text{Res}`、`\text{deg}`、`\text{const}` 等）。可重新换行/缩进、合并连续空格，不得改 token、不得行内↔行间。
2. **环境/标签/引用原样**：`\label`、`\begin{...}`/`\end{...}` 计数、`\cite{...}` 键与顺序照源；`[*]` 是原稿字面，保留为 `[*]`；不要写 `\cite{*}`。不要新增 `\ref`/`\eqref`。
3. **脚注/译注**：原文无脚注（无 `\footnote`）。**不新增 `\zhnote` 或脚注**。有疑问写进块级 handoff，不写进正文，不写 TODO/待核/???。
4. **不改结构**：`\section` 条数和层级照源；不增删段落、不合并段落、不自加小标题或定理环境；公式环境内部不能有空行。
5. **排版写法**：照源保留 `{\bf ...}`、`{\it ...}` 等旧写法；数学环境中的 `\text{...}` 不译；正文英文引号改中文全角引号；`--` 按语义处理。

## 四、语言与术语

1. 现代汉语数学书面语，准确、简洁；逻辑词按义（Thus/Hence/Therefore/In particular/Conversely/Similarly/Indeed/Note that/However/Actually 各用相应中文，不一律「因此」）。一句尽量 ≤60–70 汉字（公式列举可略宽）。
2. 本文是严格数学论文：定理/证明/命题语气照实；不增补论证，不弱化假设，不把「generic」随便改成「所有」。
3. 英文人名保留拉丁：Sutherland、Calogero、Verma、Laurent、Casimir、Sugawara、Cartan、Laplace、Frenkel、Poincaré–Birkhoff–Witt、Weierstrass、Calogero–Sutherland、Lax、Etingof、Kirillov、Heckman、Opdam、Olshanetsky、Perelomov、Malikov、Hayashi。术语与汉字间留一个半角空格（如 `Verma 模`、`Sugawara 算子`）。
4. 术语以 `工程文件/work/glossary.tsv` 为冻结口径（107 条数据，8 列：英文/中文/等级/依据/首次出现/说明）。表外词按学科通行中文；拿不准保留英文，并在 handoff 的「新术语」报告 Lead，不得自行造词或跨块改词。
5. 易错：
   - quantum integral=量子积分；in involution=对合；completely integrable=完全可积；algebraically independent=代数无关；
   - intertwiner/intertwining operator=交织算子；restricted dual module=限制对偶模；evaluation module=求值模；vertex operator=顶点算子；modified expectation value=修正期望值；one-point correlation function=单点关联函数；
   - regular expression=正则表达式（本稿专义，不是正则语言）；standard monomial=标准单项式；subsidiary degree=辅助次数；order=阶；degree=次数；symbol（微分算子）=象征；
   - highest weight=最高权；weight=权；lowest weight=最低权；critical level=临界水平；Sugawara operators=Sugawara 算子；parabolic differential equation=抛物型微分方程；
   - zonal spherical function=带状球函数；principal gradation=主分次；homogeneous=齐次的；Verma module=Verma 模；universal enveloping algebra=泛包络代数。
6. 希腊字母在正文必须放数学模式；原文已有 `\l` 是 `\lambda` 的宏（前导已 `\renewcommand{\l}{\lambda}`），照源保留。

## 五、逐块交付与自检

每译手**只许写**：
- `源码/chunks/chNN.tex`（整块中文译文，只含正文，不含导言）；
- `工程文件/work/handoff/chNN.md`（约 120–250 字：完成情况、假定、存疑/新术语、供 Lead 复核点）；
- `工程文件/work/reports/chNN.md`（≥5 行：块号、完成、公式/引用保留、自检结果、术语新见与存疑）。

**不得改**：其他块、`main.tex`、`refs.tex`、`frontmatter.tex`、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`contracts/`、`src_chunks/`、`tools_*.py`、施工表、任何仓级文件；不做 git；不跑 xelatex（Lead 统一装配）；不删文件。

写完后在工程根运行自检（必须 `PASS chNN`、失败 0）：
```
C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe 工程文件\work\tools_checkchunks.py chNN -v
C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe 工程文件\work\tools_matheq.py chNN -v
```
若 FAIL，按提示改**自己的 chunk**，不要改检查器或源块。完成后只回一句话摘要（不贴全文）。

## 六、Lead 后续验收

Lead 逐块读源＋译文，核对漏译/误译/术语/公式/参考文献/环境；跑全部机器门与独立只读审校，再做 S2/S3/S4。译手自述不算证据。
