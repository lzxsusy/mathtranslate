# appendix 交接单

**状态**：已完成（待合册）。`tools/check_chunk.py appendix` 通过：error 0 / undefined 0 / missing char 0 / Overfull 0；`mutool info _build/appendix/check_appendix.pdf` 为 **6 pages**（checker 因 `Output written` 行折行显示「页数 ?」）。

**范围**：原书附录 A §A.1–§A.4，pp.375–382（PDF p-387–p-394）；p.382 为空白页，不排。本块位于全书正文之后，由 main.tex 的 `\appendix` 引出，用 `\chapter{}` 起（空标题，`\appendix` 自动生成章号与「附录」字样），**不接前章**。

**交付物**：`源码/chunks/appendix.tex`（206 行、13 699 字符、汉字 3 693）、`工程文件/block-reports/appendix-report.md`、`appendix-formula-fixes.tsv`（8 条笔误/疑点）、`工程文件/work/glossary.tsv` 末尾追加 8 条（原有行未动）。

**块边界**：起＝章题之后 A.1.1 首句「本书所发展的顶点代数理论，研究“生活在圆盘上”的代数结构，并用它们在代数曲线上得出整体的几何结论。」；止＝A.4 末句「特别地，若取 Clifford 代数的 Fock 表示（按 §15.1.4 定义），便得到 B. Feigin [Fe] 引入的半无限上同调的标准复形。」全书到此结束。

**本块新增 label（勿重复定义）**：`app:A`、`sec:A.1`–`sec:A.4`、`thm:A.1.3`、`thm:A.1.4`、`thm:A.2.2`、`eq:A.3.1`–`eq:A.3.5`。块内引用一律用原书编号字面（「§A.3.2」「命题 A.2.2」「公式 (15.1.5)」「注 18.1.7」），不写 `\ref`/`\eqref`，故 undefined 0；合册若要统一改 `\ref`，按上述 label 即可。

**合册注意**：①章题留空是有意为之——`\chapter{附录}` 会渲染成「附录 A　附录」，补标题即出错；②原书笔误已照排并加 `\zhnote`：p.376 的 $\mathcal V(\mathcal O_x)$（应为 $\mathcal V(D_x)$）、p.377 的 $\hat\Delta\times_X\hat\Delta\subset X^3$（应为 $S$）、p.378 的 $\mathcal E$ 与正体 $D_{\le k-1}$；校对时勿「改对」；③A.1.4 例 (2) 的 $(\Der\KK,\Aut\OO)$ 是原书原意，不是笔误（见 `\zhnote`②）；④A.2.2/A.2.3 的 $X$ 与原书同节的 $S$ 混用已照排并说明；⑤「proper varieties」译作「完备代数簇」（p.377，全书若统一作「固有簇」需回改一处）；⑥本机 check 构建不嵌入 Fandol 时中文预览空白属环境问题，以 `missing char 0` 与 mutool 渲染为准；⑦`工程文件/勘误表.md` 由 `tools/gen_errata.py` 汇总各块 tsv（其 ORDER 已含 appendix），本块 tsv 现有 8 条、尚未并入，合册前跑一次该脚本即可。
