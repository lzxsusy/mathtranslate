# `claim_evidence.tsv` 字段说明（YL05 / BLK-020，v1）

对应读者稿 `notes/BLK-020_精读笔记_v1.tex`（28 页；tex CJK 14498，PDF CJK 15332）。共 **111 行**：`YL05-C001`–`YL05-C111`，按读者稿的阅读顺序排列。

| 列 | 含义 |
|---|---|
| `claim_id` | 唯一编号：`YL05-Cnnn`（111 行） |
| `note_locator` | 读者稿的节号 + 小节标题（如 `§4.3 天真计算、真 coev 与 C. Xue 的输入`） |
| `t_refs` | 与 `evidence_ids` 同序、同个数的真实时点。板书取账本 `t_str`，口述取 `t_start` 向下取整到秒 |
| `evidence_ids` | 以 `;` 分隔。板书用完整 `YL05-Bnnn`，口述用 `bNNN` |
| `provenance` | 单一取值：`speaker_stated` / `speaker_speculation` / `board_read` / `editor_derived` / `external_standard` |
| `confidence` | claim 级证据置信，**等于所引证据 confidence 的「最小值」**（high > medium > low；混合来源取较弱者） |
| `source_min_confidence` | 由 `evidence_ids` 机械计算的最小置信；本表逐行等于 `confidence` |
| `derivation_confidence` | 仅 `editor_derived` 行非空（9 行，均 `high`）；其余为空 |
| `claim_text` | 该行所记陈述的简短摘要 |
| `note` | 限定、证据强弱与不能写成什么 |

## 计数

- 111 行；`confidence`：high **60** / medium **50** / low **1**。
- `provenance`：speaker_stated **62** / board_read **36** / editor_derived **9** / external_standard **3** / speaker_speculation **1**。
- `editor_derived`：`YL05-C091`–`YL05-C099`（W1–W9，§10 推导工作台），`derivation_confidence = high`，`confidence` 等于其证据的最小值（medium 或 high）。
- `external_standard`：`YL05-C100`（Grothendieck 特殊化）、`YL05-C101`（Gabber Künneth）、`YL05-C102`（Grothendieck–Lefschetz 迹公式）。
- 唯一 `speaker_speculation`：`YL05-C037`（模系数的预期）。
- 唯一 low：`YL05-C111`，把 10 条 low 板读（B018,B025,B038,B043,B044,B045,B046,B049,B053,B054）合为一行，**只作定位**，不单独支撑定理或公式。

## 正文 `\ev` 与覆盖

- 读者稿共 **81 个** `\ev{t=…}{证据号}{confidence}{provenance}` 调用、**81 个不同证据号**；全部被本表 `evidence_ids` 覆盖（0 漏）。
- `\ev` 的 confidence 分布：high 55 / medium 22 / low 4；provenance 只有 board_read 36、speaker_stated 44、speaker_speculation 1（另有 4 个 low 板读调用，属 board_read）。
- 正文 `\ev` 只用于 board_read / speaker_stated / speaker_speculation；editor_derived 与 external_standard 不进 `\ev`，只在正文以「整理者按」或标准结果名称出现，并在本表有行。
- 正文的时点 = 板书账本的 `t_str` 或口述块 `t_start` 的下取整（核对脚本逐条比对：0 错）；`confidence` 逐字等于该证据的账本值。`\ev` 的 id 全部在本表至少一行 `evidence_ids` 中出现。

## 两个统计口径（不要混）

- `confidence` 说的是**证据**的可靠性（字读得清或口述明确），不是数学命题为真的概率；high 也不等于已证。
- `derivation_confidence` 只对 `editor_derived` 行；那是整理者补链/演算的置信（本表 9 行均为 high），与证据置信分开。

## 文件哈希（v1）

- `notes/BLK-020_精读笔记_v1.tex`：`883fd4fa0214073dbc265b4ab646710b125ee4af57729291f5ce9e105155e78c`
- `notes/BLK-020_精读笔记_v1.pdf`：`501fc964e3dbeb473199711372d3acc250d777891bd37ca143297e7bb2c285be`
- `source/deep/claim_evidence.tsv`：`0fa2efe1f107a2b579044a76656ca5246b1e52dd7ce98ec3f8b86db1130e47b0`

哈希在 v1 冻结前产生；若待 R4 后退回而写 v2，此说明随 claim 表更新。
