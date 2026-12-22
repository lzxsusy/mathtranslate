# SY22-09 工程简报（BRIEF）

## 一、底本与范围

- 题名：*Non-Invertible Symmetries from Holography and Branes*；中译《全息与膜的非可逆对称性》。
- 作者：Fabio Apruzzi（University of Bern）、Ibrahima Bah（Johns Hopkins University）、Federico Bonetti、Sakura Schäfer-Nameki（University of Oxford）。单位照源拉丁原文列于首页。
- 出处：arXiv:2208.07373v2 [hep-th]，2023-05-29，**10 页**（底本 PDF 页序 p1–p10，亦为印刷页码）。队列：P2022-0199，§9.1，SY22-09，波次 W1；施工表 2026-12-22 20:00 接班时实际 8 已完成、107 待译，无进行中，最早待译为 SY22-09（不沿用任务书的 4 已完成旧基线）。
- 底本源：`source/main.pdf`（503,021 字节，SHA-256 `48cb2d11…3277`）；arXiv e-print `2208.07373` 下载解包到 `arxiv_src/Non-InvsHolov2.tex`（1,785 行，78,832 字节）与 `Non-InvsHolov2.bbl`（475 行，41 条）。两者 L4，被工程 `.gitignore` 排除，不入库、不发布。
- 体裁：IIB 型超引力/膜理论快报（APS two-column）；无编号节，主文用加粗行内小标题：Introduction、Field Theory、Symmetries from Holography、Symmetry Generators、The far IR for PSU(M)、D-branes as Symmetry Generators、Non-invertible Fusion and Myers Effect、Action on 't Hooft lines and Hanany–Witten、Outlook；再致谢与 Note；三个不编号加附录 A、B、C。无数 theorem/definition 环境。
- 编号与图表：主文 (1)–(17)，附录 A (A1)–(A17)、B (B1)–(B8)、C (C1)–(C8)，共 **50** 个编号式；图 1（源 TikZ，含两个上下示意图与 Hanany–Witten/'t Hooft 线图注，标签 `fig:HW`）；式 (16) 内嵌 11 列膜配置表（D3/D5/F1，4 行含表头）；无独立 table 浮动体。原文 `\footnote` **2** 条（ch06、ch07）；参考文献 **[1]–[41]**（`.bbl` 41 条）；正文 `\cite` 47 次调用、39 个不同键（含脚注引用；41 条中未全被正文引用，但全部保留入库）。

## 二、交付目标与状态

按唯一任务书《自动推进任务书_2026-12-21.md》与仓 playbook 完成 S1 翻译 → S2 校对 → S3 资料卡/论证地图/结构图 → S4 登记/质量门/提交推送。**本 BRIEF 在 Lead 终验后回填；最终状态以本文第五节、`HANDOFF.md`、`work/check_report.md`、`reports/Lead验收记录.md` 为准。**

- S1：16 块全译（ch01–ch16）；README/题名、摘要与关键词在 `源码/frontmatter.tex`；全篇正文含文献前的中文块实测 **7,247 汉字**（`tools_checkchunks.py`，不含题名摘要、数学、参考文献与蓝色译注文本）。缩写首次展开、原文脚注 2 条照译、图 1 原 TikZ 只译 caption、膜表逐格照源。
- S2：`tools_checkchunks.py -v` 16/16 PASS（失败 0）；`tools_matheq.py -v` 行间/显示数学体 **51**（50 个编号式 + δL 所在的 1 条 `\nonumber` 无编号 align）、行内数学 **546**，失败 0；Lead 抽检并目检全 12 页；独立只读审校 `reports/独立审校_review09.md`。
- S3：资料卡 `00-速览.md`、`01-概念.tsv`（**40** 条）、`02-命题.tsv`（**28** 条 P01–P28）、`02-论证地图.md`（**24 节点 N01–N24／32 边 E01–E32**，实线30、虚线2：E26猜想、E32展望）、`03-条款索引.md`（50编号式、注1–11、文献[1]–[41]）、`04-术语文献勘误.md`、`figs/结构图.tex/pdf/png`（TikZ→PDF1页63,068字节→PNG 200dpi 1562×992、215,669字节）；Lead逐项核页/核数/核图，详见 `reports/Lead验收记录.md` §四。
- S4：`RELEASE_REGISTER.csv`、`03_translations_meta/SY22-09/投稿信息.md`、根 `.gitignore` 本工程成品 PDF 例外、仓级 `MANIFEST.json`（如按流程重建）、显式 SSH fetch/merge/push 记录、施工表状态与备注，详见 HANDOFF/Lead验收记录/施工表。

## 三、目录结构

```
SY22-09_全息与膜的非可逆对称性/
├── source/main.pdf                 底本（L4，忽略）
├── arxiv_src/                      Non-InvsHolov2.tex/.bbl/src.tar.gz（L4，忽略）
├── .gitignore                      排除 L4、页图、源块、抽取文本、临时构建、编译中间品
├── 版权与署名.md
├── 成品/SY22-09_全息与膜的非可逆对称性.pdf   （12 页，461,133 字节）
├── 源码/
│   ├── main.tex                    tools_build_main.py 生成：前导 + 宏 + 题名摘要 + 16 块 + refs
│   ├── frontmatter.tex             中文题名/原题/作者单位/关键词/摘要
│   ├── refs.tex                    tools_make_refs.py 自 bbl 生成 41 条数字参考文献
│   └── chunks/ch01–ch16.tex        16 块译文（9 条 \zhnote，2 条原文 \footnote）
├── 工程文件/
│   ├── BRIEF.md HANDOFF.md STYLE_GUIDE.md
│   ├── reports/审校.md 独立审校_review09.md Lead验收记录.md
│   └── work/
│       ├── 通读笔记.md glossary.tsv definitions.tsv 疑点清单.tsv chunks.json
│       ├── contracts/ch01–ch16.md  16 张译前契约（均「已审」，Lead 2026-12-22）
│       ├── handoff/ch01–ch16.md reports/ch01–ch16.md  译手交接与自检
│       ├── tools_{split,make_refs,build_main,finalize,render,checkchunks,matheq}.py
│       ├── preamble_macros.tex     底本自定义宏/TikZ 样式的自包含副本（无正文）
│       ├── pages/ pages_png/ orig_pages/ src_chunks/ fulltext*.txt final_text.txt active_source.txt（L4/派生，忽略）
│       └── check_report.md          全部门/构建/目检/仓库检查记录
└── 资料卡/
    ├── 00-速览.md 01-概念.tsv 02-命题.tsv 02-论证地图.md 03-条款索引.md 04-术语文献勘误.md
    └── figs/结构图.tex → 结构图.pdf → 结构图.png
工程外：03_translations_meta/SY22-09/投稿信息.md；根 .gitignore 例外；RELEASE_REGISTER.csv 一行。
```

## 四、流程与关键技术决定

1. **先通读后落笔**：2026-12-22 20:00 读任务书/playbook/排期；完整读清理后的源（985 个非空有效行）与提取全文；生成 `通读笔记.md`（四节）、`glossary.tsv`（137 条数据，6 列）、`definitions.tsv`（22 条 d01–d22）、`疑点清单.tsv`（28 条，12 列含归因/下一步）与 16 张契约。`translate_kit gate` 通过且通读 mtime 早于最早 chunk 后才派译手。
2. **分块**：按原文章节/段落与公式边界切 16 块（`chunks.json` 的 `src_lines` 为原始 arXiv 行；ch01 含 TikZ 图与全部引言；ch02–ch09 主文各小标题；ch10 Outlook/致谢/Note；ch11–ch14 附录 A a–d；ch15 附录 B；ch16 附录 C）。`tools_split.py` 仅去注释/空行并把旧式 `\be,\ee,\ba,\ea,\beq,\eeq,\nn` 规范成标准环境；原始 `arxiv_src` 不动。系统核查有效源行覆盖，曾发现 ch07 原行 1039 整段猜想漏在初版范围外，已修入 ch07 并重发源块/契约（最终 16 块无遗漏）。
3. **并行翻译与责任**：Lead 冻结术语后，在一条消息中先派 8 名译手，再按空位补派余下 8 名（tr-ch01–tr-ch16，provider deepseek-account / deepseek-flash，reasoning high），每人只写自块 chunk + handoff + report，不做 git、不跑 xelatex、不改共享表/主文件。Lead 逐块读译稿、对照源；重点核语义、公式、引用、条件、语气，并补 9 条蓝色译注、修 ch11 多余 `$T^{1,1}$` 等。
4. **数学与引用保真**：`tools_checkchunks.py` 沿用 SY22-08 并加入 `canon()`；`tools_matheq.py` 二次抽取并计数。正文保持原标签：`fig:HW`、`field_theory_anom, eq:shiftdef, Dressing, eq_fusion, NNdagger, Bianchi, decomp, new_top, Gauss, good_operator, 4dTQFT, eq_D5_action, D7D5, eq:branesyst, top_action, I11, inflow_expansion, f4_def, momenta, kinetic_relations, Gauss_with_momenta, gausslaww, eq:nabAction, eq:conmet, eq:fluxKS, eq:nabDBI` 等；全部 `\eqref/\ref` 闭合。
5. **参考文献**：`.bbl` 原为 REVTeX 作者年可选标签；`tools_make_refs.py` 仅去掉可选标签保留 `\bibitem{key}`，标准 article 下 `\cite` 自动排 [1]–[41]；文献内容逐行照录，不改作者/题名/期刊/arXiv，无人为删条或排序。显示层外层 `\footnotesize\raggedright\linespread{0.98}`，41 条连续排在成品 p6–p7，不在附录前留孤立空白页。
6. **编译/版式**：`tools_build_main.py` 装配 `main.tex`；`tools_finalize.py` 用 MiKTeX xelatex 连跑三遍并统计，拷成品。初稿有 5 处宽公式溢出（附录 A δL、A8、A9、A10，B1，C7 等）；逐个以局部 `\scriptsize`/`\small`/`\footnotesize` 显示层缩排，未改任何数学记号；ch01 figure 加 `[H]` 避免浮到题名之前；ch16 章节数学用 `\texorpdfstring` 消 hyperref 警告；最终硬门全零。
7. **S3**：Lead 负责最终逐项核页、核数、核节点/边与视觉；s3-cards（max）起草概念/命题，s3-map（max）起草论证地图/TikZ并编译 PNG，s3-index（max）起草条款索引/术语勘误；全部视为草稿，Lead 阅读/校验后才入库。
8. **S2 独立审校**：review09（未参与翻译，max）只读检查译文、公式、成品页面；只写 `reports/独立审校_review09.md`；Lead 对每条 issue 处置并留痕。

## 五、实测状态与已知偏差（Lead 终验回填）

- **成品**：**12 页**，**461,133 字节**，SHA-256 `81453a325244529c3aa598cea02f4a453fc05ba31d6ea507a62d33f7bd274ea9`；xelatex 三遍均 exit 0；`errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`。保留两条非阻断警告：preamble 从源带来的 pgf Snakes deprecated、amsmath Foreign command `\over`（源式 (1) 的旧写法）；不改数学。
- **页映射**：成品 p1 题名/摘要/引言与图 1；p2–p5 主文余下、图/表/主文公式；p6 主文末尾、致谢/说明、参考文献 [1]–[4]；p7 参考文献 [5]–[41]；p8 附录 A 起；p9 附录 A c；p10 附录 A d 完；p11 附录 B；p12 附录 C 完。中间版式迭代版 13 页/460,756 字节等均为历史，最终以本行为准。
- **术语/定义/疑点**：137 / 22 / 28（已解 20、存档 8：y14、y15、y16、y20、y25、y26、y27、y28；未解 0）。疑点 y14/y15/y16/y25/y26/y27/y28 涉及原文疑似笔误或记号张力均照源；其中 y14/y15/y16/y25 已在正文就近加 zhnote；y20/y26/y27 在 04/卡片说明，y28 系独立审校 R09-03 后补入 04 的 S⁵ 通量表述疑点（仅记录，不改成品）。旧 y20 等编号不变。
- **译注**：9 条（全部带依据/译者按标记），原文脚注 2 条用 `\footnote`；成品脚注合计 11 条（自动编号，具体见 03-条款索引.md）。
- **原文脚注呈现差异**：底本 REVTeX 把两条 `\footnote` 的注文排成英文文献注 [36]、[38]（列于参考文献）。本译按任务要求把两条原文脚注照译为中文页脚（成品黑字注 6、7，ch06/ch07），同时 `refs.tex` 原样照录 bbl 的 41 条，故 [36]/[38] 的英文注文仍在 p7；即两条注文以中文脚注与英文文献各出现一次，属版式/双向呈现差异，不是新增文献或重复编号。其余9条蓝色为译者注。
- **资料卡/图**：`资料卡/00-速览.md`；概念40、命题28、论证地图24节点/32边（实线30、虚线2），结构图PDF1页63,068字节 SHA-256 `139539ebf3393bd22972d82e813e5346608e7bcd397c0bc9aec7ec3d46d9cb89`、PNG1562×992、215,669字节。独立只读审校**签收：严重0、一般0、可选建议6（均不阻断）**；Lead采纳R09-03记录侧新增y28/04，其他可选留痕不改签名成品；详见 `reports/独立审校_review09.md` 与 `reports/Lead验收记录.md`。
- **登记/提交/推送**：最终 commit、atomgit/origin ls-remote 及施工表备注以 `reports/Lead验收记录.md`、`HANDOFF.md` 与施工表为准；不在 BRIEF 重复编造哈希。

## 六、限制、来源与权利

- 未逐条外核 41 条参考文献的 DOI/期刊卷页/arXiv 记录；致谢与基金编号照源。未独立证明原文物理结论、未符号重算系数/反常；只保证忠实逐字符译与注出可见张力。
- 原文 6 处主要疑似笔误/记号张力（见 04）保持原公式；不擅改。不添加原文没有的推导或结论。
- 不触碰他人 SY02/SY01/SY22 工程、全局术语/语料、其他 worktree；共享树原有 441 项改动全部保留未清理。提交只含本工程、SY22-09 元数据、RELEASE_REGISTER 本行、根 `.gitignore` 本工程例外及（如重建的）MANIFEST。
- 权利与许可见根 `版权与署名.md`；L4 永不入库/发布。
