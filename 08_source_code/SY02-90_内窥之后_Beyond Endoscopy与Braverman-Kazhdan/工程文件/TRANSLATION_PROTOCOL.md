# SY02-88 翻译协议（每个分块译者必读）

你的任务：把指定的一个 chunk（原书 PDF 的一段连续页）**逐段完整**译成中文，写成一个 `.tex` 文件。
这是**全译**，不是摘要、不是节译、不是改写；原文有几段就译几段，有几句就译几句。

## 1. 输入

- 抽取出的原文：`工程文件/work/src_text/<chunk>.txt`
  页标记形如 `%%% PAGE pdf=260 printed=247 %%%`。文本层有公式被线性化的痕迹，**公式一律以页面图为准**。
- 页面图：`工程文件/work/pages_png/<ch>/p<PDF页>.png`，150 dpi，逐页对照。
- 页眉（作者名、讲题）、页码、版权行（© 2024 World Scientific…）、DOI 行、`Contents` 列表：**不译、不抄**。

## 2. 输出

- 写到 `源码/chapters/<chunk>.tex`（覆盖同名占位文件）。
- 只含正文：**不要** `\documentclass`、`\usepackage`、`\begin{document}`、`\chapter`、`\tableofcontents`。
- 首行写 `% <chunk> 译文：PDF 页 X--Y，印刷页 A--B`；末行写 `% END <chunk>`。
- 每页正文前单独一行写页锚：`% <<PDF页260>>`（PDF 页码，不是印刷页码）。每页一个，不得合并、不得遗漏。

## 3. 结构

- 节：`\section{标题}`；子节：`\subsection{标题}`；三级：`\subsubsection{标题}`。
  编号由模板自动生成，**不要**在标题里手写 "1."、"2.1" 之类的数字。
- 定理类环境（第一个必选参数 = 原书编号，第二个可选参数 = 原书括号里的题名）：

  | 环境 | 写法 |
  |---|---|
  | 定理 | `\begin{thm}{2.6}[Plancherel]` … `\end{thm}` |
  | 命题 | `\begin{prop}{3.4}` |
  | 引理 | `\begin{lem}{2.1}` |
  | 推论 | `\begin{cor}{1.2}` |
  | 定义 | `\begin{defn}{2.1.1}` |
  | 例 | `\begin{exmp}{2.2}` |
  | 注 | `\begin{remk}{2.1}` |
  | 猜想 | `\begin{conj}{1}` |
  | 假设 | `\begin{hypo}{1.1}` |
  | 问题 | `\begin{ques}{1}` |
  | 记号 | `\begin{nota}` |
  | 断言 | `\begin{claim}` |

  无编号的加星：`\begin{thm*}…\end{thm*}`。证明用 `\begin{proof}…\end{proof}`（可带题名 `\begin{proof}[证明（续）]`）。
  原书编号必须原样照抄；若文本层数字残缺，以页面图为准。
- 公式：
  - 编号公式：`\begin{equation}\tag{2.3}` … `\end{equation}`；多行用 `\begin{align*}`，**每行** `\tag{2.4}`（含原书 (1-1) 这类写法）。
  - 无编号：`\[ … \]` 或 `\begin{align*}…\end{align*}`（不加 tag）。
  - **不要** `\label`、`\ref`、`\eqref`；正文引用直接写「(2.3)」「定理 2.6」。
- 列表：`\begin{enumerate}[label=(\roman*)]`、`\begin{itemize}`。
- 表格：`tabular` + `booktabs`（`\toprule` 等）。
- 交换图：`\[ \begin{tikzcd} A \arrow[r,"f"] & B \end{tikzcd} \]`。
- 脚注：`\footnote{…}`。引文：`\begin{quote}…\end{quote}`。
- 若 chunk 含参考文献（References），写：
  ```
  \section*{参考文献}
  \begin{thebibliography}{99}
  \bibitem[{[12]}]{g5-12} 作者, \emph{标题}, 期刊 卷 (年), 页码.
  \end{thebibliography}
  ```
  条目照原文抄（英文标题不译），标签保留原书编号，键名用 `g5-`/`a6-`/`l7-` 前缀。

## 4. 数学排版

- 所有数学（含单个变量、上下标、希腊字母）用 `$…$`；**禁止 Unicode 数学符号**（π ∫ ≤ → × 等），一律 LaTeX：`\pi \int \le \to \times`。
- 分式 `\frac{}{}`，独立公式用 `\dfrac`；`\sum`、`\int`、`\prod`、`\bigoplus`；上下标 `_{}` `^{}`。
- 已定义的算子：`\GL \SL \PGL \Sp \SO \SU \U \Gal \Hom \End \Aut \Ker \Ind \Res \Tr \Ad \ad \diag \rk \sgn \ord \vol \supp \Spec \Lie \Stab \Cent \Norm \Nm \disc \id`。
- 已定义的记号：`\F \Q \Z \R \C \A`（黑体域），`\Gm \Ga`，`\fg \ft \fn \fh \fsl \fso \fgl`，`\bG \bT \bH \bZ \bA \bV`，`\cO \cF \cS \cC \cD \cH \cM \cX \cY \cZ`，`\pp \mm`，`\ol{} \wh{} \wt{}`，`\st \Adm \Irr \Temp`，`\Wa \WQ`，`\Lg \LH`。
- 未定义算子用 `\operatorname{Foo}`；**绝对不要** `\newcommand`、`\def`、`\DeclareMathOperator`、`\usepackage`。
- 矩阵用 `pmatrix`/`bmatrix`/`array`；范数 `\|x\|`；内积 `\langle x,y\rangle`。

## 5. 语言与术语

- 学术书面语，简洁准确；“我们”指作者，必要时译作“我们”。
- 术语按 `工程文件/work/glossary.tsv`；首次出现写「中文（English）」，之后只用中文。
- 人名、机构名、定理名称（Plancherel、Tamagawa、Kirillov 等）保留原文。
- 结构性短语：e.g. → 例如；i.e. → 即；cf. → 参看；resp. → 分别；Recall that → 回忆；Note that → 注意；It follows that → 由此可知。
- 数字范围 `pp.~247--314`；年份、编号照抄。
- 原文强调用 `\emph{}`。

## 6. 交付前自查（必须做）

1. 每页都有 `% <<PDF页N>>` 页锚，数量与页数一致。
2. `\begin{` 与 `\end{` 配对；无未闭合环境。
3. 只用了第 4 节列出的宏与标准 LaTeX/amsmath 命令。
4. 全文搜不到 `\label`、`\ref`、`\eqref`、`\usepackage`、`\newcommand`、`\chapter`。
5. 没有整段英文残留（术语、人名、文献条目除外）。
6. 随机挑 3 个公式，回看页面图核对。

## 7. 禁止

- 禁止省略、合并、概括任何段落；禁止出现「（略）」「此处从略」。
- 禁止改动数学内容、编号、引用标签。
- 禁止翻译页眉、页码、版权行、DOI、Contents。
- 禁止把整段散文塞进公式环境来省事。

## 8. 回执

完成后报告：chunk 名、译了几页、公式数、定理环境数、疑点（PDF 页 + 问题）、文件路径。若一次写不完，可先 `write` 再 `edit` 追加，但最终文件必须覆盖全部页。
