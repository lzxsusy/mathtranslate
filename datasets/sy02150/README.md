# sy02150 · Genestier–Lafforgue《约化群的受限 chtoucas 与局部 Langlands 参数化》资料卡集

底本：Alain Genestier, Vincent Lafforgue, *Chtoucas restreints pour les groupes réductifs et paramétrisation de Langlands locale*, arXiv:1709.00978，**47 页，9 节 + 3 小节**，法文；文前题献「谨以此文纪念 Gérard Laumon」。
中译注本：`08_source_code/SY02-150_约化群的受限chtoucas与局部Langlands参数化/`（13 块全译，45 页）。

本集把底本论证主线拆成「概念—定理—推导—勘误」四类：每张卡给出底本 PDF 页码、逐字**法文**引文与译稿行号锚。

## 口径

- **页码**：`pages` 取底本 PDF 页序 1–47（第 1 页为标题页）。
- **引文**：`quote` 为法文原文逐字片段，取自 arXiv e-print 的 `source_fr.tex`；`qa_quote_check.py` 做「连字归一 → NFKC → 折叠空白」后匹配。
- **锚点**：`anchor` 形如 `源码/chunks/ch05.tex:L32-L40`，指向中译注本该段所在块与行号。
- **层级**：主定理为**定理 0.1**（引言，`\label{thm-intro}`），§1 另有主陈述；卡片按底本层级标注。
- **术语**：与 `工程文件/work/glossary.tsv`（107 条）一致；chtouca 保留法文；coalescence 合并 / fusion 融合；cycles proches 邻近闭链；uniformisante 一致化子；propre 紧合；torseur 主丛。

## 文件

```
datasets/sy02150/
  README.md            本文件
  SCHEMA.md            字段与校验口径
  index.jsonl          每卡一行的索引（24 行）
  QA_quote_check.md    引文与页锚核验报告
  cards/concept/*.json        11
  cards/theorem/*.json        6
  cards/derivation/*.json     4
  cards/correction/*.json     3
```

## 状态

全部卡片 `status: dev`、`rights: rewritten`：经 `qa_quote_check.py`（quote 46/46、anchor 0 错）与 `tools/card_spec_check.py --set sy02150`（hard=0 warn=0）机检，**未经人工逐条复核**。
