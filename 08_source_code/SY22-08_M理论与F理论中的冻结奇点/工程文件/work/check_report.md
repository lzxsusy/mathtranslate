# SY22-08 质量门与实测记录

> 班次：2026-12-22 凌晨（Asia/Shanghai）。对象：SY22-08《M 理论与 F 理论中的冻结奇点》，Yuji Tachikawa，arXiv:1508.06679v2 [hep-th]，底本 PDF **9 页** → 成品 **8 页**。
> 执行：worker-08（SY22-08 主控）。所有命令在本机实跑；Python 为 `C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`（`PYTHONUTF8=1`），xelatex 为 MiKTeX（`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`），`mutool` 为 Artifex MuPDF 1.28.5。以下为最终实测原文/摘要，不是预估值。
> 范围：只写本工程根 `08_source_code\SY22-08_M理论与F理论中的冻结奇点\` 与 `03_translations_meta\SY22-08\投稿信息.md`；**未运行 git（无 add/commit/push）**，未改 `施工表.tsv`、根 `.gitignore`、`RELEASE_REGISTER.csv`、`MANIFEST.json`、stats、inventory，未碰其他工程或全局术语表。

## 0. 取题与范围

- 任务书：`D:\数译发布\全景物理数学2022_参考文献\自动推进任务书_2026-12-21.md` 全文；Lead 指示：SY22-08 从 S1 做到 S3 并补齐 S4 本地工程文件，Lead 负责独立审校、仓级登记与提交推送。
- 开工时工程根已有：`source/main.pdf`（125,512 字节）、`arxiv_src/{frozenpaper7.tex,frozenpaper7.bbl,frozen-caslon.eps}`、`工程文件/work/pages/p001–p009.txt`、`work/orig_pages/orig_p1–p9.png`、`work/fulltext.txt`、`tools_split.py`、`tools_checkchunks.py`、`tools_matheq.py`、`tools_finalize.py`、`tools_render.py`、空目录与 `.gitignore`（725 字节）。未重下源；未改已备工具脚本。
- 页码口径：Lead 更正——底本 PDF p1 为无页码题名/摘要页，p2 页脚印 1，…，p9 印 8，**底本页码统一取 PDF 页序 p1–p9**（印刷页＝PDF 页−1）；成品页取成品 PDF 页序 p1–p8（成品页脚亦为 PDF 页−1）。通读笔记/契约/卡片/索引/审校均按此。

## 1. 底本与输入核对

| 项 | 实测 |
| --- | --- |
| 底本 PDF | `source/main.pdf`，**125,512 字节**；**9 页**；页边 arXiv:1508.06679v2 [hep-th] 21 Apr 2017；p1 无页码；p2–p9 页脚印 1–8 |
| 源 TeX | `arxiv_src/frozenpaper7.tex`，**474 行**，25,615 字节；`\begin{document}` 72，`\end{document}` 474；1 个 `equation`（式 (1.1)，`\label{r}`，行 127–129）；3 个 `table`（`\label{M}` 行 142，Table 1 行 134–143；`\label{F}` 行 200，Table 2 行 158–201；`\label{B}` 行 374，Table 3 行 274–375）；无 `figure`；无 theorem/definition 环境；`\footnote` 7 个（源行 132、145、204×2、233、391、395）；`\cite` 16 次调用、21 个键；`\section` 4 个（1–4）+ `\section*{Acknowledgements}` 1 个；`\bibliography{ref}` 行 473 |
| 源 bbl | `arxiv_src/frozenpaper7.bbl`，113 行，16 个 `\bibitem`；键序：deBoer:2001px, Atiyah:2001qf, MorrisonTalk2002, Morrison:1996na, Morrison:1996pp, Witten:1997bs, DelZotto:2014hpa, Ohmori:2015pua, Witten:2000nv, Landsteiner:1997ei, Hanany:2001iy, Schwarz:1995bj, Witten:1997kz, Kachru:1997bz, Braun:2014oya, Garcia-Etxebarria:2013tba |
| 源 eps | `arxiv_src/frozen-caslon.eps`，25,771 字节（题名装饰图 FROZEN，不复制）；无内容图 |
| L4 边界 | `source/`、`arxiv_src/`、`工程文件/work/pages/`、`orig_pages/`、`pages_png/`、`src_chunks/`、`fulltext.txt`、`final_text.txt`、`tmp/`、`源码/main.pdf|aux|log|fls|out|synctex.gz`、`资料卡/figs/*.aux|log` 均在工程 `.gitignore`（本次只在工程 `.gitignore` 追加 `工程文件/work/final_text.txt` 一行）；未改根 `.gitignore`。成品 PDF 不在 `.gitignore` 排除范围（可入库，待 Lead） |

## 2. 工作文件与计数（最终）

- `通读笔记.md`：主旨/论证/体裁/阅读顺序四节齐；mtime **2026-12-22 00:11:25**，早于最早 `源码/chunks/*.tex`（落笔约 00:14 后）。`glossary.tsv` **71** 条数据（72 行含表头，6 列，全行 6 列）；`definitions.tsv` **24** 条 d01–d24（5 列）；`疑点清单.tsv` **26** 条 y01–y26（12 列，含「归因」「下一步」）：**已解 23、存档 3（y07、y08、y10）、未解 0**；`chunks.json` 8 块；契约 8 张全部 `contract --check` 通过（均含「本块断言清单」、状态: 已审、审阅签字）；译注 **12** 条；正文汉字 **3,837**。
- 事实核对：Table 1 `*` **4** 处；Table 2 `*` **1** 处；Table 3 `*` **14** 处（逐处照源）。`y^2=x^2+z^{2k}` 在成品/译文照源（不改 $x^3$）。`\footnote` 7 条全部照译；成品脚注 1–19 = 7 原文 + 12 译注，映射见 §4.2。

| 块 | 源 tex 行 | 底本页（PDF） | 成品页（PDF） | 主题 | 汉字 | 译注 | checkchunks | matheq 行间/行内 |
|---|---:|---|---|---|---:|---:|---|---|
| ch01 | 74–121 | p1 | p1 | 题名页、报告号、作者单位、摘要（titlepage 环境；关键词/题注为译者所加） | 176 | 0 | PASS | 0 / 1 |
| ch02 | 123–143 | p2 | p2 | §1 前段：ALE 奇点、式 (1.1)、Table 1、脚注 1 | 167 | 2 | PASS | 2 / 15 |
| ch03 | 145–221 | p2–p3 | p2–p3 | §1 后段：Table 2、$I_4^*$ 两实现、主目标与路线、脚注 2–4 | 847 | 2 | PASS | 1 / 53 |
| ch04 | 223–271 | p4–p5 | p4 | §2 前段：对易三元组、Langlands 对偶、$I_k^*$、shift-orientifold、脚注 5 | 902 | 2 | PASS | 0 / 90 |
| ch05 | 274–375 | p5 | p5 | §2 Table 3（11 列 11 数据行，标签 B） | 57 | 0 | PASS | 0 / 4 |
| ch06 | 377–395 | p5–p6 | p4–p5 | §2 后段：开角、外自同构、$\IV$ 检验、双 T 对偶；脚注 6–7 | 446 | 3 | PASS | 1 / 36 |
| ch07 | 399–441 | p6–p7 | p6 | §3 全节：O7$^+$ 热身、一般论证、结论 | 719 | 2 | PASS | 0 / 59 |
| ch08 | 443–466 | p7–p8 | p6–p7 | §4 讨论（itemize 两条）与致谢 | 523 | 1 | PASS | 0 / 15 |
| **合计** | | **9 页** | **8 页** | | **3,837** | **12** | **8/8 PASS** | **4 / 273** |

- 行间公式体 4 条 = 1 个 `equation`（式 (1.1)，标签 `r`）+ 3 个 `\[...\]`（Table 1 的 array、Table 2 的 array、ch06 的 $((X_{g^d}\text{ over }\bC_z)\times S^1)/\bZ_d$ 提升式）。Table 3 是 `\centerline{$\begin{array}...\end{array}$}`，其 array 体由 `tools_checkchunks.py` 的环境抽取与 `tools_matheq.py` 的行内抽取纳入比对（ch05 inline=4）。
- 表格 token 核对：三表 array/matrix 与源逐字符一致（norm 仅折叠空白、屏蔽 `\text{}` 人话）；只把 `\text{sample equation}`→`\text{示例方程}`、`\text{alg.}`→`\text{代数}`、`\text{outer}`→`\text{外自同构}`、`\text{fixed}`→`\text{不动子代数}`、ch06 的 `\text{(an elliptic fibration ...)}`→中文；外加 `\small`/`\footnotesize`/`\tabcolsep=3pt` 纯排版设置。
- `main.aux` 标签→印刷页（+1 为成品 PDF 页）：`r`→1.1（页 1 → PDF p2）；`M`→Table 1（页 1 → PDF p2）；`F`→Table 2（页 2 → PDF p3）；`B`→Table 3（页 4 → PDF p5）；§1 页 1（PDF p2）、§2 页 3（PDF p4）、§3 页 5（PDF p6）、§4 页 5（PDF p6）。`\ref{M}` 2 次、`\ref{F}` 1 次、`\eqref{r}` **1 次**（仅 §1 底本 p3／成品 p3；§2 p4 只是无编号重述 r 的定义），全部闭合；`\cite` 16 次/21 键全部闭合；`\label` 集合 `{r,M,F,B}` 源译一致。
- `refs.tex`：16 个 `\bibitem`；由 `tools_make_refs.py` 从 bbl 照录；与 bbl 仅差异：`thebibliography` `{10}`→`{99}`、`\begingroup\raggedright` 后加 `\small`、头注释。文献文字未改，未删条目，16 条全部被引（无孤立条目）。`\cite` 键/次数见 §3.4。

## 3. 静态/流程门实测原文

### 3.1 契约 + G0

```
$ python 04_playbook/tools/translate_kit.py contract 08_source_code/SY22-08_M理论与F理论中的冻结奇点 --check
契约校验: 8 块
  ✓ ch01 … ✓ ch08
  ✓ 全部契约已填已审
(exit 0)

$ python 04_playbook/tools/translate_kit.py gate 08_source_code/SY22-08_M理论与F理论中的冻结奇点
G0 闸门: D:\数译发布\gitee_shuyi\08_source_code\SY22-08_M理论与F理论中的冻结奇点
  ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔   (exit 0)
```

（gate 在译块落笔前先跑过一次 exit 0；终稿复跑同 exit 0。）

### 3.2 逐块/公式审计（终稿）

```
$ python 工程文件/work/tools_checkchunks.py -v
PASS ch01  (176 汉字, 0 译注)
PASS ch02  (167 汉字, 2 译注)
PASS ch03  (847 汉字, 2 译注)
PASS ch04  (902 汉字, 2 译注)
PASS ch05  (57 汉字, 0 译注)
PASS ch06  (446 汉字, 3 译注)
PASS ch07  (719 汉字, 2 译注)
PASS ch08  (523 汉字, 1 译注)

合计：汉字 3837，译注 12，失败项 0

$ python 工程文件/work/tools_matheq.py -v
PASS ch01  display=0 inline=1
PASS ch02  display=2 inline=15
PASS ch03  display=1 inline=53
PASS ch04  display=0 inline=90
PASS ch05  display=0 inline=4
PASS ch06  display=1 inline=36
PASS ch07  display=0 inline=59
PASS ch08  display=0 inline=15

合计：行间公式体 4 条，行内数学 273 条；失败 0
```

初稿期间曾有 3 个行内数学多重集告警（ch04 多 1 个 `$\fh_r$`、ch06 多 1 个 `$\bC_w$`、ch07 多 1 个 `$S^1$`，中文重组时重复了源中 token），已改中文表述使数学多重集一致，不改任何数学本体；重跑后上述 0 失败。详见 `reports/审校.md`「另」。

### 3.3 `translate_kit check`（终稿，仓根执行）

```
$ python 04_playbook/tools/translate_kit.py check 08_source_code/SY22-08_M理论与F理论中的冻结奇点
检查文件: 8 个 chunk，15,936 字符
环境数: 原文 0 个定理/定义类标记，译文 0 个
  [提示] 译注密度 2.3 条/千字（正常）
路线注: 0 条，缺页码 0 条
译注: 12 条，其中缺来源标记 0 条
术语表条目: 72，未在译文中出现的: 4

全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。   (exit 0)
```

- 术语表条目 72 = 1 行表头 + 71 条数据；字面未匹配 4 项为 `string theory`（译作「弦论」而非「弦论（弦理论）」）、`perturbative`（译作「微扰 IIB 型」而非「微扰的」）、`monodromy`（译文分用「单值性／单值变换」）、`flat G bundle`（译文「平坦 $G$ 丛」含数学符号）；均实际使用，非漏译（`04-术语文献勘误.md` §五已记）。

### 3.4 引用与文献实测

- `源码/chunks/*.tex` `\cite`：16 次调用、21 个键：`deBoer:2001px`(3)、`Atiyah:2001qf`(3)、`MorrisonTalk2002`(1)、`Morrison:1996na`(1)、`Morrison:1996pp`(1)、`Witten:1997bs`(2)、`DelZotto:2014hpa`(1)、`Ohmori:2015pua`(1)、`Witten:2000nv`(1)、`Landsteiner:1997ei`(1)、`Hanany:2001iy`(1)、`Schwarz:1995bj`(1)、`Witten:1997kz`(1)、`Kachru:1997bz`(1)、`Braun:2014oya`(1)、`Garcia-Etxebarria:2013tba`(1)。16 个不同键全部被引；无未定义 citation（undef_ref 计数 = 0）。
- `refs.tex`：16 个 `\bibitem`；成品 p7 [1]–[8]、p8 [9]–[16]；`\small` 排入两页。仅显示层改动：`thebibliography{10}`→`{99}`、`\raggedright` 后加 `\small`、头注释；bbl 的 `\providecommand{\href}`、`\begingroup\raggedright`、`\url`、`{\bfseries ...}`、`{\ttfamily ...}` 保留。未外核文献。

## 4. xelatex 三遍与视觉抽查（终稿）

`tools_finalize.py` 对 `源码/main.tex` 连跑 3 遍，每遍 `exit 0`；成品拷贝到 `成品/SY22-08_M理论与F理论中的冻结奇点.pdf`：

```
pass 1 exit 0
pass 2 exit 0
pass 3 exit 0
passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0 underfull_hbox=0 underfull_vbox=0
pdf: D:\数译发布\gitee_shuyi\08_source_code\SY22-08_M理论与F理论中的冻结奇点\成品\SY22-08_M理论与F理论中的冻结奇点.pdf
bytes: 332643
pages: 8
sha256_16: fb756c992398b297
sha256: fb756c992398b297dc156740fb4d1e3d2295f96d7d19e279e36d6d8bf67d086b
exit 0
```

- `tools_finalize.py` 未打印任何 `WARN` 行（main.log 无 LaTeX/Package Warning 被列出）。
- 渲染器：`tools_render.py` → `backend mutool draw; exit 0`；输出 `工程文件/work/pages_png/p01–p08.png`（8 张，1241×1754 px，150 dpi；gitignored）。另 `mutool draw -F txt` 出 `work/final_text.txt`（gitignored）供脚注/页序核对。
- **视觉抽查（实际看图）**：终稿 8 页逐页看过：
  - p1：题名、报告号、作者、英文单位、摘要三句、译者拟关键词、底部原题题注；无溢出/缺字。
  - p2：§1 标题、式 (1.1) 编号 (1.1)、Table 1 全 13 列（含行标签列；带表头内容列 12）（4 个 `*`）、标准奇点段、脚注 1–4（脚注 1 原文约定；2、3 译注；4 原文脚注 2）；页脚 1。
  - p3：Table 2 整表 8 行（矩阵、θ、ord、示例方程）、表下 $I_4^*$/O7$^\pm$ 段、脚注 5–8（5 译注 Table2 `*`、6 原文镜像、7 原文 O±、8 译注 O±）；页脚 2。
  - p4：§2 标题、首段 $r$ 三重读法、两个 $2\times2$ `psmallmatrix`、$y^2=x^2+z^{2k}$、脚注 9–12（9 triple、10 原文脚注 5、11 译注 $x^2$、12 译注 Cherkis 源注释）；页脚 3。
  - p5：Table 3 整表（11 行 11 列，含左右矩阵，`*` 共 14 处）、题注（标签 B）、开角/外自同构/$\IV$ 检验、双 T 对偶与行间式、脚注 13–16（13 表 3 `*` 译注、14 RR、15 原文脚注 6、16 原文脚注 7）；页脚 4。
  - p6：§3 标题、O7$^+$ 热身、一般论证与结论、§4 标题与 itemize 第一条、脚注 17–18（prong、$\widetilde{\mathrm{O7}}^+$）；页脚 5。
  - p7：§4 余（itemize 第二条、Table 1 穷尽假设、F 理论文献评论）、致谢、参考文献 [1]–[8]、脚注 19；页脚 6。
  - p8：参考文献 [9]–[16]，清晰完整；页脚 7。
  - 结果：无溢出、重叠、裁切、缺字、乱码；Table 1/2/3 题注编号 1/2/3 与底本对应；式 (1.1) 编号正确；脚注 1–19 连续齐全；参考文献 16 条完整。
- 初稿版式问题与处理（详见 `reports/审校.md` R08-01/R08-02）：
  1. 初稿 Table 3 `[p]` 浮动到文末 p9（参考文献后），参考文献 [16] 溢出到单独一页 p8，文档 9 页。改：ch05 `[tbp]`；`refs.tex` 加 `\small`（仅显示层）。终稿 Table 3 在成品 **p5** 顶部、参考文献 **p7–p8**、总 **8 页**；三遍编译仍全 0。
  2. 初稿 Table 3 的 `*` 译注在 `\end{table}` 后，表浮到 p5 而译注留在 p4；把 `\zhnote` 移入浮动体后 `\footnote` 只印标号 12 而丢注文（目检确认）。改：Z08 移到紧随表 3 后的 ch06 正文句末（「这里我们改用了这样的信息：… $\mathfrak{h}_r$。」），成品与表同在 **p5**，显示为成品注 **13**；重渲染确认页底注 13–16 完整。ch05 译注数变 0、ch06 变 3，总数仍 12，数学审计无影响。
- 脚注映射（最终 PDF 抽取 `final_text.txt` 核对：`【译注】` 出现 **12** 次；成品共 19 个脚注起点）：原文脚注 1→显示 1（p2）；原文 2→4（p2）；原文 3→6（p3）；原文 4→7（p3）；原文 5→10（p4）；原文 6→15（p5）；原文 7→16（p5）。译注 Z01→2、Z02→3、Z03→5、Z04→8、Z05→9、Z06→11、Z07→12、Z08→13、Z09→14、Z10→17、Z11→18、Z12→19。原文脚注 3/4 调用在底本 p2，成品因 Table 2 重排显示在 p3；内容无缺。

## 5. 审校记录（自审）

- 报告：`工程文件/reports/审校.md`。Lead（SY22-08 主控）自审；抽检底本全部 **9** 页与成品全部 **8** 页（超过任务至少 5 页；覆盖摘要、§1＋式 (1.1)＋Table 1、§2＋Table 2/3、§3、§4/致谢/文献页）。本工程未另派独立第三方审校；仓级独立审校由 Lead 负责。
- 最终：**严重 0、一般 0（初稿 R08-01、R08-02 已闭环）、建议 5（R08-03–R08-07 可选，不阻断）**。
- 另记：初稿 3 个行内数学多重集告警已修复（见 §3.2）；数学本体全程零改动。
- 语气核对：strongly suggests→强烈提示；probably→大概；strongly likely→极有可能；necessarily→必然；extremely unlikely→极不可能；hopes→希望；may be the time→也许现在是时候。未升格。

## 6. S3 资料卡、论证地图与结构图实测

### 6.1 TSV / 地图 / 图件实测

| 交付 | 实测 |
| --- | --- |
| `00-速览.md` | 项目表、定位、一句话结论、三条主线、已述/推测/假设、关键计数、读法、与数译文献关系、质量状态齐；最终数字与成品/报告一致（8 页/332,643 字节/sha16 `fb756c99…`/汉字 3837/译注 12/术语 71/定义 24/疑点 26（23+3+0）/文献 16/概念 40/命题 26/节点 24/边 30） |
| `01-概念.tsv` | 1 行表头 + **40** 条数据（5 列：术语、英文、首次出现节、底本页码、一句话定义）；页码回查底本 PDF 页序 p1–p9；含冻结奇点、ALE 奇点、7-膜、O7$^+$/O7$^-$/O6$^+$ 平面、单链、对易三元组、Kodaira 分类、椭圆纤维化、单值变换、开角、轴子-伸缩子、完全/部分冻结、离散流、定向折叠、规范代数、移位定向折叠、外自同构、平坦 G 丛、Chern–Simons 不变量、Langlands 对偶、交换子、极小代数、中心纤维、吹起、M5-膜分数化、RR 形式、双 T 对偶、不动子代数、$\bZ_d$ 商、仿射 Dynkin 图、prong、Wilson 线、$\widetilde{\mathrm{O7}}^+$、亏格一纤维化、截面、余维 4、轨形 |
| `02-命题.tsv` | 1 行表头 + **26** 条数据 P01–P26（5 列：编号、位置、底本页码、陈述一句、用途）；覆盖摘要、§1–§4；用途列区分已述结论/定义/论据/作者推测（P21 推测性前提、P25 假设+评价、P26 评论展望）；数学与语气按原文 |
| `02-论证地图.md` | **24 节点 N01–N24、30 边 E01–E30**；实线 26（E01–E21、E23、E25–E28）、虚线 4（E22、E24、E29、E30）；根 N01，结论 N22；N19（strongly likely 推测前提）与 N23/N24（假设边界/展望）以虚线标出；每节点/边带底本页与依据；三张表、结构图一致 |
| `03-条款索引.md` | 节级索引（题名/摘要、§1–§4、致谢、文献，底本/成品分列）；式 (1.1)（标签 r）；三表逐列/逐行索引（Table 1 全项、Table 2 8 行、Table 3 11 行）；原文脚注 1–7 对照表；译注 Z01–Z12 对照表；定义 d01–d24；文献 [1]–[16] 与全部引用位置、次数；底本→成品页映射；`*` 计数（4/1/14）；[3] 非孤立（被引 1 次） |
| `04-术语文献勘误.md` | 术语冻结与仓库差异（orientifold 定向折叠 vs TERMS T1403 定向轨形；axiodilaton 轴子-伸缩子；monodromy 分用等）；原文笔误/记号张力/源注释/脚注/页码口径逐条；公式/表/页码工程核对；文献照录与未外核局限；译注/疑点/质量状态；局限；存档 3 条（y07/y08/y10） |
| `figs/结构图.tex` | 10,823 字节；TikZ standalone + xeCJK SimHei；导言含源宏定义；节点类别（灰 prob、绿 def、深红 own、褐 assert、橙 prop）；节点定义 **24** 个且唯一（N01–N24，源序列排序）、`\pgtag` **24** 个且与节点表页标相符（p2--p3、p4--p5、p5--p6 等）；`\draw` **30** 行，行尾 `% E01..E30` 连续各一次；实线 26、虚线（ar2）4（E22、E24、E29、E30）；脚本校验 nodes/edges 全部一一对应 |
| `figs/结构图.pdf` | **1 页**，**91,506 字节**，SHA-256 `e08f45b605c449a2cf071451d4d628757381f6569b49f5f5449b4902b371c545`；xelatex 两遍 exit 0；日志 `!` 0、Overfull hbox 0、Overfull vbox 0、Underfull hbox 0、Underfull vbox 0、Missing character 0、undefined 0 |
| `figs/结构图.png` | **7195×3129 px（200 dpi）**，**984,681 字节**，SHA-256 `898b361df46361c45d77038383a583ec725ad7d61668c69b983480474516cb6c`；`mutool draw -q -r 200` exit 0 |
| 目检 | 全图＋4 块重叠 crop（`work/tmp/fig_crop1..4.png`，临时/gitignored）放大检查：节点文字（中文/公式/字母）清晰，24 节点位置不重叠、不裁切，标签页码（底本页）可读；箭头与节点无穿门/遮挡；边多但可追踪（E02/E10/E14/E17/E23/E28 等长边均从节点边框出入，未穿节点） |

### 6.2 资料卡自检小结

- 01/02 TSV 行数、列数、编号连续（40 条；P01–P26 连续）校验通过；`00`、`03`、`04`、`02-论证地图` 均已与源页码/公式/脚注/文献交叉核对。
- 结构图节点/边与地图一一对应；TikZ 源与 PDF/PNG 同版；临时 crop 不纳入交付。
- 未做外部文献核验、未独立重算物理结论（局限已写入 04/00）。

## 7. S4 本地交付门与仓级缺口

```
$ cd D:\数译发布\gitee_shuyi
$ python tools/check_delivery.py 08_source_code\SY22-08_M理论与F理论中的冻结奇点
== 08_source_code\SY22-08_M理论与F理论中的冻结奇点
  [ok] 交付完整
(check_delivery exit=0)
```

- 初次运行（当时尚无 HANDOFF/投稿信息）报缺 `工程文件/HANDOFF.md` 与 `03_translations_meta/SY22-08/投稿信息.md`；两份补齐后复跑为 `[ok] 交付完整`，无 error、无 warning。其余检查（源码/main.tex >800 字符、chunks 非空、chunks.json 合法、通读/术语/definitions 非空、成品 >100KB、BRIEF/HANDOFF/版权、资料卡五件套、概念 ≥10、命题 ≥8、投稿信息存在、无 0 字节文件）均通过。
- 仓级未做（Lead 负责）：施工表 `施工表.tsv` 本行状态/时间/备注；`RELEASE_REGISTER.csv` 追加；根 `.gitignore` 例外；`MANIFEST.json`；`make_stats.py` / `tools/inventory.py`；仓级合规/独立审校；git add/commit/push 与双推、推送哈希回填。本工程只写了自己的工程根 + `03_translations_meta/SY22-08/投稿信息.md`（并只在自己工程 `.gitignore` 追加 `final_text.txt` 一行）。
- 实测文件统计（终稿）：工程根内（不含 L4 派生）成品 PDF 1（332,643 字节）；源码 `main.tex`、`refs.tex`、`chunks/ch01–ch08.tex`；`工程文件` 三主文件 + `reports/审校.md` + `work/{通读笔记.md,glossary.tsv,definitions.tsv,疑点清单.tsv,chunks.json,check_report.md,tools_*.py}` + `contracts/ch01–ch08.md`；`资料卡` 五件套 + `02-论证地图.md` + `figs/结构图.{tex,pdf,png}`；`版权与署名.md`；`03_translations_meta/SY22-08/投稿信息.md`。无 0 字节交付文件。

## 8. 最终口径与遗留

- 最终状态：S1/S2/S3 完成，S4 本地文件完成；`check_delivery` exit 0 `[ok] 交付完整`。
- 最终数字：底本 9 页 → 成品 8 页；332,643 字节；sha256 `fb756c992398b297dc156740fb4d1e3d2295f96d7d19e279e36d6d8bf67d086b`；8 块；汉字 3,837；译注 12；原文脚注 7；术语 71；定义 24；疑点 26（已解 23、存档 3、未解 0）；编号式 1；行间公式体 4；行内数学 273；表 3（Table 1 12 列 2 数据行、Table 2 8 列 8 数据行、Table 3 11 列 11 数据行）；内容图 0；文献 16；概念 40；命题 26；地图 24 节点/30 边；结构图 PDF 1 页 91,506 字节、PNG 7195×3129 px（200 dpi）984,681 字节。
- 编译七项：errors=0、overfull hbox=0、overfull vbox=0、underfull hbox=0、underfull vbox=0、missing character=0、undefined ref/citation=0（三遍 exit 0）。
- 审校：最终严重 0、一般 0（初稿 2 项已闭环）、建议 5（可选，不阻断）。
- 遗留/未完成：**无未解翻译阻塞、无未完成 S1–S3/S4 本地文件**。按指示留给 Lead：独立审校、仓级登记（施工表/RELEASE_REGISTER/必要清单统计）、git commit/push；参考文献未外核；原文 3 条约定/写法存档（y07/y08/y10）照源排印并注译注；本工程未独立证明物理结论、未符号重算。本报告所有数字为终稿实测。

## Lead 终验回填（2026-12-22）

S1–S4 已全部完成。独立审校 `review08` 初评严重 0、一般 5、建议 6；Lead 已修复 R08-01（将 Z03 `\zhnote` 移入紧随正文首句句末，重编三遍并目检 p3 孤立上标消失）及资料卡/核对记录 R08-02–R08-05，采纳 R08-06–R08-10；R08-11 作为可选读者提示留痕不改表。**最终成品（已重编）：8 页 / 332,643 字节 / SHA-256 `fb756c992398b297dc156740fb4d1e3d2295f96d7d19e279e36d6d8bf67d086b`**。独立审校原件所引 332,558 字节/`199521cc…a9e2a1` 为修复前受审版本，保留为历史记录；生产文档已刷新为最终值。Lead 独立重跑 gate/check/contract/checkDelivery/checkchunks/matheq 全通过，xelatex 三遍全 0；逐项处置见 `reports/Lead验收记录.md` 与 `reports/独立审校_review08.md`。仓级登记、commit 与推送由 Lead 完成，最终哈希见施工表备注与 git 日志。

Lead 修复后实跑摘要：`tools_finalize.py` 三遍 exit0，`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；成品 8 页 332,643 字节 sha256 `fb756c992398b297dc156740fb4d1e3d2295f96d7d19e279e36d6d8bf67d086b`；`gate`/`check`/`contract --check`/`check_delivery` 全 exit0；`tools_checkchunks.py` 8/8 PASS、汉字 3837、译注 12、失败 0；`tools_matheq.py` 行间 4 / 行内 273、失败 0。文档 R08-02–R08-05 已更正、R08-06–R08-09 采纳；`\eqref{r}` 全文仅 1 次（§1 p3）。
