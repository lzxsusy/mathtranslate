# SY08-05 文风与排版规范（STYLE_GUIDE）

> 对象：所有参与 `sections/*.tex` 的译者。**动手前先读 `源码/sections/s02_sec1.tex`（范译）**，
> 照它的密度、句长、术语、环境用法写。

## 一、语言

1. **一句话讲一件事，长句拆开**：单句 ≤ 60 汉字；从句套从句的英文长句拆成 2–3 句。
   例：原文 "However, prior to that, one should ask what kind of categories we want to consider."
   → 「但在回答这个问题之前，先要定下：我们想考虑哪一类范畴。」
2. **去翻译腔**：禁「被……所……」「进行了……的讨论」「对于……而言」「众所周知的是」；
   用「由……给出」「考虑」「令」「若」「于是」「从而」。
3. **第一人称照译**：Gaitsgory 大量用 "we"「我们将看到」——照译，不要改成"本文"。
   原文的 "let us" 译「让我们」，"I" 译「我」。
4. **术语只许用 `work/glossary.tsv` 的 `zh` 列词形**。表里没有的，先加表再写正文，
   禁止同义词替换（「凝聚层」不许偶尔写成「相干层」「凝聚层片」）。
5. **英文与数字两侧半角空格**：`DG 概形`、`t-结构`、`$\IndCoh(S)$ 是 DG 范畴`、
   `Serre 对偶`、`2018 年`。中文标点全角（，。；：？！「」（）——……）。
6. **人名**：首现「David Ben-Zvi（本-兹维）」这种只在有通行中文名时用；一般保留原文。
   Gelfand、Verdier、Serre、Noether、Gorenstein、Krause、Lurie、Drinfeld 不译。
7. **不写"译者认为"**：解释放 `yizhu` 框；正文只译原文。

## 二、术语首现

- 首现用 `\term{中文}{English}`，如 `\term{归纳凝聚层}{ind-coherent sheaves}` → 归纳凝聚层（ind-coherent sheaves）。
- 同一术语全篇只标一次（**在本文件内**首次出现的那次）；跨文件由主译统一核查。
- 记号不译：`$\IndCoh(S)$`、`$\QCoh(S)$`、`$\Coh(S)$`、`$\DGSch$`、`$f^{\bang}$`、`$f^{\push}$`、
  `$(-)^{\vee}$`、`$X^{\op}$`。

## 三、编号与 LaTeX 环境（**照抄，不许自创**）

原文体例：**同一小节内，编号段落与定理/定义/引理共用一条序号**（1.1.1、1.1.2、1.1.3…）。
因此中译本**关闭自动编号**，一律显式传入原编号。

### 3.1 编号段落

```latex
\begin{gnum}{1.1.1}
考虑范畴 $\QCoh(S)$。它带自然的 t-结构，其心……
\end{gnum}
```

渲染为「**1.1.1.** 考虑范畴……」——编号与正文同段。

### 3.2 编号对象（陈述体用楷排）

```latex
\begin{definition}[1.1.2]
令 $\Coh(S)\subset\QCoh(S)$ 为由有界上同调幅度、凝聚上同调的对象构成的全子范畴。
\end{definition}

\begin{lemma}[1.1.6]
设 $S$ 是正则经典概形，则 $\Psi_S$ 是等价。
\end{lemma}
```

可用环境：`definition` 定义、`theorem` 定理、`lemma` 引理、`proposition` 命题、
`corollary` 推论、`remark` 注、`example` 例、`construction` 构造、`conjecture` 猜想、
`notation` 记号、`claim` 断言、`question` 问题、`exercise` 练习。
**可选项里只放原编号**（`[1.1.2]`），不要放标题。

### 3.3 证明

```latex
\begin{proof}
由 [BFN] 命题 3.19，……
\end{proof}
```

原文明示"证明结束"的 `□` 由 `proof` 环境自动给出，**不要手打 □**。

### 3.4 公式

- 行内：`$f^{\bang}\colon \IndCoh(Y)\to \IndCoh(X)$`。
- 独立且原文有编号：
  ```latex
  \begin{equation*}\tag{1.1}
  \Maps_{\IndCoh(S)}(\cF,\cF')\iso \Maps_{\QCoh(S)}(\Psi_S(\cF),\Psi_S(\cF'))
  \end{equation*}
  ```
  `\tag{}` 里的编号**逐字照抄**（含 `(0.1)`、`(9.3)` 这种）。
- 独立但无编号：`\[ … \]`。
- 多行对齐：`align*`；需要编号的用 `\tag`。
- 交换图一律 `tikz-cd`：
  ```latex
  \[\begin{tikzcd}
  X' \arrow[r,"f'"] \arrow[d,"g_X"'] & Y' \arrow[d,"g_Y"] \\
  X \arrow[r,"f"'] & Y
  \end{tikzcd}\]
  ```
  文本层里的交换图**必塌成乱码**，必须回 `pages/pNNN.png` 目视重建。

### 3.5 脚注

`\footnote{…}` 照译；原文脚注里的文献引用保持原样。

## 四、四类译者方框

| 环境 | 用途 | 数量上限 |
|---|---|---|
| `yizhu` | 译注：术语由来、与 [GR] 的差别、为什么这条假设不能去、常见误读 | 每个文件 ≤ 8 条 |
| `conceptbox{标题}` | 概念卡片：把散在正文的定义/性质收成一块，供资料卡复用 | 每个文件 ≤ 2 个 |
| `keytakeaways` | 本节重点（`itemize` 环境体，3–6 条） | 每个 `\subsection` 至多 1 个 |
| `kanwu` | 校勘：原文疑误 | 有则写，无则不写 |

```latex
\begin{yizhu}[为什么用「凝聚」]
「凝聚」是 coherent 在中文数学文献中的通行译法（Stacks Tag 01BX；香蕉空间同）。
本库旧译「相干」见于 SY07-05 等日译本，本项目统一改用「凝聚」。
[来源：B 级 Stacks Project Tag 01BX；I 级 本库 SY02-50 术语表；访问 2026-12-01]
\end{yizhu}
```

**每条 `yizhu` 的最后一句必须是 `[来源：…]`**，格式：`[来源：A 级 <文献> <定位>；访问 yyyy-mm-dd]`
或 `[译者按（无外部依据）：…]`。

## 五、编译

```powershell
cd 源码
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
```

- 引擎 XeLaTeX + ctex（fandol 字体），A4 11pt，页边距 2.5cm。
- 单文件自检：`xelatex main.tex` 出错时先看 `main.log` 里 `! ` 开头那一行，
  常见错：环境没闭合、`&` 用错（表格/对齐宏外不能用）、`_`/`^` 没进数学模式、中文里直接写 `%`。
- 不要改 `preamble.tex`、`main.tex`；需要新宏时告诉主译。

## 六、文件头模板

```latex
% ===== 底本 p22–p29（§3.1–3.3）=====
\section{基本函子性}
% p22
...
% p23
...
```
