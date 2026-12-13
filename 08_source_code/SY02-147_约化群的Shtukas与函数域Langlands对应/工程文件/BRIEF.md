# SY02-147 BRIEF — 约化群的 Shtukas 与函数域 Langlands 对应

## 0. 认领

| 项 | 值 |
|---|---|
| 队列 | `_meta/拉夫格文献翻译队列_2026-12.tsv` 第 02 行（计划日 2026-12-12，逾期） |
| 工程号 | **SY02-147**（队列预留 136/137 已被威腾工程占用，按「08_source_code 最大号 +1」现场取号；146 在另一 worktree 在建） |
| 认领时间 | 2026-12-13 10:20 |
| 认领人 | lead（主控会话），子代理分工见 `work/思维导图.md` §3 |
| 选目理由 | 31 页英文综述，有 arXiv LaTeX 源；是整条拉夫格队列「从 shtuka 到整体参数化」的最短入口；体量正好一天交付，且能补上 12-12 的欠账 |

## 1. 底本

- 作者：Vincent Lafforgue（CNRS et Institut Fourier, UMR 5582, Université Grenoble Alpes）
- 题名：*Shtukas for reductive groups and Langlands correspondence for function fields*
- 出处：arXiv:1803.03791v1；PDF 31 页；英文。
- 电子源：arXiv e-print 单文件 `main`（latin1 编码，已转 UTF-8 存 `work/source_en.tex`，119,312 字符）。
- 底本 PDF：`工程文件/work/底本.pdf`（31 页，文字层完好；`work/pages/pNNN.txt` 逐页文本）。
- 权利：arXiv 预印本；译文 `rewritten`，底本 L4 禁入（不进公开仓）。

## 2. 结构页表（原文 14 节）

| 节 | 原文标题 | PDF 页 | 块 |
|---|---|---|---|
| §1 | Preliminaries | 2–5 | ch01 |
| §2 | Reminder on automorphic forms | 6 | ch02 |
| §3 | Class field theory for function fields | 7–8 | ch02 |
| §4 | The Langlands correspondence for split tori | 9 | ch03 |
| §5 | Reminder on the dual group | 9–10 | ch03 |
| §6 | Presentation of the main result of [coh] | 11 | ch03 |
| §7 | The stacks of shtukas and their ℓ-adic cohomology | 11–16 | ch04–ch05 |
| §8 | Excursion operators and the main theorem of [coh] | 17–21 | ch06–ch07 |
| §9 | Local aspects: joint work with Alain Genestier | 22 | ch08 |
| §10 | Independence on ℓ | 22–23 | ch08 |
| §11 | Conjectures on Arthur parameters | 23 | ch08 |
| §12 | Recent works on the Langlands program for function fields in relation with shtukas | 24 | ch08 |
| §13 | Geometric Langlands program | 24–27 | ch09 |
| §14 | Homage to Alexandre Grothendieck (1928–2014) | 27 | ch09 |

参考文献 86 条（`源码/refs.tex`，英文原样保留，不译）。

## 3. 翻译决定（开工前冻结）

1. **保留原文不译**：`shtuka/shtukas`（Drinfeld 自造词；本底本用 shtuka 拼法）、`chtouca`（法文文献拼法，出现时保留）、`fourre-tout`。首次出现给一句中文说明，此后原样。
2. **人名/机构不音译**：Langlands、Drinfeld、Grothendieck、Genestier、Arthur、Satake、Hecke、Weil、Harder–Narasimhan、Bun_G 等。
3. **记号不改**：$\on{Bun}_G$、$\Cht$、$H_{\{I\},W}$、$\ell$、$\widehat G$、$\mathbb F_q$、$O_X$、fraction field $F$ 等一律沿用原文；原文 `\on{}` 宏在译文中保留。
4. **定理/公式编号沿用原文**：原文只有 `\newtheorem{thm}[section]` 系列（定理/命题/引理/定义/注）与 `\numberwithin{equation}{section}`；译文环境名改中文，计数器与编号原样。
5. **文献表不译**；正文 `\cite` 原样。
6. **6 处 `xymatrix`**：先试 MiKTeX 直编 `xy`；若宏包不可用或字形异常，转 tikz-cd（转换须在块报告里逐图登记）。
7. **译注**：只加「理解性桥梁」与「底本歧义」两类，每条必须带来源（原文 §/页），写在 `\zhnote{…}` 内；原则上每块 ≤ 4 条。
8. **页锚**：每个自然段开头用 `\ysrc{<PDF 页>}` 标注对应底本页。

## 4. 交付物清单（对应 17 号 §7 七条）

| 项 | 路径 | 状态 |
|---|---|---|
| BRIEF / STYLE_GUIDE / 开工必读 | `工程文件/` | ✅ 本文 + STYLE_GUIDE |
| 数据表（分块/术语/定义/疑点） | `工程文件/work/{chunks,glossary,definitions,疑点清单}` | ⏳ 见 `work/数据表.md` |
| 思维导图 | `工程文件/work/思维导图.md` | ✅ |
| 译文源 | `源码/main.tex` + `源码/chunks/ch01–ch09.tex` | ⏳ |
| 成品 PDF | `成品/SY02-147_….pdf` | ⏳ |
| 资料卡五件套 | `资料卡/00-速览 … 04-术语文献勘误` | ⏳ |
| 登记 | `RELEASE_REGISTER.csv` + `03_translations_meta/SY02-147/` | ⏳ 完工时 |
| 队列回填 | `_meta/拉夫格文献翻译队列_2026-12.tsv` 第 02 行 | ✅ 进行中 → 完工改已完成 |

## 5. 状态

- [x] 认领、取号、底本下载、文本抽取、分块
- [x] G0 通读（通读笔记 269 行 + 疑点 54 条 + 术语 85 条冻结 + 定义 91 条）
- [x] G1 块契约（9 张，Lead 已审）
- [x] S1 九块翻译（9 个 high 档会话 + 引言补译）
- [x] S2 装配（xelatex ×3：0 error / 0 Overfull / 0 Underfull / 0 Missing character / 0 undefined；成品 30 页）
- [x] S3 验收（术语 12 组全绿、结构审计 PASS、9/9 抽样；2 条低severity 勘误已改；6 条术语由 Lead 裁定）
- [x] 资料卡五件套（00–04）+ `datasets/sy02147/` 21 张 JSON 卡（quote 40/40、card_spec 0 错）
- [x] 登记（RELEASE_REGISTER / 03_translations_meta / 队列 / CHANGELOG）

## 6. 交付记录

- 成品：`成品/SY02-147_约化群的 Shtukas 与函数域 Langlands 对应.pdf`，30 页，428,802 字节，sha256 前 16 位 `8bea0d288f8c210f`。
- 正文 14,007 汉字（九块 13,207 + 引言 789 + 导读 12）；译注 26 条；`\ysrc` 页锚 147 处。
- 验收：`工程文件/work/S3_验收报告.md`（有条件通过 → Lead 裁定 6 条术语后转通过）；`勘误表.tsv` 2 条（已改）。

## 7. 已知风险

1. **法文源混用**：作者英文稿里保留了法文术语（shtuka/chtouca 并存），以底本用词为准，不统一成一种拼法。
2. **§7–§8 是技术核心**（各约 1.9 万字符），已各拆两块；块界在 Remark/命题之前，交接卡必须写「上块已建立哪些记号」。
3. **`\cite{coh}`** 指作者本人的长文（arXiv:1209.5352）；译文保留 `[coh]` 标签，导读里给出全名。
4. **Homage 一节**（§14）是纪念文字，不是数学；译文保留其文体，不加译注。
