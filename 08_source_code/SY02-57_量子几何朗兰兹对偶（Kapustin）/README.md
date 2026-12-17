# SY02-57 · 量子几何朗兰兹对偶（Kapustin 2008）译注本

## 一、这是什么

A. Kapustin 2008 年短文 *A Note on Quantum Geometric Langlands Duality, Gauge Theory, and Quantization of the Moduli Space of Flat Connections*（arXiv:0811.3264v1 [hep-th]，18 页）的中文译注本，附导读与译者说明，XeLaTeX 编译，成品 20 页。**本版为 v1.1（2026-12-17 据 arXiv e-print 源文件复校；初版 v1.0，2026-11-30）**，逐条修订见 `工程文件/校对记录_v1.1.md`。

- 底本：`arXiv:0811.3264v1`，2008-11-20，Anton Kapustin（Caltech）。
- 成品：`deliverable/SY02-57_量子几何朗兰兹对偶_译注本.pdf`（20 页）。
- 版本：v1.1（2026-12-17 复校）；初版 v1.0（2026-11-30）。译注本与资料卡版本号同步。
- 资料卡：`datasets/kp08/`（30 张，schema v1.0；内容随 v1.1 同步校订）。
- 编号理由：`03_translations_meta/` 与 `08_source_code/` 中 SY02-55…60 两边都空；取 **SY02-57** 以避开同一晚另一窗口正在推的 Gaiotto–Witten（SY02-54 邻号），降低 rebase 撞号风险。

## 二、开工前的查重结论

1. **同一篇已有旧资料集**：`datasets/ggl19/`（2025 年旧 GGL 流水线），12 张卡（8 概念 + 4 推导），旧 schema（`track` A–E、`sources[].text` ∈ A–D、`anchor` 形如 `A p.3`），另附 `notes.md` 235 行通读笔记、`excerpts.md`、`errata.tsv`、`XREF.md`、`trace.md`、`workflow.md`、`train.jsonl`。
2. **没有中文译本**：在 `03_translations_meta/`、`08_source_code/`、`05_seminar_witten/文献库_索引_全量253篇.csv` 中以 arXiv 号 `0811.3264` 与标题全文检索，只命中参考文献与 ggl19；`SY02-37` 是 2006 年 Kapustin–Witten 大文（hep-th/0606241），不是本篇。
3. **本次增量**：全文 §1–§6.3 的中文译注（18 页 → 20 页 PDF），外加一套按 v1.0 规范重做的 30 张系统资料卡（`datasets/kp08/`）。ggl19 **不改写、不删除**，两集 README 互链；口径差异（页码基准、track、引文/锚点规范）写在 `datasets/kp08/NOTES.md`。

## 三、为什么这样组织

- **一片一页段**：18 页切成 4 片（`ch-a1-01` 印0–4、`ch-a2-01` 印5–9、`ch-a3-01` 印10–13、`ch-a4-01` 印14–17），每片 4–5 页，按原文节界切，不跨节硬切。
- **页锚 `\ysrc{印刷页}`**：底本页眉的印刷页 = PDF 页 − 1（封面为印刷页 0）。页锚放页边，供资料卡 `anchor` 机械定位。
- **定理环境带手传编号**：底本没有编号定理，本译注本不伪造编号；行文式陈述用 `thm`/`prop`/`defn` 等环境时给描述性名称，不写「定理 3.1」。
- **脚注分两类**：原文 5 条脚注由 `\on` 排为「原注：」起首；译者补注 13 条由 `\tn` 排为「译者注：」起首，共 18 条连续编号（宏只加一次前缀，内容不再自带前缀）。
- **公式编号照原文**：(1)–(8) 与底本一一对应，不重排。
- **底本对校不入仓**：v1.1 重新下载的 e-print（gzip 单文件 `mflat.tex`，1021 行）与 arXiv PDF（18 页）只存本地，SHA-256 与核对数据记于校对记录，均未入库。

## 四、目录

```
SY02-57_量子几何朗兰兹对偶（Kapustin）/
├── README.md              本文件
├── 源码/
│   ├── main.tex           主文件（扉页、frontmatter、四片正文）
│   ├── preamble.tex       ctexbook + 定理环境 + \ysrc 页锚宏
│   ├── front/preface.tex  导读
│   ├── front/translator.tex 译者说明（含 14 条未解决疑点索引）
│   └── chunks/
│       ├── ch-a1-01.tex   印0–4：标题、摘要、§1 引言、§2 开头
│       ├── ch-a2-01.tex   印5–9：§2 配分函数、§3 约化、§4 A-膜→非交换 B-膜
│       ├── ch-a3-01.tex   印10–13：§5 扭化 D-模、§6.1 线算子
│       └── ch-a4-01.tex   印14–17：§6.2 曲面算子、§6.3 分歧 QGL、参考文献
├── 工程文件/
│   ├── BRIEF.md           工程说明
│   ├── STATUS.md          状态与校验记录
│   ├── build.bat          编译脚本
│   ├── lint.py            译稿 lint（禁用句式、术语、环境配平、页锚）
│   ├── work/术语表.tsv     术语与译法
│   ├── reports/           编译报告、lint 报告
│   └── 校对记录_v1.1.md   v1.1 逐条发现、处理与验证
└── deliverable/
    └── SY02-57_量子几何朗兰兹对偶_译注本.pdf
```

## 五、编译

```bat
cd 源码
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

需要 XeLaTeX（MiKTeX 4.18/MiKTeX 26.5 已测）+ `ctex`（fontset=windows）。两遍足以稳定目录，第三遍保证页码与页锚一致。v1.1 最终编译实测：20 页，0 error、0 Overfull hbox/vbox、0 Underfull hbox/vbox、0 Missing character、0 undefined、0 LaTeX/Package Warning。

## 六、校验

```bash
python 工程文件/lint.py                     # 禁用句式/术语/环境配平/页锚 → 0 issues，18 锚
python tools/card_spec_check.py --set kp08 --strict    # cards=30 hard=0 warn=0
python datasets/kp08/tools/check_quotes.py --pdf-text <底本 full.txt>   # 35 sources, 0 failures
```

当前结果见 `工程文件/STATUS.md`。
