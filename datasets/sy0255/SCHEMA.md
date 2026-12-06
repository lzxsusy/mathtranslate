# sy0255 · 卡片字段规范

本集卡片遵循 `04_playbook/23_资料卡制作规范_v1.md` 与仓库根 `tools/card_spec_check.py --strict`；本文件只写本集补充口径。

## 文件与命名

- 路径：`cards/<type>/<slug>.json`，`type` ∈ `concept` / `derivation` / `correction`。
- `id`：`sy0255/<type>/<slug>`，必须与路径一致（`card_spec_check` 核 `id` 末段 = 文件名）。
- 编码 UTF-8（无 BOM），LF 换行，2 空格缩进，单卡 ≤ 12 KB。

## 通用字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | 见上 |
| `type` | 是 | `concept` / `derivation` / `correction` |
| `track` | 是 | 所属节，如 `§3 陈述` `§6 抛物诱导` |
| `title` | 是 | 中文标题，20 字以内 |
| `aliases` | 是 | 英文原词、通行异名 |
| `summary` | 是 | ≤160 字，只陈述原文有的内容 |
| `question` | 是 | 这张卡回答的问题，一句话 |
| `definition.text` | 概念卡必填 | 中文定义/刻画 |
| `key_points` | 概念卡必填 | 3–6 条，每条一个可核事实 |
| `formulas` | 否 | LaTeX 源码字符串数组（不带 `$`） |
| `theorems` | 否 | 见下 |
| `pitfalls` | 否 | 最易错处，1–2 条 |
| `related` | 是 | ≥1 条本集 id；必须真实存在 |
| `sources` | 是 | 见下，至少 1 条 |
| `rights` | 是 | 一律 `rewritten`（译述+改写，不复制原文成段） |
| `status` | 是 | `reviewed`（经 sources 逐字核对 + 至少 1 条外核）或 `draft` |
| `verification` | 是 | 见下 |

## sources[]

```json
{
  "book": "Gaitsgory, Outline of the proof of the geometric Langlands conjecture for GL(2), Astérisque 370 (2015), arXiv:1302.2506v3",
  "section": "§3 陈述（原文 p28）",
  "pages": [28],
  "pdf_pages": [28],
  "quote": "英文原文逐字（≤300 字符，允许 … 省略）",
  "anchor": "08_source_code/SY02-55_几何Langlands猜想GL2证明纲要/源码/chunks/s04.tex:L31-L37"
}
```

- `pages`/`pdf_pages` 都写 PDF 页序 1–95，两者相等，不写 `page_note`。
- `quote` 必须与 PDF 文本层逐字一致（`工程文件/work/src/pdfpage/pNNN.txt`）；文本层把公式压平时换一句不含公式的。
- `anchor` 必须能机械解析：`<仓库相对路径>:L起-L止`，指向译稿中含该句的段落。

## theorems[]

```json
{
  "name": "定理 1.1",
  "kind": "theorem",
  "statement": "中文陈述，量词、方向、适用范围必须与原文一致",
  "proof": {"status": "cited", "steps": [], "gap_note": ""},
  "source": "Gaitsgory p.28；证明见 §6"
}
```

- `kind`：`theorem` / `proposition` / `corollary` / `lemma` / `definition` / `remark`，与底本层级一致。
  底本的 `Quasi-Theorem / Quasi-Lemma / Quasi-Proposition` 记 `kind: "theorem"` 并在 `name` 写「拟定理 N.N.N」；`Corollary-of-Conjecture` 记 `kind: "conjecture"`，`name` 写「推论的猜想 N.N.N」。
- `proof.status` 只用 `complete` / `sketch` / `cited` / `none`；`sketch` 时 `gap_note` 非空。本文是纲要，绝大多数证明是 `cited` 或 `sketch`。

## verification

```json
{
  "status": "checked",
  "checked_on": "2026-12-06",
  "checks": [
    {"entry": "底本 PDF 第 28 页", "url": "https://arxiv.org/pdf/1302.2506v3#page=28",
     "asserts": "p.28 逐字含 quote 所述陈述", "verdict": "supports"},
    {"entry": "底本 TeX 源码", "url": "https://arxiv.org/e-print/1302.2506",
     "asserts": "源码第 2531–2560 行为 §3 开头", "verdict": "supports"},
    {"entry": "原始论文（E2）", "url": "https://arxiv.org/abs/1201.6343",
     "asserts": "奇异支撑理论出自 Arinkin–Gaitsgory", "verdict": "supports"}
  ]
}
```

- 每卡 ≥3 条 check，至少一条 E1（底本页）、一条 E2（文中引用的原始论文/nLab/Stacks）。
- `verdict` ∈ `supports` / `partial` / `unverified` / `contradicts` / `not_applicable`；`partial` 在 `asserts` 写清只支持哪一半。

## 生成与校验

```bash
python datasets/sy0255/tools/gen_index.py --check
python tools/card_spec_check.py --set sy0255 --strict
```
