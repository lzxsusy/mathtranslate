# sy02124 · Gaitsgory《DG 范畴通论》资料卡集

底本：Dennis Gaitsgory, *Notes on Geometric Langlands: Generalities on DG Categories*, 2012，17 页，6 节。
中译注本：`08_source_code/SY02-124_几何Langlands笔记DG范畴/`（全译，正文 6 节 + 参考文献）。

本集把 17 页笔记的论证主线拆成 34 张机器可读卡片：概念（concept）、定理/引理/命题（theorem 目录，`type=concept` + `kind`）、推导（derivation）、勘误（correction）。每张卡给出底本页码、逐字英文引文、译稿行锚与 `unit_id`，供检索与复核。

## 口径

- **页码**：`pages` 与 `pdf_pages` 都取底本 PDF 页序 1–17（第 1 页为标题页），与页眉印刷页码一致。
- **引文**：`quote` 为英文原文逐字，取自 `工程文件/work/src/pdfpage/pNN.txt`（PyMuPDF 文字层），已去行末连字符、压缩空白；公式被压平处只截取不含复杂公式的完整句段。
- **锚点**：`anchor` 指向译稿 `源码/chunks/sNN.tex:L起-L止` 的行号区间。
- **编号**：底本条目编号 = 小节号.序号（`2.1.6`），全篇 52 个编号条目，卡片照抄，不升不降。
- **unit_id**：`LG-SY02-124-{D|T|P|E}-NNNN`，D=概念、T=定理、P=推导、E=勘误。
- **术语**：与 `工程文件/work/glossary.tsv` 及 `01_corpus_zh/数语规范/几何Langlands术语表_v2.tsv` 一致。

## 文件

```
datasets/sy02124/
  README.md             本文件
  SCHEMA.md             字段与校验口径
  CARD_WORKER.md        卡片作业书
  ID_MANIFEST.md        34 张卡的 id 清单
  MAP.md                原文页 → 卡片（tools/gen_map.py 生成）
  QA_quote_check.md     引文/锚点抽查（tools/qa_quote_check.py 生成）
  cards/{concept,theorem,derivation,correction}/*.json
  index.jsonl           由 tools/gen_index.py 生成
  verification.jsonl    由 tools/gen_index.py 生成
  tools/gen_index.py    --check 只校验
  tools/gen_map.py      生成 MAP.md
  tools/qa_quote_check.py 引文与锚点抽查
```

校验：

```bash
python datasets/sy02124/tools/gen_index.py --check
python datasets/sy02124/tools/qa_quote_check.py
python tools/card_spec_check.py --set sy02124 --strict
```
