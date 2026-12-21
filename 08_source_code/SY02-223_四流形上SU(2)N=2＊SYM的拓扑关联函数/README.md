# SY02-223 · 四流形上 SU(2) N=2* SYM 的拓扑关联函数（Manschot–Moore）

Jan Manschot、Gregory W. Moore，*Topological correlators of $SU(2)$, $\mathcal N=2^*$ SYM on four-manifolds*，arXiv:2104.06492v1 [hep-th]（2021-04-15，169 页）的中文译注终稿 v1.0（2026-12-21）。工程号 SY02-223；队列题名沿用《四流形上 SU(2) N=2* SYM 的拓扑关联函数》；目录与成品文件名以全角「＊」替代 Windows 非法的 `*`。

## 内容

本文研究光滑紧致四维流形上带质量伴随超多重态的 $\mathcal N=2$、$SU(2)$ 规范理论（$\mathcal N=2^*$）的拓扑扭曲与拓扑关联函数。作者说明自洽的紫外表述必须选择 $\mathrm{Spin}^c$ 结构；利用非阿贝尔（伴随）单极方程及等变 Euler 类给出生成函数的数学定义，并在低能通过 Seiberg–Witten 解的 $u$-平面积分、通量求和、正则化与 Stokes 定理求值。核心结果包括：$b_2^+>1$ 时关联函数度规无关并表为三个 Seiberg–Witten 贡献之和；$b_2^+=1$ 时存在全纯反常、度规依赖、穿墙与 mock 模性；当 $\mathrm{Spin}^c$ 结构由殆复结构典范决定且 $m\to0$ 时重现 $\mathcal N=4$ Vafa–Witten 结果，而取 $m\to\infty$ 适当极限时重现 Donaldson–Witten 理论与 Witten 猜想。§8 把思路推广到一般 class S 理论（明言是研究提议），§9 列开放问题；附录 A–D 复习模形式、推导 $\Delta_{\rm phys}$ 与 $da/du$、回顾殆复四维流形并给出符号表。

## 状态与质量（终稿 v1.0，2026-12-21）

- **全译**：30/30 块完成，覆盖作者源正文 §1–§9、致谢、附录 A–D；参考文献 186 条保持英文原貌（`源码/refs.tex`）。正文去 `%` 注释后的 U+4E00–U+9FFF 汉字 **44,595**（不含题名、摘要、导读与参考文献）。
- **交付二进制**：`成品/SY02-223_四流形上SU(2)N=2＊SYM的拓扑关联函数.pdf`，**147 页、1,297,982 字节、sha256 `5e99484d85d6bb49c8d3f3c1a52fa4460859d1c688b90711a4618f68d2a273e5`**，与 `源码/main.pdf` 逐字节相同。
- **编译门**：自干净 aux 启动，稳定后连续三轮 `xelatex` 均 exit 0：**0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Underfull hbox / 0 Underfull vbox / 0 Missing character / 0 undefined reference or citation**（`工程文件/work/qa/qa_final_layout.md`；日志 `latex_final_pass1..3.log`、`latex_delivered.log`）。初稿 65 条 Overfull hbox、1 条 Overfull vbox、1 条 Underfull hbox 已通过局部字号、表列宽与一处 `\mbox` 清零，未改阈值。冷启动首轮因交叉引用尚未稳定曾出现 2 条临时 vbox 提示，次轮起全零，已如实留档。
- **公式编号**：终稿恢复作者 JHEP3 的**按节编号**（`\numberwithin{equation}{section}`），`main.aux` 实测 `Cttv2=2.56`、`tauvtauUV=2.64`、`CphijC=2.65`、`SW1Final=7.23`、`u2DPSfinal=7.32`、`u3DPSfinal=7.40`，与底本一致。底本 p.9 与 p.139 对开放问题 (1) 的引用编号本身不一致，照源保留并登记为资料卡 04 的 E60，不改公式或作者引文。
- **机械对账**：`工程文件/work/qa/mech_check.py` 30/30 OK（`mech_report.md`）：逐块 `\label`、`\ref/\eqref`、`\cite` 键、`\begin/\end` 环境、控制序列、行内 `$…$` 与行间公式匹配作者源；仅忽略 Lead 加的局部字号/`\mbox` 排版命令，并对作者 `$u-$plane` 连字符误入数学模式的唯一排版小疵作 `$u-$`→`$u$` 书面规范化。公式非全量数值/符号独立验算。
- **工具门**：`translate_kit gate` ✓；`contract --check` ✓（30/30）；`translate_kit check` ✓（30 块，问题 0，译注 0，缺来源 0）；`tools/check_delivery.py` ✓；输出见 `work/check_report.md`、`check_stdout.txt`、`STATUS.md`。
- **独立 QA 收口**：四组子代理逐段对读原文与译文：qa223a 审 ch01–08（S0/G1/A3）、qa223b 审 ch09–16（S0/G3/A7）、qa223c 审 ch17–23（S0/G0/A5）、qa223d 审 ch24–30（S0/G1/A2）。合计 **S=0、G=5、A=17**，全部回改或经 Lead 依库内术语裁决；报告在 `工程文件/work/qa/`，每份末尾有 Lead 回改记录。
- **资料卡复核**：cardsqa 全查 01/02 共 67 条（页码命中 67/67，指出 P23 归一化计数 1 条已修）；cardsqa2 复核 00/03（89/89 标题与页码起止通过，G-01 编号、G-02 致谢页界、G-03 动能措辞及 A 项均已修定稿）。报告 `cards_01_02_audit.md`、`cards_00_03_audit.md`。

## 目录

- `成品/SY02-223_四流形上SU(2)N=2＊SYM的拓扑关联函数.pdf`。
- `源码/main.tex`（amsart + ctex/fandol，沿用作者数学宏与按节公式编号）、`chunks/ch01–ch30.tex`、`refs.tex`（作者内联参考文献原貌）、`front/摘要.tex`、`front/导读.tex`、`figures/fundgamma2F.pdf`（源内唯一外部图件）。
- `工程文件/BRIEF.md`、`STATUS.md`、`HANDOFF.md`；`工程文件/work/`：`术语冻结.md`、`glossary.tsv`（256 条口径）、`definitions.tsv`（24 条）、`疑点清单.tsv`（16 条，未解 0、待核 1 条自拟 bi-modular 已首现括注英文）、`chunks.json`（30 块）、`contracts/` 30 份已审译前契约、`handoff/` 30 份、`通读笔记.md`、`check_report.md`、`check_stdout.txt`、`qa/` 四份语义审校报告、两份资料卡复核报告、机械对账脚本/报告、版面验收与日志、`tools_prepare.py`、`tools_make_contracts.py`。
- `资料卡/` 五件套：`00-速览.md`（88 行，15 条带原文页码的路线图结论）、`01-概念.tsv`（36 条 C01–C36，6 列）、`02-命题.tsv`（31 条 P01–P31，6 列，区分公式结果/预期/猜想/提案）、`03-条款索引.md`（89 条，正文 80+附录 9，起止页）、`04-术语文献勘误.md`（E01–E60；8 条关键文献出处仅据 `refs.tex`/作者源）。
- `版权与署名.md`；仓内元数据 `03_translations_meta/SY02-223/投稿信息.md`。底本 PDF、作者源、`source.tar`、`pages/`、`fulltext.txt`、`pages.json`、`excerpts/` 属 L4，不入库。

## 术语

正文 wall-crossing=**穿墙**；topological twisting=**拓扑扭曲**，topological correlator=**拓扑关联函数**；almost complex structure=**殆复结构**（ACS，依 TERMS T0095 B/frozen）；vector multiplet=**矢量多重态**；hypermultiplet=**超多重态**；prepotential=**预势**；u-plane integral=**u-平面积分**；mock modular form=**mock 模形式**（mock 保留拉丁）；monodromy 的具体变换=**单值变换**、single-valuedness=**单值性**；Euler class / Euler number / Euler characteristic 分作 **Euler 类 / Euler 数 / Euler 示性数**；holomorphic anomaly=**全纯反常**；contact term=**接触项**；M5-膜统一（fivebrane/M-theory fivebrane/5-brane 均归 M5-膜）；compact deformation 裁作**由紧算子给出的形变**（QA223d A-02，不取紧变形/紧致形变）；anti-derivative 全稿统一**原函数**；refined/unrefined=精化/非精化；renormalization=重整化。完整 256 条及异译裁定见 `工程文件/work/glossary.tsv` 与 `资料卡/04`。

## 复现

在 `源码/` 下连续运行 `xelatex main.tex` 至少三遍（MiKTeX；xelatex、ctex/fandol、amsmath/amssymb/amsthm/amscd/mathrsfs、xcolor、latexsym、slashed、graphicx、dsfont、longtable、tikz-cd、enumerate、hyperref）。不运行 BibTeX：作者内联 `thebibliography` 原样保存为 `refs.tex`，由 `main.tex` 的 `\input{refs}` 载入。L4 底本 `work/底本.pdf`、作者源 `work/arxiv_src/2starUplane_v21arXiv.tex`、`work/excerpts/`、`work/pages/`、`work/fulltext.txt` 等仅在本地供施工/核验，按 `.gitignore` 不入库。

## 流程如实记录与已知限制

- Lead 通读为摘要、完整 §1、§9 与致谢、全部标题、各节导言/关键段速读及源结构扫描（`work/通读笔记.md`），不是把 169 页全文逐式塞入主上下文；30 名子译手各自完整读取本块再译，Lead 负责术语冻结、切块、装配、机械对账、QA 回改、资料卡统稿与验收。G0 gate、30 份契约、术语/定义/疑点均在派发首译手前落盘，gate 实测通过。
- 作者源 JHEP3 文档类本机不可用，移植到 amsart+ctex 时仅作机械兼容：52 处正文纯 `\\` 行改 `\par`、删源行3798单式末尾 `\\`，作者数学宏与 token 未改；原始 `source.tar` 保留。恢复按节公式编号是终稿必要修复，见 `qa_final_layout.md`。
- 独立语义 QA 为子代理逐段对读、术语核查与关键公式抽检，机械对账保证源代码片段一致；均非全量逐式数值/符号独立验算，也未联网核对被引文献原文。作者源 60 条疑点/疑似笔误只登记不改公式（资料卡04），其中 p.9 的内部交叉编号不一致 E60 建议向作者确认。
- 部分超宽展示式按超出量缩为 footnotesize（35 处）、scriptsize（2 处）或 tiny（1 处，§7.2 的 (7.13) 一组），已目检终稿 p.98 可读无裁切；若出版机构不喜局部缩小字号，可仅调排版模板，不必改公式。
- 版权归原作者；译文、导读、术语表与资料卡由数译仓库整理，仅供学习研究，原作者或出版方要求即撤下。
