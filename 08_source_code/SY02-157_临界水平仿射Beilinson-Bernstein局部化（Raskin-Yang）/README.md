# SY02-157 临界水平仿射 Beilinson–Bernstein 局部化

Sam Raskin、David Yang，*Affine Beilinson–Bernstein localization at the critical level*，arXiv:2203.13885v1（2022-03-28，31 页）。

- 成品：`成品/SY02-157_临界水平仿射Beilinson-Bernstein局部化.pdf`（30 页，13550 汉字，648,911 字节，sha256 前 16 位 `cf2997ea0acfb332`）
- 源码：`源码/main.tex` + `源码/chunks/ch01–ch05.tex` + `源码/refs.tex`（由原 biblatex bbl 转成标准 thebibliography，19 条，保留引用键与标签）
- 资料卡：`资料卡/`（五件套：00-速览、01-概念、02-命题、03-条款索引、04-术语文献勘误；01 共 26 条、02 共 34 条）
- 工程记录：`工程文件/BRIEF.md`、`HANDOFF.md`、`工程文件/work/`（通读笔记、术语表、定义表、疑点清单、5 张译前契约、逐块交接卡、验证明细）
- 构建：`cd 源码 && xelatex main.tex`（三遍）

## 一句话

主定理 Theorem 3.10（§3.4，Frenkel–Gaitsgory 局部化猜想：局部化函子 Γ^Hecke: D^{Hecke_fz}_crit(Gr_G) → \widehat{\fg}_crit mod_reg 是 t-正合等价；由 Lemma 3.11、3.12、3.13 分别给出生成、正合性、有界性）

## 口径

- 以 arXiv LaTeX 电子源直译：只把自然语言译成中文，所有数学公式、环境结构、`\label/\ref/\eqref/\cite` 键与原文自定义宏逐字符保留（Lead 用数学片段多重集核对：全部块 missing=0）。
- 术语先冻结后开译；`glossary.tsv` 与 `01_corpus_zh/数语规范/TERMS.tsv` 冲突处按仓库冻结值统一，表外术语保留英文并括注。
- 译注用 `\zhnote{...}`，共 25 条，每条带 ASCII `[来源：…]` 或 `[译者按…]` 来源标记。
- 编译：amsart + ctex（fontset=fandol，scheme=chinese），10pt；xelatex 三遍 **0 error / 0 Overfull / 0 Underfull / 0 Missing character**。
- 质检：`translate_kit.py gate` 通过、`translate_kit.py check` 全部通过（黑名单 0、译注来源缺失 0、引用闭合、无残留标记）；`check_delivery.py` 通过。
- L4：底本 PDF、英文 LaTeX 源、excerpts、pages、fulltext 不入库（.gitignore 已登记）；成品 PDF 按 arXiv 预印本「随仓公开」例外入库。

## 与仓库主线的关系

§1 引言 + §2 Moy–Prasad 预备 + §3 Kac–Moody 范畴 + §4 不变子范畴 + §5 生成 + §6 正合性 + §7 有界性 + 附录 A 张量积与 t-结构。本文属于几何 Langlands 证明主线批次；详见 `_meta/翻译队列_47篇_第二批工程计划_2026-12-15.md` 与 `_meta/验收报告_2026-12-15_SY02-156-157.md`。
