# 数译概念数据集 Schema v0.1

> 本文件定义 `datasets/gl_concepts/` 的字段。现有 `datasets/<工程>/cards/` 的字段不变；本层只做跨工程规范化。
>
> 原则：**一个概念一行；一条证据一段；一张卡一个问题；一个问题一条台账。**

## 1. 文件与主键

| 文件 | 主键 | 行数目标（v0.1） |
|---|---|---:|
| `registry/concepts.jsonl` | `id` (`GL.C.*`) | 300 |
| `registry/candidates.jsonl` | `source_id` | 自动生成，不手改 |
| `registry/aliases.tsv` | `alias` | 与 concepts 同步 |
| `segments/<paper>/pXXX.jsonl` | `seg_id` | 5,000 |
| `cards/<concept_id>.json` | `id` (`GL.C.*`) | 300 |
| `questions/questions.jsonl` | `qid` (`GL.Q.*`) | 100 |
| `questions/expert_qa.jsonl` | `qid` | 15 |
| `claims/claims.jsonl` | `claim_id` (`GL.K.*`) | 60 |
| `lean/lean.jsonl` | `lean_id` (`GL.L.*`) | 20 |

## 2. 规范概念 `concepts.jsonl`

```json
{
  "id": "GL.C.hitchin-moduli",
  "key": "hitchin-moduli",
  "title_zh": "Hitchin 模空间",
  "title_en": "Hitchin moduli space",
  "aliases": ["Hitchin space", "M_H", "Hitchin 空间"],
  "definition": "…",
  "definition_source": {"paper": "0807.3720", "page_printed": 12, "quote": "…"},
  "prereqs": ["GL.C.higgs-bundle"],
  "dual_of": [],
  "same_as": [],
  "sources": [
    {"paper": "0807.3720", "page_printed": 12, "quote": "…", "card_id": "gw09/concept/hitchin-moduli"}
  ],
  "status": "reviewed",
  "reviewer": "lead",
  "updated": "2026-12-01"
}
```

必填：`id/key/title_zh/title_en/definition/prereqs/sources/status`。
`status`：`draft/dev/reviewed/published`；只有 `reviewed/published` 进导出。
`dual_of`：只填概念 ID；不要填论文。
`same_as`：同义概念合并时用；合并后旧 ID 保留为 `alias`，不删。

## 3. 候选 `candidates.jsonl`

机器从现有卡片抽取，不手改。字段：

```json
{
  "source_id": "gaiotto16/concept/s-duality-n4",
  "source_set": "gaiotto16",
  "source_card": "datasets/gaiotto16/cards/concepts/s-duality-n4.json",
  "type": "concept",
  "title": "S-对偶与四维 N=4 规范理论",
  "slug": "s-duality-n4",
  "proposed_id": "GL.C.s-duality-n4",
  "status": "dev",
  "sources": [{"paper": "1609.09030", "page_printed": 1}]
}
```

去重键：`slug` + `title` 相似度；不要只看 slug（`oper` 在不同论文可能不是同一概念）。

## 4. 对齐段 `segments/<paper>/pXXX.jsonl`

```json
{
  "seg_id": "0807.3720:p012:s03",
  "paper": "0807.3720",
  "page_printed": 12,
  "page_pdf": 15,
  "section": "§3.2",
  "lang": "en",
  "text": "…",
  "text_zh": "…",
  "formula_hash": "sha256:…",
  "anchors": ["工程文件/work/pages/p014.txt:L10-L22"],
  "terms": ["GL.C.hitchin-moduli"],
  "license": "arxiv",
  "status": "reviewed"
}
```

- `page_printed` 必填；`page_pdf` 必填；两者不得互相替代。
- `text` 与 `text_zh` 逐段对应；公式保留 LaTeX。
- `formula_hash` 对公式规范化后计算；没有公式填 `null`。
- `license`：`arxiv` / `published` / `permission` / `unknown`；`unknown` 不进公开导出。

## 5. 概念卡 `cards/<concept_id>.json`

```json
{
  "id": "GL.C.hitchin-moduli",
  "card_id": "GL.C.hitchin-moduli",
  "concept_id": "GL.C.hitchin-moduli",
  "type": "concept",
  "title": "Hitchin 模空间",
  "question": "…",
  "answer": "…",
  "key_points": ["…"],
  "pitfalls": ["…"],
  "theorems": [
    {
      "name": "…",
      "statement": "…",
      "proof": {"status": "cited", "gap_note": "…"},
      "source": {"paper": "0807.3720", "page_printed": 12}
    }
  ],
  "sources": [
    {"paper": "0807.3720", "page_printed": 12, "quote": "…", "anchor": "…"}
  ],
  "prereqs": ["GL.C.higgs-bundle"],
  "related": ["GL.C.geometric-satake"],
  "expert_status": "none",
  "lean_status": "none",
  "status": "reviewed",
  "reviewer": "lead",
  "license": "cc0-1.0"
}
```

- `type`：`concept/theorem/example/derivation/correction/remark`。
- `proof.status`：`complete/sketch/cited/none`；`sketch` 必须有 `gap_note`。
- `sources[].quote` 必须逐字英文；中文译文放 `quote_zh`，不替代原文。
- `expert_status`：`none/open/asked/answered/disputed`。
- `lean_status`：`none/statement/proved/gap`。
- `status=reviewed/published` 必须有 `reviewer`。

## 6. 问题 `questions.jsonl`

```json
{
  "qid": "GL.Q.20261201-01",
  "concept_id": "GL.C.spectral-action",
  "question": "…",
  "context": "…",
  "attempts": ["查了 BZ26 p.16", "查了 SY02-47 §4"],
  "source_refs": ["0807.3720:p12", "SY02-47:§4"],
  "status": "open",
  "expert_status": "none",
  "asked_on": null,
  "answer_id": null
}
```

`status`：`open/answered/duplicate/wontfix`。
`expert_status`：`none/asked/answered/declined`。

## 7. 专家回答 `expert_qa.jsonl`

```json
{
  "qid": "GL.Q.20261201-01",
  "expert_name": "某高校研究者",
  "affiliation": "",
  "answer": "…",
  "permission": "anonymous",
  "date": "2026-12-10",
  "card_id": "GL.C.spectral-action"
}
```

`permission`：`anonymous/named/none`；`none` 不进公开导出。

## 8. Claim `claims.jsonl`

```json
{
  "claim_id": "GL.K.001",
  "concept_id": "GL.C.geometric-satake",
  "statement": "…",
  "T": "exact",
  "R": "exact",
  "S": "exact",
  "P": "gap",
  "source": "BZ26:p16",
  "lean_id": null,
  "status": "draft"
}
```

`T/R/S/P`：`exact/partial/gap/disputed`；`P=gap` 必须写 `gap_note`。

## 9. Lean `lean.jsonl`

```json
{
  "lean_id": "GL.L.001",
  "claim_id": "GL.K.001",
  "file": "lean/GL/L001.lean",
  "decl": "GL.geometricSatake",
  "compiles": true,
  "sorry": 0,
  "mathlib": "d33c49ca",
  "status": "certified"
}
```

`status`：`certified/statement/gap/failed`；`compiles=false` 不进公开导出。

## 10. 别名 `aliases.tsv`

```
alias	concept_id	lang	type	source
Hitchin space	GL.C.hitchin-moduli	en	synonym	0807.3720:p12
Hitchin 空间	GL.C.hitchin-moduli	zh	translation	SY02-54
M_H	GL.C.hitchin-moduli	en	notation	0807.3720:p12
```

`type`：`synonym/translation/notation/abbreviation`。
一个 alias 只能指向一个 `concept_id`；冲突进 `registry/alias_conflicts.tsv`。

## 11. 导出 `exports/modelscope-v0.1/`

| 文件 | 内容 | 来源 |
|---|---|---|
| `data/cards.jsonl` | 300 张 reviewed 卡 | `cards/` |
| `data/segments.jsonl` | 5,000 段对齐 | `segments/` |
| `data/questions.jsonl` | 100 问题（去掉邮箱/隐私） | `questions/` |
| `data/eval.jsonl` | 100 道评测题 | 从卡生成 |
| `data/lean.jsonl` | 10 条陈述 | `lean/` |
| `dataset_infos.json` | 魔搭/HF 元信息 | 生成 |
| `README.md` | 数据集卡 | 模板 |
| `LICENSE` | CC0 1.0 | 固定 |
| `CITATION.cff` | 引用 | 固定 |

## 12. 硬闸门

导出前必须全过：

1. `concept_id` 唯一；`aliases` 无一对多。
2. 每张卡 `sources` 非空，`page_printed` 为整数。
3. `quote` 能在 `segments/` 对应段逐字命中（允许标点/空白差异）。
4. `formula_hash` 与源段一致。
5. `related/prereqs` 指向存在的 `concept_id`；允许 `[]`。
6. `reviewed/published` 有 `reviewer`。
7. `lean` 的 `compiles=true` 才允许 `certified`。
8. 导出不含 `draft/dev`、不含 `license=unknown`、不含专家邮箱。
9. 同一 `question` 不重复；`qid` 唯一。
10. `README.md` 的许可与 `LICENSE` 一致。
