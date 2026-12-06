# BRIEF — SY02-117 膜瞬子与 Taub-NUT 空间

## 一、基本信息

| 项 | 内容 |
|---|---|
| 工程编号 | SY02-117 |
| 题名 | 膜、瞬子与 Taub-NUT 空间（*Branes, Instantons, And Taub-NUT Spaces*） |
| 作者 | Edward Witten（爱德华·威滕），IAS |
| 底本 | arXiv:0902.0948v2，CERN-PH-TH/2009-019，64 页 |
| 底本副件 | `source/main.pdf`（原 PDF）、`source/main_orig.tex`（= arXiv e-print `TNsx.tex`，3067 行）、`source/src.tar.gz`、`source/figs/Fig1..8` |
| 分类 | hep-th（数学物理：超凯勒几何 + D-膜） |
| 页映射 | 原书页 = PDF 页（无偏移） |
| 开工日期 | 2026-12-06 |
| 交付形态 | 中文译注本 PDF（xelatex，ctex/Fandol）+ 全部源码 + 工作文件 + 资料卡五件套 |

## 二、必读清单（开工前已逐条读完并留证，2026-12-06）

| # | 文件 | 读完日期 | 学到的一条硬约束 |
|---|---|---|---|
| 1 | `_meta/派工手册_并行翻译.md` | 2026-12-06 | 派工会话只建卡不翻译；本工程禁止任何 git 操作，只写本工程目录与 `03_translations_meta/SY02-117/` |
| 2 | `04_playbook/00_学术翻译总纲.md` | 2026-12-06 | §7.2 闸门 G0–G7 逐条过；G5 要求 0 error / 0 undefined / 0 overfull / 0 缺字 |
| 3 | `04_playbook/01_数学文献翻译纪律.md` | 2026-12-06 | 数学零改动；通读笔记 `未解`=0 才开译；术语冻结后才分块并行 |
| 4 | `04_playbook/17_仓库理念与上传规范.md` | 2026-12-06 | 必传：BRIEF、术语表、`源码/main.tex`+`chunks/*.tex`、成品 PDF、资料卡五件套；本机绝对路径不入正文 |
| 5 | `04_playbook/23_资料卡制作规范_v1.md` | 2026-12-06 | 一卡＝自足数学单元＋可核出处＋可自洽记号；出处必须精确到页 |
| 6 | `04_playbook/38_译文语义审校规程_2026-12.md` | 2026-12-06 | L0 机器预检（label/cite/ref 多重集、公式与环境数、术语按表）必须全过 |
| 7 | `01_corpus_zh/数语规范/几何Langlands术语表_v2.md` 与 `.tsv`（147 条） | 2026-12-06 | 全局表为第一依据；冲突时全局表优先，并记入 `资料卡/04-术语文献勘误.md` |
| 8 | `01_corpus_zh/数语规范/术语对齐声明.md` | 2026-12-06 | 术语对齐以带出处的原文为准，不给无出处结论 |
| 9 | `08_source_code/SY02-113_.../`、`SY02-114_.../` 的 `glossary.tsv`+`通读笔记.md`+`04-术语文献勘误.md`；`SY02-110`、`SY02-111` 的 `04-术语文献勘误.md` | 2026-12-06 | 同系列体例：每块 2–3 条译注、人名原文＋首现中文、箭图/层/丛的同族译法 |
| 10 | `04_playbook/templates/`（通读笔记_模板、译前契约_模板、章节译手任务书_模板、definitions_模板.tsv、statements_模板.tsv） | 2026-12-06 | 产物字段与结构照模板，不另起格式 |

**三条硬约束（贯穿全工程）**：①数学片段零改动（含环境体、`\def`、`\label/\ref/\cite`）；②术语先冻结入表、再开译，冲突以全局表为准并留档；③通读笔记（含「主旨/论证/体裁/阅读顺序」四节）mtime 必须早于任何 chunk，`未解`=0。

## 三、交付物清单

- [x] `成品/SY02-117_膜瞬子与Taub-NUT空间.pdf`
- [x] `源码/main.tex`、`源码/chunks/ch01..ch12.tex`、`源码/chunks/refs.tex`、`源码/figs/`
- [x] `工程文件/work/`：`通读笔记.md`、`疑点清单.tsv`、`glossary.tsv`、`definitions.tsv`、`chunks.json`、`contracts/ch01..ch12,refs.md`、`译前契约.md`、`src_chunks/`、`pages/`
- [x] `工程文件/BRIEF.md`、`工程文件/HANDOFF.md`
- [x] `资料卡/00-速览.md`、`01-概念.tsv`（17 条）、`02-命题.tsv`（16 条）、`03-条款索引.md`、`04-术语文献勘误.md`
- [x] `版权与署名.md`
- [x] `03_translations_meta/SY02-117/投稿信息.md`

## 四、技术要点（编译与版式）

- `xelatex` 三遍，`PATH` 需含 `C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`；输出目录 `build/`。
- 中文注入：`ctex`（`fontset=fandol`，`scheme=chinese`）；`\emergencystretch=6em`、`\tolerance=5000`；`\zhnote{}` 为蓝色脚注。
- 定理名中文化、`\uppercasenonmath` 置空、`\contentsname/\abstractname/\refname` 中文、`\@setdate` 中文，全部放 `\AtBeginDocument{}`。
- 图：8 张 EPS 已转 PDF，`\graphicspath{{figs/}}` + `\DeclareGraphicsRule{.eps}{pdf}{.pdf}{}`，正文 `\includegraphics{FigN.eps}` 原样。
- 字体等价替换：`\eurm→\mathfrak`、`\eusm→\mathcal`、`\f→\mathbf`（见 `资料卡/04-术语文献勘误.md` 第四节）。
- 验收：0 error、0 Overfull `\hbox`、0 Overfull `\vbox`、0 Missing character、0 未定义引用。

## 五、进度

| 阶段 | 状态 |
|---|---|
| 交接 / 底本 / 通读 / 术语 | 完成（2026-12-06）：底本 64 页；e-print 源码 3067 行；通读笔记含四节 + 开工前阅读确认；疑点 18 条未解=0；术语 183 条、定义 15 条 |
| 分块译（12 块 + 参考文献，13 个 chunk） | 完成（2026-12-06）：13/13 PASS；正文汉字 30,345；译注 38 条 |
| 质检（逐块机器预检 + 全局终检） | 完成：`check_chunk.py` 13/13 PASS；`translate_kit.py check` 全部通过 |
| 回填（成品 PDF / 资料卡 / 投稿信息 / gate+check） | 完成：`gate` ✓ 通过；`check` 全部通过；成品 66 页 / 726,882 字节 / sha256 `fff5cdb094919e48` |

### 成品

| 项 | 值 |
|---|---|
| 文件 | `成品/SY02-117_膜瞬子与Taub-NUT空间.pdf` |
| 页数 / 字节 | 66 / 726,882 |
| sha256（前 16 位） | `fff5cdb094919e48` |
| 编译验收 | error 0 / Overfull hbox 0 / Overfull vbox 0 / Missing character 0 / 未定义引用 0；log 中 Warning 0 |

## 六、本工程的判读要点（供后续维护者）

1. 本文的「$T$-对偶」是**沿一条 $S^1$** 的 IIB 自对偶，不是 IIB↔IIA；$M$-理论出现在 §3.4.3。
2. $\TN_\k$ = $k$ 中心 Taub-NUT，$\lambda$ 是原 $S^1$ 半径，$\lambda\to\infty$ 给 ALE 极限（§2.5.3）。
3. 链环数定义与 Gaiotto–Witten 差一常数（作者声明），不要"校正"。
4. $\Lambda$ 在 §2.4 与 §2.5.2 含义不同；$U(1)^p$ 与 `X^-` 两处为原文笔误，均按原样保留并加译注。
