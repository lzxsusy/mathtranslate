# SY22-01 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md` v2.1 与 `17_仓库理念与上传规范.md`；本文件只写**本工程的差异与裁决**。
> 上位文件冲突时以《纪律》为准。术语已冻结，见 `工程文件/work/glossary.tsv`；定义见 `definitions.tsv`。

## 一、文体

1. 中文书面语，学术论文体；一句一个逻辑重心，主谓早出现。不用"被……所……""进行……的讨论""对于……而言"。
2. 英文字术词与汉字之间留一个半角空格：`Hitchin 系统`、`crepant 消解`、`$k$-线性`、`4d $\mathcal N=2$`。
3. 汉字之间一律全角标点（，。；：、（）「」"——）。数学模式内部不加中文标点。
4. 人名保留原文（Bingyi Chen、Khinich、Watanabe、Riemenschneider、Schlessinger、Reid、Kawamata、Yau、Yu、Ngô 等），不音译。
5. 原书的 `we conjecture` / `we tend to believe` / `It would be very interesting` 等语气**照译**，不得升格为断言，也不得删去。

## 二、数学零改动（硬规则）

以下一律**原样照排，一个字符都不改**：

- `$...$`、`$$...$$`、`\[...\]`、`equation`/`align`/`aligned`/`gathered`/`matrix` 等环境内的全部内容，含空格与换行；
- `\label{}`、`\ref{}`、`\eqref{}`、`\cite{}` 的参数（**底本里的疑似笔误也不改**，例如 `\ref{the1}` 应为 `\ref{the2}` 之处，只在译注里说明）；
- 图环境 `\begin{figure}...\end{figure}`、`\includegraphics`、`\caption` 里的数学；
- 自定义宏（`\Bbb`、`\C`、`\m`、`\f`、`\pc`、`\mat`、`\smat`、`\set`、`\scap`、`\wo`、`\1`、`\ge`、`\le`、`\x`、`\ox`、`\oa`、`\wt`、`\wh`、`\ol`、`\sbs`、`\str`、`\bsl`、`\fa`、`\DP`…）原样使用，不要换成"标准"写法。

**要译的**：正文人话；节标题；`\begin{thm}` 之后的定理名与陈述里的人话；环境的**可选参数**里的人话（如 `\begin{proof}[Proof of Theorem \ref{the1}]` → `\begin{proof}[定理 \ref{the1} 的证明]`）；`\emph{}`、`\textbf{}`、`\text{}`、`\mbox{}` 里的人话；`\caption{}` 里的人话。`\emph`/`\textbf` 保留命令本身。

**断行**：确有一行超宽时，只许用 `gathered`/`aligned`/`\left.\right.`/`\!` 调整，不改任何数学符号。首选加大 `\emergencystretch`（已在主控文件里设 6em）。长公式一律不要自己拆——先报给 Lead。

## 三、定理环境与编号（不得改动）

| 环境 | 中文名 | 编号方式 |
|---|---|---|
| `thm` | 定理 | 按节，3.1、3.2、… |
| `cor` | 推论 | 按节，独立计数（3.1、3.2） |
| `cla` | 断言 | 按节（3.1） |
| `rem` | 注 | 按节（3.1、3.2、3.3） |
| `exa` | 例 | **全局**编号（例 1、2、3） |
| `dfn`/`lem`/`prp`/`state` | 定义/引理/命题/陈述 | 按节（本工程未用） |

**不要合并计数器**，不要把 `\begin{thm}` 改成 `\begin{定理}`，不要手写"定理 3.3"这样的编号（一律用 `\ref`）。`\begin{proof}` 的编号与标题不显示，`[Proof of Theorem \ref{the1}]` 改成 `[定理 \ref{the1} 的证明]`。

## 四、译注（每块 2–3 条，硬要求）

命令：`\zhnote{...}`（已在前导区定义为蓝色脚注）。

每条必须以来源标记**开头**，二选一：

- `\zhnote{[来源：原文 §3 p5] ……}`——依据底本自身的位置与内容；
- `\zhnote{[译者按：……] ……}`——译者补充的解释。

写法要求：

1. 一条讲清一件事，40–160 字；不要"很重要/值得注意"这类空话。
2. 位置选在**真正会卡住读者**的地方：疑似笔误、跳步、记号二义、术语首次出现、物理与几何的对应。
3. **禁止**放在行间公式内部或 `\begin{equation}` 与 `\end{equation}` 之间；放在公式前后的中文句子末尾（`\zhnote` 自带 `\nobreak` 防标号落单）。
4. 只许引 A/B/I 级来源；**禁止《纪律》§2.5.9 列出的黑名单来源**（清单见 `04_playbook/01_数学文献翻译纪律.md` §2.5.9，此处不重复列举）。底本自身（`[来源：原文 §x p y]`）是最常用、也最安全的依据。
5. 每条译注的内容已在 `工程文件/work/疑点清单.tsv` 里登记过（见各块契约的"本块断言清单"与"译注计划"）；写的时候**照契约走**，不要临时加新主题。

## 五、块内结构

1. 块文件只含 `\section`/正文/环境，**不含** `\documentclass`、`\begin{document}`、`\title`、`\maketitle`、`\bibliography`。
2. 保留源块里的 `%` 注释行（可译成人话，但不要删掉信息）；`\label{sec1}`、`\label{sec3}` 等原样保留。
3. 源块的段落切分基本保留；允许为中文语序合并/拆分**句子**，不允许合并/拆分**段落层级**（`\section` 顺序、段落数、itemize/enumerate 的条目数必须与源块一致）。
4. 首行写一行注释：`% chNN 译稿（源：src_chunks/chNN_src.tex，原文行 a–b）`。

## 六、自检（交稿前必须做）

```bash
cd 08_source_code/SY22-01_4dN2SCFT与奇点理论III_刚性奇点
python 工程文件/work/tools_checkchunks.py chNN
```

检查项：`\label`/`\ref`/`\eqref`/`\cite` 集合与序号、行内数学片段多重集、行间公式体、环境计数、汉字数、译注条数与来源标记、中文之间的半角标点、残留标记（TODO/待补）。**必须全 PASS 才交**。
