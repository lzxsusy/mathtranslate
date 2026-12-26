# `claim_evidence.tsv` 字段说明（YL05 / BLK-020，v2 内容）

对应读者稿 `notes/BLK-020_精读笔记_v1.tex`（公开文件名仍是 v1；本版为 v2 内容，27 页；tex CJK 13957，PDF CJK 14759）。共 **111 行**：`YL05-C001`–`YL05-C111`。

> 行号沿用 v1 的编号。**行序不是全局按阅读顺序**：C001–C090 按正文 §1–§8 的阅读顺序；C091–C099 是 §10 的 W1–W9 `editor_derived`；C100–C102 是 `external_standard` 补录（§6.2、§8.4、§4.2）；C103–C110 为 §11；C111 是 low 板读汇总。定位以每行的 `note_locator` 为准。

| 列 | 含义 |
|---|---|
| `claim_id` | 唯一编号：`YL05-Cnnn`（111 行） |
| `note_locator` | 读者稿的节号 + 小节标题（如 `§4.3 天真计算、真 coev 与 C. Xue 的输入`） |
| `t_refs` | 与 `evidence_ids` 同序、同个数的真实时点。板书取账本 `t_str`，口述取 `t_start` 向下取整到秒 |
| `evidence_ids` | 以 `;` 分隔。板书用完整 `YL05-Bnnn`，口述用 `bNNN` |
| `provenance` | 单一取值：`speaker_stated` / `speaker_speculation` / `board_read` / `editor_derived` / `external_standard` |
| `confidence` | claim 级证据置信，**等于所引证据 confidence 的「最小值」**（high > medium > low；混合取较弱者） |
| `source_min_confidence` | 由 `evidence_ids` 机械计算的最小置信；本表逐行等于 `confidence` |
| `derivation_confidence` | 仅 `editor_derived` 行非空（9 行，均 `high`）；其余为空 |
| `claim_text` | 该行所记陈述的简短摘要 |
| `note` | 限定、证据强弱与不能写成什么 |

## 计数（v2 内容）

- 111 行；`confidence`：high **60** / medium **50** / low **1**。
- `provenance`：speaker_stated **62** / board_read **36** / editor_derived **9** / external_standard **3** / speaker_speculation **1**。
- `editor_derived`：`YL05-C091`–`YL05-C099`（W1–W9，§10 推导工作台），`derivation_confidence = high`，`confidence` 等于其证据的最小值。
- `external_standard`：`YL05-C100`（Grothendieck 特殊化）、`YL05-C101`（Gabber Künneth）、`YL05-C102`（Grothendieck–Lefschetz 迹公式）。
- 唯一 `speaker_speculation`：`YL05-C037`（模系数的预期）。
- 唯一 low：`YL05-C111`，把 10 条 low 板读（B018,B025,B038,B043,B044,B045,B046,B049,B053,B054）合为一行，**只作定位**，不单独支撑定理或公式。

## 正文 `\ev` 与覆盖

- 读者稿共 **81 个** `\ev{t=…}{证据号}{confidence}{provenance}` 调用、**81 个不同证据号**；全部被本表 `evidence_ids` 覆盖（0 漏）。
- `\ev` 的 confidence 分布：high 55 / medium 22 / low 4；provenance 为 board_read 36、speaker_stated 44、speaker_speculation 1。
- 正文 `\ev` 只用于 board_read / speaker_stated / speaker_speculation；editor_derived 与 external_standard 不进 `\ev`。
- 正文每个 `\ev` 的时点 = 板书账本 `t_str` 或口述块 `t_start` 的下取整；`confidence` 逐字等于该证据的账本值。逐条核对 0 错。

## 两个统计口径（不要混）

- `confidence` 说的是**证据**的可靠性（字读得清或口述明确），不是数学命题为真的概率；high 也不等于已证。
- `derivation_confidence` 只对 `editor_derived` 行；那是整理者补链/演算的置信（本表 9 行均为 high），与证据置信分开。

## 本版的修正（相对上一版）

- `YL05-C094`（W4）的 `claim_text`/`note` 重写：紧性保证的是右伴随 $G(H)=\operatorname{Hom}_{\mathcal C}(F,H)$ 保（滤过）余极限；$\Phi_F$ 对任意 $F$ 都有右伴随。
- `YL05-C096`（W6）的 `claim_text`/`note` 重写：$\operatorname{Hom}_{\mathcal C}(GD,GD')\cong\operatorname{Hom}_{\mathcal D}(FGD,D')$，复合 $\operatorname{Hom}_{\mathcal D}(D,D')\to\operatorname{Hom}_{\mathcal C}(GD,GD')\to\operatorname{Hom}_{\mathcal D}(FGD,D')$ 把 $f$ 送到 $f\circ\varepsilon_D$。
- `YL05-C080` 的 `note_locator` 从 `§7.5…` 改到它实际所在的 `§8.3…`。
- 其余行的证据、置信与编号不变；行数仍 111。

## 文件哈希（v2 内容）

- `notes/BLK-020_精读笔记_v1.tex`：`fac04a4a9bb6e25b0953d10c2272fd0e4de280eb125b9c6d20655a736a1e2fa0`
- `notes/BLK-020_精读笔记_v1.pdf`：`14121a9d1ddbdee5089e69288cf66a38ee8e4abc43528937e7dee3ed20c10169`
- `source/deep/claim_evidence.tsv`：`a8879caa3597002e032a22e8c74a123113a67f2dfa02a248a2ef23d420c14a34`

若本稿再次修订，此说明与哈希同步更新。
