# DAG 两卷中译工程 — 施工文件（BRIEF）

> 适用：《Derived Algebraic Geometry I: A Study in Derived Algebraic Geometry》《… II》 Gaitsgory–Rozenblyum，AMS 2021。
> 本文件是**唯一施工依据**。每次会话开工先读本文件 + `TERMINOLOGY.md` + `PROGRESS.md`，三份读完再动手。

---

## §0 目标

把两卷英文原书译成**可直接编译的中文 LaTeX**，逐节推进，长期维护。产出四件：

| 产出 | 位置 | 说明 |
|---|---|---|
| 译文 LaTeX | `src/vol1/`、`src/vol2/` | 按节一文件，`main.tex` 汇总 |
| 编译 PDF | `build/` | 每次会话结束时必须能编译通过 |
| 译注与勘误 | `src/*/notes.tex`、`reports/errata.tsv` | 原文错误、疑似笔误、译者补证 |
| 进度台账 | `PROGRESS.md` | 唯一进度真相，每次会话必须更新 |

**不在范围**：改写原书结构、增删定理、把证明换成自己的写法、翻译参考文献条目与索引词条。

---

## §1 输入材料

| 文件 | 页数 | 说明 |
|---|---|---|
| `original/vol1.pdf` | 568 | Part I 预备（ch1–3）+ Part II IndCoh（ch4–6）+ Part III 对应范畴（ch7–9）+ 附录 (∞,2)-范畴（ch10–12） |
| `original/vol2.pdf` | 467 | Part I Inf-schemes（ch1–4）+ Part II 形式几何（ch5–9） |

- 两卷均为 pdfTeX 正式电子版（非扫描），**文字层完好**：`pdftotext` 可直接抽出公式与 ∞，命中率远高于扫描件。
- **书签不可信**：TOC 里的 "(,1)-categories" 是丢 ∞ 的显示问题，正文有 ∞。以正文为准。
- 结构清单：`_toc.txt`（含 PDF 页号）；索引主词：`_index_terms.txt`（345 条，已据两卷 Index 抽出）。
- 页码换算：PDF 页 = 书页 + 偏移（各卷前置页不同，**用 `_toc.txt` 的实测页号，不许心算**）。

**铁律**：
1. 数学内容以 PDF 正文为准；文字层抽不出来时，用 `tools/pdf_pages.py` 渲图核对，不许猜。
2. `original/` 只读，任何人不得改动。
3. 原书错误 → 照译 + 译者注；不改原文、不静默修正。

---

## §2 环境与命令

```bash
PY="C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe"
XELATEX="C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe"
```

- Python 3.12（pymupdf / Pillow 可用）。
- **本机字体缺 Noto Serif CJK SC**：preamble 用可用族 `Noto Serif SC` / `Noto Sans SC` / `KaiTi`；不得引入本机没有的字体。
- 无 `read` 工具时用 `ops_inspect_local_file`；Bash 无 heredoc（PowerShell 也没有），多行脚本先落盘再执行。
- 编译只作**语法体检**：字体替代后的版面不等同于最终版式，不许拿它当排版验收。

常用：
```bash
"$PY" tools/pdf_pages.py text vol1 44-46 -o /tmp/p.txt     # 抽文本
"$PY" tools/pdf_pages.py png vol2 232 --dpi 140            # 渲页核对公式
```

---

## §3 目录结构与写入权限

```
DAG-数译/
├─ BRIEF.md  TERMINOLOGY.md  PROGRESS.md
├─ original/            # 只读
├─ src/vol1/  src/vol2/ # 译文（每次会话只写自己负责的节文件）
├─ build/               # 编译产物
├─ reports/             # 每次会话一份 report + errata.tsv
└─ tools/
```

- 每次会话**只写**：自己负责的 `src/volN/chNN/sec-*.tex`、`notes.tex` 对应段落、`reports/*`、`PROGRESS.md` 自己那一行。
- `main.tex`、`TERMINOLOGY.md`、`BRIEF.md`：只有主控（lead）能改。

---

## §4 冻结：术语

`TERMINOLOGY.md` 是**冻结表**。施工时：

1. 译前 5 分钟通读本表 §0–§7；
2. 遇到表内词，按表写，不许自创；
3. 遇到表外词，按优先级处理（本表 > 香蕉空间 > nLab 判断 > **保持英文**）；
4. 新增词只能追加到表 §9 待议区 + `PROGRESS.md` 登记，**不许直接改正文区**；
5. 每次会话结束跑 `tools/term_check.py`（若不存在则先建）：把译文里出现的译名与表比对，报出偏离项。

### §4.1 nLab 查证制、查证留痕与缺口登记（2026-11-25 增补，同日两次收紧）

**为什么有这一条**：DAG 是 ∞-范畴语言写成的地基书，大量构造（笛卡尔纤维化、直化、完备 Segal 空间、t-结构、对偶、迹、操作子）在中文里没有公认译法。nLab 是这套语言最系统的英文百科，且每条目末尾的 References 就是该概念的原始文献清单——它同时解决「这个词怎么理解」和「该去读哪篇」两件事。

1. **遇到 ∞-范畴构造先查 nLab**：`https://ncatlab.org/nlab/show/<条目名>`（空格写 `+`，nLab 直连可用）。本地索引在 `C:/Users/admin/Downloads/无穷范畴参考资料/`：`nlab-pages.tsv`（nLab 全站 20,215 条页面，可 grep）、`nlab-index.tsv`（434 条「术语 ↔ nLab ↔ 我们的译文覆盖」）、人读版 `参考索引.md`。
2. **三层用法**：读 Idea 段理解构造 → 读 Definition 段核对原文用词是不是同一个概念 → 读 References 段定位原始文献（判断「有没有稳定中文叫法」的依据在此）。
3. **查证留痕（硬要求）**：每读一个 nLab 条目，就必须在 `C:/Users/admin/Downloads/无穷范畴参考资料/cards/` 下落一张资料卡：
   ```
   python tools/nlab_card.py new "<slug>" --why "从哪一节查过来、要解决什么"
   python tools/nlab_card.py check --strict     # 必须 0 error 0 todo
   python tools/nlab_card.py index
   ```
   卡片至少写清：`definition_zh`（自己的话，≥20 汉字）、`key_points`（≥3 条，写「为什么这样定义」「与相邻概念差在哪」）、`references`（nLab 页给的原始文献，英文原样，≥1 条）、`our_term`（对应冻结表哪个词，或写「无先例-保持英文」）、`used_in`（哪一卷哪一节）。
   **理由**：查过不留卡，等于没查——下一个译手还得重查，而且理解随对话消失。卡片是可检索的锚点：以后 grep 一个词，能连带捞到「谁查过、查到什么、原始文献是哪篇」。
   不要求每个术语都查 nLab，但**凡查过的必须留卡**，不许只在上下文里看一眼就接着写。
4. **保持英文的判据**：香蕉空间与 nLab 都查不到稳定中文先例时，保持英文并在首次出现处给一句定义——不许硬造译名。
5. **缺口登记**：以下两类必须追加一行到 `C:/Users/admin/Downloads/无穷范畴参考资料/gaps.tsv`，**不许只在正文里抱怨一句**：
   - nLab 也没有条目的构造（多为 DAG 自造词，如 ind-scheme、ppf、passable）→ 由我们定义；
   - 该概念背后的**基础文献**在语料里完全没有（例如 chiral algebra 只有 BD 那本书、无中译无免费版）→ 记文献缺口，等排期补。
   列：`id / term_en / 问题 / 出现位置 / 建议补的文献 / nLab / 状态 / 登记时间`；状态用 `todo / 补译中 / 已补 / 不补（保持英文）`。
6. **汇报必带**：整卷报告与中文汇报里都要写「登记缺口 N 条」「nLab 卡 N 张」，缺一条视为漏做。

---

## §5 工作单元与排期

- **排期**：每周四 18:00 跑第一卷；每周五 18:00 跑第二卷（两条独立定时任务）。
- **一次会话 = 一整卷**。进门就把该卷全部单元（第一卷 77 个 / 568 页；第二卷 69 个 / 467 页）译完、编出 PDF、台账全绿，才算交付。
  用户口径（2026-11-25）：先要成品，再迭代——「像工程产品一样」，不是一节一节挤。
- **单元的用途**是分工与验收，不是单次任务边界：主会话按章 fan-out 给 subagent，章内按 `PROGRESS.md` 的节顺序逐节译。
- **并行**：第一卷 12 章（含附录 ch10–12）、第二卷 9 章；同时在跑 4–6 个 subagent，跑完一个补一个。每个 subagent 独占自己的 `src/volN/chMM/`。
- **顺序**：章可并行；章内按节顺序，不跳节。
- 硬交付：**整卷 tex 能编出完整 PDF**（目录、参考文献、索引都在）。润色、统稿、补注属于后续迭代轮。

---

## §6 单次会话流程

**Phase 0 对齐（15 min）**：读 `BRIEF.md` → `TERMINOLOGY.md` → `PROGRESS.md`（章/节/页范围表）→ 确认本次是「整卷」。
**Phase 1 建计划（15 min）**：`create_goal`（目标＝本卷全部单元译完并编译通过）；从 PROGRESS 生成每章任务书（章号、节列表、PDF 页范围、输出目录、术语表路径），写到 `reports/plan-<vol>.md`。
**Phase 2 分章翻译（主体，3–5 h，并行）**：每章派一个 subagent（章节超过 60 页就一章拆两个）；同时跑 4–6 个。subagent 只写自己章目录，约束：只读 PDF、术语按冻结表、公式逐条核对、正文不省略、编号照原文。每章自检：`xelatex` standalone 能过。
**Phase 3 合卷（45 min）**：`main.tex` include 全部章；`xelatex` 两遍（必要时三遍）；修 error 与 undefined reference；出 `build/volN.pdf`。
**Phase 4 体检（45 min）**：`tools/term_check.py --strict`；定理编号与原文一一对应；缺字（Missing character）清零或登记；目录/参考文献/索引可生成；`PROGRESS.md` 全部单元标 done。
**Phase 5 交付（15 min）**：`reports/volN-final-report.md`（覆盖度、页数对照、编译结果、errata 条数、遗留下次迭代的点）+ 中文 3–5 行汇报。

---

## §7 质量门

每个单元必须全过：

1. 该单元原文页**逐段都有对应**，无整段省略（抽查 3 处首尾句）。
2. 定理/命题/引理/定义编号与原文一一对应，无重号漏号。
3. 交叉引用（编号、页码）可解析；未解析的写 `\todo{}` 并在 report 列出。
4. 术语偏离 `TERMINOLOGY.md` = 0。
5. `xelatex` 零 error；warning 记入 report。
6. 原文明显笔误 → 至少 1 条译注或 errata（若本单元确有）。
7. `PROGRESS.md` 该行状态更新，含页数、耗时、遗留。

全卷（合卷时，缺一不可）：目录可生成、参考文献挂接、索引不崩、页码连续；`PROGRESS.md` 全卷单元 100% done；PDF 页数与原书对照（第一卷 568、第二卷 467）偏差 ≤ 10%；`term_check --strict` 零偏离。

---

## §8 交付格式

- 节文件：`src/vol1/ch03/sec-03-02.tex`，首行注释写 `% source: vol1 p.178-196`。
- 定理环境：`\begin{theorem}[原文编号]`，编号由 preamble 统一，不手写。
- 译注：`notes.tex` 里 `\note{<节号>}{<内容>}`，正文用 `\footnote{译者注：…}`。
- errata：`reports/errata.tsv`，列 `vol,section,pdf_page,line_hint,type,original,problem,suggestion`；`type ∈ typo|math-error|missing-assumption|reference`。
- report：`reports/vol1-03-02-report.md`，五段：范围 / 完成度 / 编译 / 存疑 / 下次起点。

---

## §9 失败处理

- 抽不出文字层 → 渲图人工读，不许跳；实在读不出 → 该处 `\todo{ocr}` 并在 report 标 high。
- 编译不过且 30 分钟修不好 → 回退该文件到上一版（`src/*/.bak`），report 标 blocked。
- 某章 subagent 失败/超时 → 主会话换手重派一次；再失败则主会话自己补该章，其余章继续，不被单章拖死。
- 整卷译不完 → 06:00 硬停；`PROGRESS.md` 把未完成单元标 `partial`，报告里逐章列「已完成/未完成/缺口页数」，下一轮从缺口续。**不许装懂、不许留空定理、不许用「略」占位。**
- 中断后恢复：只认 `PROGRESS.md` 的状态，不凭记忆。

---

## §10 时间预算

18:00 开工 → Phase 0–1 到 18:30 → Phase 2 并行译到 23:00–01:00 → Phase 3–4 到 02:00 出整卷 PDF → 剩余时间修质量问题，**06:00 硬停**。宁可交「全卷可编译 + 少量待润色」，不交「半卷精雕」。

---

## §11 汇报口径

中文，3–5 行，先说结论（整卷完成度：几章几节共几页 / PDF 编没编过），再说 errata 条数与下一轮迭代建议。不写过程流水账。
