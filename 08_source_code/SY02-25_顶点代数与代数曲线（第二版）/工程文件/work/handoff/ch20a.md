# ch20a 交接单

**状态**：完成（待合册复核）
**范围**：第 20 章 §20.1–§20.3，原书 pp.351–362（底本 PDF p-363–p-374）
**块边界**：起于章首 p.351（`\chapter{因子化}`）、止于 p.362 §20.3.8 中段被块边界截断的
"more precisely, the restriction of the"。本块**写 `\chapter` 与 `\label{ch:20}`**；
**不含 §20.4**（任务书写的「§20.1–§20.4」应理解为 ch20a＋ch20b 合计）。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch20a.tex` | §20.1–§20.3，651 行、汉字 7 772 个；1 条 `\tag` 编号公式（(20.2.1)）、21 条无编号显示式、14 个 `\para`、1 个无标题编号段（20.1.2）、5 个 `\statement`、5 条 `\zhnote`、5 个 `\stmtlabel`；无 `\ref`（跨块引用全写文字编号，仅 (20.2.1) 用 `\eqref`） |
| `工程文件/block-reports/ch20a-report.md` | 范围说明、结构对照（25 行）、公式核对清单（(20.2.1)＋12 页关键式）、译注清单、新增术语、笔误与疑点、排版说明、未决事项 |
| `工程文件/block-reports/ch20a-formula-fixes.tsv` | 3 条备查项（均为记号混用/标点，无影响数学内容的笔误；正文未加【原文如此】） |
| `工程文件/work/handoff/ch20a.md` | 本文件 |
| `工程文件/work/glossary.tsv` | **未改动**（本块写作范围限四文件）；待追加 3 条，见下 |

## 自检结果

```
tools/check_chunk.py ch20a
error 0 | undefined 0 | missing char 0 | Overfull 0
check_ch20a.pdf: 10 pages（Underfull 0）
```

- 页数取自 `_build/ch20a/check_ch20a.log` 的 `Output written ... (10 pages)`；脚本自身页数
  正则被折行长路径破坏，显示「页数 ?」，与 ch15b/ch16b 同，不是错误。
- **渲染坑**（已复现并绕过）：本机 poppler 缺 Adobe-GB1 语言包，`pdftoppm`/`pdftotext` 及
  `convert_file` 会把中文整页丢字（日志**不报** missing char，极易误判为编译故障）。
  看版面用 `mutool draw -q -r 140 -F png` 或 PyMuPDF（`fitz`）。本块已用 PyMuPDF 逐页目视
  10 页：中文与数学均正常，无溢出、无缺字，itemize/display 位置正常，5 条脚注各落本页页底。
- 主工程 `main.pdf` 用同一字体链（`ctexbook` + `fontset=fandol`），转换出来同样「中文空白」，
  可作旁证：问题在转换器，不在块。

## 新增术语（3 条，待追加至 `glossary.tsv` 末尾）

Ran space｜Ran 空间（A，§20.1.5 p.353）／ chiral homology｜手征同调（A，§20.2.6 p.357）／
adèles｜阿代尔（A，§20.3.4 p.360）。

另建议补登 `factorization space 因子化空间`（导论、§20.3 反复出现，本块未重复 `\term`）。
`affine Grassmannian`、`Grassmannian`、`formal disc`、`punctured disc`、`transition function`、
`lattice vertex algebra`、`Heisenberg vertex algebra`、`conformal block` 均已在库，未重复登记。

## 合册注意（记号铁律，不可全局替换）

1. **花体 vs 斜体**：层/顶点代数丛用花体 $\mathcal V$，顶点代数本体用斜体 $V$；手征代数
   用花体 $\mathcal A$，元素用斜体 $A$。$x,y$ 为点，$\{x_i\}$ 为点集。
2. **$\mathcal Y^2$ vs $Y$**：花体 $\mathcal Y^2$ 是因子化粘合给出的运算（§20.2、定理 19.2.1），
   斜体 $Y$ 是顶点算子；定理 19.2.1 的坐标式
   $\mathcal Y^2(f(z,w)A\boxtimes B)=f(z,w)Y(A,z-w)\cdot B\bmod\mathcal V[[z,w]]$ 二者同现，
   不可统一。
3. **$\mathcal Gr$** 是「花体 G ＋ 斜体 r」（照原书），不是统一的 `\mathcal{G}r`；$\mathcal G_X$
   是因子化空间，$\mathcal G_{X,I}$ 是其分量，$\mathcal G_{\mathrm{out}}$ 是右作用群。
4. **$\mathcal K=\C((z))$、$\OO=\C[[z]]$**：本块用 `\mathcal K` 与 `\OO`（与 preamble 的
   `\KK`/`\OO` 同形，preamble 宏为 `\KK=\C((t))`、`\OO=\C[[t]]`），未改 preamble；
   点处版本一律显式写 $\mathcal K_x$、$\OO_x$。
5. **$\mathbb A_F$、$\OO_F$** 是阿代尔记号（$F=\C(X)$），不要与 $\mathcal A_F$ 混；$\Pic(X)$
   用 preamble 的 `\Pic`。
6. **`\bigboxtimes` 不存在**：多因子 $\boxtimes$ 一律 `\underset{i\in I}{\boxtimes}`（定义 20.1.3、
   定义 20.3.6 各一处），未新增 `\newcommand`。
7. **块末**：本块末行是 `% 块末：句子未完，ch20b 从此处接续（原书 p.362）。`，正文收于
   「……更确切地说，」。ch20b 首句应接「the restriction of the …」，译作「……（的）限制」；
   合册不要给本块末句补标点、不要删除末行注释。
8. **跨块引用**全为文字编号（第 18/19 章、§19.3.4、§19.3.9、§20.4.2、§20.4.4、§20.5.3、§20.5.6、
   定理 4.5.1、定理 18.1.6、定理 19.2.1、注 19.4.15、§A.1.2、§A.2、(10.3.10)、§6.2.3），
   **不要**改成 `\ref`；合册若要统一，需另起一轮全库替换。
9. `\statement` 后紧接 `\stmtlabel`（ch14 范式，无空格）；本块五处定义/定理正文以「设」「曲线」
   「固定」「$X$」「\emph」起首，均已用 `~` 或空格避免与编号粘连。

## 待合册确认

1. §20.4 不在本块；请按 §20.1–§20.3 核验 ch20a，按 §20.4 起核验 ch20b。
2. `def:20.1.3`、`thm:20.2.5`、`thm:20.3.1`、`def:20.3.6`、`prop:20.3.7` 五个标签暂无外部引用者；
   后续块若引，按编号取用。
3. 原文 3 条备查项（$\omega_{X^2}$ 与 $\Omega_X$ 混用、$\mathcal Gr_{X,x}$ 记号不对称、
   "φ − trivialization" 的破折号）均在合册版式下复查观感，正文已按上文处理，无需改动。
4. 术语 3 条待追加 glossary（本块未写该文件）。
