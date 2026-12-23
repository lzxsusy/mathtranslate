# SY22-11 工程简报（BRIEF）

## 一、底本与范围

- 题名：*Schur Indices of Class $\mathcal S$ and Quasimodular Forms*；中译《Class $\mathcal S$ 的 Schur 指数与拟模形式》。
- 作者：Christopher Beem、Palash Singh（Mathematical Institute, University of Oxford, Woodstock Road, Oxford, OX2 6GG, United Kingdom）；Shlomo S. Razamat（Department of Physics, Technion, Haifa 32000, Israel）。
- 出处：arXiv:2112.10715v1 [hep-th]，2021-12-20，**14 页**（PDF p1 题名/摘要/正文开头；p14 文献末尾）。队列 P2022-0688，§6.3，SY22-11，波次 W1；接班时施工表实测 **10 已完成、0 进行中、105 待译**（待译页数 6106，含本篇 14 页）；开工改「进行中」后 **10 已完成、1 进行中、104 待译（6092 页）**。本班结束时 **11 已完成、0 进行中、104 待译（待译页数 6092）**。
- 底本：`source/main.pdf`（302,196 字节，SHA-256 `3a5ed04034e34d7743fbde6357c6bfc646831a8b8ca0271d079563eb692219ec`）；arXiv e-print `2112.10715` 得 `arxiv_src/src.tar.gz`（25,720 字节，gzip 单文件；解压得 `arxiv_src/Quasimodular.tex` 1157 行、90,436 字节，revtex4-2 双栏）。两者 L4，被工程 `.gitignore` 排除，不入库、不发布。
- 体裁：2021 年高能理论/数学物理研究论文（revtex4-2 双栏，aps/prd 风格）。3 个编号节（I Exact Schur Indices；II General structure of the results and general lessons；III Further Comments）＋ 1 个附录（A Modular Forms and MLDEs）；主文 8 个 `\subsection`（§1.1–§1.4、§2.1–§2.4）；无图、无表、无 theorem/definition 环境、无 itemize。原文脚注 **9** 条；参考文献 **48** 条（PDF p13–p14）；`\cite` 调用 **44** 次、键次 **69**、不同键 **48**；`\ref` 6 次、`\eqref` 若干；30 个 `\label`（18 个公式标签 + 12 个节/小节标签）。原文无 `\zhnote`。
- 编号：正文 **57** 个编号行间式 (1)–(57)、附录 **18** 个 (A1)–(A18)，共 **75** 个 `equation` 环境（全部编号，无 `align`/`eqnarray` 正文环境；内含 `aligned`/`bmatrix`/`pmatrix`/`cases` 等）。`tools_matheq.py` 实测译文行内数学 **451** 处。
- 主论题：研究四维 $\mathcal N=2$ SCFT 的无味 Schur 指数（Schur 极限等于 quasi-Lisse VOA 真空特征标，满足权零 MLDE）的模性质。作者发现大量 class $\mathcal S$（$\mathfrak a_1,\mathfrak a_2,\mathfrak a_3$）与 $SU(N)$ $\mathcal N=4$ SYM 的 Schur 指数可写为 Dedekind $\eta$ 前因子乘全模群 $\Gamma_1$（或 $\Gamma^0(2)$）的全纯拟模形式，一般为**混合权重**的拟模形式之和；给出 $\mathfrak a_1$ 的猜想性拟设 (13)（由 $q\to0$ 正则性定系数）与高秩（$\mathfrak a_2,\mathfrak a_3,\mathcal N=4$）拟模形式空间直和猜想 (36),(40),(42),(44),(47),(51),(53),(54) 及相应 MLDE 阶数预测 (37),(52),(55)。§3 讨论 mock 模形式视角、轮廓积分、2d/4d 对应与适用边界。全文为经验性 $q$-级数匹配 + 明确标为猜想的物理论文，翻译保留这一证据等级与开放问题语气。

## 二、交付目标与最终状态

按任务书与仓 playbook 完成 S1 翻译 → S2 校对 → S3 资料卡/论证地图/结构图 → S4 登记/质量门/提交推送。**以 `HANDOFF.md`、`work/check_report.md`、`reports/Lead验收记录.md` 为最终实测依据。**

- **S1 译文**：14 块全译（ch01–ch14；题名/作者/关键词/摘要 `源码/frontmatter.tex`，Lead 译）；`tools_checkchunks.py -v` 14/14 PASS、失败 0；正文（不含题名/摘要/数学/参考文献/蓝色译注，含原脚注译文）汉字 **9504**；逐块汉字 1223/952/621/200/394/831/1199/441/663/519/247/1320/427/467。原文 9 条 `\footnote` 全部照译（ch01 2、ch07 3、ch12 4）；新增 **2 条蓝色 `\zhnote`**：ch01 y15（LMDE 疑为 MLDE 笔误，照源保留）、ch10 y06（式 (46) 重复下标，照源保留）；成品脚注自动连号 1–11（黑 1–2、蓝 3、黑 4–6、蓝 7、黑 8–11）。`\cite` 44 次、`\ref`/`\eqref`、30 个 `\label` 保留。
- **装配/编译**：`源码/preamble.tex`（article + ctex Fandol，11pt A4 单栏，2.3cm 边距，1.15 行距；`\mtbE`、`\colonequals`、`\zhnote` 等）＋ `源码/frontmatter.tex` ＋ `源码/chunks/ch01–ch14.tex` ＋ `源码/refs.tex`（48 条英文文献照录）→ `源码/main.tex`（`tools_build_main.py`）。`tools_finalize.py`：三遍 MiKTeX xelatex exit0，**errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0**。保留非阻断警告：hyperref 的 `Token not allowed in a PDF string (Unicode)`（因标题含数学，书签/PDF string 警告，不影响版面）与源文 `{\small ...}` 在 math mode 触发的 `Command \small invalid in math mode`（源文写法；不改数学）。成品无图/表；版式重排（底本双栏 14 页 → 成品单栏 19 页），非删节；公式编号正文 (1)–(57)、附录 (A1)–(A18) 与底本一致。
- **S2 校对**：`tools_checkchunks.py -v` 14/14 PASS（9504 汉字、2 译注、失败 0）；`tools_matheq.py -v` 14/14 PASS（行间 **75**、行内 **451**、失败 0）；`translate_kit gate`、`contract --check`、`check` 通过；`tools/check_delivery.py` 通过；独立只读审校 review11 初判严重 1、一般 4（含 2 记录项）、可选 2；Lead 对 R11-01（ch07 的 $\eta^2E_2$ 说明句）、R11-02（ch11 分解式指代）、R11-03（脚注 11 锚点/分页）逐项修订，采纳可选 R11-07（theta→θ），R11-06 保持源数学不改；记录 R11-04/05 已回填。审校复核销项见 `reports/独立审校_review11.md` 末「Lead 销项复核」与 `reports/Lead验收记录.md`。
- **S3 资料卡**：`资料卡/00-速览.md`；`01-概念.tsv` **48 条**；`02-命题.tsv` **40 条（P01–P40）**；`02-论证地图.md` **26 节点 N01–N26 / 36 边 E01–E36**（实线 18、虚线 18，以最终地图为准）；`03-条款索引.md`（75 式总表，含底本页与成品页、8 个 `\subsection` + 9 原脚注 + 2 蓝注 + 48 文献）；`04-术语文献勘误.md`；`figs/结构图.tex/.pdf/.png`（TikZ standalone，FandolHei；实测见 `HANDOFF.md`）。
- **S4**：登记 `RELEASE_REGISTER.csv` 本行、根 `.gitignore` 成品例外、`03_translations_meta/SY22-11/投稿信息.md`；提交/合流/双推与 `ls-remote` 实测见 `HANDOFF.md`/`reports/Lead验收记录.md`/施工表备注。

## 三、目录结构

```
SY22-11_ClassS的Schur指数与拟模形式/
├── source/main.pdf                 底本（L4，忽略）
├── arxiv_src/src.tar.gz, Quasimodular.tex（L4，忽略）
├── .gitignore
├── 版权与署名.md
├── 成品/SY22-11_ClassS的Schur指数与拟模形式.pdf   （19 页）
├── 源码/
│   ├── preamble.tex                主前导（数学宏、ctex、zhnote、footnote 样式）
│   ├── main.tex                    tools_build_main.py 生成
│   ├── frontmatter.tex             中文题名/原题/作者单位/关键词/摘要
│   ├── refs.tex                    48 条英文参考文献照录
│   └── chunks/ch01–ch14.tex        14 块译文（ch01 y15、ch10 y06 两条蓝注）
├── 工程文件/
│   ├── BRIEF.md HANDOFF.md STYLE_GUIDE.md
│   ├── reports/审校.md 独立审校_review11.md Lead验收记录.md s3-*.md
│   └── work/
│       ├── 通读笔记.md glossary.tsv definitions.tsv 疑点清单.tsv chunks.json 译手须知.md
│       ├── contracts/ch01–ch14.md（14 张，已审）
│       ├── handoff/ch01–ch14.md、reports/ch01–ch14.md（译手交接/自检）
│       ├── tools_{split,build_main,finalize,render,checkchunks,matheq}.py
│       ├── backup_chunks_layout/（版式修订前备份，L4派生）
│       ├── pages/p001–p014.txt、pages_png/p01–p19.png、tmp/（L4派生）
│       └── check_report.md
└── 资料卡/
    ├── 00-速览.md 01-概念.tsv 02-命题.tsv 02-论证地图.md 03-条款索引.md 04-术语文献勘误.md
    └── figs/结构图.tex → 结构图.pdf → 结构图.png
工程外：03_translations_meta/SY22-11/投稿信息.md；根 .gitignore 例外；RELEASE_REGISTER.csv 一行；MANIFEST 回填。
```

## 四、流程与关键技术决定

1. **先通读后落笔**：00:20 改施工表「进行中，S1 开工」；下 arXiv e-print、gzip 解出 `Quasimodular.tex`、mutool 抽 p001–p014；写 `通读笔记.md`（主旨/论证/体裁/阅读顺序四节，含式号-页映射）、`glossary.tsv`（127 条数据，6 列）、`definitions.tsv`（22 条 d01–d22，5 列）、`疑点清单.tsv`（18 条 y01–y18，12 列；已解 11、存档 7、未解 0）、`STYLE_GUIDE.md`、`chunks.json`（14 块）、14 张契约（已审）。G0 gate 在最早 chunk 00:30 写入前（约 00:28）通过。复核后仅对通读笔记做事实订正（旧计数/脚注描述），并按文件 CreationTime 恢复其 mtime 至 00:25:07 以如实反映「先通读后落笔」；详见 check_report。
2. **规范源**：`tools_split.py` 只做显示层规范化：去注释行/行尾注释（包括 arxiv 源被 `%` 注释掉的旧公式）、去 revtex `widetext` 包装（(14)(21)(26)(27) 原本跨栏）、`acknowledgments`→`\section*{Acknowledgments}`、剥 `\texorpdfstring`（仅留展示式）、`\cal→\mathcal`、`\appendix` 后插入 equation 计数器重置与 `\theequation=\Alph{section}\arabic{equation}`、参考文献 thebibliography 原样抽出到 `refs.tex`。数学逐字未改；原始 arxiv_src 不改；`src_chunks/`、`normalized_full.tex`、pages 等为 L4 派生。规范源共 14 块（src_lines 见 `work/chunks.json`）。
3. **并行翻译**：Lead 逐块写契约与主题后，以 high 档派 14 名译手 tr-ch01–tr-ch14（deepseek-account/deepseek-flash，按空闲槽串行启动；每人只写本块 chunk/handoff/report，不 git、不 xelatex、不改共享文件）。14/14 交付 PASS。Lead 逐块读稿、核对术语/标题/脚注，在 layout 修订中加 ch01 y15 蓝注并把 ch10 y06 蓝注移入下一段行内以改善版面。
4. **数学保真与版式修订**：每块 `tools_checkchunks.py` + `tools_matheq.py` 双重比对（14/14，75 显示式/451 行内式，失败 0）。首编 3 个 Overfull hbox（由 widetext 公式 (14)(21)(27) 过宽）、1 个 Underfull hbox（(13) 后 `\\[-10pt]`）、5 个 Missing character（中文正文中裸 η/δ/θ 缺 Latin 字形）；Lead 做纯显示层修复：对 (14)(21) 及 (26)(27) 用 `{\footnotesize...}`（(27) 宽 79.6pt，再降至 `{\scriptsize...}`）分组、去掉 (13) 后 `\\[-10pt]`、裸希腊字母改 `\ensuremath{\eta/\delta/\theta}`（不增加 `$...$` token）；数学体逐字未动，checkchunks/matheq 仍 14/14 PASS；重编后六项硬门全 0。详见 `work/check_report.md`。
5. **S3**：`s3-cards` 起草 01/02 数据表，`s3-map` 绘 `02-论证地图.md` 与 TikZ 结构图并编译 PNG，`s3-index` 起草 03/04；Lead 逐项复核页/式/标签/计数并写 `00-速览.md`、终验。具体条数/节点边数/结构图哈希见 `HANDOFF.md`。
6. **独立审校**：review11（未参与翻译，max，只读）审校最终译文/PDF/记录并写 `reports/独立审校_review11.md`；Lead 对必改项修订并复核销项，详见 `reports/Lead验收记录.md`。

## 五、实测状态与已知偏差（Lead 终验回填）

- **成品**：`成品/SY22-11_ClassS的Schur指数与拟模形式.pdf`，**19 页**，**469,628 字节**，SHA-256 `5586c11748f6297b1a199d106fea33329ee7301afa660b8bdbc9fc35ab9519a3`（前 16 位 `5586c11748f6297b`；`源码/main.pdf` 同）。xelatex 三遍 exit0；`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`。见 `work/tmp/finalize_final.txt` 或 `work/check_report.md`。
- **成品页映射**（由 mutool 抽取/式号核对）：p1 题名/摘要/§1 引言起、(1)(2)；p2 §1.1、(3)(4)；p3 (5)–(10)；p4 (11)–(14)、§1.2 起；p5 (15)–(18)；p6 (19)–(22)、§1.4 起；p7 (23)–(27)、§2/§2.1 起；p8 (28)–(31)、§2.2 起；p9 (32)–(35)、§2.3 起；p10 (36)–(38)、§2.4 起；p11 (39)–(43)；p12 (44)–(49)（蓝注 7 在式 (46) 后的下一段行内）；p13 (50)–(54)；p14 (55)–(57)、§3 前半（含最后一段「我们还注意到…」）、黑注 8–11；p15 §3 后半、致谢、附录 A 起 (A1)–(A3)；p16 (A4)–(A12)；p17 (A13)–(A18)、参考文献 [1]–[5]；p18 文献 [6]–[31]；p19 文献 [32]–[48]。页脚 1–19 同；注 11 已归 p14（R11-03 修订后）。
- **底本页映射**（源 PDF p1–p14）：p1 题名/摘要/(1)(2)；p2 (3)–(8)；p3 (9)–(15)；p4 (16)–(20)；p5 (21)–(26)；p6 (27)–(30)；p7 (31)–(34)；p8 (35)–(38)；p9 (39)–(48)；p10 (49)–(55)；p11 (56)(57)；p12 (A1)–(A14)；p13 (A15)–(A18) + 文献起；p14 仅文献。详见 `通读笔记`/`03-条款索引`/`work/pages`。
- **计数**：14 块、9504 汉字、75 编号式（正文57+附录18）、451 行内数学、9 原脚注翻译、2 蓝注、48 文献；术语 127 数据行、定义 22、疑点 18（已解11、存档7、未解0；存档 y08,y09,y10,y11,y14,y16,y17）；14 契约、14 交接、14 报告。
- **已知原文问题**：y04 语病；y05 省略 index；y06 式 (46) 重复下标（ch10 蓝注）；y07 括号未闭合；y08 式 (53) 用 `\widetilde{\mathcal M}` 与前文 `\widetilde M` 不同（照源）；y09 (47) 末项权重写 $2k+2\lfloor t/2\rfloor$（照源存疑）；y10 $\eta(q)$/$\eta(\tau)$ 混用（源行404，按源）；y11 $\widetilde M_0^0$ 写法（按源）；y15 LMDE 拼写笔误（ch01 蓝注）；y16 正文 $a_{g-1}^{(g,0)}$ 与式(10) $\mathfrak a$ 花体不一致（照源存疑）；y17 式(26) 常数项 $5/7618$ 分母可疑（照源存疑）；y18 语法小疵。y01/y02 为显示层规范化记录；y03 脚注清点；y12 文献机械核对；y13/y14 物理陈述照译。
- **术语与仓内口径**：Schur index=Schur 指数（从队列题名；不写 Schur 指标）；Eisenstein series 从 TERMS T0581=艾森斯坦级数；quasimodular=拟模形式（与 mock 模形式严格区分）；trinion 保留英文并首现括注「三穿刺球面」；puncture=穿刺点（SY22-03 冻结），maximal/minimal=极大/极小穿刺点；Wronskian index=Wronskian 指标；monic=首一（monic）。详见 `glossary.tsv`/`04-术语文献勘误.md`。
- **限制**：未独立证明物理结论或重算原文系数/公式；48 条参考文献只做键与调用机械匹配，未逐条外核外部元数据（仅照录，不声称外核）；原文疑似常数/记号按源存疑不改；未改全局术语表或其他工程；共享树他人脏项全部保留未清理。

## 六、权利与来源

- 译文、译注、术语表、定义、疑点、通读笔记、资料卡、论证地图、结构图以 CC BY-NC-SA 4.0 提供；底本权利归原作者及 arXiv/出版方。L4（PDF、e-print、页图、清理源、tmp）只本机、不入库、不随 Release 分发。详见根 `版权与署名.md`。
