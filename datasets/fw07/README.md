---
license: cc0-1.0
language:
  - zh
  - en
tags:
  - geometric-langlands
  - endoscopy
  - mirror-symmetry
  - hitchin-fibration
  - expert-annotated
  - formalization
task_categories:
  - text-retrieval
  - question-answering
pretty_name: 数译·几何内窥与镜像对称资料卡（fw07 seed）
---

# fw07 · 几何内窥与镜像对称资料卡（seed）

这是 `SY01-07` 的 16 张概念卡种子集，随《几何内窥与镜像对称》中译注本一起发布。
它不是全量数据集，只放已经逐条对过原文页、并写过定义/要点/易错点的卡。

## 数量

| 项 | 值 |
|---|---|
| 卡数 | 16 |
| 类型 | 全部 `concept` |
| 状态 | `dev` / `source-only` |
| 原书页 | 3–127（按原书 PDF 页码） |
| 术语 | `08_source_code/SY01-07.../工程文件/work/glossary.tsv` |

## 文件

```
cards/concepts/*.json     # 16 张卡
index.jsonl               # 索引
verification.jsonl        # 核验记录
md/concepts/*.md          # 人读版
README.md                 # 本文件
```

## 卡的范围

- G1–G3：镜像对称、几何内窥、分数膜。
- P1：内窥分裂。
- S1：谱覆盖；D1：BAA 膜到 D-模。
- C2：分数 Hecke 本征层；F1：SL2 的 L-包。
- 经典内窥、稳定化、Ngô 支撑定理、gerbe 扭转、't Hooft/Hecke 对偶。

## 引用口径

- `sources[].pages` 是**原书 PDF 页码**（p.1–130；正文 p.3–127）。
- `sources[].anchor` 指向 `源码/sections/*.tex` 的行范围，不是 PDF 偏移。
- `quote` 留空：本批卡以中文重写为主，未逐字回英文 PDF 复核；`quote_zh` 是中文对读。
- 证据等级 `source-only`：只据中译注本与工程审校报告，未做外部专家复核。

## 已知限制

1. 16 张是 seed，不是完整覆盖；`§3` 显式亏格一计算、`§8` 函数域构造只各有一张入口卡。
2. 卡是 `dev`，不能当 `reviewed` 引用。
3. 英文原 PDF 逐字引文未回填；v0.2 再做。

## 许可

本数据集的注释、卡片、索引按 **CC0 1.0** 发布；原文引用与译文版权归原作者/译者，短引文按合理使用。
