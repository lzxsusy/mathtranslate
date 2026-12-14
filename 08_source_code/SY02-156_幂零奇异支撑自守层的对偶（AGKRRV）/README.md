# SY02-156 幂零奇异支撑自守层的对偶

D. Arinkin、D. Gaitsgory、D. Kazhdan、S. Raskin、N. Rozenblyum、Y. Varshavsky，*Duality for automorphic sheaves with nilpotent singular support*，arXiv:2012.07665v2（2022-05-17，91 页）。

- 成品：`成品/SY02-156_幂零奇异支撑自守层的对偶.pdf`（105 页，26286 汉字，830,275 字节，sha256 前 16 位 `178e9bb2c1cdeec9`）
- 源码：`源码/main.tex` + `源码/chunks/ch01–ch14.tex` + `源码/refs.tex`（由原 biblatex bbl 转成标准 thebibliography，19 条，保留引用键与标签）
- 资料卡：`资料卡/`（五件套：00-速览、01-概念、02-命题、03-条款索引、04-术语文献勘误；01 共 32 条、02 共 30 条）
- 工程记录：`工程文件/BRIEF.md`、`HANDOFF.md`、`工程文件/work/`（通读笔记、术语表、定义表、疑点清单、14 张译前契约、逐块交接卡、验证明细）
- 构建：`cd 源码 && xelatex main.tex`（三遍）

## 一句话

主定理 Theorem 3.2.2（(ev^l_{Bun_G}, ps-u_{Bun_G,Nilp}) 给出 Shv_Nilp(Bun_G) 的非标准自对偶）；Theorem 3.3.3 / Cor 3.3.7（与 miraculous 对偶等同）；Theorem 4.5.4（内蕴刻画：核函子有右伴随 ⇔ 奇点支撑幂零）；Theorem 5.8.8（Serre 函子公式，在 [AGKRRV, Conj 14.1.18] 条件下）

## 口径

- 以 arXiv LaTeX 电子源直译：只把自然语言译成中文，所有数学公式、环境结构、`\label/\ref/\eqref/\cite` 键与原文自定义宏逐字符保留（Lead 用数学片段多重集核对：全部块 missing=0）。
- 术语先冻结后开译；`glossary.tsv` 与 `01_corpus_zh/数语规范/TERMS.tsv` 冲突处按仓库冻结值统一，表外术语保留英文并括注。
- 译注用 `\zhnote{...}`，共 69 条，每条带 ASCII `[来源：…]` 或 `[译者按…]` 来源标记。
- 编译：amsart + ctex（fontset=fandol，scheme=chinese），10pt；xelatex 三遍 **0 error / 0 Overfull / 0 Underfull / 0 Missing character**。
- 质检：`translate_kit.py gate` 通过、`translate_kit.py check` 全部通过（黑名单 0、译注来源缺失 0、引用闭合、无残留标记）；`check_delivery.py` 通过。
- L4：底本 PDF、英文 LaTeX 源、excerpts、pages、fulltext 不入库（.gitignore 已登记）；成品 PDF 按 arXiv 预印本「随仓公开」例外入库。

## 与仓库主线的关系

0 引言 + §1 Shv_Nilp(Bun_G) 及其变体 + §2 Shv_Nilp(Bun_G) 的 Verdier 对偶 + §3 Shv_Nilp(Bun_G) 的非标准对偶 + §4 幂零奇异支撑层的内蕴刻画 + §5 Shv_Nilp(Bun_G) 上的 Serre 函子 + 附录 A–C。本文属于几何 Langlands 证明主线批次；详见 `_meta/翻译队列_47篇_第二批工程计划_2026-12-15.md` 与 `_meta/验收报告_2026-12-15_SY02-156-157.md`。
