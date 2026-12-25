# SY22-116 工程简报（BRIEF，定稿）

## 一、底本与范围

- 题名：*A Strong Coupling Test of $S$-Duality*；中译《S-对偶的强耦合检验》。
- 作者：Cumrun Vafa（Harvard University；Institute for Advanced Study）、Edward Witten（Institute for Advanced Study）。
- 出处：arXiv:hep-th/9408074v2 [hep-th]，1994-09-01 修订（正文署 1994 年 8 月；报告号 hep-th/9408074、HUTP-94/A017、IASSNS-HEP-94-54）；**实测 100 页**（PDF p1 题名/摘要，p2–97 正文，p98–100 参考文献；印刷页 = PDF 页 − 1）。
- 队列：P2022-ADD01（新增收录号，不属原 115 篇目录），§6.3/9.1，波次 W4（仅按 100 页体量归档）；工程号 **SY22-116**。开工 2026-12-26 02:05 置「进行中」（原表备份 `施工表.bak_before_SY22-116_start_20261226_0210.tsv`）。
- 底本（L4，不入库）：`source/main.pdf`（715,535 字节；SHA-256 `78d5cd0494f9695905929eeb6f8d49a466468b40bcfe519f6a30a08f6d462ab0`）。arXiv e-print v2：gzip 75,787 字节 → 单文件旧式 harvmac TeX `arxiv_src/Vafa-Witten_9408074.tex`（225,594 字节，4,813 行）。
- 体裁：1994 年高能理论／数学物理论文；6 节 + 18 个子节；207 个 `\eqn` 编号式（底本按节编号；4 个标签重名，规范源改成 `name`/`name2`）、38 个 `$$` 无编号式、40 条原脚注、62 条英文参考文献（`switten` 重复，规范源 `switten`/`switten2`）、`\cite` 92 处/113 键次、无图无表（原稿只有未调用的 `\fig` 定义）。

## 二、最终状态（2026-12-26，S1–S4 完成）

**S1 翻译、S2 校对、S3 资料卡/论证地图/结构图、S4 登记/质量门/提交推送均已完成。** 定稿事实见 `work/check_report.md`、`reports/Lead验收记录.md`、`work/S3_事实基线.md`、`../HANDOFF.md`。

- **S1**：23 块全译；`tools_checkchunks.py` 23/23 PASS，**汉字 38,205**、译注 0、失败 0；`tools_matheq.py` PASS，行间公式体 **245**、行内数学 **3011**；40 条原脚注照译为黑 `\footnote`，未新增 `\zhnote`；207 个 `\label`=`\newlabel` 互异同序；`\section` 6、`\subsection` 18、`\cite` 92 命令/113 键次、`\eqref` 226、`\bibitem` 62。
- **成品**：`成品/SY22-116_S对偶的强耦合检验.pdf`，**55 页**、**809,400 字节**、SHA-256 `d8ab7e339d7f77b4f11d8660fed00443c0ad67400c06c778ef58fa95c86da9b3`（`源码/main.pdf` 本地同字节同哈希；根 `.gitignore` 的忽略式禁止其被跟踪，与样本一致）。xelatex 三遍 exit0：**0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Underfull / 0 Missing character / 0 未定义引用**。
- **质量门**：`translate_kit gate` 通过、`contract --check` 23/23 已审、`check` 通过；`tools/check_delivery.py` → `[ok] 交付完整`。三组独立审校（未参与翻译）：**严重 0**；首轮一般 6 项（B-02、B-05、C-01–C-04）全部按 Lead 修订并复测销项，之后 Lead 修掉 R-01 的 7 处字间空格并重编终验；可选建议部分采纳，其余留痕不改。
- **S3**：`资料卡/00-速览.md`；`01-概念.tsv` **44条**；`02-命题.tsv` **45条** P01–P45；`02-论证地图.md` **33节点 N01–N33 / 49边 E01–E49**（实线39、虚线10；DAG 33/33）；`03-条款索引.md`（24标题、207式逐号表、40脚注、62文献）；`04-术语文献勘误.md`（45条术语、**33条**原文小疵/疑似笔误 E01–E33）；`figs/结构图.tex` → PDF 1页 275,565 B → PNG 4519×3078 1,361,955 B（33节点/49边与地图一一对应；xelatex两遍0错缺，目检通过；为自绘示意图，非底本图）。
- **S4**：见 `工程文件/HANDOFF.md` 文末「S4 实测回填」、`reports/Lead验收记录.md`、`work/check_report.md` 与参考目录 `施工表.tsv`（本行改为已完成，实测数在备注）；仅提交本工程、`03_translations_meta/SY22-116/`、`RELEASE_REGISTER.csv` 本行、根 `.gitignore` 本例外与 `MANIFEST.json`；施工表终态：13 已完成、0 进行中、103 待译，下一班从 SY22-13 续。

## 三、关键决定

- `tools_split.py` 只做显示层／引用层等价转换，不改数学 token：`\eqn`→equation+label；`\eqalign/\pmatrix/\matrix`→aligned/pmatrix；深度0 `\cr`→`\\`；公式体内空行去掉；`\foot`→`\footnote`；`\newsec/\subsec`→`\section/\subsection`；`\nref/\ref` 抽出 `源码/refs.tex`（62条英文按印刷序）并转换 `\cite`；`\refs{...}` 的逗号/区间按定义顺序展开；裸引用键→`\cite`；裸公式标签→`\eqref`；`\cal`→`\mathcal`；`\mit eff`→`\mathit{eff}`；正文重定义的 `\def\tilde...` 等显示宏删去；`\listrefs`、`\end` 删去。
- 重复键按「使用处之前最近一次定义」解析（harvmac 重定义语义）：`switten/switten2`、`defk/defk2`、`hphi/hphi2`、`zeq/zeq2`、`longo/longo2`。原始 `arxiv_src/` 只读不改；规范源 `work/src_chunks/chNN_src.tex` 为唯一翻译底本。
- 术语：`glossary.tsv` 236 条（含 SY22-12 继承的冻结口径），`definitions.tsv` 25 条；`疑点清单.tsv` 8 条（已解7、存档1 y05、未解0）；原文小疵/疑似笔误 33 条登记在 `资料卡/04`，**照源未改**，不声称作者已确认。
- 标题按 `STYLE_GUIDE.md`；数学环境中的英文 `{\rm ...}` 也不译。译注 0；`\zhnote` 未使用（Lead 未强加译注）。
- 编译小修：初编译 1 个 Overfull vbox 0.81pt（成品 p19），在 ch09 开头加 `\enlargethispage{1pt}` 后三项全零；只改垂直余量，不改字/数学。

## 四、目录

```
SY22-116_S对偶的强耦合检验/
├── README.md 版权与署名.md .gitignore
├── 源码/main.tex frontmatter.tex refs.tex main.pdf(L4/不跟踪) chunks/ch01–ch23.tex main.aux/log/out
├── 成品/SY22-116_S对偶的强耦合检验.pdf（55页）
├── 工程文件/{BRIEF,HANDOFF,STYLE_GUIDE}.md reports/{Lead验收记录.md, 独立审校_A/B/C, s3-*.md, gates} work/{通读笔记.md, glossary.tsv, definitions.tsv, 疑点清单.tsv, S3_事实基线.md, check_report.md, chunks.json, contracts/, handoff/, reports/, src_chunks/, pages/, pages_png/, tools_*.py, …}
└── 资料卡/{00-速览.md,01-概念.tsv,02-命题.tsv,02-论证地图.md,03-条款索引.md,04-术语文献勘误.md,figs/结构图.tex/.pdf/.png}
03_translations_meta/SY22-116/投稿信息.md
```

## 五、命令（PYTHONIOENCODING=utf-8；Python 在 `C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`）

- 逐块自检：`python 工程文件/work/tools_checkchunks.py [-v]`、`tools_matheq.py [-v]`（23/23 PASS，失败0）。
- 重生成：`tools_split.py`（需要原源/页；L4 本机）→ `tools_build_main.py` → `tools_finalize.py`（三遍xelatex + 统计 + 成品）。**无故不要重编，会改PDF时间戳/哈希**。
- 质量门：在仓根 `python 04_playbook/tools/translate_kit.py gate|contract --check|check <P>`；`python tools/check_delivery.py <P>`。

## 六、已知偏差与局限（不阻断）

- 底本 100 页，中译 55 页（单栏重排密度差异，无删节）；底本页／成品页口径见 `资料卡/03`。
- 原文是带假设的物理/启发式论文，非严格证明；若干步骤作者自陈「不严格」或标为猜想、预期。地图/资料卡已用虚线/橙色/文字标明，未升格。
- 原文拼写/记号小疵 33 条照源保留或按义译出并登记（E01–E33，含 p63 s=-2 与 c=24s+w 张力等）；未做外部文献元数据核验；未独立证明原文物理结论。
- 非阻断 LaTeX 警告：`\over`（旧稿照源）、数学标题 hyperref PDF-string 警告、2 处 bracket group 提示。未以改数学来消警告。
- 共享工作树长期有他人未提交改动；本班不碰；S4 在 atomgit/main 基线的干净 worktree 只提交本工程相关路径。全仓共享门禁的他人存量欠账未代改。

（定稿 2026-12-26；详见 HANDOFF.md、work/check_report.md、reports/Lead验收记录.md。）
