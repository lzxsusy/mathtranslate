# 137 BRIEF — 四维新的 $\mathcal N=2$ 超共形场论

## 交付物

| 项 | 路径 |
| --- | --- |
| 成品 | `成品/SY02-137_四维新的N=2超共形场论（Witten）.pdf` |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch05.tex`、`源码/refs.tex`、`源码/front/导读.tex` |
| 图件 | 无（底本无图） |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/}` |
| 发表元数据 | `03_translations_meta/137/投稿信息.md` |

## 底本

- 作者与题目：P. C. Argyres、M. R. Plesser、N. Seiberg、E. Witten，*New N=2 Superconformal Field Theories In Four Dimensions*。
- 版本：arXiv:hep-th/9511154v1（1995-11-22 提交），Nucl. Phys. B 461 (1996) 71–84。
- 文件：`工程文件/work/底本.pdf`，16 页。
- 主题：hep-th：N=2 超共形场论、SU(2) QCD 的不动点、Seiberg–Witten 曲线的退化、准齐次奇异曲线。
- 结构：见 `资料卡/03-条款索引.md`。

## 分块策略

5 块按节切，不按页均分；块界取自 `工程文件/work/chunks.json`，相邻块共享边界页。每块先出译前契约，审过后再动笔。

| 块 | 底本页 | 覆盖节 | 汉字 |
| --- | --- | --- | --- |
| ch01 | p4 | §1、§2 | 1,602 |
| ch02 | p5–7 | §2.1 | 2,143 |
| ch03 | p7–9 | §3、§3.1、§3.2 | 2,451 |
| ch04 | p9–11 | §3.2 末段、§3.3、§3.4 | 1,658 |
| ch05 | p12–13 | §3.5、结论、致谢 | 926 |

合计 8,780 汉字。

## 译文要点

- 原文为 harvmac 源码，先机械转 LaTeX（`工程文件/work/src/src_en.tex`），再按块译；`\eqn\name` 转 `\label{eq:name}` 与 `\eqref`，`\ref\key` 转 `refs.tex` 的 `\bibitem{key}`。
- 页边 `\ysrc{p}` 锚定底本页码；译注 `\zhnote` 均带 ASCII 方括号来源。
- 底本图题印在图内，故图不另排中文图题，正文以“图~$n$”称引。
- 质检：xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character；`translate_kit.py gate` 与 `check` 均通过。
