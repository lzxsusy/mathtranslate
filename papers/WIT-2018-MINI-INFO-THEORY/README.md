# WIT-2018-MINI-INFO-THEORY：《信息论小引》中文译注本 v1.0

> **一句话**：把 Edward Witten 的 *A Mini-Introduction To Information Theory*
> （arXiv:1805.11965v5，2019；期刊版 2020）**全文**译成中文，按本库翻译纪律保留原书
> 节号、公式号、标签与脚注，并附 3 条译注、4 条校记、81 条术语与可重跑的机器审计。

**不是**普通 PDF 转文本或机器摘要：底本为作者公开的 LaTeX e-print；译文 37 页，
四节＋全部脚注＋致谢＋参考文献逐段译出，公式经原稿源逐块核对。

## 三分钟上手

| 想要 | 打开 |
|---|---|
| **读成品（首选）** | [`deliverables/WIT-2018-MINI-INFO-THEORY_中文译注本_v1.0.pdf`](deliverables/WIT-2018-MINI-INFO-THEORY_中文译注本_v1.0.pdf)（**37 页**，619,021 字节） |
| 先看一页说明 | [`00_说明.md`](00_说明.md) |
| 核底本/版本/页码 | [`工程文件/底本说明.md`](工程文件/底本说明.md)、[`工程文件/底本对应表.tsv`](工程文件/底本对应表.tsv) |
| 查术语 | [`工程文件/术语表.tsv`](工程文件/术语表.tsv)（81 条，带依据）；成品附录 A |
| 核校记/译注 | 成品正文橙/蓝框；[`工程文件/疑点清单.tsv`](工程文件/疑点清单.tsv)（12 条，未解 0）；附录 B |
| 看审校 | [`工程文件/reports/审校报告.md`](工程文件/reports/审校报告.md)、[`工程文件/reports/审校修订台账.tsv`](工程文件/reports/审校修订台账.tsv) |
| 看机器验证 | [`工程文件/reports/audit_report.json`](工程文件/reports/audit_report.json) → `status: PASS` |
| 复现 | 见下文「复现」；源码在 [`源码/main.tex`](源码/main.tex) |

**成品指纹**：37 个 PDF 页，**619,021 字节**，SHA-256
`6f5aa00d712eabd9df38b777bacb032a499cb009d7d347f01da3830d1cb2550b`
（`deliverables/` 下同名 `.sha256` 为 UTF-8，可用 `certutil -hashfile` 或 `sha256sum` 复核）。

## 底本与年份辨正

| 项 | 值 |
|---|---|
| 作者 | Edward Witten（IAS, School of Natural Sciences） |
| 标题 | *A Mini-Introduction To Information Theory* |
| arXiv 最新版 | **1805.11965v5** [hep-th]，2019-10-04，40 个 PDF 页（封面＋目录＋印刷页 2--39） |
| 初版 | v1，2018-05-30；文章扉页 *May, 2018*；源于作者 2018 年 IAS “理论物理前沿”暑期课程 |
| 正式期刊版 | *Rivista del Nuovo Cimento* (2020)，DOI `10.1007/s40766-020-00004-5` |
| 项目年 | 2018（首次发布年）；正文以 v5 为准 |

用户口述的“最近些年的信息论简介”即此文；不是 2025 年新作，也不是同名教科书。
底本 PDF/TeX 源/页图按仓库 L4 **不入库**，仅记哈希与元数据。

## 交付了什么

### 1. 排印成品（A4，XeLaTeX ×3）

[`deliverables/WIT-2018-MINI-INFO-THEORY_中文译注本_v1.0.pdf`](deliverables/WIT-2018-MINI-INFO-THEORY_中文译注本_v1.0.pdf) — 37 页：

| PDF 页 | 内容 |
|---:|---|
| 1 | 封面：中文题、英文原题、作者、单位、版本、摘要 |
| 2--3 | 译校说明（i）、目录（ii，23 个条目） |
| 4--32 | **正文＋致谢**（阿拉伯页 1--29）：§1 引言；§2 经典信息论；§3 量子信息论：基本构件；§4 量子信息论续论 |
| 33--35 | **附录 A　术语与译名对照**：81 条，由 TSV 自动生成 |
| 35--36 | **附录 B　译注与校记索引**：3 条译注＋4 条校记的阅读顺序索引 |
| 36--37 | **参考文献**：18 条按原序；[5] 后校记 B.1 |

体例：正文墨黑；原稿脚注仍在页脚（11 条全译）；**译注**橙色框、**校记**蓝灰框；
〔原书 p.$n$〕为 arXiv PDF 的印刷页码（物理页序 = 印刷页 + 1）。

### 2. 可复现的 LaTeX 源

- `源码/main.tex`、`preamble.tex`：`ctex` + `fandol`、`amsmath`、`tcolorbox`、`fancyhdr`、`hyperref`；
- `源码/chapters/`：封面、译校说明、正文 12 个分块、附录 A（生成物）、附录 B、参考文献；
- 只依赖本目录 `.tex`，删除原稿 PDF 也能编译；节号与公式号由 LaTeX 自动生成并与原书一致。

### 3. 工程文件与审计

- `工程文件/BRIEF.md`、`STYLE_GUIDE.md`：范围、验收、语体、注体、公式纪律；
- `工程文件/底本说明.md`、`通读笔记.md`、`疑点清单.tsv`、`术语表.tsv`、`底本对应表.tsv`；
- `工程文件/reports/审校报告.md`、`审校修订台账.tsv`、`audit_report.json`；
- `tools/build_appendix.py`（TSV → 附录 A）、`tools/audit_translation.py`（对原稿源/aux 的闸门）。

## 质量状态（2026-12-22，v1.0）

| 项 | 结果 |
|---|---|
| 覆盖 | 四节（§1--§4，含 §3.7 六道习题）＋11 脚注＋致谢＋18 文献；无整段漏译 |
| 原稿对账 | label **189/189**、缺失 0、重复 0；原/译 aux 编号 **189 项 mismatch 0** |
| 公式 | 原稿显示式 180 块规范化后 **180/180 一致**；唯一额外显示式是行内改排、无编号 |
| 引用/文献 | `cite` 25 命令、28 key 多重集一致；`bibitem` 18 条键与顺序一致 |
| 脚注/注框 | 原稿脚注 11=11；新增译注 **3**、校记 **4**，与附录 B 一致 |
| 规模（脚本现算） | 正文汉字 **16,237**（不含注框）；注框另 580；全 `.tex` 汉字 18,987 |
| 术语 | **81 条**，依据列 100% 非空；TSV→附录自动生成 |
| 编译 | XeLaTeX ×3 exit 0；**Overfull 0、Missing char 0、Undefined 0、LaTeX Warning 0**；Underfull **1**（badness 2221，editorial 首段长拉丁书名，非阻断） |
| 自动审计 | `python -X utf8 tools/audit_translation.py …` → **PASS**，`hard_failures: []` |
| 独立审校 | 三席逐段；初轮 **A 0、B 1、C 12**；B 已改（情态弱化），C 全采纳；**A/B open = 0** |
| 目检 | `latex_look` 渲染检查 PDF 1、3、5、8、11、35、36、37 页；无溢出、缺字、重叠 |
| 语料卫生 | 中文正文未译英文长串 0；繁异体候选 0；来源黑名单命中 0 |

## 原书疑误：照录＋校记（不擅改）

| 位置 | 底本作 | 说明 | 处理 |
|---|---|---|---|
| §2.1 p.3 | “大 $S$” | 按式 (2.2)--(2.5) 与 Stirling 展开应为“大 $N$” | 校记 2.1，正文照录 $S$ |
| §3.4 p.19 式 (3.55) | $1_B\otimes\log\rho_B$ | 按式 (3.54) 应为 $1_A\otimes\log\rho_B$ | 校记 3.1，照录 |
| §4.2 p.34 | 块大小 $b_{\mathfrak D}\otimes b_{\mathfrak D}$ | 紧前句为 $b_{\mathfrak D}\times b_{\mathfrak D}$ 矩阵块，应指 × | 校记 4.1，照录 |
| 参考文献 [5] p.39 | 年份 1918 | 通行记载 Shannon 原文为 1948 | 校记 B.1，照录 |

另：底本拼作 Kullback--Liebler（通行 Kullback--Leibler），正文照录、译注 2.1 说明；
v5 源文件 `\end{document}` 后有未排版的重复草稿，不属论文，本译不取。

## 目录

```text
WIT-2018-MINI-INFO-THEORY/
├── README.md / 00_说明.md / 精选片段.md
├── deliverables/
│   ├── WIT-2018-MINI-INFO-THEORY_中文译注本_v1.0.pdf
│   └── …pdf.sha256
├── 源码/
│   ├── main.tex、preamble.tex
│   ├── chapters/00_title … 13d_ch4_3、20_appA（生成）、21_appB、22_references
│   └── main.pdf（编译副本）
├── tools/
│   ├── build_appendix.py
│   └── audit_translation.py
└── 工程文件/
    ├── BRIEF.md、STYLE_GUIDE.md、底本说明.md、通读笔记.md
    ├── 术语表.tsv、疑点清单.tsv、底本对应表.tsv
    ├── 交付报告.md
    └── reports/审校报告.md、审校修订台账.tsv、audit_report.json
```

## 复现

```powershell
cd papers/WIT-2018-MINI-INFO-THEORY
python -X utf8 tools\build_appendix.py       # 术语 TSV → 20_appA.tex
cd 源码
xelatex -interaction=nonstopmode -halt-on-error main.tex   # 连跑三遍
cd ..
python -X utf8 tools\audit_translation.py --orig-tex <original.tex> --orig-aux <原稿 aux>
```

原稿获取：arXiv:1805.11965v5 的 e-print 是 gzip 单文件；解压为 `original.tex`，用 XeLaTeX
编译两遍得到原稿 aux。二者仅在仓库外保存；`--orig-tex/--orig-aux` 由调用者传入，不写死本机路径。
`audit_translation.py` 读本目录 `源码/main.log`、`main.aux`；若清理了中间文件，先编译再跑。

排版依赖：MiKTeX / TeX Live 的 XeLaTeX、ctex（fandol 字体）、amsmath/amssymb/mathtools/bm、
tcolorbox、fancyhdr、hyperref、url、cite、enumitem、booktabs、longtable、array。

## 已知边界

- 本工程是非官方中文译注本；原文版权归 Edward Witten 及相应权利人；译文、译注、校记
  供学术研读，错误由本工程负责；正式引用以 arXiv v5 或 2020 期刊版为准。
- 参考文献保留拉丁字母原貌，仅规范 dash；[5] 的底本年份误植照录并校记。
- 译文对原书极少数语法残句按上下文顺译（§4.2 p.37），不改任何数学方向或公式；详见疑点 Q11。
- 三席审校为独立 AI 子代理，不是出版社/作者的人工终审。
- 本工程与 WIT-1989-JONES、WIT-2021-ATIYAH-LANG、WIT-2006-BEIJING-LANGLANDS 同属
  `papers/` 独立专目；**不进入** `08_source_code` 的 SY 统计/RELEASE_REGISTER，未改仓根
  `make_stats` 数字与站点。入库时只新增本目录。
- 1 条非阻断 Underfull 在编译与交付报告如实保留，不以改字号/压边距掩盖。

更细： [`工程文件/交付报告.md`](工程文件/交付报告.md)、[`工程文件/reports/审校报告.md`](工程文件/reports/审校报告.md)。
