# SY02-154 正特征下的几何 Langlands 对应：从特征零出发

Dennis Gaitsgory、Sam Raskin，*Geometric Langlands in positive characteristic from characteristic zero*，arXiv:2508.02237v1（2025-08-04，77 页）。

- 成品：`成品/SY02-154_正特征下的几何Langlands对应：从特征零出发.pdf`（84 页，21724 汉字，926,662 字节，sha256 前 16 位 `18bc6959b6dfd081`）
- 源码：`源码/main.tex` + `源码/chunks/ch01–ch10.tex` + `源码/refs.tex`（参考文献保留英文）
- 资料卡：`资料卡/`（五件套：00-速览、01-概念、02-命题、03-条款索引、04-术语文献勘误；01 共 20 条、02 共 25 条）
- 工程记录：`工程文件/BRIEF.md`、`HANDOFF.md`、`工程文件/work/`（通读笔记、术语表、定义表、疑点清单、10 张译前契约、逐块交接卡、抽样/验证明细）
- 构建：`cd 源码 && xelatex main.tex`（三遍）

## 一句话

定理 0.1.4 / 正文 1.3.9（部分几何 Langlands 等价：Shv_Nilp(Bun_G) → IndCoh_Nilp 在若干连通分支之并上）；定理 0.2.2（经典函数论推论）

## 口径

- 底本自带 arXiv LaTeX 电子源，直接以源码为底本：只把自然语言译成中文，所有数学公式、环境结构、`\label/\ref/\eqref/\cite` 键与原文自定义宏逐字符保留（Lead 用数学片段多重集核对：全部块 missing=0）。
- 术语先冻结后开译；`glossary.tsv` 与 `01_corpus_zh/数语规范/TERMS.tsv` 冲突处按仓库冻结值统一（如 tempered→缓增、proper→紧合）。
- 译注用 `\zhnote{...}`，共 48 条，每条带 ASCII `[来源：…]` 或 `[译者按…]` 来源标记。
- 编译：amsart + ctex（fontset=fandol，scheme=chinese），10pt；xelatex 三遍 **0 error / 0 Overfull / 0 Underfull / 0 Missing character**。
- 质检：`translate_kit.py gate` 通过、`translate_kit.py check` 全部通过（黑名单 0、译注来源缺失 0、引用闭合、无残留标记）；`check_delivery.py` 通过。
- L4：底本 PDF、英文 LaTeX 源、excerpts、pages、fulltext 不入库（.gitignore 已登记）；成品 PDF 按 arXiv 预印本「随仓公开」例外入库。

## 与仓库主线的关系

10 节（引言 + §1 Langlands 函子 + §2 特征 0 证明 + §3 特殊化函子 + §4 构造次数 + §5 性质 (A) + §6 局部非循环 + §7 Poincaré 非循环 + §8 !/* 比较 + §9 Eisenstein）。本文属于几何 Langlands 证明主线 P0 批次；详见 `_meta/翻译队列_47篇_首批工程计划_2026-12-14.md` 与 `_meta/验收报告_2026-12-14_SY02-154-155.md`。
