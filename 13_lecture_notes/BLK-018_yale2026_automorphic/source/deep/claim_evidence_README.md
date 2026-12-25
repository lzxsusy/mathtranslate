# `claim_evidence.tsv` 字段说明（BLK-018 / YL03，v2）

本表逐条对应读者稿 `notes/BLK-018_精读笔记_v1.tex`（v2 修订内容）。每行一个 `claim_id`；混合来源已拆行，`provenance` 每行只有一个枚举。完整列：

| 列 | 含义 |
|---|---|
| `claim_id` | 本表唯一编号（BR=board_read 类，OR=口述类，ED=editor_derived，XS=external_standard） |
| `note_locator` | 读者稿的章节与公式标签定位 |
| `t_refs` | 与 `evidence_ids` 同序、同个数的真实时点；取证据时点或口述块起点向下取整到秒 |
| `evidence_ids` | 以 `;` 分隔。板书为 `YL03-Bnnn`；口述为 `b` 加三位数字（冻结文字账本的 `block_id`） |
| `provenance` | 恰好一个：`board_read` / `speaker_stated` / `speaker_speculation` / `editor_derived` / `external_standard` |
| `confidence` | claim-level 置信，统一等于所引各项证据自身置信的最小值（high > medium > low） |
| `source_min_confidence` | 由 `evidence_ids` 对应账本 confidence 机械计算的最小值，与 `confidence` 相同 |
| `derivation_confidence` | 仅 `editor_derived` 行非空：整理者补链/推导的置信；其余行为空 |
| `claim_text` | 该行所记陈述的简短摘要 |
| `note` | 限定、证据强度与说明 |

## 口径

- 证据自身 confidence 以冻结账本 `transcript_audit.tsv` 与 `board_evidence.jsonl` 为准；它表示转写/读图的置信，不是命题为真的概率。
- `confidence` 是 v2 修订后统一的 **source-minimum claim-level** 口径；若要看整理者补链本身的置信，看 `derivation_confidence`（仅 editor_derived 行）。
- `external_standard` 行只用于点名标准定理（Serre 对偶、六函子伴随、Barr–Beck）。其 `t_refs`/`evidence_ids` 是正文使用或触发该标准事实的语境，不是把标准定理归给讲者。
- 正文的 `\ev` 短标记只显示时间与证据号；每个出现在正文 `\ev` 中的证据号都在本表至少一个 claim 行中出现。正文未以 `\ev` 出现、但作为辅助来源保留在表中的 id 不算错。
- 本表 v2 共 112 行。`provenance` 分布：speaker_stated 79、board_read 18、editor_derived 11、external_standard 3、speaker_speculation 1。`confidence`（=source_min）分布：high 56、medium 54、low 2。`derivation_confidence`：high 10、medium 1、其余为空。
