# SY02-67 翻译施工规范（STYLE GUIDE）

> 适用：Frenkel–Gaiotto, *Quantum Langlands dualities of boundary conditions,
> $D$-modules, and conformal blocks*, arXiv:1805.00203v2。
> 本文件与 `BRIEF.md`、`work/glossary.tsv` 一起，是每一次翻译/校对都必须遵守的规范。

## 一、总原则

1. **逐句照译，不增不删**。不合并段落，不省略重复的铺垫句，不补原文没有的
   数学内容，不改写证明思路。原文有笔误或前后不一致，**照译 + 译注**，不静默修正。
2. **数学不变**。公式、符号、宏、环境名、`\label`、`\eqref`、`\ref`、`\cite`、
   公式编号一律原样保留；只翻译公式外面的英文和 `\text{...}` 里的英文短语
   （专名、缩写除外）。
3. **术语以 `work/glossary.tsv` 为准**，同一英文词只用一个中文对应。
   表中没有的术语，若中文界有稳定译法就用通行译法并在本块首次出现时括注英文；
   没有稳定译法的保留英文（如 oper、gerbe）。拿不准的记入
   `work/term_requests/<chunk>.tsv`，不要自造。
4. **人名、定理名、期刊名、缩写保留拉丁字母**：Frenkel、Gaiotto、Kapustin、
   Witten、Beilinson、Drinfeld、Langlands、Hecke、Hitchin、Segal–Sugawara、
   WZW、BRST、qGL、AGT。
5. **不写译者个人评价**。译注只做三类事：交代术语、疏通易误解的句子、
   指出原文明显笔误。

## 二、文件形态

- 每个 chunk 一个文件：`源码/chunks/chNN.tex`，只含**正文**。
  **不要**写 `\documentclass`、`\begin{document}`、`\end{document}`、`\input`、
  `\bibliography`、`\tableofcontents`。
- 不使用 preamble 里没有定义的宏。可用的宏见 `源码/preamble.tex`
  （`\Bun \LG \ka \mc \on \la \g \h \n \ol \bb \sw \ghat \R \C \Z \Q \cM \cN \cY
  \OO \Loc \Hom \Gr \sto \wt \wh \ol \mb \ds \al \gt \pa \neg \lg \hlg \lka
  \LP \LQ \lkt \hsl \su \gb \bo \tb \Utg \Psib \Psibs \Pel \Yim \ffbox \qbin
  \demo \SYM \Vir \sVir \lsVir \td \tsu \tso \DS \Ff \KL \RR \ZZ \CC \NN \QQ` 等）。
- 定理环境：`theorem lemma thm cor prop lem conj defi example rem`，`example`
  用于「例」，`rem` 用于「注」；不要新建环境。
- 译注：`\begin{yizhu} ... \end{yizhu}`，自动编号，橙色方框；密度不超过
  **3 条/千字**，能不用就不用。
- 唯一一处 `\xymatrix`（原文第 3300 行，ch14）已给出 `tikzcd` 改写版本，
  **照抄改好的版本**，不要恢复 `xy`。
- 输出 UTF-8、LF 换行、不要 BOM。

## 三、语言与排版

1. 一句一个逻辑重心；长句拆成 60–70 字以内的中文短句，但不得改变数学含义。
2. 中文标点全角：，。；：！？、「」（）；数学模式内仍是半角。
3. 汉字与英文/数字之间留一个半角空格：`4 维规范场论`、`$G$-丛`、
   `Langlands 纲领`、`Hecke 特征层`。
4. 中文引号统一用「」，不用 “ ”；英文原文引用（书名、论文名）保留英文斜体。
5. 破折号用「——」；范围用「–」或「--」按原文。
6. 公式独立成行时，`\begin{equation}` 等环境原样保留，标点放在公式环境之后
   或之内按原文处理；不要把句号塞进 `$$...$$`。
7. 列表 `\begin{enumerate}` 的 `(i) (ii)` 编号保留（由 preamble 设定），
   列表项译为完整中文句子。
8. 图注 `\caption{...}` 译成中文，`\label` 不动；表格 `\begin{tabular}` 的
   表头译成中文，列格式不动。

## 四、术语与括注

- 每块（约等于一节）内，术语**首次**出现写「中文（English）」，其后只用中文；
  已是拉丁字母的术语（oper、gerbe、qGL）不加括注。
- 已在标题、图注里出现过的术语，正文首次出现仍需括注一次。
- 同一术语在不同 chunk 各自括注一次是允许的（合并成书后再统一）。

## 五、验收标准

- `xelatex` 编译三遍：**0 error**、**0 Overfull \hbox**（超过 5pt 视为不合格）、
  **0 Underfull \hbox**（vbox 警告可忽略）、**0 Missing character**。
- 与 `原文/Frenkel-Gaiotto-arXiv-v2.tex` 对应块逐段对照：无漏译段落、
  无整句删除、无自撰数学断言。
- 所有 `\ref`/`\eqref` 指向的标签在全书范围内存在（交叉引用错误为 0）。
- 术语与 `glossary.tsv` 一致；抽查 5 处术语，命中率 100%。
