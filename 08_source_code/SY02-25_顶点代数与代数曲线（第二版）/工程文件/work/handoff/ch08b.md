# ch08b 交接单

**状态**：已完成（待合册）。`tools/check_chunk.py ch08b` 通过：error 0 / undefined 0 / missing char 0 / Overfull 0，Underfull 0；`_build/ch08b/check_ch08b.log` 的 `Output written` 为 4 pages（checker 因长路径折行显示「页数 ?」）。

**范围**：原书第 8 章 §8.4–§8.6，pp.146–150（PDF p-158–p-162）；p.150 为空白页。**不含 `\chapter`**，首句接 ch08a 末行的半句「The reader can check」；第 8 章到此结束，下一块 ch09a 从原书 p.151 起。

**交付物**：`源码/chunks/ch08b.tex`（172 行、汉字 1 879）、`工程文件/block-reports/ch08b-report.md`、`ch08b-formula-fixes.tsv`（2 条笔误）、`工程文件/work/glossary.tsv` 末尾追加 8 条（ch08a 等原有行未动）。

**块边界**：起＝补完句「读者可以验证：……$\mathcal{P}_{2,-1}$，只要 $\lambda\ne0$ 且 $c=1-12\lambda^2\ne0$。」（p.146）；止＝§8.6 文献注记末句「……遵循 A. Beilinson 与 V. Schechtman 的工作 [BS]（另见 [BMS, BiRa, BZB]）。」本章无续块。

**本块新增 label（勿重复定义）**：`sec:8.4`、`sec:8.5`、`sec:8.6`、`eq:8.4.1`–`eq:8.4.3`、`eq:8.5.1`–`eq:8.5.4`。块内引用一律用原书编号字面（「引理 8.4.2」「公式 (2.5.7)」「定义 7.1.5」「§A.3.2」），不用 `\ref`/`\eqref`，故 undefined 0；若合册要求全卷改用 `\ref`，本节断言按 `thm:8.4.2`、`thm:8.5.1`、`rem:8.5.2` 补 label 即可。

**合册注意**：①原书笔误 2 处（p.149 第一式分母 (w−z)、第二式分子 $J^a(z)$）已照排 + `\zhnote`【原文如此】，勿在校对时「改对」；②花体 `\mathcal{V}_k(\fg)` 与斜体 `V_k(\fg)` 的区别是原书刻意的（丛 vs 顶点代数），勿统一；③κ（κ-联络的常数因子）与 k（水平）原书并用，未统一；④本机 check 构建不嵌入 Fandol，PDF 预览中文空白，属环境问题（ch07 等相同），别据此判断缺字。
