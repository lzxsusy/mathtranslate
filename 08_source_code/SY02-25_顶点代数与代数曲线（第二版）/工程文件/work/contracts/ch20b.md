# 译前契约 · ch20b

| 项 | 内容 |
| --- | --- |
| 块 id | `ch20b` |
| 原文范围 | 原书 pp.363–374（PDF pp.375–386） |
| 所在章 | 第 20 章 因子化 |
| 原文来源 | `_底本/SY02-25/ch_blocks/ch20b.txt`（含 `===== PDF PAGE n =====` 分页标记） |
| 状态 | 已审，可开译 |

## 一句话主题

因子化代数的例子与手征 Hecke 代数，收束全书。

## 原文开头

见 `ch_blocks/ch20b.txt` 第一页第一段（分页标记之后）。

## 本节覆盖的节

§20.4 因子化代数的例子（p.363）、§20.5 因子化与手征 Hecke 代数（p.369）、§20.6 文献注记（p.374）。

## 断言清单（本块必须完整译出的定义、命题、定理、引理、推论、注）

因子化代数的例子；手征 Hecke 代数；注记。

## 关键定义与构造

chiral Hecke algebra、factorization algebra examples。

## 记号约定（沿用全书）

- 编号照原书字面：段落 `\para{1.2.3}{标题}`，断言 `\statement{定义}{1.2.4}{}`，公式 `\tag{1.2.5}`。
- `\section{中文标题}\label{sec:1.2}`；b 块不写 `\chapter`，也不重复写章标题。
- 公式标签 `\label{eq:1.2.5}`；定理标签 `\label{thm:1.2.4}`（引理/命题/推论同样用 `thm:` 前缀，靠编号区分）。
- 图：`\begin{figure}[htbp]\centering ... \caption{...}\label{fig:1.2}\end{figure}`，并在图下 `\srcpage{原书页}`。

## 前提依赖

ch20a。

## 公式与图清单

Hecke 对应的图。

## 本块明确不做

- 不写章标题、不写下一块的任何内容。
- 不改公式；发现的原文笔误登记到 `ch20b-formula-fixes.tsv`，正文按原书照排并加 `\zhnote`。
- 不做排版美化（不调 `\vspace`、不改字号、不手动换行）。

## 下游接口

- 交稿：`源码/chunks/ch20b.tex`（以本文件为唯一源）。
- 报告：`工程文件/block-reports/ch20b-report.md`（页数、公式核对清单、新术语、疑点、未决事项）。
- 交接：`工程文件/work/handoff/ch20b.md`（下一块需要的记号、已定译名、待续线索）。

## 纪律摘要（违反即退回）

1. 只写 `源码/chunks/ch20b.tex`、`工程文件/block-reports/ch20b-report.md`、`工程文件/block-reports/ch20b-formula-fixes.tsv`、`工程文件/work/handoff/ch20b.md`；glossary 只允许在 `工程文件/work/glossary.tsv` 末尾追加缺失词条。
2. 不改 `preamble.tex`、`main.tex`、其他块、任何 `\label`；不新增 `\newcommand`/`\def`。
3. 公式一个字都不许动（含下标、括号、符号顺序）。文字层不可信，公式必须回页面图核对。
4. 译注 `\zhnote{...}` 只写三类：易错点、关键点拨、直觉解释；每条 ≤4 行；必须带 `[来源：…]` 或 `[译者按（无外部依据）：…]`。
5. 术语先用 `工程文件/work/glossary.tsv`；缺词先按 STYLE_GUIDE 规则定名并追加，交稿时在报告里列出新词。
6. 中文：一句 ≤60–70 汉字；禁「被…所…」「进行…的」「对于…而言」；中英文之间半角空格；全角标点。
7. 交稿前必须跑 `python tools/check_chunk.py ch20b`，error 必须 0，missing char 必须 0。
