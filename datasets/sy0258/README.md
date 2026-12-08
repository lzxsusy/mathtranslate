# sy0258 · Gaitsgory《几何朗兰兹笔记：Ran 空间上的范畴》资料卡集

底本：Dennis Gaitsgory, *Notes on Geometric Langlands: Categories over the Ran Space*, 2010-12-02，19 页，英文，引言 + 6 节 + 参考文献。
中译注本：`08_source_code/SY02-58_几何Langlands笔记Ran空间上的范畴/`（全译，6 节）。

本集是底本的机器可读卡片：把全文的论证主线拆成「概念—定理—推导—校正」四类条目，每张卡给出底本页码、逐字英文引文与译稿锚点，供后续检索与复核。

## 口径

- **页码**：`pages` 与 `pdf_pages` 都取底本 PDF 页序 1–19，与页脚印刷页码一致（第 1 页为标题页），故一律不写 `page_note`。
- **引文**：`quote` 为英文原文逐字，取自 PDF 文本层（`工程文件/work/src/pdfpage/pNN.txt`），已去行末连字符、压缩空白；公式被文本层压平时以页面图为准，引文只截取不含复杂公式的完整句段。
- **锚点**：`anchor` 指向中译注本译稿的行号区间（`源码/chunks/sNN.tex:L起-L止`），是"这句话在译稿的哪里"的机械可解析答案；原文页码由 `pages` 给出。
- **层级**：底本使用 Theorem / Proposition / Lemma / Corollary / Remark；卡片 `theorems[].name` 与 `kind` 不升不降。底本共享 `subsubsection` 计数器，编号形如 `1.3.2`，卡片照写；无编号的 Remark 在卡片里注明"底本未编号"。
- **术语**：与 `工程文件/work/glossary.tsv` 一致。

## 文件

```
sy0258/
  README.md            本文件
  cards/concept/*.json
  cards/theorem/*.json
  cards/derivation/*.json
  cards/correction/*.json
  tools/qa_quote_check.py   引文与页锚核验（--write 写 QA_quote_check.md）
```

校验：

```bash
python datasets/sy0258/tools/qa_quote_check.py --write
python tools/card_spec_check.py --set sy0258 --strict
```
