# sy0363 卡片规范（遵循 `04_playbook/23_资料卡制作规范_v1.0`）

> 本集 12 张卡：概念 10、猜想 1、推导 1。全部 `rights: "rewritten"`、
> `status: "dev"`、`verification.status: "source-verified"`。
> 必读上位文件：`04_playbook/23_资料卡制作规范_v1.md`（字段与闸门）、
> `04_playbook/01_数学文献翻译纪律.md`（来源分级）、仓库根 `COMPLIANCE.md`。

## 1. 文件位置

```
datasets/sy0363/
├── cards/concepts/<slug>.json
├── cards/conjectures/<slug>.json
├── cards/derivations/<slug>.json
├── index.jsonl / verification.jsonl
├── md/<slug>.md
└── taxonomy.md / MAP.md / README.md / SCHEMA.md / workflow/PRODUCTION.md
```

`<slug>` 是 `id` 最后一段，与文件名一致；id 前缀固定 `sy0363/`，
类型短名：`concept` / `conjecture` / `deriv`。

## 2. 共用字段

| 字段 | 类型 | 约束 |
|---|---|---|
| `id` | string | `sy0363/<concept\|conjecture\|deriv>/<slug>`，末段 = 文件名 |
| `type` | string | `concept` / `conjecture` / `derivation` |
| `track` | string | `§1–§2`、`§2`、`§3`、`§3–§4`、`§4`、`§5`、`§6`、`§8` |
| `title` | string | 中文短标题，不带句号 |
| `summary` | string | 1–3 句；说清“是什么 + 为什么重要” |
| `question` | string | 以 `？` 结尾，是真问题 |
| `sources` | object[] | ≥1，见 §4 |
| `related` | string[] | ≥2，必须解析到本数据集内已有 id |
| `rights` | string | 固定 `rewritten` |
| `status` | string | `dev`（本集口径；升 `reviewed` 须先过 `11_card_audit/`） |
| `verification` | object | `{status, checked_on, checks[]}` |
| `provenance_note` | string | 一句话说明加工方式 |
| `aliases` | string[] | 英文术语/记号 |

### 2.1 concept 专有

| 字段 | 约束 |
|---|---|
| `definition.text` | 自足定义；量词、适用范围前置 |
| `definition.notation` | 记号表（可空串） |
| `key_points` | ≥3 条，每条可独立核验 |
| `formulas` | ≥1 条 LaTeX，不带 `$` 包裹整行 |
| `pitfalls` | ≥1 条，写真实易错点并给依据（页码/疑点号） |

### 2.2 conjecture 专有

结构同 concept，但 `summary` 首句须含“猜想”，`theorems[].proof.status` 只能为 `none`/`cited`。

### 2.3 derivation 专有

| 字段 | 约束 |
|---|---|
| `goal` / `setup` | 自足；不给“见上文” |
| `steps` | ≥2 步，每步 `{no,text,why}`；`why` 给判据/规则 |
| `result` | 与 goal 对应 |
| `gaps` | 非空：写省略步骤或证据边界 |

## 3. 内容规则（摘要）

- 定义写清适用范围（底是否非紧、$\Gamma$ 在 $SU(2)$ 还是 $U(2)$、$n$ 的范围）。
- 定理/猜想层级与底本一致；底本未编号就写“未编号”，不造编号。
- `summary` 不写“本卡介绍……”；`pitfalls` 不写“注意仔细”。
- 公式与 `definition.notation` 用同一套符号；$x^{(j)}$ 是吹胀次数，不是幂。

## 4. sources（本集 canonical）

```json
{
  "book": "Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028）",
  "section": "§4 极小模型的分类，(4.8)",
  "pages": [14],
  "pdf_pages": [15],
  "quote": "Each such blowup shifts the self-intersection of the original curve, so after j blowups, the self-intersection will be −x(j) where:",
  "anchor": "08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_04.tex:123-128",
  "page_note": "印刷页 = PDF 页 − 1（PDF p.3 页脚为 2）；pages 为印刷页，pdf_pages 为 PDF 页。"
}
```

- `pages` 必须覆盖本卡自己的定义/陈述；证明别页时写进 `theorems[].source`。
- `anchor` 指向中译源码 `源码/sections/chunk_NN.tex` 的确切行区间，须落在文件内。
- 引文不得把转述放进引号；公式用 `formulas`，不塞引文。

## 5. 校验

```bash
cd datasets/sy0363/tools && python make_cards.py --check
python tools/card_spec_check.py --set sy0363 --strict
```

本集验收：hard = 0、warn = 0（`--strict`）。
