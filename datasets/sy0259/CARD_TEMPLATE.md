# SY02-59 资料卡模板（照 `tools/card_spec_check.py --strict`）

文件写到 `datasets/sy0259/cards/<type>/<slug>.json`，UTF-8，`ensure_ascii=False` 风格。

## concept

```json
{
  "id": "sy0259/concept/prestack",
  "type": "concept",
  "track": "§1.1 预叠",
  "title": "预叠（prestack）",
  "aliases": ["prestack", "预叠"],
  "summary": "一句话：预叠是……",
  "question": "为什么需要预叠而不是直接取函子？",
  "definition": {
    "text": "中文定义，术语首次出现括注英文。",
    "notation": "$\\PreStk:=\\Fun(\\DGScha^{\\op},\\infty\\mathrm{-Grpd})$"
  },
  "key_points": ["要点一", "要点二", "要点三"],
  "formulas": ["$\\PreStk_{/S}:=...$"],
  "intuition": "几何直觉，可选",
  "pitfalls": ["易错点，可选"],
  "related": ["sy0259/concept/n-coconnective", "sy0259/theorem/lem-1-2-3"],
  "sources": [{
    "book": "Gaitsgory, Notes on Geometric Langlands: Stacks (2012-08-16)",
    "section": "1.1",
    "pages": [1],
    "pdf_pages": [1],
    "unit_id": "LG-SY02-59-C-0001",
    "quote": "逐字英文原文（从页文字层复制，可跨句，不要改写）",
    "anchor": "08_source_code/SY02-59_几何Langlands笔记栈/源码/chunks/s01.tex"
  }],
  "rights": "rewritten",
  "status": "draft",
  "verification": {"quote_verified": true, "terms_checked": true, "formulas_checked": true},
  "provenance_note": "原文 p.1；中文为译注改写，非逐句对照。"
}
```

## theorem

在 concept 基础上加：

```json
"theorems": [{
  "name": "引理 1.2.3",
  "statement": "中文陈述（公式可保留 LaTeX）。",
  "proof": {"status": "complete", "idea": "证明思路两三句；sketch 时给 gap_note"}
}]
```

`proof.status` ∈ `complete|sketch|cited|none`；`sketch` 必须带 `gap_note`。

## derivation

```json
{
  "id": "sy0259/derivation/convergence-nilpotent-thickening",
  "type": "derivation",
  "track": "§1.2 收敛性",
  "title": "用幂零加厚检验收敛",
  "summary": "……",
  "question": "……",
  "goal": "要证什么",
  "setup": ["记号与假设"],
  "steps": [{"step": "第一步", "detail": "……"}, {"step": "第二步", "detail": "……"}],
  "result": "结论",
  "gaps": ["跳步或未证之处"],
  "related": ["sy0259/theorem/lem-1-2-3"],
  "sources": [ /* 同上，unit_id 用 D-000x */ ],
  "rights": "rewritten",
  "status": "draft",
  "verification": {"quote_verified": true, "terms_checked": true, "formulas_checked": true},
  "provenance_note": "……"
}
```

## 硬规则

1. `quote` 必须能在 `工程文件/work/src/sNN.txt` 对应 `===== PAGE n =====` 段里逐字找到（去掉行末连字符、空白折叠后）。**不准改写、不准拼接不同页的句子**。找不到就换一句、换页。
2. `pages` 与 `pdf_pages` 都写 PDF 页序整数列表，两者相同。
3. `unit_id` 用 PLAN.md 分配的号，一处一个。
4. `related` 只能引用 PLAN.md 里 36 个 id 之一，不能自造。
5. 术语用 `工程文件/work/glossary.tsv`：stack=叠、prestack=预叠、DG scheme=DG 概形、Artin stack=Artin 叠、fpppf 不译；禁用 概型/预栈/概式/单幂等。
6. 中文陈述要能独立读懂；公式保留 LaTeX，$…$ 内不要中文标点。
7. `status` 一律 `draft`，`rights` 一律 `rewritten`。
