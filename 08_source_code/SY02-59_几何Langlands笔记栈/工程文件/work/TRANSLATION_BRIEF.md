# SY02-59 翻译brief（6 位译者共用）

## 底本
D. Gaitsgory, *Notes on Geometric Langlands: Stacks*, 2012-08-16，23 页，4 节。
- 页图（150 dpi，1275×1650）：`C:/Users/admin/Downloads/_tasks/sy0259_pages/pNN.png`
- 文字层（公式会乱，仅辅助）：本节 `工程文件/work/src/sNN.txt`
- **公式必须对照页图逐条核**；文字层只用来定位句子。

## 工程
`C:/Users/admin/Desktop/数译发布/wt_sy0259/08_source_code/SY02-59_几何Langlands笔记栈/`
- 只写自己的 `源码/chunks/sNN.tex`，**不改** main.tex / preamble.tex / 其他 chunk。
- 不跑 git，不动主工作区。

## LaTeX 约定
- 页首锚：每页第一段前写 `\srcpage{页码}`，每页恰好一次，页码递增。
- 节标题：`\section{中文标题}` 只在底本节标题出现的页写；`\subsection{...}` 对应底本的「1.1. Definition.」式小节。
- 编号段落：底本的「1.1.1. Let …」一律写 `\itemnum{1.1.1}` 后接正文；**编号照底本原样，跳号也照抄**，不要自己重排。
- 行内公式 `$...$`；行间 `\[...\]`；交换图用 `tikz-cd`。
- 定理类若底本以「Theorem 1.1.6.」起头，写成 `\itemnum{1.1.6}\textbf{定理.}` 再正文（或 `\begin{thm}`，但编号必须与底本一致，需要时用 `\itemnum` 最稳）。
- **禁用** `\ref \eqref \label \cite \pageref \autoref \nocite \bibliography`。文献引用照原文写 `[Lu0]`、`[TV1]` 等。
- 可用宏（preamble 已定义）：`\on \ol \Spec \PreStk \Stk \DGScha \QCoh \Coh \IndCoh \Vect \Grpd \cA…\cZ \fA…\fY \GG \mathbb{A}`；仿射空间写 `\mathbb{A}^n`（不要用 `\AA`）。
- 无法辨认的公式：`\todo{说明}` 并**在该节报告里列出**，不得静默猜。

## 汉语与术语
- 术语表：`工程文件/work/glossary.tsv`，必须逐条采用。关键：stack=叠、prestack=预叠、DG scheme=DG 概形、descent=下降、fppf 保留、smooth=光滑、flat=平坦、algebraic space=代数空间。
- 人名、术语首现保留英文，其后中文；例如「Jacob Lurie」「fppf 拓扑」。
- 译注 `\yizhu{...}` 只用于：`术语背景：`、`原文省略：`、`原文笔误：`、`存疑：`。每节 ≤3 条，宁少勿滥。
- 正文不得整段留英文（文献条目、括号内首现英文除外）。
- 语气：数学书面语，简洁；不要口语。

## 自检
写完运行（在工程根）：
`python 工程文件/tools/check_sections.py sNN`
必须 PASS（页锚、条目单调、括号/环境/$ 配平、无未译段）。有问题自己改到 PASS。
