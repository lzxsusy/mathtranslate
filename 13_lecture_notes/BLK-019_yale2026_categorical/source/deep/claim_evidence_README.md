# `claim_evidence.tsv` 字段说明（YL04 / BLK-019，v2）

对应读者稿 `notes/BLK-019_精读笔记_v1.tex`（v2 内容，公开文件名仍 v1）。共 **128 行**：122 条 `YL04-Cnnn` 讲者/整理者断言 + 6 条 `XS-nnn` 外部标准事实。

| 列 | 含义 |
|---|---|
| `claim_id` | 唯一编号；`YL04-Cnnn`、`XS-nnn` |
| `note_locator` | 按 **v2 的 `.toc`** 重生成的 `节号 + 小节标题`（如 `§5.6 消项：得到 2≤(2g-3)|N_P|`） |
| `t_refs` | 与 `evidence_ids` 同序、同个数的真实时点；板书取账本 `t_str`，口述取 `t_start` 向下取整到秒 |
| `evidence_ids` | 以 `;` 分隔；板书用完整 `YL04-Bnnn`，口述用 `bNNN` |
| `provenance` | 恰好一个：`board_read` / `speaker_stated` / `speaker_speculation` / `editor_derived` / `external_standard` |
| `confidence` | claim-level，**等于所引各项证据 confidence 的最小值**（high > medium > low）；不是“命题为真”的概率 |
| `source_min_confidence` | 由 `evidence_ids` 机械计算的最小值，按 v2 口径**必须等于 `confidence`** |
| `derivation_confidence` | 仅 `editor_derived` 行非空（10 行均为 high）：整理者补链/推导的置信；其余行为空 |
| `claim_text` | 该行所记陈述的简短摘要 |
| `note` | 限定、证据强度与说明 |

## v2 口径（R4-M01 修正后）

- **128/128 行**都满足 `confidence == source_min_confidence == min(evidence_ids 对应账本的 confidence)`；逐行机检 0 失配。
- 分布：`confidence` **high 75 / medium 52 / low 1**；`provenance` speaker_stated 65 / board_read 47 / editor_derived 10 / external_standard 6；`derivation_confidence` 为 high 的 10 行（正好是 10 条 editor_derived）。
- v1 的 14 行把 medium 误写成 high，v2 已按下表逐行重算为 medium（`derivation_confidence` 仍保留 high 给 editor 行）：
  `YL04-C010, YL04-C028, YL04-C046, YL04-C047, YL04-C049, YL04-C067, YL04-C071, YL04-C098, YL04-C099, YL04-C109, YL04-C110, YL04-C119, YL04-C121, XS-003`。
- `confidence` 只表示证据置信；`derivation_confidence`（editor 行）才是整理者推导的置信，两者不混。
- `external_standard` 6 行（XS-001..XS-006）只点名标准事实：Riemann–Hilbert、CM 次数下界、t-结构伴随、极小复形/tor 振幅（E5，新写法）、维数不等式、Euler 特征；其 `t_refs`/`evidence_ids` 是正文使用该标准事实的语境，不把标准定理归给讲者。
- 正文只用**短证据号**（`\ev` 显示 `B041` 或 `b185`；四参数内部格式保留，机检与时间/置信仍在参数中，共 64 处/58 个不同 id）；逐条时点与置信不再内联在正文，统一在本表与读者稿附录 B。正文短号所引 58 个 id 全在本表至少一行出现。
- **B036 只出现在 C090 一行**，注明 `early_state_superseded`、被 `YL04-B047` 取代，不作最终依据。最终 reductive 式用 `YL04-B047`（high）的减号。
- **B041 口误**：C111 记原板第二行 `|N_P|(2g−2)−1`（勘误 YL04-E002）；C102 记口述更正 b185/b186（high）；最终代数行 C104 用更正后的 `(2g−1)` 与 B043（medium）。
- 唯一 low 是 `YL04-B012`（C023），只作定位，不支撑公式/定理。
- 账本版本：`board_evidence.jsonl` SHA-256 `f0046c855251a24126bedb0f04ef5610de530ecf21685d4bd5a81ae938378061`（47 行，含 B047 与 B041 勘误 E002）；`transcript_audit.tsv` `379d5e350ea5d6d07e7c7b0998196581f97a34a5d9c75dde4b85f43630c46e58`。
- v2 还同步更新了：C046/C049（E4/E5 新证明写法）、C057/C061/C064/C068（R4-M04、L05）、C106/C107/C113/C115/C116/C117（R4-M02 的 A₁/PGL₂ 读法与 §6 谱侧 G∨ 记号）、C120（E3）等行的 `claim_text`/`note`；全部 128 行的 `note_locator` 按 v2 TOC 重生成。
