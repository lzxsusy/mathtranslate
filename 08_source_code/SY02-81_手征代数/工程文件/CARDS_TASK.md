# 资料卡任务书（SY02-81《手征代数》）

> 依据 `04_playbook/23_资料卡制作规范_v1.0.md`，格式对齐 SY02-25《顶点代数与代数曲线》的卡片。

## 目标

把本书的数学内容拆成**自足的单元卡**：读者不看原书，也能从一张卡里知道“这是什么、精确陈述是什么、在哪里、依赖什么”。
不做逐段摘要，**一张卡只装一个概念或一个陈述**。

## 选卡标准

优先级从高到低：

1. **本书自创/核心的概念**：手征代数、手征同调、伪张量范畴、复合张量范畴、D_X-概形、Lie* 代数、Tate 扩张、coisson 代数、因子化代数、chiral envelope 等。
2. **反复被引用的定义**：后面章节靠它吃饭的（如“手征运算”“水平截面”“$P_I^{ch}$”）。
3. **关键定理/命题**（statement 卡）：有名字的、或构成论证链一环的；纯计算引理不必单独成卡。
4. **易混点**：同名不同义、正负号/左右约定（这类写成 concept 卡的 pitfalls 段落）。

不选：纯记号约定、目录性罗列、无关紧要的 remark。

## concept 卡格式（JSON，UTF-8，无注释）

```json
{
  "id": "SY02-81.concept.formal-disc",
  "type": "concept",
  "title": "形式圆盘",
  "aliases": ["formal disc"],
  "summary": "一句话直觉：为什么需要它。",
  "source": {
    "work": "SY02-81",
    "pages": [24],
    "pdf_pages": [26],
    "quote": "原文中能定位该定义的一句（英文，逐字，长度 20–200 字符）"
  },
  "definition": "精确、自足的中文陈述，含公式（LaTeX，$...$）；首次出现的外文术语写“中文（English）”。",
  "key_points": ["要点 1", "要点 2", "要点 3"],
  "formulas": ["$...$"],
  "theorems": ["1.3.7"],
  "pitfalls": "常见误解或与相邻概念的区别（可省略，但核心概念建议写）",
  "depends_on": ["SY02-81.concept.xxx"],
  "rights": "rewritten",
  "status": "未复核"
}
```

## statement 卡格式

```json
{
  "id": "SY02-81.stmt.1.3.7",
  "type": "statement",
  "number": "1.3.7",
  "block": "ch01",
  "kind": "定理",
  "hypotheses": ["假设 1", "假设 2"],
  "conclusion": "结论（含公式）",
  "proof_skeleton": ["步1 …", "步2 …", "步3 …"],
  "depends_on": ["SY02-81.concept.xxx"],
  "source": {
    "work": "SY02-81",
    "pages": [38],
    "pdf_pages": [40],
    "quote": "原文定理陈述的首句（英文，逐字）"
  },
  "rights": "rewritten",
  "status": "未复核"
}
```

`kind` 用：定义/定理/命题/引理/推论/例/注/构造。

## 硬规则

- **页码**：`pages` 是原书印刷页；`pdf_pages` = `pages + 2`（逐项对应）。
- **quote 必须逐字取自源文**（`bd_src/chunks_v2/<块>.txt` 或对应 `bd_src/pNNN.txt`），不得改写、不得拼接；只取能唯一定位的一句。
- **id** 用 `SY02-81.concept.<slug>` / `SY02-81.stmt.<编号>`；slug 用小写英文连字符。
- `definition` / `conclusion` 用中文 + LaTeX；公式与译文一致；术语与 `工程文件\术语表.tsv` 一致。
- `depends_on` 只指向**本批已产出的卡**或全书已存在的卡；不确定就留空。
- `status` 一律 `未复核`（lead 会统一改成“已核”或在检查后改）。
- 每张卡单独一个文件：`资料卡/cards/concepts/<slug>.json`、`资料卡/cards/statements/<number>.json`。

## 交付

- 指定数量的卡片文件（见具体任务）。
- 一份 `工程文件\block-reports\cards-<批次>-report.md`：列出产出的卡 id 清单、每张卡一句话内容、你判断”值得但未做“的候选（供 lead 补）。
- 最后只回一行：`<批次> 完成，concept=N，statement=M`
