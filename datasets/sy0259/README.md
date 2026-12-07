# sy0259 · Gaitsgory《几何 Langlands 笔记：叠》资料卡集

底本：Dennis Gaitsgory, *Notes on Geometric Langlands: Stacks*, 2012-08-16，作者网页版 PDF，23 页，4 节。
中译注本：`08_source_code/SY02-59_几何Langlands笔记栈/`。

## 口径

- **页码**：`pages` 与 `pdf_pages` 均取底本 PDF 页序 1–23。
- **引文**：`sources[].quote` 为英文原文逐字（取自 PDF 文字层，已去行末连字符、折叠空白），
  由 `tools/qa_quote_check.py` 对页文本逐字核验；`sources[].unit_id` 形如 `LG-SY02-59-C-0001`。
- **锚点**：`anchor` 指向译稿 `源码/chunks/sNN.tex:L起-L止`，其 `\srcpage` 窗口须覆盖卡片页。
- **类型**：`concept` / `theorem` / `derivation` / `correction`，字段遵循 `tools/card_spec_check.py --strict`。
- **术语**：与 `工程文件/work/glossary.tsv` 一致；stack=叠、prestack=预叠、DG scheme=DG 概形。
  卡内不得出现旧术语「概式」「单幂等」「预栈」「概型」。

## 校验

```bash
python datasets/sy0259/tools/qa_quote_check.py
python tools/card_spec_check.py --set sy0259 --strict
```
