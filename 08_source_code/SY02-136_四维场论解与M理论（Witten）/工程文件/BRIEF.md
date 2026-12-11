# 136 BRIEF — 四维场论解与 M 理论

## 交付物

| 项 | 路径 |
| --- | --- |
| 成品 | `成品/SY02-136_四维场论解与M理论（Witten）.pdf` |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch11.tex`、`源码/refs.tex`、`源码/front/导读.tex` |
| 图件 | `源码/figures/newfigs1–6.pdf`（由底本 PS 按墨迹裁切后转 PDF，图题烙在图内） |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/}` |
| 发表元数据 | `03_translations_meta/136/投稿信息.md` |

## 底本

- 作者与题目：Edward Witten，*Solutions Of Four-Dimensional Field Theories Via M Theory*。
- 版本：arXiv:hep-th/9703166v1（1997-03-24 提交），Nucl. Phys. B 500 (1997) 3–42。
- 文件：`工程文件/work/底本.pdf`，48 页。
- 主题：hep-th：M 理论中的四膜—五膜—六膜构型、N=2 库仑分支、Seiberg–Witten 曲线、椭圆模型。
- 结构：见 `资料卡/03-条款索引.md`。

## 分块策略

11 块按节切，不按页均分；块界取自 `工程文件/work/chunks.json`，相邻块共享边界页。每块先出译前契约，审过后再动笔。

| 块 | 底本页 | 覆盖节 | 汉字 |
| --- | --- | --- | --- |
| ch01 | p4–7 | §1、§2、§2.1 | 2,632 |
| ch02 | p7–9 | §2.2 | 1,032 |
| ch03 | p9–12 | §2.3 | 2,952 |
| ch04 | p12–15 | §2.4 | 2,289 |
| ch05 | p15–17 | §2.5 | 1,013 |
| ch06 | p17–19 | §3、§3.1、§3.2 | 2,533 |
| ch07 | p19–21 | §3.3 | 1,405 |
| ch08 | p21–25 | §3.4、§3.5 | 2,211 |
| ch09 | p26–27 | §3.6 | 768 |
| ch10 | p28–30 | §4、§4.1、§4.2 | 2,107 |
| ch11 | p30–36 | §4.3、§4.4 | 2,669 |

合计 21,611 汉字。

## 译文要点

- 原文为 harvmac 源码，先机械转 LaTeX（`工程文件/work/src/src_en.tex`），再按块译；`\eqn\name` 转 `\label{eq:name}` 与 `\eqref`，`\ref\key` 转 `refs.tex` 的 `\bibitem{key}`。
- 页边 `\ysrc{p}` 锚定底本页码；译注 `\zhnote` 均带 ASCII 方括号来源。
- 底本图题印在图内，故图不另排中文图题，正文以“图~$n$”称引。
- 质检：xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character；`translate_kit.py gate` 与 `check` 均通过。
