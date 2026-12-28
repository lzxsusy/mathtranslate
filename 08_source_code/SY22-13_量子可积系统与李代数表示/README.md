# SY22-13 · 量子可积系统与李代数表示

Pavel I. Etingof，*Quantum integrable systems and representations of Lie algebras*，arXiv:hep-th/9311132v1 [hep-th]，1993-11-22，底本 **17 页**（PDF 物理页＝印刷页 p1–p17）。数译「P2022 全景物理数学」批次 P2022-0700（§6.3，波次 W1），工程号 **SY22-13**。

## 成品与源

- 成品：[`成品/SY22-13_量子可积系统与李代数表示.pdf`](成品/SY22-13_量子可积系统与李代数表示.pdf) — **14 页**，**387,055 字节**，SHA-256 `6e3157228bcc0f36c5a73622ff93969b828aec90891e7afa32d91fea9731d85e`。
- 源码：[`源码/main.tex`](源码/main.tex)（由 `工程文件/work/tools_build_main.py` 生成）；[`源码/frontmatter.tex`](源码/frontmatter.tex)、[`源码/refs.tex`](源码/refs.tex)、[`源码/chunks/`](源码/chunks/) 11 块。
- 内容：引论＋§1–§5＋致谢＋7 条参考文献；**75 个编号公式**、16 个编号定理类对象、3 处原稿字面 `[*]`；正文 **5,046 汉字**（11 块，`tools_checkchunks` 口径）；无图无表无脚注；`\zhnote` 0 条。
- 编版：article + ctex Fandol 11pt A4 单栏，2.3cm 边距，1.15 行距；MiKTeX xelatex 三遍：**0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Underfull / 0 Missing character / 0 未定义引用**。
- L4 底本、e-print 源、逐页文/页图与规范中间稿在工程 `.gitignore` 中排除，不入库；正式成品须由根 `.gitignore` 的本工程例外随仓。

## 工程文件

- [`工程文件/BRIEF.md`](工程文件/BRIEF.md)、[`工程文件/HANDOFF.md`](工程文件/HANDOFF.md)、[`工程文件/STYLE_GUIDE.md`](工程文件/STYLE_GUIDE.md)、[`版权与署名.md`](版权与署名.md)。
- [`工程文件/work/通读笔记.md`](工程文件/work/通读笔记.md)、[`glossary.tsv`](工程文件/work/glossary.tsv)（107 条数据）、[`definitions.tsv`](工程文件/work/definitions.tsv)（18 条 d01–d18）、[`疑点清单.tsv`](工程文件/work/疑点清单.tsv)（21 条 y01–y21；均记为已解、未解 0）、`chunks.json`、11 张已审 `contracts/`、11 份 `handoff/` 与 `reports/`。
- 可复建脚本：[`tools_split.py`](工程文件/work/tools_split.py)（amstex→标准 LaTeX 等价显示/结构层规范化 + 源块）、`tools_build_main.py`、`tools_checkchunks.py`、`tools_matheq.py`、`tools_finalize.py`。
- 质量记录：[`工程文件/work/check_report.md`](工程文件/work/check_report.md)、[`工程文件/reports/Lead验收记录.md`](工程文件/reports/Lead验收记录.md)、[`工程文件/reports/独立审校_ch01-11.md`](工程文件/reports/独立审校_ch01-11.md)（含 Lead 修订后复测）、`tools_checkchunks_final.txt`、`tools_matheq_final.txt`、`translate_kit_*.txt`、`tools_finalize_final.txt`、`check_delivery_final.txt`。

## 资料卡（S3）

- [`资料卡/00-速览.md`](资料卡/00-速览.md)
- [`资料卡/01-概念.tsv`](资料卡/01-概念.tsv)（30 条，5 列）
- [`资料卡/02-命题.tsv`](资料卡/02-命题.tsv)（17 条 P01–P17，5 列）
- [`资料卡/02-论证地图.md`](资料卡/02-论证地图.md)（24 节点/35 边，实线 34、虚线 1，DAG）
- [`资料卡/03-条款索引.md`](资料卡/03-条款索引.md)（11 块、7 节标题、75 式逐号表、16 编号对象、7 文献、3 处字面 [*]、93 标签）
- [`资料卡/04-术语文献勘误.md`](资料卡/04-术语文献勘误.md)（30 条核心术语、10 条原文小疵/疑似笔误 E01–E10、文献照录范围）
- [`资料卡/figs/结构图.tex`](资料卡/figs/结构图.tex) / `结构图.pdf` / `结构图.png`（TikZ 自绘示意图，与地图同 id；非底本原图）

## 质量与审校摘要

- `tools_checkchunks.py` 11/11 PASS：汉字 5046，译注 0，失败 0。
- `tools_matheq.py` PASS：行间公式体 75（编号式）、行内数学 655、失败 0。
- `translate_kit.py gate` 通过、`contract --check` 11/11 已审、`check` 通过（黑名单 0、译注来源缺失 0、引用闭合、无残留标记）。
- 独立只读审校：首轮严重 0 / 一般 0 / 可选 4；Lead 采纳全部 4 条可选（仅文风/段落，不动数学）后复测**严重 0 / 一般 0 / 可选 0**，可签收。原文 10 条疑似笔误/记号张力照源未改、登记于 `资料卡/04`（E01–E10）与 `疑点清单.tsv`。
- `tools/check_delivery.py`：交付完整。S4 提交、推送与施工表终态见 `工程文件/HANDOFF.md` 与 `工程文件/reports/s4/`。

## 引用

> Pavel I. Etingof（著），数译 SY22-13（2026）：《量子可积系统与李代数表示》，arXiv:hep-th/9311132v1 [hep-th] 中文译注本。

译文、译注、术语、定义、资料卡、论证地图、结构图以 CC BY-NC-SA 4.0 提供；底本权利归原作者及 arXiv／出版方。详见 [`版权与署名.md`](版权与署名.md)。
