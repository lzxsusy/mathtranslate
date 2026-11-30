# 资料卡数据规范（gaiotto21）

本文件规定 `datasets/gaiotto21/cards/concepts/*.json` 的字段与取值。规范依据
`04_playbook/23_资料卡制作规范_v1.md` v1.0。

## 1. 底本与页码

- 底本：Davide Gaiotto, *Vertex Algebra constructions for (analytic) Geometric Langlands in genus zero*,
  arXiv:2110.02255v2 [hep-th]，33 页。
- 页文本：`08_source_code/SY02-63_.../工程文件/work/pages/p001.txt`–`p033.txt`。
- p001 为无页码题名页；**印刷页 n = PDF 页 n + 1**。
- `sources[].pages` 填印刷页整数列表；`sources[].pdf_pages` 填 PDF 页整数列表。
- p001 上的引文，`page_note` 须写“印刷页 1 = PDF 页 1（题名页）”。

## 2. 顶层字段（type = concept）

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `id` | string | 是 | `gaiotto21/concept/<slug>`，slug 为小写连字符 |
| `type` | string | 是 | 固定 `concept` |
| `track` | string | 是 | 所属节，如 `§3.1` |
| `title` | string | 是 | 中文标题 |
| `aliases` | string[] | 是 | 英文/别名，至少 1 条 |
| `summary` | string | 是 | 2–3 句，讲清“是什么 + 为什么重要” |
| `question` | string | 是 | 这张卡回答的问题 |
| `definition` | object | 是 | `{text, notation}`，`text` 为定义正文，`notation` 为记号说明 |
| `key_points` | string[] | 是 | ≥3 条，每条一个事实 |
| `formulas` | string[] | 是 | 关键公式（LaTeX），可为空数组 |
| `theorems` | object[] | 是 | 见 §3 |
| `pitfalls` | string[] | 是 | ≥1 条，常见误解/原文坑 |
| `related` | string[] | 是 | 本集内已存在的卡 id，≥1 |
| `sources` | object[] | 是 | 见 §4，≥1 |
| `rights` | string | 是 | 固定 `rewritten` |
| `status` | string | 是 | `dev` / `reviewed` / `published` |
| `verification` | object | 是 | 见 §5 |
| `provenance_note` | string | 是 | 素材来源说明 |

## 3. `theorems`

```json
{"label": "原文编号或 原文未编号", "statement": "...", "proof": {"status": "complete|sketch|cited|none", "gap_note": "..."}}
```

- `proof.status` 只允许 `complete` / `sketch` / `cited` / `none`。
- `sketch` 必须给 `gap_note`（缺哪一步、为什么）。
- 原文未编号的命题写 `label: "原文未编号"`。

## 4. `sources`

```json
{"book": "...", "section": "§3.1", "pages": [22], "pdf_pages": [23],
 "quote": "逐字英文短引", "anchor": "工程文件/work/pages/p023.txt:L14-L15",
 "page_note": "印刷页 22 = PDF 页 23 = pages/p023.txt"}
```

- `quote` 必须能在对应页文本中逐字找到（连字 ﬀ/ﬁ/ﬂ、重音、减号按原样；跨行连字符断词处不要截断）。
- `anchor` 由 `tools/cardlib.py` 的 `src()` 自动生成，行号指向 `pNNN.txt`。
- 一条 source 只引一段连续文本。

## 5. `verification`

```json
{"status": "source-only", "checked_on": "2026-11-30", "checks": [], "note": "仅据原文与工程译注核对，未做外部复核"}
```

`status` 为 `reviewed` 或 `published` 时，`checks` 必须非空（至少一条可核验的检查）。

## 6. `related`

- 只能指向本集**已存在**的卡 id；新增卡后须反向补链（`tools/apply_related.py` 可辅助）。
- 语义：`related` 是“读这张卡前/后该看的卡”，不是同义词表。

## 7. 命名与批次

- slug 用英文小写连字符，语义化（如 `ramond-vertex-operators`）。
- 三批脚本：`tools/make_cards_1.py`（A 批，§1–§2.2）、`make_cards_2.py`（B 批，§2.2–§3.1）、
  `make_cards_3.py`（C 批，§3.2–§5.1）。
- 重建后须跑 `build_index.py`、`build_verification.py`、`render_md.py`。

## 8. 交付校验

```bash
python tools/card_spec_check.py --set gaiotto21 --strict
```

要求：`cards=30 hard_cards=0 warn_cards=0`。
