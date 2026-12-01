# ch05a 交接单

**状态**：完成（待合册复核）
**范围**：第 5 章 §5.1–§5.3，原书 pp.75–87（底本 PDF p-087–p-099）
**块边界**：起于 `\chapter{顶点代数的模与更多例子}\label{ch:5}`（含 4 段章导语），止于 p.87 末行 $\text{ch}\bigwedge=\sum_{n,m}\dim\bigwedge_{n,m}q^nu^m$。p.88 起「Recall that $\deg\psi_n=\deg\psi^*_n=-n$」归 ch05b，**5.3.5（Jacobi 三重积）在本块只到特征标的定义，续证在 ch05b**。

## 交付物

| 文件 | 内容 |
| --- | --- |
| `源码/chunks/ch05a.tex` | 全块译稿，765 行；26 条编号公式、45 组无编号 display、6 条 `\zhnote` |
| `工程文件/block-reports/ch05a-report.md` | 结构对照（25 项）、公式核对清单（28 条）、笔误表（4 条）、新增术语（18 条）、疑点（8 条） |
| `工程文件/block-reports/ch05a-formula-fixes.tsv` | 4 条原文笔误，含原文/应为/依据/处理 |
| `工程文件/work/handoff/ch05a.md` | 本文件 |

## 自检结果

```
tools/check_chunk.py ch05a
error 0 | undefined 0 | missing char 0 | Overfull 0
Underfull 1（lines 133–138，badness 1533，行内公式断行）
xelatex: Output written ... (11 pages)
```

- 逐页目视（PyMuPDF 110 dpi 渲染）11 页，无溢出、无缺字、无公式越界；脚注 6 条均落在正确段落。
- 页数：`check_chunk.py` 显示「页数 ?」是日志路径折行导致的解析失败，实际 11 页（preamble+本块的编译页数），并非原书 13 页。
- 编号核对：`eq:5.1.1`–`eq:5.1.6`、`eq:5.2.1`–`eq:5.2.10`、`eq:5.3.1`–`eq:5.3.10` 齐全且顺序与原书一致；定义 5.1.1 的 $Y_M(A,z)$ 式与 5.1.9 的 $L^M_n$ 式原书无编号，译稿亦不编号。

## 合册注意

1. `main.tex` 尚未 `\include` 本章（按项目惯例由负责人统一挂入）；本块只用 `\chapter/\section/\para/\statement`，`\chapter` 仅出现在本块开头，ch05b 不得再写 `\chapter`。
2. label 已就位：`ch:5`、`sec:5.1`、`sec:5.2`、`sec:5.3`、`def:5.1.1`、`thm:5.1.2`、`thm:5.1.6`、`def:5.1.9`、`thm:5.2.2`、`thm:5.2.5`、`thm:5.3.2`、`eq:5.x.y`（26 个）。块内只用 `\eqref` 引本块公式（10 处），其余一律写成原书编号文本（如「引理 1.1.4」「注 1.3.2.3」「命题 3.2.5」「§4.3.1」「§18.4.6」），因此**不依赖其他块是否已挂入**，`undefined` 恒为 0。
3. 未改动 `preamble.tex`、`main.tex`、其他 chunk、`work/glossary.tsv`。
4. 特殊写法（供 ch05b 保持一致）：
   - 费米福克空间用 `\bigwedge`（**不是** $V$，文字层的 `V` 是楔形符号的 OCR 讹误）；外代数函子也用 `\bigwedge(\cdot)`。
   - Clifford 代数写 `\mathcal{C}l`（不用 `\mathcal{Cl}`，避免 cmsy 小写 l 缺字）。
   - `\widetilde{U}(V)`、`\widetilde{\mathcal H}`、`\widetilde{M}` 直接用 `\widetilde`（preamble 未提供简写）。
   - `\reg.`（正体 reg + 句点）、`\overset{\mathrm{def}}{=}`、`\bar 1`（奇偶性）。
   - 公式编号用 `\begin{equation}\tag{5.x.y}\label{eq:5.x.y}`，无编号用 `\[...\]`，不用自动编号。
5. 跨块术语：`coherent` = 相容的（非「凝聚的」）；`smooth` = 光滑；`charge` = 荷；`bosonic vertex operator` = 玻色顶点算子。18 条新增术语见报告第 4 节，**尚未并入 `work/glossary.tsv`**（受“只许写四个文件”约束）。

## 需要负责人决定的事

1. **18 条新术语是否并入 `work/glossary.tsv`**（清单在报告第 4 节）。
2. **p.80 两处「Proposition 5.1.6」**：原书 5.1.6 实为定理，译稿照排为「命题 5.1.6」，是否统一改成「定理 5.1.6」？
3. **4 条笔误是否回改**：按块规范一律「照排 + 页下【原文如此】+ `\zhnote`」，若出版方要求径改，需要同步撤注并留痕（tsv 已备好「应为」列）。

## 核版提醒

- 预览 PDF **不要用 poppler/Ghostscript**（缺 Adobe-GB1 CMap，中文会整段空白），用 PyMuPDF 或 SumatraPDF/Edge。
- `check_chunk.py` 在 GBK 控制台会把中文状态行打成乱码，看 `error/undefined/missing char/Overfull` 四个数字即可。
- Overfull 判据为 0；Underfull 1 属行内公式断行（`\frac` 在行内），不影响版面，若合册后 `\linewidth` 变化可重跑确认。

## 遗留风险

1. 式 (5.3.6) 按原书照排（右端下标 $:V_1(z)V_{-1}(w):$ 与左端 $V_{\pm1}V_{\pm1}$ 不符），若审读时不看页下注会误判为译误。
2. §5.3 全篇的 $\bigwedge$ 与 ch05b 的记号必须一致；ch05b 若改用 $V$ 或 $\Lambda$ 需回改本块。
3. 5.3.5 在块尾被截断（只到定义），合册后需确认 ch05b 紧接同一 `\section` 内的 `\para{5.3.5}` 续写，不重复标题。
