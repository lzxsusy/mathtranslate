# ch18a 交接单

## 状态

已交付。`源码/chunks/ch18a.tex` 编译通过：error 0 / undefined 0 / missing char 0 / Overfull 0，共 6 页。

## 范围与块边界

- 底本：pp. 311–318（PDF p-323 – p-330），第 18 章开头。
- 已译：章题、导言两段、§18.1（18.1.1 – 18.1.16 全部）、§18.2、§18.3 开头两段。
- 首：第 18 章章首 → 本块写 `\chapter{顶点代数与模空间 II}` + `\label{ch:18}`。
- 尾：p.318 末句 “...by computing the spaces of conformal blocks in the case” → 正文停在半句「……来求 $\Gamma_k$ 的维数：」，末行注释注明续见 ch18b。
- **不含 §18.4**：§18.4 从 p.319 起，属 ch18b；因此 `\label{sec:18.4}` 与 `\label{thm:18.4.4}` 本块都不写，由 ch18b 提供。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch18a.tex` | 译文（442 行） |
| `工程文件/block-reports/ch18a-report.md` | 交付报告（结构对照、公式清单、译注、术语、笔误、排版、未决事项） |
| `工程文件/block-reports/ch18a-formula-fixes.tsv` | 公式勘误 6 条（6 列：原书页 / PDF页 / 位置 / 原文照排 / 问题 / 处理） |
| `工程文件/work/glossary.tsv` | 末尾追加 8 条新术语（已查重） |

## 自检

在 `源码` 目录：

```
python tools/check_chunk.py ch18a
```

结果：`error 0 | undefined 0 | missing char 0 | Overfull 0`，`_build/ch18a/check_ch18a.log` 记 `Output written ... (6 pages)`。
6 页 PDF 已逐页目视核查（章题、段号、`\statement`、编号式 (18.1.1)、脚注、三段对照 tabular、§18.2/§18.3 标题均正常）。

## 合册注意（记号铁律）

- 模空间：哥特体 `\mathfrak M_G(X)`、`\widetilde{\mathfrak M}_G(X)`、`\mathfrak M_{g,1}`、`\mathfrak M_{G,g,1}`、`\widetilde{\mathfrak M}_{G,g,n}`、`\mathfrak M_\Phi`、`\widehat{\mathfrak M}_\Phi`；丛：花体 `\mathcal P`（万有丛用哥特体 `\mathfrak P`）。
- 曲线/圆盘：`$D_x$`、`$D_x^\times$`、`$\OO_x$`、`$\KK_x$`、`$\fg(\KK_x)$`、`$G(\OO_x)$`。
- 下标 `out` 一律正体：`$G(\KK_x)^{\mathcal P}_{\mathrm{out}}$`、`$G(\KK_x)_{\mathrm{out}}$`、`$\fg^{\mathcal P}_{\mathrm{out}}$`、`$\mathcal U(\mathcal V_x)_{\mathrm{out}}$`、`$A^G_{\mathrm{out}}$`。
- `$Aut_x$` 用斜体（页面图如此，ch06a/ch06b 同）；ch17b 用花体 `\mathcal Aut_X`，合册时以多数块为准统一。
- 共形块空间 `$C^{\mathcal P}(X,x,V)$`（正体 C），余不变量空间 `$H^{\mathcal P}(X,x,V)$`（与 ch09 一致）。
- `$\mathcal W$-代数`（页面图为花体 W）；ch15a 作 `W-代数`，合册时需统一。
- 正文引用写死数字（「定理 17.3.2」「(7.2.3)」「§9.5.3」），与 ch09/ch16b/ch17a/ch17b/ch18b 一致。

## 新增术语（8 条）

TDO（扭微分算子）/ theta 线丛 / 伴随丛 / 粘贴构造 / Picard 群 / Jacobi 簇 / Harish-Chandra 对 / 包络顶点代数（首现 ch16a）。详见 glossary 末 8 行。

## 遗留与建议

1. **`thm:18.4.4` 的编号会错**：`ch18b.tex:107` 用裸 `\label{thm:18.4.4}` 而非 `\stmtlabel{18.4.4}{thm:18.4.4}`，`ch15b.tex:604` 的 `\ref{thm:18.4.4}` 会得到 “18.4”。建议让 ch18b 改成 `\statement{定理}{18.4.4}{}\stmtlabel{18.4.4}{thm:18.4.4}`。
2. 契约里「不写章标题」是 b 块样板文字，本块是章首块，已按 STYLE_GUIDE §4 写 `\chapter`。
3. 原文笔误 6 条见 tsv，其中 4 条已在正文加注（脚注①–③ + 行内【原文如此】），2 条仅登记（p.313 漏波浪号、p.316 `$\OO_X^\times$`）。
4. 全块无 `\term`、无 `\srcpage`、无 figure；唯一编号式 (18.1.1) 已 `\tag`。
