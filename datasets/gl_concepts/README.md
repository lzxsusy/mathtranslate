---
license: cc0-1.0
language:
  - zh
  - en
tags:
  - mathematics
  - langlands-program
  - geometric-langlands
  - formalization
  - lean
  - expert-annotated
task_categories:
  - text-generation
  - question-answering
pretty_name: 数译·几何 Langlands 概念资料卡与推理评测集
size_categories:
  - 1K<n<10K
---

# 数译·几何 Langlands 概念资料卡与推理评测集

> **v0.1 目标**：300 张 reviewed 概念卡 · 5,000 段中英对齐 · 100 道评测题 · 10 条 Lean 陈述。
>
> 当前 v0.0 种子：261 张 `reviewed/published` 卡（glc 154、bdh 43、gaits04 23、raskin_lcft 27、sy0246 14），另附综述 draft。只有 `reviewed` / `published` 的卡会进入正式导出。

## 这是什么

这不是“几何 Langlands 中文语料包”，而是一个**以概念为索引**的资料卡与推理评测集：

- 一个概念一行：定义、别名、前置、对偶、出处；
- 一张卡一个问题：答案、要点、定理、误区、逐字引文；
- 一段对齐一条证据：英文原文、中文译文、印刷页、PDF 页、公式号；
- 一个问题一条记录：谁问的、查过什么、专家是否回答；
- 一条 claim 一条状态：T/R/S/P 四轴、Lean 陈述、证明缺口。

## 这不是什么

- 不是预训练语料；4.2M 汉字对预训练不够大。
- 不是“整本论文翻译合集”；全文翻译仍按工程单独存放。
- 不是“已经证明了几何 Langlands”；大量卡是 `cited` / `sketch` / `gap`。
- 不是无版权文本的再分发；原文权利逐篇记录。

## 内容

| 文件 | 说明 |
|---|---|
| `registry/concepts.jsonl` | 规范概念：`concept_id`、中英文名、别名、定义、前置、对偶 |
| `segments/<paper>/pXXX.jsonl` | 段级英中对照，带页码/公式号/公式哈希 |
| `cards/<concept_id>.json` | 概念卡：问题、答案、要点、定理、误区、出处 |
| `questions/questions.jsonl` | 未解决问题；可转专家问询 |
| `questions/expert_qa.jsonl` | 专家回答（经本人同意后公开） |
| `claims/claims.jsonl` | 可判定陈述，T/R/S/P 状态 |
| `lean/lean.jsonl` | Lean 陈述与编译状态 |

### 概念卡字段（摘要）

```json
{
  "id": "GL.C.hitchin-moduli",
  "title_zh": "Hitchin 模空间",
  "title_en": "Hitchin moduli space",
  "aliases": ["Hitchin space", "M_H"],
  "definition": "…",
  "prereqs": ["GL.C.higgs-bundle"],
  "dual_of": [],
  "sources": [{"paper": "0807.3720", "page_printed": 12, "quote": "…"}],
  "question": "…",
  "answer": "…",
  "key_points": ["…"],
  "pitfalls": ["…"],
  "status": "reviewed",
  "expert_status": "none",
  "lean_status": "none"
}
```

## 快速使用

```python
import json

cards = [json.loads(l) for l in open("data/cards.jsonl", encoding="utf-8")]
concepts = {c["id"]: c for c in cards}

q = "几何 Satake 与古典 Satake 的区别是什么？"
for c in cards:
    if "Satake" in c["title_zh"] or "Satake" in c["title_en"]:
        print(c["id"], c["answer"])
```

## 来源

v0.1 的来源以“主线闭合”为准，不追求 52 篇全覆盖：

- `0807.3720` Gaiotto–Witten, S-Duality of Boundary Conditions
- `2107.01732` Gaiotto–Witten, Analytic Form of Geometric Langlands
- `1805.00203` Frenkel–Gaiotto, Quantum Langlands Dualities
- `1611.01528` Gaiotto, Twisted Compactifications of 3d N=4
- `1106.3845` Henningson, GL-twisted boundary conditions
- `0905.4795` Witten, Nahm and Bogomolny
- 以及仓库已有的 `SY02-37`、`SY02-54`、`SY02-06`、`SY05-25`、`SY02-23`

逐篇的 `license` / `rights` / `commercial_ok` 记在 `registry/sources.tsv`。

## 质量口径

- 每张卡至少 1 条 `source`，带印刷页 + 逐字引文；
- 引文必须能在 `segments/` 中逐字命中；
- 公式保留 LaTeX，记录 `formula_hash`；
- 术语以 `aliases.tsv` 为准；无共识术语保留英文；
- `reviewed` 卡必须有 reviewer；
- 导出前跑 `tools/validate.py`，硬闸门全过。

## 许可

- **注释、卡片、对齐、问题与回答**：CC0 1.0，放弃版权及相关权利。
- **原文**：逐篇记录；不在本数据集中重新分发无授权全文；短引文按原版权。
- **商业使用**：我们自己的注释/卡片已 CC0；原文引用仍按逐篇版权。
- 专家回答：经本人同意后公开；默认匿名到“某高校研究者”。

## 引用

```bibtex
@dataset{shuyi_gl_concepts_2026,
  title  = {数译·几何 Langlands 概念资料卡与推理评测集},
  author = {数译项目组},
  year   = {2026},
  note   = {v0.0 seed, 261 cards; ModelScope: lzxSUSY/shuyi-gl-concepts},
  url    = {https://github.com/lzxsusy/mathtranslate}
}
```

## 局限

- 覆盖以主线 12 篇为主，不含 p-进几何、相对 Langlands 的完整文献；
- 部分定理只有 `cited` 状态，没有逐行证明；
- 术语仍有 3 个无共识项（isocrystal / perfectoid / shtuka）；
- Lean 只覆盖少量可判定陈述，不等于“形式化了几何 Langlands”。

## 反馈

- GitHub issue：<https://github.com/lzxsusy/mathtranslate/issues>
- 专家问询：见 `questions/questions.jsonl` 的 `expert_status=open` 条目。
