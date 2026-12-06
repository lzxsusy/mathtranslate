# 成品交付说明

- 成品：`SY02-55_几何Langlands猜想GL2证明纲要_中译注本_v1.0.pdf`（97 页 A4，xelatex 3 遍，0 error、0 overfull/underfull 告警超阈）
- sha256 `11383e775ca2e88b44418dea56e1cf4373a0260b92fc097e499e748fda658a91`
- 底本：Dennis Gaitsgory, *Outline of the proof of the geometric Langlands conjecture for GL(2)*,
  arXiv:1302.2506v3（96 页）；期刊版 Astérisque **370** (2015), 1–112。
- 权利：底本为在版期刊文献，按仓库 `COMPLIANCE` R3 与 `RELEASE_REGISTER.csv` 的「Release 外链」口径，
  **成品 PDF 不入仓**（`.gitignore` 已排除本目录下 PDF），由 AtomGit Release 附件发布。
- 重建：`python 工程文件/tools/build_book.py --out <本文件名>`（需 xelatex，MiKTeX）。

## 审校后修订（2026-12-06 第二轮）

独立审校（`工程文件/reports/审校.md`）指出 P0 两类 92 处，已全部处理：

- 公式编号：补 `\numberwithin{equation}{section}`，成品公式号恢复为 (0.1)–(11.5)，与正文 58 个公式引用逐一核对，无悬空引用。
- 公式字符：`s07` 4 处 `\LocSys_{\cP}` 恢复为与底本一致的 `\LocSys_\cP`；`s06` 箭头上的 `\text{式 (5.3)}` 还原为 `(5.3)`。
- 目录：`\setcounter{tocdepth}{2}`，不再收录 252 条空 `\sssec` 行，成品 104 → 97 页。
- 行首标点：5 处公式后孤立标点改为「标点前置」，成品全文无行首标点。
- 术语与体例：`图式`→`图表`（4 处）、`全纯性`→`完整性（holonomic）`、`对质`→`对照`（2 处）、`本小节`→`本节`（3 处）、全角文献括号 11 处改半角、s12 重复 `\srcpage{95}` 删除、s12 拟定理 9.6 加「存疑」译注。
