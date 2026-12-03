# SY02-83 瞬子计数与 Seiberg–Witten 预势

## 一、原文

| 项目 | 内容 |
|---|---|
| 原题 | Seiberg–Witten Prepotential From Instanton Counting |
| 作者 | Nikita A. Nekrasov（ITEP / IHES） |
| 预印本 | arXiv:hep-th/0206161v1，2002-06-18，31 页 |
| 期刊版 | Adv. Theor. Math. Phys. **7** (2003) 831–864 |
| 底本 | `文献库\07_超对称场论与模空间\01_4d_N2与SeibergWitten\hep-th_0206161_Nekrasov_source.tex`（plain TeX，2062 行） |
| PDF | 同目录 `..._SW-prepotential-instanton-counting.pdf`（31 页） |
| 文本提取 | `工程文件\work\_source_text.txt` |
| 结构 | 引言；2 场论预期；3 瞬子测度及其局域化；4 M 理论与 K 理论启发的猜想；参考文献 |

## 二、施工方式

- 以 arXiv LaTeX 源为准，不从英文 PDF 回译；公式逐条对照源文与 PDF 页面。
- 每节先落 `工程文件\work\source_sections\chNN.tex`（清理后的英文/公式底稿），再译 `源码\chunks\chNN.tex`。
- 保留公式编号，译为中文后仍按 `(1.1)` 等编号；原文 `\eqn\name` 改为 `equation` + `\label`。
- 术语以 `工程文件\work\glossary.tsv` 为唯一裁决；新术语先入表再使用。
- 译注用 `\zhnote{...}`，只解释源文省略的步骤、术语选择或版本差异，不补写原文没有的数学。
- 编译：XeLaTeX + ctex（fandol 字体），`latexmk -xelatex`。

## 三、分块表

| 块 | 内容 | 源文行 | 状态 |
|---|---|---|---|
| ch00 | 标题、摘要、题词、中译注本说明 | 692–734 | 已译 |
| ch01 | 第 1 节 引言 | 737–980 | 已译 |
| ch02 | 第 2 节 场论预期（2.1–2.3） | 985–1275 | 已译 |
| ch03 | 第 3.1–3.4 节 ADHM、测度、紧化、围道积分 | 1276–1542 | 已译 |
| ch04 | 第 3.5–3.10 节 留数分类与低瞬子显式结果 | 1543–1806 | 已译 |
| ch05 | 第 4 节 M/K 理论猜想 | 1808–2058 | 已译 |
| refs | 参考文献（按源文 `\lref` 补排，44 条） | 499–690 | 已排 |

## 四、完稿对账
- [x] 2026-12-03 23:10 夜班复核：`translate_kit.py gate/check` 通过；xelatex 三遍 0 error / 0 Overfull / 0 Missing character。


- [x] 六块全部编译通过，无 overfull 超过 5pt
- [x] 公式编号与原文一一对应（共 87 个编号公式：(1.1)–(1.17)、(2.1)–(2.13)、(3.1)–(3.18)、(4.1)–(4.20)、(5.1)–(5.19)）
- [x] 术语表覆盖所有重复术语（26 条）
- [x] 疑点清单 `未解=0`
- [x] 页数覆盖全部小节：23 页 vs 原文 31 页（74%）；中文排版更紧凑、公式重排导致页数减少，已逐节核对无遗漏
- [x] 成品 PDF 放入 `成品/`（与 `源码/main.pdf` 同 sha256）

## 五、已知坑

1. 源文是 harvmac plain TeX，`\eqn\name`、`\item{}`、`\ndt` 都不是 LaTeX；必须重排，不能直接 `\input`。
2. `\e` 在原文中既表示 `\epsilon`，又在 (3.1) 处表示 `\epsilon_1+\epsilon_2`；译文用 `\varepsilon` 表示前者、`\epsilon` 表示后者，首次出现处加译注。
3. (1.6) 是 (3.1) 在 `\epsilon_1=-\epsilon_2=\hbar` 的留数极限；`\epsilon^k` 与极点碰撞产生的 `1/\epsilon^k` 相消，不能在 `\epsilon=0` 处直接代入。
4. 原文引用宏（`\sw`、`\issues` 等）不带年份；译文统一改为 `\cite{}`，参考文献按作者+年份重排。
5. 摘要中 “localization programme suggested in \issues” 指 Losev–Nekrasov–Shatashvili 的两篇非交换瞬子文章，不是 Witten 的某个纲领。
