# SY02-128 BRIEF — 五膜与纽结（Witten）

## 交付物
| 项 | 路径 |
| --- | --- |
| 成品 | `成品/SY02-128_五膜与纽结.pdf` |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch16.tex`、`源码/refs.tex`、`源码/front/导读.tex` |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/}` |
| 发表元数据 | `03_translations_meta/SY02-128/投稿信息.md` |
| 版权 | `版权与署名.md` |

## 方法
1. 底本 arXiv:1101.3216v2（gzip 单文件，非 tar；latin-1 编码），150 页；正文 LaTeX 单文件 6048 行，112 条 bibitem，无图。
2. 版面沿用仓库派工标准（amsart + ctex/fandol，`\ysrc` 页锚、`\zhnote` 译注）；**页锚用 PDF 页号**（p1 标题页、p2–p6 目录、p7 起正文）。
3. 页码映射用 synctex：把原文编译为同构 150 页 PDF，解析 `tag=1` 行号得 page→line；切 16 块 × 9 页（p7–150），块起点取该页首行所在段落起点。
4. 原文 65 个 `\def` 宏全部提前到 `main.tex` 导言区（已用脚本验证宏在定义前无使用，取每宏最后一次定义）；字体宏 `\eurm/\eusm/\cmmib` 替换为 `\mathcal/\mathbf`。
5. 8 路 subagent 并行译块（两批），每块自检 `_work/try_chunk.py` 必须 0-0-0-0；译注全部带 ASCII 方括号来源；公式、label、cite 键原样保留。
6. 术语 167 条入 glossary、定义 12 条入 definitions、疑点 10 条全部结案；资料卡五件套。
7. 成品页回填：对成品 PDF 开 `-synctex=1` 重编译，用 synctex 把每个 `\ysrc{N}` 所在行映射到成品页，建立原文页→成品页表，回填 `02-命题.tsv` 与 `03-条款索引.md` 的「成品页」列。

## 完稿对账
| 项 | 值 |
| --- | --- |
| 成品页数 | 106 |
| 成品字节 | 1,148,925 |
| sha256（前 16） | ada9b4f06083a2ea |
| 三遍 xelatex | 0 error / 0 Overfull / 0 Underfull / 0 Missing character |
| 块数 | 16 |
| 各块汉字 | ch01 5,965 / ch02 4,521 / ch03 4,498 / ch04 4,852 / ch05 5,101 / ch06 4,935 / ch07 3,541 / ch08 4,733 / ch09 5,161 / ch10 5,598 / ch11 4,791 / ch12 5,140 / ch13 5,467 / ch14 5,621 / ch15 5,496 / ch16 787；合计 76,207 |
| 译注 | 95 条（缺来源 0） |
| 术语 / 定义 / 疑点 | 167 / 12 / 10（未解 0） |
| gate | 通过（2026-12-07 20:15 与 20:48 两次） |
| check | 全部通过（16 块 218,587 字符；黑名单 0；引用闭合；无残留） |
