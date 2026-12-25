# SY22-12 工程简报（BRIEF）

## 一、底本与范围

- 题名：*Reducing $S$-Duality to $T$-Duality*；中译《将 S-对偶约化为 T-对偶》。
- 作者：Jeffrey A. Harvey（Enrico Fermi Institute, University of Chicago；5640 Ellis Avenue, Chicago, IL 60637）、Gregory Moore（Department of Physics, Yale University, New Haven, CT 06520）、Andrew Strominger（Department of Physics, University of California, Santa Barbara, CA 93106-9530）。
- 出处：arXiv:hep-th/9501022v2 [hep-th]，1995-03-02（正文 1995-01-08，1995-02-23 修订；报告号 hep-th/9501022、EFI-95-01、YCTP-P2-95），**14 页**。队列：P2022-0705，§6.3，SY22-12，波次 W1。
- 底本：`source/main.pdf`（173,489 字节，SHA-256 `d5d89820c2e893ff7d2d9c6e891cd6d19d160bc2d2827718ca23226b94f50322`）。arXiv e-print `hep-th/9501022` → `arxiv_src/src.tar.gz`（13,076 字节，gzip 单文件，SHA-256 `c63aaf3e9185796ce3432c87830ffaffd55c44d2b2ff4d7a1255e4e63c3f4520`）→ `arxiv_src/9501022.tex`（919 行，33,360 字节，harvmac）。两者 L4，被工程 `.gitignore` 排除，不入库。
- 体裁：1995 年高能理论／数学物理论文，单栏 harvmac 旧稿；PDF p1 题名/摘要/日期，p2–p10 正文（无编号节；p10 有补记与不编号致谢），p11–p13 Appendix A（A.1–A.3），p14 References [1]–[14]。无图、无表、无 theorem/definition 环境。
- 编号与引用：36 个 `\eqn` → 正文 (1)–(30) 全局连续＋附录 (A.1)–(A.6)；11 个原 `\foot`；14 条参考文献（13 个 `\lref`＋Note added 内 `\ref\bsv`），按 PDF p14 印刷顺序重排 bibitem；正文 `\cite` 21 次／25 键次／14 键，`\eqref` 26 次，`\emph` 12 次。
- 原稿旧写法：`\eqn`、`\eqalign`、`\pmatrix`、`\matrix`、`\cr`、`\foot`、`\refs`、`\lref`、`\ref`、`\subsec`、`\appendix{A}{...}`、`\over`、`\bf`、`\rm`、自定义 `\lieg,\liet,\Tr,\p,\half,\IR,\IC,\IZ` 等。`tools_split.py` 仅作显示／引用层等价规范化；原始源与数学 token 未改。每块正文见 `work/src_chunks/chNN_src.tex`（L4）。

## 二、交付目标与最终状态

按唯一任务书完成 **S1 翻译 → S2 校对 → S3 资料卡/论证地图/结构图 → S4 登记/质量门/提交推送**；数学零臆造，原文笔误或记号张力照排加译注，xelatex 三遍硬门、`translate_kit gate/check`、`check_delivery` 与独立只读审校。**S1–S4 均已完成（2026-12-25 夜班）；最终实测与残留风险以 `HANDOFF.md`、`work/check_report.md`、`reports/Lead验收记录.md` 为准。**

- **S1 译文**：13 块全译（ch01–ch13）；题名/作者/关键词/摘要 `源码/frontmatter.tex`，参考文献 `源码/refs.tex`，主前导区在 `work/tools_build_main.py`。`tools_checkchunks.py -v` **13/13 PASS**；汉字 **4482**（逐块 608/337/186/651/313/305/182/304/602/250/275/278/191；不含题名摘要/数学/参考文献/蓝注）；原脚注 **11** 条照译为黑 `\footnote`；新增蓝色 `\zhnote` **3** 条（ch03 y05 指标简写、ch04 y09 式(9)为猜想、ch06 y13 式(17)疑似下标笔误）；成品自动注号 1–14（原黑：1,2,5,6,7,9,10,11,12,13,14；蓝：3,4,8）。
- **数学与公式**：数学零改动：36 编号式 (1)–(30)、(A.1)–(A.6)，另有 ch05 原脚注5内一个无编号 `$$` 超凯勒显示式；`tools_matheq.py -v` **13/13 PASS**；行间公式体 **37**、行内数学 **332**、失败 0。疑似笔误仅 y13（式(17) 首因子照源作小写 $\vec X_j$，疑为 $\vec X^J$），不静默改，加蓝注说明；y07/y08/y12/y15 记号张力存档照源；式(29)(30) 箭头写法、`\upsilon`、式(16) 箭头不对称、式(4) plain `Tr` 均保留。
- **装配/编译**：article + ctex Fandol 11pt A4 单栏、2.3cm、1.15 行距；`tools_finalize.py` 实际三遍 MiKTeX xelatex，每遍 exit0，`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；仅非阻断 `Package amsmath Warning: Foreign command \over;`。成品 **9 页、369,662 字节、SHA-256 `14b422de7e9f706e2bca496c99dc8cb457e08bc1bdf9f53bfc31692b0c43e98e`**；`源码/main.pdf` 已同步为同字节同哈希。`main.aux` 的 36 个 `\newlabel` 与底本逐号同；p8 参考文献[1]–[3]、p9[4]–[14]。
- **S2 校对**：`tools_checkchunks.py -v`、`tools_matheq.py -v`、`translate_kit gate`、`contract --check`、`check`、`check_delivery` 全通过；Lead 逐块读源＋译稿，目检成品 p1–p9 与原页 p2–p4/p6–p9/p11–p13；独立只读审校 review12 未参与翻译，逐块13/13、逐页原p1–p14与成品p1–p9、36式/11原脚注+3蓝/14文献/cite映射全核，最终 **严重 0、一般 0、可选 2，可签收**。可选 R12-01（两处原脚注码位置略异体例）、R12-02（ch09 致谢句微拗口）均留痕不改已签收候选；无严重/一般项。详见 `reports/独立审校_review12.md`、`reports/审校.md`、`reports/Lead验收记录.md`。
- **S3 资料卡**：`资料卡/00-速览.md`；`01-概念.tsv` **44 条**（5列）；`02-命题.tsv` **34 条 P01–P34**（5列；覆盖36式及关键猜想/展望）；`02-论证地图.md` **27 节点 N01–N27／40 边 E01–E40**（实线32、虚线8：E07/E09/E15/E30–E34），每节点/边带底本页、式号、chunk/关系；`03-条款索引.md`（结构/36式/14脚注/14文献/13块/aux日志）；`04-术语文献勘误.md`（40核心术语、y01–y20判性、限制）；`figs/结构图.tex`（TikZ standalone 自绘，14,359字节）→`结构图.pdf`（1页147,149字节，SHA-256 `4c13ef79c37f6e2de83af630a6b954cff82c73dff8b172fc9fa400c9ad6dde77`）→`结构图.png`（2170×1461 px，442,006字节，SHA-256 `67454b3731c4ab3abf8711170e9f6aba32c49d066a4b43ac0a6c3b76d24755db`）。Lead 逐条核卡片数学/页/情态并做程序校验：MD节点/边与 TeX 40个 `\draw` 一一对应，实32虚8、无重/自环/有向环、DAG；PNG最终目视节点/页码完整。Lead 校正卡片两处措辞（SU(2)「它的余权格」、归一化「由位于不同因子中的有限子群取商」）及 P12「G 的权格」表述；未改底本或译文。
- **S4 登记/质量门/入库**：`RELEASE_REGISTER.csv` 本行、`03_translations_meta/SY22-12/投稿信息.md`、根 `.gitignore` 本工程成品例外、`MANIFEST.json`（定稿阶段重建）；commit/合流/双推/施工表终态见 `HANDOFF.md` 与 `reports/Lead验收记录.md`。全仓 `check_compliance` 存量 R5（SY02-145 他人）、`make_stats --check`/`inventory --check`/版权戳/历史数字等他人或历史欠账如实记录，不替别人改；本工程 `check_delivery` `[ok] 交付完整`。
- **权利/来源**：见根 `版权与署名.md`；译文/译注/术语/定义/疑点/资料卡/图为 CC BY-NC-SA 4.0；底本权利归原作者与 arXiv/出版方；L4 仅本机、不入库。

## 三、目录结构

```
SY22-12_将S对偶约化为T对偶/
├── source/main.pdf（L4） arxiv_src/（L4） .gitignore 版权与署名.md
├── 成品/SY22-12_将S对偶约化为T对偶.pdf（9页）
├── 源码/ main.tex frontmatter.tex refs.tex chunks/ch01–ch13.tex（figures/ 空）
├── 工程文件/
│   ├── BRIEF.md HANDOFF.md STYLE_GUIDE.md
│   ├── reports/ 审校.md 独立审校_review12.md Lead验收记录.md s3-cards.md s3-map.md s3-index.md
│   └── work/ 通读笔记.md glossary.tsv definitions.tsv 疑点清单.tsv chunks.json S3_事实基线.md check_report.md
│       contracts/ch01–ch13.md handoff/ch01–ch13.md reports/ch01–ch13.md
│       tools_{split,build_main,checkchunks,matheq,finalize,render}.py
│       src_chunks/ pages/ orig_pages/ pages_png/ tmp/（L4/临时，均忽略）
├── 资料卡/ 00-速览.md 01-概念.tsv 02-命题.tsv 02-论证地图.md 03-条款索引.md 04-术语文献勘误.md
│       figs/结构图.tex .pdf .png
工程外：03_translations_meta/SY22-12/投稿信息.md；根 RELEASE_REGISTER.csv 本行；根 .gitignore 例外；MANIFEST.json
```

## 四、流程与关键技术决定

1. **取题**：接班施工表 115 数据行实测 11 已完成、0 进行中、104 待译（6092 页）；最早待译为 SY22-12（任务书旧基线 SY22-05 已过时，以现场表为准）。20:00 置进行中、记 `S1 开工`，原表备份。
2. **通读与冻结**：Lead 读原始 harvmac 全文、抽取 PDF 14 页并看公式密集原图；写 `通读笔记`、`glossary.tsv` 156 数据行、`definitions.tsv` 26 条、`疑点清单.tsv` 20 条（未解0）、13 张已审计契约，`translate_kit gate` 在 chunks 写入前通过。
3. **翻译**：13 名译手 high（deepseek-account/deepseek-flash）分块；只写各自 chunk/handoff/report，不做 git/xelatex/共享编辑。Lead 逐块人工复核，文字性小修 ch02「合理性论证」、ch03「扩展超对称」、ch03 蓝注移到「如下」后（避开数学上标观感）、ch08 末句消歧；其余数学零改。
4. **规范化**：`tools_split.py` 仅展开显示/引用层；`\eqalign/\pmatrix/\matrix`→amsmath 等义环境，\cr→\\；数学 token 未改；`refs.tex` 按印刷序。`tools_checkchunks/matheq` 双重比对 13/13；Lead 曾试润 ch04 `$Z's$` 被 token 门拦，恢复原文 token。xelatex 三遍全 0；目检9页无溢出/裁切。
5. **审校**：独立 review12 max，未参与翻译，只写自己报告；最终可签收，0严重/0一般/2可选留痕不阻断。Lead 对审校不改实质。
6. **S3**：s3-cards／s3-map／s3-index 起草，Lead 逐行审查卡片、页表、节点边语义与排版，程序交叉校验 TeX 节点边/图例/哈希；完成 44概念/34命题/27节点/40边。报告与速览回填定稿。
7. **S4**：仅暂存本工程、meta、RELEASE_REGISTER 本行、根 .gitignore 本工程例外与 MANIFEST（用隔离索引/blob 保留他人工作树改动）；显式 SSH fetch/merge/push 记录在 HANDOFF/Lead验收；不 force、不 stash/reset/checkout 别人。

## 五、已知偏差与遗留

- 成品 9 页 vs 底本14页为中文单栏重排密度差异，无删节；页码口径与映射见 `work/S3_事实基线.md`、`资料卡/03`。
- 原稿问题：y13 式(17) $\vec X_j$ vs 求和指标 J，疑笔误，照源未改＋蓝注8；y07/y08/y12/y15 为记号轻微不统一/求和省略，存档；y06/y17 原英文小疵（如 the the）按中文自然译出不改数学；y18 \upsilon 字形似 v 照源保留。全文不是定理证明，式(9) 与 p10 增强对称性为猜想/展望。
- 未独立证明原文物理结论；未逐条外核14条文献元数据；不声称做过这些工作。可选审校建议 R12-01/R12-02 保留于已签收成品，不阻断。
- 全仓共享脏树他人改动全保留；仓级统计/合规/版权戳等只读门失败项均他人或存量，已记录不代改。origin/gitee 推送是否成功以最终 HANDOFF/Lead验收与 ls-remote 实测为准。
