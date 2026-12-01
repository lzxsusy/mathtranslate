# BRIEF —— SY02-25《顶点代数与代数曲线（第二版）》中译注本

## 一、底本

| 项 | 内容 |
| --- | --- |
| 书名 | *Vertex Algebras and Algebraic Curves*, Second Edition |
| 作者 | Edward Frenkel, David Ben-Zvi |
| 出版 | American Mathematical Society, Colloquium Publications, Vol. 61（2004 年第二版） |
| 底本 | 本机 PDF，412 页，A4，文字层可抽（master.dvi / dvips 产物） |
| 页码口径 | 原书印刷页 = PDF 页 − 12；PDF 第 13 页为正文第 1 页 |
| 底本身份核验 | SHA256 `d3ce7fc6…dcb30`，Title 元数据 `master.dvi`，2008-07-28 生成 |

底本 PDF 只存于仓外 `_底本/SY02-25/`，**不入仓**（04_playbook/17 §3.3）。

## 二、翻译范围

1. 全书正文：Introduction（pp.1–10）、第 1–20 章（pp.11–374）、Appendix A（pp.375–382）。
2. 术语与文献：Bibliography 保留原文条目（不译书名，不加中译），正文引用按原书；Index 不译，改为中英术语对照表（`back/notation.tex`）。
3. 原书 "List of Frequently Used Notation"（pp.397–400）整理为中文记号表。

## 三、交付物

| 路径 | 内容 |
| --- | --- |
| `源码/` | `main.tex` + `preamble.tex` + `front/` + `chunks/*.tex` + `back/` + `tools/` |
| `工程文件/BRIEF.md` | 本文件 |
| `工程文件/STYLE_GUIDE.md` | 术语、记号、公式、译注体例 |
| `工程文件/施工计划.md` | 结构页表、块划分、验收门 |
| `工程文件/work/glossary.tsv` | 术语表（英—中—依据—首现） |
| `工程文件/work/通读笔记.md`、`疑点清单.tsv` | 通读产物 |
| `工程文件/work/contracts/*.md` | 每块译前契约 |
| `工程文件/block-reports/*` | 每块交稿报告与公式修正登记 |
| `工程文件/勘误表.md` | 原文缺陷登记（照排 + 译注） |
| `工程文件/STATUS.md` | 工程状态与欠账 |
| `工程文件/deliverable/*.pdf` | 成品 PDF |
| `资料卡/` | 五件套 + `index.jsonl` 对齐卡 |

## 四、验收（G0–G7，详见施工计划）

- 单块：`python tools/check_chunk.py <block>` → error 0、missing char 0。
- 整书：xelatex 三遍 → 0 error、0 undefined reference、0 missing character；Overfull ≤ 每 100 页 5 条。
- 目录与交叉引用：`\tableofcontents` 完整，`\ref`/`\eqref` 无 ??。
- 目检：每章首页 + 抽查页（图表不出界、公式不溢出、页眉页脚正常）。
- 结构审计：括号、`$`、环境、label、编码五项齐全。

## 五、合规红线

1. 不把底本 PDF、扫描页、出版社原文图片放进仓库。
2. 正文不出现本机绝对路径。
3. 不提交 `__pycache__`、`*.aux`、`*.log`（成品保留一份编译日志作证）、`*.synctex.gz`、`_build/`。
4. 不 `git push`；提交推送由每日同步任务负责。
5. 英文短引 ≤120 字符，只引必要片段。
