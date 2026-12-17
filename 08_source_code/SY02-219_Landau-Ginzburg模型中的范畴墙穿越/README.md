# SY02-219 Landau–Ginzburg 模型中的范畴墙穿越（Khan–Moore）

Ahsan Z. Khan, Gregory W. Moore, *Categorical Wall-Crossing in Landau-Ginzburg Models*, arXiv:2010.11837v1（2020-10-22，80 页）。

- 成品：`成品/SY02-219_Landau-Ginzburg模型中的范畴墙穿越.pdf`（61 页，2,019,440 字节，sha256 前 16 位 `012101e5ec7bfd11`）
- 源码：`源码/main.tex` + `源码/chunks/ch01–ch14.tex` + `源码/chunks/sample.tex` + `源码/refs.tex` + `源码/front/导读.tex` + `源码/front/摘要.tex` + `源码/figures/`（18 图）
- 资料卡：`资料卡/`（五件套：速览、概念 54 条、命题 34 条、条款索引、术语文献勘误）
- 工程记录：`工程文件/BRIEF.md`、`工程文件/STATUS.md`、`工程文件/HANDOFF.md`、`工程文件/work/`（通读笔记、疑点清单 31 条、glossary 238 条、definitions 36 条、术语冻结、14 张契约、14 张 handoff、term_audit、qa_report、card_report、card_page_map）
- 构建：`cd 源码 && xelatex main.tex`（三遍，ctex/fandol；preamble 已关闭 fontspec 数学重映射，图 17 宽度按版心微调）
- 体例：原文 424 个编号公式逐式照录、编号不变；13 个不编号定理类标题以无编号环境呈现；目录含原书 §7.3.1/§7.3.2；36 条译注、24 条作者脚注
- 质量门：xelatex 0 error / 0 Overfull / 0 Underfull / 0 Missing character（仅 FandolSong sc 字体形状警告，无害）；`translate_kit gate`、`contract --check`、`check`、`check_delivery` 通过；独立复核无阻塞（`work/qa_report.md`）
- 术语：正文 wall crossing=穿墙（题名/文件名按队列登记保留「墙穿越」，导读说明）；fan=扇（半平面扇/循环扇）；A∞-/L∞- 带连字符；thimble 保留英文、首现 `thimble（顶针）`；完整裁决见 `工程文件/work/术语冻结.md`
