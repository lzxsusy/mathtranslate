# SY02-81《手征代数》交付说明（v1.0，2026-12-02）

## 一、交付物

| 文件 | 内容 |
| --- | --- |
| `工程文件/deliverable/手征代数_中译注本_v1.0.pdf` | 全书中文译本的印刷版 PDF，301 页，XeLaTeX 编译，字体已嵌入（SimSun/SimHei/KaiTi） |
| `源码/` | 可复现源码：`main.tex` + `preamble.tex` + `chapters/`（53 块）+ `front/` + `back/` |
| `资料卡/cards/concepts/`、`statements/` | 77 张资料卡（52 张概念卡 + 25 张命题卡），JSON，`check_cards.py` 零错误 |
| `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-论证链.md` | 卡片索引与阅读入口 |
| `工程文件/研究/书评与外部解读.md` | 书评、勘误、历史定位与二手解读调研 |
| `工程文件/work/通读笔记.md`、`work/疑点清单.tsv`、`work/glossary.tsv`、`work/definitions.tsv`、`STYLE_GUIDE.md` | 通读笔记、待核疑点（已逐条归因）、冻结术语、定义表、体例 |

## 二、覆盖与状态（务必读）

- **翻译**：53/53 块全部完成，原书 360 页正文（导言 + 第 1–4 章 + 参考文献）逐段对译，编号段落 519 个逐一到场，机械审计（编号、页标记、环境、花括号、禁用命令）通过。
- **校订**：前 24 块（00-01…03-01，约占正文 45%）经过逐字六通道校订（source/formula/term/xref/mech/math），报告见 `block-reports/*-review.md`；**其余 29 块（03-02…04-13）只做了机械审计与人工抽查，未逐字校订**。这是按用户"成本收尾"决定所做的取舍，阅读时对后半部分请以底本复核。
- **资料卡**：77 张，覆盖全书骨架定义/定理（导言—4.9），未覆盖的局部技术引理按需增补；卡片状态为 `未复核`（出处页码均已登记，可逐条回底本核对）。
- **参考文献**：135 条照录，英文原样，附中文说明；原书 Index（索引与记号）未移植（原书页码体系与中译本不同，移植会误导，见体例说明）。
- **编译状态**（2026-12-03 凌晨校订后重跑三遍）：301 页，0 error / 0 Overfull / 0 Missing character（原 1 处 ^^S 缺字系 03-06 `\mathrm{\acute et}` 的文本模式重音落槽所致，已改为 `\acute{e}t`；另修 04-06 一处 74pt 超宽行，并以 `\tolerance=3000`、`\emergencystretch=5em` 消除其余小超宽）。
- **已知瑕疵**：个别公式的环境排版与底本行宽有差异；题词、脚注中的西里尔/希腊字母已尽量保留原貌；正文后半 29 块未逐字校订（见上）。

## 三、页码口径

书中每页保留 `% [p.N]` 译注源页标记（N 为原书印刷页）；**PDF 页 = 原书印刷页 + 2**（PDF p13 = 原书 p11）。卡片 `pdf_pages` 字段即此口径，可直接用于在 PDF 阅读器里跳页核对。

## 四、重编译

```bash
cd 源码
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
```

需 MiKTeX（含 ctex、fontset=windows 所需中文字体）与 tikz-cd。缺失的块会被 `\IfFileExists` 静默跳过，便于增量补译。

## 五、复现链

1. 底本 PDF（不入仓）→ `bd_src/pNNN.txt` 文字层 + `bd_src/pages/pNNN.png` 页面图；
2. `bd_src/make_chunks_v2.py` 按编号段落/节标题切 53 块 → `chunks_v2/` + `plan_v2.json`；
3. `工程文件/tasks/*.md` 任务书 → 逐块翻译 → `源码/chapters/*.tex`；
4. `xelatex` 合并 → `工程文件/tools/audit.py` 机械审计 → 抽样对读/校订 → 资料卡 → 交付。
