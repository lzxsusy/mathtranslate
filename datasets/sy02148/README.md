# sy02148 · Vincent Lafforgue《约化群的 chtoucas 与整体 Langlands 参数化导引》资料卡集

底本：Vincent Lafforgue, *Introduction to chtoucas for reductive groups and to the global Langlands parameterization*, arXiv:1404.6416v4（2017-12-24），**59 页，12 节**，英文讲义；作者自述为 [Laf14] 法文讲义第 5 版的英译。
中译注本：`08_source_code/SY02-148_约化群的chtoucas与整体Langlands参数化导引/`（17 块全译，57 页）。

本集把底本的论证主线拆成「概念—定理—推导—勘误」四类条目：每张卡给出底本 PDF 页码、逐字英文引文与译稿行号锚，供检索、复核与后续抽取。

## 口径

- **页码**：`pages` 一律取底本 PDF 页序 1–59（第 1 页为标题页，与 `工程文件/work/pages/pNNN.txt` 的 `PDF n` 一致）。
- **引文**：`quote` 为英文原文逐字片段，取自 arXiv e-print 的 `source_en.tex`（LaTeX 源，非 PDF 文本层）；`qa_quote_check.py` 做「连字归一 → NFKC → 折叠空白」后逐字匹配。
- **锚点**：`anchor` 形如 `源码/chunks/ch05.tex:L120-L126`，指向中译注本该段所在的块与行号；行号由脚本机械校验。
- **层级**：底本引言为 `\section*` 不编号，Statement 为 §1；定理类环境共用 `[section]` 计数器，卡片 `theorems[].name` 与 `kind` 不升不降。
- **术语**：与 `工程文件/work/glossary.tsv`（91 条，G0 冻结）一致；`chtouca` 保留原文；`coalescence` 作「合并」、`fusion` 作「融合」，严格区分；`excursion operator` 作「巡游算子」，`creation/annihilation operator` 作「造腿/灭腿算子」。

## 文件

```
datasets/sy02148/
  README.md            本文件
  SCHEMA.md            字段与校验口径
  index.jsonl          每卡一行的索引（25 行）
  QA_quote_check.md    引文与页锚核验报告
  cards/concept/*.json        13
  cards/theorem/*.json        5
  cards/derivation/*.json     4
  cards/correction/*.json     3
```

## 状态

全部卡片 `status: dev`、`rights: rewritten`：经 `qa_quote_check.py`（quote 32/32、anchor 0 错）与 `tools/card_spec_check.py --set sy02148`（hard=0 warn=0）机检，**未经人工逐条复核**（人工复核后升 `reviewed`）。
