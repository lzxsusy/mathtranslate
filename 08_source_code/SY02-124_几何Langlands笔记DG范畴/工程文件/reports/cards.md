# 资料卡生成报告：sy02124（Gaitsgory《DG 范畴通论》）

生成日期：2026-12-07。产出 **34 张卡**，全部落在 `datasets/sy02124/cards/`。

## 一、规模与分布

| 项 | 值 |
|---|---|
| 卡片总数 | 34 |
| 目录分布 | concept 13 / theorem 13 / derivation 6 / correction 2 |
| `type` 字段 | concept 26（定理卡以 `type=concept` + `kind=lemma/proposition` 表示，因 `card_spec_check.py` 的 TYPES 不含 theorem）、derivation 6、correction 2 |
| `kind` 分布 | definition 13、proposition 7、lemma 6、proof 6、erratum 2 |
| 主题（track） | §1 10、§2 8、§3 3、§4 5、§5 2、§6 6 |
| sources 条目 | 76 条（每卡 1–4 条），覆盖底本 p1–p17 全部 17 页 |
| related 边 | 141 条，全部指向本集内真实 id（`related_broken` 0） |
| 单卡大小 | 3.6–11.1 KB，均值 6.8 KB（上限 12 KB，全部达标） |
| rights / status | `rewritten` / `reviewed`（34/34） |
| unit_id | `LG-SY02-124-{D,T,P,E}-NNNN`：D-0001–0013、T-0001–0013、P-0001–0006、E-0001–0002 |

## 二、生成方式

1. **先定清单**：总执行按「每节 2–10 张」把 52 条编号条目 + 引言 + 勘误点分配到 34 个 id（`ID_MANIFEST.md`），固定 `type/kind/track/底本页`，避免写手重复或漏卡。
2. **四个写手并行**（子智能体 `c-s01` / `c-s02` / `c-s34` / `c-s56`，按节范围各自 7–10 张），统一作业书 `CARD_WORKER.md`：两套 schema 并写、引文逐字、锚点落行、related 只用清单内 id、单卡 ≤12 KB。
3. **写手自检**：每张卡先跑 `tools/card_spec_check.py --paths <本批>` 与 `datasets/sy02124/tools/qa_quote_check.py`，0 hard/0 warn 才交。
4. **总执行终检**：34 张全量重跑 `--set sy02124 --strict` 与引文核验，再生成 `index.jsonl` / `verification.jsonl`。

## 三、内容规范（每卡必备）

- **两套字段并写**：旧版 schema（`id/type/track/title/aliases/summary/rights/status/sources/related/provenance_note/verification`…）满足 `card_spec_check.py`；新版 schema（`kind/set/work_id/unit_id/statement_zh/statement_en/proof_status/quality/relations`）满足施工单。
- **sources 四项必填**：`pages`（底本 PDF 页）、`quote`（英文逐字 ≤300 字符）、`anchor`（译稿 `源码/chunks/sNN.tex:L起-L止`）、`unit_id`。
- **定理卡**：`statement_zh`/`statement_en` 双语陈述，`proof_status` ∈ complete/sketch/cited/none，sketch 必带 `gap_note`。
- **推导卡**：`goal/setup/steps(≥2)/result/gaps`，证明步骤按底本页顺序编号。
- **勘误卡**：`original`（底本原文）/`corrected`/`why`，只收底本自证的笔误；本底本仅 2 条达此标准（「Hohschild」标题、§3 的 write down）。
- **quality/relations**：`quality` 记底本依据与复核要点，`relations` 记先修/被引的语义边（可跨方向）。

## 四、与闸门的对应

| 闸门 | 结果 |
|---|---|
| `python tools/card_spec_check.py --set sy02124 --strict` | **cards=34 hard_cards=0 warn_cards=0** |
| `python datasets/sy02124/tools/qa_quote_check.py` | **cards 34/34，sources 76/76 严格逐字通过，失败 0** |
| `python datasets/sy02124/tools/gen_index.py --check` | `index.jsonl` / `verification.jsonl` 各 34 行，与 cards/ 一致 |

明细见 `datasets/sy02124/card_qa.md`。
