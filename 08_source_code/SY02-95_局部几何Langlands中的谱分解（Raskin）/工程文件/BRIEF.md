# SY02-95 施工单

## 原文
| 项 | 内容 |
| --- | --- |
| 题名 | On the notion of spectral decomposition in local geometric Langlands |
| 中文题名 | 论局部几何 Langlands 中的谱分解 |
| 作者 | Sam Raskin（MIT） |
| 底本 | arXiv:1511.01378v1，2015-11-04，83 页 |
| 原始 PDF | `source/main.pdf`（不入库，见 `.gitignore`） |
| LaTeX 源 | `source/tex/LocSys.tex`（8864 行）+ `source/tex/LocSys.bbl` |
| 主题分类 | math.AG / math.RT |

## 施工方式
1. 底本是**原生 LaTeX**：按行切块（`tools_build_main.py --split`），每块只译散文，数学环境、`\label/\ref/\eqref/\cite`、`xymatrix` 一律原样保留。
2. 前导区 `\documentclass[reqno,11pt]{amsart}` 与全部宏包原样沿用；只注入 ctex 中文化块（见 `tools_build_main.py` 的 `CTEX`）。
3. 每块由子代理整文件写回，交付时报告：段落数、环境数是否与 `源码/源文/` 一致、新译名、真疑点。
4. 三遍 xelatex（`tools_finalize.py`），要求 0 error / 0 Overfull / 0 Missing character。
5. 成品合并为一个 PDF 放 `成品/`（仓内不入，台账记 Release 外链）。

## 分块表
| 块 | 原文行 | 估计页 | 内容 |
| --- | --- | --- | --- |
| c01 | 466–1156 | 003–009 | §1 引言（一）：局部几何 Langlands 的设定、历史、记号变更、主结果概览 |
| c02 | 1157–1799 | 009–015 | §1 引言（二）：几何结果、QCoh 紧生成、1-仿射性、半无限动机、全文结构 |
| c03 | 1800–2727 | 015–024 | §2 LocSys 的半无限几何（一）：规范形式空间 G(K)-商、ind-概形结构 |
| c04 | 2728–3700 | 024–033 | §2（二）：局部系统的模描述、Artin 性、约化群情形 |
| c05 | 3701–4578 | 033–041 | §2（三）：驯顺性之前的几何准备、幂幺情形与 G_m 例 |
| c06 | 4579–5671 | 041–052 | §3 驯顺性：G(O)-作用与可驯顺局部系统 |
| c07 | 5672–6454 | 052–059 | §4 QCoh 的紧生成；§5 无穷小分析的归约 |
| c08 | 6455–7540 | 059–069 | §6 经幂零性的张量积 |
| c09 | 7541–8247 | 070–076 | §7 逐纤维几何 |
| c10 | 8248–8861 | 076–082 | §8 结论（主定理 1-affineness 的完成）与参考文献 |

（页数为线性估计，最终以编译成品为准。）

## 完稿对账（2026-12-05 结项）
- [x] 10 块全部译毕（c01–c10），`源码/chunks/*.tex` 无残留英文散文（仅 `loc. cit`、Fredholm、proj、mod 等专名/标记保留）
- [x] `translate_kit.py gate` 通过（通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔）
- [x] `translate_kit.py check` 通过（黑名单 0、译注来源 0 缺失、引用闭合、无残留标记）
- [x] 三遍 xelatex：**0 error / 0 Overfull / 0 Missing character / 0 未定义引用**，成品 **89 页**
- [x] 成品：`成品/SY02-95_局部几何Langlands中的谱分解.pdf`，1,124,763 字节，sha256 前 16 位 `096954904c5e0d99`
- [x] 台账：`03_translations_meta/SY02-95/投稿信息.md`、`RELEASE_REGISTER.csv`、`_meta/每日翻译计划.tsv` seq 21、`_meta/几何Langlands讲座清点.tsv` no 27
- [x] 资料卡五件套 + 术语 38 条 / 定义 8 条 / 疑点 20 条（全已解）/ 译注 24 处（10 块合计 40,897 汉字）

## 已知坑（留给后续工程）
1. 子代理在线时不要改它负责的 chunk —— 它会把你的排版修补当成「数学改动」整份回退。
2. `tools_build_main.py` 必须用工程根的那份；从 `源码/` 里跑错路径会**静默不编译**（看 `main.log` 的 mtime 判断）。
3. ctex 在 `\begin{document}` 时重置 `\contentsname/\abstractname/\refname/\@setdate`，中文化要放进 `\AtBeginDocument`。
4. 原生 LaTeX 底本的 `\S`、`\bDelta`、`\mathscr{}` 小写字形、`^{\dot}` 都可能缺字形或炸宏，切块时统一替换。
5. Overfull 只在 xymatrix / 长 gathered 行出现，可用 `@C-8pt@R-4pt`、`\begin{gathered}` 断行处理，属排版改动、不算数学改动。
