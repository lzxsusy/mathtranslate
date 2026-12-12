# sy0144 · 卡片字段规范

本集卡片是 `datasets/` 下的机器可读资料卡，遵循 `04_playbook/23_资料卡制作规范_v1.md` 与仓库根 `tools/card_spec_check.py --strict`；本文件只写本集的补充口径。

## 文件与命名

- 路径：`cards/concepts/<slug>.json`、`cards/derivations/<slug>.json`、`cards/corrections/<slug>.json`
- `id`：`sy0144/<type 短名>/<slug>`，与路径一致。
- 编码 UTF-8（无 BOM），LF 换行，2 空格缩进（本集用 1 空格），单卡 ≤ 12 KB。
- 每张卡由 `tools/make_cards.py` 生成；**手改 JSON 会被下一次生成覆盖**。

## 通用字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | 见上 |
| `type` | 是 | `concept` / `derivation` / `correction` |
| `track` | 是 | 所属节，如 `§2.7 主定理 2.7.1` |
| `title` | 是 | 中文短标题（≤ 20 字） |
| `aliases` | 推荐 | 英文名、记号、常见别译（≤ 8 条） |
| `summary` | 是 | 1–3 句，电梯陈述 |
| `question` | 是 | 这张卡回答的真问题 |
| `definition` | concept 必填 | `{text, notation}` |
| `goal` / `setup` / `steps` / `result` / `gaps` | derivation 必填 | 步骤 ≥2，每步有 `why` |
| `location` / `original` / `corrected` / `why` / `note` | correction 必填 | `original`/`corrected` 逐字 |
| `key_points` | 是 | ≥3 条，每条可独立核验 |
| `formulas` | 推荐 | 可独立编译的 LaTeX 串（不带 `$`） |
| `theorems` | 按需 | `{name, kind, statement, proof{status,steps,gap_note}, source}` |
| `pitfalls` | 是 | ≥1 条，写真实易错点 |
| `related` | 是 | 至少 1 条本集卡 id |
| `sources` | 是 | 见下 |
| `rights` | 是 | 一律 `rewritten` |
| `status` | 是 | `dev` / `reviewed`（本集不设 `published`） |
| `verification` | 是 | `{status, checked_on, checks[]}` |

## sources[]

```json
{
  "book": "Raskin, W-algebras and Whittaker categories, arXiv:1611.04937v1 (2016)",
  "section": "§2.7 Formulation of the main result",
  "pages": [16],
  "quote": "the functor ι^!_{n,m} admits a left adjoint",
  "anchor": "源码/chunks/c05.tex:L76-L99（\\label{t:!-avg}）"
}
```

- `pages`：底本印刷页（= PDF 页，偏移 0）。
- `quote`：英文逐字原文；**不得转述**。公式用 `$...$`，从 TeX 源抄，不从文本层抄。
- `anchor`：中译注本行区间，`\label` 定位优先。

## 校验

```bash
python tools/card_spec_check.py --set sy0144 --strict
python datasets/sy0144/tools/gen_index.py --check
```
