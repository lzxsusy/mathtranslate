# STYLE_GUIDE · 《顶点代数与代数曲线（第二版）》中译注本

> 本文件是全书译文的唯一体例标准。译手动笔前必须通读一遍；与 `01_数学文献翻译纪律.md`
> 冲突时，以纪律文件为准，并在 block report 中报告冲突。
> 版本：v1.0（2026-11-23，Lead 冻结）　适用范围：`源码/chunks/*.tex` 全部块。

---

## 0. 一句话

**逐条照译、编号照录、公式对图、术语冻结、译注带来源。** 不意译、不省略、不合并段落、
不替作者补证明。

## 1. 底本与页码

- 底本 412 个 PDF 页，原书印刷页 = PDF 页 − 12（PDF 13 = p.1）。
- 每个块的任务书给出**原书页范围**；块内每页的英文文本在
  `_底本/SY02-25/ch/<block>.txt`，按 `===== PDF PAGE n (printed n-12) =====` 分段。
- **公式一律回页面图核对**：文字层的上下标会丢层级。渲染命令（在 `_底本/SY02-25/` 下）：
  ```
  pdftoppm -f 23 -l 23 -r 130 -png source.pdf pages/p
  ```
  然后用 `read_image` 看 `pages/p-023.png`。关键公式每块至少核对 3–5 处。

## 2. 文件与写作用域（互斥）

| 你只能写 | 你绝不能写 |
|---|---|
| `源码/chunks/<你的块>.tex` | `main.tex`、`preamble.tex`、别人的 chunk、`front/`、`back/` |
| `工程文件/block-reports/<你的块>-report.md` | `工程文件/STYLE_GUIDE.md`、`glossary.tsv` 的**已有行** |
| `工程文件/block-reports/<你的块>-formula-fixes.tsv` | `资料卡/` |
| `工程文件/work/handoff/<你的块>.md` | 任何 `_底本/` 下的文件（只读） |

`glossary.tsv` 只许**追加**新行（追加前先查重）。

## 3. 可用宏（只许用 preamble.tex 里已有的）

**禁止**在 chunk 里 `\newcommand` / `\def` / `\renewcommand`。缺什么就用标准 LaTeX 写全。

| 宏 | 含义 | 宏 | 含义 |
|---|---|---|---|
| `\Z \C \R \Q \N` | 数集 | `\OO` | $\mathcal O=\C[[t]]$ |
| `\KK` | $\mathcal K=\C((t))$ | `\DD` | 形式圆盘 $\Spec\OO$ |
| `\fg \fh \fn \fb \fp \fm` | 哥特体李代数 | `\fsl \fgl \fso \fsp` | $\mathfrak{sl}$ 等 |
| `\Vir` | Virasoro 代数 | `\Aut \Der \Spec \Hom \End` | 算子 |
| `\id \Res \Tr \tr \Ind \Coind` | 算子 | `\coker \im \rank \diag \wt \gr` | 算子 |
| `\ad \reg \sgn \Sym \Vect \Fun \Pic \Lie \Op` | 算子 | `\en{...}` | 英文原词（正体） |
| `\term{english}{中文}` | 术语首现 | `\zhnote{}` | 译注（脚注） |
| `\routenote{}` | 路线注（脚注） | `\srcpage{}` | 图注里的原书页 |
| `\para{n}{标题}` | 编号段落 | `\statement{类型}{n}{附注}` | 定义/定理/证明 |

`\term` 只在该术语**全书首次出现**时使用；不确定是否首现就不用，宁缺毋滥。

## 4. 结构：章、节、编号

- **章标题**：只在每章第一个块（`chNN`、`chNNa`、`intro`、`appendix`）写一次
  `\chapter{中文标题}` 与 `\label{ch:N}`。第二个块（`chNNb`）**绝对不写 `\chapter`**，
  直接从 `\section` 或正文续写，编号自动接续。
- **节**：`\section{中文标题}\label{sec:N.M}`，与原书 `N.M. 标题` 一一对应。
  原书某些节没有标题（如“1.5. Bibliographical notes”有），照原书。
- **编号段落**：原书每个自然段都带节内编号（1.1.1、1.1.2……），**照录**：
  ```
  \para{1.1.2}{作为分布的幂级数} 正文……
  ```
  编号与标题之间用 `\para` 自动排版；标题照译，不增删词。
- **定义/定理/引理/命题/推论/证明**：
  ```
  \statement{定义}{1.1.1}{} 正文……
  \statement{引理}{1.1.4}{（[Kac3]）} 正文……   % 第三参是原书附注，原样保留
  \statement{证明}{1.1.5}{} 正文……
  ```
  类型名用：定义、定理、引理、命题、推论、注、例、证明、猜想、问题。
- **交叉引用**：`\label{sec:1.2}`、`\label{def:1.1.1}`、`\label{thm:2.3.4}`、
  `\label{eq:1.1.4}`、`\label{fig:1.1}`；正文写“见 \S\ref{sec:1.2}”“由式
  \eqref{eq:1.1.4}”“定理 \ref{thm:2.3.4}”。**label 一旦写下不得改名**（别处可能引用）。
- 引用原书其他章时用 `第 \ref{ch:5} 章`。

## 5. 公式规范

- 带编号公式：编号是**原书编号的字面值**，不是自动编号：
  ```
  \begin{equation}
  \tag{1.1.2}
  \label{eq:1.1.2}
  ...
  \end{equation}
  ```
- 无编号：`\[ ... \]`；多行对齐无编号用 `align*`。
- 多行带编号：`align` 环境，每行 `\tag{1.1.9}` 或只给整体编号（照原书）。
- 分段函数用 `cases`；矩阵用 `pmatrix/bmatrix`。
- 不要用 `eqnarray`、不要用 `$$...$$`、不要在行内公式里写 `\displaystyle`（除非确有必要）。
- 算子名一律 `\operatorname{...}` 或已有宏；不要自造 `\mathrm{ad}` 之类（用 `\ad`）。
- `\left(` `\right)` 只在大括号真正需要时用；普通括号直接写 `(` `)`，避免尺寸忽大忽小。
- 公式内部的标点：句末逗号、句号按原文放在公式内。
- 公式**一个符号都不许改**。发现文字层与页面图不一致，以页面图为准，并在
  `<block>-formula-fixes.tsv` 登记（列：编号 / 文字层 / 页面图 / 处理）。
- 原书公式本身疑似笔误：**照录** + `\zhnote{【原文如此】……}` + 登记 `勘误表`。

## 6. 中文行文

- 一句不超过 60–70 个汉字；长句拆开。
- 禁用句式：“被……所……”“进行……的”“对于……而言”“起到……的作用”“有着……的意义”。
- 中英文之间加半角空格：`顶点代数 vertex algebra 的结构`（`\term` 已自动处理括号内英文）。
- 标点用全角：，。；：？！（）【】“”；公式后的标点按原文。
- 人名保留原文：Kac、Borcherds、Beilinson–Drinfeld；首次出现可加中文音译（如“卡茨”），
  但全书统一用原文，**不音译**。
- 数学术语按 `glossary.tsv`；表里没有的先查表、再查本库其他工程，仍无则保留英文并
  在 report 中提出。
- 忠实原文的论证顺序与语气，不添加“显然”“易得”（原文没有就不加）。

## 7. 译注（`\zhnote`）

只写三类：

1. **易错点预警**：读者容易把 A 误认成 B；
2. **含糊处的点拨**：原文一句话省略了关键前提或计算，补一句指路；
3. **背景直觉**：为什么这样定义、与哪一章呼应。

格式：`\zhnote{【原文如此】……}` / `\zhnote{…… [来源：Kac, Vertex Algebras for
Beginners, §1.3]}` / `\zhnote{…… [译者按（无外部依据）：……]}`。

- 每条注不超过 4 行；全书平均每 2–3 页不超过 1 条。
- **禁止**复述原文、空泛感叹、猜而不查、引黑名单来源（知乎/百度百科/CSDN/简书/
  公众号/博客/B站）。
- 来源分级：A = 正式出版物（书/论文，给作者+书名/编号+节）；B = nLab/Stacks/
  ProofWiki（须与 A 交叉）；I = 本库既定译法（写“本库 SY01-26 等”）。

## 8. 图表

- 原书简单示意图（圆盘、对角线、区间）用 TikZ 重画，风格与 `ch01.tex` 的
  `fig:1.1`、`fig:1.2` 一致；图注照译并加 `\srcpage{原书页}`。
- 复杂图（交换图、长公式图）用 `tikz-cd` 或直接放弃重画，在图位置写
  `\zhnote{原书 p.XX 有一幅示意图，此处从略：……}` 并在 report 里登记“图未重画”。
- 表格用 `booktabs`，不用竖线。

## 9. 编译自检（交稿前必须做）

```bash
cd 源码
python tools/check_chunk.py <block>
```
通过标准：**error 0**；undefined 允许（单块编译看不到别块的 label）；missing char 0；
Overfull 尽量 0，超过 3 条要逐条处理或报告。

另外做三件事：
1. 抽 3–5 个关键公式，回页面图逐符号核对；
2. 全文搜 `\TODO`，清零；
3. 检查 `$` 是否配对、`\begin`/`\end` 是否配对、花括号是否配对
   （`python tools/check_tex.py <block>`，若存在）。

## 10. 交付物（缺一不可）

1. `源码/chunks/<block>.tex`
2. `工程文件/block-reports/<block>-report.md`：完成范围、公式核对清单（编号+页码）、
   译注条数与来源、存疑处、未译/从略内容、术语新增。
3. `工程文件/block-reports/<block>-formula-fixes.tsv`（若无修正，写表头即可）。
4. `工程文件/work/handoff/<block>.md`：给下一块/Lead 的交接（3–8 行）。

## 11. 禁止事项（违反即返工）

- 改动 `main.tex`、`preamble.tex`、别人的 chunk；
- 增删原书编号、合并段落、省略“显然”段落、跳过习题式小节；
- 公式改写、约分、换记号；
- 在正文写本机绝对路径；
- 引用黑名单来源；
- 用 `\TODO` 交货而不在 report 中说明。
