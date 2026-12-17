# W06 · Witten Strings 2006 北京报告《Gauge Theory and Geometric Langlands》数学精读本 v1.1 ＋ 版式标注中英对读语料 v1.0

> **一句话**：把 Edward Witten 在 **Strings 2006, Beijing** 的 48 页幻灯片 PDF，做成一份
> **可回源、可检索、可复排、带版式与学术批注的中英对读语料**，并排成可读的数学读本。
> 工程代号 **W06**；不是普通 PDF 转文本，更不是把底本扫描件换个壳。
>
> **v1.1 数学精读本（推荐先读）**：回应“v1.0 太像翻译专刊、应突出数学”的意见重整。新增 5 页数学导读、
> 48 页逐页「数学焦点」、原文去掉样式戳、译文退为小字灰、正文只留数学/物理注记，版式校勘全部退到附录与数据档案。
> v1.0 仍保留为完整的版式标注·中英对读语料档案与可复现基线。
>
> 第一次打开？先看一页版入口：[`00_说明.md`](00_说明.md)；数学优先读本见 [`数学精读本/README.md`](数学精读本/README.md)。

## 三分钟上手

| 想要 | 打开 |
|---|---|
| **读数学（v1.1，首选）** | [`deliverables/WIT-2006-BEIJING-LANGLANDS_数学精读本_v1.1.pdf`](deliverables/WIT-2006-BEIJING-LANGLANDS_数学精读本_v1.1.pdf)（**60 页**：5 页数学导读 + 48 页逐页数学焦点 + 6 页附录；575,434 字节，SHA-256 `a4e9b455e570211bc0eb9367e22f2e35cc79bae07175e94586bfe0e9cfa8a3a8`） |
| 看版式 / 语料档案（v1.0） | [`deliverables/WIT-2006-BEIJING-LANGLANDS_中英对读校注本_v1.0.pdf`](deliverables/WIT-2006-BEIJING-LANGLANDS_中英对读校注本_v1.0.pdf)（58 页，618,013 字节；保留作档案） |
| v1.1 的数学提要源稿 | [`数学精读本/math_core.tsv`](数学精读本/math_core.tsv)（48 行，编者按层）＋ [`数学精读本/math_core.jsonl`](数学精读本/math_core.jsonl) |
| 取结构化语料 | [`data/w06_blocks.jsonl`](data/w06_blocks.jsonl)（110 块）＋ [`data/w06_annotations.jsonl`](data/w06_annotations.jsonl)（83 条批注），schema 见 [`data/README.md`](data/README.md) |
| 查术语 | [`data/w06_glossary.tsv`](data/w06_glossary.tsv)（65 条） |
| 看底本版式测绘 | [`工程文件/底本说明.md`](工程文件/底本说明.md)、[`工程文件/reports/底本测绘与版式观察.md`](工程文件/reports/底本测绘与版式观察.md)（12 个版式专题） |
| 审校与验收记录 | [`工程文件/reports/数理审校报告.md`](工程文件/reports/数理审校报告.md)、[`工程文件/reports/编译报告.md`](工程文件/reports/编译报告.md)、[`工程文件/reports/语料验收报告.md`](工程文件/reports/语料验收报告.md)、[`工程文件/reports/数学精读本_v1.1_重编报告.md`](工程文件/reports/数学精读本_v1.1_重编报告.md) |
| 复现 | 见下文「复现」；v1.0 唯一人工真值在 `工程文件/work/{blocks,annotations}/*.tsv`；v1.1 数学提要在 `数学精读本/math_core.tsv` |

### v1.1 为什么重编、怎么改

v1.0 的语料与逐页对读是扎实的，但正文把字号、颜色 hex、锚点和 40 条版式校勘放到了与数学同等甚至更抢眼的位置，读起来像“翻译专刊”。v1.1 只改编辑与排印层次，不动底本、不动 110 块/83 条批注真值：

- **先数学**：新增 5 页《数学导读》与每页顶部青绿色「数学焦点」（48 条编者按，41 页带公式/断言）；把六点提纲拆成“舞台→紧化→膜/线算子→Hecke→D-模”的连续数学叙事。
- **原文为主、译文退后**：威腾原文仍按原色排，但去掉所有 `#hex · pt · 斜体/对齐/flags` 样式戳；参考译文改为小块灰字置于原文下。
- **批注分流**：正文只显示数学 13 条＋物理 9 条＝22 条数学/物理注记；术语、史实、原文疑点、版式等 61 条退至数据与 v1.0；附录只留 40 条排版题目索引。
- **附录改数学工具**：A 48 页数学主题索引；B 关键公式与断言速查（超出幻灯片的公式标 $\dagger$）；C 版式校勘档案索引（不占正文）。
- 详细体例、文件与验证见 [`数学精读本/README.md`](数学精读本/README.md) 与 [`工程文件/reports/数学精读本_v1.1_重编报告.md`](工程文件/reports/数学精读本_v1.1_重编报告.md)。

## 先辨正：这是 **2006** 年，不是 2009 年

底本扉页白纸黑字：**GAUGE THEORY AND GEOMETRIC LANGLANDS** / **Edward Witten** / **Strings 2006, Beijing**。
PDF 信息字典：Title `witten.ppt`，Author `Yuji`，Creator `PowerPoint`，Producer `Mac OS X 10.4.6 Quartz PDFContext`，
CreationDate / ModDate `2006-06-26 21:11:12 +09:00`（`D:20060626211112+09'00'`）。
底本 48 页、162,134 字节，SHA-256 `ef6c6d89b6c8fcdb01c41bb33473c6d3744fb4cce176fb3f575301cf03bba915`。
口述中“零九年”系误记，本工程以底本自证为准。底本是 PowerPoint 导出的幻灯片副本（没有讲稿、录音或逐字口语），
**“原文”只指幻灯片上的可见文字**，不替讲者补话。底本 PDF、页图、嵌入位图按仓库 L4 规则**不入库**。

## 交付了什么

### 1. 排印成品（A4，XeLaTeX ×3）

[`deliverables/WIT-2006-BEIJING-LANGLANDS_中英对读校注本_v1.0.pdf`](deliverables/WIT-2006-BEIJING-LANGLANDS_中英对读校注本_v1.0.pdf)
— 58 页，618,013 字节，SHA-256 `4f61a433d9a71087e00d51153dc02f0dfecb1250c4f4c02e31e967943aec99ff`。结构：

- **封面 + 编校说明（共 4 页前置页）**：底本与年份辨正、三重版本、读法/样式戳、七类批注体例、五幕阅读路线、译名与版权；
- **正文 48 个底本页**（每页 `\clearpage`，页眉 `底本 p.N / 48`）：逐语义块 **原文按原色排印 → 中译墨色对照**，每块上方有
  `W06-S05-B01 · #d71f00 · 32 pt · 正体 · 对齐:左 · …` 样式戳；页末为本页全部批注（编号、类别、标题、正文、依据、置信度）；
  原文与中译的内容、颜色、字体大小、斜体与批注全部来自同一份 TSV/JSONL 单一真值；
- **附录 A 底本页目**（48 行：主题、块数、批注数、批注 ID）；**附录 B 术语对照表**（65 条）；**附录 C 批注索引**（83 条）。

### 2. 语料（可训练/检索/审计）

- `data/w06_blocks.jsonl`：**110** 个语义块（48/48 页）。字段 `block_id`（`W06-Snn-Bmm`）、`slide`（底本页码 1–48）、
  `kind`（title/byline/body/item/display_math/reference/caption/diagram）、`style`（原色 hex、斜体/粗体、原字号 pt、对齐、flags）、
  `en`（按页图核过的归一化转写，数学为 LaTeX）、`zh`（中译）、`annotation_ids`（批注反链）。
- `data/w06_annotations.jsonl`：**83** 条批注，其中 **排版 40 条**；另有 原文、术语、物理、数学、史实、关联。
  每条含 `id`（`W06-Nxxx`）、锚点 `slide`/`block`/`anchor`、`kind`、`title`、`text`、`basis`（页图/run_id/仓内文件+行号）、`confidence`。
- `data/w06_slides.jsonl`：48 行按页聚合，带底本版式计量（文字 run 数、内嵌位图数、矢量对象数、字符数）。
- `data/w06_blocks.tsv`、`data/w06_annotations.tsv`：同内容的 TSV 视图；`data/w06_glossary.tsv`：65 条术语（45 条取自 SY02-37 GLOSSARY + 20 条 W06 冻结补充）；
  `data/stats.json`、`data/MANIFEST.json`。

覆盖统计：底本 **48 页**，语义块 **110**（body 79、item 12、display_math 4、diagram 5、reference 3、caption 1、title 2、byline 4），
含批注锚定的块 51 个；英文字符 16373、中文字符 6520（汉字 3644）。全部数字以 `data/stats.json` 为准。

### 3. 底本测绘与可核查层（不保存原文二进制）

- `工程文件/work/layout/layout_runs.jsonl`：511 个非空文字 run，逐 run 的 `run_id`、`bbox_pt`、`font`、`size_pt`、`color`、`flags`、`italic`、`bold`、`superscript`；
  `layout_slides.jsonl`：48 页的文本 run/位图/矢量 drawings/字号/颜色清单；`source_meta.json`：底本元数据+SHA-256。由 `tools/extract_layout.py`（PyMuPDF）生成，**已落盘可复核**。
- `工程文件/底本说明.md`、`工程文件/reports/底本测绘与版式观察.md`：字体 4 种（ArialMT 465、Arial-ItalicMT 42、Arial-BoldMT 3、Cmsy10 1）、9 种字号（18–44 pt）、
  17 种文字色、8 个内嵌灰阶位图（p.29 ×1、p.35 ×1、p.37 ×3、p.38 ×1、p.40 ×2）以及 12 个版式专题（配色语义、字号层级、整段斜体回指、位图公式、边框/下划线、
  残片与图示载体、标点字符、重复封面、可访问性/抽取风险等）。

### 4. 源码与报告

- `源码/`：`main.tex`、`preamble.tex`、手写 `front/{cover,preface}.tex`、生成的 `blocks/s01–s48.tex`、`generated_colors.tex`、`front/appendix.tex`；`xelatex main.tex` ×3 可重建（MiKTeX + ctex `fontset=windows`）。
- `tools/`：`extract_layout.py`、`build_corpus.py`（结构闸门+JSONL 合并）、`build_tex.py`（语料→LaTeX）、`make_glossary.py`、`slide_titles.json`。
- `工程文件/reports/`：测绘、审校（含 `审校修订台账.tsv`、`审校待决.tsv`）、排版修订、编译报告、语料验收报告、交付报告。

## 这项语料特别在哪：把“排版”也做成可查的数据

1. **颜色是语义，不是装饰**。全片 17 种文字色；六点提纲（p.13–15）与展开页的整段斜体回指同色呼应（p.16/22/25/32/42/43），但第 (2)(5) 点共用 `434cd5`，颜色不能单独定身份；p.6 首句甚至在抬高的 L 上标处由纯黑变暗橄榄。语料逐块保留原 hex，阅读版按原色排原文、墨色排中译。
2. **公式不都在文字层**。8 个位图对象 = 2 个独立公式（p.29 `$F=\star d(1/|\vec{x}|)$`、p.35 `$LB=B\otimes V$`）+ 4 个句内符号（p.37 `${}^{L}G_{\mathbb{C}}$`、`${}^{L}G$`、`$(A,\phi)$`，p.38 复用 `${}^{L}G$`）+ 2 个图标签（p.40 的 P、C）。另有大量上下标是错落的小字号文字 run；p.21 的 ∞ 在文字层里是 `Cmsy10` 的字符 `1`，照抄会读成 `Ψ=1`。全部回页图重转。
3. **发现了原件的排版缺陷/特征并照录加注**。例如 p.34 正文说“实线是膜、虚线是线算子，二者给出复合膜”，画面右缘却只剩一实一虚两根竖线残片，没有膜的轮廓/连接/标注——疑为示意图丢失或错位（可核事实 high，成因推断 medium）；
   p.10 淡橙点线框在 PyMuPDF drawings 层被记为白色实线，与栅格页图的橙色点线不一致（只记事实，不断言成因）；p.40 图注仅 18 pt（正文 32/36 pt），`I × C` 写作 `I times C`；p.16 的 `SU(4)` 漏 R 下标而 p.18 写 `SU(4)_R`；p.23/24/44 `hyper-Kahler` 无变音；p.31 首句同行 32 pt 与 36 pt 混排；p.48 是 p.1 的逐项重复。
4. **一术语一译名，向仓内 SY02-37 对齐**：几何 Langlands、Langlands 对偶群/GNO 双群、拓扑场论、扭化、超凯勒流形、余各向同性 A-膜、Hecke 修正、特征膜、零膜、D-模…… 批注中凡引用 SY02-37 均给到文件+行号；`w06_glossary.tsv` 可机读。
5. **所有判断有据可回**：40 条排版批注全部指到页图/`run_id`/坐标/pt 值；物理、数学、史实批注尽量回仓内 KW06 译注本（`SY02-37`）源码/译注汇编/GLOSSARY 的具体行；不确定的只作 medium/low 的“疑/待核”，不悄悄改原文。

## 复现

```powershell
cd D:\数译发布\gitee_shuyi\papers\WIT-2006-BEIJING-LANGLANDS
python -X utf8 tools\build_corpus.py        # TSV 闸门 → data/*.jsonl / *.tsv / stats / MANIFEST
python -X utf8 tools\build_tex.py           # data → 源码/blocks/*.tex + main.tex + appendix.tex
cd 源码
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

- 只重建数据闸门：`python -X utf8 tools\build_corpus.py --check-only`；正文 TSV 是人工真值（`工程文件/work/{blocks,annotations}/*.tsv`）。
- 术语表由 `tools/make_glossary.py` 从 SY02-37 GLOSSARY + W06 补充生成（仓库路径固定为 `papers/` 同级 08_source_code）。
- `tools/extract_layout.py` 需 PyMuPDF（本次抽取已落盘；重跑需安装）；页图只是校验用 L4 scratch（见 `工程文件/底本说明.md`），不入库。
- 排版环境：MiKTeX（XeLaTeX）、ctex、tcolorbox、longtable、hyperref、lastpage、ragged2e 等。

## 质量状态（2026-12-17）

| 项 | 结果 |
|---|---|
| 覆盖 | 48/48 底本页，块号逐页从 01 连续，批注 ID 唯一、锚点全部存在 |
| 语料闸门 | `build_corpus.py --check-only` → **[OK]**（110 blocks / 48 slides / 83 annotations） |
| 排印 | `xelatex ×3` exit 0；0 error、0 Overfull、0 Missing character、0 Undefined control sequence、0 组失衡。正式日志 Underfull=0 是 preamble 设 `\hbadness` 与 `\vbadness` 为 10000 的口径；关闭抑制的诊断副本仍有 **5 条非阻断 Underfull `\hbox`**（长英文/数字串松行，无溢出、无缺字），见 `工程文件/reports/编译报告.md` §1 |
| 人工目检 | 成品逐页渲染抽检（封面、编校说明、高风险公式页、残线页、重复页、附录首末页），详细见 `工程文件/reports/编译报告.md` |
| 版权/合规 | 底本 PDF/页图/嵌入位图/页图渲染 scratch 不入库；data/ 无二进制原文；只收重排文本、译文、批注与派生元数据 |
| 审校 | 独立审校 + lead 终审；见 `数理审校报告.md`、`工程文件/reports/lead_终审记录.md` |

## 已知边界

- 这是幻灯片文本的语料化与校注，**不是**对 Witten 口头报告的逐字记录；也不重译整篇 225 页的 KW06 论文（仓内 SY02-37 已有完整中译注本，仅引用）。
- **自动术语回链 `term_ids` 当前全为空**：`data/w06_glossary.tsv` 没有 `match` 列，结构化块里的 `term_ids` 不能当作已完成的术语标注；请以批注里的术语说明与成品附录 B 为准，见 `工程文件/reports/语料验收报告.md` §6.1。
- **4 条原文/图形疑点照录不改**：p.16 `SU(4)` 是否漏 R 下标、p.21 ψ/Ψ 大小写、p.38 `${}^{L}G$` 是否省复化下标、p.34 残线成因；均非阻断，详见 `工程文件/reports/审校待决.tsv`。
- “排版”批注记录原件版式事实与风险，不是替作者重设计幻灯片；为便于阅读，校注本把字号统一成正文大小，只在样式戳保留原 pt 值，原文颜色/斜体/顺序/拼写照录。
- p.34 残线“疑似示意图丢失”是依正文用词与图元孤立性作的推断（medium），可核事实（仅两根竖线、无其它图元）为 high；p.10 drawings 与栅格图不一致只记现象、不归因。
- 英文转写归一掉行末断词与多余空格；原文的破折号/连字符/弯引号/拼写毛病照录并批注；中译按学术口语，术语从 SY02-37。非官方译本，原文版权归 Edward Witten 与相应权利人。
- 本工程位于 `papers/`（与 WIT-1989-JONES、WIT-2021-ATIYAH-LANG 同类），不进入 `08_source_code` 的 SY 统计与 RELEASE_REGISTER；仅在仓根 README 的 `papers/` 专目登记。
- 本环境重装依赖后 PyMuPDF 暂不可用；`layout_runs.jsonl/layout_slides.jsonl` 已在故障前抽取落盘；重建 PDF 用 XeLaTeX/mutool，不依赖 PyMuPDF。
