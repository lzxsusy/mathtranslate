# HANDOFF · SY02-132（下一棒）

**当前状态**：S1 完成、S2 装配通过（21 页）、S3 轻量验收完成（0 差异）。可提交/可发布工程源码。

## 下一棒做什么

1. **独立审校（发布前必做）**：按 29 号流水线做一轮 S0–S8 双盲审校；重点章节：§3 定理与推论（谱分解措辞）、§7 $I^N$ 的定义（已登记 Q11，若审校确认原文笔误，改法与证据写入 `勘误表.tsv` 后再动正文）。
2. **精选片段复核**：`精选片段.md` 已写 9 条判定链，发布前逐条对证据是否仍成立。
3. **提交与推送**：`git add` 本工程 + `03_translations_meta/SY02-132_*/` + `RELEASE_REGISTER.csv` 一行；提交信息「新增 SY02-132 中译注本 v1（Lafforgue 2013 Poisson 公式讲义，21 页）」。按 01 号 §9 推 AtomGit `main` 与 Gitee `master`。
4. **统计**：若改动了正文，重跑 `python make_stats.py --write` 与 `python tools/build_manifest.py`，再 `python tools/check_manifest.py`。

## 边界（不要做）

- 不要把成品 PDF 单独发到 Release（底本为作者自印讲稿，非 arXiv；按 17 号 §3.2「书籍底本不发布成品 PDF」）。
- 不要在此工程上重跑「全译」：9 块已冻结，回改只改点名的那一块。
- 不要删 `work/pages/` 与 `fulltext.txt`：前者是公式核对证据，后者是分块取文来源。
