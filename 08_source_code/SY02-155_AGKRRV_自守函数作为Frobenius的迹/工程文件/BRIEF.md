# 工程简报 · SY02-155 自守函数作为 Frobenius 的迹

## 底面信息

- 作者：D. Arinkin、D. Gaitsgory、D. Kazhdan、S. Raskin、N. Rozenblyum、Y. Varshavsky
- 题名：*Automorphic functions as the trace of Frobenius*
- 版本：arXiv:2102.07906v2（2022-06-03），53 页英文。
- 底本 PDF：`工程文件/work/底本.pdf`（L4，不入库）；英文 LaTeX 源：`工程文件/work/原文.tex`（L4，不入库）。
- 队列：`_meta/文献补遗.tsv` 的 LL-C29（`_meta/翻译队列_47篇_首批工程计划_2026-12-14.md`）。

## 结构

6 节（§0 引言 + §1 Hecke 作用 + §2 LocSys^restr 上的拟凝聚层 + §3 shtuka 上同调互反律 + §4 迹的计算 + §5 局部项 + §6 真局部项与 Serre 局部项比较）。

## 分块策略

正文按原文 LaTeX 源行号切为 9 块（每块约 23–26K 字符），块界在节/小节边界且环境深度为 0；每块一张译前契约（已审），术语先冻结后开译。参考文献不译，保留在 `源码/refs.tex`。
逐块表见 `工程文件/work/pagerange.tsv` 与 `contracts/`。

## 交付物

| 项 | 路径 |
|---|---|
| 成品 | `成品/SY02-155_自守函数作为Frobenius的迹.pdf`（60 页） |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch09.tex`、`源码/refs.tex` |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/,handoffs/,verify_chunk.py}` |
| 交接 | `HANDOFF.md`、`版权与署名.md`、`03_translations_meta/SY02-155/投稿信息.md` |

## 译文要点与决定

- 采用 arXiv LaTeX 电子源直译，数学内容零改动；原文笔误照录并在译注与 `资料卡/04-术语文献勘误.md` 登记。
- 术语统一按 `glossary.tsv`/`TERMS.tsv`；Lead 裁定并统一 tempered→缓增、proper（态射）→紧合等。
- 编译：amsart + ctex/fandol 10pt；xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character。
- 质检：`translate_kit.py gate` 与 `check` 通过；`check_delivery.py` 通过；数学片段核对全部块 missing=0。
- 成品：`SY02-155_自守函数作为Frobenius的迹.pdf`，60 页，正文 17239 汉字，译注 44 条，sha256 前 16 位 `0618d2c5d6e66c2d`。
