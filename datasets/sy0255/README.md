# sy0255 · Gaitsgory《GL(2) 情形几何 Langlands 猜想证明纲要》资料卡集

底本：Dennis Gaitsgory, *Outline of the proof of the geometric Langlands conjecture for GL(2)*, Astérisque 370 (2015), 1–112；arXiv:1302.2506v3（2013-02-12），95 页，英文，12 节。
中译注本：`08_source_code/SY02-55_几何Langlands猜想GL2证明纲要/`（全译，正文 12 节 + 参考文献）。

本集是底本的机器可读卡片：把全文的论证主线拆成「概念—定理—推导」三类条目，每张卡给出底本页码、逐字英文引文与译稿锚点，供后续检索与复核。

## 口径

- **页码**：`pages` 与 `pdf_pages` 都取底本 PDF 页序 1–95，与页眉印刷页码一致（第 1 页为标题页），故一律不写 `page_note`。
- **引文**：`quote` 为英文原文逐字，取自 arXiv 版 PDF 文本层（`工程文件/work/src/pdfpage/pNNN.txt`），已去行末连字符、压缩空白；公式被文本层压平时以 TeX 源码为准，引文只截取不含复杂公式的完整句段。
- **锚点**：`anchor` 指向中译注本译稿的行号区间（`源码/chunks/sNN.tex:L起-L止`），是“这句话在译稿的哪里”的机械可解析答案；原文页码由 `pages` 给出。
- **验证**：`verification.checks[]` 每条为 `{entry, url, asserts, verdict}`，只允许真实可点开的 E1（底本 arXiv PDF 页锚、TeX 源码 arXiv:1302.2506）与 E2（文中引用的原始论文、nLab、Stacks）。`verification` 只是线索，不是证据；卡片的证据是 `sources[].quote` 与原文页。
- **层级**：底本使用 `Theorem / Proposition / Corollary / Lemma / Definition / Remark / Conjecture / Quasi-Theorem`，卡片 `theorems[].name` 与 `kind` 不升不降；底本共享 `subsubsection` 计数器，编号形如 `6.7.2`，卡片照写。
- **术语**：与 `工程文件/work/glossary.tsv` 一致；opers 保留不译。

## 文件

```
sy0255/
  README.md            本文件
  SCHEMA.md            字段与校验口径
  MAP.md               原文页码 → 卡片（由 tools/gen_map.py 生成）
  cards/concepts/*.json
  cards/derivations/*.json
  index.jsonl          由 tools/gen_index.py 生成
  verification.jsonl   由 tools/gen_index.py 生成（每卡一行）
  tools/gen_index.py   生成 index.jsonl 与 verification.jsonl，--check 只校验
  tools/gen_map.py     生成 MAP.md
  tools/reconcile.py   修 related 断链、pages 类型等机械问题
```

校验：

```bash
python datasets/sy0255/tools/gen_index.py --check
python tools/card_spec_check.py --set sy0255 --strict
```
