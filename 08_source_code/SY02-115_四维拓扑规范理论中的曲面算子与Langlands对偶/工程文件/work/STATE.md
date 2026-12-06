# SY02-115 工程进度（Lead 维护，每次推进后更新）

| 步骤 | 内容 | 状态 | 时间 |
|---|---|---|---|
| 0 | 开工前阅读（派工手册、总纲、翻译纪律、仓库规范、资料卡规范、审校规程、术语表 147 条、同系列 glossary/勘误、模板） | ✅ 完成 | 2026-12-06 |
| 1 | 交接：建工程目录、取底本（PDF + arXiv e-print LaTeX 源） | ✅ 完成 | 2026-12-06 |
| 2 | 通读：`工程文件/work/通读笔记.md` + `疑点清单.tsv`（26 条，未解 = 0） | ✅ 完成 | 2026-12-06 |
| 3 | 术语：`glossary.tsv`（约 115 条）+ `definitions.tsv`（20 条）冻结 | ✅ 完成 | 2026-12-06 |
| 4 | 装配：`make_setup.py` 切 14 块 → `orig/` + `chunks.json` + `contracts/`；8 个 EPS 转 PDF | ✅ 完成 | 2026-12-06 |
| 5 | 主文件：`preamble_head/body/tail.tex` + `build_main.py`，导言区冒烟编译通过 | ✅ 完成 | 2026-12-06 |
| 6 | 分块译：c01–c14（每块一个子代理，最多 8 并发） | ⏳ 进行中 | — |
| 7 | 质检：`tools_selfcheck.py all` + `translate_kit.py check` + 三遍 xelatex 验收 | ⏳ 待做 | — |
| 8 | 回填：资料卡五件套、投稿信息、BRIEF/HANDOFF、版权与署名 | ⏳ 待做 | — |

## 关键决策记录
- 用 arXiv e-print 的原始 LaTeX 源码（`new22.tex`），不照 PDF 重建。
- 底本载 `MnSymbol`（本机 MiKTeX 无此包且无远程仓库），以 `\bigstar` 提供其唯一被用到的符号 `\medstar`（即 `\stard`）；`epstopdf` 依赖缺失，改由预转换的 `源码/figs/*.pdf` 承担，二者均不影响数学内容。
- 摘要、标题、作者由 Lead 写在 `main.tex`；`源码/front/导读.tex` 为译者导读（非底本内容）。
- 图件 EPS → PDF 属格式转换，已在 `疑点清单.tsv` D25 与 `资料卡/04-术语文献勘误.md` 记录。
