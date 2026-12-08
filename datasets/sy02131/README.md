# sy02131 · Li–Nadler《椭圆曲线上半稳定丛的均匀化》资料卡集

底本：Penghui Li, David Nadler, *Uniformization of semistable bundles on elliptic curves*, arXiv:1510.08762v4（2020-12-30），**44 页，11 节**，英文。
中译注本：`08_source_code/SY02-131_椭圆曲线上半稳定丛的均匀化（Li–Nadler）/`（全译，正文 9 节 + 附录 A/B）。

本集是底本的机器可读卡片：把全文的论证主线拆成「概念—定理—推导—勘误」四类条目，每张卡给出底本 PDF 页码、逐字英文引文与译稿页锚，供后续检索与复核。

## 口径

- **页码**：`pages` 与 `pdf_pages` 都取底本 PDF 页序 1–44（第 1 页为标题页）。文字层有 Symbol 字体缺失（`ℳ`、`⊗` 等被压平），故引文只截取不含缺失字形的句段。
- **引文**：`quote` 为英文原文逐字，取自底本 PDF 文本层（`工程文件/work/src/pdfpage/pNN.txt`，由 `sy02129_text.txt` 按页切出），核验时做「连字归一 → NFKC → 折叠空白」。
- **锚点**：`anchor` 指向中译注本译稿中该页起点的 `\srcpage{页码}` 行（`源码/chunks/sNN.tex:行号`），是“这一页的译文从哪一行开始”的机械可解析答案；原文页码由 `pages` 给出。
- **验证**：`verification.checks[]` 每条为 `{entry, url, asserts, verdict}`，只允许真实可点开的 E1（底本 arXiv PDF 页锚）与 E2（译稿源码锚点）。
- **层级**：底本使用 `Theorem / Proposition / Corollary / Lemma / Definition / Remark / Example / Claim / Conjecture / Consequence`，卡片 `theorems[].name` 与 `kind` 不升不降。
- **术语**：与 `工程文件/work/glossary.tsv`（120 条，冻结）一致；`opers`、`Betti Langlands` 等保留或半译。

## 文件

```
datasets/sy02131/
  README.md            本文件
  SCHEMA.md            字段与校验口径
  index.jsonl          每卡一行的索引（id/type/track/title/summary/pages/aliases/status/path）
  QA_quote_check.md    引文与页锚核验报告（工程文件/tools/qa_quote_check.py --write 生成）
  cards/concept/*.json
  cards/theorem/*.json
  cards/derivation/*.json
  cards/correction/*.json
```

校验：

```bash
python 08_source_code/SY02-131_椭圆曲线上半稳定丛的均匀化（Li–Nadler）/工程文件/tools/qa_quote_check.py
python tools/card_spec_check.py --set sy02131 --strict
```

## 规模

51 张（定理 23 / 概念 21 / 推导 5 / 勘误 2）；sources 54 条，引文与页锚严格核验 51/51 卡、54/54 条通过。
