# sy02131 卡片字段与校验口径

字段规范沿用 `datasets/sy0255/SCHEMA.md`，本节只记本集特有的差异与校验命令。

## 通用字段

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `id` | 是 | `sy02131/<type>/<slug>`；`type ∈ {concept, theorem, derivation, correction}` |
| `type` | 是 | 同上 |
| `track` | 是 | 所属章节（如 `§1 导引`、`§5 圈群的扭共轭类`） |
| `title` | 是 | 中文标题 |
| `aliases` | 建议 | 英文名、底本编号、检索别名 |
| `summary` | 是 | 中文陈述/摘要 |
| `question` | 是 | 这张卡回答的问题 |
| `key_points` | 是 | ≥3 条要点 |
| `related` | 是 | 其它卡的 `id`；不得断链 |
| `sources` | 是 | 见下 |
| `provenance_note` | 建议 | 出处说明 |
| `rights` | 是 | `rewritten`（本集统一为改写，不逐字复制底本段落） |
| `status` | 是 | `reviewed`（本集全部人工复核过） |
| `verification` | 是 | `{status, checked_on, checks[]}`，checks 每项 `{entry, url, asserts, verdict}` |

## sources

```json
{"book": "Li, Nadler, Uniformization of semistable bundles on elliptic curves, arXiv:1510.08762v4 (44 pp.)",
 "section": "定理 1.1（原文 p3）",
 "pages": [3],
 "pdf_pages": [3],
 "quote": "逐字英文引文",
 "anchor": "08_source_code/SY02-131_…/源码/chunks/s01.tex:120"}
```

- `quote` 必须是底本 PDF 文本层的逐字子串；核验时先做连字归一（ﬁ ﬂ ﬀ ﬃ ﬄ）与 NFKC，再折叠空白。
- `anchor` 必须落在该页 `\srcpage{n}` 窗口内；第 1 页无前页锚点时，指向 `源码/chunks/s01.tex:1` 视为合法。

## 各类型附加字段

- `concept`：`definition.text`
- `theorem`：`theorems[]`，每项 `{name, kind, source, statement, proof:{status, steps[], gap_note}}`；`proof.status ∈ {complete, sketch, cited, none}`，`sketch` 必须有 `gap_note`
- `derivation`：`goal, setup, steps[{statement, detail}], result, gaps[], pitfalls[]`
- `correction`：`location, original, corrected, why, note`（本集 2 张：注 5.39 的 `Corollary` 应为「命题 6.10」、命题 6.10 引理区内 `Proposition` 应为「定理 5.40」）

## 校验

```bash
python 08_source_code/SY02-131_椭圆曲线上半稳定丛的均匀化（Li–Nadler）/工程文件/tools/qa_quote_check.py
python tools/card_spec_check.py --set sy02131 --strict
```

验收：`qa_quote_check` 失败 0 条；`card_spec_check --strict` hard 0 / warn 0。
