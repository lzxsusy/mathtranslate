# 施工单 BRIEF（SY02-87）

## 原文

| 项目 | 值 |
|---|---|
| 编号 | SY02-87 |
| 篇目 | Nadler–Yun, *Geometric Langlands correspondence for SL(2), PGL(2) over the pair of pants*（arXiv:1610.08398v2，42 页）＋ Færgeman–Raskin, *The Arinkin–Gaitsgory temperedness conjecture*（arXiv:2108.02719v1，11 页） |
| 底本 | `source/volume.pdf`（53 页，两篇合并） |
| 原文 LaTeX | `source/ny_main.tex`、`source/fr_src/fr.tex`（均来自 arXiv 源包） |
| 计划 | `_meta/每日翻译计划.tsv` seq 18（2026-12-04 起，2 天） |

## 施工方式

- **不重抄公式**：按节切分原始 LaTeX 源，译者只把英文散文译成中文；所有数学环境、`\xymatrix`、`\label/\ref/\cite`、环境名、编号一律原样保留。这样公式与编号零风险。
- 两篇各自沿用原前导区（宏体系冲突，不合并），分别编译 `源码/main_ny.tex`、`源码/main_fr.tex`，最后由 `tools_finalize.py`（三遍编译 + 页码续接 + PyMuPDF 合并）生成成品 PDF。
- 中文方案：ctex（fontset=fandol，scheme=chinese）+ xeCJK；定理类环境名本地化为「定理/引理/命题/推论/猜想/断言/事实/拟设/定义/构造/注/例/问题」。
- 译注统一 `\zhnote{…}`，且必须带 `[来源：原文 §x p y]` 或 `[译者按：…]`，否则 `kit check` 报错。

## 分块表

见 `工程文件/work/chunks.json`（17 块：ch01–ch14 为 NY，fr01–fr03 为 FR；每块对应 `源码/chunks/<id>.tex`）。

## 完稿对账（2026-12-04 完成）

- [x] `kit gate` 通过（通读笔记、疑点清单=0 未解、术语表、definitions、17 张契约卡）
- [x] `kit check` 无问题（译注来源、引用闭合、标点、残留标记）；仅剩 1 条「路线偏离」为已知假阳性（见投稿信息）
- [x] 三遍 xelatex：0 error / 0 Overfull / 0 Missing character（NY 46 页 + FR 13 页 = 59 页）
- [x] `成品/SY02-87_裤子上的SL2-PGL2几何Langlands与定型性猜想.pdf`（sha256 `c2b487ea9fa2fea3…`）
- [x] `资料卡/00–04`、`03_translations_meta/SY02-87/投稿信息.md`
- [x] `RELEASE_REGISTER.csv` 补行、计划 TSV 与清点 TSV 回填、`make_stats.py --write`、`tools/build_site.py`
- [x] `git push atomgit master:main`

分块实况：17 块全部译毕；01–14 为 NY（`ch01`–`ch14`），fr01–fr03 为 FR。译注 39 处、术语 39 条、定义 9 条、疑点清单 14 条（全部已解）。

## 已知坑

1. NY 前导区 `\textup` 与 `\xymatrix` 冲突 → 构建时换 `\mathrm`（见 `tools_build_main.py`）。
2. 源文件 CR CR LF → 读入时归一化，否则 TeX 报 `Missing $ inserted`。
3. NY 源有 latin-1 残字节（`1\x84--199`、`Langlands\xd5`）→ 读入前字节替换。
4. FR 原稿 `^{\dot}` 无参数 → 统一作 `^{\bullet}`。
5. NY 摘要不能出现数学（msbm 家族 6 在 9pt 摘要里未定义）→ 摘要只写中文散文。
6. `kit check` 要求译注带来源标记、中文之间不许半角标点、不许留 TODO/待补。
