# 工程简报 · SY02-157 临界水平仿射 Beilinson–Bernstein 局部化

## 底面信息

- 作者：Sam Raskin、David Yang
- 题名：*Affine Beilinson–Bernstein localization at the critical level*
- 版本：arXiv:2203.13885v1（2022-03-28），31 页英文。
- 底本 PDF：`工程文件/work/底本.pdf`（L4，不入库）；英文 LaTeX 源：`工程文件/work/原文.tex`（L4，不入库）。
- 队列：`_meta/文献补遗.tsv` 的 LL-C30（`_meta/翻译队列_47篇_第二批工程计划_2026-12-15.md`）。

## 结构

§1 引言 + §2 Moy–Prasad 预备 + §3 Kac–Moody 范畴 + §4 不变子范畴 + §5 生成 + §6 正合性 + §7 有界性 + 附录 A 张量积与 t-结构。

## 分块策略

正文按原文 LaTeX 源行号切为 5 块（每块约 10–25K 字符），块界在节/小节边界且环境深度为 0；每块一张译前契约（已审），术语先冻结后开译。参考文献不译：SY02-156 保留 `源码/refs.tex`（thebibliography）；SY02-157 使用 `源码/refs.tex`（由底本 bbl 转换的标准 thebibliography；因本机 biblatex 版本比底本 bbl 格式新，转换后引用键与标签保持一致）。
逐块表见 `工程文件/work/pagerange.tsv` 与 `contracts/`。

## 交付物

| 项 | 路径 |
|---|---|
| 成品 | `成品/SY02-157_临界水平仿射Beilinson-Bernstein局部化.pdf`（30 页） |
| 源码 | `源码/main.tex`、`源码/chunks/ch01–ch05.tex`、`源码/refs.tex` 或 `源码/main.bbl` |
| 资料卡 | `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md` |
| 工程记录 | `工程文件/work/{通读笔记.md,疑点清单.tsv,glossary.tsv,definitions.tsv,chunks.json,contracts/,handoffs/,verify_chunk.py}` |
| 交接 | `HANDOFF.md`、`版权与署名.md`、`03_translations_meta/SY02-157/投稿信息.md` |

## 译文要点与决定

- 采用 arXiv LaTeX 电子源直译，数学内容零改动；原文笔误照录并在译注与 `资料卡/04-术语文献勘误.md` 登记。
- 术语统一按 `glossary.tsv`/`TERMS.tsv`；Lead 裁定：SY02-156 的 miraculous 系列保留英文、首现括注中文；SY02-157 的 generation→生成、affine Grassmannian→形 依本工程 glossary。
- 编译：amsart + ctex/fandol 10pt；xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character。
- 质检：`translate_kit.py gate` 与 `check` 通过；`check_delivery.py` 通过；数学片段核对全部块 missing=0。
- 成品：`SY02-157_临界水平仿射Beilinson-Bernstein局部化.pdf`，30 页，正文 13550 汉字，译注 25 条，sha256 前 16 位 `cf2997ea0acfb332`。
