# 成品交付说明

- 成品：`SY02-55_几何Langlands猜想GL2证明纲要_中译注本_v1.0.pdf`（104 页 A4，xelatex 3 遍，0 error）
- sha256：`0625f496083f451135bb69e966621b3280036f14728ff4ac359b34d8e835ab2b`
- 底本：Dennis Gaitsgory, *Outline of the proof of the geometric Langlands conjecture for GL(2)*,
  arXiv:1302.2506v3（96 页）；期刊版 Astérisque **370** (2015), 1–112。
- 权利：底本为在版期刊文献，按仓库 `COMPLIANCE` R3 与 `RELEASE_REGISTER.csv` 的「Release 外链」口径，
  **成品 PDF 不入仓**（`.gitignore` 已排除本目录下 PDF），由 AtomGit Release 附件发布。
- 重建：`python 工程文件/tools/build_book.py --out <本文件名>`（需 xelatex，MiKTeX）。
