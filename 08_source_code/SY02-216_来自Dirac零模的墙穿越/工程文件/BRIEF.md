# SY02-216 BRIEF — 来自 Dirac 零模的墙穿越（Brennan–Moore–Royston）

## 交付物
| 项 | 路径 |
| --- | --- |
| 成品 | `成品/SY02-216_来自Dirac零模的墙穿越.pdf`（51 页，766,231 字节，sha256 前 16 位 `d2800e21a018140d`） |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch09.tex`、`源码/chunks/sample.tex`、`源码/refs.tex`、`源码/front/导读.tex` |
| 图件 | `源码/figures/SU3Defects.pdf`（arXiv 源原件，trim/scale 照原文） |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`（40 条）、`02-命题.tsv`（23 条）、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/BRIEF.md`、`工程文件/STATUS.md`、`工程文件/work/`（通读笔记、疑点清单 14 条、glossary 184 条、definitions 16 条、10 张契约、10 张衔接卡、check_report.md、chunks.json、pages/、fulltext.txt、arxiv_src/） |
| 发表元数据 | `03_translations_meta/SY02-216/投稿信息.md` |

## 方法
1. 底本 arXiv:1805.08783v3，直接使用作者 LaTeX 源 `WCDv3.tex`（ASCII，3107 行）：公式、编号、标签、参考文献逐字照录；PDF 页面文本（`work/fulltext.txt`）只用于通读与页锚。
2. 宏策略：自源文件宏区程序化提取 330 行宏定义入 `main.tex` preamble（剔除 MnSymbol 字体声明、批注/练习宏与单字母重定义 `\a\b\t` 等危险项）；`\llangle/\rrangle` 以 `\langle\!\langle` 等价替代；AMS 类禁用的旧式字体命令（\rm/\bf/\cal）以内核定义恢复。
3. 排版沿用仓库派工标准：amsart 11pt + ctex(fandol) + \ysrc 页锚（底本 PDF 页）+ \zhnote 译注；节标题加粗居中；TOC 单独起页。
4. 已知工具链坑（已修，见 STATUS）：fontspec 默认 math 重映射在 amsart 的 \Small/\footnotesize 下使数学字体族未定义 → `\PassOptionsToPackage{no-math}{fontspec}`；原文 align 多行块用裸 \cr（单编号），新版 amsmath 不容忍 → 以「非末行 \nonumber\\」复现同一编号位置。
5. 分块 10 块（ch01–ch09 译文 + ch10 参考文献→refs.tex）；每块译前契约见 `work/contracts/`，衔接卡见 `work/handoff/`。
6. 译注 11 条，均带 [来源：…]（A 级：原文自证/交叉验算，或原始文献 [13][14][20][43][45][46][54]）。

## 完稿对账
| 项 | 值 |
| --- | --- |
| 成品页数 | 51（导读 p1–3、目录 p4、正文 p5–28、附录 p28–47、文献 p48–51） |
| 成品字节 / sha256 前 16 | 766,231 / `d2800e21a018140d` |
| 三遍 xelatex | 0 error / 0 Overfull / 0 Underfull / 0 Missing character（仅 1 条 FandolSong sc 形状替换警告，与 SY02-102 同，无害） |
| 块数 | 10（ch01–ch09 译文 + ch10 文献）；样板段 sample.tex 另计 |
| 各块汉字 | ch01 1786 / ch02 3585 / ch03 4883 / ch04 3984 / ch05 865 / ch06 2347 / ch07 1103 / ch08 404 / ch09 2289（合计 21,246） |
| 译注 / 作者脚注 | 11 / 16（全译） |
| 术语 / 定义 / 疑点 | 184 / 16 / 14（未解 0） |
| 公式编号 | (2.1)–(2.40)、(3.1)–(3.38)、(4.1)–(4.36)、(A.1)–(A.24)、(B.1)–(B.20)、(C.1)–(C.28)、(D.1)–(D.15)、(E.1)–(E.35)，与原文逐一对应（脚本核对连续性与总数） |
| 图 | 1 张（图 1，成品 p22），编号与原文一致 |
| 参考文献 | 62 条，[1]–[62] 与原文一致 |
| gate / check | 通过 / 全部通过（黑名单 0、译注来源缺失 0、引用闭合、残留 0） |
