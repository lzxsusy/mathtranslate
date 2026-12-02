# 资料卡制作任务书（通用）

> 依据：`04_playbook/23_资料卡制作规范_v1.0.md`，格式对照 `SY02-25_顶点代数与代数曲线（第二版）\资料卡\cards\`。

## 你的任务

为一章（或若干块）写 6–10 张 **concept 卡** 与 3–5 张 **statement 卡**（定理/命题），
每张卡是一个自足的数学单元：读者只看卡就能明白这个定义/定理在说什么、它在书里哪儿、依赖谁。

## 输入

- 原书分块：`C:\Users\admin\Downloads\bd_src\chunks_v2\<id>.txt`
- 译文：`…\SY02-81_手征代数\源码\chapters\<id>.tex`（若该块已译）
- `工程文件\术语表.tsv`、`工程文件\STYLE_GUIDE.md`
- 格式参照：`…\SY02-25_顶点代数与代数曲线（第二版）\资料卡\cards\concepts\abstract-disc.json`

## 卡片格式（严格照抄字段名，UTF-8，不要 Markdown 围栏）

```json
{
  "id": "SY02-81.concept.<slug>",
  "type": "concept",
  "title": "中文名",
  "aliases": ["English term"],
  "summary": "一句话：为什么需要这个概念，它解决了什么。",
  "source": {
    "work": "SY02-81",
    "pages": [印刷页, …],
    "pdf_pages": [PDF页, …],
    "quote": "原文中的一句定义/定理（英文，逐字，≤40 词）"
  },
  "definition": "中文定义，LaTeX 行内公式用 $…$；关键记号必须出现。",
  "depends_on": ["SY02-81.concept.xxx", …],
  "rights": "rewritten",
  "status": "未复核"
}
```

statement 卡额外字段：`"statement": "定理的中文陈述"`、`"proof_idea": "证明思路 2–3 句"`、
`"type": "theorem" | "proposition" | "lemma"`，`depends_on` 可指向 concept 卡。

## 硬要求

1. **页码**：`pages` 用原书印刷页（**PDF 页 = 印刷页 + 2**），`pdf_pages` 用 PDF 页；必须对得上源文页标记 `% ===== PDF page N (printed N-2) =====`。
2. **quote 逐字**：从源文复制，不许改写；找不到英文原句就换一张卡，不许编。
3. **slug** 用小写英文连字符，全书唯一；`depends_on` 只能引用本工程已存在的 id（可以先写，最后统一校验）。
4. **definition 必须含记号**（如 `$\cA$`、`$\Delta$`、`$D_X$`），且与本书记号一致（`\cA` 等宏名照抄）。
5. 每张卡 150–400 字（definition 不计），不要贴大段译文。
6. 写完后跑：`python 工程文件\tools\card_lint.py 资料卡\cards\**\<你的文件>.json`（若无此工具，用 `python -c "import json,glob;…"` 自查 JSON 可解析 + id 唯一 + 必填字段齐全）。

## 交付

文件写到 `…\SY02-81_手征代数\资料卡\cards\concepts\<slug>.json` 或 `…\statements\<slug>.json`；
最后只回一句：`<范围> 卡片完成：concept N 张，statement M 张`。
