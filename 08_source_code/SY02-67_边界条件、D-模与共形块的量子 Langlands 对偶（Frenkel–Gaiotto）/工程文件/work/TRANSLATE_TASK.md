# 单块翻译任务书（TRANSLATE TASK）

> 你是 SY02-67 工程的一名译手。你负责**一个 chunk**，把英文 LaTeX 正文译成
> 中文 LaTeX。完成即止，不要动别的块、不要改 preamble、不要建资料卡。

## 0. 必读（按顺序）

1. `C:\Users\admin\Downloads\SY02-67_FrenkelGaiotto2020\工程文件\STYLE_GUIDE.md`
2. `C:\Users\admin\Downloads\SY02-67_FrenkelGaiotto2020\工程文件\work\glossary.tsv`
3. `C:\Users\admin\Downloads\SY02-67_FrenkelGaiotto2020\工程文件\BRIEF.md` 的 §5、§6、§8
4. `C:\Users\admin\Downloads\SY02-67_FrenkelGaiotto2020\源码\preamble.tex`（只为了知道有哪些宏可用）

## 1. 输入输出

- 源：`C:\Users\admin\Downloads\SY02-67_FrenkelGaiotto2020\工程文件\work\chunks_src\chNN.tex`
- 输出：`C:\Users\admin\Downloads\SY02-67_FrenkelGaiotto2020\源码\chunks\chNN.tex`
- 输出目录可能不存在，需要自己建。
- 输出文件**只含正文**：从第一个 `\section`/`\subsection` 开始，到源文件末尾为止。
  不写 `\documentclass`、`\begin{document}`、`\end{document}`、`\input`、`\tableofcontents`。

## 2. 翻译规则（硬性）

1. **逐句照译，不增不删**。原文 N 个自然段，译文就是 N 个自然段，顺序不变。
   不要合并、不要省略「重复的」铺垫句、不要补原文没有的解释。
2. **数学原样**：`$...$`、`\[...\]`、`equation/align/CD/tikzcd` 环境、`\label`、
   `\eqref`、`\ref`、`\cite`、`\begin/\end` 名称、所有宏（`\Bun \LG \ka \mc \cM
   \OO \Loc \Gr \sto \wt \wh \ol \mb \ds \g \h \n \la \al \ka \lg \lka` 等）
   **一个字都不要改**；公式编号不增不减。
3. 只翻译：正文英文、`\section`/`\subsection`/`\subsubsection` 标题、`\caption`、
   表头与表内英文、`\footnote`、`\text{...}` 里的英文短语。
   `\label{...}` 里的字符串**不译**（哪怕含英文或空格）。
4. **术语查 `glossary.tsv`**。本块内首次出现：中文（English）；之后只用中文。
   oper、gerbe、qGL、WZW、BRST、人名、定理名不括注、保留拉丁字母。
   拿不准的不要自造，写进 `工程文件/work/term_requests/chNN.tsv`（两列：英文、建议中文）。
5. **中文标点全角**：，。；：！？「」（）；破折号「——」。数学模式内不变。
   汉字与英文/数字之间留半角空格。
6. 长句拆成 60–70 字以内的短句，但**不得改变数学内容或逻辑关系**。
7. 译注：`\begin{yizhu} ... \end{yizhu}`，全块 ≤3 条；只在术语易混、句子易误解、
   原文明显笔误时使用。宁缺毋滥。
8. 原文 `\subsection` 标题跨行时，合并成一行完整标题。
9. **不要**在译文里新增 `\label`；原文 `\label` 全部保留。
10. 不要改 `\begin{equation}` 的编号方式，不要手工写 `(3.12)` 之类编号。

## 3. 自检（写完文件后逐条做，报告里给数字）

1. 段落数：源文件空行分隔的段落块数 ≈ 译文件（允许 ±2，因为公式块可能分段）。
2. 公式环境计数：`\begin{equation}` 数量源=译；`\label` 数量源=译。
3. 「英文残留」扫描：用 grep 找连续的 5 个以上英文单词的行（排除 `\cite{}`、
   `\bibitem`、`\label{}`、`\ref{}`、`\begin{...}`、`\text{...}` 内允许保留的专名）。
   命中的真残留句子必须译掉。
4. 花括号平衡：`{` 与 `}` 数量相等；`\begin{` 与 `\end{` 数量相等。
5. 不得出现 `？？`、`！！`、`��` 之类的乱码。

## 4. 报告格式（≤120 字）

`chNN 完成：段落 X→Y，equation A→B，label C→D，译注 N 条，术语请求 M 条，英文残留 0。`
若有不一致，写明哪一段、为什么。

## 5. 禁止

- 禁止修改 `源码/preamble.tex`、`源码/main.tex`、别的 chunk、glossary。
- 禁止把公式改写成「更清楚」的形式。
- 禁止用 `\paragraph` 或自建环境。
- 禁止把 `\cite{...}` 换成脚注或删除。
