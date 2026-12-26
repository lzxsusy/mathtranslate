# claim_evidence.tsv 说明（BLK-021 / YL06 · 精读笔记 v1）

- 行数：**105**。列：`claim_id, note_locator, t_refs, evidence_ids, provenance, confidence, source_min_confidence, derivation_confidence, claim_text, notes`。
- `provenance` 分布：`board_read` 34、`speaker_stated` 55、`editor_derived` 12、`external_standard` 4。
- `confidence` 分布：`high` 65、`medium` 40、`low` 0。**每一行**（含 editor/external）的 `confidence` 都等于该行 `evidence_ids` 所引证据的最小置信；`source_min_confidence` 同值。editor 行另用 `derivation_confidence` 标整理者推导的把握（high 12 / medium 4）。
- `t_refs` 与 `evidence_ids` 均非空。板书 `YL06-Bnnn` 的 t 取该帧 PTS 向下取整到秒；口述 `bNNN` 取该块 `t_start` 向下取整到秒；`t_refs` 与所引证据有一一对应（同一行有多个证据时顺序对应）。
- `claim_text` 是正文或推导段的中文摘录，保留 LaTeX，**只作检索提示，规范字段是前面的编号、时间、证据号、provenance、confidence**。
- 证据号来源：`source/deep/board_evidence.jsonl`（48 条，high 15 / medium 26 / low 7；SHA-256 `8195bc8412fbbe4653f90dbe9fc8d6bcfd1d7d7ad6610b75fa61bc64964ba593`）与 `source/deep/transcript_audit.tsv`（220 块；SHA-256 `8225ec49d899d19fc25e7fa2be7f331e1ac7c228d0231fdd171a9027e6d83bb1`）。本表不改写两个冻结账本。
- 正文 `notes/BLK-021_精读笔记_v1.tex` 共 **86** 个 `\ev` 调用（86 个不同证据号；`board_read` 34、`speaker_stated` 52；high 57 / medium 29；无 low）。这 86 个证据号全部被本表某行 `evidence_ids` 覆盖；本表还引了 13 个正文未内嵌的证据号（主要在 editor/external 行，作同段补证）。
- 已按补核后的账本处理：B042/B043（high）用于 `σ^{Arth}` 与不可约定理；B044–B048（medium）用于约化环引理/反例/Preygel/Heisenberg 开笔。被取代的 B029/B030（→B043）与 B032（→B035）不作为结论依据，未在正文中引用。low 证据不支撑任何公式或定理。
- 复算：每个 `\ev` 的 t=floor、confidence 等于账本原值、provenance 只取 `board_read|speaker_stated`；每个 `\ev` 证据号在本表有覆盖；本表每行 t_refs/evidence_ids 真实。自检结果保存在条目的私有工作区（不随公开层发布）。
