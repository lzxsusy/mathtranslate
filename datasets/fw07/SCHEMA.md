# fw07 卡 schema

## 底本与页码

- 底本：Frenkel–Witten, *Geometric Endoscopy and Mirror Symmetry*, arXiv:0710.5939v3，130 页。
- 原书 PDF 页 = 印刷页；正文 p.3–127，参考文献 p.127–130。
- 卡 `sources[].pages` 用原书页；`anchor` 指向 `源码/sections/*.tex:Lx-Ly`。
- 中译 PDF 99 页，不与原书页一一对应；卡里不写 `pdf_pages`，避免误用。

## 必填字段

```json
{
  "id": "fw07/concept/<slug>",
  "type": "concept",
  "track": "§N.M",
  "title": "中文短标题",
  "aliases": ["English", "原文编号"],
  "summary": "1–3 句：是什么 + 为什么重要。",
  "question": "这张卡回答的具体问题？",
  "definition": {"text": "设……。定义……。", "notation": "$X$：……；$G$：……"},
  "key_points": ["可核事实一。", "可核事实二。", "可核事实三。"],
  "formulas": ["$...$"],
  "theorems": [{"name": "原文编号或“原文未编号”", "statement": "……",
                "proof": {"status": "cited", "gap_note": "……"},
                "source": "§N.M / 原书 p.XX"}],
  "pitfalls": ["常见误读：……（依据：原书 p.XX）。"],
  "related": ["fw07/concept/<slug>"],
  "sources": [{"book": "Frenkel–Witten, ... (2008)", "section": "§N.M",
               "pages": [XX], "quote": "", "quote_zh": "……",
               "anchor": "源码/sections/sNN.tex:Lx-Ly"}],
  "rights": "rewritten",
  "status": "dev",
  "verification": {"status": "source-only", "checked_on": "2026-12-05",
                   "checks": [], "note": "仅据中译注本与工程审校报告"},
  "provenance_note": "据……重写"
}
```

- `key_points` ≥3；`pitfalls` ≥1；`sources` ≥1，含 `section` + `pages` + `anchor`。
- `related` 必须是真实存在的 `fw07/concept/...`，不写自指。
- `theorems[].proof.status` 只用 `complete/sketch/cited/none`；`sketch` 必须有 `gap_note`。
- 卡 ≤ 12 KB；LaTeX 用单反斜杠即可（JSON 会自动转义）。

## 本批 16 张

`geometric-langlands-mirror-symmetry`、`geometric-endoscopy`、`fractional-brane`、`endoscopic-splitting`、`hitchin-fibration`、`spectral-cover`、`baa-to-d-module`、`hecke-eigensheaf`、`fractional-hecke-eigensheaf`、`classical-endoscopy`、`stabilization`、`ngos-support-theorem`、`sl2-l-packets`、`gerbe-twisting`、`t-hooft-hecke-duality`、`eigenbrane`。

> 注：上面列了 16 个 slug；生成器实际写 16 张，`cards/concepts/` 已全部落盘。

## 交付

```bash
python datasets/fw07/tools/make_cards.py
python datasets/fw07/tools/build_index.py
python tools/card_spec_check.py --set fw07 --strict
```
