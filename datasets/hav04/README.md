# hav04｜《调和分析、迹公式与志村簇》第 1、2、8 章资料卡

> 底本：*Harmonic Analysis, the Trace Formula, and Shimura Varieties*（Clay Mathematics Proceedings, Vol. 4, AMS, 2005）的中英对照译本。中文 PDF 657 页、英文 PDF 679 页，中英文 LaTeX 源各 21 章。本集只覆盖**第 1 章（迹公式导论，231 页）、第 2 章（志村簇导论，116 页）、第 8 章（基本引理的陈述，17 页）**，共 364 页。

本集是与「拆包校对」配套的生产资料卡：把三章里值得长期复用的概念、推导、例子与校订整理成结构化卡片，同时保留一份逐页对照的勘误台账，供后续精校与发布使用。**卡片正文全部为改写，不使用底本译文原段；`status` 一律 `dev`，未经外部人工复核。**

## 一、范围与权利

- **只做三章**：第 1 章（J. Arthur《迹公式导论》）、第 2 章（J. S. Milne《志村簇导论》）、第 8 章（T. Hales《基本引理导论》，以陈述为主）。第 3–7、9 章不在本轮范围。
- **不选章节的理由**：第 3–7 章是第 1 章的专门化与补充（各论、稳定化细节、旁支应用），第 9 章是基本引理的证明而非陈述；它们与已选三章在概念上高度重叠，按「先做骨架、后补血肉」的顺序留到后续轮次。
- **权利**：底本为受版权保护的学术著作。本集只存放**改写后的知识卡**与**校订记录**（`rights: rewritten`），不复制底本整段译文；引用仅限定位与校订所需的短句（`quote`，每张卡一条）。
- **未改动底本**：`08_source_code/SY02-82_调和分析迹公式与志村簇（Clay 4）/源码/` 与 `源码en/` 只读，校对轮结束 `git diff` 为空。

## 二、页锚口径

- 中文 PDF **PDF 页 = 印刷页 + 13**（PDF 14 = 印刷 1；PDF 612 = 第 8 章首页 = 印刷 599）。前置页（目录、前言）印刷页为负数，不能按 −13 标。
- 卡片 `sources.pages` 一律写**印刷页**；有偏移时另写 `pdf_pages` 并用 `page_note` 说明。台账 `pdf_page` 写 **PDF 页**，便于直接翻 PDF。
- `quote` 必须是中文 PDF 文本层的逐字子串（去空白后比较）。PDF 文本层会把公式下标拍平（如 `invv`）、把某些符号换成兼容字符（如 `Ω` 为 U+2126），复制引文时以 `工程文件/page_index.json` 的页面文本为准。
- `anchor` 指向**中文源码** `源码/chapters/pXX.tex:L起-L止`（L 前缀，区间 ≤120 行），便于回源；英文行号写在正文或卡内叙述里。

## 三、卡片结构

- 目录：`cards/concepts/`、`cards/derivations/`、`cards/corrections/`、`cards/examples/`。
- id 形如 `hav04/concept/selberg-trace-formula-compact-quotient`（`derivation` 的短名为 `deriv`）。
- **轨道（track）**：`A` 跨篇基础（阿代尔、约化群、抛物子群、Hodge 结构）；`1` 第 1 章；`2` 第 2 章；`8` 第 8 章。每张卡至少一条跨轨 `related`。
- 类型：`concept`（定义/定理/构造）、`derivation`（推导或证明骨架）、`example`（具体计算）、`correction`（校订，对应台账条目）。
- `proof.status` 四值：`complete` / `sketch`（必带 `gap_note`）/ `cited` / `none`。
- 全部 `status: dev`、`rights: rewritten`，`provenance_note` 记录「据中译 p.X 改写，校对轮 2026-12-03」。

## 四、规模与结构

当前 **71 张**（`index.jsonl` 为准）：

| 轨道 | 概念 | 推导 | 校订 | 例子 | 小计 |
|---|---:|---:|---:|---:|---:|
| A | 3 | 0 | 0 | 0 | 3 |
| 1 | 25 | 7 | 3 | 5 | 40 |
| 2 | 14 | 1 | 2 | 0 | 17 |
| 8 | 8 | 1 | 1 | 1 | 11 |

全量清单见 `taxonomy.md`；机读索引见 `index.jsonl`。

## 五、校对覆盖与发现

- **L0（结构预检）**：以 `\section` 为界比较中英源，59 节全部通过（节数、环境计数、段落数比、label/ref/cite 多重集、未译行、术语候选）；`l0_failures.tsv` 仅表头，8 条提示项见 `l0_report.md` / `l0_notes.tsv`。
- **L1（逐段语义审校）**：16 个切片覆盖三章全部 364 页；定理类 100% 核对，正文 ≥90%，图注/脚注抽 30% 以上；共核对 **300+ 条译者译注**（绝大多数是译者对英文原书笔误的订正，逐条回英文核实成立）。
- **勘误台账**：`工程文件/勘误台账.tsv` 共 **7 条**（A=1 语义/数学错误，B=5 术语/指代/漏译，C=1 风格），统计见 `工程文件/勘误统计.md`。
- **总体判断**：三章中译质量高，A/B 级硬错仅 6 条，集中在个别从句与术语；主要校订价值在于把「译者已发现的英文笔误」系统化留存，以及 6 条术语/指代订正。
- **校订卡**：6 张，对应台账中可独立成条的 A/B 级问题；每张给 `location/original/corrected/why/note`。

## 六、已知缺口

1. 第 3–7、9 章未覆盖，`taxonomy` 不完整是范围决定，不是漏做。
2. `status` 全为 `dev`：机器闸门通过，但未做外部人工复核；引用前请按 `sources.pages` 回 PDF 抽查。
3. C 级（风格/标点）只抽检入账，其余留在各切片 `notes_S*.md`。
4. `quote` 依赖 PDF 文本层，个别公式密集段的可读性受拍平影响；以源码 `anchor` 为准。
5. 本集不生成渲染版 md/PDF，只提供 JSON 卡与索引。

## 七、复现与自检

```bash
cd datasets/hav04
PY=.../python.exe   # 带 PYTHONIOENCODING=utf-8
$PY tools/validate_anchors.py            # 逐卡核 anchor 行号与 quote 命中
$PY tools/build_index.py                 # 重建 index.jsonl
$PY tools/make_taxonomy.py               # 重建 taxonomy.md
cd ../.. && $PY tools/card_spec_check.py --set hav04 --strict   # 硬闸门，要求 hard=0
```

- `tools/find_page.py "引文"`：按中文 PDF 文本层定位页码。
- `tools/src_view.py p01a 60 100`：看源码行号上下文。
- `tools/merge_errata.py`：合并 `errata/errata_S*.tsv` 为台账并重算统计。

## 八、目录结构

```
datasets/hav04/
├── README.md            # 本文件
├── taxonomy.md          # 全量清单（按轨道）
├── index.jsonl          # 机读索引（id/type/title/track/summary/status/pages/anchor）
├── cards/               # 资料卡 JSON（concepts/derivations/corrections/examples）
├── errata/              # 16 个切片的原始台账 errata_S01..S16.tsv
├── notes/               # 16 个切片的审校笔记 notes_S01..S16.md
└── 工程文件/
    ├── 勘误台账.tsv     # 合并后的台账（13 列）
    ├── 勘误统计.md      # 按节/级别/类别统计
    ├── candidates*.md   # 各切片卡片候选
    ├── page_index.json  # 657 页文本索引（quote 核验用）
    ├── section_map.tsv  # 59 节的源码行号与页码映射
    ├── l0_report.md     # L0 预检报告
    └── 运行报告.md      # 本轮任务运行报告
```
