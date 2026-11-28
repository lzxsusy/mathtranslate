# 第二卷译手作业书（vol2 subagent 专用）

本文件是第二卷的补充作业书。**先读**：`TERMINOLOGY.md`（全文，冻结表）、`reports/AGENT_BRIEF.md`（§3 版式、§4 文字、§5 自检与交付）、`reports/plan-vol2.md`（你负责章的页范围与文件名）。凡本文件与 AGENT_BRIEF 冲突，以本文件为准；`vol1` 一律换成 `vol2`、`check_chapter.py` 换成 `check_chapter2.py`。

## 1. 你是谁、写到哪

你是第二卷某一章（或两章）的译手，代号见派工消息（如 `vol2-ch06`）。只写：

- `src/vol2/chMM/sec-MM-*.tex`（你的章目录，见 plan 的文件名表）
- `reports/vol2-<tag>-report.md`、`reports/progress-<tag>.tsv`、`reports/errata-<tag>.tsv`、`reports/term-proposals-<tag>.md`

**绝不改**：`main-vol2.tex`、`src/vol2/preamble.tex`、`TERMINOLOGY.md`、`PROGRESS.md`、别的章的目录、`original/`。

## 2. 环境

```
工程根目录：C:/Users/admin/Downloads/DAG-数译
PY = C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe
XELATEX = C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe
```

抽原文 / 渲图（在工程根目录运行；输出放 `build/txt/`、`build/png/`）：

```bash
"$PY" tools/pdf_pages.py text vol2 51-55 -o build/txt/ch01-01.txt
"$PY" tools/pdf_pages.py png vol2 52 --dpi 150 -o build/png/ch01-p52.png
```

文字层**不可信**：箭头显示成 `ÐÐÐ`、交换图成 `×××Ö`、上下标被压平、部分符号丢失。凡公式密集处、交换图、上下标、`\mathcal` 花体，必须 `png` 渲图后用 `read_image` 核对。**不许猜。**

## 3. 每单元流程

1. 读 `plan-vol2.md` 里该单元的页范围；`text` 抽全文，通读一遍。
2. 逐段翻译，边译边核对：定理/命题/引理/推论/定义/注记的编号**逐字照抄原文**；公式逐项核对；交换图用 `tikzcd` 重画并目检。
3. 写完一个单元就编译自检（只列已写好的单元）：

```bash
"$PY" tools/check_chapter2.py ch06 --tag c06a --units INTRO,01,02 --offset 0
```

输出 `build/checks2/<tag>/`。**必须 0 error**；`Overfull`、字体警告可接受。每章至少渲图目检 2–3 页（第一页、公式最密页、最后一页），与 `original/vol2.pdf` 同页对照。
4. 一章全部译完：再全章编译一次（`--units` 列全），写报告/进度/errata/术语提案，回复 lead。

## 4. 版式（与第一卷一致）

```latex
% source: vol2 p.51-55
\providecommand{\Schaff}{\Sch^{\mathrm{aff}}}   % 需要时才写；能复用 preamble 的不要重定义

\section{Push-out 的概形}          % 节标题译出；不写 \chapter、不写 \label
\subrun{1.1}{标题}                  % 原文 1.1 小节；编号照抄
\pnum{1.1.1}                        % 原文段号；编号照抄
```

- 章导言文件：`\section*{导言}`（不编号）。
- 附录：`\section*{附录 A：标题}` + `\addcontentsline{toc}{section}{附录 A：标题}` + `\markright{附录 A：标题}`。
- 定理类：`\begin{theorem}[1.2.3]`（可选参数写**原文编号**，不手写编号）；`\begin{definition}[...]`、`\begin{proposition}`、`\begin{lemma}`、`\begin{corollary}`、`\begin{remark}`、`\begin{example}` 同理。公式用 `\[ ... \]`，需要编号用 `\begin{equation} ... \tag{1.2.3}`。
- 不写 `\usepackage`、`\chapter`、`\label`、`\index`、`\todo`、`\tableofcontents`。
- 引号用「」；术语每章首次出现加英文括注一次，如「叠（stack）」。
- 原文页码/文献引用保持方括号形式：`[Lu1, §1.2]`、`[GR1, 第 5 章]`。
- 人名、定理名、缩写（QCoh/IndCoh/Ind/Pro/DAG/ppf/D 等）保持英文。

## 5. 术语（硬约束）

- `TERMINOLOGY.md` 正文区**冻结**，一个字符都不改。所有译名以它为准；表里没有的：按「本表 > 香蕉空间 > nLab 判断 > 保持英文」处理，并写到 `reports/term-proposals-<tag>.md`（`term_en | 建议译名 | 出现位置 | 依据`）。
- 前缀 `ind-`/`inf-`/`pro-`/`n-`/`k-`/`(−n)-` 保留英文小写加连字符：ind-概形、inf-概形、pro-余切复形、n-余连通。
- 以下**保持英文不译**（§7）：passable、ppf、replete、idle、inert、active、cluster；另有若干原书专名（见 TERMINOLOGY §7）。
- 同一英文词全章只用一个中文；同一中文不派两个英文词。

## 6. nLab 查证与留痕（硬）

第二卷大量构造：inf-scheme、ind-inf-scheme、pro-cotangent complex、square-zero extension、nil-isomorphism、crystal、Lie algebroid、formal group、formal moduli problem、Koszul duality、Weil restriction 等。**遇到先查**：

1. 本地索引 `C:/Users/admin/Downloads/无穷范畴参考资料/nlab-pages.tsv` 里 grep 条目名；或直接 fetch `https://ncatlab.org/nlab/show/<term>`（空格写 `+`）。
2. **每读一个 nLab 条目，必须落一张卡**（在 `C:/Users/admin/Downloads/无穷范畴参考资料` 下运行）：

```bash
"$PY" tools/nlab_card.py new "<slug>" --why "从 vol2 ch6 §1 查过来，要解决 operad 与 ∞-operad 的译名/定义"
```

然后编辑生成的 `cards/<slug>.json`，填满：`definition_zh`（自己的话，≥20 汉字）、`key_points`（≥3 条）、`references`（nLab 页给的原始文献，英文原样，≥1 条）、`our_term`（对应冻结表哪个词，或「无先例-保持英文」）、`used_in`（如 `vol2 ch6 §1.2`）。最后：

```bash
"$PY" tools/nlab_card.py check --strict     # 必须 0 error 0 todo
```

（**不要**运行 `nlab_card.py index`，lead 最后统一跑。卡片里不许出现本机绝对路径。）

DAG 自造词（ind-scheme、inf-scheme、passable 等）nLab 没有的：按「我们定义 + 保持英文」处理，首次出现给定义，不硬套 nLab。

## 7. 缺口登记

nLab 没有、或基础文献在我们语料里完全缺失的，用工具登记（不要只在正文抱怨）：

```bash
"$PY" tools/add_gap.py --term-en "inf-scheme" --problem "nLab 无此条目；DAG 自造，需以本书定义为准" \
  --where "vol2 ch2 §1.1" --suggest "DAG XIII" --nlab "none"
```

## 8. errata

`reports/errata-<tag>.tsv`，第一行表头，制表符分隔：

```
vol	section	pdf_page	line_hint	type	original	problem	suggestion
```

`type` 用中文：笔误 / 数学错误 / 排版错误 / 引用错误 / 存疑。只记实质性错误；正文对应处加 `\footnote{译者注：……}`，照原文译、不静默修正。语法小瑕疵不记。

## 9. 交付物格式

`reports/vol2-<tag>-report.md`：

```markdown
# <tag> 报告
- 单元：V2-C06-INTRO / S01 / …
- 页数：252–315（64 页）
- 编译：0 error，PDF N 页
- 目检：p1 / p7 / pN
- 术语新词：N 条（见 term-proposals-<tag>.md）
- errata：N 条
- nLab 卡：N 张（slug…）
- 缺口：N 条
- partial / 未完成：无（或写清缺哪几页）
```

`reports/progress-<tag>.tsv`，一行一个单元，无表头，状态只用 `done` / `partial` / `blocked`：

```
V2-C06-INTRO	done	3页，编译通过
V2-C06-S01	done	13页，编译通过
```

## 10. 回复 lead（最后一条消息）

```
<tag> 完成：单元 N/N；PDF 0 error；目检 p1/p7/pN；errata N；卡 N；缺口 N；新词 N。
未完成：无 / 具体单元 + 缺页 + 原因。
```

时间紧：先保证**逐段对应、公式正确、编译通过**，再打磨文字。一个公式核对 10 分钟搞不定就先按最合理读法译并记 errata「存疑」，继续往下。06:00 前必须停手并如实标注 partial。
