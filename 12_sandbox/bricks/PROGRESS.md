# 积木工程 PROGRESS

> 目标：把仓库里已有的译文拆成「可被一步引用」的最小陈述积木，供沙盒（说明书 + 元器件 + 评分）使用。
> 设计依据：`../docs/00_顶层设计报告_v0.1.md`（编译器优先）、`../docs/02_路线图.md`（90 天只做复现性 + 公开 preview）、
> `C:\Users\admin\Desktop\数译发布\证明沙盒\积木盘点_v0.1_2026-12-07.md`、`证明沙盒\计划书_v0.1_2026-12-07.md`。

## 当前状态（2026-12-07 夜）

| 层 | 数量 | 说明 |
| --- | --- | --- |
| 已人工审过的积木 | 286 | SY02-27《无穷范畴讲义》`资料卡/02-命题.tsv` 286 行，状态「已核」，13 列（含假设/结论/证明骨架/依赖/label/quote） |
| 机器抽出的原始积木 | 3,384 | DAG 第一卷 1,790 + 第二卷 1,594，status=raw，schema 校验 0 error |
| 合计 | 3,670 | |

DAG 原始积木构成：paragraph 1,461 / definition 385 / proposition 319 / lemma 301 / remark 277 / corollary 277 /
theorem 196 / construction 128 / notation 29 / conjecture 10 / example 1。
其中「paragraph」是 `\pnum{}` 编号段落（含公式与叙述），「definition」等是按中文关键词猜的类型，**未经人审**。

## 目录

```
12_sandbox/bricks/
├── README.md
├── PROGRESS.md
├── schema.json              # brick v0 结构（必填/枚举/锚点规则）
├── data/
│   ├── sy02-27.bricks.jsonl # 286 条，status=已核
│   ├── dag01.bricks.jsonl   # 1,790 条，status=raw，带 product_pdf_page
│   └── dag02.bricks.jsonl   # 1,594 条，status=raw，带 product_pdf_page
└── tools/
    ├── import_props.py      # 02-命题.tsv → bricks
    ├── extract_dag.py       # DAG 源码 → bricks（\pnum + 定理环境）
    ├── map_pages.py         # 用成品 PDF 回填 product_pdf_page
    └── validate.py          # schema 校验（--raw 模式只查通用字段）
```

## 已完成

- D0（12-07 白天）：盘点仓库已有的「积木块」——3,249 张资料卡、1,023 行命题表、154 张 GLC 卡、
  47 条 Lean 陈述（21 certified）、353 条 units_v0（deps 全空）；结论是「解释型资料卡多，陈述型积木少」。
- D1（12-07 晚）：
  1. 冻结 `schema.json` v0：`brick_id/kind/work/loc/statement_zh/anchors/status` 必填；三锚为
     `orig_page/product_pdf_page/translation_anchor`。
  2. `import_props.py` 跑通 A 母版 13 列表（SY02-27）与 B 通用表（02-命题.tsv 标准列）。
  3. `extract_dag.py` 跑通两卷：跳过 preamble/main，按 `% source: vol1 p.N-M` 取原书页范围，
     `\pnum{}` 段落与 `theorem/definition/lemma/proposition/corollary/conjecture/construction/example/remark`
     环境双通道抽取；同类编号以「块」限定（各章编号从 1 重起，不加块前缀会撞 id）。
  4. `map_pages.py` 用成品 PDF 的目录切章，按「编号在行首」优先回填 `product_pdf_page`；
     DAG01 命中 1,618/1,790（90.4%），DAG02 命中 1,388/1,594（87.1%）。
  5. `validate.py`：DAG 两卷 3,384 条 **0 error**；SY02-27 286 条 0 error。

## 已知问题（下一批修）

1. **类型靠关键词猜**：`definition` 里混有「本章定义…」的叙述段落；人审时必须逐条改。
2. **页锚有 8–13% 未命中**（纯公式段、跨页段），另有约 3% 回退（同章内页号倒退），
   已标 `product_pdf_page=0` 或保留候选值，D3 人审时用 `translation_anchor` 校正。
3. **依赖边全空**：`deps` 需要从 `\ref/\cite` 与原文「由定理 X 得」重建，这是 D2 的主要工作。
4. **重号**：`\pnum` 段落与紧随其后的无编号环境可能描述同一件事（本批未合并），合并规则写在 D2。

## 下一步

- D2：DAG 两卷去重 + 依赖边（`\ref{thm:...}` → brick_id）+ 页锚校正 + 类型复核（先 120 条 pilot）。
- D3：人审 120 条（DAG01 40 + DAG02 40 + SY02-27 40），达到 `reviewed` 才进盒。
- D4：按《计划书》§7 写第一份说明书（sl₂ FLE 陈述层 10 页）。
- D5：`taskgen.py` 出 10 个任务包，跑 L0 校验。
- 每晚 18:00 由定时任务继续（`schedule-81f1133e-02be-47b2-8204-db91f0e4f0a7`）。
