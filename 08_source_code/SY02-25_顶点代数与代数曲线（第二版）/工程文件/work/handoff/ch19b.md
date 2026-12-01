# ch19b 交接

## 状态

已交稿。`tools/check_chunk.py ch19b` 通过：**error 0、undefined 0、missing char 0、Overfull 0、Underfull 0，8 页**。逐页目视 8 页（poppler `pdftoppm` 130 dpi 渲染）无溢出、无缺字、无孤行。

## 范围与块边界

- 原书 pp.342–350（PDF p.354–362），**实际覆盖 §19.4–§19.7**（契约页范围以 pp.342–350 为准；§19.4 经 lead 确认由本块补入）。
- **起点**：`源码/chunks/ch19b.tex:8` 起首「有 $\mathfrak z(\widehat\fg)^r_X=\Fun_X\otimes\Omega_X$」，直接承接 ch19a 末行「对于相应的手征代数，我们」（`ch19a.tex:805`），合成一句。**合册时不要在 `ch19a.tex:805` 与 `ch19b.tex:8` 之间补句号、空行或重写引导语。**
- 本块无 `\chapter`；节为 §19.4（`:31`）、§19.5（`:269`）、§19.6（`:345`）、§19.7（`:586`）。
- **终点**：`:597`，§19.7 末句「Virasoro 代数与 Kac–Moody 代数的层在 [BMS, BS, Wi] 中被考虑。」第 20 章由后续块另起。

## 交付物

| 文件 | 说明 |
| --- | --- |
| `源码/chunks/ch19b.tex` | 597 行；25 个原书编号项；8 条带号公式 |
| `工程文件/block-reports/ch19b-report.md` | 结构对照、公式核对清单、译注清单、笔误、排版、未决事项 |
| `工程文件/block-reports/ch19b-formula-fixes.tsv` | 3 行（表头 + 3 条） |
| `工程文件/work/glossary.tsv` | 末尾追加 5 条，未改动既有行 |

## 自检结果

- 编号项 25 个，与原书 19.4.1–19.4.16、19.5.1–19.5.4、19.6.1–19.6.5 一一对应（19.4.10、19.5.3 是原书编号的「证明」，用 `\statement{证明}{…}`）。
- 带号公式 8 条：`eq:19.4.1`、`eq:19.4.2`、`eq:19.6.1`–`eq:19.6.6`，全部 `\tag` 原编号，均已对页面图逐字核过。
- 节标签：`sec:19.4`、`sec:19.5`、`sec:19.6`、`sec:19.7`；断言标签 13 个（`thm:19.4.1`、`def:19.4.3`、`lem:19.4.4`、`thm:19.4.6`、`def:19.4.8`、`thm:19.4.9`、`prop:19.4.12`、`cor:19.4.14`、`lem:19.4.16`、`def:19.5.1`、`prop:19.5.2`、`prop:19.6.2`、`prop:19.6.4`）。
- 译注 4 条（脚注型，每 2 页 1 条）：p.342 万有性、p.343 de Rham 函子的枢纽作用、p.346【原文如此】$f(z,y,z)$、p.348 Virasoro 扩张不分裂。
- 交换图 1 处，用 tikzcd 重画（19.5.1 的 unit 方块图），未用截图。

## 合册注意

1. **首句承接**（最要紧）：见上「范围与块边界」，ch19b 不以句号开头。
2. **花体与正体不可统一**：$\mathcal{Y}_{x,-}$、$\mathcal{Y}^2_-$、$\mathcal{Y}^\vee_{x,-}$、$\mathcal{Y}^\vee_x$ 是花体（几何运算）；$Y(A,z)$、$Y_M(A,z)$ 是正体/斜体（顶点算子）。$\mathcal{V}$（丛）与 $V$（顶点代数）、$\mathcal{L}$（丛）与 $L$（共形代数）、$\mathcal{A}$（层）与 $A$（顶点代数向量）同理。
3. **Virasoro 两种字形**：Lie 代数用 `\Vir`（$\Vir,\Vir_x,\Vir^*_1$）；丛/层用 $\mathcal{V}ir$（$\mathcal{V}ir_c,\mathcal{V}ir_{c,\le1},\mathcal{V}ir^r_{c,\le1}$）。原书 p.348 起两种字形混排，本块按「代数正体、丛花体」区分。
4. **宽帽**：$\widehat\fg$、$\widehat\Delta$、$\widehat\pi_2$、$\widehat{\mathfrak M}_{g,1}$、$\widehat{\mathfrak M}'_{g,1}$ 一律 `\widehat`。ch17b 同一模空间用 `\widetilde{\mathfrak M}_{g,1}`，若合册要统一字形，须同时改 ch17b（本块按页面图排宽帽）。
5. **圆圈记号**：19.5.4 的 $\mathring C,\mathring X,\mathring\nu$ 用 `\mathring{}`（原书为字母上方小圆圈）。
6. **独立编译的节号**：因本块无 `\chapter`，`check_chunk.py` 生成的 PDF 显示 18.4–18.7；合册后为 19.4–19.7。这是 check_chunk 的固有行为，未加 `\setcounter` 补丁，不要当成错误。
7. **本机渲染坑（下一位译手/校对必看）**：本机 pdfium（`convert_file`、DSH 图片预览）与 Ghostscript 渲染本工程任何 PDF（含 `源码/main.pdf`、ch19a）时，中日韩字形全部空白，但**文字层有字、`missing char` 计数为 0**；用 poppler 的 `pdftoppm.exe` 渲染则完全正常：
   `pdftoppm.exe -f N -l M -r 130 -png <pdf> <前缀>`
   不要因为 pdfium 预览空白就以为缺字。
8. 本块未改 preamble.tex、main.tex、其他块；未执行 git；未把底本 PDF/页面图复制入仓库。
