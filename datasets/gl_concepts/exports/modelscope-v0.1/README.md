---
license: cc0-1.0
language:
  - zh
  - en
tags:
  - mathematics
  - langlands-program
  - geometric-langlands
  - expert-annotated
  - formalization
task_categories:
  - text-generation
  - question-answering
pretty_name: 数译·几何 Langlands 概念资料卡（v0.1）
---

# 数译·几何 Langlands 概念资料卡（v0.1）

这是**种子版的第一次增量**，不是完整数据集。只放已经过独立核验或逐句对齐的卡。

**v0.1 的证据口径**：281 张卡都有页码 + 精确 `anchor`（源 TeX 文件的行范围），可回源复核；其中 **14 张**（`sy0246`）另带逐字 `quote`，其余 267 张 `quote` 为空、以 `anchor` 为准。不要把本版当成“281 张逐字引文卡”；下一步的目标是每张都补逐字引文。

## 数量

| 来源集 | 张数 | 说明 |
|---|---:|---|
| `glc` | 154 | 陈麟《Introduction to Geometric Langlands Theory》讲义卡；66 张 external-confirmed、88 张 source-only |
| `bdh` | 43 | BDH 教材卡，全部 reviewed |
| `gaits04` | 23 | Gaitsgory 课程卡，全部 reviewed |
| `raskin_lcft` | 27 | Raskin 上同调类域论卡，全部 reviewed |
| `sy0246` | 14 | Laumon Bourbaki 906 卡，全部 reviewed |
| `glc1` | 20 | **新增（v0.1）**：GLC I（Gaitsgory–Raskin, arXiv:2405.03599v3）卡，对应工程 SY02-35 的「精读加注本」；19 张概念 + 1 张猜想 |
| **合计** | **281** | 65 published + 216 reviewed；无 draft/dev |

类型：concept 250、correction 25、derivation 5、conjecture 1。

另附 `data/survey.md`：仓库自写的《几何 Langlands 对应是什么：从谱定理到五部曲》v1.0.1，**status: draft**，作为导读，不是已审卡。

## v0.1 改了什么

- 新增 `glc1` 集 20 张：GLC I 的函子构造（真空 Poincaré 层、粗化函子、振幅界、Betti 侧、受限变形、四版本等价、缓增/Eisenstein、Hecke 特征层）。
- 每张都带印刷页、`section`、`anchor`（对应 `work/pages/pNNN.txt`）与中文定义/要点/易错点。
- 导出流程不变：`python datasets/gl_concepts/tools/build_export_seed.py` → `validate_export.py`。

## 文件

```
README.md
LICENSE
CITATION.cff
dataset_infos.json
data/cards.jsonl        # 281 张卡
data/concepts.jsonl     # 281 个概念条目（一一对应）
data/survey.md          # 综述（draft）
```

## 字段

`cards.jsonl` 每行：

```json
{
  "id": "GL.C.glc1.vacuum-poincare-sheaf",
  "source_id": "glc1/concept/vacuum-poincare-sheaf",
  "source_set": "glc1",
  "type": "concept",
  "title": "真空 Poincaré 层",
  "question": "…",
  "answer": "…",
  "definition": {"text": "…", "notation": "…"},
  "key_points": ["…"],
  "formulas": ["…"],
  "theorems": [{"name": "…", "statement": "…", "proof": {"status": "cited", "gap_note": "…"}}],
  "pitfalls": ["…"],
  "sources": [{"book": "…", "section": "…", "pages": [12], "quote": "…", "anchor": "…"}],
  "status": "reviewed",
  "rights": "rewritten",
  "license": "cc0-1.0"
}
```

`id` 是导出用 ID（`GL.C.<set>.<slug>`），`source_id` 回溯仓库原卡；跨集合并留到后续版本。

## 许可

- **我们写的注释、卡片、对齐、综述**：CC0 1.0，放弃版权及相关权利。
- **引用的原文**：版权归原作者/出版方；本数据集只放短引文与页码，不重新分发全文。
- **第三方核验来源**（nLab / Stacks / 讲义）：按其原许可；卡里保留来源，不改变其许可。

## 不包含

- 全量论文译文；
- `draft` / `dev` 卡；
- 未审的 Gaiotto 30 张；
- 专家邮件、个人信息；
- 无授权的 PDF。

## 引用

```bibtex
@dataset{shuyi_gl_concepts_v01_2026,
  title  = {数译·几何 Langlands 概念资料卡（v0.1）},
  author = {数译项目组},
  year   = {2026},
  note   = {281 cards; ModelScope: lzxSUSY/shuyi-gl-concepts},
  url    = {https://github.com/lzxsusy/mathtranslate}
}
```
