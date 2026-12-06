# SY02-115 工程说明（BRIEF）

## 项目名
**SY02-115 四维拓扑规范理论中的曲面算子与 Langlands 对偶**

## 来源标注
- 原始编号：`SY02-115`
- 上游路径：`08_source_code/SY02-115_四维拓扑规范理论中的曲面算子与Langlands对偶/`
- 派生路径：`03_translations_meta/SY02-115/`（投稿信息，待建）
- 本工程为「数译」多工程流水线中的独立执行工程，按 `_meta/派工手册_并行翻译.md` 的七步流程一次做完（交接 → 底本 → 通读 → 术语 → 分块译 → 质检 → 回填）。

## 底本信息
- 作者：Anton Kapustin, Kevin Setter, Ketan Vyas（California Institute of Technology）
- 题名：*Surface operators in four-dimensional topological gauge theory and Langlands duality*
- 出处：arXiv:1002.0385v1 [hep-th]，61 页（PDF 页码与印刷页码一致，第 1 页即标题页）
- 底本 PDF：`工程文件/work/底本.pdf`（999,565 字节，sha256 见 `工程文件/work/底本.sha256`）
- LaTeX 源：`工程文件/work/src.tar.gz` → `工程文件/work/src_raw/`（arXiv e-print，含 `new22.tex` 1324 行与 8 个 EPS 图）
- 译稿主文件：`源码/main.tex`（由 `工程文件/work/build_main.py` 由 `preamble_head.tex` + `preamble_body.tex` + `preamble_tail.tex` + 各块装配生成）

## 必读清单（开工前阅读确认，2026-12-06 完成；详见 `工程文件/work/通读笔记.md` 开头）
1. `_meta/派工手册_并行翻译.md`
2. `04_playbook/00_学术翻译总纲.md`（§7 生产流程、§8 多智能体协作）
3. `04_playbook/01_数学文献翻译纪律.md`（全文，重点 §1 准备与通读、§2 术语、§3 数学内容、§4 十三条铁律、§5 语言、§6 LaTeX、§9 交付检查）
4. `04_playbook/17_仓库理念与上传规范.md`
5. `04_playbook/23_资料卡制作规范_v1.md`
6. `04_playbook/38_译文语义审校规程_2026-12.md`
7. `01_corpus_zh/数语规范/几何Langlands术语表_v2.md` 与 `.tsv`（147 条逐条读完）
8. `01_corpus_zh/数语规范/术语对齐声明.md`
9. 同系列已交付工程的 `工程文件/work/glossary.tsv`、`工程文件/work/通读笔记.md`、`资料卡/04-术语文献勘误.md`：
   - `08_source_code/SY02-113_Wilson-tHooft算符代数（Kapustin-Saulina）/`
   - `08_source_code/SY02-114_Nahm极点边界条件（Mazzeo-Witten）/`
   - 参考：`SY02-110_代数圈与Hitchin系统/`、`SY02-111_复现与反常层/`、`SY02-112_正特征驯顺分歧GLC/` 的 `资料卡/04-术语文献勘误.md`
10. 模板：`04_playbook/templates/` 的 `通读笔记_模板.md`、`译前契约_模板.md`、`章节译手任务书_模板.md`、`definitions_模板.tsv`、`statements_模板.tsv`

## 工作范围
- 允许写：本工程目录全部；`03_translations_meta/SY02-115/`。
- 禁止：任何 git 操作；改 `_meta/`、`RELEASE_REGISTER.csv`、`site/`、`datasets/`、`kb/`、其它工程。
- 交付形态：中文全译（含标题、摘要、目录、导读、附录、图题、脚注），参考文献条目照录不译，数学与交叉引用零改动。

## 术语口径（第一依据）
- `01_corpus_zh/数语规范/几何Langlands术语表_v2.tsv`（147 条）为第一依据；同系列 `SY02-113`/`SY02-114` 的 `glossary.tsv` 为第二依据；冲突以全局表为准，并记入 `资料卡/04-术语文献勘误.md`。
- 本工程冻结表：`工程文件/work/glossary.tsv`（en / zh / basis / note），开译前定稿，译中只增不改。
- 与 SY02-113 的两处冲突（按全局表取词）：`仿射 Grassmannian` → **仿射 Grassmann 形**；`球 Hecke 代数` → **球面 Hecke 代数**。见 `资料卡/04-术语文献勘误.md`。
- 关键定义句标准译法：`工程文件/work/definitions.tsv`（20 条）。

## 体例约定（与同系列一致）
- article 类 + ctex（Fandol）+ xcolor；定理名与 `\contentsname/\abstractname/\refname/\figurename` 中文化；`\@setdate` 中文。
- `\emergencystretch=6em`、`\tolerance=5000`、`\raggedbottom`、`\vfuzz=3pt`。
- 译注一律 `\zhnote{...}`（footnote 形式，蓝色【译注】），必须带 `[来源：…]`/`[依据：…]`/`[译者按：…]`，密度 2–3 条/块。
- 图件：底本 EPS 经 `epstopdf` 转 `源码/figs/*.pdf`；chunk 内只改扩展名，图形与尺寸参数零改动。
- 参考文献：`\begin{thebibliography}{99}` 照录，`\bibitem` 键名不改，题名不译，仅 `--` 统一为 `–`。

## 质量闸门
1. `python ../../04_playbook/tools/translate_kit.py gate <工程根>` 通过（通读笔记 ≥300 字符含四节且 mtime 早于 chunks；疑点「未解」=0；contracts 每块 `状态: 已审`）。
2. `python ../../04_playbook/tools/translate_kit.py check <工程根>` 全部通过（黑名单 0、译注来源齐备、无悬空引用、汉字间无半角标点、无残留标记）。
3. `python 工程文件/work/tools_selfcheck.py all` 全通过。
4. xelatex 三遍：0 error、0 Overfull `\hbox`、0 Overfull `\vbox`、0 Missing character、0 未定义引用。

## 当前状态
见 `工程文件/work/STATE.md` 与 `HANDOFF.md`（每次推进后更新）。

## 版本与责任
- 本工程由「数译」流水线 Lead（主编）统一裁决术语与体例；分块译稿的每一块在 `工程文件/work/contracts/<块号>.md` 留任务书，`状态: 已审` 由 Lead 签署。
- 阅读确认日期：2026-12-06。
