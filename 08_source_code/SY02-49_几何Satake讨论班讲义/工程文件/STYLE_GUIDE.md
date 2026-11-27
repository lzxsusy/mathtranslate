# SY02-49 译文风格与 LaTeX 体例（只写差异）

> 本文件是 `04_playbook/01_数学文献翻译纪律.md` v2.1 的本工程补充，**只写与通用纪律不同的地方**。
> 译前必读：`工程文件/work/glossary.tsv`（术语）、`资料卡/04-术语文献勘误.md`（已知底本笔误）、
> 样章 `源码/sections/s01-overview.tex`（语气与排版的样子）。

## 1. 语气

- 这是**课堂记录**，不是论文：保留讲者的口语、玩笑、跑题与「我们接下来要……」的过渡句。
  不要改写成教科书腔，不要把第一人称复数改成无人称。
- 但**数学陈述必须精确**：定理、定义、证明的每一步都要能读懂；原文含糊处用译注点出，不要替讲者补证明。
- 原文的 `(TODO: …)` 全部译成「（TODO：…）」并留在原位，**不补写、不删除**。

## 2. 页锚

- 每页起点放 `\srcpage{N}`（N = 底本页 = PDF 页，偏移 0）。页界落在句子中间时用 `\srcpageinl{N}`。
- 一页内只在页首放一次；不要在段中堆多个锚点。
- 锚点必须覆盖该节的全部页：例如 s04 覆盖 pp.8–13，就要出现 `\srcpage{8}` … `\srcpage{13}`。
  （下一页的锚点若落在下一节开头，则由下一节负责，本节不必写。）

## 3. 脚注：原文注 vs 译注（**最容易搞错**）

| 情形 | 写法 | 效果 |
|---|---|---|
| 底本自带的脚注 | `\ofn{译文}` | 脚注，前缀「原文注：」 |
| 译者补充、**有外部来源** | `\yizhu{译文}{来源}` | 楷体脚注 + [来源：…] |
| 译者补充、**无可查来源** | `\yizhuw{译文}` | 楷体脚注 + [译者按（无外部依据）] |

- 不要把底本脚注写成 `\yizhu`；也不要把自己的解释写成 `\ofn`。
- 来源必须是可查的：nLab / Stacks Project / 原始论文 / 本库既有译法（写 `本库 SY02-17 §…`）。
  禁止写「众所周知」「参见相关文献」；查不到就老老实实用 `\yizhuw`。
- 译注宁少勿多：只注「不注会读错」的地方（术语歧义、原文笔误、记号冲突、文献出入、玩笑双关）。

## 4. 公式

- 底本 PDF 的文本层公式是乱的（`G∨`、`Repfd`、上下标错位）。**公式一律按数学上下文重建**，
  并对照 `工程文件/work/pages/pNNN.png` 页面图核对；页面图与文本层冲突时以页面图为准。
- 行内用 `$...$`；独立公式用 `\[ ... \]`；需要原文编号时用
  `\begin{equation*}\tag{3.11} ... \end{equation*}`（编号与底本一致，不自动编号）。
- 不要用 `$$...$$`；不要用 `\bf`、`\rm` 等老式命令；花体用 `\mathcal{}`。
- 底本用 `G^∨` 表示 Langlands 对偶群，统一写 `G^{\vee}`（或宏 `\gv` 表示李代数对偶，注意区分）。

## 5. 定理类环境与编号（**必须与底本编号一致**）

- 环境：`theorem` 定理、`proposition` 命题、`lemma` 引理、`corollary` 推论、`definition` 定义、
  `example` 例、`construction` 构造、`question` 问题、`remark` 注、`conjecture` 猜想、
  `notation` 记号、`fact` 事实、`exercise` 练习、`warning` 警告、`hope` 期望。
- 编号**手写**，与底本完全一致：
  ```latex
  \numthm{3.10}
  \begin{theorem}[Beauville–Laszlo]\label{thm:3.10}
  ...
  \end{theorem}
  ```
  `\numthm{...}` 必须紧贴在 `\begin` 之前；`\label` 紧跟 `\begin`。
- 底本编号有跳号（例如 §4 从 4.5 跳到 4.7）时**照跳**，不要补号。
- 交叉引用用 `\ref{thm:3.10}`，不要手写「定理 3.10」。
- 节的层级：`\section{…（9 月 1 日）}`；底本的 `13.1`、`13.2` 这类小节用 `\subsection{...}`。

## 6. 记号宏（preamble 已定义，直接用）

`\FF \QQ \ZZ \RR \CC \PP \AA \GG`、`\mm \pp`、`\oo`（花体 O）、`\Bun`、`\Gr`、`\Rep`、`\Vect`、
`\QCoh`、`\cO \cF \cG \cH \cL \cM \cX \cY \cZ`（以及 `\cA`–`\cZ` 全套）、
`\wt{} \ol{} \ul{}`、`\Spec \Aut \Hom \End \Ext \id \im \coker \rk \Pic \Lie \Sym \Ind \Res \Tr \Gal`、
`\Sat \SatG \SatX \GrG \GrT \GrB \LGG \LGM`、`\Lg \Lt \Lb \Lm \Lh \Ln \gv`、`\supp`、`\Loc \Perv \IC`、
`\BunG`、`\Dt`（$\widehat D$）、`\cGr`、`\pow{p}{q}`（$^{p}q$）。

- 没有的宏：**就地写全**（`\mathrm{...}` / `\operatorname{...}`），不要改 preamble——preamble 由主控统一维护。
- 需要新宏时，在报告里写明「建议宏 `\foo` = …」，由主控加。

## 7. 图表

- §2 的 Figure 1（$SL_2(\mathbb Q_3)$ 的 Bruhat–Tits 树）用 TikZ 重绘：黑白二部、根节点度数 $q+1=4$、
  三层即可，图注照原文并注明「据底本 Figure 1 重绘；原图取自 \texttt{tex.stackexchange.com/a/135764}」。
- 底本其余内容无嵌入图；不要自行补图、补表。

## 8. 排版细节

- 中文与行内公式之间不加空格（ctex 自动处理）；英文术语与中文之间也不强加空格。
- 引号用「」，书名/术语原文用 *斜体*（`\emph{}`）；破折号用 ——。
- 列表用 `itemize`/`enumerate`，加 `[leftmargin=1.6em,itemsep=2pt]`。
- 每节文件开头写一行注释：`% sNN —— 底本第 N 节（pp.a–b）`。

## 9. 交付前自检（每节必做）

1. `python 工程文件/tools/check_section.py sNN` → 必须 `OK`。
2. 页锚齐全：`grep -o 'srcpage{[0-9]*}'` 的结果覆盖本节全部页。
3. 底本每个编号条目（定理/命题/定义/例…）在译文中都有对应环境，编号一致。
4. 新增术语已写进 `工程文件/reports/sNN-*.md` 的「新增术语」表；新发现的底本笔误写进同报告「底本笔误」。
