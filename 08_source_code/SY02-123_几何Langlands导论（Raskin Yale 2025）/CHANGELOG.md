# 变更记录

## v1.0 — 2026-12-06

- 全书 74 页一次译完：§1–§25 共 13 块（`源码/chunks/ch01–ch13.tex`），含参考文献 6 条。
- 成品 `成品/SY02-123_几何Langlands导论（Raskin Yale 2025）_中译注本_v1.0.pdf`，80 页，sha256 `2fc9b1749b493e625d2f7b12f6979db261318e81b0de7231456fcf0e681b7616`。
- xelatex 三遍：0 error / 0 Overfull / 0 Missing character。
- `translate_kit.py gate` 通过（通读笔记、疑点、术语、定义、13 张契约全已审）；`check` 通过（原文 200 / 译文 186，比值 0.93；译注 13 条全带来源；无残留标记）。
- 新增：`工程文件/work/contracts/ch05–ch13.md`、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`。
- 版式修订：手工标题页（九位作者与「原文说明」段）、目录、`\pagestyle{plain}`（消 3 处 Overfull）、定理环境 upright 按类型全局编号、`\zhnote` 译注、手绘图两处改文字重述。
- 首夜稿 v0.1（27 页，§1–§8）已由本版取代，PDF 移除、记录保留在本文件与 git 历史中。
