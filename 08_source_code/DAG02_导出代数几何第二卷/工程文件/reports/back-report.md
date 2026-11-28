# back 报告

- 单元：V1-BACK（书末资料：参考文献 / 记号索引 / 索引）
- 范围：原书 pp. 523–531（PDF 560–568），不含 ch12（正文止于 p559）
- 文件：src/vol1/backmatter.tex（唯一正文产物）
- 条目数：参考文献 **44** 条；记号索引 **326** 条；术语索引 **217** 条
- 页数：原书 9 页；编译成品 **11 页**（参考文献 1–3，记号索引 5–7，索引 9–11；p4、p8 为 book 类 `openright` 在 `\chapter*` 前插入的空白页）
- 编译：`xelatex`（ctexbook + src/vol1/preamble），两遍，**0 error，0 Overfull \hbox**，11 页（另有 1 处 Underfull hbox，badness 3919，来自 [Ga4] 长 URL 折行，不影响版面）
- 目检：p1–p3（参考文献，含脚注）、p5 / p6 / p7（记号索引两栏）、p9 / p11（索引两栏），150–200 dpi 渲染确认无溢栏
- errata：**6** 条（见 errata-back.tsv），正文对应条目已加 `\footnote{译者注：…}`
- 术语新词：无（书末资料不引入新术语）
- partial / 未完成：无

## 结构

1. `\chapter*{参考文献}` + `\addcontentsline`，首行小字「以下条目保留英文原样；条目后的页码为原书页码。」
   - 每条 `\item[{[AG]}] …`，`list` 参数按派工要求（`\leftmargin 3.2em`、`\itemindent -3.2em`、`\itemsep 2pt`）；
   - 另加 `\setlength{\emergencystretch}{3em}`，并把条目内 URL 的斜杠后插入 `\allowbreak{}`，消除 2 处 Overfull（不改变可见文本）。
2. `\chapter*{记号索引}` + `\addcontentsline`，`multicols{2}`，每条「记号, 页码」。
3. `\chapter*{索引}` + `\addcontentsline`，同样两栏，英文词条 + 原书页码。
4. 未写 `\printindex`（由 main.tex 统一调用）；全文无 `\index{}`、`\label`、`\ref`、`\usepackage`。

## 做法与可靠度

- **参考文献**：PDF 文字层逐页抽取，`join_lines()` 处理行末连字符与跨行（`Bez`/`Bezr`/`Lu3` 三条原文按单词断行，已并回），NFC 合成 `Catégories`/`Birkhäuser`/`Galois`，连字 ﬁ/ﬀ/ﬃ/ﬂ 展开，`&%#_` 转义。条目英文逐字保留，未补 URL、未改正拼写。
- **术语索引**：p566–568 文字层干净，折行合并后 217 条，按原书顺序（原书即字母序）；`∞`、`k′`、`ˇC` 等转 `$\infty$`、`$k'$`、`\v{C}`。
- **记号索引**：文字层把上下标压平（如 `1-Cat^{St,cocmpl}_{cont}` 被拆成三行），**不能直接用**；改以 PyMuPDF 的 span 级数据（font/size/origin/bbox）重建：按 x<315 分左右栏 → 基字号（≥7.5pt）聚成印刷行 → 把 6pt/5pt 的 script span 按「最近行 + 行内最近父 span，且父字号更大」挂成 `^{}`/`_{}` → 逐行剥页码。行首上标（`^{cl}PreStk`、`^{\le n}PreStk`、`^{conv}PreStk` 等）单独处理为前置上标。
- 字符映射：CMBX→`\mathbf`（希腊字母改用 `\bm`，因本 preamble 未设数学字体，`\mathbf{\Delta}` 会丢字）、MSBM→`\mathbb`、EUFM→`\mathfrak`、CMSS→`\mathsf`、CMMI/MnSymbol→数学命令；Unicode 数学符号全部转为 LaTeX 命令（preamble 未加载 unicode-math）。

## 已知局限（不构成缺口，但需 lead 知悉）

- 记号索引 326 条由程序重建 + 抽页目检，**未逐条人工比对原书**；三层以上嵌套（如 `Mon^{op}+Mod`）偶有压平，个别上下标层级可能与原书略有出入。已人工修正 5 处明显错误（`[n]` 系列、`\mathbf{\Delta}` 丢字、`DGCat` 多挂 `_{op+}`、两处组合波浪号）。
- 术语索引保留原书顺序与页码，未做中文对照（派工要求英文词条原样）。
- `[To]`、`[TV1]`、`[TV2]` 三条原文只有标题、无出版信息，照原样保留，未视为错误。
