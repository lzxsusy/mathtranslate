# gaiotto16：Gaiotto《边界条件的 S-对偶与几何 Langlands 纲领》资料卡

来源：Davide Gaiotto, *S-duality of boundary conditions and the Geometric Langlands program*,
arXiv:1609.09030v2 [hep-th], 8 Nov 2016；57 页 PDF，正文原书页 1–54，参考文献 p.52–54。
底本与译注本见 `08_source_code/SY02-61_S对偶边界条件与几何Langlands（Gaiotto）/`。

## 范围与口径

- 本集只覆盖该论文，不把讲义、综述或作者后续工作混入。
- 卡是中文重写（`rights = rewritten`），不是原文翻译；逐字引文只放在 `sources[].quote`。
- 页码一律用**印刷页**（PDF 页 = 印刷页 + 3；`pdf_pages` 仅在需要时登记）。
- 物理陈述与数学陈述分开：论文中的“期望/猜想/应将”不得写成已证定理。
- 术语以 `08_source_code/SY02-61.../工程文件/work/glossary.tsv` 与
  `01_corpus_zh/数语规范/TERMS.tsv` 为准；`shtuka`/`oper`/`BAA`/`BBB` 等按工程约定保留。

## 卡片

共 **30 张**（`concept` 30 张），覆盖论文 §1–§10 与附录 A–D。
卡片文件在 `cards/concepts/`；`index.jsonl` 由 `tools/build_index.py` 生成，
`related` 只指向本集已存在的 id；`md/index.md` 是可读索引。

- 每张卡带印刷页、逐字英文引文、`pages/pNNN.txt` 锚点与 `pdf_pages`。
- `verification.jsonl` 记录每卡的 `source-only` 核验状态。
- 物理期望与数学陈述分开；论文没有定理环境，卡中不自造编号。

## 校验

```bash
python tools/card_spec_check.py --set gaiotto16 --strict
```

`verification.status = source-only` 表示只据论文原文核对，未做外部 nLab/文献复核。
