# 翻译规格（SY02-133）

底本：Xinwen Zhu, *Coherent sheaves on the stack of Langlands parameters*（arXiv:2008.02998，83 页）。
任务：把 `源码/en/chunk-NN.tex` 的英文散文译成中文，数学与 LaTeX 结构原样保留。

## 硬规则

1. **数学模式内一律不动**：`$...$`、`$$...$$`、`\[...\]`、`equation/align/xy` 等环境中的内容逐字符保留（包括空格与换行）；`\text{...}`、`\mathrm{...}` 里的内容也保留英文。
2. **命令与标签不动**：`\label`、`\ref`、`\eqref`、`\cite`、`\begin`/`\end` 的环境名、`\item`、宏名、可选参数（如 `[section]`、`\begin{theorem}[X]` 里的 X 若是人名可保留）全部原样。
3. **只译文字**：正文、节标题（`\section{...}`/`\subsection{...}` 的花括号内文字）、定理/命题/引理/推论/定义/例/注/猜想 环境内的文字、脚注、`\emph{...}` 内的词、图表标题。
4. **不增删**：不合并或拆分段落，不补论证，不改编号，不删公式；原文的空行结构保持。
5. **删除纯注释行**（以 `%` 开头的行可以整行删除）；行尾注释保留 `%` 之后原样或删去均可，但不得吃掉正文。
6. **人名、刊物、定理专名保留英文**（如 Langlands、Satake、Springer、Hecke、Shimura、Shtuka、Frobenius、Weil、Koszul、Artin、Derived Satake）；首次出现可在中文后括注英文。
7. 中文标点用全角，数学前后空格自然；不要出现 Unicode 数学符号（≤、∈、→ 等），一律用 LaTeX 命令。
8. 输出文件必须是可直接 `\input` 的纯 LaTeX 片段：不要 `\documentclass`、不要代码块围栏、不要任何解释文字。
9. 术语严格按 `GLOSSARY.md`；表里没有的，按数学惯例译并在全篇保持一致。

## 交付

用 write 工具写输出文件（UTF-8，无 BOM）。完成后只回复一行：`OK <输出行数>`。
