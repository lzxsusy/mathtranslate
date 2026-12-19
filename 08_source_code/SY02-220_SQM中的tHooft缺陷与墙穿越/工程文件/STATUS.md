# SY02-220 状态（2026-12-19 20:36，终稿）

- 阶段：**已完成（终稿 v1.0）**。队列第 08 项已标「已完成」；RELEASE_REGISTER 已追加；成品随仓公开；已提交推送。
- 底本：arXiv:1810.07191v1，104 页；作者源 main.tex + 6 图；11 块全译，正文约 **29,022 汉字**（去注释 U+4E00–U+9FFF；含标题/脚注）。
- 最终成品：`成品/SY02-220_SQM中的tHooft缺陷与墙穿越.pdf`，**99 页，983,825 字节，sha256 `49a39be4b60a9e2e286e25c72a0530fd6edf89211d9a084789cbb25a82efc46f`**；与 `源码/main.pdf` 逐字节相同。
- 最终编译门（xelatex 三遍 exit 0）：**error 0 / Overfull hbox 0 / Overfull vbox 0 / Underfull 0 / Missing character 0 / undefined reference or citation 0**。详见 `工程文件/work/qa/qa_final_layout.md`。日志仅余两条非门禁提示：inputenc ignored（XeLaTeX）与源文 ch03 L427 `\large` in math mode 字体提示，不影响输出。
- 终校排版：final220 只做排版 token 修改（TikZ hex/hexs 节点宽 2.9em/2.2em、首幅箭图 node distance 2.6cm、IntroBranes 图宽 0.99\linewidth、ch03/ch07/ch09 长公式局部 \small、ch09 长表 \footnotesize、ch10 两个 8×8 矩阵 \small + \arraycolsep 3pt）。逐字节 diff 确认未改任何汉字/数学/编号/label/引用。终稿自动重排后部分目录/成品页码前移（总页数仍 99；资料卡 01/02 只引原文 PDF 页，不受影响）。
- QA：前八块 qa220 报告（初检 S1/S2 已修复并复审关闭；G1–G4/A1–A2 已修；A3 最小/极小保留非阻塞）；末三块 qa220b **0 严重/0 一般/0 建议**（95/95 显示式、194/194 行内式）。自动对账 11 块 label/ref/eqref/cite、环境、数学多重集一致。人工抽查未发现译文新引入数学错误。
- 门禁：`translate_kit gate` ✓；`contract --check` ✓（11/11；译后补录卡，已注明）；`check_delivery.py` ✓；`translate_kit check` 仅余 1 条环境数启发式告警（源 jheppub 定理类文字标记非环境，无漏内容）。
- 资料卡：五件套齐：00-速览、01-概念 40 条、02-命题 29 条、03-条款索引、04-术语文献勘误（E01–E21 等；Lead 已补 sweep 状态）。
- 术语：正文 wall crossing=穿墙（题名保留墙穿越）；localization=局部化；'t Hooft/Witten/AGT/Fermi 保留；glossary 52 条、definitions 16 条；world-volume=世界体、simply laced=单链、留数规定统一；A3「最小/极小」并存为非阻塞建议。
- 流程留痕：契约卡为译后补录；通读笔记为 Lead 摘要式速览，细读见 handoff 与 QA。
- 发布：RELEASE_REGISTER 行 `SY02-220` 已由 Lead 追加；.gitignore 例外成品随仓、L4 不入库；stats/inventory/推送见提交记录。
