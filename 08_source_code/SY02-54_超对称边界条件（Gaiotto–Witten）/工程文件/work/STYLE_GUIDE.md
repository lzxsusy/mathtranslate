# SY02-54 译文风格与 LaTeX 体例（worker 必读）

本文件是《超对称边界条件（Gaiotto–Witten）》中文译注本的硬性排版规则。样板：`源码/chunks/ch-a2-01.tex`。译者说明：`源码/front/translator.tex`。

## 1. 文件与范围

- 只写分配给你的那个 `源码/chunks/ch-aX-YY.tex`，不改别的文件，不编译（统一编译）。
- 覆盖分配给你的印刷页范围内的**全部**内容：正文、公式、脚注、图表标题。不删节，不概括，不写「略」。
- 页边界处被截断的句子照译到页末；下一片从下一页开头接着译。
- 译文用简体中文。人名保留原文（Gaiotto、Witten、Nahm、Slodowy、Kronheimer、Bielawski…）。

## 2. 页锚（必须）

每个印刷页的**起始处**放一个 `\ysrc{印刷页码}`。印刷页码 = PDF 页码 − 1（PDF 第 4 页 = 印刷页 3，正文从印刷页 3 起）。

例：PDF 第 4 页 → `\ysrc{3}`；PDF 第 45 页 → `\ysrc{44}`。
页锚写在段落之间或节标题之前，不要写在段落中途；每页恰好一个，不要重复。

## 3. 结构

- 本工程正文不用 `\chapter`：§1/§2/§3/§4 是顶层 `\section`，编号靠 main.tex 里手工 `\setcounter{section}{N-1}` 重置，因此：
  - §1 用 `\section{引言}`；
  - §2 用 `\section{半 BPS 边界条件}`，其下 `\subsection{基本例子}` 自动编为 2.1；
  - §3、§4 同理。
- 只有分片起点恰在 §N 开头时才写 `\section`；否则直接从正文/`\subsection` 接。
- 小节层级照原文：`\subsection{…}`、`\subsubsection{…}`；标题里的数学照排（`$N=4$` 等）。
- 原文没有编号定理环境；公式有编号，图有编号。

## 4. 公式（最重要）

- 所有编号公式用：
  ```latex
  \begin{equation}
    ... \tag{2.13}
  \end{equation}
  ```
  编号**照抄原文**（2.1, 2.2, …, 4.57），不重排、不合并、不省略。
- 无编号的展示公式用 `\[ ... \]`；行内用 `$...$`。
- 逐符号照抄：Γ 矩阵指标、上下标、ε 与 ϵ 的区别（原文 boundary 用 `\epsilon`、内部指标用 `\varepsilon` 时照原文）、`\tilde X` 与 `\vec X` 的区别（原文 `X~` 是 \tilde{X}，`~v` 是 \tilde{v}）。
- 文本层上下标会丢；遇到可疑处（如 `F IJ`、`Γ3Ψ`）用 `read_image` 看 `C:/Users/admin/Downloads/gw08_work/png/pg-NN.png`（NN = PDF 页，两位，如 `pg-45.png`）核对，不要猜。
- 矩阵用 `pmatrix`/`bmatrix`，照原文形状。

## 5. 图

原文 12 幅膜构型图。分片阶段：
```latex
\begin{figure}[htbp]
  \centering
  \fbox{\parbox{0.72\textwidth}{\centering\small 原文图 2：$n$ 张 D3 膜横穿一张 D5 膜（构型示意，重绘见成品）}}
  \caption{$n$ 张 D3 膜与一张 D5 膜相交。}
\end{figure}
```
图题必须译出；正文对图的指涉（「如图 2」）照译。**不要**自己画 TikZ（统稿统一重绘）。

## 6. 术语

- 先查 `工程文件/work/glossary.tsv`（`english ⇥ 中文 ⇥ 等级 ⇥ 依据 ⇥ 首现 ⇥ 说明`）。表里有的必须照用。
- 表里没有的：按上下文定一个，**首次出现**处写成「中文（English）」，并在回报里列出「新术语：english → 中文」。
- 固定写法：超对称边界条件、半 BPS 边界条件、Nahm 方程、Nahm 极点、矩映射、超凯勒商、超凯勒流形、Slodowy 切片、幂零轨道、共轭类、主嵌入、域壁、双基本超多重态、超多重态、矢量多重态、FI 项、S-对偶、电磁对偶、整体对称、规范群、真空模空间。
- 英文术语（Neumann、Dirichlet、Nahm、Slodowy、Janus 等）两侧留半角空格。

## 7. 语言纪律

- 中文全角标点；公式内的逗号句号用半角。
- 禁用「被……所」「进行……的」「对于……而言」；不用「笔者」「我们」以外的第一人称。
- 物理语气照原文：we expect → 我们预期；we believe → 我们相信；it is natural to guess → 自然的猜测是。不得把猜测写成已证明。
- 长句可拆，但不得改变逻辑连接（because / therefore / however / conversely 必须译出）。

## 8. 脚注与译注

- 原文脚注照译：`\footnote{…}`。
- 底本笔误：正文照原样，脚注 `\tn{原文作 ……，疑为 ……；此处保留原文。}`。
- 解释性译者注只允许两类：`\tn{[来源：…]……}`（白名单 nLab/Stacks/ProofWiki 或原文他处）或 `\tn{[译者按（上下文推断，无外部依据）：…]}`。不要写没有依据的「科普」。

## 9. 引用与文献

- 正文引用照原文写 `[13]`、`[19]`、`[6]`，**不要**用 `\cite`。
- 参考文献条目保留英文原貌，环境：
  ```latex
  \begin{refs}
  \item W. Nahm, \emph{A Simple Formalism for the BPS Monopole}, Phys. Lett. B90 (1980) 413.
  \end{refs}
  ```

## 10. 写文件

用 `write` 工具直接写 UTF-8 文件（不要 heredoc / PowerShell 重定向）。一次写完整文件；写完用 `ops_inspect_local_file` 抽查首尾各 20 行，确认无截断、无 markdown 围栏（` ``` `）、无 `\documentclass`。
