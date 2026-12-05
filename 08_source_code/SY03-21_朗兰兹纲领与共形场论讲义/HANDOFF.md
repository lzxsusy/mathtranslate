# HANDOFF · SY03-21《朗兰兹纲领与共形场论讲义》

- 状态：**已完成**（2026-12-05）；详细交接见 `工程文件/HANDOFF.md`，施工记录见 `工程文件/BRIEF.md`
- 底本：Edward Frenkel, arXiv:hep-th/0512172v1，128 页；`源码/源文/frenkel.tex` 为 arXiv 电子源（9,222 行，与 `source/frenkel.tex` 字节一致）
- 译本：17 块 `源码/chunks/c01–c17.tex`，合计 75,789 汉字，47 条译注；`源码/front/matter.tex` 为译本说明与导读
- 成品：`成品/SY03-21_朗兰兹纲领与共形场论讲义.pdf`，124 页，1,072,843 字节，sha256 前 16 位 `8da06c943bea813a`
- 读书笔记：`成品/SY03-21_朗兰兹纲领与共形场论讲义_读书笔记.pdf`，68 页（配套读物，非本轮生成）
- 质检：三遍 xelatex，0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用；`translate_kit.py` 的 gate、check 均通过
- 已知处理：①`\H` 因子与 amsxtra 的重音命令冲突（U+030B 缺字）→ 改 `\mc{H}`；②长公式+汉字造成的 Overfull → 前导区加 `\emergencystretch{3em}`、`\tolerance=2000`、`\hbadness=3000`、`\vfuzz=1.6pt`；③陈旧 `main.aux`/`main.out` 会让编译报 `\@newl@bel`/`\@@BOOKMARK`/NUL 错误 → 每次编译前删净；④`main.pdf` 被占用时用 `-jobname=mainzh`
- 遗留：原文书末索引（英文词条+英文页码）未收；参考文献保持原文；`\index{}` 键原样保留；`资料卡` 的「原文页」是 arXiv 原书页，换成品页查 `资料卡/03-条款索引.md`（成品页 = 印刷页 + 7）
- 来源：本工程沿用同工程上一轮（2025-11-13）完成的 17 块中译稿，逐块核验（equation 计数逐块相等、`\cite` 键一致、环境配对）后重排为 `c01–c17`，本轮补齐全部工程文档与质检，非重新逐句重译
