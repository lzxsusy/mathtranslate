# 工程简报 · SY02-156 幂零奇异支撑自守层的对偶

## 底面信息

- 作者：D. Arinkin、D. Gaitsgory、D. Kazhdan、S. Raskin、N. Rozenblyum、Y. Varshavsky
- 题名：*Duality for automorphic sheaves with nilpotent singular support*
- 版本：arXiv:2012.07665v2（2022-05-17），91 页英文。
- 底本 PDF：`工程文件/work/底本.pdf`（L4，不入库）；英文 LaTeX 源：`工程文件/work/原文.tex`（L4，不入库）。
- 队列：`_meta/文献补遗.tsv` 的 LL-C28（`_meta/翻译队列_47篇_第二批工程计划_2026-12-15.md`）。

## 结构

0 引言 + §1 Shv_Nilp(Bun_G) 及其变体 + §2 Shv_Nilp(Bun_G) 的 Verdier 对偶 + §3 Shv_Nilp(Bun_G) 的非标准对偶 + §4 幂零奇异支撑层的内蕴刻画 + §5 Shv_Nilp(Bun_G) 上的 Serre 函子 + 附录 A–C。

## 分块策略

正文按原文 LaTeX 源行号切为 14 块（每块约 10–25K 字符），块界在节/小节边界且环境深度为 0；每块一张译前契约（已审），术语先冻结后开译。参考文献不译：SY02-156 保留 `源码/refs.tex`（thebibliography）；SY02-157 使用 `源码/refs.tex`（由底本 bbl 转换的标准 thebibliography；因本机 biblatex 版本比底本 bbl 格式新，转换后引用键与标签保持一致）。
逐块表见 `工程文件/work/pagerange.tsv` 与 `contracts/`。

## 交付物

| 项 | 路径 |
|---|---|
| 成品 | `成品/SY02-156_幂零奇异支撑自守层的对偶.pdf`（105 页） |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch14.tex`、`源码/refs.tex` 或 `源码/main.bbl` |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/,handoffs/,verify_chunk.py}` |
| 交接 | `HANDOFF.md`、`版权与署名.md`、`03_translations_meta/SY02-156/投稿信息.md` |

## 译文要点与决定

- 采用 arXiv LaTeX 电子源直译，数学内容零改动；原文笔误照录并在译注与 `资料卡/04-术语文献勘误.md` 登记。
- 术语统一按 `glossary.tsv`/`TERMS.tsv`；Lead 裁定：SY02-156 的 miraculous 系列保留英文、首现括注中文；SY02-157 的 generation→生成、affine Grassmannian→形 依本工程 glossary。
- 编译：amsart + ctex/fandol 10pt；xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character。
- 质检：`translate_kit.py gate` 与 `check` 通过；`check_delivery.py` 通过；数学片段核对全部块 missing=0。
- 成品：`SY02-156_幂零奇异支撑自守层的对偶.pdf`，105 页，正文 26286 汉字，译注 69 条，sha256 前 16 位 `178e9bb2c1cdeec9`。
