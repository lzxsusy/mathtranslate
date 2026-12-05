# SY02-99 逐块翻译简则（子代理必读）

本工程把两篇论文合译为一卷：上篇 arXiv:2507.07807v2《On the squares functor and the Gaitsgory–Rozenblyum conjecture》（21 页，PDF 第 1–21 页），下篇 arXiv:2509.14364v1《Multiplicative Hitchin fibrations and Langlands duality》（51 页，PDF 第 22–72 页）。你只负责一个块（chunk）。

## 输入
- 原文：`工程文件/work/orig/<id>.tex`（已按合卷方案改过宏名，**不要改回**）
- 契约：`工程文件/work/contracts/<id>.md`（本块主题、断言清单、公式图数量、label 清单）
- 术语：`工程文件/work/glossary.tsv`、`工程文件/work/definitions.tsv`
- 文体样例：`源码/chunks/a00.tex`（卷首与摘要）、`源码/preamble.tex`（宏定义，只读）

## 输出
- 只写 `源码/chunks/<id>.tex`（UTF-8，无 BOM）。**不要动任何其他文件**，不要改 `main.tex`、`preamble.tex`、`工程文件/` 与其他 chunk。

## 铁律（违反即返工）
1. **数学零改动**：`$...$`、`$$...$$`、`\[...\]`、`\(...\)`、所有 `\begin{equation}/align/gather/multline/eqnarray/tikzcd/array` 等环境内部，逐字符照抄（包括空格、`\\`、`&`、`\label`、`\tag`）。只翻译数学之外的中文。
2. **环境与参数原样**：`\begin{...}`/`\end{...}` 名称、可选参数（如 `[t]`、`[2]`）、`\label{...}`、`\ref{...}`、`\eqref{...}`、`\pageref{...}`、`\cite{...}`、`\acite{...}`、`\bibitem` 一律不改。环境名不得增删。
3. **图环境内部一律原样**：`tikzcd`、`tikzpicture` 的节点文字、箭头、`\\[1ex]`、`&` 全部保留，不译。
4. `\text{}`、`\mbox{}`、`\emph{}`、`\textbf{}` 里的**人话英文要译**（数学记号如 `\text{Spec}` 若为算子名可保留）；环境标题、`\caption{}` 要译。
5. 标题层级：`\section{}`/`\subsection{}`/`\subsubsection{}`/`\paragraph{}` 的标题译成中文（专名保留原文）；`\subsection*{Conventions}` → `\subsection*{约定}` 之类。
6. 人名保留原文（首现可写「Félix Loubaton」不音译）；机构名、arXiv 编号、定理编号不动。
7. 中文用书面语；汉字之间用全角标点（，。；：！？「」），不得出现半角 `,;:!?` 夹在汉字之间；英文/数学与汉字之间不强制空格，但同一块内保持一致（建议不加空格，除非原文有）。
8. 长句可拆成短句，但不得增删内容、不得改写数学结论、不得加原文没有的断言。
9. 每块 2–3 条译注，写成脚注宏：
   - `\zhnote{[来源：原文 §2 p.5]……}` 用来说明术语取舍、原文歧义或直译保留处；
   - `\zhnote{[译者按：……]}` 用来补充必要背景（只写确有帮助的，不写空话）。
   位置放在相关句末，紧跟标点之后。**必须 2–3 条**，全文其他块不重复同一译注。
10. 末尾不要加「（未完）」「待补」之类占位；不要留 TODO/XXX/???。

## 术语
以 `glossary.tsv` 为准（如 $(\infty,2)$-范畴、Gray 张量积、平方函子、gaunt（不译）、有向 Čech 脉、乘性 Hitchin 纤维化、cameral 覆盖、不变群/余不变群、折叠根系、扭共轭、Steinberg 截面/拟截面、Vinberg 半群、Prym 簇、双线性丛）。glossary 未收的术语：首现写「中文（English）」，后文用中文。

## 自查（必须做，直到通过）
在工程根目录运行：

```
python 工程文件/tools/check_chunk.py <id>
```

它会比对原文与译文的：环境 begin/end 多重集与配对、`\label/\ref/\eqref/\pageref/\cite` 序列、数学片段多重集（逐字符归一化空白）、汉字数、`\zhnote` 条数（2–3）、汉字间半角标点、残留占位符。
输出「✓ 通过」才算完成；若报「数学片段不一致」，逐段找回原文照抄，不要改写公式。

## 完成后回报（一条消息）
`<id> 完成：行数 N，汉字 M，\zhnote K 条，check：✓ 通过`（若仍有报错，说明具体项）。
