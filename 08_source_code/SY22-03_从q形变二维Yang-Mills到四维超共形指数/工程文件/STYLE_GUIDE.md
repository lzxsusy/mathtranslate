# SY22-03 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md` v2.1、`17_仓库理念与上传规范.md`、`48_流水线三段式_施工装配验收_v1.md`；本文件只写**本篇的差异与裁决**。
> 术语已冻结：`工程文件/work/glossary.tsv`（91 条数据行）；定义：`definitions.tsv`（20 条）；疑点：`疑点清单.tsv`（20 条，未解 0）。

## 一、底本与页映射

- 底本 arXiv:1104.3850v1 [hep-th]，2011-04-19，5 页；预印本 YITP-SB-11-13。**原书页 = PDF 页**（offset 0）。
- 源 tex `arxiv_src/src/2dqYMindex26A.tex`（latin-1 字节；541 行）是**唯一数学依据**；PDF 文本层只用于定位页与核对排印，公式以上标、下标、花括号一律以源 tex 为准并回页面图抽查。
- 版式为论文体（PRL 快报），无定理环境；原文的 conjecture / evidence / checked 语气照译。

## 二、译名冻结（本卷裁决，详见 glossary.tsv）

| 英文 | 本译 | 依据／备注 |
|---|---|---|
| superconformal index | 超共形指数 | 从队列中文题名；不写「超共形指标」 |
| q-deformed | q-形变 | q 保留拉丁；不用「量子形变」 |
| quiver | 箭图 | 本库 TERMS.tsv T1587/T1588 |
| puncture | 穿刺点 | 本库 glossary_master（全库 588 处） |
| generalized quiver | 广义箭图 | |
| fugacity | 逸度 | 中文物理文献通行；味逸度、规范逸度 |
| structure constants | 结构常数 | 不写「结构常量」 |
| characters | 特征标 | |
| hypermultiplet / half-hypermultiplet | 超多重态／半超多重态 | 本库 glossary_master |
| vector multiplet | 矢量多重态 | 本库 glossary_master |
| Schur polynomial | Schur 多项式 | 人名保留 |
| Young diagram | Young 图 | 人名保留 |
| q-deformed number / q-dimension | q-形变数／q-维数 | 原文两词并见，分别照译 |
| building block / propagator / metric | 构造单元／传播子／度规 | |
| Higgs branch operator | Higgs 分支算符 | Higgs 保留拉丁 |
| protected operator | 受保护算符 | |
| commutant | 中心化子（commutant） | 首次括注，不写「对易子」 |
| S-duality / Argyres–Seiberg duality | S-对偶／Argyres–Seiberg 对偶 | 人名保留 |

- 记号 \$[x]_q\$、\$\eta_N\$、\$\mathcal I_{222}\$、\$\widehat{\mathcal I}_{222}\$、\$\widehat\eta_2\$、\{SU(N)_q}\$ 等均原样照排，不改写为别的字母。
- 记号 $[x]_q$、$\eta_N$、$\mathcal I_{222}$、$\widehat{\mathcal I}_{222}$、$\widehat\eta_2$、$C_{SU(N)_q}$ 等均原样照排，不改写为别的字母。
- 人名一律保留拉丁（Gadde、Rastelli、Razamat、Yan、Alday、Gaiotto、Tachikawa、Wyllard、Kinney、Maldacena、Minwalla、Raju、Romelsberger、Witten、Argyres、Seiberg、Aganagic、Ooguri、Saulina、Vafa、Buffenoir、Roche、Klimcik、Benini、Wecht、Chacaltana、Distler、Neitzke、Dolan、Osborn、Spiridonov、Beem、Gukov、Nekrasov、Moore、Mathematica、Haar、Cartan、Riemann、Liouville、Toda、Gamma 等）。Wenbin Yan 的中文名依源 tex 的 GBK 字节与底本 p1 作「颜文斌」。
- 标题：`从 $q$-形变二维 Yang--Mills 到四维超共形指数`（按任务指定中文题名；目录名不改）。
- **题名页与摘要的数学 token 口径（review03 R-06 裁定）**：摘要（`main.tex` 的 abstract）与八块正文同样严格保留源文数学 token——`${\cal N}=2$`、`$4d$`、`$2d$`、`$q$`、`$T_N$` 原样照排；维度词「四维／二维」只在中文叙述中出现，不替换摘要里的 `$4d$`／`$2d$`。题名的 `$q$` 同样保留在数学模式（标题另用 `\texorpdfstring` 给 PDF 书签纯文本，不影响数学）。

## 三、数学零改动（硬规则）

1. **逐字照抄**源 tex 的数学：`$...$`、`\be...\ee`（eqnarray）内的全部内容、上下标、`\frac`、`\sqrt`、`\biggl` 等括号尺寸、`\nonumber`、`\\` 换行位置、空白（math 内空白不影响输出）都不改。
2. `\label` 序列保持：`index`、`letterpart`、`following`、`su2norm`、`conjecture`、`YT`；`\ref`：`following` 一次（ch02）、`YT` 两次（ch07）；`\cite` 多重集与源逐项一致（不增不删）。
3. 原文用 `\be`/`\ee` 自定义宏（定义照源 tex：`\def\be{\begin{eqnarray}}` 等）。译文块仍用同样的 `\be...\ee`，环境计数与原文一致；不改成 `align`。
4. 源文疑似笔误（`diagarms`、`..`、`DEFG-0292-ER40697`）**照排不改**并在 `疑点清单.tsv` 登记；中译「Young 图」「照录基金号」等中文层面不受影响者不加正文注。
5. 任何新增解释只进 `\zhnote`（蓝色脚注），**不得进公式与正文**；`\zhnote` 放在完整句子后，不放 `\be...\ee` 内。
6. 源文 `\cite` 在中文句中位置可随语序微调，但键串（含逗号后空格，如 `{Aganagic:2004js, Buffenoir:1994fh}`）逐字保留。**译注中不写 `\cite`**（用纯文本文献键或 arXiv 号），以免扰乱 cite 多重集审计。
7. 源文的 `{\it ...}`、`{\bf ...}`、`\noindent`、`\smallskip`、`\subsubsection` 等强调／排版命令保留（内部人话译中文）。`\begin{figure}`、`\includegraphics` 的文件名改为 `youngsu2emb.pdf`（EPS 的等价 PDF 转换），`scale=0.35` 不变。

## 四、中文文风

1. 学术书面语；一句一个重心，主谓早出现；避免「被……所……」「进行……的讨论」「对于……而言」。
2. 全角标点：，。；：、（）「」——。数学模式内部不加中文标点；中文之间不得出现半角 `, ; : ! ?`（机器检查项）。
3. 英文术语、拉丁字母与汉字之间留一个半角空格；行内公式由 xeCJK 处理，通常前后留半角空格；`$q$-形变` 这类连写按原术语。
4. 术语按冻结表；同一英文词一处译法全篇一致；原文加引号的词（``reduced''、``single-letter''、``glue together''、``structure constants''、``generalized quivers''、``dynamical''、``known''）译作「」保留强调。
5. 语气：`we conjecture` → 「我们猜想」；`we are led to propose` → 「我们得到如下提议」；`we have checked` → 「我们已检验」；`It is straightforward to see` → 「容易看出」；`compelling evidence` → 「令人信服的证据」。**不得**把猜想写成定理、把检验写成证明。
6. 约定译法：`4d`/`2d` 在行内数学里保留 `$4d$`、`$2d$`，中文叙述可写「四维」「二维」；`$\mathcal N=2$` 原样；`S^3\times S^1` 原样。

## 五、译注（`\zhnote`）

- 定义：`\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}`（main.tex 前导区）。
- 每块 3 条，共 24 条；每条必须以 `[来源：...]` 或 `[译者按：...]` 开头（机器检查前者为 `[来源：`）。
- 来源只用 A（原书／原文引文）、B（中文通行用法等二手）、I（本库 glossary）或「[译者按：上下文推断]」；不引黑名单平台。本卷译注主要引原书页 §与式号、原文引文 [n] 的 arXiv 号；不编页码。
- 内容限于：易错记号（$[x]_q$ 的符号、$\eta_2$ 未重定义、$C_{SU(3)_q}$ 复用、`.` 省略号）、原文省略（$\chi_{hyp}$ 求和限）、词条首次出现（约化指数、逸度）、语气提醒（猜想非定理）。
- 译注计划逐块见 `work/contracts/chNN.md`；实际写入以各块为准，不临时增加新主题。

## 六、块文件格式

1. 每块首行注释：`% chNN 译稿（源：src_chunks/chNN_src.tex，源 tex 行 a–b，底本 pX–pY）`。
2. 块内只含 `\section`/`\subsection`/正文/`\be...\ee`/`figure`，不含导言、`\begin{document}`、`\title`、`\maketitle`、`\bibliography`。
3. 段落层级与源一致：§1 分两块（129 行处），其余按节/子节切；不合并或拆分 paragraph。
4. 章节标题人话译中文，标题中的数学照排（`\section{$SU(2)$ generalized quivers}` → `\section{$SU(2)$ 广义箭图}`；`\subsection{Three Maximal Punctures}` → `\subsection{三个极大穿刺点}` 等）。

## 七、自检

```bash
python 工程文件/work/tools_checkchunks.py chNN      # 单块；不带参数为 8 块全部
python 工程文件/work/tools_matheq.py                # 公式片段多重集（源 vs 译）
python 工程文件/work/tools_langcheck.py             # 文风/英文残留
python 工程文件/work/tools_build_main.py            # 重建 main.tex
python 工程文件/work/tools_finalize.py              # xelatex 三遍 + 统计 + 拷成品
```

`tools_checkchunks.py` 必须 8/8 PASS（0 失败）；否则不收块。
