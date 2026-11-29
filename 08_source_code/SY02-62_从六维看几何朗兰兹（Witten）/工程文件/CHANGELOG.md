# CHANGELOG

## 2026-11-29 v1.0

- 建项：Witten, *Geometric Langlands From Six Dimensions*，arXiv:0905.2720v1 [hep-th]，2009-05-17，30 页。
- 编号：原拟 SY02-52（计划表 seq 2）；因 `08_source_code/SY02-52_Whittaker范畴的局部与整体（Gaitsgory）` 与 `SY02-53_正特征下的几何Langlands（Chen–Zhu）` 已被并行未提交工程占用，改用 SY02-62，其余元数据不变。
- 完成 6 个 chunk 的中译注：`源码/chunks/ch01.tex`–`ch06.tex`；`源码/main.tex` 汇总，`源码/preamble.tex` 提供宏与环境。
- 全篇编译 29 页：0 error、0 Overfull、0 Missing character；2 处 Underfull（titlepage 译者说明段、参考文献 [10] 段），不影响排版。
- 排版修正：第 8 页（§3 标题、脚注 4 所在页）曾有 `Overfull \vbox (1.48436pt too high)`；在 `ch02.tex` 该节标题前加 `\enlargethispage{-15pt}` 后归零。
- 文本层修复：原文 PDF 的 ﬁ/ﬂ 连字、上下标丢失（$\tilde S^1\to$ eS1、$\hat L_0\to$ bL0、$\mathcal N=4\to$ N = 4 等）按数学结构复原，逐页回原文核对。
- 工程文档：`BRIEF.md`、`STYLE_GUIDE.md`、`work/通读笔记.md`、`work/疑点清单.tsv`（未解 = 0）、`work/glossary.tsv`（86 条）、`work/definitions.tsv`（12 条）、6 张已审译前契约。
- 质量门：`translate_kit.py gate` 通过；`translate_kit.py check` 全部通过（黑名单 0、译注来源缺失 0、引用闭合、无残留标记）。
- 交付：`工程文件/成品/SY02-62_从六维看几何Langlands（Witten）_中译注本.pdf`、`03_translations_meta/SY02-62/投稿信息.md`、`RELEASE_REGISTER.csv` 登记。
- 资料卡（2026-11-29 补）：`datasets/witten09/` 30 张 `concept`（每张带印刷页、逐字英文引文、`pages/pNNN.txt` 锚点），`index.jsonl` / `verification.jsonl` / `md/index.md` 由工具生成；`card_spec_check.py --set witten09 --strict` 通过（hard=0、warn=0）。工程内 `资料卡/` 五件套：`00-速览.md`、`01-结果清单.md`、`02-论证地图.md`、`03-条款索引.md`、`04-术语文献勘误.md`、`05-原文勘误详注.md`。页码口径更正为“印刷页 = PDF 页”（原记录误作 PDF−1）。
- 状态：v1.0 已完成。
