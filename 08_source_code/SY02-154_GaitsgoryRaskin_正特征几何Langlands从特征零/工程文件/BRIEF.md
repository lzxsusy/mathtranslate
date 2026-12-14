# 工程简报 · SY02-154 正特征下的几何 Langlands 对应：从特征零出发

## 底面信息

- 作者：Dennis Gaitsgory、Sam Raskin
- 题名：*Geometric Langlands in positive characteristic from characteristic zero*
- 版本：arXiv:2508.02237v1（2025-08-04），77 页英文。
- 底本 PDF：`工程文件/work/底本.pdf`（L4，不入库）；英文 LaTeX 源：`工程文件/work/原文.tex`（L4，不入库）。
- 队列：`_meta/文献补遗.tsv` 的 LL-H01（`_meta/翻译队列_47篇_首批工程计划_2026-12-14.md`）。

## 结构

10 节（引言 + §1 Langlands 函子 + §2 特征 0 证明 + §3 特殊化函子 + §4 构造次数 + §5 性质 (A) + §6 局部非循环 + §7 Poincaré 非循环 + §8 !/* 比较 + §9 Eisenstein）。

## 分块策略

正文按原文 LaTeX 源行号切为 10 块（每块约 23–26K 字符），块界在节/小节边界且环境深度为 0；每块一张译前契约（已审），术语先冻结后开译。参考文献不译，保留在 `源码/refs.tex`。
逐块表见 `工程文件/work/pagerange.tsv` 与 `contracts/`。

## 交付物

| 项 | 路径 |
|---|---|
| 成品 | `成品/SY02-154_正特征下的几何Langlands对应：从特征零出发.pdf`（84 页） |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch10.tex`、`源码/refs.tex` |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/,handoffs/,verify_chunk.py}` |
| 交接 | `HANDOFF.md`、`版权与署名.md`、`03_translations_meta/SY02-154/投稿信息.md` |

## 译文要点与决定

- 采用 arXiv LaTeX 电子源直译，数学内容零改动；原文笔误照录并在译注与 `资料卡/04-术语文献勘误.md` 登记。
- 术语统一按 `glossary.tsv`/`TERMS.tsv`；Lead 裁定并统一 tempered→缓增、proper（态射）→紧合等。
- 编译：amsart + ctex/fandol 10pt；xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character。
- 质检：`translate_kit.py gate` 与 `check` 通过；`check_delivery.py` 通过；数学片段核对全部块 missing=0。
- 成品：`SY02-154_正特征下的几何Langlands对应：从特征零出发.pdf`，84 页，正文 21724 汉字，译注 48 条，sha256 前 16 位 `18bc6959b6dfd081`。
