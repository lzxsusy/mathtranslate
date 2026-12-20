# SY02-222 · 带框 BPS 态的几何工程（Chuang–Diaconescu–Manschot–Moore–Soibelman）

Wu-yen Chuang、Duiliu-Emanuel Diaconescu、Jan Manschot、Gregory W. Moore、Yan Soibelman，*Geometric engineering of (framed) BPS states*，arXiv:1301.3065v2 [hep-th]（2013-04-15，119 页）的中文译注终稿 v1.0。

> 说明：中文题名按库内 framed=带框 规范为《带框 BPS 态的几何工程》，队列原题「（框架）BPS 态的几何工程」同步规范。

## 内容

本文从环面 Calabi–Yau 三维簇 $X_N$ 的导出范畴、全强例外线丛集与分数膜出发，用几何工程构造四维 $\mathcal N=2$ 纯 $SU(N)$ 规范理论的 BPS 箭图，把场论 BPS 谱与大半径 D-膜束缚态对应起来。核心提议是「无墙」猜想（absence of walls conjecture）。作者以 $SU(2)$、$SU(3)$ 与弱／强耦合箭图计算作证据，讨论任意高自旋 BPS 态与无穷多边缘稳定墙；后半发展带框 BPS 态的带框箭图模型、带框 Donaldson–Thomas 不变量与带框穿墙公式、确定无框 BPS 谱的递推算法，以及用 motivic 与上同调 Hall 代数验证无奇异态的纲要。

## 状态与质量

- **已完成（终稿 v1.0，2026-12-20）**。22/22 块全译；正文 **44,298 汉字**（去 `%` 注释，U+4E00–U+9FFF，不含题名/摘要/导读/参考文献）。成品 **133 页、1,345,484 字节、sha256 `da656a263d17ee6407aaec4e2e58b8b13c93c1383ff95c97d6959b1f1c01b250`**，与 `源码/main.pdf` 逐字节相同。
- xelatex 连续三遍 exit 0：**0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Underfull hbox / 0 Underfull vbox / 0 Missing character / 0 undefined**（`工程文件/work/qa/qa_final_layout.md`）。初稿 25 条 Overfull hbox 与 7 条 Underfull hbox 逐项清零；只动排版 token：短作者页眉、全局 `\raggedright`、25 处超宽显示的局部 `\footnotesize`（ch21 一处 `\scriptsize`）；未隐藏阈值、未改公式。
- 机械对账 22/22 OK（`work/qa/mech_check.py`、`mech_report.md`）：逐块 label/ref/eqref/cite、环境、控制序列与行内/行间数学片段同源。
- 独立 QA 三轮：qa222a 审 ch01–08、qa222b 审 ch09–16、qa222c 审 ch17–22；均 S=0；所有 G 已修复或经 Lead 依库内冻结术语裁决关闭，A 已处置。报告与回填见 `工程文件/work/qa/`。
- `translate_kit gate` ✓、`contract --check` ✓（22/22）、`translate_kit check` ✓（问题 0）、`tools/check_delivery.py` ✓；详见 `STATUS.md`。

## 目录

- `成品/SY02-222_带框BPS态的几何工程.pdf`。
- `源码/main.tex`（ctex + fandol + mathpazo，沿用原 amsart 宏与自定义数学命令）、`chunks/ch01–ch22.tex`、`refs.tex`（作者 `.bbl` 原样）、`front/摘要.tex`、`front/导读.tex`、`figures/`（2 幅原 PDF 图）。
- `工程文件/BRIEF.md`、`STATUS.md`、`HANDOFF.md`；`work/`：术语冻结、glossary.tsv（125 条术语口径）、definitions.tsv（20 条）、chunks.json（22 块）、contracts 22、handoff 22、qa 报告与机械对账脚本、通读笔记、疑点清单、check 报告等。底本 PDF、作者源、逐页 pages、fulltext、source.tar 属 L4，本地保留不入仓。
- `资料卡/` 五件套：00-速览（72 行）、01-概念（30 条）、02-命题（22 条）、03-条款索引（133 行）、04-术语文献勘误（E01–E18）。
- `版权与署名.md`；仓内元数据 `03_translations_meta/SY02-222/投稿信息.md`。

## 术语

正文 wall crossing / wallcrossing / wall-crossing = **穿墙**；framed BPS state = **带框 BPS 态**，unframed=无框，framed quiver representation=带框箭图表示；quiver=箭图，mutation=变异，exceptional collection=例外集，fractional brane=分数膜，orbifold=轨形，resolution=消解，prepotential=预势，skyscraper sheaf=摩天层；chamber=**房间**（沿用 GMN 总表与 SY02-219；不写腔/腔室）；marginal stability=边缘稳定性、wall=边缘稳定墙；motivic 保留拉丁；vanishing cycles=消没轮（TERMS T2128/T2129 与 SY02-219 定；独立审校曾建议「消没圈」，Lead 裁定依库内冻结保留并记资料卡04）；更细见 `工程文件/work/术语冻结.md`、`glossary.tsv`、资料卡04。

## 复现

在 `源码/` 下连续运行 `xelatex main.tex` 三遍（MiKTeX；xelatex、ctex/fandol、amsmath、amssymb、amsthm、amscd、mathrsfs、mathpazo、graphics/graphicx、xy、color、etoolbox）。不运行 BibTeX：作者 `GeomEnginBPSfinal.bbl` 已原样转为 `refs.tex`，由 main `\input{refs}`。L4 材料在 `工程文件/work/` 的 `底本.pdf`、`arxiv_src/`、`pages/`、`fulltext.txt`、`source.tar`，按仓库规则不入库。

## 已知限制

- 原文是物理与数学交叉的长篇研究综述，含大量猜想、预期、物理启发性论证与待核记号；译文保留原作者语气并照录公式，不以译文代替原书或独立证明审计。原文疑点 E01–E18 见 `资料卡/04`。
- 独立 QA 为文本语义审校与关键公式抽查，机械对账保证片段同源；不是全量逐式数值/符号独立验算，也未核对被引文献原文内容。
- 少数未冻结边缘词存在非阻塞并列译名（`torsor` 保留拉丁；dimer 技术/二聚体模型；polystable=多稳定对象等），见资料卡04。
- 版权归原作者；译文与导读、术语表、资料卡由数译仓库整理，仅供学习研究，原作者或出版方要求即撤下。
