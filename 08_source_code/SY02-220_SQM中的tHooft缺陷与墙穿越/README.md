# SY02-220 · SQM 中的 't Hooft 缺陷与墙穿越（Brennan–Dey–Moore）

T. Daniel Brennan、Anindya Dey、Gregory W. Moore，*'t Hooft Defects and Wall Crossing in SQM*，arXiv:1810.07191v1 [hep-th]（2018-10-16，104 页）的中文译注初稿。

## 内容

论文研究四维 $\mathcal N=2$ 拉氏规范理论中单极子冒泡对超对称 't Hooft 缺陷期望值的贡献。作者把它解释为缺陷世界体上冒泡超对称量子力学（SQM）的 Witten 指标，指出非紧库仑/混合分支上的散射态连续谱使标准局部化（Jeffrey–Kirwan 留数）漏计 BPS 基态，并在留数公式外补入沿非紧分支局域化的基态项，使之恢复味 Weyl 对称性并重现 AGT 对应。

## 状态（2026-12-19）

**进行中 · 全译初稿**：19:20 认领 Moore 队列第 08 项，锁号 **SY02-220**；11 个源文块全部译完并合稿编译。初稿成品 **99 页**，XeLaTeX 三遍 0 error / 0 Missing character / 0 未定义引用；公式、标签、引用与环境自动对账通过。正文约 **29,022 汉字**；成品 974,574 字节，sha256 `acb17d947236bbdd492a613b1be72a411777df11c7acffc16c96da77731c1f70`。尚有 **12 处 Overfull hbox + 1 处 Overfull vbox**（多为原文自带的超长公式/长表格）。前八块独立 QA 初检的 2 项严重漏译（ch03）已修复并复审关闭（其后无严重项，仅余非阻塞术语建议）；末三块独立 QA 为 **0 严重 / 0 一般 / 0 建议**（95/95 显示式、194/194 行内式一致）。五件套资料卡已齐（40 概念 / 29 命题）。**保持进行中：未达 0-0-0 终稿排版门，未标「已完成」、未登记 RELEASE_REGISTER、未发布**。

## 目录

- `成品/SY02-220_SQM中的tHooft缺陷与墙穿越.pdf` — 初稿成品（99 页）。
- `源码/main.tex` — ctex article + 源文件数学宏；`源码/chunks/ch01–ch11.tex` — 11 块译文；`源码/refs.tex`（原参考文献）；`源码/front/{摘要,导读}.tex`；`源码/figures/`（6 个原 PDF 图）。
- `工程文件/BRIEF.md`、`STATUS.md`、`HANDOFF.md`；`工程文件/work/`：术语冻结、glossary（52 条）、definitions（16 条）、通读笔记、疑点清单、chunks.json、11 张契约卡、11 份 handoff（ch03 由译手补写、Lead 复核）。
- `资料卡/` — 五件套齐：`00-速览.md`、`01-概念.tsv`（40 条）、`02-命题.tsv`（29 条）、`03-条款索引.md`、`04-术语文献勘误.md`（含 E01–E21 原文疑点）。
- `版权与署名.md`。

## 体例与术语

- 底本用作者 arXiv LaTeX 源；公式、编号、`\label/\ref/\eqref/\cite`、环境、TikZ 图代码与源注释逐块原样保留，只译自然语言，图件为原 PDF。
- 正文 wall crossing = **穿墙**；题名/文件名沿用队列登记的「墙穿越」（与 SY02-216/219 一致）。localization = **局部化**（TERMS T1188/T1189、SY02-216；不取「定域化」）。't Hooft、Witten、AGT、Fermi 等保留拉丁。详见 `工程文件/work/术语冻结.md`。
- 原文 jheppub 元数据改为 ctex article；沿用源数学宏。主文件加 `\emergencystretch=6em`、`\tolerance=5000` 处理中文断行；图 `BranchLimit2` 由 `scale=1.2` 改为 `width=0.9\linewidth`（避免 97pt 溢出）；附录 B 前加 `\clearpage`。

## 复现

在 `源码/` 下执行 `xelatex main.tex`（三遍以稳定目录与交叉引用）。需要 MiKTeX/TeX Live（xelatex、ctex/fandol、tikz、amsmath、MnSymbol、graphicx）。底本 PDF、作者源 `WCinSQM_Submission.tex`、逐页文字层与原文摘录在 `工程文件/work/` 本地 L4 区，按仓库规则不入库。

## 已知限制

- 初稿已做自动全量公式/标签对账与前八块独立人工抽查，末三块独立 QA（0 问题）见 `工程文件/work/qa/qa_report_ch09_11.md`；全量逐式人工复核、排版终校与发布登记尚未完成。
- 剩余排版警告清单与原文疑点见 `STATUS.md`、`工程文件/work/疑点清单.tsv` 与各块 handoff。
- 本译本仅供学习研究；原文版权归原作者，若权利方要求即撤下。
