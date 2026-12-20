# SY22-04 质量门实测报告（check_report）

> 日期：2026-12-21（Asia/Shanghai）· 工程：`D:\数译发布\gitee_shuyi\08_source_code\SY22-04_五维超共形场论与图`
> Python：`C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`（`PYTHONUTF8=1`、`PYTHONIOENCODING=utf-8`）
> xelatex：MiKTeX `C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`
> 以下均为最终修订版（含 review04 全部意见）重跑的真实输出；非推定。

## 1. `translate_kit.py gate`（在仓库根执行）

命令：

```
python 04_playbook/tools/translate_kit.py gate "08_source_code/SY22-04_五维超共形场论与图"
```

输出（exit 0）：

```
G0 闸门: D:\数译发布\gitee_shuyi\08_source_code\SY22-04_五维超共形场论与图
  ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔
```

说明：通读笔记 `通读笔记.md` 的 mtime 早于最早的 `源码/chunks/*.tex`；疑点清单 26 条中 `未解`=0（25 已解 + 1 存档）；`glossary.tsv` 66 条数据；`definitions.tsv` 28 条数据；8 张契约均无「⟨待填」占位，`状态: 已审`，审阅行非空。

## 2. `translate_kit.py check`

命令：

```
python 04_playbook/tools/translate_kit.py check "08_source_code/SY22-04_五维超共形场论与图"
```

输出（exit 0）：

```
检查文件: 8 个 chunk，15,092 字符
环境数: 原文 0 个定理/定义类标记，译文 0 个
  [提示] 译注密度 4.5 条/千字（>3 提示：读者成本高，只注「真会卡住」处）
路线注: 0 条，缺页码 0 条
译注: 22 条，其中缺来源标记 0 条
术语表条目: 67，未在译文中出现的: 15

全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。
```

- 审查项全过：黑名单来源 0；译注来源标记缺 0；悬空 `\ref/\eqref/\pageref` 0；中文之间半角标点 0；残留 TODO/待补/待核 0；`\routenote` 0 条（本稿不用路线注）；路线偏离（定理环境比值）不适用（物理论文 0/0）。
- 「译注密度 4.5 条/千字」是提示不是失败：本稿正文只有 2,991 个 CJK 字符而译注 22 条；每条对应公式/记号/图拓扑等真实易错点，独立审校逐条读过 22 条（仅 S1 一处错，已改）。
- 「术语表条目 67，未出现 15」：67 为非空行数（含表头；数据 66 条）。未逐字出现的 15 个词条均为变体/全称登记：`5d superconformal field theory (5d SCFT)`、`Combined Fiber Diagram (CFD)`、`descendant CFD / descendant SCFT`、`marginal theory / marginal CFD / top CFD`、`marked vertex / unmarked vertex`、`ultraviolet (UV) / infrared (IR)`、`strongly coupled / weakly coupled`、`massive little group`、`wrapped M2-brane`、`Calabi–Yau threefold`、`resolution of the singularity`、`Chern–Simons level`、`isolated SCFT`、`weight of a representation`、`non-abelian subalgebra / abelian subalgebra`。正文使用了它们的中文/简称（如 CFD、组合纤维图、味对称性、超多重态等）；不阻断，不删。

## 3. 逐块自查 `tools_checkchunks.py -v`

命令：`python 工程文件/work/tools_checkchunks.py -v`

输出（exit 0）：

```
PASS ch01  (996 汉字, 3 译注)
PASS ch02  (554 汉字, 3 译注)
  [提示] 译注密度 5.4 条/千字（偏高）
PASS ch03  (199 汉字, 3 译注)
PASS ch04  (254 汉字, 2 译注)
PASS ch05  (377 汉字, 3 译注)
  [提示] 译注密度 8.0 条/千字（偏高）
PASS ch06  (248 汉字, 2 译注)
PASS ch07  (267 汉字, 3 译注)
PASS ch08  (96 汉字, 3 译注)

合计：汉字 2991，译注 22，失败项 0
```

| 块 | 底本页 | 汉字 | 译注 | label/ref/cite | 行内数学 | equation/align 体 | 环境计数 | 标点/残留 | 译注来源 |
| --- | --- | ---: | ---: | --- | --- | --- | --- | --- | --- |
| ch01 | p1–p2 | 996 | 3 | 一致 | 一致 | — | 一致 | 0 | 3/3 |
| ch02 | p2 | 554 | 3 | 一致 | 一致 | 一致 | 一致 | 0 | 3/3 |
| ch03 | p2–p3 | 199 | 3 | 一致 | 一致 | 一致 | 一致 | 0 | 3/3 |
| ch04 | p2–p4 | 254 | 2 | 一致 | 一致 | 一致 | 一致 | 0 | 2/2 |
| ch05 | p3–p4 | 377 | 3 | 一致 | 一致 | 一致 | 一致 | 0 | 3/3 |
| ch06 | p5 | 248 | 2 | 一致 | 一致 | 一致 | 一致 | 0 | 2/2 |
| ch07 | p5 | 267 | 3 | 一致 | 一致 | 一致 | 一致 | 0 | 3/3 |
| ch08 | p5–p6 | 96 | 3 | 一致 | 一致 | — | 一致 | 0 | 3/3 |

说明：本工程适配版 `tools_checkchunks.py`（自 SY22-01 样板适配）：块列表读 `chunks.json`；`\text/\mbox/\hbox` 花括号内的人话从数学比对中屏蔽（本稿仅式 (6) 表头的 `\hbox{SCFT Flavor Symmetry $G_F$}`→`\hbox{SCFT 味对称性 $G_F$}`）；`\cite/\ref` 参数折叠空白/逗号空格后比多重集（源 \cite 跨行空白与译文不同不影响键一致）。

## 4. 全公式审计 `tools_matheq.py -v`

命令：`python 工程文件/work/tools_matheq.py -v`

输出（exit 0）：

```
PASS ch01  display=0 inline=9
PASS ch02  display=1 inline=28
PASS ch03  display=2 inline=9
PASS ch04  display=2 inline=16
PASS ch05  display=4 inline=21
PASS ch06  display=3 inline=6
PASS ch07  display=4 inline=24
PASS ch08  display=0 inline=0

合计：行间/宏公式体 16 条，行内数学 113 条；失败 0
```

- `display` 含 `\be...\ee` 自定义宏（式 (2)(3)(4)(5)(6)(8)(10)(16)）与 `equation`/`align`（式 (1)(7)(9)(11)(12)(13)(14)(15)）；合计 16 条，即全部编号公式 (1)–(16)。
- 归一化仅折叠空白并屏蔽 `\text/\mbox/\hbox` 内人话；不改变任何 LaTeX 控制序列/符号。
- 独立审校 review04 用其自身脚本口径（行内数学各 129 段、行间环境 16 个、`\cite` 44 key、label 12、ref 4、eqref 2、includegraphics 6）同样判定一致；两套脚本的行内切分口径不同（129 vs 113），结论一致。

## 5. xelatex 三遍与编译日志统计 `tools_finalize.py`

命令：`python 工程文件/work/tools_finalize.py`

输出（exit 0）：

```
pass 1 exit 0
pass 2 exit 0
pass 3 exit 0
errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0
pdf: D:\数译发布\gitee_shuyi\08_source_code\SY22-04_五维超共形场论与图\成品\SY22-04_五维超共形场论与图.pdf
bytes: 394493
pages: 10
sha256_16: 14dd26d7c4c6452c
sha256: 14dd26d7c4c6452c8e963b2558085b8a20ae7e08fd4f9f74cb5a927efe6ca454
```

- 日志（`源码/main.log`）唯一 Warning 类记录：`Package amsmath Warning: Foreign command \over;`（源文式 (6) 用 `m\over 2` 的旧写法，amsmath 建议 `\frac`；继承底本写法，不改数学，不阻断）。无 `LaTeX Warning`、无 `Float too large`、无 Overfull/Underfull、无 Missing character、无 undefined reference/citation。
- 编译过程修掉的问题（留档）：
  1. 初编译因 `tools_make_refs.py` 注释中的 `%` 未转义未生成 refs.tex → 已修为 `%%`，生成 28 条；
  2. θ（U+03B8）在 Latin Modern 文本字体缺字形 4 处 → 前导区加 `\newunicodechar{θ}{\ensuremath{\theta}}` 映射，missing_char=0；
  3. `\maketitle` 作者/单位行超宽 5.16 pt → 作者分两行、单位地址各分两行，overfull=0；
  4. 参考文献一条 Underfull（badness 1117）→ `thebibliography` 后加 `\raggedright`，underfull=0；
  5. 参考文献显示 `noop`（`\makeatother` 提前使 `\href@noop` 被按 `\href` + 文本解析）→ `\makeatletter` 贯穿 bibliography 并 `\renewcommand{\href@noop}[2]{#2}`，`noop` 0；
  6. 图 2 `Float too large for page by 1.93694pt` → 高度 `.919\textheight`→`.90\textheight`，警告消失；
  7. 参考文献年份消歧后缀 `2019a/b/c`、`2018a/b` 与句点前空格 → `\natexlab` 置空、`\unskip` 收尾（review04 B1），成品文本复核 0 残留。
- 最终页数与编号：10 页；16 个编号公式；图 1–2；参考文献 [1]–[28]；`main.aux` 的 label 页：eq:graph_transition_rules p2、eq:CFDD2k p3、fig:Rank1Tree p4、eq:gtdescr p5、eq:SUFS p5、fig:DkDkAll p6、eq:CFDE6 p7、eq:E6E6Q p7；节标题 I p1、II p2、III p3、IV p3、V p7、VI p8。

## 6. 目检（渲染页）

- 工具：`工程文件/work/tools_render.py`（PyMuPDF，120 dpi，输出 `工程文件/work/pages_png/p01–p10.png`，已 gitignore，交付前删除）。
- 实际看过的页：**全部 p1–p10**。重点：
  - p1：中文题名、五位作者与两单位（上标 1/2 正确）、摘要、关键词、原题/arXiv、§I；无溢出、无缺字。
  - p2–p3：§II 定义与式 (1)；§III 的式 (2)(3) 矢量图；§IV 开头式 (4)。
  - p4：图 1（放大居中，10 个秩一理论的树与 `GF=E8` 等标签清晰；图内英文保留）。
  - p5：式 (5)(6) 与脚注 12–15（修订后的 P1/G1 两处译注）；式 (6) 三支表对齐正常。
  - p6：图 2（底本横向整页矢量图，方向与原 PDF p4 一致；数百标签保留；无截断，图注中文）。
  - p7：式 (7)(8)(9)(10)(11) 与脚注 16–17（修订后的 S1 译注：$SU(3)_0$–$SU(2)$–$[2]$ 单链）；式 (11) 分支排版正确。
  - p8：式 (12) 12 行表、式 (13)(14)(15)。
  - p9：式 (16)、致谢（基金号/人名）、参考文献 [1]–[7] 起（[4] 不再有 "noop"）。
  - p10：参考文献 [8]–[28] 结束（无年份字母后缀、句点紧贴 `[hep-th].`/`appear.`）。
- 结构图 PNG（`资料卡/figs/结构图.png`，3421×2403）目检：标题/副标题/18 节点/24 边/图例齐全，无重叠遮挡、无裁切；节点右下角页码可见。

## 7. `tools/check_delivery.py`

命令（在仓库根）：

```
python tools/check_delivery.py "08_source_code/SY22-04_五维超共形场论与图"
```

最终输出（exit 0）：

```
== 08_source_code\SY22-04_五维超共形场论与图
  [ok] 交付完整
```

（此前仅缺 BRIEF/HANDOFF/版权/资料卡 00、04/投稿信息，均已补齐后通过；`check_delivery` 要求的 00–04 五件、01 概念 ≥10 条（29）、02 命题 ≥8 条（18）、成品 >100KB（394,493 B）、meta 投稿信息均满足。）

## 8. 资料卡/条款自查（Lead 自做）

- `01-概念.tsv`：29 数据行，5 列（术语/英文/首次出现节/底本页码/一句话定义），列数一致；每条带底本页。
- `02-命题.tsv`：18 数据行（P01–P18），5 列（编号/位置/底本页码/陈述一句/用途），列数一致；每条带底本页。
- `03-条款索引.md`：节级索引 8 行（题名摘要、§I–§VI、致谢、参考文献）+ 编号公式表 16 行（(1)–(16)）+ 图表 7 行 + 脚注/引用说明；底本页与成品页均列出。
- `02-论证地图.md`：节点 N01–N18、边 E01–E24；结构图 `结构图.tex` 的 `\node` 标签 N01–N18 与 `% Exx` 24 条逐条对应（可脚本比对：`结构图.tex` 中含 (N01)…(N18) 与 `% E01`…`% E24`）。
- `资料卡/04-术语文献勘误.md`：术语差异表、原文笔误/语法问题表、非笔误易误读处、参考文献外核与显示层、图件处理记录、独立审校修订表、局限。
- `00-速览.md`：表（工程号/原文/作者/底本/中文题名/体裁/主题/成品/资产）、一句话结论、五件套构造、已证/引用/预言、关键计数、读法、与数译文献关系、质量状态。
- `tools/card_spec_check.py` 面向 `datasets/*.json` 资料卡，不适用于本工程 md/tsv 形态；未运行（不适用），自做列数/页码校验如上。`check_delivery.py` 的卡要求已通过。

## 9. 独立审校复核（摘要）

- review04 报告：`D:\数译发布\_p2022_work\review\review04_report.md`；本工程留档 `工程文件/reports/审校.md`。
- 快照 01:24:57：核心 8 块严重 1（ch06 式 (11) 译注竖直链）、一般 1（ch05 式 (6) 列布局）、建议 1（ch04 式 (5) 下标类型）；外围建议 1（refs 年号后缀/句点空格）；疑似 0。
- Lead 已全部修订并复跑本报告第 1–7 节；**严重项清零、一般项清零**。修订后目检 p5/p7 确认新译注正确；参考文献文本抽取确认后缀/空格 0 残留。

---

**结论：S1/S2/S3 全部完成；硬门全部通过（0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Underfull / 0 Missing character / 0 未定义引用）；gate ✓、check ✓、check_delivery ✓；独立审校严重 0、一般 0。**
