# 几何 Langlands 猜想 II 资料卡规范（glc2 SCHEMA v1）

一卡一 JSON，UTF-8，缩进 2，`ensure_ascii=False`。本规范沿用 [`../glc1/SCHEMA.md`](../glc1/SCHEMA.md) v1，
只改三处：`id` 前缀、`track` 枚举、以及**新增必填 `quote`（底本英文逐字，≤120 字符）**。

## 1. 概念卡必填字段

| 字段 | 类型 | 约束 |
| --- | --- | --- |
| `id` | string | `glc2/concept/<slug>`，slug 小写连字符 |
| `type` | string | `"concept"` |
| `track` | string | `A B C D E F` 之一（见 §2） |
| `title` | string | 中文标题，可含公式 |
| `aliases` | string[] | ≥1，含英文名与原文编号 |
| `quote` | string | **底本（arXiv:2405.03648）英文逐字单行，12–120 字符；须能在 `sources[0].pages[0]` 的文本层里逐字找到**（`tools/check_quotes.py` 校验） |
| `summary` | string | ≤120 汉字，一句话说清"是什么/为什么重要" |
| `question` | string | 以问号结尾 |
| `definition.text` | string | 定义正文；数学用 `$...$` / `$$...$$` |
| `definition.notation` | string | 记号说明 |
| `key_points` | string[] | ≥3，每条一个独立断言 |
| `formulas` | string[] | ≥1，关键公式 |
| `theorems` | object[] | `name`、`statement`、`proof{status,steps[],gap_note}`、`source`；纯定义卡可为空 |
| `pitfalls` | string[] | ≥1，常见错误 |
| `related` | string[] | ≥2，本集内可解析的 `id` |
| `sources` | object[] | ≥1，见 §3 |
| `rights` | string | 固定 `"rewritten"` |
| `status` | string | `draft` / `reviewed` / `published` |
| `verification` | object | 见 §4 |

## 2. track 划分（本集专用）

| track | 含义 | 覆盖内容 |
| --- | --- | --- |
| A | 局部输入 | 几何 Satake、Casselman–Shalika、Kac–Moody 模、KL 范畴（§2–§3） |
| B | opers 与 IndCoh | 无单值性 opers、无限型归纳凝聚层、分解模型（§4–§5） |
| C | Feigin–Frenkel 与 FLE | FF 同构、opers 的诞生、临界 FLE、缓增商、对偶相容（§6–§10） |
| D | 全局化 | Whittaker 系数、Poincaré 函子、Kac–Moody 局部化（§11–§12、§14–§16） |
| E | 有单位性 | 局部到整体函子、松弛/严格有单位、附录 §23/§28/§29 |
| F | 主定理与 Hecke 特征 | Hecke 特征性质、谱 Poincaré、Langlands 函子、主定理（§17–§20） |

## 3. sources[] 字段

`book`（固定 `Arinkin–Beraldo–Chen–Faergeman–Gaitsgory–Lin–Raskin–Rozenblyum, GLC II (arXiv:2405.03648v3)`）、
`section`（节号）、`pages`（印刷页 = PDF 页）、`pdf_pages`（同）、`anchor`（如 `源码/chunks/ch07.tex（定理 7.1）`）。
`pages` 与 `pdf_pages` 长度必须一致；**`pages[0]` 必须是 `quote` 所在页**。

## 4. verification（本集口径）

```json
"verification": {
  "status": "source-only",
  "checked_on": "2026-12-10",
  "checks": [{"source": "原文", "entry": "§7", "asserts": "卡内哪条断言", "verdict": "match"}]
}
```

- 本集以原文为准，默认 `source-only`；首批一律 `reviewed` + `source-only`。
- `published` 必须 `external-confirmed`，本批不设 `published`。

## 5. 数学写作规则

1. 行内 `$...$`、行间 `$$...$$`；只用 MathJax 标准宏，不得出现译本宏（`\Bun`、`\cG`、`\Dmod`、`\IndCoh`、`\Op`、`\KL`、`\FLE`、`\Loc`、`\Poinc`、`\fl`、`\Ran`、`\Rep`、`\Sph`、`\Whit` 等一律展开）。
2. $\check G$ 在卡内统一写 ${}^LG$；$\Op^{\mathrm{mf}}$ = monodromy-free opers，$\Op^{\mathrm{mer}}$ = meromorphic opers。
3. 引用原文编号写「定理 7.1」「注 2.3.5」，页码写「p.16」。
4. 中文全角标点；公式内英文标点。不写"显然""易见"。
5. 不做超出原文的推广；原文标为"新结果"的必须保留标注。

## 6. 校验

```bash
PYTHONIOENCODING=utf-8 python tools/lint_glc2.py          # 字段与宏
PYTHONIOENCODING=utf-8 python tools/lint_glc2.py --build  # 重建 index/verification
PYTHONIOENCODING=utf-8 python tools/check_quotes.py       # quote 逐字回查底本页
```

**三项均 0 error 才允许入库。**
