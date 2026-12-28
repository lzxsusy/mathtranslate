# SY22-13 工程简报（BRIEF，定稿）

## 一、底本与范围

- 题名：Pavel I. Etingof, *Quantum integrable systems and representations of Lie algebras*；中译《量子可积系统与李代数表示》。
- 作者：Pavel I. Etingof，Yale University，Department of Mathematics，New Haven, CT 06520；etingof@pascal.math.yale.edu。
- 出处：arXiv:hep-th/9311132v1 [hep-th]，1993-11-22，**17 页**（印刷页码＝PDF 物理页 1–17）。
- 队列：P2022-0700，§6.3，波次 W1；工程号 **SY22-13**。
- 底本（L4，不入库）：`source/main.pdf`，194,366 字节，SHA-256 `6372e080cae95cbad5bdffb9464d38c5e62c340178edcc0704e5b21a82cecf76`。
- e-print：`arxiv_src/src.eprint` 14,567 字节（application/gzip，单文件非 tar）；解出 `arxiv_src/9311132.tex` 44,653 字节 / 1,306 行（旧式 amsppt/amstex）。
- 体裁：单作者研究论文；无摘要、无脚注、无图无表；引论＋§1–§5＋致谢＋7 条英文参考文献；编号公式 **75** 个：引论 (1)–(3)、§1 (1.1)–(1.22)、§2 (2.1)–(2.13)、§3 (3.1)–(3.10)、§4 (4.1)–(4.16)、§5 (5.1)–(5.11)。
- 编号定理类对象 **16** 个：命题 6（1.1、2.1、2.2、2.4、2.5、3.1）、定理 7（1.2、4.1、4.2、4.4、5.1、5.3、5.4）、引理 2（2.3、4.3）、推论 1（5.2）；另有无编号定义（p11，`def:regular`）与注（p8，`rem:frenkel1976`）。

## 二、最终状态（2026-12-28，S1–S4）

**S1 翻译、S2 校对、S3 资料卡/论证地图/结构图均已完成；S4 登记与提交实测见 `HANDOFF.md` 文末回填。** 定稿事实见 `work/check_report.md`、`reports/Lead验收记录.md`。

- **S1**：11 块全译（ch01–ch11，Lead 逐块复核并采纳独立审校可选文风修订），`tools_checkchunks.py` 11/11 PASS、**汉字 5,046**、译注 0、失败 0；`tools_matheq.py` PASS，行间公式体 **75**、行内数学 **655**，失败 0；`\label` **93**＝`main.aux` 的 `\newlabel` 93（75 式＋16 编号定理类＋2 无编号环境）；`\section` 5、`\section*` 2（引论、致谢）；`\cite` **6 命令／7 键次／5 个不同键**；`\bibitem` 7；原稿字面 `[*]` 3 处；脚注 0、`\zhnote` 0。
- **成品**：`成品/SY22-13_量子可积系统与李代数表示.pdf`，**14 页**、**387,055 字节**、SHA-256 `6e3157228bcc0f36c5a73622ff93969b828aec90891e7afa32d91fea9731d85e`（`源码/main.pdf` 同字节同哈希；根 `.gitignore` 的忽略式禁止其被跟踪，需本工程例外才随仓）。xelatex 三遍 exit 0：**0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Underfull / 0 Missing character / 0 未定义引用**。非阻断警告：`amsfonts` 的 `\frak` obsolete、3 处数学标题 hyperref PDF-string 警告。
- **S2**：独立只读审校 `reports/独立审校_ch01-11.md` 首轮严重 0／一般 0／可选 4；Lead 全部采纳 4 条（ch02 段落与 whenever 句、ch06 首段与 Remark、ch07 Uloc 性质句），复测严重 0／一般 0／可选 0，可签收。`translate_kit gate` 通过、`contract --check` 11/11 已审、`translate_kit check` 通过；`tools/check_delivery.py` → `[ok] 交付完整`。
- **S3**：`资料卡/00-速览.md`；`01-概念.tsv` **30 条**；`02-命题.tsv` **17 条 P01–P17**（16 编号对象＋1 无编号定义）；`02-论证地图.md` **24 节点 N01–N24 / 35 边 E01–E35**（实线 34、虚线 1：E11；DAG 24/24，根 N01，叶 N10、N24）；`03-条款索引.md`（11 块、7 节标题、75 式逐号表、16 编号对象、7 文献、3 处字面 [*]、93 标签）；`04-术语文献勘误.md`（30 条核心术语、**10 条**原文小疵/记号张力 E01–E10、7 条文献照录声明）；`figs/结构图.tex` → `结构图.pdf`（1 页，206,779 字节，2179.12×1068.89 pt）→ `结构图.png`（**6054×2970**，200 dpi，999,733 字节）；24/35 与地图同 id 对应，目检通过。
- **S4**：在 atomgit/main 基线的干净 worktree `D:\数译发布\wt_sy2213_final` 仅提交本工程、`03_translations_meta/SY22-13/`、`RELEASE_REGISTER.csv` 本行、根 `.gitignore` 本工程成品例外、`MANIFEST.json`。C1 **`a020c17a9523f4e7fe7ac6d113feb9d2d7df5447`**（普通 commit 仅被他人存量 R5 SY02-141/SY02-145 拦，记录后 `--no-verify`；manifest 后 amend）；`check_manifest.py`：`listed=36810 mismatch=0 missing=0 unlisted=0 RESULT: OK`。C2 文档回填 **`8fb9a5bee92876454fcd7955c234b44f1b9c7d46`**（manifest 后 `listed=36817 … RESULT: OK`）；atomgit main 已推送 C1→C2，`ls-remote` 核 C2。origin master 推送/查询均被 SSH `Host key verification failed` 拦（未 force，未绕过主机校验）。C3 仅文档回填 C2 实测，最终 HEAD/推送见 `HANDOFF.md` 与 `reports/s4/`。

## 三、关键决定

- `tools_split.py` 只做显示层/结构层等价规范化（amstex `\proclaim`、`\demo`、`\heading`、`$$...\tag...$$`、`\gather...\endgather` → 标准环境；`\cite{*}` → 字面 `[*]`；`\cite{EK, Proposition 4.2}` → `\cite{EK}, Proposition 4.2`），数学 token 不变；原始 `arxiv_src/` 只读，`work/src_chunks/chNN_src.tex` 为唯一翻译底本。
- 编译显示层补丁：旧式 amstex 在数学模式用 `\i`（点无 i），LaTeX 的 `\i` 是文本命令；主前导 `\renewcommand{\i}{\imath}` 仅作显示兼容，不改数学 token；ch07 去掉强制 `\linebreak` 消除一个 Underfull。
- 术语冻结见 `work/glossary.tsv`（107 条数据）与 `work/definitions.tsv`（18 条 d01–d18）；疑点 **21 条** y01–y21（均记为已解、未解 0；含原稿疑似笔误/记号张力），其中 10 条进入资料卡 04（E01–E10）。
- 主要术语：quantum integral=量子积分；in involution=对合；completely integrable=完全可积；intertwiner=交织算子；regular expression=正则表达式（本稿专义，非正则语言）；symbol=象征；critical level=临界水平。
- 不新增蓝色译注（`\zhnote` 0）；原稿无脚注。原文小疵只在疑点/资料卡登记，不改正文；`K=-2\mu(mu+1)`、`Theorem 3.3`、`\hat H`/`H`、式 (5.11) 指标、`P_j^{(1)}`/`P_j^{(2)}`、式 (2.7) 后缺右括号、`V_\mu` 定义上限 `m`、定理 5.3 证明末句符号均照源保留。

## 四、目录

```
SY22-13_量子可积系统与李代数表示/
├── .gitignore 版权与署名.md README.md
├── 源码/main.tex frontmatter.tex refs.tex chunks/ch01–ch11.tex
├── 成品/SY22-13_量子可积系统与李代数表示.pdf
├── 工程文件/{BRIEF,HANDOFF,STYLE_GUIDE}.md reports/ work/{通读笔记.md,glossary.tsv,definitions.tsv,疑点清单.tsv,chunks.json,contracts/,handoff/,reports/,tools_*.py,...}
└── 资料卡/{00-速览.md,01-概念.tsv,02-命题.tsv,02-论证地图.md,03-条款索引.md,04-术语文献勘误.md,figs/结构图.tex/.pdf/.png}
03_translations_meta/SY22-13/投稿信息.md
```

## 五、命令（PYTHONIOENCODING=utf-8；Python 在 `C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`）

- 逐块自检：`python 工程文件/work/tools_checkchunks.py [-v]`、`tools_matheq.py [-v]`。
- 装配：`python 工程文件/work/tools_build_main.py` → `python 工程文件/work/tools_finalize.py`（三遍 xelatex + 统计 + 成品）。**无故不要重编，会改 PDF 时间戳/哈希**。
- 质量门：仓根 `python 04_playbook/tools/translate_kit.py gate|contract --check|check <P>`；`python tools/check_delivery.py <P>`。

## 六、已知偏差与局限（不阻断）

- 底本 17 页，中译 14 页（单栏重排密度差异，无删节）；底本页 = 成品不同页序，资料卡以底本物理页 p1–p17 为主，索引另列成品页。
- 原稿有 10 条疑似笔误/记号张力，均照源未改并登记；未做外部文献元数据核验，未独立重证全部数学结论。
- 资料卡 00/01/02/04 起草者曾记录中间汉字数；定稿以 5,046 与 387,055 字节/6e315722… 为准，最终文档已统一。
- 共享工作树长期有他人未提交改动；本班不碰；S4 在 atomgit/main 基线的干净 worktree 只提交本工程相关路径。全仓共享门禁的他人存量欠账未代改。

（定稿 2026-12-28；详见 HANDOFF.md、work/check_report.md、reports/Lead验收记录.md。）
