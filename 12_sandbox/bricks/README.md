# bricks：证明沙盒的「积木」层

把仓库里已有的中文译文拆成**最小可引用陈述**（定义、定理、命题、引理、构造、注），
每条带三个锚点（原书页 / 成品 PDF 页 / 译文定位串），供 `12_sandbox` 的任务生成与评分使用。

设计依据：`../docs/00_顶层设计报告_v0.1.md`（编译器优先、LLM 只做辅助）、
`../docs/02_路线图.md`（90 天只做复现性与公开 preview）。

## 数据

| 文件 | 条数 | 状态 | 来源 |
| --- | --- | --- | --- |
| `data/sy02-27.bricks.jsonl` | 286 | 已核 | 《无穷范畴讲义》`资料卡/02-命题.tsv`（13 列母版） |
| `data/dag01.bricks.jsonl` | 1,763 | raw | 《导出代数几何 第一卷》LaTeX 源（`\pnum` + 定理环境） |
| `data/dag02.bricks.jsonl` | 1,560 | raw | 《导出代数几何 第二卷》LaTeX 源 |
| `data/sy02-33.bricks.jsonl` | 54 | raw | 《几何 Langlands 理论导论（陈麟）》`chapters/*.tex` |
| `data/glc.cards.jsonl` | 141 | reviewed | `datasets/glc/cards` 概念卡（自带三锚，`related` → `concept:` 依赖） |
| `data/glc2.cards.jsonl` | 17 | reviewed | GLC II 精读加注本概念卡（三锚，`related` → `concept:` 依赖） |
| `data/sy02-76.bricks.jsonl` | 42 | raw | GLC II《几何 Langlands 猜想 II》ch01–ch06 定理类环境（原书页/成品页自动回找） |

字段（schema.json v0）：

```json
{
  "brick_id": "DAG01:ch02:n3.1.4",
  "kind": "theorem|definition|lemma|proposition|corollary|construction|example|remark|notation|conjecture|slogan|exercise|paragraph",
  "work": {"pkg": "DAG01", "title": "导出代数几何 第一卷", "path": "08_source_code/..."},
  "loc": {"block": "ch02", "number": "3.1.4", "label": "", "tex_file": "vol1/ch02/sec-02-01.tex",
          "line": 88, "source_page_range": "vol1 p.147-157"},
  "statement_zh": "……（译文中该陈述的原文，LaTeX 保留）",
  "hypotheses_zh": "", "proof_skeleton_zh": "", "role_zh": "",
  "deps": [],
  "anchors": {"orig_page": 0, "product_pdf_page": 0, "translation_anchor": ""},
  "status": "raw|draft|reviewed|published",
  "provenance": {"tool": "extract_dag.py", "date": "2026-12-07", "source": "vol1/ch02/sec-02-01.tex"}
}
```

## 用法

```bash
PY="C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe"

# 1) 从资料卡命题表导入（A 母版 13 列 / B 通用表都支持）
"$PY" tools/import_props.py \
  --tsv "08_source_code/SY02-27_无穷范畴讲义/资料卡/02-命题.tsv" \
  --pkg SY02-27 --title "无穷范畴讲义" \
  --path "08_source_code/SY02-27_无穷范畴讲义" \
  --out data/sy02-27.bricks.jsonl

# 2) 从 DAG LaTeX 源抽（先 raw，再回填页锚）
"$PY" tools/extract_dag.py --src "08_source_code/DAG01_导出代数几何第一卷/源码/src" \
  --pkg DAG01 --title "导出代数几何 第一卷" \
  --path "08_source_code/DAG01_导出代数几何第一卷" --out data/dag01.raw.jsonl
"$PY" tools/map_pages.py --pdf "08_source_code/DAG01_导出代数几何第一卷/成品/vol1.pdf" \
  --bricks data/dag01.raw.jsonl --out data/dag01.bricks.jsonl

# 2b) 每章一个 .tex、环境带 {标题}{编号} 的书（陈麟）
"$PY" tools/extract_tex.py --src "08_source_code/SY02-33_.../源码/chapters" \
  --pkg SY02-33 --title "几何 Langlands 理论导论（陈麟）" --out data/sy02-33.bricks.jsonl

# 2c) 连依赖边 + 去重
"$PY" tools/link_deps.py --bricks data/dag01.bricks.jsonl data/dag02.bricks.jsonl
"$PY" tools/dedupe.py --bricks data/dag01.bricks.jsonl data/dag02.bricks.jsonl

# 2d) 页锚机检（抽样）：确认/改锚/记疑点
"$PY" tools/judge_l1.py --data data --task tasks/T-0003.json --sub tasks/ref/T-0003.json --out-dir l1_packets

"$PY" tools/review.py --bricks data/dag01.bricks.jsonl \
  --pdf "08_source_code/DAG01_导出代数几何第一卷/成品/vol1.pdf" \
  --n 40 --doubts 疑点.tsv

# 3) 校验
"$PY" tools/validate.py --raw data/dag01.bricks.jsonl data/dag02.bricks.jsonl
```

## 规矩

- 积木是**原文陈述**，不是解释：`statement_zh` 保留 LaTeX，不改数学。
- `brick_id` 以「工程:块:编号」唯一；DAG 各章编号从 1 重起，必须带块前缀。
- 页锚三选二为下限；`raw` 层的 `product_pdf_page` 是机器候选，`reviewed` 前必须人审。
- 只抽「可被一步引用」的陈述；空段落、纯标题、导语（`以下是…：`）不进盒。

进度与已知问题见 `PROGRESS.md`。
