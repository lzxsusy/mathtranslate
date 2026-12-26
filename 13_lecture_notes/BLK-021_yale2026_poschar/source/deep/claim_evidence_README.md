# claim_evidence.tsv 说明（BLK-021 / YL06 · 精读笔记 v1，v2 修订）

- 行数：**115**。列：`claim_id, note_locator, t_refs, evidence_ids, provenance, confidence, source_min_confidence, derivation_confidence, claim_text, notes`。
- `provenance` 分布：`board_read` 35、`speaker_stated` 65、`editor_derived` 11、`external_standard` 4。
- `confidence` 分布：`high` 69、`medium` 46、`low` 0。**每一行**（含 editor/external）的 `confidence` 都等于该行 `evidence_ids` 所引证据的最小置信；`source_min_confidence` 同值。editor 行另用 `derivation_confidence` 标整理者推导的把握（high 10 / medium 5）。E1 的两条 editor 行（YL06-C090/C091）因 `A`-线性的相容性只是整理者假设，`derivation_confidence` 记为 medium；E6 已不属 editor_derived（原 C101 改为一条 `speaker_stated` 口述行，`b038;b039`）。
- `t_refs` 与 `evidence_ids` 均非空。板书 `YL06-Bnnn` 的 t 取该帧 PTS 向下取整到秒；口述 `bNNN` 取该块 `t_start` 向下取整到秒；`t_refs` 与所引证据顺序对应。
- `claim_text` 是正文或推导段的中文摘录，保留 LaTeX，**只作检索提示，规范字段是前面的编号、时间、证据号、provenance、confidence**。
- 证据号来源：`source/deep/board_evidence.jsonl`（48 条，high 15 / medium 26 / low 7；SHA-256 `8195bc8412fbbe4653f90dbe9fc8d6bcfd1d7d7ad6610b75fa61bc64964ba593`）与 `source/deep/transcript_audit.tsv`（220 块；SHA-256 `8225ec49d899d19fc25e7fa2be7f331e1ac7c228d0231fdd171a9027e6d83bb1`）。本表不改写两个冻结账本。
- 正文 `notes/BLK-021_精读笔记_v1.tex` 共 **86** 个 `\ev` 调用（86 个不同证据号；`board_read` 34、`speaker_stated` 52；high 57 / medium 29；无 low）。这 86 个证据号全部被本表某行 `evidence_ids` 覆盖。
- 另有 **24** 个正文未用 `\ev` 内嵌、但本表有行的证据号：9 个是正文散文中直接点名的正向引用（YL06-B001、b004、b050、b051、b063、b098、b099、b139、b140——v2 新增 YL06-C106–C114）；b115 与 b205 是两处限定说明（系数域 `e` 的口述用 `E`；合作者姓名的 medium/uncertain 转写）；其余 13 个是 editor/external 行的同段补证。本表对正文所有正向证据引用（含 `\ev` 与短号直引）均有覆盖；剩余正文出现的 b034/b041/b048/b049/b057/b100/b149/b150/b155/b183 等是 low/uncertain 或 chunk 重叠的 caveat-only 提及，不支撑结论。
- 已按补核后的账本处理：B042/B043（high）用于 `σ^{Arth}` 与不可约定理；B044–B048（medium）用于约化环引理/反例/Preygel/Heisenberg 开笔。被取代的 B029/B030（→B043）与 B032（→B035）不作为结论依据，未在正文中引用。low 证据不支撑任何公式或定理。
- v2 修订的相关 claim：`YL06-C090`/`C091` 明记 E1 的 `A`-线性是整理者相容性假设；`YL06-C097`/`C098` 用系数域 `e` 与幂等元 `ε` 区分（并引 b115 的 `M≅E`、`A≅A_0×E` 口述）；`YL06-C106`–`C115` 是补入的直引证据行。数值/时间/最小置信均按冻结账本。
- 复算：每个 `\ev` 的 t=floor、confidence 等于账本原值、provenance 只取 `board_read|speaker_stated`；每个 `\ev` 证据号在本表有覆盖；本表每行 t_refs/evidence_ids 真实。自检结果保存在条目的私有工作区（不随公开层发布）。
