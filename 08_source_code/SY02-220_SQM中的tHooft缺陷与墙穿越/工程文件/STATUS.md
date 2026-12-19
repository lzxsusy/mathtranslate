# SY02-220 状态（2026-12-19 19:32，Asia/Shanghai）

- 阶段：**进行中 · 全译初稿 + 资料卡五件套已落盘，待终校清版与登记**。队列第 08 项保持「进行中」，不提前标「已完成」、未写 RELEASE_REGISTER、未推送。
- 选题与取源：Moore 队列第 08 项，arXiv:1810.07191v1，104 页；作者源 `WCinSQM_Submission.tex`（5636 行）+ 6 图已取到 L4 工作区。
- 全译：11/11 块由 11 名译手完成（8+3 并行）；Lead 主文件/摘要/导读/参考文献/图件装配。正文汉字约 **29,022**（去注释、按 U+4E00–U+9FFF 统计，含标题、脚注、摘要外正文）。
- 编译：`源码/main.tex` xelatex 三遍退出码 0；**0 error、0 Missing character、0 undefined reference/citation**；成品初稿 **99 页**，详见 `成品/` 与 `投稿信息.md` 的字节/sha256。
- 自动对账（Lead，`_qa220.py`）：11 块 label/ref/eqref/cite、环境、行内数学、显示数学、控制序列、注释全部一致（仅 ch02 多一行无影响的注释分段；ch04 为修图宽新增 width/linewidth 参数，非数学）。339+ 显示公式保真。
- 独立 QA（qa220，前八块）：报告 `work/qa/qa_report.md`。初检严重 2 项（ch03 漏译整句/定义分句）已由译手修复，QA 复审确认关闭；G1–G4、A1–A2 已由 Lead/译手修复并由 QA 定点核对关闭；A3「最小/极小」保留为非阻塞术语建议。前八块未发现译文新引入的数学错误。
- 独立 QA（qa220b，末三块 ch09–ch11）：报告 `work/qa/qa_report_ch09_11.md`，**严重 0 / 一般 0 / 建议 0**；95/95 显示公式、194/194 行内数学、label/ref/eqref、环境 111/111、注释 147 条全量一致，人工精查 41 式＋18 段未发现可证漏译、误译或术语不一致；`\rmk` 中文「注记」显示正常。
- 门禁：`translate_kit.py gate` ✓、`contract --check` ✓（11/11）、`tools/check_delivery.py` ✓（资料卡补齐后）。`translate_kit.py check` 仍报 1 条「环境数」启发式告警：源 jheppub 的定理类文本标记在译文为普通段落，无漏内容；待终校裁定。
- 排版：残留 **12 个 Overfull hbox + 1 个 Overfull vbox**（见 main.log；多为源文自带的超长公式/长表格；已修原 97pt 图溢出、首轮 30–52pt 中文段落溢出与大部分 Underfull）；**尚未达到仓库 0-0-0-0 的终稿成品门**，故只称初稿。
- 资料卡：`资料卡/` 五件套齐：00-速览（58 行）、01-概念.tsv（40 条）、02-命题.tsv（29 条）、03-条款索引.md、04-术语文献勘误.md（E01–E21 等）；TSV 列数/非空已校验。
- 流程欠账（如实）：（1）`work/contracts/ch01–ch11.md` 是译文收齐后按块复核补录的「译后补录契约」，并非施工前冻结；gate 只校验状态字段，已注明补录性质。（2）通读笔记为 Lead 摘要式速览；各块细读见 11 份 handoff 与 QA 报告。（3）`translate_kit prep` 的默认 18 页块仅作参考，实际按章节/子节边界改为 11 块（chunks.json）。（4）未登记未发布，待主人/终校决定。

## 下一步（终校清单）

1. ~~独立复审 ch09–ch11 的 QA 报告~~（已完成：0 严重、0 一般、0 建议）。
2. 逐个处理 main.log 的 12 个 Overfull hbox / 1 个 Overfull vbox（数学式可考虑 \small/拆行/缩小间距；源文已有项可加注明），重跑三遍至目标门，复算成品字节/hash并同步投稿信息、README、队列。
3. 全量复核资料卡 01/02 页码与引文，补「最小/极小」术语裁定。
4. 完成 `RELEASE_REGISTER.csv` 追加与 `.gitignore` 例外（已预置）、`make_stats.py --write`/`tools/inventory.py --write` 等发布步骤（须在真正完工后）。
