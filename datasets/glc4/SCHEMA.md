# 几何 Langlands 猜想 IV 资料卡规范（glc4 SCHEMA v1）

一卡一 JSON，UTF-8，缩进 2，`ensure_ascii=False`。本规范沿用 [`../glc3/SCHEMA.md`](../glc3/SCHEMA.md) v1，
只改三处：`id` 前缀、`track` 枚举、底本标识（arXiv:2409.08670）。

## 1. 概念卡必填字段

| 字段 | 类型 | 约束 |
| --- | --- | --- |
| `id` | string | `glc4/concept/<slug>`，slug 小写连字符 |
| `type` | string | `"concept"` |
| `track` | string | `A B C D` 之一（见 §2） |
| `title` | string | 中文标题，可含公式 |
| `aliases` | string[] | ≥1，含英文名与原文编号 |
| `quote` | string | **底本（arXiv:2409.08670）英文逐字单行，12–120 字符；须能在 `sources[0].pages[0]` 的文本层里逐字找到** |
| `summary` | string | ≤120 汉字 |
| `question` | string | 以问号结尾 |
| `definition.text` / `.notation` | string | 定义正文与记号 |
| `key_points` | string[] | ≥3 |
| `formulas` | string[] | ≥1 |
| `theorems` | object[] | `name`、`statement`、`proof{status,steps[],gap_note}`、`source` |
| `pitfalls` | string[] | ≥1 |
| `related` | string[] | ≥2，本集内可解析的 `id` |
| `sources` | object[] | ≥1，见 §3 |
| `rights` | string | 固定 `"rewritten"` |
| `status` | string | `draft` / `reviewed` / `published` |
| `verification` | object | 见 §4 |

## 2. track 划分（本集专用）

| track | 含义 | 覆盖内容 |
| --- | --- | --- |
| A | Langlands 函子与左伴随 | §1 引言、§2 Langlands 函子回顾、§3 左伴随作为对偶 |
| B | 右伴随作为对偶 | §4 右伴随、§5 不可约部分的表达式 |
| C | 证明 I | §6 up/down opers、§7 ind/oblv |
| D | 证明 II | §8–§9 Ran 嵌入、相对版本 |

## 3. sources[] 字段

`book`（固定 `Arinkin–Beraldo–Chen–Faergeman–Gaitsgory–Lin–Raskin–Rozenblyum, GLC IV (arXiv:2409.08670)`）、
`section`（节号）、`pages`（印刷页 = PDF 页）、`pdf_pages`（同）、`anchor`（如 `源码/chunks/ch03.tex（定理 3.2.1）`）。
`pages` 与 `pdf_pages` 长度必须一致；**`pages[0]` 必须是 `quote` 所在页**。

## 4. verification（本集口径）

```json
"verification": {"status": "source-only", "checked_on": "2026-12-12",
  "checks": [{"source": "原文", "entry": "§3.2", "asserts": "卡内哪条断言", "verdict": "match"}]}
```

## 5. 数学写作规则

1. 只用 MathJax 标准宏，**禁止译本宏**（`\Bun`、`\cG`、`\Dmod`、`\IndCoh`、`\Op`、`\KL`、`\Ran`、`\Rep`、`\Sph`、`\Whit`、`\Eis`、`\CT`、`\BL`、`\CA`、`\Mir`、`\fl`、`\semiinf` 等一律展开）。
2. 对偶群统一写 `${}^LG$`；原文用带帽记号时在 `notation` 说明一次。
3. 中文全角标点；公式内英文标点。不写“显然”“易见”。
4. 编号必须能在 `源码/main.aux` 或 `pdftext` 的 `Theorem/Proposition/Lemma` 行首找到。

## 6. 校验

```bash
PYTHONIOENCODING=utf-8 python tools/lint_glc4.py --build
PYTHONIOENCODING=utf-8 python tools/check_quotes.py
PYTHONIOENCODING=utf-8 python tools/audit_numbers.py
```

**三项均 0 error 才允许入库。**
