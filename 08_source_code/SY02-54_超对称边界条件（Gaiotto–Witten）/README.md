# SY02-54 超对称边界条件（Gaiotto–Witten）

> **一句话**：Gaiotto–Witten（2008）《$N=4$ 超杨–米尔斯理论中的超对称边界条件》的中文译注本，89 页全文全译，公式编号照原文，页锚可回查；配套系统资料卡集见 [`datasets/gw08/`](../../datasets/gw08/)。

## 30 秒入口

- **底本**：D. Gaiotto, E. Witten, *Supersymmetric Boundary Conditions in $N=4$ Super Yang–Mills Theory*, arXiv:0804.2902v2（2008-07-16），89 页；*J. Stat. Phys.* **135** (2009) 789。
- **译本范围**：印刷页 3–88 全文（§1–§4 + 参考文献），184 个编号公式、12 幅膜构型图、19 条文献。
- **怎么编译**：`cd 源码 && xelatex main.tex`（三遍），或 `工程文件/build.bat`。
- **页锚**：正文切口侧数字 = 底本**印刷页**；底本 PDF 页 = 印刷页 + 1。
- **配套卡集**：[`datasets/gw08/`](../../datasets/gw08/)（64 张卡：51 概念 + 13 推导）。

## 仓库查重结论（2026-11-30）

开译前按 `MEMORANDUM_01` 要求查过以下位置：

| 查了什么 | 结论 |
|---|---|
| `03_translations_meta/` | 无 `0804.2902`、无本标题，**无既有译本** |
| `08_source_code/` | 无该文译本工程；SY02-37（Kapustin–Witten 2006）、SY02-61（Gaiotto 2016）、SY02-62（Witten 2016）均引用本文，但不是本文 |
| `05_seminar_witten/文献库_索引_全量253篇.csv` | 第 151 行（序号 150）：`0804.2902, hep-th, 425, article, Supersymmetric Boundary Conditions in N=4 Super Yang-Mills Theory`，期刊 J. Stat. Phys. 135 (2009) 789，本地文件 `150_2008_0804.2902_...pdf` |
| `datasets/ggl21/` | **同一篇的旧流水线 13 张卡**（9 概念 + 4 推导），`rights=rewritten`、`status=dev`，无翻译、无逐字 quote、无 chunk 锚 |
| `datasets/gw06/`、`datasets/gaiotto16/` | 相邻主题，不是本文 |

**本次增量**：(1) 首个全文中译（89 页，逐页页锚，184 式照编号）；(2) 新建 `datasets/gw08/` 系统卡集（64 张，逐卡带逐字英文 quote、印刷页 + `pdf_pages` 偏移、指向本工程 chunk 行号的 anchor，`card_spec_check --strict` 全绿）；(3) 术语表 136 条与译注体系。`datasets/ggl21/` 保持原样不动，两边 README 互链。

## 编号与位置

- 工程编号 **SY02-54**。`08_source_code/` 已用 SY02-01…53、61、62；54 是最小空号，且延续 SY02 号段「超对称规范理论 / 几何 Langlands」主线（SY02-37 Kapustin–Witten、SY02-61 Gaiotto 2016、SY02-62 Witten 2016 都在此线）。
- 目录：`08_source_code/SY02-54_超对称边界条件（Gaiotto–Witten）/`

## 目录结构

```
SY02-54_超对称边界条件（Gaiotto–Witten）/
├── 源码/
│   ├── main.tex                 # 扉页 + 目录 + front 三篇 + 9 片正文
│   ├── preamble.tex             # XeLaTeX 版式、\ysrc 页锚、定理环境、数学宏
│   ├── front/{preface,guide,translator}.tex
│   └── chunks/ch-a2-01.tex … ch-a4-09.tex   # 9 片，按原文节/页切
├── 工程文件/
│   ├── BRIEF.md  STATUS.md  build.bat
│   ├── work/{glossary.tsv, 通读笔记.md, 疑点清单.tsv, STYLE_GUIDE.md, WORKER_BRIEF.md}
│   └── reports/
└── deliverable/                 # 成品 PDF（按仓库口径另行发布）
```

## 分片表（印刷页；PDF 页 = 印刷页 + 1）

| 分片 | 内容 | 印刷页 | 页数 |
|---|---|---|---|
| ch-a2-01 | §1 引言、§2.1 基本例子 | 3–11 | 9 |
| ch-a2-02 | §2.2 破缺规范对称、§2.3 NS 耦合物质 | 12–22 | 11 |
| ch-a2-03 | §2.4 D5 与 Nahm、§2.5 组合构造、§2.6 域壁 | 23–29 | 7 |
| ch-a3-04 | §3.1 超凯勒商、§3.2 复流形 | 30–39 | 10 |
| ch-a3-05 | §3.3 带极点解、§3.4 膜构造 | 40–51 | 12 |
| ch-a3-06 | §3.4.3–§3.4.4、§3.5 一般极点、§3.6 一般边界条件 | 52–62 | 11 |
| ch-a3-07 | §3.7 含 $\tilde Y_\infty$、§3.8 对偶、§3.9 其他模空间 | 63–71 | 9 |
| ch-a4-08 | §4.1 形变 D3-D5、§4.2 旋转 D3-NS5 | 72–80 | 9 |
| ch-a4-09 | §4.3 例子、§4.4 一般表述、参考文献 | 81–88 | 8 |

合计 86 页（印刷页 3–88）。

## 页锚与编号

- `\ysrc{N}` 标底本印刷页 N，放在每页起点、切口侧边注；不进入正文行。
- 公式编号照原文 `(2.1)`–`(4.59)`，用 `\tag{}` 排版，不重排、不合并。
- 原文无编号定理环境；本译本不添加编号定理，保持原貌。
- 节号：§1–§4 为顶层 `\section`，main.tex 手工 `\setcounter{section}{N-1}` 对齐原文编号。

## 权利与发布

- 底本为 arXiv 预印本（`0804.2902`），按仓库 `02_文献引进标准.md` 的 arXiv 口径可发布成品 PDF；原文 PDF 本身不入库。
- 卡片 `rights = rewritten`，只发布改写后的中文卡片，不发布原文全文。
- 译文与译注版权归本仓库；引用请注明底本与工程编号。

## 校验

```bash
# 资料卡规范（must be hard=0, legacy=0, warn=0）
python tools/card_spec_check.py --set gw08 --strict
python datasets/gw08/tools/gen_index.py --check
python datasets/gw08/tools/gen_map.py --check

# 编译
cd 源码 && xelatex main.tex && xelatex main.tex && xelatex main.tex
```
