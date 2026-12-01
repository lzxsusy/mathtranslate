# registry：候选概念与规范概念

## 文件

| 文件 | 谁写 | 说明 |
|---|---|---|
| `candidates.jsonl` | `tools/build_candidates.py` 自动生成 | 从 `datasets/*/cards/**/*.json` 抽出的全部候选；**不要手改** |
| `candidate_stats.json` | 自动生成 | 数量、状态、重复 slug |
| `aliases.tsv` | 自动生成 | 现有卡的别名；晋升时人工筛 |
| `concepts.jsonl` | 人工 | 规范概念，v0.1 目标 300 条 |

## 当前候选（2026-12-01）

- 扫描卡片：**2,636 张**
- 状态：`dev` 969、`reviewed` 756、`draft` 846、`published` 65
- 可直接进导出的：**821 张**（reviewed + published）
- 唯一 slug：2,464；**重复 slug：115 个**
- 重复最多的：`affine-grassmannian`（8 个工程）、`hitchin-fibration`（6）、`spectral-action`（6）、`oper`（5）、`geometric-satake`（5）、`canonical-coisotropic-brane`（5）、`nahm-pole`（5）、`hecke-correspondence`（5）、`hecke-operator`（5）、`vanishing-theorem`（5）

重复不等于同义：`oper` 在 Gaiotto 物理语境与 BDH 数学语境可能不是同一张卡。晋升时按“定义 + 前置 + 出处”判断，不要只看 slug。

## 晋升流程

1. 从 `candidates.jsonl` 选一条 `status=reviewed/published` 的卡。
2. 查 `concepts.jsonl` 是否已有同义条；有则加 alias，不新建。
3. 没有则建 `GL.C.<slug>`，写 `definition`、`prereqs`、`sources`。
4. 把原卡 `source_id` 填进 `sources[].card_id`，保留回溯。
5. 在 `aliases.tsv` 加中英文别名；冲突写 `alias_conflicts.tsv`。
6. 只有 `reviewed` 的规范概念进导出。

## 选择顺序（v0.1 的 300 张）

优先从这 8 个集合选，覆盖主线且质量较高：

1. `glc`（154，reviewed/published 多）
2. `bdh`（43，全 reviewed）
3. `gaits04`（23，全 reviewed）
4. `raskin_lcft`（27，全 reviewed）
5. `gaiotto16`（30，全 dev，需审）
6. `gw08`（64，状态较齐）
7. `kw06`（67）
8. `leanstmt`（47，Lean 陈述，单独走 claim 线）

先做 **50 条种子**：gaiotto16 30 + glc 10 + bdh 10；再做 250 条。

## 不要做

- 不要把所有 2,636 张卡直接改名成 `GL.C.*`；这会制造 115 组同名冲突。
- 不要把 `draft` 卡晋升；先补来源/页码。
- 不要把 `type=correction/derivation` 的卡塞进 concept；它们各有 type。
- 不要删除旧 `source_id`；导出时要能回溯到原工程。
