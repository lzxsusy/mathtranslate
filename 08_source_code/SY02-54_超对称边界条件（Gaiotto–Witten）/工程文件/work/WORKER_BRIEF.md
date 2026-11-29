# worker 工作说明（SY02-54）

工程根目录（下称 `$P`）：

`C:/Users/admin/Desktop/数译发布/gitee_shuyi/08_source_code/SY02-54_超对称边界条件（Gaiotto–Witten）`

你的任务：把分配给你的底本印刷页范围，**全文**译成中文 LaTeX，写入分配给你的 `源码/chunks/ch-aX-YY.tex`。不删节、不概括、不写「略」。

## 先读这三样（按顺序）

1. `$P/工程文件/work/STYLE_GUIDE.md` —— 排版体例，硬性规则，逐条遵守。
2. `$P/工程文件/work/glossary.tsv` —— 术语表（`english ⇥ 中文 ⇥ 等级 ⇥ 依据 ⇥ 首现 ⇥ 说明`）。用 grep 搜你遇到的术语；表里没有的按 STYLE_GUIDE §6 处理。
3. LaTeX 风格样板（只看版式，内容别抄）：
   `C:/Users/admin/Desktop/数译发布/gitee_shuyi/08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/源码/chunks/ch-a1-00.tex`

## 原文与页面图

- 文本层：`C:/Users/admin/Downloads/gw08_work/pages/pNNN.txt`，**NNN = PDF 页码 − 1**（三位数，p003…p088）。
- 页面图：`C:/Users/admin/Downloads/gw08_work/png/pg-NN.png`，**NN = PDF 页码**（两位数，pg-04…pg-89），150 dpi。用 `read_image` 工具看。
- 页码换算：**印刷页 = PDF 页 − 1**。你的页范围见任务说明。
- 文本层的公式是残的（矩阵、上下标全乱）。**凡公式可疑，必须回 png 核对**，不要凭 LaTeX 源码猜。

## 硬性要求

- 每印刷页**开头**放 `\ysrc{印刷页}`，每页恰好一个。页锚放在段落之间或节标题前，不放行文中。
- 你的范围若从某节标题开始，写 `\section{…}`/`\subsection{…}`（标题译成中文）；§N 的编号由 main.tex 手工重置，你不用管计数器。
- 公式：编号公式一律 `\begin{equation} … \tag{2.13} \end{equation}`，编号照抄原文；无编号用 `\[ … \]`。
- 图：用 STYLE_GUIDE §5 的 fbox 占位框 + 中译图题，**不要**画 TikZ。
- 正文引用写 `[13]`，不用 `\cite`；参考文献用 `\begin{refs}`（只有 ch-a4-09 需要）。
- 底本笔误：正文照原，脚注 `\tn{原文作 …，疑为 …；此处保留原文。}`。
- 只写你这一个文件。**不要编译**（统稿统一编译）。**不要改** glossary、preamble、main.tex 或别人的 chunk。

## 写文件

用 `write` 工具直接写 UTF-8 文件（不要 heredoc / PowerShell 重定向）。一次写完整文件；写完用 `ops_inspect_local_file` 抽查首尾各 20 行，确认无截断、无 markdown 围栏（` ``` `）、无 `\documentclass`。

## 回报格式（最后一条消息）

```
文件：源码/chunks/ch-aX-YY.tex（行数）
覆盖：印刷页 a–b（PDF 页 c–d），公式 (2.x)–(2.y) 全部照编号
新术语：english → 中文（逐条）
存疑：p.XX 某式/某词，为什么存疑，我怎么处理的
未重绘图：p.XX 图 N
```
