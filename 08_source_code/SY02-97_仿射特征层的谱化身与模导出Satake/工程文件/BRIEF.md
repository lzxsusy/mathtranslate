# BRIEF — SY02-97 仿射特征层的谱化身与模导出 Satake（合译两篇）

工程号 SY02-97。本文件是施工总账：原文表、施工方式、分块表、完稿对账、已知坑。
（会话交接时先读 HANDOFF.md，再读本文件的「完稿对账」与「已知坑」。）

## 一、原文表

| 序 | 题名 | 作者 | arXiv | 版本 | 原文页 | 卷内页 | 源文件 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | *A spectral incarnation of affine character sheaves*（仿射特征层的谱化身） | David Ben-Zvi, David Nadler, Anatoly Preygel | 1312.7163 | v2（2014-07-25） | 28 | 1–28 | `source/texA/140726.hecke.tex`（3061 行）+ `source/texA/macros.tex`（456 行）+ `source/texA/140726.hecke.bbl` |
| B | *Kostant section, universal centralizer, and a modular derived Satake equivalence*（Kostant 截面、万有中心化子，与模导出 Satake 等价） | Simon Riche | 1411.3112 | v4 | 38 | 29–66 | `source/texB/b.tex`（3263 行） |

- 底本 PDF：`source/a.pdf`（1312.7163v2.pdf，654394 B）、`source/b.pdf`（1411.3112v4.pdf，431291 B）；
  合订本 `source/volume.pdf`（66 页，PyMuPDF `insert_pdf` 拼接，A 占 1–28、B 占 29–66）。
- LaTeX 源取 arXiv e-print（`curl -L -o a.tar.gz https://arxiv.org/e-print/1312.7163`、`.../1411.3112`）：
  A 是 tar 包（含主文件、macros.tex、.bbl、两张图），B 是**单个 gzip 文件**（解出 `kostant-2.tex`）。
  源文与底本 PDF 内容一致（A 的目录止于 §4.4 与 References，源文中 `%%` 注释掉的 §4.5「Double centralizers」
  等小节确实不在 PDF 里，故不译）。
- 两篇同卷、页码连续：A 结束于 p 28（References），B 从 p 29 起。

## 二、施工方式

七步流程（详见 `04_playbook/30_几何Langlands讲座每日翻译计划_2026-11.md`、`04_playbook/17`、`04_playbook/02`）：

1. **交接**：读工程根已有件（`工程文件/work/` 下的通读笔记、术语表、疑点清单）与本 BRIEF/HANDOFF。
2. **底本**：拷 PDF、取 e-print、合成 `source/volume.pdf`、逐页抽文本到 `工程文件/work/pages/`（`pages.json` 记页码/字数）。
3. **通读**：`工程文件/work/通读笔记.md`（两篇各含主旨/论证链/体裁/阅读顺序四节），必须早于任何 `源码/chunks/*.tex` 落笔。
4. **术语**：`glossary.tsv`（英—中—依据）、`definitions.tsv`（定义/接口—译名—来源）；两篇共用一套译名。
5. **分块译**：20 块（见分块表），一块一个子代理，最多 8 个并行；每块先读 `工程文件/work/翻译须知.md` 与 `contracts/{id}.md`。
6. **质检**：`tools_verify.py`（逐块骨架/数学多重集/引用闭合/标点/译注），`translate_kit.py check`，编译三遍看 log。
7. **回填**：`chunks.json` 状态、完稿对账、资料卡五件套、投稿信息。

**关键技术决定：两篇各自独立前导区编译，成品由两个 PDF 合并**（用户允许）。
理由：两篇前导区共 43 个同名宏，**43 个定义体全部不同**，且语义直接冲突——
`\CC` A 篇=ℂ / B 篇=𝒞；`\O` A=𝒪 / B=Ω；`\FF` A=𝔽 / B=𝖥；`\wt` A=wt / B=widetilde；
`\nn` A=𝔫 / B=nonumber；`\res` A=限制 / B=res；`\op`、`\pt`、`\red`、`\im`、`\id`、`\fib`、`\cofib`、
`\Loc`、`\rank` 等亦不同。统一前导区必须给几十个宏改名，等于动数学标记；独立编译零风险。
两篇的定理环境无重名（A 用 macros.tex 的 `\refnewtheoremn`/`\refnewtheorem` 机制，B 用标准 `\newtheorem`），
合并后定理编号各自从 1 起，互不干扰。

- 编译：xelatex 三遍（`PATH` 含 `C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`），
  A = `源码/main.tex`（正文 + `\input{refsA}`），B = `源码/mainB.tex`（正文 + `\input{refsB}`），
  B 的 `\setcounter{page}{` 由 `tools_finalize.py` 按 A 的实际页数 +1 重写；成品由 PyMuPDF 合并。
- 中文化注入（两篇相同，紧跟 `\documentclass` 后）：`\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}`、
  xcolor、`\emergencystretch=6em`、`\tolerance=5000`、`\zhnote{}`、定理名中文显示名、`\uppercasenonmath` 置空、
  `\contentsname/\abstractname/\refname` 中文、`\@setdate` 中文；**这些名字必须在 `\AtBeginDocument{}` 里改**
  （ctex 在 `\begin{document}` 重置，放前导区无效）。
- 工具脚本（工程根）：
  `tools_prepare.py`（切源文 20 块 + 生成 chunks.json + 三类源文修补）、`tools_build_main.py`（生成 main.tex/mainB.tex/refsA.tex/refsB.tex）、
  `tools_verify.py`（单块机器对账）、`tools_finalize.py`（三遍编译 + 统计 + 合并 + sha256）、
  `tools_pagemap2.py`（节标题 → 原书页）、`tools_contracts.py`（生成 20 份块契约）。

## 三、分块表

| 块 | 篇 | 内容 | 源文行 | 行数 | 原书页 | 契约 |
| --- | --- | --- | --- | --- | --- | --- |
| a00 | A | 标题页、作者、摘要 | 70–114 | 45 | 1 | `contracts/a00.md` |
| a01 | A | §1.1 奇点支撑 · §1.2 卷积范畴 · §1.3 基变换与下降（导言） | 115–573 | 459 | 1–6 | `contracts/a01.md` |
| a02 | A | §1.4 到仿射 Hecke 范畴的应用 · §1.5 全局化 · §1.6 一般陈述 | 574–883 | 310 | 7–9 | `contracts/a02.md` |
| a03 | A | §2.1 预备 · §2.2 映射对 | 884–1229 | 346 | 10–12 | `contracts/a03.md` |
| a04 | A | §2.3 带支撑的基变换 | 1230–1556 | 327 | 13–16 | `contracts/a04.md` |
| a05 | A | §2.4 带支撑的下降 · §3.1–3.2 | 1557–1772 | 216 | 17–18 | `contracts/a05.md` |
| a06 | A | §3.3 卷积范畴的迹 | 1773–2057 | 285 | 19–23 | `contracts/a06.md` |
| a07 | A | §3.3.2 迹（续）· §3.4 卷积范畴的中心 | 2058–2425 | 368 | 24–25 | `contracts/a07.md` |
| a08 | A | §4.1 全局仿射 Hecke 范畴 · §4.2 局部系统 · §4.3 中心 | 2426–2569 | 144 | 26 | `contracts/a08.md` |
| a09 | A | §4.4 仿射 Hecke 范畴的迹（源文 123 行后为注释稿，不译） | 2570–2861 | 292 | 27–28 | `contracts/a09.md` |
| b00 | B | 标题页、作者、摘要 | 368–385 | 18 | 29 | `contracts/b00.md` |
| b01 | B | §1 导言 · §2.1 正则元（预备）· §2.2 记号与假设 | 386–593 | 208 | 29–33 | `contracts/b01.md` |
| b02 | B | §2.3 正则元与伴随商 | 594–700 | 107 | 34 | `contracts/b02.md` |
| b03 | B | §3.1 主幂零元与 Kostant 截面 · §3.2 Kostant 定理 | 701–990 | 290 | 35–38 | `contracts/b03.md` |
| b04 | B | §3.3 万有中心化子 · §3.4 Lie 代数 | 991–1345 | 355 | 39–43 | `contracts/b04.md` |
| b05 | B | §3.5 Grothendieck 消解的变体 · §3.6 与正则半单元 locus 的比较 | 1346–1794 | 449 | 44–47 | `contracts/b05.md` |
| b06 | B | §4.1 化归到代数闭域 · §4.2 定义与预备结果 · §4.3 Kostant 截面（整系数 Kostant 定理） | 1795–2097 | 303 | 48–51 | `contracts/b06.md` |
| b07 | B | §4.4 万有中心化子及其 Lie 代数 · §4.5 Grothendieck 消解的变体 | 2098–2336 | 239 | 52–54 | `contracts/b07.md` |
| b08 | B | §5.1 记号 · §5.2 球面反常层（perverse sheaves）的等变上同调 | 2337–2633 | 297 | 55–56 | `contracts/b08.md` |
| b09 | B | §5.3 `\Gr` 的等变上同调 · §5.4 Kostant–Whittaker 化约 · §5.5 `W`-作用 · §5.6 mixed modular 导出 Satake 等价 · §5.7 定理的证明 | 2634–3102 | 469 | 57–66 | `contracts/b09.md` |

（x 篇行号为源文绝对行号，1-based 闭区间；每块源文见 `源码/源文/{id}.tex`，译稿见 `源码/chunks/{id}.tex`。）

## 四、完稿对账

（数字以 `tools_finalize.py` 的 `工程文件/work/build_stats.json` 与 `成品信息.txt` 为准，2026-12-05 定稿。）

- 成品三份：
  `成品/SY02-97A_仿射特征层的谱化身（Ben-Zvi–Nadler–Preygel）.pdf`，**32 页**（1–32），686,362 字节，sha256 前 16 位 **`2f170c0618b420bc`**；
  `成品/SY02-97B_Kostant截面与模导出Satake等价（Riche）.pdf`，**44 页**（1–44），682,064 字节，sha256 前 16 位 **`8fc46226c42d03e4`**；
  `成品/SY02-97_仿射特征层的谱化身与模导出Satake.pdf`（合订本），**76 页**（A 1–32、B 33–76），**1,416,731 字节**，sha256 前 16 位 **`4917d5a37e8ec074`**。
  三份由 `tools_volumes.py` 一次产出（`A` / `B` / `V` 三个动作：单篇各自 `\setcounter{page}{1}`，合订本把 B 的起始页设为 A 页数 + 1）。
- 编译：A `源码/main.tex` **32 页**，B `源码/mainB.tex` **44 页**；
  两篇合计 **0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用**。
- 规模：20 块全部译完，正文共 **32,047 汉字**（不含 `%` 注释行；含注释行 32,367），**57 条** `\zhnote`。
- 定稿轮的两处体例改动（只动标点/工具链，不动内容）：
  ① `\@addpunct` 重定义为「句点换中文句号」，使 amsart 的行内小节标题、`证明` 头、日期等处不再出现
  「汉字 + 半角句点 + 汉字」（`摘要` 头在 `amsart.cls:851` 是写死的半角句点，另用 etoolbox 的 `\patchcmd` 单补一刀）；
  改后全文「汉字+半角句点+汉字」计数为 **0**。
  ② 合并工具由外部 `qpdf` 换成 PyMuPDF 的 `insert_pdf`（qpdf 12 的 `--pages` 不再接受「两个文件、无页码区间」的写法），
  成品字节数因对象流压缩随之下降。
- 台账：术语 51 条（`glossary.tsv`）、定义 25 条（`definitions.tsv`）、疑点 13 条（全部「已解」）、
  概念卡 20 条（`资料卡/01-概念.tsv`）、命题卡 12 条（`资料卡/02-命题.tsv`）。
- 质检：`tools_verify.py` 20 块全过（行数 / 环境 / label-ref-cite 序列 / 数学多重集 / 译注 / 标点 / 英文残留）；
  `04_playbook/tools/translate_kit.py gate .` → ✓ 通过；`check .` → 全部通过。
- 页数变化：A 底本 28 页 → 成品 32 页，B 底本 38 页 → 成品 44 页（中文全角标点与行距造成的正常膨胀）。
  合订本连续编号 **1–76**（A 篇 1–32 印在页脚，B 篇 33–76 印在页眉，各随底本 amsart/fancy 体例），底本卷页则是 A 1–28、B 29–66；
  单篇成品各自从 1 起编号（A 1–32、B 1–44）。换算：单篇 B 页 = 底本卷页 − 28 = 合订本页 − 32。
  译文译注里的「原文 p y」一律指该篇 arXiv 底本 PDF 自身的页（A 1–28、B 1–38），与卷页的关系是 B 篇原文页 = 卷页 − 28。
  引文一律以节号/定理号为准，不要用成品页号直接反查底本页号。
- 交付清单：`成品/`、`源码/`（main.tex、mainB.tex、chunks/、macrosA.tex、refsA.tex、refsB.tex、源文/）、
  `工程文件/work/`（通读笔记、疑点清单、glossary、definitions、chunks.json、contracts/、build_stats.json、pages/）、
  `工程文件/BRIEF.md` 与 `HANDOFF.md`、`资料卡/` 五件套、`版权与署名.md`、
  `03_translations_meta/SY02-97/投稿信息.md`。

## 五、已知坑

1. **color/xcolor 选项冲突**（A 篇）：`macros.tex` 用 `\usepackage[usenames,dvipsnames]{color}`，而 ctex 会先载入 xcolor →
   `! LaTeX Error: Option clash for package color`。解法：在 `\documentclass` 之后、载入 ctex 之前写
   `\PassOptionsToPackage{usenames,dvipsnames}{color}` 与 `\PassOptionsToPackage{usenames,dvipsnames}{xcolor}`。
2. **xy-pic 的 `px` 单位**：A 篇 15 处 `@/^20px/` 在 xelatex 下报 `! Illegal unit of measure (pt inserted)`。
   已统一改为 `20pt`（pdftex 的 px 与 pt 差 <0.4%，只影响弧线弯度，不动数学）。这是全文唯一的非数学改动。
3. **B 篇 `\url` 失效**：B 前导区 `\def\sb{{\mathbf s}}` 破坏 `\url` 的展开，参考文献里 `\url{...stacks.math.columbia.edu}`
   报 `! Undefined control sequence`（`\sb` 在正文中从未使用）。解法：该条改 `\href{...}{\texttt{...}}`，保留超链接。
4. **ctex `scheme=chinese` 会设 `\baselinestretch=1.3`**（`\baselineskip` 15.6pt vs 原文 12pt），页数必然膨胀
   （A 28→35 页、B 38→52 页量级）。这是中文排版的正常后果，保留 1.3；不要为了凑页数去压行距。
5. **`\RGamma` 只能给 A 篇**：B 篇没有定义，共享注入会让 B 报 `Command \RGamma undefined`；注入块必须按篇分开。
6. **A 篇首页有目录**：`pages/p001.txt` 同时含标题、摘要与 Contents，按标题匹配页号会全部命中 p1；
   页号权威来源是本 BRIEF 的分块表（A 用 PDF 目录的页码，B 用正文标题首现页，已核对）。
7. **A 篇 `\end{document}` 之后有死文本**（§Table of Results 等）与正文里 `%%` 注释掉的 §4.5：都不译，
   但注释行必须原样保留，否则 `tools_verify.py` 的骨架一致性会报错。
8. **B 篇是单文件 gzip**：`tar xzf` 会把它当 mtree 解出一堆垃圾（Windows bsdtar 行为），必须用 Python `gzip` 解。
9. **`Missing character: There is no ^^@`（61 条，已消灭）**：真因不是 NUL 字节，而是 A 篇 `macros.tex` 的
   `\DeclareMathOperator{\RGamma}{R\Gamma}` 在 xy 的 matrix 单元格/标签里发出字节 0（逐包二分 + 最小用例定位：
   含 `\RGamma` 的 xymatrix 必触发，6 处 → 6 条）。解法：在 `源码/main.tex` 的中文化注入块里
   `\renewcommand{\RGamma}{\operatorname{R}\Gamma}`（显示不变），随后 0 条。B 篇无需该宏。
10. **Overfull \hbox（已清零）**：a07 的 12 列 `\xymatrix` 把 `@C=1.7pc` 缩为 `@C=1.28pc`（49.3pt → 0）；
    该块证明里一条超长 display 改用 `\begin{aligned}` 折成两行并去掉重复的 `\qedhere`（5.48pt → 0，行数不变）。
    验收 log 中 0 条 Overfull。
11. **`\zhnote` 用 `\footnote` 实现**：定理环境内部使用会变成脚注；统一加在段落外、环境后。
12. **术语一致性**：`glossary.tsv` 是权威。收尾时对全部 chunk 做一次机械归一（如「奇点支撑/奇异支撑」、
    「交换栈/交换叠」），只替换散文词，不碰数学。
13. **PDF 预览工具**：本机 poppler（`pdftoppm`/`pdftotext`）缺 CJK CMap 数据，会把中文整段渲染成空白或报
    `Unknown font tag 'F1'`/`Missing language pack for 'Adobe-GB1'`——那是**工具**的问题，不是 PDF 坏了。
    预览/抽文请用 `mutool draw -r 90 -o out.png file.pdf <页>` 或 `mutool draw -F txt`，中文正常。
14. **合并工具**：成品用 PyMuPDF 的 `insert_pdf`（`tools_finalize.py`）把 `源码/main.pdf` 与 `源码/mainB.pdf` 顺序拼接。
    不要改用 qpdf：本机 qpdf 12.4.2 的 `--pages` 已不接受「两个文件、无页码区间」的写法，
    会把第二个路径当页码区间解析并报 `error at * in numeric range C*:\Users\...`。
15. **两套构建脚本并存**：`tools_finalize.py` 只读 `源码/main.tex`、`源码/mainB.tex`；重跑 `tools_build_main.py`
    会覆盖这两份 main 并重写 macrosA/refsA/refsB/pageoffset。改 chunk 之后只需重跑 finalize。
16. **卷首页未采用**：`源码/frontmatter.tex` 是一版卷首页草稿（系列卷题/arXiv/授权），最终与 SY02-95 体例一致，
    成品不另设封面页，A 篇题名页即第 1 页；该文件保留但不被 main.tex 引用。
