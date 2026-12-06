# work/src 说明（本目录的英文原文切片不入库）

本目录在**本机**保存底本 PDF 的逐页文本抽取与英文原文切片，仅供页锚对齐、术语对照与 `check_terms.py` 使用。

底本为在版期刊文献（Astérisque **370**, 2015），按仓库 `COMPLIANCE` R3 / `L4 禁入` 口径：

- `pdfpage/*.txt`、`pdftext.txt`、`sNN.tex`、`refs.tex` **不得入库**（`.gitignore` 已排除）；
- 入库的只有派生元数据：`glossary.tsv`、`sections.json`、`labels.tsv`、`page_offsets.json`、
  `_numbering.json`、`条目总表.tsv`、`术语使用统计.txt`、`异译黑名单.tsv`；
- 需要重建时，在本机运行 `工程文件/tools/prep/` 下的脚本（`prep_source.py` 切分与页锚、
  `align_pages.py` 词级对齐、`fix_anchor_math.py` 锚点出公式、`mk_macros.py` 抽宏），
  输入为底本 PDF 与作者自存 `source.tex`（均不入库）。
