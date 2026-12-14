# 几何 Langlands 猜想 V 资料卡规范（glc5 SCHEMA v1）

一卡一 JSON，UTF-8，缩进 2，`ensure_ascii=False`。沿用 [`../glc4/SCHEMA.md`](../glc4/SCHEMA.md) v1，只改三处：`id` 前缀、`track` 枚举、底本标识（arXiv:2409.09856）。

## 1. 概念卡必填字段

| 字段 | 类型 | 约束 |
| --- | --- | --- |
| `id` | string | `glc5/concept/<slug>`，slug 小写连字符 |
| `type` | string | `concept`（本集统一用概念卡；字段仍按通用规范） |
| `track` | string | `A B C D` 之一（见 §2） |
| `title` | string | 中文标题，可含公式 |
| `aliases` | string[] | ≥1，含英文名与原文编号 |
| `quote` | string | **底本（arXiv:2409.09856）英文逐字单行，12–120 字符；须能在 `sources[0].pages[0]` 的文本层里逐字找到** |
| `summary` | string | ≤120 汉字 |
| `question` | string | 以问号结尾 |
| `definition.text` / `.notation` | string | 定义正文与记号 |
| `key_points` | string[] | ≥3 |
| `formulas` | string[] | ≥1 |
| `theorems` | object[] | `name`、`statement`、`proof{status,steps[],gap_note}`、`source`；`proof.status` 只用 `complete` / `sketch`（引用型结果记 `sketch` 并在 `gap_note` 注明出处） |
| `pitfalls` | string[] | ≥1 |
| `related` | string[] | ≥2，本集内可解析的 `id` |
| `sources` | object[] | ≥1，见 §3 |
| `rights` | string | 固定 `"rewritten"` |
| `status` | string | `draft` / `reviewed` / `published` |
| `verification` | object | 见 §4 |

## 2. track 划分（本集专用）

| track | 含义 | 覆盖内容 |
| --- | --- | --- |
| A | 总览与归约 | §0 引言、§1 提要、§2 换群归约、§3 低亏格 |
| B | 基本群与稳定丛几何 | §4 基本群、§7 几何证明、附录 A 稳定性 |
| C | 核心证明与中心作用 | §5 中心、真空 Poincaré、$A_{G,\mathrm{irred}}$、§5.5 主证明；§6 真空 Poincaré 计算 |
| D | 2-Fourier–Mukai 工具 | §8.1–§8.11 |

## 3. sources[] 字段

`book`（固定 `Gaitsgory–Raskin, GLC V (arXiv:2409.09856v3, 62 pp.)`）、
`section`（节号）、`pages`（印刷页 = PDF 页）、`pdf_pages`（同）、`anchor`（如 `源码/chunks/ch06.tex`）。
`pages` 与 `pdf_pages` 长度必须一致；**`pages[0]` 必须是 `quote` 所在页**。

## 4. verification（本集口径）

```json
"verification": {"status": "source-only", "checked_on": "2026-12-14",
  "checks": [{"source": "原文", "entry": "§5.5", "asserts": "卡内哪条断言", "verdict": "match"}]}
```

## 5. 数学写作规则

1. 只用 MathJax 标准宏，**禁止译本宏**（`\Bun`、`\LS`、`\Dmod`、`\IndCoh`、`\Op`、`\KL`、`\Ran`、`\Rep`、`\Sph`、`\Whit`、`\Eis`、`\Poinc`、`\BL`、`\CA`、`\CL`、`\CM`、`\CK`、`\Spec` 等一律展开）。
2. 对偶群统一写 `${}^LG$`；原文用带帽记号处写作 `\check G`，并在 `notation` 说明一次。
3. 中文全角标点；公式内英文标点。不写“显然”“易见”。
4. 编号必须能在 `源码/main.aux` 或 `pdftext` 的 `Theorem/Proposition/Lemma` 行首找到；外部文献编号列在 `tools/audit_numbers.py` 的 `EXTERNAL` 里。

## 6. 校验

```bash
PYTHONIOENCODING=utf-8 python tools/lint_glc5.py --build
PYTHONIOENCODING=utf-8 python tools/check_quotes.py
PYTHONIOENCODING=utf-8 python tools/audit_numbers.py
```

**三项均 0 error 才允许入库。**
