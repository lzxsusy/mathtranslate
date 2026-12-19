# SY02-220 HANDOFF（2026-12-19 19:32）

## 现在在哪

- 全译初稿已成：11 块、正文约 29,022 汉字、成品 99 页，xelatex 三遍 0 error。五件套资料卡已落盘，前八块独立 QA 已复审关闭严重项；末三块独立 QA（qa220b）为 0 严重 / 0 一般 / 0 建议，详见 `工程文件/work/qa/qa_report_ch09_11.md`。状态保持 **进行中**（终校未收口，未登记未发布）。
- 文件索引：见 `BRIEF.md`、`README.md`、`STATUS.md`、`投稿信息.md`；自动 QA 脚本在仓外临时目录（Lead 会话），其结论记入 `work/qa/`、`STATUS.md`。

## 如何续做

1. 先读 `STATUS.md` 的终校清单与 `work/qa/qa_report*.md`。不要重译已完成块。
2. 如要修排版：改 `源码/main.tex` 的全局 tolerance/emergencystretch 或对应 `chunks/chNN.tex` 的非数学排版（不得改公式含义）；`xelatex main.tex` 三遍；统计 `^Overfull|^Underfull|Missing character|^!`；同步复制 `main.pdf` 到 `成品/`，更新 `投稿信息.md`、`README.md` 的页数/字节/sha256。
3. `
mk` 宏已改为中文「注记」显示；`ppendix` 只在 main 中，ch07 不重复；ch09 前有 `\clearpage`；ch04 图宽 width=0.9linewidth；主文件已移除未用的 `\input{epsf}`。
4. 术语：`work/术语冻结.md` + glossary 52 条（含 world-volume=世界体、simply laced=单链、Fermi multiplet=Fermi 多重态）。已统一：费米多重态→Fermi 多重态、世界体积/世界面→世界体、超量子力学→超对称量子力学、单边→单链、处方→规定。正文 wall crossing=穿墙，题名沿用「墙穿越」。
5. 公式保真：`work/excerpts/`、作者 tex 为 L4，只可读；发现源文疑点照录并在 `work/疑点清单.tsv`/资料卡04/译注登记，不擅改；ch04 handoff 的 erf 符号等经 QA 回源确认均为原文已有。
6. 未完成发布动作：QA 末三块已收口（0 问题）→排版终校→（若达到仓库门槛）RELEASE_REGISTER.csv 追加一行、make_stats/inventory/check_compliance、更新队列为已完成、只 add 本次路径、fetch+merge、push。本次检查点提交不包含这些声称。

## 本次检查点（待最终写入）

- 见 `_meta/并行翻译批次_2026-12-19_Moore_SY02-220.md` 末尾进度与 git log。下次开工先 `git log -1` 核对。
