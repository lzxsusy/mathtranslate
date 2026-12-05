# SY02-109 BRIEF — Jones 多项式与 Khovanov 同调两讲（Witten）

## 交付物
| 项 | 路径 |
| --- | --- |
| 成品 | `成品/SY02-109_Jones多项式与Khovanov同调两讲（Witten）.pdf` |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch08.tex`、`源码/refs.tex`、`源码/front/导读.tex` |
| 图件 | `源码/figures/`（11 张，由 arXiv 源 EPS/PDF 裁切；原件在 `源码/figorig/`） |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`（22 条）、`02-命题.tsv`（11 条）、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/}` |
| 发表元数据 | `03_translations_meta/SY02-109/投稿信息.md` |

## 方法
1. 底本 arXiv:1401.6996v1，直接使用作者 LaTeX 源（MacRoman → UTF-8），公式编号 (1.1)–(2.15) 与图号 1–11 保持原文。
2. 版面沿用仓库派工标准（amsart + ctex/fandol，\ysrc 页锚、\zhnote 译注）；图按原比例裁切后嵌入。
3. 八块分工：ch01 顶点模型与 CS；ch02 体积猜想；ch03 厚片；ch04 四维表述与电磁对偶；ch05 上同调与五维提升；ch06 Floer/偶奇/扭曲系数；ch07 边界条件与配边；ch08 三维约化与投影。
4. 译注 4 条，均带 [来源：…]；术语 35 条入 glossary，定义 12 条入 definitions。

## 完稿对账
| 项 | 值 |
| --- | --- |
| 成品页数 | 23 |
| 成品字节 | 526,508 |
| sha256（前 16） | `9474d05ec2dd9f7b` |
| 三遍 xelatex | 0 error / 0 Overfull / 0 Underfull / 0 Missing character |
| 块数 | 8 |
| 各块汉字 | ch01 1989 / ch02 1718 / ch03 918 / ch04 1893 / ch05 2218 / ch06 1145 / ch07 1276 / ch08 667（合计 11,824） |
| 译注 | 4 |
| 术语 / 定义 / 疑点 | 35 / 12 / 10（未解 0） |
| 公式与图 | (1.1)–(1.26)、(2.1)–(2.15)；图 1–11，编号一致 |
| gate | 通过 |
| check | 全部通过 |
| 编号一致性 | 节 1–2、公式、图、文献 [1]–[47] 与原文一致 |
