# vol2-front 报告

- 单元：V2-FRONT（第二卷卷首与卷末）
- 范围：原书 p.8–23（前言）、xxix–xxxv（第二卷导言）、3–9（Part I 导言）、189–197（Part II 导言）、427–434（参考文献 / 记号索引 / 索引），对应 PDF p.8–23、26–32、36–42、222–230、460–467
- 文件：`src/vol2/introduction.tex`、`part1-intro.tex`、`part2-intro.tex`、`backmatter.tex`（另 `preface.tex` 为 lead 已译，本单元只编译核对）
- 编译成品：42 页（前言 1–13、第二卷导言 14–18、Part I 导言 19–24、Part II 导言 25–31、参考文献 32–35、记号索引 36–40、索引 41–42）

## 单元与规模

| 单元 | 文件 | 行数 | 汉字 | 原书页 | 编译页 |
| --- | --- | --- | --- | --- | --- |
| V2-FRONT-INTRO | introduction.tex | 215 | 2900 | xxix–xxxv（PDF 26–32） | 14–18 |
| V2-FRONT-PART1 | part1-intro.tex | 315 | 2378 | 3–9（PDF 36–42） | 19–24 |
| V2-FRONT-PART2 | part2-intro.tex | 457 | 2927 | 189–197（PDF 222–230） | 25–31 |
| V2-FRONT-BIB | backmatter.tex | — | — | 427–428（PDF 460–461） | 32–35 |
| V2-FRONT-INDEX | backmatter.tex | — | — | 429–434（PDF 462–467） | 36–42 |
| （preface 核对） | preface.tex | 604 | 8463 | 8–23 | 1–13 |

## 版式

- 三篇导言均为 `\chapter*{第二卷导言}` / `\chapter*{第一部分导言}` / `\chapter*{第二部分导言}` + `\addcontentsline{toc}{chapter}{…}` + `\markboth{…}{…}` + `\setcounter{section}{0}`；首行 `% source: vol2 p.X-Y`。
- 章内小节用自动编号 `\section{…}`（原文小节号 1.、2.… 与之一致），段落号 `\pnum{1.1}…`（沿用 preamble 的 `\pnum`），公式 `\begin{equation}…\tag{1.1}`，交换图用 `tikzcd`。
- Part I 导言 5 节 / Part II 导言 6 节；公式编号 (1.1)–(1.5)、(2.1)（卷首），(1.1)、(3.1)、(4.1)–(4.3)、(5.1)–(5.3)（Part I），(1.1)–(1.3)、(2.1)–(2.3)、(3.1)–(3.3)、(4.1)–(4.2)、(6.1)（Part II）。
- 参考文献 / 记号索引 / 索引三章均 `\chapter*` + `\addcontentsline` + `\markboth`，双栏 `multicols`，条目英文原样 + 原书页码。

## 编译与自检

- `"$PY" tools/check_chapter2.py front --tag front --files preface,introduction,part1-intro,part2-intro,backmatter` 连跑两遍：pass 1 / pass 2 均 **exit=0，错误 0，警告 0，缺字 0，Overfull \hbox 0**。
- 曾出现并已解决：`! Undefined control sequence \IndCohCorr`（加 `\providecommand`）；参考文献 [Bez]/[Lu3] 两处 Overfull（list 内 `\sloppy`）；Part I 导言 (c) 与 §1.4 首段 4pt/10.7pt 轻微 Overfull（改写句序后消失）；页眉残留上一节（补 `\markboth`）。
- preface.tex 仅加 `\setlength{\emergencystretch}{2em}`，未改译文。

## 目检（150 dpi 渲染，与 PDF 原页逐页对照）

- 第二卷导言首页、公式页（14、15）：标题、§1、1.1 段、公式 (1.1)、脚注编号正常。
- Part I 导言首页与 (4.x)/(5.x) 页（19、23）：(a)(b)(c)、公式 (1.1)、(4.1)–(4.3)、(5.1) 无溢出。
- Part II 导言首页与 (3.x) 页（25、28）：(1.1)、`|R_•|→B_X(R_•)`、`red(S×_X Y)→red S`、(3.1)–(3.3) 与 3.4 切空间表述正确。
- 参考文献三页（32–34）：条目英文、缩进、脚注（[BD] 撇号、[TT] 空格）正常。
- 记号索引（36–39）与索引首页（41）：双栏、页码、排序正常；并与原书 p462、p463 渲染页逐条抽查（A⊗−、AddFil、α_F、Annul(F,γ)、B^Lie_X、Bar 系列、Chev/coChev、Corr(indinfSch_laft)、D_Y^l、𝔻_Z^Verdier、f^{†,l}、f^{▲,l}、FormMod_{X/}、free 系列、IndCoh^{!}、IndCoh_Corr 长条目）一致。

## 参考文献（44 条）

- 与 `src/vol1/backmatter.tex` 书目脚本比对：键集合与顺序完全一致（[AG] … [YZ] 共 44 条），差异仅为重音/断词噪声。
- 按 vol2 p461 原图补 [Lu5] 「Quasi-Coherent Sheaves and Tannaka Duality Theorems」、[Lu6] 「Formal moduli problems」两处副标题（vol1 缺，见 errata 第 7 条）。
- [BB] 的 `Jantzen‘s`、[BD] 的 `Hitchin?s` 沿用 vol1 处理（转义 + 译者注脚注），条目英文逐字保留。
- 列表加 `\setlength{\emergencystretch}{3em}` 与 `\sloppy`，消除 [Bez]/[Lu3] 两处 Overfull，不改变可见文本。

## 记号索引（原书 pp.429–432，PDF 462–465）——本轮补齐

- 方法：复用第一卷记号索引的 span 级重建管线（`build/py/gen_nota_vol2.py`，源自 `build/gen_nota.py`）。按 x<315 分左右栏、≥7.5pt 聚行、6pt/5pt 附标挂到父 span、逐行剥页码；CMBX→`\mathbf`、MSBM→`\mathbb`、EUFM→`\mathfrak`。
- 产出 **357 条**（原书文字层按行计数 364，含折行重复，数量吻合），写入 backmatter.tex 的 `\chapter*{记号索引}`。
- 人工处理：两条长条目（`IndCoh_{Corr((PreStk_laft)_{/Y})^{indinfsch & ind-proper}_{indinfsch;all}}` 与 `IndCoh_{Corr(PreStk_laft)^{…}}`）断行后页码被解析成独立条目，已并回（→ 172、149）；符号映射 `†→\dagger`、`▲→\blacktriangle`、`⋆→\star`、`ℵ_0→\aleph_0`、`γ/σ→\gamma/\sigma`；多页码统一为「, 」分隔。
- 已知局限：三层以上嵌套（如 `Crys^{Corr(…)}`）可能有个别上下标层级压平；未逐条人工比对原书（与第一卷同一管线、同一局限）。

## 索引（原书 pp.433–434，PDF 466–467）

- **119 条**英文词条 + 原书页码，双栏；起始「(−n)-connective corepresentable deformation theory, 53」，末条「zero Lie algebroid, 337」。
- 原书问题照抄并记录：重复条目「(−n)-connective pro-cotangent space, 31」两处；拼写「cocommuative bialgebra」。
- 索引中 `$\cX$`、`$X$`、`$Y$`、`$n$`、`$\cP$`、`$\bO$` 等保持数学体；其余英文原样。

## preface 核对

- `preface.tex`（604 行）结构完整：曼德尔施塔姆诗、§1 本书的研究对象是什么？、§2 如何构造 IndCoh、§3 实际做了哪些工作，小节 1.1–1.5、2.1–2.7、3.1–3.4、3.4.1–3.4.8；与 p8–23 原文抽查段落一致，未重译。

## 术语 / 卡 / 缺口

- 术语：新增或确认 21 条，见 `reports/term-proposals-front.md`；冻结表内词一律照用（inf-概形、ind-概形、IndCoh、形式模问题、李代数胚、晶体、de Rham 预叠、幂零同构、pro-余切复形、ind-紧合态射等）。
- nLab 卡：**0 张**（本单元未检索任何 nLab 条目，术语全部依冻结表与原文语境确定）。
- 缺口：登记 **2** 条 —— G-037 `Chevalley functor`、G-038 `inertia group / inertia monad`（`tools/add_gap.py`，状态 todo）。

## errata

- **7 条**，见 `reports/errata-front.tsv`：重复词 3（p224、227、228）、索引拼写 1（p466）、索引重复条目 1（p466）、记号存疑 1（p38 `QCoh(S^-)`）、跨卷书目差异 1（p461 [Lu5]/[Lu6]）。

## partial / 未完成

- 无。记号索引已按 PDF span 重建补齐（原计划若抄不完则标 partial，实际完成）。
- 遗留给 lead 判断：① 索引重复条目是否合并；② p38 `S^-` 是否原书笔误；③ vol1 书目 [Lu5]/[Lu6] 是否同步副标题。
