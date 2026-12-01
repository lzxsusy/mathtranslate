# fg20 卡片 schema

本集遵循 [`04_playbook/23_资料卡制作规范_v1.md`](../../04_playbook/23_资料卡制作规范_v1.md) v1.0；此处只记本集的局部约定，冲突时以规范为准。

## id 与路径

| `type` | 目录 | id 短名 | 例 |
|---|---|---|---|
| `concept` | `cards/concepts/` | `concept` | `fg20/concept/junction-vertex-algebra` |
| `conjecture` | `cards/conjectures/` | `conjecture` | `fg20/conjecture/qgl-functors` |
| `derivation` | `cards/derivations/` | `deriv` | `fg20/deriv/kernel-construction` |
| `example` | `cards/examples/` | `example` | `fg20/example/u1` |
| `correction` | `cards/corrections/` | `correction` | `fg20/correction/missing-parens` |
| `remark` | `cards/remarks/` | `remark` | `fg20/remark/errata-index` |

文件名（slug）全小写 kebab-case、ASCII；`id` 末段与文件名一致。

## 通用字段

`id` `type` `track` `track_name` `title` `summary` `question` `sources` `related` `rights` `status`；
推荐 `aliases` `provenance_note`。

- `rights` 统一 `rewritten`（据底本重写，不复制译文段）；
- `status` 首次入库 `dev`：逐卡对过 E1 原文（页码/引文），但未走双盲复核；
- `track`：`A` 框架与接合顶点代数（§1–§2）、`B` 量子对偶与函子（§3–§4）、`C` 核与构造（§5–§6）、`D` 具体理论（§7–§9）、`E` 其他核与展望（§10–§11）。

## 出处（sources）

```json
{
  "book": "Frenkel–Gaiotto, Quantum Langlands dualities…, arXiv:1805.00203v2（CNTP 14 (2020) 199–313）",
  "section": "§2.3",
  "pages": [10, 11],
  "anchor": "原文/pages/p010.txt（§2.3 段 2）；源码/chunks/ch03.tex:L30-L48",
  "quote": "……逐字英文原文……"
}
```

- `pages` 是**原文印刷页**（与 `原文/pages/pNNN.txt` 的文件号一致，非中译本页）。
- `quote` 必须逐字取自 `pNNN.txt`；跨行省略用 `……`。
- 中文页若需引用，写进 `provenance_note`（「中译本 p.X」），不混进 `pages`。

## 分 type 附加字段

- `concept` / `conjecture`：`definition{text,notation}`、`key_points`(≥3)、`formulas`、`theorems`、`pitfalls`(≥1)。猜想类 `proof.status` 只能 `none`/`cited`。
- `derivation`：`goal`、`setup`、`steps`(≥2)、`result`、`gaps`。
- `example`：`setup`、`computation`、`result`、`check`、`concept_refs`。
- `correction`：`location`、`original`、`corrected`、`why`、`note`、`affected`。
- `remark`：`statement`、`why`。

## 自检

```bash
python tools/card_spec_check.py --set fg20 --strict
python tools/ds_lint.py
```
