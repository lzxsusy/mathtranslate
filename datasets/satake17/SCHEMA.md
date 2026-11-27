# 资料卡 JSON 规范（satake17 v1）

本包所有卡都是**一卡一 JSON**：UTF-8、缩进 2 空格、`ensure_ascii=False`（中文与公式直接写）；文件名 = `id` 最后一段 + `.json`。三类卡共用 `id/type/title/aliases/track/summary/question/pitfalls/related/sources/rights/status/provenance_note`。

- id 前缀：`satake17/concept/<slug>`、`satake17/deriv/<slug>`、`satake17/correction/<slug>`，`slug` 只用小写字母、数字与连字符。
- 来源字母（`sources[].text`）：`A` = 底本 *Fall 2017 Geometric Satake Seminar*（Arun Debray 记录，2017-12-16，印刷页 1–38）；`B` = 本库译注与 whitelist（nLab / Stacks Project / 原始文献）；`C` = 外部文献或本库其他工程（SY02-17、SY02-48）。
- `pages` 一律写**印刷页**（1–38，与 PDF 页相同），两个整数，`1 ≤ pages[0] ≤ pages[1] ≤ 38`。
- `anchor` 形如 `A p.4`、`A p.34 · 定理 12.12`；`quote` 必须与原文逐字一致（保留 `ﬁ` 等连字符），用于回原文核对。

## 轨道

| 轨道 | 含义 |
| --- | --- |
| `O` | 总览与主定理（§1、§10 的范畴定义） |
| `A` | 经典 Satake 与 Bruhat–Tits 树（§2） |
| `B` | 仿射 Grassmann 簇（§3–§4） |
| `C` | 反常层、导出范畴与分解定理（§5–§8） |
| `D` | Tannakian 重构（§7、§9） |
| `E` | 卷积与对称幺半（§10–§11） |
| `F` | 证明与 Mirković–Vilonen（§12） |
| `G` | 物理、Hecke 算子与导出 Satake（§13） |

## 概念卡

```json
{
  "id": "satake17/concept/geometric-satake",
  "type": "concept",
  "title": "几何 Satake 定理",
  "aliases": ["geometric Satake theorem"],
  "track": "O",
  "summary": "……（3–5 句）",
  "question": "……？",
  "definition": {"text": "……", "notation": "……"},
  "key_points": ["……", "……", "……"],
  "formulas": ["……"],
  "theorems": [
    {
      "name": "几何 Satake（定理 1.1）",
      "statement": "……",
      "proof": {"status": "complete|sketch|cited|none", "steps": [{"no": 1, "text": "……", "why": "……"}], "gap_note": "……"},
      "source": "A p.1"
    }
  ],
  "pitfalls": ["……"],
  "related": ["satake17/concept/satake-category"],
  "sources": [{"text": "A", "section": "§1", "pages": [1, 2], "anchor": "A p.1 · 定理 1.1", "quote": "……"}],
  "rights": "rewritten",
  "status": "dev",
  "provenance_note": "……"
}
```

- `summary` 3–5 句：是什么、为什么重要、在全书哪一步被用。
- `key_points` ≥3 条、`formulas` ≥1 条、`pitfalls` ≥1 条、`related` 非空。
- `theorems[].proof.status`：`complete` 需 ≥2 步且每步 `text`/`why`；`sketch` 与 `cited` 必须写 `gap_note`（`cited` 说明去哪找证明）。
- `pitfalls` 写**容易读错的具体位置**（符号、命名、适用范围、底本笔误），不写「很重要」。

## 推导卡

```json
{
  "id": "satake17/deriv/mv-homology",
  "type": "derivation",
  "title": "Mirković–Vilonen：$H^\\bullet_c(S_\\nu;IC_\\mu)$ 的集中与分支计数",
  "track": "F",
  "summary": "……",
  "question": "……？",
  "goal": "这条推导要证什么（一句话）",
  "setup": ["已知前提 1", "已知前提 2"],
  "steps": [
    {"no": 1, "text": "……", "why": "……", "locator": "A p.34", "provenance": "A"}
  ],
  "result": "结论一句话",
  "gaps": ["原文省略的步 / 我们没补的步"],
  "pitfalls": ["……"],
  "related": ["satake17/concept/mirkovic-vilonen"],
  "sources": [{"text": "A", "section": "§12", "pages": [34, 34], "anchor": "A p.34 · 定理 12.12", "quote": "……"}],
  "rights": "rewritten",
  "status": "dev",
  "provenance_note": "……"
}
```

- `setup` ≥1 条；`steps` ≥3 步，每步 `text/why/locator/provenance` 齐全；`provenance ∈ {A,B,C}`：`A` = 原文写了，`B` = 原文暗示、我们补的中间步，`C` = 我们的判断。
- 任意一步非 `A` 时，`gaps` 至少一条，点名「哪一步是补的、凭什么这样补」。
- `why` 写「为什么这一步成立」，不写「这一步在做什么」。

## 勘误卡

```json
{
  "id": "satake17/correction/uniformizer-p",
  "type": "correction",
  "title": "p.3：素元印成 $p$",
  "track": "A",
  "summary": "……",
  "question": "……？",
  "location": "p.3 · §2 第 2 段",
  "original": "……原文英文逐字……",
  "corrected": "……应为……",
  "why": "……依据（同页上下文 / 定义 / 数学一致性）……",
  "note": "……译文如何处理、是否影响卡片……",
  "related": ["satake17/concept/bruhat-tits-tree"],
  "sources": [{"text": "A", "section": "§2", "pages": [3, 3], "anchor": "A p.3", "quote": "……"}],
  "rights": "rewritten",
  "status": "dev",
  "provenance_note": "……"
}
```

## 两条通用纪律

- **不写本机路径、不写猜测页**：页码必须对回 PDF 页核过；原文笔误在 `pitfalls` 或勘误卡里明确标注「原文笔误」，不改原文措辞。
- **不把未复核结论当事实**：`provenance_note` 要写清这张卡的判断哪些来自原文、哪些是我们补的。
