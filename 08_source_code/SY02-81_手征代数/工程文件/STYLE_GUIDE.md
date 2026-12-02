# STYLE_GUIDE · 《手征代数》中译注本

> 本文件是全书译文的唯一体例标准。译手动笔前必须完整读一遍。
> 与 `04_playbook/01_数学文献翻译纪律.md` 冲突时，以纪律文件为准，并在块报告中记录。
> 版本：v1.0（2026-12-02，Lead 冻结）　适用范围：`源码/chapters/*.tex` 全部块。

---

## 0. 一句话

**逐段照译、编号照录、公式重建、术语冻结、页页留痕。** 不省略、不合并、不概括、
不替作者补证明；拿不准的公式回看页面图，拿不准的术语查表并在报告中登记。

## 1. 底本与页码

- 底本 377 个 PDF 页；**原书印刷页 = PDF 页 − 2**（PDF 13 = 原书 p.11）。
- 每个块的英文文本在 `C:\Users\admin\Downloads\bd_src\chunks\<id>.txt`，按
  `% ===== PDF page n (printed n-2) =====` 分段。
- 页面图在 `C:\Users\admin\Downloads\bd_src\pages\pNNN.png`（NNN = PDF 页码，150 dpi 灰度）。
  公式看不清时用 `read_image` 打开对应页；不要把整块所有页都读一遍，只读存疑页。
- 文本层是从 PDF 直接抽的：**上下标会掉到下一行、分式会散开、花体字母会变成普通字母**。
  公式必须按数学含义重建，不能照抄文本层的乱序。

## 2. 文件与写作用域（互斥）

| 你只能写 | 你绝不能写 |
|---|---|
| `源码/chapters/<你的块>.tex` | `main.tex`、`preamble.tex`、别人的 chunk、`front/`、`back/` |
| `工程文件/block-reports/<你的块>-report.md` | `STYLE_GUIDE.md`、`术语表.tsv`、`施工计划.md` |

`术语表.tsv` **只读**；新术语写进你的块报告，由 Lead 合并。

## 3. 块的骨架（严格照此）

### 3.1 章首块（施工计划里 `first=true` 且 chapter 非空）

```latex
\chapter{公理模式}
\section{伪张量范畴}
% [p.11]
（正文）
% [p.12]
（正文）
```

章首若有题词（epigraph），放在 `\chapter` 之后、`\section` 之前，用
`\begin{quote}\itshape ... \end{quote}`，原文题词要译成中文，作者署名行保留原文。

### 3.2 节首块（`first=false`、`chapter` 非空、且是该节第一块）

```latex
\section{补充}
% [p.18]
（正文）
```

### 3.3 续块（该节的第二、三块）

```latex
% [p.40]
（正文）
```
**不要**再写 `\section`，也不要写 `\chapter`。

### 3.4 导言块

第一块：
```latex
\frontchapter{导言}{intro}
% [p.1]
（正文）
```
第二块直接 `% [p.9]` 开头。

## 4. 编号段落（全书最重要的体例）

原书几乎每个自然段/定义/定理/证明都带节内编号，如 `2.1.8.`、`3.3.3.`。

- 每个编号段落开头写 `\srcnum{2.1.8.}`（**编号连末尾的点一起照录**），后接正文。
  例：
  ```latex
  \srcnum{2.1.8.} 诱导 D-模。设 $i: Y \hookrightarrow X$ 是闭嵌入……
  ```
- 原书编号**一个都不能少、不能改、不能重排**；编号之间没有编号的段落也要译，
  接在上一段后面，不要硬塞编号。
- 段内小项用 `\begin{enumerate}[label=(\roman*)]` 或 `\bditem{i}`；原文用 (i)(ii) 的
  照录 (i)(ii)，用 (a)(b) 的照录 (a)(b)。
- 原书的 `Definition.` `Theorem.` `Lemma.` `Proposition.` `Corollary.` `Proof.`
  `Remark.` `Example.` `Exercise.` `Claim.` `Assertion.` 等引导词，用中文
  **定义. 定理. 引理. 命题. 推论. 证明. 注. 例. 练习. 断言.**（加粗可选，
  统一用 `\bdhead{定理.}` 或直接“定理.”开头，全块一致）。
- 证明末尾的 `□` 用 `\qed` 或 `\hfill$\square$`；原文没有就不加。

## 5. 公式

1. 行内公式 `$...$`；行间公式 `\[ ... \]`。
2. **带原书编号的公式**必须带编号，用：
   ```latex
   \begin{equation*}\tag{2.1.8.1}
     ...
   \end{equation*}
   ```
   编号照录（`\tag` 会自动加圆括号）。多行对齐用 `align*` + `\tag`。
3. 交换图用 `tikzcd`：
   ```latex
   \[\begin{tikzcd}
     A \arrow[r, "f"] \arrow[d, "g"'] & B \arrow[d, "h"] \\
     C \arrow[r, "k"'] & D
   \end{tikzcd}\]
   ```
   箭头方向/标签拿不准时，按上下文补全，并在该图后加 `% DIAGRAM-CHECK: ...` 说明。
   实在无法重画的复杂图，用 `% DIAGRAM-MISSING: 原书 p.xx 图` 标记并简述图的内容，
   **不许默默丢掉**。
4. 常用写法：`\operatorname{Hom}`、`\mathrm{Lie}^*`、`D_X`、`\mathcal{O}_X`、
   `\otimes`、`\boxtimes`、`\twoheadrightarrow`、`\hookrightarrow`、
   `\xrightarrow{f}`、`\overset{\sim}{\to}`、`\simeq`、`\cong`、`\colim`、`\lim`。
5. 文本层里的 `ﬁ` `ﬂ` `ﬀ` 是连字，还原成 fi/fl/ff；`−` 是负号，用 `$-$`。
6. 不要用 Unicode 数学符号（α β ≤ → ⊗ 等）出现在正文；一律进数学模式。

## 6. 术语

- 严格按 `工程文件/术语表.tsv`（列：english / 中文 / 备注）。
- 首次出现：`中文（English）`，例如 `手征代数（chiral algebra）`；同一块内后文只用中文。
  人名、文献标签、`D`、`Lie`、`BV`、`BRST` 等保留原文的缩写不括注。
- 表中没有的词：给出中译，并在块报告“新术语”一节登记（english → 建议中译 → 依据）。
- 拿不准的概念，先查本库 `kb_search`（工具已装），再查 nLab / Stacks Project；
  查不到就按字面译，并在报告中标“待核”。**禁止知乎/百度百科**。
- 固定不译：`operad`（首现“operad（运算元）”）、`Coisson`、`Ran`、`Tate`、
  `Harish-Chandra`、`BRST`、`BV`、`Kac-Moody`、`Virasoro`、`WZW`、`KZ`、
  `Dolbeault`、`de Rham`、`Chevalley`、`Cousin`、`Koszul`、`Verdier`、`Atiyah`、
  `Borel`、`Cartan`、`Weyl`、`Picard`、`Verma`、`Fock`、`Heisenberg`、`Clifford`、
  `Weyl`、`Sugawara`、`Knizhnik-Zamolodchikov`、`Wess-Zumino-Witten`、`Miura`、
  `Wakimoto`、`Baer`、`Yoneda`、`étale`、`pro`。

## 7. 文体

- 学术中文，直译优先；句子要读得通，但不许为了通顺丢限定条件。
- 不口语化，不加入原文没有的解释、例子、类比。
- 作者的不确定语气照译：`presumably`→大概，`essentially`→本质上，
  `roughly speaking`→粗略地说，`one can show`→可以证明。
- 常用对应：`we`→我们；`cf.`→参见；`resp.`→分别；`i.e.`→即；`e.g.`→例如；
  `if ... then ...`→若……则……；`the same as`→与……相同；
  `is said to be`→称为；`there exists`→存在；`unique`→唯一。
- 中文标点：，。；：？！“”‘’（）——……；数学公式与中文之间留半角空格（可读性）。
- 书名用《》，论文用“”。

## 8. 每页留痕

- 源文本每一页的开头，在译文对应位置写一行 `% [p.11]`（printed 页码）。
- 页数必须与源文件一致；漏页 = 不合格。
- 页眉（running head，如 `2.5. LIE*-ALGEBRAS AND ALGEBROIDS`）和页脚页码
  **不要翻译、不要抄进正文**；节标题只在 `\section` 出现一次。

## 9. 脚注与文献

- 脚注 `\footnote{...}` 放在对应句后；文本层把脚注排在页末，锚点看不清时放在该段末。
- 文献标签 `[Kac3]`、`[BD1]` 等原样保留；编号引用（“see 2.1.8”“by (2.1.8.1)”）
  原样保留数字，不改成 `\ref`。
- 原书页码引用（如 “p. 57”）保留。

## 10. 禁止事项

- 禁止 `\newcommand`、`\def`、`\renewcommand`、`\usepackage`、`\documentclass`。
- 禁止 `\label` / `\ref` / `\cite`。
- 禁止 Markdown 代码围栏、禁止输出“以下是译文”之类的话。
- 禁止省略号代替原文、禁止“（略）”、禁止“同上”。
- 禁止把公式改写成文字描述。
- 禁止改动别人的 chunk 和共享文件。

## 11. 自检清单（写完逐条打勾，写进块报告）

1. `grep -c '\\srcnum' <你的块>.tex` 等于任务书给的编号段落数（允许 ±0）。
2. `grep -c '^% \[p\.' <你的块>.tex` 等于任务书给的页数。
3. 通读一遍：没有整句英文残留（数学名词、人名、文献标签除外）。
4. 所有 `\begin{...}` 都有对应 `\end{...}`；`$` 成对；花括号平衡。
5. 没有 `\TODO`、`% DIAGRAM-MISSING` 以外的待办；若有，在报告中逐条列出。
6. 块报告已写，含：页范围、编号段落数、页标记数、新术语、存疑公式、跳过内容（应为“无”）。
