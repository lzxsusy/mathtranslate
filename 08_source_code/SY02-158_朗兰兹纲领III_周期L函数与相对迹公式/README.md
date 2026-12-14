# SY02-158《朗兰兹纲领 III：周期、L-函数与相对迹公式》资料卡工程

> 底本：Pierre-Henri Chaudouard, Wee Teck Gan, Tasho Kaletha, Yiannis Sakellaridis (eds.),
> *The Langlands Program III. Periods, L-Functions, and the Relative Trace Formula*,
> Proceedings of Symposia in Pure Mathematics 112.3, American Mathematical Society, 2025。
> 455 个 PDF 页（正文印刷页 3–441，本卷另有前言与丛书目）。
> 本库按 `COMPLIANCE.md` 不收录原文 PDF；只收录派生文本、工程文件、资料卡与书目信息。

## 一句话

2022 年 IHES 朗兰兹纲领暑期学校会议录的第三卷（Part 4）：八篇讲义从相对 Langlands 纲领、
theta 对应与自守下降、分支律同调、相对迹公式、广义 Hitchin 纤维化、内窥之后的问题、
高维 Gross–Zagier 公式与几何/算术 theta 对应八个角度，讲「周期、$L$-函数与迹公式」这一主线。

## 目录

| 路径 | 内容 |
|---|---|
| `工程文件/work/articles/aN_notes.md` | 分篇笔记：结构图、编号条目、卡清单、术语、疑点、复核记录 |
| `工程文件/work/article_map.json` | 篇 → 印刷页/PDF 页范围、作者、标题、目标卡数 |
| `工程文件/work/page_index.json` | PDF 页 → 印刷页、字符数、行数 |
| `工程文件/work/卡片写作须知.md` | 写卡规程（并行子代理共用） |
| `工程文件/work/验收报告.md` | lead 验收记录（校验命令、抽样、缺陷修复） |
| `工程文件/BRIEF.md` | 工程简报 |
| `导读.md` | 全书导读与阅读路径 |
| `资料卡/` | 叙述体五件套（速览、概念、命题、论证链、术语文献勘误） |
| `机器可读卡集` | [`datasets/sy02-158/`](../../datasets/sy02-158/README.md)（JSON 卡 + 索引 + 校验工具） |

> **原文全文不入库**：逐 PDF 页抽取文本（`pages/pNNN.txt`）与分篇拼接全文（`articles/aN.txt`）只在作者本机工作区
> 用于引文逐字核对，按 L4 口径不随仓库发布；卡片中的短引文（15–180 字符）与页码锚保留。
> 若本地已有页文本，可设 `SY02_158_PAGES_DIR=<pages 目录>` 后运行 `validate.py` 复做逐字 quote 校验；
> 未设置时 `validate.py` 仍校验字段、页码、id/related，但会标明 `quote_check=off`。

## 页锚与编号

- 每篇页眉印刷页 = PDF 页 − 13（逐页核过，例：PDF p.16 页脚为 3；PDF p.150 页眉为 137）。
- 资料卡的 `sources[].pages` 用印刷页，`pdf_pages = pages + 13`，`anchor` 固定 `A p.N (PDF p.M)`。
- 定理、命题、公式、节号沿用底本编号，不重排。

## 权利

底本为在版图书，著作权归原作者与 AMS。本工程中的卡片、笔记、文本抽取件是学习研究用的派生材料，
仅供学术研读，不替代原书；权利人通知即撤下。见 `版权与署名.md` 与仓库 `COMPLIANCE.md`。
