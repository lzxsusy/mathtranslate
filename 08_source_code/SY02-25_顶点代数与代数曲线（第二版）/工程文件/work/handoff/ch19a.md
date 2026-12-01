# ch19a 交接

## 状态

已交稿。`tools/check_chunk.py ch19a` 通过：**error 0、undefined 0、missing char 0、Overfull 0、Underfull 0，12 页**。逐页目视 12 页（PyMuPDF 110 dpi 渲染）无溢出、无缺字、无孤行。

## 范围与块边界

- 原书 pp.329–341（PDF p.341–353），第 19 章章首 + §19.1、§19.2、§19.3。
- **起点**：`源码/chunks/ch19a.tex:7` `\chapter{手征代数}`、`:8` `\label{ch:19}`；章引（全书路线图）在 `:10–34`。本块是章首块，无前块承接。
- **终点**：原书 p.341 末句在 "For the corresponding chiral algebra we" 处截断，译稿收于「对于相应的手征代数，我们」（`ch19a.tex:805`），`:806` 为 `%` 注释说明截断。**ch19b 应从谓语续起，合册时不要给这一句补句号。**
- 原书 p.342（PDF p.354）起为 §19.4「Lie* 代数」，不属本块。

## 交付物

| 文件 | 说明 |
| --- | --- |
| `源码/chunks/ch19a.tex` | 806 行；29 个原书编号项；10 条带号公式 |
| `工程文件/block-reports/ch19a-report.md` | 结构对照、公式核对清单、译注清单、笔误、排版、未决事项 |
| `工程文件/block-reports/ch19a-formula-fixes.tsv` | 3 行（表头 + 3 条） |
| `工程文件/work/glossary.tsv` | 末尾追加 8 条，未改动既有行 |

## 自检结果

- 编号项 29 个，与原书 19.1.1–19.1.7、19.2.1–19.2.13、19.3.1–19.3.9 一一对应。
- 带号公式 10 条：`eq:19.1.1`–`eq:19.1.6`、`eq:19.2.1`–`eq:19.2.3`、`eq:19.3.1`，全部 `\tag` 原编号，均已对页面图逐字核过。
- 节标签：`sec:19.1`、`sec:19.2`、`sec:19.3`。
- 译注 3 条（脚注型，密度远低于上限）：p.330 三函子分界、p.337 为何用 $\mathcal{V}^r$、p.341 万有手征代数函子性；另 2 处行内【原文如此】，均已登记 tsv。
- 交换图 2 处，用 tikzcd 重画（19.2.11、19.3.2），未用截图。

## 合册注意

1. **花体与斜体不可统一**：$\mathcal{Y}(\cdot,z)$、$\mathcal{Y}_x$、$\mathcal{Y}^2$、$\widehat{\mathcal{Y}}$ 是花体（几何运算）；$Y(A,z)$ 是斜体（顶点算子）。同理 $\mathcal{V}$（丛）与 $V$（顶点代数），$\mathcal{M},\mathcal{N},\mathcal{A}$（层）与 $M$（$R$-模）。
2. **上标记号**：$\mathcal{V}^r=\mathcal{V}\otimes\Omega$；$D_x^2=\Spec\C[[z,w]]$；$\widehat\Delta$、$\widehat\pi_i$ 用 `\widehat`（原书为宽帽）。
3. **「前推」与「直接像」并存**：ch14 用「直接像」译 direct image；本块按 push-forward 字面作「前推」（$\Delta_*,\Delta_+,\Delta_!$），首现处 `\term{push-forward}{前推}`。若要统一，须同时改 ch14。
4. **「上闭链」**：cocycle 沿用 glossary 既有译法（19.3.9 作「上闭链条件」），未用「余循环」。
5. **`\para` 空标题缺陷**：19.1.6 原书无小标题，`\para{19.1.6}{}` 会排出「19.1.6. .」，本块改用 `\statement{}{19.1.6}{}` 规避；preamble 未改，建议合册时统一修 `\para`。
6. 19.3.2 单位公理的交换图用 `samepage` + `\nopagebreak[4]` 固定在条目内；若合册时图又漂移，先查这两处。
7. 本块未改 preamble.tex、main.tex、其他块；未执行 git；未把底本 PDF/页面图复制入仓。

## 新增术语（8 条，已入 glossary）

external tensor product 外张量积；skyscraper sheaf 摩天楼层；Cousin complex Cousin 复形；Lie* algebra Lie* 代数；chiral multiplication 手征乘法；universal chiral algebra 万有手征代数；partial diagonal 部分对角线；chiral Jacobi identity 手征 Jacobi 恒等式。

## 遗留与建议

1. **§19.4 归属待确认**：任务书写「§19.1–§19.4 全部译出」，但 §19.4 起于原书 p.342（本块页面范围之外），契约 `work/contracts/ch19a.md` 只要求 §19.1–§19.3。本块按页面范围收在 §19.3.9，§19.1.7 与 §19.3 中「将在 §19.4 引入」的预告原样保留。若 §19.4 无人认领，需要另开块。
2. 19.3.9 末句之后的论证（「对于相应的手征代数，我们将……」）属 ch19b，本块未补写。
3. 建议合册后跑一次全书的 `\mathcal{Y}` 与 `Y` 一致性检查；这是本章最容易在跨块时被抹平的记号差别。
