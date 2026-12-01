# 译前契约 · ch05a

| 项 | 内容 |
| --- | --- |
| 块 id | `ch05a` |
| 原文范围 | 原书 pp.75–87（PDF pp.87–99） |
| 所在章 | 第 5 章 顶点代数的模与更多例子 |
| 原文来源 | `_底本/SY02-25/ch_blocks/ch05a.txt`（含 `===== PDF PAGE n =====` 分页标记） |
| 状态 | 已审，可开译 |

## 一句话主题

定义顶点代数的模（弱模），构造一维格顶点代数 V_Q，并用无穷楔空间给出玻色–费米对应。

## 原文开头

见 `ch_blocks/ch05a.txt` 第一页第一段（分页标记之后）。

## 本节覆盖的节

§5.1 顶点代数的模（p.76）、§5.2 一维整格相伴的顶点代数（p.80）、§5.3 玻色–费米对应（p.85）。

## 断言清单（本块必须完整译出的定义、命题、定理、引理、推论、注）

模的定义（顶点算子、真空、Borcherds 恒等式）；模同态；例；V_Q 的构造；玻色–费米对应（费米子 ↔ 玻色子）。

## 关键定义与构造

module over a vertex algebra、intertwining operator、lattice vertex algebra V_Q、infinite wedge space、boson-fermion correspondence。

## 记号约定（沿用全书）

- 编号照原书字面：段落 `\para{1.2.3}{标题}`，断言 `\statement{定义}{1.2.4}{}`，公式 `\tag{1.2.5}`。
- `\section{中文标题}\label{sec:1.2}`；b 块不写 `\chapter`，也不重复写章标题。
- 公式标签 `\label{eq:1.2.5}`；定理标签 `\label{thm:1.2.4}`（引理/命题/推论同样用 `thm:` 前缀，靠编号区分）。
- 图：`\begin{figure}[htbp]\centering ... \caption{...}\label{fig:1.2}\end{figure}`，并在图下 `\srcpage{原书页}`。

## 前提依赖

第 1–2 章。

## 公式与图清单

玻色–费米对应的顶点算子公式（含符号与指数）必须对图。

## 本块明确不做

- 不写章标题、不写下一块的任何内容。
- 不改公式；发现的原文笔误登记到 `ch05a-formula-fixes.tsv`，正文按原书照排并加 `\zhnote`。
- 不做排版美化（不调 `\vspace`、不改字号、不手动换行）。

## 下游接口

- 交稿：`源码/chunks/ch05a.tex`（以本文件为唯一源）。
- 报告：`工程文件/block-reports/ch05a-report.md`（页数、公式核对清单、新术语、疑点、未决事项）。
- 交接：`工程文件/work/handoff/ch05a.md`（下一块需要的记号、已定译名、待续线索）。

## 纪律摘要（违反即退回）

1. 只写 `源码/chunks/ch05a.tex`、`工程文件/block-reports/ch05a-report.md`、`工程文件/block-reports/ch05a-formula-fixes.tsv`、`工程文件/work/handoff/ch05a.md`；glossary 只允许在 `工程文件/work/glossary.tsv` 末尾追加缺失词条。
2. 不改 `preamble.tex`、`main.tex`、其他块、任何 `\label`；不新增 `\newcommand`/`\def`。
3. 公式一个字都不许动（含下标、括号、符号顺序）。文字层不可信，公式必须回页面图核对。
4. 译注 `\zhnote{...}` 只写三类：易错点、关键点拨、直觉解释；每条 ≤4 行；必须带 `[来源：…]` 或 `[译者按（无外部依据）：…]`。
5. 术语先用 `工程文件/work/glossary.tsv`；缺词先按 STYLE_GUIDE 规则定名并追加，交稿时在报告里列出新词。
6. 中文：一句 ≤60–70 汉字；禁「被…所…」「进行…的」「对于…而言」；中英文之间半角空格；全角标点。
7. 交稿前必须跑 `python tools/check_chunk.py ch05a`，error 必须 0，missing char 必须 0。
