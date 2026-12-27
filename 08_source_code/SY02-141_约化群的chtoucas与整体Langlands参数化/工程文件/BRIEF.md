# SY02-141 BRIEF — 约化群的 chtoucas 与整体 Langlands 参数化

## 0. 认领

| 项 | 值 |
|---|---|
| 队列 | `_meta/拉夫格文献翻译队列_2026-12.tsv` 第 07 行（计划日 2026-12-20） |
| 工程号 | **SY02-141**（队列预约号，实测无同名工程；非「最大号+1」） |
| 认领时间 | 2026-12-26 12:05 |
| 认领人 | lead（定时执行会话，中午班接棒拉夫格管线）；批次记录 `_meta/并行翻译批次_2026-12-26_拉夫格_SY02-141.md` |
| 选目理由 | 拉夫格队列无「进行中」；待办中唯一有可用底本且未做的条目即本篇（184 页 Annals 主文，全系列核心）。08 SY02-142 仍「待定」缺底本，不取。 |
| 本班状态 | **进行中**：前班只译出无编号引言 p1–p40（ch01–ch08）；§1–§16 与文献表未译。不虚报完成。第二班（2026-12-27）续译进展与最新数字见文末 §7、`STATUS.md` 与 `HANDOFF.md`。 |

## 1. 底本

- 作者：Vincent Lafforgue（CNRS et Institut Fourier, UMR 5582, Université Grenoble Alpes）。
- 题名：*Chtoucas pour les groupes réductifs et paramétrisation de Langlands globale*；arXiv:1209.5352v10（2018-01-10），math.AG / math.RT，法文，184 页。
- 电子源：arXiv e-print 单文件（gzip，解压 699,755 B，latin-1），已转 UTF-8 为 `work/source_fr.tex`（9,819 行，707,768 B）。`work/ep.gz`/`底本.pdf`/`pages/`/`fulltext.txt` 均为 L4，不入库。
- 已核：PDF 184 页（pypdf/pdftotext），PDF 页 = 印刷页（p2 页眉「2 VINCENT LAFFORGUE」）；PDF outline 的节首页：Introduction 1、§1 41、§2 52、§3 62、§4 64、§5 70、§6 73、§7 101、§8 106、§9 127、§10 133、§11 140、§12 148、§13 166、§14 169、§15 173、§16 174、Références 178。
- 权利：arXiv 预印本；译文是演绎作品，底本权利归原作者；L4 禁入。

## 2. 结构与本班分块

全文 184 页 = 无编号引言 p1–40（12 个 `\subsection`）+ §1–§16 p41–177 + 文献表 p178–184（不译）。引言在本班切 8 块（`work/chunks.json`；源行号见 `work/src_chunks/chNN.src.tex` 首行）：

| 块 | 源行 | PDF 页 | 内容 |
|---|---|---|---|
| ch01 | 171–400 | 1–6 | 引言开篇、主定理（`intro-thm-ppal`）、定义开始 |
| ch02 | 401–602 | 6–10 | Hecke 算子 T(f)、几何 Satake 定理、chtoucas/Hecke 叠 |
| ch03 | 603–857 | 11–16 | Satake 函子构造、Hecke 有限上同调引子、coal-frob 命题情形 |
| ch04 | 858–1118 | 16–21 | 上同调层与对应、Eichler–Shimura、Drinfeld 引理 |
| ch05 | 1119–1386 | 21–26 | Hecke 有限部分 H_{I,W}、命题 A–B–C 及证明 |
| ch06 | 1387–1627 | 26–30 | 巡游算子定义/性质、f_{W,x,ξ}、Θ^ν_n 框架 |
| ch07 | 1628–1902 | 30–36 | 命题 intro-Xi-n、σ 的构造、Satake 相容引理 |
| ch08 | 1903–2075 | 36–40 | Satake 相容结论、补充注记、历史、致谢、记号约定 |

块界都落在段落/环境安全边界（脚本核过环境栈、花括号、`$` 奇偶）；源行 2077 的 `\tableofcontents` 已从 ch08 剔除，由 `main.tex` 统一调用。切分仅覆盖引言；后班从 §1（源行 2079，p41）起续切 ch09…。切分方案详见 `work/chunks.json`、`work/page_anchors.tsv`。

## 3. 翻译决定

1. **语言**：法文原始主文直译散文；中文数学语序重写。`chtouca(s)` 保留法文不译（不用 shtuka，除非引英文文献题名）；`fourre-tout` 保留；`cohomologie essentielle` = 本质上同调，`cohomologie négligeable` = 可忽略上同调，`paramétrisation de Langlands globale` = 整体 Langlands 参数化（见 `work/术语冻结.md`）。
2. **人名不音译**（Langlands、Drinfeld、Varshavsky、Arthur、Satake、Hecke、Grothendieck、Lefschetz 等）。
3. **编号**：引言保留 `\section*{引言}`（不加编号），定理/公式仍是底本的 0.x；正文 §1–§16 起按节编号。环境名、`\label`、`\eqref`、`\cite` 全部逐字；定理类环境共享 `[thm]` 计数器（导言区照源文移植）；公式 `\numberwithin{equation}{section}`。
4. **文献表不译**：`源码/refs.tex` 是源行 8869–9817 的 thebibliography 原文。
5. **图**：全书主要 `gather/align/itemize` 与少量 `CD`/`xymatrix`，无 `\includegraphics`，照抄不转。
6. **译注**：`\ysrc{n}` 页锚每页 1 条（`\marginpar`，p. n）；`\zhnote{…[来源：…]}` 仅桥梁/歧义且必须带真实来源；宁缺勿滥。
7. **摘要**：arXiv 元数据摘要为英文，作者 PDF 无独立摘要环境；`main.tex` 的中文摘要据该英文摘要译出并注明，不是底本法文原文（见疑点 Q11）。

## 4. 质量门（关于本班）

- G0：`translate_kit.py gate` 通过（通读笔记 / 疑点 0 未解 / glossary 91 条 / definitions 18 条 / 8 契约已审 / 通读早于落笔）。
- G2：每块 `verify_chunk.py chNN`（xelatex×2，统计 error/Overfull/Underfull/Missing character）；译手交回后 Lead 复跑。
- G3：装配 `源码/main.tex`（八块 + front 摘要/导读 + refs），清 aux 后 xelatex 三遍收敛，如实记录 error/Overfull/Underfull/Missing character/未定义引用；`translate_kit.py check`、`contract --check`、`tools/check_delivery.py` 能跑则跑并留日志。
- G4：Lead 逐块抽核 label/环境/页锚/术语；独立语义 QA（子代理）挑错；资料卡页码回查。阶段稿的所有欠账见 `STATUS.md` / `HANDOFF.md`。
- 不把阶段稿写成「已完成」；不改队列为已完成；不填完成时间/页数/汉字数到完成字段。

## 5. 交付物（阶段）

已有：`源码/main.tex`、`源码/chunks/ch01–ch08.tex`、`源码/front/导读.tex`、`源码/refs.tex`、`成品/SY02-141_约化群的chtoucas与整体Langlands参数化_引言阶段稿.pdf`（阶段稿，文件名标「引言阶段稿」）、`工程文件/work/…`、`工程文件/STATUS.md`、`工程文件/HANDOFF.md`、`README.md`、`版权与署名.md`、`03_translations_meta/SY02-141/投稿信息.md`。
待全译后才做：资料卡五件套、RELEASE_REGISTER 行、队列改「已完成」、双推完工、datasets JSON 卡。本班可先做阶段版 `资料卡/` 草稿（明确标「仅引言」）。

## 6. 已知风险/提醒

1. **篇幅**：184 页，本班 40 页引言已占相当工作量；后班须续译 p41–177。
2. **0.x 编号**：引言保留 `\section*` 时定理/公式仍编 0.x；若后班误加 `\section{引言}` 会整体漂移，禁止。
3. **数学密度**：大段 `align*`/`gather`，`\nonumber` 与 `\label` 必须逐字；独立公式里不要漏 `\\`。
4. **源笔误**：只登记不擅改（`疑点清单.tsv`、各 handoff）。
5. **L4 不入库**：提交时只 add 本工程非 L4 文件 + 元数据，检查 `.gitignore` 是否需为成品 PDF 加本工程例外（待完工/阶段取舍由 Lead 定并如实说明）。

## 7. 第二班续译（2026-12-27，最新权威状态见 `STATUS.md` / `HANDOFF.md`）

- 范围：接前班进行中的第 07 项，续译 **§1–§3，源行 2079–3242，p41–64，ch09–ch16 共 8 块**；前班引言 p1–40（ch01–ch08）不重译。p64 上的 §3 证明与末注属本班；同页 §4 从源行 3243 起留给下一班，下块不重复 `\ysrc{64}`。
- 成果：全稿 ch01–ch16，正文 **22,487 汉字**（引言 14,603 + 本班 7,884）；阶段成品 `成品/SY02-141_约化群的chtoucas与整体Langlands参数化_§1-§3阶段稿.pdf` **61 页**、641,396 B、sha256 `ac13a95bc3cd61e31308d20859ea27b42d8a43c4c75b48760ad7f50062b5dd9f`。仍「进行中」，未改队列为已完成。
- 新块：ch09 源行2079–2236、ch10 2237–2385、ch11 2386–2490、ch12 2491–2610、ch13 2611–2747、ch14 2748–2923、ch15 2924–3137、ch16 3138–3242；每块契约、交接齐，环境/公式/label/页锚经 Lead 与独立 QA 核。页锚 `work/page_anchors.tsv` 补到 p64；`work/{glossary.tsv,术语冻结.md §E,definitions.tsv,疑点清单.tsv}` 已增补；第二班细读稿 `work/第二班通读_§1–§3.md`。
- 质量：gate exit0、contract 16/16 exit0、最终单块 8/8 PASS 各0/0/0/0、全稿 xelatex×3 **61 页，error/Overfull/Underfull/Missing/undefined cite/control/rerun 全0**；undefined ref 63处/38标签全指向未译 §4–§16（已译 block 160 标签全解析）；check exit1 仅22条前向普通ref。未调阈值。独立 QA 4组初判 S=0、G=3（均词形，已全部回改并同步前班旧词形）、A=17（采纳5，留档12）。细节 `work/qa/`。
- 资料卡仍只整理引言 p1–p40（阶段版，不改冒充全本）；RELEASE_REGISTER 不加、不推完工。发布见 `work/qa/git_publish_batch2.txt`。
