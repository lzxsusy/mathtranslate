# witten09：Witten《从六维看几何 Langlands》资料卡

来源：Edward Witten, *Geometric Langlands From Six Dimensions*,
arXiv:0905.2720v1 [hep-th], 17 May 2009；30 页 PDF，印刷页码与 PDF 页码一致（1–30）。
底本与译注本见 `08_source_code/SY02-62_从六维看几何Langlands（Witten）/`。

## 范围与口径

- 本集只覆盖该论文，不把讲义、综述或作者后续工作混入。
- 卡是中文重写（`rights = rewritten`），不是原文翻译；逐字引文只放在 `sources[].quote`。
- 页码一律用**印刷页**，本文印刷页 = PDF 页（`p001.txt` 即印刷页 1，含标题、摘要与 §1 开头）。
- 物理陈述与数学陈述分开：论文中的“期望/应将/自然理解”不得写成已证定理。
- 术语以 `08_source_code/SY02-62.../工程文件/work/glossary.tsv` 为准；`gerbe`、`BPS`、
  `Taub-NUT`、`ALE`、`WZW` 等按工程约定保留英文。

## 卡片

共 **30 张**（`concept` 30 张），覆盖论文摘要、§1–§5 与参考文献所引数学结果。

- 卡片文件在 `cards/concepts/`；`index.jsonl` 由 `tools/build_index.py` 生成，
  `related` 只指向本集已存在的 id；`md/index.md` 是可读索引。
- 每张卡带印刷页、逐字英文引文、`pages/pNNN.txt` 锚点与 `pdf_pages`。
- `verification.jsonl` 记录每卡的 `source-only` 核验状态。
- 论文没有编号定理；`theorems[].proof.status` 只用 `cited`/`none`，编号写“原文未编号”。

## 校验

```bash
python tools/card_spec_check.py --set witten09 --strict
```

`verification.status = source-only` 表示只据论文原文与工程译注核对，未做外部 nLab/文献复核。

## 目录

| 文件 | 内容 |
|---|---|
| `cards/concepts/*.json` | 30 张概念卡 |
| `index.jsonl` | 卡片索引（由工具生成） |
| `verification.jsonl` | 核验记录（由工具生成） |
| `md/index.md` | 可读索引（由工具生成） |
| `tools/` | `cardlib.py` 与生成/校验脚本 |
