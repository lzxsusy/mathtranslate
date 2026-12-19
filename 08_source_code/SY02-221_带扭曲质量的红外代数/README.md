# SY02-221 · 带扭曲质量的红外代数（Khan–Moore）

Ahsan Z. Khan、Gregory W. Moore，*On the Algebra of the Infrared with Twisted Masses*，arXiv:2408.08372v1 [hep-th]（2024-08-19，112 页）的中文译注终稿 v1.0。

## 内容

本文把 Gaiotto–Moore–Witten 的红外代数／基于 web 的形式体系推广到带非平凡**扭转质量**（twisted masses）的二维 N=(2,2) 超对称量子场论。扭转质量使固定真空扇区也可出现 BPS 粒子；作者在最简单的单真空单扭转质量模型中展示闭孤子 Fock 空间与 Koszul 对偶代数的涌现，并以 LG 模型、闭全纯一形式、自由手征的镜像等作显式演算与范畴构造。

## 状态与质量

- **已完成（终稿 v1.0，2026-12-19）**。11/11 块全译；正文约 36073 汉字。成品 **95 页、2,456,548 字节、sha256 `ab1ed88584f6f4221d4a20e973f1b5699e573c4fc0a287e9698a5130c0627feb`**。
- xelatex 三遍 exit0：**0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Underfull hbox / 0 Underfull vbox / 0 Missing character / 0 undefined**（`工程文件/work/qa/qa_final_layout.md`）。
- 独立 QA：ch01–07 初检严重0、一般5类17处（残句2、cobar/taut/连字符共15）全部修复；ch08–11 初检严重0、一般2类8处（ch09定义句缺谓语、连字符7）全部修复，另 ch08 taut 3处统一。未发现数学错误。
- `translate_kit gate`/`contract --check`/`check_delivery.py`/`translate_kit check` 全通过；资料卡五件套齐（40 概念、28 命题）。RELEASE_REGISTER 已登记并推送。

## 目录

- `成品/SY02-221_带扭曲质量的红外代数.pdf`。
- `源码/main.tex`（ctex + amsart + 原数学宏）、`chunks/ch01–ch11.tex`、`refs.tex`、`front/摘要.tex`、`front/导读.tex`、`figures/`（29 图）。
- `工程文件/BRIEF.md`、`STATUS.md`、`HANDOFF.md`；`work/`：术语冻结、glossary、definitions、chunks.json、contracts、handoff 11、qa 报告、通读笔记、疑点清单等（L4 底本/作者源/页文本本地保留不入库）。
- `资料卡/` 五件套；`版权与署名.md`。

## 术语

正文 twisted mass = **扭转质量**（SY03-25/SY02-219 定）；仅题名/工程名按队列登记保留「带扭曲质量」。wall crossing=穿墙；web、thimble、Fock、Koszul、cobar 保留拉丁（thimble 首现括注顶针）；fan=扇、sector=扇区；A∞-/L∞- 带连字符；Kähler=凯勒；手征多重态、闭孤子、Fermi 多重态。详见 `工程文件/work/术语冻结.md`、`glossary.tsv`、资料卡04。

## 复现

在 `源码/` 下运行 `xelatex main.tex` 三遍（MiKTeX；xelatex、ctex/fandol、amsmath、amssymb、amsthm、mathpazo、hyperref、etoolbox、graphicx、setspace、mathrsfs、amsaddr）。L4 材料位于 `工程文件/work/` 的底本.pdf、arxiv_src/、pages/、fulltext.txt、excerpts/，按仓库规则不入库。

## 已知限制

原文为物理提议与例子并重的论文，含猜想、预期与类比（资料卡02已标「依赖猜想/非定理」）；源文疑点 E01–E20 照录登记在 `资料卡/04` 与 `疑点清单.tsv`。译文经自动全量对账、人工抽查与全稿编译目检，但非逐式独立验算，不作为数学证明依据。版权归原作者；译文仅供学习研究，权利方要求即撤下。
