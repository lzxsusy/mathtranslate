# SY22-116 · S-对偶的强耦合检验

Cumrun Vafa、Edward Witten，*A Strong Coupling Test of $S$-Duality*，arXiv:hep-th/9408074v2 [hep-th]，1994-09-01 修订，底本 **100 页**（PDF p1 题名/摘要，p2–97 正文，p98–100 参考文献）。数译「P2022 全景物理数学」批次新增收录 P2022-ADD01（§6.3/9.1，波次 W4），工程号 **SY22-116**。

## 成品与源

- 成品：[`成品/SY22-116_S对偶的强耦合检验.pdf`](成品/SY22-116_S对偶的强耦合检验.pdf) — **55 页**，809,400 字节，SHA-256 `d8ab7e339d7f77b4f11d8660fed00443c0ad67400c06c778ef58fa95c86da9b3`。
- 源码：[`源码/main.tex`](源码/main.tex)（由 `工程文件/work/tools_build_main.py` 生成）；[`源码/frontmatter.tex`](源码/frontmatter.tex)、[`源码/refs.tex`](源码/refs.tex)、[`源码/chunks/`](源码/chunks/) 23 块。
- 内容：6 节 + 18 个子节；**207 个编号式**、38 个 `$$` 无编号式、**40 条原脚注**、**62 条英文参考文献**、`\cite` 命令 92 处/113 键次、`\eqref` 226 次；正文 **38,205 汉字**（23 块，`tools_checkchunks` 口径）；无图无表无 theorem 环境。
- 编版：article + ctex Fandol 11pt A4 单栏，2.3cm 边距，1.15 行距；MiKTeX xelatex 三遍：**0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Underfull / 0 Missing character / 0 未定义引用**。
- L4 底本、e-print 源、逐页文/页图与规范中间稿在工程 `.gitignore` 中排除，不入库。

## 工程文件

- [`工程文件/BRIEF.md`](工程文件/BRIEF.md)、[`工程文件/HANDOFF.md`](工程文件/HANDOFF.md)、[`工程文件/STYLE_GUIDE.md`](工程文件/STYLE_GUIDE.md)、[`版权与署名.md`](版权与署名.md)。
- [`工程文件/work/通读笔记.md`](工程文件/work/通读笔记.md)、[`glossary.tsv`](工程文件/work/glossary.tsv)（236 条）、[`definitions.tsv`](工程文件/work/definitions.tsv)（25 条）、[`疑点清单.tsv`](工程文件/work/疑点清单.tsv)（8 条：已解 7、存档 1 y05、未解 0）、`chunks.json`、23 张已审 `contracts/`、23 份 `handoff/` 与 `reports/`。
- 可复建脚本：[`tools_split.py`](工程文件/work/tools_split.py)（harvmac→标准 LaTeX 等价显示/引用层规范化 + refs）、`tools_build_main.py`、`tools_checkchunks.py`、`tools_matheq.py`、`tools_finalize.py`。
- 质量记录：[`工程文件/work/check_report.md`](工程文件/work/check_report.md)、[`工程文件/reports/Lead验收记录.md`](工程文件/reports/Lead验收记录.md)、独立只读审校 A/B/C 三份报告（各含 Lead 修订后复测）、`tools_checkchunks_final.txt`、`tools_matheq_final.txt`、`translate_kit_*.txt`、`tools_finalize_final.txt`。

## 资料卡（S3）

- [`资料卡/00-速览.md`](资料卡/00-速览.md)
- [`资料卡/01-概念.tsv`](资料卡/01-概念.tsv)（44 条，5 列）
- [`资料卡/02-命题.tsv`](资料卡/02-命题.tsv)（45 条，5 列）
- [`资料卡/02-论证地图.md`](资料卡/02-论证地图.md)（33 节点/49 边，实线 39、虚线 10，DAG）
- [`资料卡/03-条款索引.md`](资料卡/03-条款索引.md)（24 个标题、207 式逐号表、40 脚注、62 文献的实测总账）
- [`资料卡/04-术语文献勘误.md`](资料卡/04-术语文献勘误.md)（45 条核心术语、33 条原文小疵/疑似笔误、文献照录范围）
- [`资料卡/figs/结构图.tex`](资料卡/figs/结构图.tex) / `结构图.pdf` / `结构图.png`（TikZ 自绘示意图，与地图同 id；非底本原图）

## 质量与审校摘要

- `tools_checkchunks.py` 23/23 PASS：汉字 38205，译注 0，失败 0。
- `tools_matheq.py` PASS：行间公式体 245（207 编号 + 38 无编号）、行内数学 3011、失败 0。
- `translate_kit.py gate` 通过、`contract --check` 23/23 已审、`check` 通过（黑名单 0、译注来源缺失 0、引用闭合、无残留标记）。
- 三组独立只读审校：严重 0；一般 6（B-02、B-05、C-01–C-04）全部按 Lead 修订并在原报告复测销项；可选建议择优部分采纳；原文疑似笔误照源未改、登记于 `资料卡/04`（E01–E33）与疑点 y05。
- `tools/check_delivery.py`：交付完整。独立审校签收后成品哈希不再变（见 `Lead验收记录.md`）。

## 引用

> Cumrun Vafa, Edward Witten（著），数译 SY22-116（2026）：《S-对偶的强耦合检验》，arXiv:hep-th/9408074v2 [hep-th] 中文译注本。

译文、译注、术语、定义、资料卡、论证地图、结构图以 CC BY-NC-SA 4.0 提供；底本权利归原作者及 arXiv／出版方。详见 [`版权与署名.md`](版权与署名.md)。
