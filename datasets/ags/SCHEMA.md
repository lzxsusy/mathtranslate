# ags 卡片规范（本集补充约定）

母规范：[`04_playbook/23_资料卡制作规范_v1.md`](../../04_playbook/23_资料卡制作规范_v1.md) v1.0。本文件只写 **ags 特有**的约定；母规范已有的不改。

## 1. id

- 格式 `ags/<type>/<slug>`，`slug` 小写连字符，与文件名一致。
- `type` ∈ `concept`、`derivation`、`correction`（本集不用 `example`/`statement`/`remark`/`conjecture`）。
- 目录：`cards/concepts/`、`cards/derivations/`、`cards/corrections/`。

## 2. track

`A` 奇异支撑与奇点概形；`B` 范畴中的支撑；`C` 归纳凝聚层与 $\IndCoh_Y(Z)$；`D` 整体完全交与 Koszul 对偶；
`E` 逐点进路；`F` 叠上的奇异支撑；`G` $\LocSys_G$ 与整体幂零锥；`H` 几何 Langlands 猜想与相容性；
`I` 附录工具。与 `taxonomy.md` 一致。

## 3. sources

- `book`: `Arinkin–Gaitsgory, Singular support of coherent sheaves…（arXiv:1201.6343v4）`
- `section`: 底本节号，如 `1.3.9`、`4.2`、`App. G`。
- `pages`: 印刷页整数列表，如 `[10, 11]`；本底本**印刷页 = PDF 页**，故不写 `pdf_pages`（写了必须相等）。
- `quote`: 底本英文原句，逐字，≤200 字符；从 `AG_work/pages/pNNN.txt` 或页面图取，不得改写。
- `anchor`: 译本锚点，格式 `源码/sections/sNN-<name>.tex:L<a>-L<b>`，指向该卡内容在译本源码中的落点。

## 4. 数学记号

- 只用 MathJax 标准宏（`\operatorname`、`\mathbb`、`\mathcal`、`\mathfrak`、`\frac`、`\xrightarrow`）；
  译文源码的自定义宏（`\IndCoh`、`\QCoh`、`\Sing`、`\Nilpglob`、`\Arth`、`\LocSys` 等）在卡内一律展开：
  `\mathrm{IndCoh}`、`\mathrm{QCoh}`、`\mathrm{Sing}`、`\mathrm{Nilp}^{\mathrm{glob}}`、`\mathrm{Arth}`、`\mathrm{LocSys}`。
- 上标 check：`G^\vee`（不用 `\check G`，避免渲染差异）；`\mathrm{pt}`、`\mathrm{Spec}`、`\mathrm{Hom}`。
- 编号照底本：「命题 4.2.6」「定理 1.3.8」，页码写「p.33」。

## 5. 状态与核验

- 逐卡 `status: reviewed`（对齐底本）；`published` 须先有一张 external-confirmed 的核验记录。
- `verification.jsonl` 一行一卡：`{"id","status","checks":[...],"note"}`；`status` ∈ `source-only` / `external-confirmed` / `rejected`。
- 本底本是大论文，绝大多数条目外部无逐字对应 → 默认 `source-only`；仅在 nLab / Stacks Project
  有逐字对应时记 `external-confirmed`（如 perfect complex、dualizing complex、E2-algebra）。

## 6. 校验

```bash
python tools/card_spec_check.py --set ags --strict   # hard=0、legacy=0
```

硬性红线：`key_points` ≥3、`derivation.steps` ≥2、`correction` 五字段齐全、`related` 全部可解析。
