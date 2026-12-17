# SY02-219 交接（2026-12-17）

- 状态：**已完稿**。底本 arXiv:2010.11837v1（80 页）→ 中译注本 61 页；正文 17,956 汉字（14 块）。
- 成品：`成品/SY02-219_Landau-Ginzburg模型中的范畴墙穿越.pdf`（61 页，2,019,440 字节，sha256 前 16 位 `012101e5ec7bfd11`）。
- 源码：`源码/main.tex`、`源码/chunks/ch01–ch14.tex`、`源码/chunks/sample.tex`、`源码/refs.tex`、`源码/front/导读.tex`、`源码/front/摘要.tex`、`源码/figures/`（18 图）。
- 资料卡：`资料卡/00-速览.md`、`01-概念.tsv`（54 条）、`02-命题.tsv`（34 条）、`03-条款索引.md`、`04-术语文献勘误.md`。
- 工程记录：`工程文件/BRIEF.md`、`STATUS.md`、`work/`（通读笔记、疑点清单 31 条、glossary 238 条、definitions 36 条、术语冻结、14 张契约、14 张 handoff、term_audit、qa_report、card_report、card_page_map、翻译须知、excerpts、chunks_coverage）。
- 门禁：`contract --check`、`gate`、`check` 通过；`check_delivery.py` 通过；xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character（仅 FandolSong sc 字体形状警告，无害）。
- 已知问题与处理：
  1. 原文 §7.3.2 (313)–(317) 存在内部矛盾；已照录并在译注与 `04-术语文献勘误.md` 说明（另见疑点清单）。
  2. 公式 (95)/(100)、(216)/(248)/(251)/(262)/(271)、(221)/(240)、(300)–(303)、(412)/(413)/(414)/(418)/(419)、(424) 等处原文疑似笔误均照录加注；未擅改数学内容。
  3. 图 17（ellipticinstss.png）宽度由源 `1.1\textwidth` 调整为 `1.0\textwidth`，避免越出版心；图件本体未改。
  4. 目录按源文显示 7.3.1/7.3.2；`\paragraph` 段落标题不进入目录（amsart 默认会按 subsubsection 级列入，已在 main.tex 处理）；参考文献的目录条目按原书省略（正文「参考文献」标题保留）。
  5. 正文术语 wall crossing=穿墙，题名/文件名按队列登记保留「墙穿越」；术语冻结见 `work/术语冻结.md`。
- 未做：无（Lead 2026-12-17 完成登记、提交与推送）。
