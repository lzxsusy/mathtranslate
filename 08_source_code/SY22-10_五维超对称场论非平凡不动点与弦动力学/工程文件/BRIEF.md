# SY22-10 工程简报（BRIEF）

## 一、底本与范围

- 题名：*Five Dimensional SUSY Field Theories, Non-trivial Fixed Points and String Dynamics*；中译《五维超对称场论、非平凡不动点与弦动力学》。
- 作者：Nathan Seiberg（Department of Physics and Astronomy, Rutgers University, Piscataway, NJ 08855-0849；seiberg@physics.rutgers.edu；报告号 RU-96-69）。单位/邮箱照源拉丁原文列于首页。
- 出处：arXiv:hep-th/9608111v2 [hep-th]，1996-09-03（正文日期 1996 年 8 月），**13 页**（PDF p1 题名/摘要/戳记；p2–p12 印刷页 1–11；p13 References 印刷页 12）。队列：P2022-1066，§9.1，SY22-10，波次 W1；施工表 2026-12-23 20:00 接班时实际 **9 已完成、0 进行中、106 待译**（待译页数 6119），最早待译为 SY22-10（不沿用任务书旧基线）。
- 底本源：`source/main.pdf`（146,688 字节，SHA-256 `41b490b674f23ded2ac6625fadc711ee8acf9d01d89506525191a25e26d5f7a4`）；arXiv e-print `hep-th/9608111` 下载 HTTP 200，`arxiv_src/src.tar.gz`（13,239 字节，gzip 单文件；tar 不解，gzip 解压得 `arxiv_src/hep-th9608111.tex` 770 行、38,149 字节，1996 harvmac 原稿）。两者 L4，被工程 `.gitignore` 排除，不入库、不发布。
- 体裁：1996 年高能理论物理研究论文（hep-th，单栏 harvmac）；5 个编号节（Introduction；Review of Five dimensional SUSY；Perturbative Dynamics；String considerations；Strong coupling fixed points），2 个不编号 `\centerline{\it/\bf ...}` 小标题（A Peculiar $U(1)$ Symmetry；Acknowledgements）→ 规范源转 `\subsection*`。无图、无表、无 theorem/definition 环境。
- 编号与引用：19 个 `\eqn`（按节编号 (2.1)–(2.6)、(3.1)–(3.8)、(4.1)–(4.5)；首个源重名标签 \effgs 保留，第二个规范源只重命名 `effgsb`）；2 条原文 `\footnote`；20 个 `\ref/\nref` 定义 → 20 条 `\bibitem`（[1]–[20]）；`\refs{...}` 多处；`\cite` 36 次调用 / 54 键次 / 20 个不同键。无 `$...$` 之外的自定义非标准数学宏（仅 \CA \CF \CT \CN，由主前导区定义）。
- 原稿 1996 harvmac 旧写法：`\newsec`、`\eqn\label{...}`、`\ref/\nref`、`\refs{...}`、`\foot`、plain TeX `\cases{...\cr...}`、`\over`、`\bf R`、`\centerline` 等；`tools_split.py` 仅做显示/引用层等价规范化（详见脚本与疑点 y01–y04），数学逐字照源。

## 二、交付目标与最终状态

按唯一任务书与仓 playbook 完成 S1 翻译 → S2 校对 → S3 资料卡/论证地图/结构图 → S4 登记/质量门/提交推送。**最终状态以本文第五节、`HANDOFF.md`、`work/check_report.md`、`reports/Lead验收记录.md` 为准。**

- **S1 翻译**：9 块全译（ch01–ch09）；README/题名、摘要、关键词在 `源码/frontmatter.tex`；正文实测 **5944 汉字**（`tools_checkchunks.py`，不含题名摘要、数学、参考文献与蓝色译注文本）；原文 2 条 `\footnote` 照译（ch02 预势因子 $i$；ch04 dilation 零模），新增 **2 条蓝色 `\zhnote`**（ch05 y14 反常特称、ch09 y11 文献 [18] arXiv 号外核）；成品自动脚注 1–4（黑 1–2、蓝 3–4）。`\cite` 36 次、`\eqref` 12 次、`\label` 19 个均照规范源。
- **S2 校对**：`tools_checkchunks.py -v` 9/9 PASS（失败 0，汉字 5944，译注 2）；`tools_matheq.py -v` 9/9 PASS（行间公式体 **19**、行内数学 **303**、失败 0）；xelatex 三遍 exit0，`errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`（仅原式 `\over` 的 amsmath 非阻断警告）；`translate_kit.py gate`、`contract --check`、`check` 通过；`tools/check_delivery.py` [ok]。独立只读审校 `reports/独立审校_review10.md`：最终 **严重 0、一般 0、可选建议 5（均不阻断），可签收**（初判 R10-01 记录页码问题已由 Lead 修订并经审校复核销项）。
- **S3 资料卡**：`资料卡/00-速览.md`；`01-概念.tsv` **36 条**；`02-命题.tsv` **26 条 P01–P26**（覆盖全部 19 式与 §1–§5 主线）；`02-论证地图.md` **24 节点 N01–N24 / 33 边 E01–E33**（实线 31、虚线 2：E24、E25 预期性步骤）；`03-条款索引.md`（5 节、19 编号式、2 个 `\subsection*`、0 图/表/定理、脚注/译注 1–4、文献 [1]–[20]）；`04-术语文献勘误.md`（30 条核心术语、y01–y16、只外核 [18]、局限）；`figs/结构图.tex` → `结构图.pdf`（**1 页**，124,365 字节，SHA-256 `94e0ebae102d7b1a28ca44960a3f8d08e783fa1a5ae8506c2742711b41895b94`）→ `结构图.png`（**1886×1042 px**，200dpi，299,313 字节，SHA-256 `3eec8635cfb6186b88f62df5687447b0b59c7187ca50b03de1145a75160d6244`）；Lead/审校目检无重叠、越框、裁切。
- **S4 登记/质量门/提交推送**：`RELEASE_REGISTER.csv` 本行、`03_translations_meta/SY22-10/投稿信息.md`、根 `.gitignore` 本工程成品 PDF 例外、`MANIFEST.json`/`_build_summary.json`（首提交后重建）、显式 SSH fetch/merge/push 记录、施工表最终状态与备注，详见 `HANDOFF.md`、`reports/Lead验收记录.md`、`work/check_report.md` 与施工表。

## 三、目录结构

```
SY22-10_五维超对称场论非平凡不动点与弦动力学/
├── source/main.pdf                 底本（L4，忽略）
├── arxiv_src/src.tar.gz, hep-th9608111.tex（L4，忽略）
├── .gitignore                      排除 L4、页图、源块、抽取文本、临时构建、编译中间品
├── 版权与署名.md
├── 成品/SY22-10_五维超对称场论非平凡不动点与弦动力学.pdf   （8 页，330,657 字节）
├── 源码/
│   ├── main.tex                    tools_build_main.py 生成：前导 + 宏 + 题名摘要 + 9 块 + refs
│   ├── frontmatter.tex             中文题名/原题/作者单位/关键词/摘要
│   ├── refs.tex                    tools_split.py 自主 tex 的 \ref/\nref 定义照录 20 条数字参考文献
│   └── chunks/ch01–ch09.tex        9 块译文（ch05/ch09 各 1 条 \zhnote；ch02/ch04 各 1 条 \footnote）
├── 工程文件/
│   ├── BRIEF.md HANDOFF.md STYLE_GUIDE.md
│   ├── reports/审校.md 独立审校_review10.md Lead验收记录.md
│   └── work/
│       ├── 通读笔记.md glossary.tsv definitions.tsv 疑点清单.tsv chunks.json
│       ├── contracts/ch01–ch09.md  9 张译前契约（均「已审」，Lead 2026-12-23）
│       ├── handoff/ch01–ch09.md reports/ch01–ch09.md  译手交接与自检
│       ├── tools_{split,build_main,finalize,render,checkchunks,matheq}.py
│       ├── pages/p001–p013.txt（L4 抽取）、pages_png/（L4 页图）、src_chunks/、normalized_full.tex（L4 派生）
│       └── check_report.md          全部门/构建/目检/仓库检查记录
└── 资料卡/
    ├── 00-速览.md 01-概念.tsv 02-命题.tsv 02-论证地图.md 03-条款索引.md 04-术语文献勘误.md
    └── figs/结构图.tex → 结构图.pdf → 结构图.png
工程外：03_translations_meta/SY22-10/投稿信息.md；根 .gitignore 例外；RELEASE_REGISTER.csv 一行；MANIFEST 回填。
```

## 四、流程与关键技术决定

1. **先通读后落笔**：2026-12-23 20:00 读任务书/playbook/排期；通读原始 tex（770 行）与规范源（`normalized_full.tex`，31,366 字符）、逐页抽取文本 p001–p013；写 `通读笔记.md`（主旨/论证/体裁/阅读顺序四节）、`glossary.tsv`（138 条数据，6 列）、`definitions.tsv`（17 条 d01–d17，5 列）、`疑点清单.tsv`（16 条 y01–y16，12 列含归因/下一步；已解 14、存档 2，未解 0）与 9 张契约。`translate_kit gate` 通过且通读 mtime 早于最早 chunk 后才派译手。
2. **原稿规范化**：`tools_split.py` 把 harvmac 的 `\eqn\label{body}`→equation+label（19）；`\ref/\nref`→`\cite` + 20 条 bibitem（键序照原）；`\refs{...}`→`\cite{...}`（闭区间展开）；`\newsec`→`\section`（5）；`\centerline{\it/\bf ...}`→`\subsection*`（2）；`\foot`→`\footnote`（2）；plain-TeX `cases{...\cr...}`→amsmath cases（3.1、4.2；终稿 `\text{当 }`）；重名 `\effgs` 第二式只改标签 `effgsb`；原始源不动，`work/src_chunks/` 与 `normalized_full.tex` 为 L4 派生。
3. **并行翻译与责任**：Lead 冻结术语后，以 high 档派 9 名译手 tr-ch01–tr-ch09（provider deepseek-account / deepseek-flash），每人只写本块 chunk + handoff + report，不做 git、不跑 xelatex、不改共享表/主文件。Lead 逐块读译稿、对照规范源与底本页；按契约在 ch05 写 y14 蓝注、ch09 写 y11 蓝注；终校把式 (3.1) cases 的 `for ~ $...$` 规范成 `\text{当 }`，把 ch09 的超长句按中文拆成四短句（仅断句，语义未变）。完整见 `reports/审校.md`。
4. **数学与引用保真**：`tools_checkchunks.py`/`tools_matheq.py` 比对数学多重集（屏蔽 `\text{}` 人话，折叠空白）；19 个 equation label、`\cite`/`\eqref` 多重集、`\footnote`/`\zhnote` 数逐一对齐；源文 `\over`、`\bf R`、`|...|`、`{}^*`、`\epsilon(\phi)` 照源。原文疑似笔误/小疵：y01 重名标签只改名；y05 `Particle are`、y06 `the the`、y07 `Their the` 按语义自然译；y08 `dilation zero mode` 照字面并括注英文；y09 `three vectors`→三维矢量；y10 ε(φ) 与 `|\phi|(\partial\phi)^2` 照源存档；y11 [18] arXiv 号 `hep-th/9808047` 外核为 `hep-th/9608047` 笔误，refs.tex 照录不改、仅蓝注说明。
5. **参考文献**：底本为 harvmac `\ref/\nref` 定义（无 `.bbl`），按源出现顺序 20 条对应 PDF p13 [1]–[20]；`tools_split.py` 只把 `\np{B#}{year}{pages}` 展开为 `Nucl. Phys. {\bf B#} (year) pages`，文献文字不译不改；`refs.tex` standard `thebibliography` + `\raggedright`，外层 `\small\linespread{0.98}`。
6. **编译/版式**：`tools_build_main.py` 生成 `源码/main.tex`（article + ctex Fandol 11pt A4 单栏、2.3cm 边距、1.15 行距；`\numberwithin{equation}{section}` 复现 §2–§4 编号；`\zhnote` 蓝色脚注；`\CA\CF\CT\CN` 宏自包含；`newunicodechar` 把 U+2032 ′ 映射 `\ensuremath{\prime}` 仅显示层，解决首版 7 个 Missing character）。`tools_finalize.py` 用 MiKTeX xelatex 三遍并统计、拷成品；`tools_render.py` 用 mutool 150dpi 逐页出 PNG；`latex_look`/`read_image` 目检 8 页。最终成品 8 页、330,657 字节、SHA-256 `8bf08d2684a25585bc6bd44c8a03ca60f038722e1dd3c6456417833b3cbbe44c`。
7. **S3**：s3-cards（max）起草概念/命题 TSV（Lead 逐页复核并修正 `$U(1)_I$` 页为 p6–p8、p10）；s3-map（max）起草 `结构图.tex` 并编译 PDF/PNG，并写入 `02-论证地图.md`（24 节点/33 边，节点/边与图逐项对应，Lead 已复核）；s3-index（max）起草条款索引/术语勘误，Lead 核并修正记录页码（见 `Lead验收记录.md`）。
8. **S2 独立审校**：review10（未参与翻译，max，只读）逐块、全 8 页、19 式、2 脚注、2 蓝注、20 文献；初判严重 0、一般 1（仅记录页码/契约笔误 R10-01）、可选 5；Lead 修订记录并经审校只读复核销项后：**严重 0、一般 0、可选 5，可签收**。可选 5 条（R10-02 旋量主语、R10-03 弦扇区指代、R10-04 gauging 词、R10-05 记号、R10-06 比较省略）不阻断，Lead 保留已签收成品并逐条留痕于 `Lead验收记录.md`。

## 五、实测状态与已知偏差（Lead 终验回填）

- **成品**：**8 页**，**330,657 字节**，SHA-256 `8bf08d2684a25585bc6bd44c8a03ca60f038722e1dd3c6456417833b3cbbe44c`；xelatex 三遍均 exit0；`errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；保留唯一非阻断警告 amsmath Foreign command `\over`（底本旧式写法，SY22-09 同例）。首版 331,030 字节 hash `72aec493…` 为工作旧版，已由最终稿取代。
- **页映射**：底本 13 页（p1 题名摘要；p2–p12 正文；p13 文献）→ 成品 8 页：p1 题名/原题/作者单位/关键词/摘要/§1 引言全/§2 开头；p2 §2 余与式 (2.1)–(2.6)、黑脚注 1；p3 §3 前半与式 (3.1)–(3.5)；p4 小节「一个奇特的 U(1) 对称性」与式 (3.6)–(3.8)、黑脚注 2、§4 开始；p5 式 (4.1)–(4.4)、蓝注 3；p6 式 (4.5)、§5 开头至「E_n 理论系列」；p7 §5 余、蓝注 4、致谢、参考文献 [1]–[8]；p8 参考文献 [9]–[20]。更细对照见 `资料卡/03-条款索引.md`。
- **计数**：正文 5944 汉字；19 编号式（19 label 互异；`effgs`/`effgsb` 同式号 3.4/3.5）；303 行内数学；2 黑脚注 + 2 蓝 zhnote；20 文献；138 术语数据/17 定义/16 疑点（已解14、存档2 y08 y10、未解0）；契约9/交接9/报告9；资料卡 36 概念/26 命题/地图24节点33边（实31虚2）/结构图 PDF 1页124,365字节、PNG 1886×1042 299,313字节。
- **登记/提交/推送**：最终 commit、atomgit/origin `ls-remote` 与施工表备注以 `reports/Lead验收记录.md`、`HANDOFF.md` 与施工表为准；不在 BRIEF 重复硬编码哈希。首提交后重建 MANIFEST、更新推送记录、施工表已完成并在最终 HEAD 再次双推；无 force、无重写。

## 六、限制、来源与权利

- 未逐条外核 20 条参考文献的 DOI/期刊卷页/arXiv 记录；仅对 [18] 的 arXiv 摘要页 9608047/9808047 外核（2026-12-23 访问）。未独立证明原文物理结论或重算系数；只保证忠实逐字符翻译与注出原文可见的语法/记号/引用张力。
- 术语差异：orientifold 按 SY22-08 冻结为「定向折叠（orientifold）」，与 TERMS T1403 candidate「定向轨形」不同（未改全局表，04 记录）；prepotential 取 T1497 candidate「预势」；dilaton 取 T0511 candidate「伸缩子」；half-hypermultiplet=半超多重态为构词类推。未改任何他人工程、全局术语/语料、其他 worktree。
- 共享树原有脏项全部保留未清理；提交只含本工程、SY22-10 元数据、`RELEASE_REGISTER.csv` 本行、根 `.gitignore` 本工程例外与重建成品清单 MANIFEST。全仓 `check_compliance.py` 仅他人存量 R5（SY02-145）违规、`make_stats.py --check` README 既有漂移，如实记录不替他人改。
- 权利与许可见根 `版权与署名.md`；L4 永不入库/发布。
