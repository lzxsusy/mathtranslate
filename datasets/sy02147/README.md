# sy02147 · Vincent Lafforgue《约化群的 Shtukas 与函数域 Langlands 对应》资料卡集

底本：Vincent Lafforgue, *Shtukas for reductive groups and Langlands correspondence for function fields*, arXiv:1803.03791v1（2018-03-10），**31 页，14 节**，英文综述。
中译注本：`08_source_code/SY02-147_约化群的Shtukas与函数域Langlands对应/`（九块全译）。

本集把底本的论证主线拆成「概念—定理—推导—勘误」四类条目：每张卡给出底本 PDF 页码、逐字英文引文与译稿行号锚，供检索、复核与后续抽取。

## 口径

- **页码**：`pages` 一律取底本 PDF 页序 1–31（第 1 页为标题页，与 `工程文件/work/pages/pNNN.txt` 的 `PDF n` 一致）。
- **引文**：`quote` 为英文原文逐字片段，取自 arXiv e-print 的 `source_en.tex`（LaTeX 源，非 PDF 文本层）；核验脚本做「连字归一 → NFKC → 折叠空白」后逐字匹配。
- **锚点**：`anchor` 形如 `源码/chunks/ch04.tex:L120-L126`，指向中译注本该段所在的块与行号；行号由 `qa_quote_check.py` 机械校验。
- **层级**：底本定理类环境共用 `[section]` 计数器，故编号按「本节第 n 个定理类环境」走：§7 依次为注 7.1、注 7.2、定义 7.3、命题 7.4；§8 为注 8.1、命题 8.2、注 8.3、定理 8.4、注 8.5、注 8.6。卡片 `theorems[].name` 与 `kind` 不升不降。
- **术语**：与 `工程文件/work/glossary.tsv`（78 条，G0 冻结）一致；`shtuka`、`chtouca` 保留原文；`excursion operator` 作「巡游算子」。

## 文件

```
datasets/sy02147/
  README.md            本文件
  SCHEMA.md            字段与校验口径
  index.jsonl          每卡一行的索引（id/type/track/title/summary/pages/aliases/status/path）
  QA_quote_check.md    引文与页锚核验报告（qa_quote_check.py --write 生成）
  cards/concept/*.json
  cards/theorem/*.json
  cards/derivation/*.json
  cards/correction/*.json
```

## 状态

全部卡片 `status: dev`、`rights: rewritten`：经 `qa_quote_check.py` 与 `tools/card_spec_check.py` 机检，**未经人工逐条复核**（人工复核后升 `reviewed`）。
