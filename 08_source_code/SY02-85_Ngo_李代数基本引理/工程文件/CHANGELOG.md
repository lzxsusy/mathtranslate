# SY02-85 变更记录

## 2026-12-04 — v0.1（首轮全译 + 30 张卡）

- 底本：Ngô Bảo Châu, *Le lemme fondamental pour les algèbres de Lie*, arXiv:0801.0446v3，197 页；正文原书 p1–192，参考文献 p193–194。
- 译文：17 块、156 页 A4；xelatex 三遍 0 error / 0 Missing character / 0 multiply defined / 0 Overfull。
- 成品：`成品/SY02-85_Ngo_李代数基本引理_中译注本_2026-12-03.pdf`（按 R3 不入库，Release 外链）。
- 术语：221 条（`工程文件/work/glossary.tsv`）。
- 译注/勘误：64 条疑点（已解 46 / 待核 18 / 未解 0）；原文笔误与处理见 `资料卡/05-原文勘误详注.md`。
- 资料卡：`datasets/ngo08/` 30 张 concept（dev/source-only），带原书页码、逐字法文引文、`pages/pNNN.txt` 行锚点与 pitfalls；`card_spec_check --set ngo08 --strict` 30/0/0。
- 数据集：导出 `datasets/ngo08/exports/modelscope-v0.1/`，并作为 `data/ngo08/` 子集上传 ModelScope `lzxSUSY/shuyi-gl-concepts`（2026-12-04）。
- 迁移：页映射统一为 `pages/pNNN.txt` 的 NNN = 原书印刷页；卡片 `sources[].pages` 用印刷页，不用中译 PDF 页。
- 未做：逐句人工精校（仅关键页目检 + 译注回源）；语料入库；Lean 对齐卡；专家问询。
