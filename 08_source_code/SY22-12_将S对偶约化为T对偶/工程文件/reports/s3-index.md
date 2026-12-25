# SY22-12 S3 索引／勘误初稿报告

**状态：初稿待 Lead 复核。** 起草员 s3-index，2026-12-25。仅写 `资料卡/03-条款索引.md`、`资料卡/04-术语文献勘误.md` 与本报告；未改其他文件，无 git，无外网。

## 一、实测计数（不照抄旧述）

- `tools_checkchunks.py -v`：**13/13 PASS**，汉字 **4482**（ch01 608、ch02 337、ch03 186、ch04 651、ch05 313、ch06 305、ch07 182、ch08 304、ch09 602、ch10 250、ch11 275、ch12 278、ch13 191），译注 **3**，失败 0。
- `tools_matheq.py -v`：行间公式体 **37**（30 编号正文＋6 编号附录＋ch05 脚注 5 内 1 个无编号 `$$`），行内数学 **332**，失败 0。
- `main.aux`：36 条 `\newlabel`（`tgt`…`finalstp`；正文 (1)–(30)、附录 (A.1)–(A.6)）、14 条 `\bibcite`、`\@abspage@last{9}`、21 条 `\citation`；目录 A→p7、A.1→p7、A.2→p7、A.3→p8。
- 结构命令：正文 0 个编号节；`\section*{致谢}` 1、附录 `\section` 1、`\subsection` 3、`\appendix` 1；`\begin` 只有 equation 36、aligned 13、pmatrix 7、matrix 1；0 图、0 表、0 定理类环境。`\emph` 12。
- 引用：`\bibitem` 14；`\cite` 调用 **21** 次、展开 **25** 个键次、**14** 个不同键（全部命中）；`\eqref` 26。脚注 `\footnote` 11、蓝注 `\zhnote` 3，成品自动号 1–14。
- `glossary.tsv` **156 条数据**、156 个互异英文键（`STYLE_GUIDE` 写 154，是旧数；未改该文件）；`definitions.tsv` **26 条 d01–d26**；`疑点清单.tsv` **20 条 y01–y20**：已解 16、存档 4（y07、y08、y12、y15）、未解 0。
- `main.log` 末行 9 pages；errors／Overfull／Underfull／Missing character／undefined 检索均 0；唯一 Warning 为 amsmath `Foreign command \over`。

## 二、交付覆盖

- `03`：前导与标题层级（含 A.1–A.3、致谢、补记、参考文献）；13 个 chunk 的底本／成品页域与逐块计数；源 p1–p14→成品 p1–p9 全表；**36 条编号式全表**（aux label／底本页／成品页／chunk）；14 条脚注全表（原 11＋蓝 3，原注→成品号、蓝注页）；**14 条参考文献全表**（键、成品页、逐键引用次数、首次引用页）；机械依据与哈希边界。
- `04`：**40 条核心术语**（原文／冻结中文／glossary 行号与等级依据／核验首见页），含 S-对偶、T-对偶、轨形、余权格／权格／根格、磁对偶群、extended supersymmetry＝扩展超对称、winding mode＝绕模；**y01–y20 共 20 条逐条判性**；文献照录限制；版本／脚注／编号差异；未做验证声明。
- 已读关键页图 p2、p4、p5、p8、p9：确认蓝注 3、4、8 为蓝字，其余原注黑字；脚注 7 的显示式；文献 p8 为 [1]–[3]、p9 为 [4]–[14]。

## 三、请 Lead 重点复核的差异／风险

1. **页级映射细化**：与 S3 基线简表比，按逐页文本首末句对齐，源 **p2→成品 p1–p2**（成品 p2 首段仍在讲源 p2 的猜想要点）、**p3→p2**、**p5→p3–p4**（源 p5 末段起于成品 p4 首行）、**p6→p4**；其余相同。编号式成品页、脚注成品页、文献起讫页与基线完全一致；请复核是否接受这一“覆盖区间”口径。
2. **成品与源码 main.pdf 哈希不同**：成品 SHA-256 `14b422de…c43e98e`（与 S3 基线一致），`源码/main.pdf` 实测 `a756b438…f85dc1c94`；同为 369,662 字节、9 页，`pdftotext -raw` 文本一致，`pdfinfo` 的 CreationDate 差约 18 秒。定稿记录须取最终成品哈希，并从 `check_report` 回填；请勿把 `a756…` 当成品哈希。
3. **glossary 的「首次出现」列有印刷页／PDF 页混记**：`03`／`04` 均按底本 PDF 物理页重核。例：compactification 实测 p3（表记 p2）、Cartan subalgebra p5（记 p4）、coweight 与 coweight lattice p6（记 p5）、weight lattice p6（记 p7）、root lattice p9（记 p8）、momentum state p9（记 p8）、winding state 摘要 p1 已有复数／单数见 p9（记 p8）。未改 glossary，请确认资料卡应采用 PDF 页口径。
4. **y19 位置栏与原文**：措辞 “defines a form on Q* on V*” 实际在底本 **p11 原脚注 9**（成品 p7 注 12）；整数配对定义在 p12 原脚注 10（成品 p8 注 13）。疑点清单 y19 的「位置」栏统记为 p12 脚注 10，但「依据」栏并列了 p11 脚注 9 与 p12 脚注 10；`04` 已按原文分列。
5. **y13 的页**：式 (17) 在成品 **p4**（aux `cfti`→4），蓝注 8 的锚点“识别如下”及注文在成品 **p5**；`03`／`04` 均按式 p4、注 p5 记，未混。
6. **通读笔记一处**：其 §三称“脚注 1 内和脚注 5 内含无编号行间数学”，但源码只有 ch05 脚注 5 有 `$$`（ch01 脚注仅行内 $G^v$），`tools_matheq` 的 37＝36＋1 也只容这一个脚注式；资料卡按实测。

**结论**：两份资料卡与本报告初稿已完成；未宣称审校通过，最终计数、页码与哈希以 Lead 复核后的 `check_report` 为准。
