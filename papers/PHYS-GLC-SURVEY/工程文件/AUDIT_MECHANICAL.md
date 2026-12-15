# PHYS-GLC-SURVEY 独立机械审计报告

> 审计角色：独立机械审计员（只报告，不改章节、sources、PAGE_RULES）
> 审计快照：2026-12-15 10:05–10:10（chapters mtime 截至 09:42；09:30 之后章节曾被修订，本报告所有数字均为修订后的最终重跑结果）
> 复现脚本与输出：`工程文件/audit_tmp/`（`qa_output_current.txt`、`assemble_current.txt`、`stats_out.txt`、`overlap_current.txt`、`kw_valid_current.txt`、`toc_valid_current.txt`、`sample50_current.txt` 等）

## 一页总览

| 检查项 | 结果 | 关键数字 / 说明 |
|---|---|---|
| 1. 引用闭合 | **通过** | 〔〕组共 **1215** 组：源引用 **1211** 组（**1768** 个「简称+节/页」token），另有 4 组非源标签（3×〔编者按〕、1×〔附录 D〕）。简称 **34** 个；**未知简称 0**；**印刷页越界 0**；未发现〔〕内引用内部文件（SOURCES/STYLE/EXTERNAL/工程档案/任务书）。 |
| 2. 结构 | **未通过** | 01–07 均有「本章小结与易错点」「本章关键断言核对表」，但 02/03/06 用 `###`、01/04/05/07 用 `##`；06 的核对表落在附录 C 之后（PDF 为 C.5）；附录 D 源标题从 D.2 起（无 D.1），PDF 自动编号为 D.1–D.9，与正文/表格里的 D.7.1、D.7.2 等交叉引用错位；另有未编号 H3/H4。行内占位（`<!--`/`[待核]`/`TODO`/`待补` 等）**0**，但附录 F.3 尚有 1 行「待 lead 提供 REVIEW 关闭记录后回填」。 |
| 3. 图版 | **通过** | 36/36 张被引用且各恰 1 次；缺图 **0**；图号、原讲义页码、文件、章节与 `figure_map.tsv` 全部一致；附录 E.2 的 36 行与映射一致；作者署名全稿一致为 Elliot Kienzle，未把 Kienzle 讲义称为 W21。 |
| 4. 路径 | **部分通过** | 附录 D/F 中可解析的 `08_source_code/...`、`datasets/...`、`papers/...` 路径 **0 缺失**；但有 1 处缩写路径 `08_source_code/SY02-45_.../`（06:367）；`sources.tsv` 第 6 行 W09-6D 的 3 个路径字段仍为不存在的旧路径。 |
| 5. 表格 | **通过（结构）** | 全稿 **31** 个 Markdown 表格块，表头/分隔行/列数均一致，**0** 行列数异常。附录 D.7.1 的横向重叠属排版溢出（见 PDF 项），不是表格列数错误。 |
| 6. 机械 QA | **通过** | `python 工程文件/qa.py` 退出码 0；中文字符 **144,983**（各章见附录），全稿 Markdown 字符 411,502（非空白 372,010）；图 **36**；`$` 逐行配对全部为偶数；缩写频次见附录。 |
| 7. PDF 构建 | **部分通过** | `PYTHONIOENCODING=utf-8 python 工程文件/assemble.py` 退出码 0；**205 页**；LaTeX `!` **0**、Missing character **0**、Overfull >10pt **9**（共 17 条 Overfull，最大 94.6pt）、Underfull 14；目录含 A–F 六个附录字母；封面正常（无游离英文白字，白字在蓝色标题带内正常显示）；附录 D.7.1 五列表格仍有一处横向重叠（GR25 长路径压入「定位」列），未见竖排。 |
| 8. 重复/抄袭 | **通过** | 对全稿与 `geometric-langlands.md`、`kapustin-witten.md` 做 40 字全滑动窗口：分别得 **55**、**27** 段最大重合（≥40 字），逐段分类均为 LaTeX 公式、论文/书名、仓库路径；**非公式/非书名的可疑正文重合 0**。qa.py 的 50 字步长抽样为 10/8，亦仅公式/篇名/路径。 |
| 9. 事实可靠性 | **未通过** | 50 条分层抽样回源：**49 条节/页定位通过，1 条硬错**（K10 §2.3 p.5–6 实为 §2.2）；另对可解析目录的源做扩展交叉核对，发现 **44 条节-页不一致**（33 条明确跨节 + 11 条页码范围多含邻节），集中在 KW06、W15、G21、K10、G16。 |

**总数字**：引用 1215 组（源引用 1211）/ 未知简称 0 / 越界页 0 / 节-页错配 44 / 缺图 0 / 附录 D/F 缺路径 0（另有 1 处缩写路径、sources.tsv 3 个旧路径字段）/ 行内残留占位 0（F.3 待回填 1 行）/ PDF 205 页 / LaTeX 错误 0。

---

## 问题表

> 级别口径按 ACCEPTANCE.md：错误事实/页码、图片错配等为 blocker；结构性/影响交付但非事实硬错为 major；格式与文风为 minor。

| ID | 级别 | 位置（文件+行号） | 原文/值 | 问题 | 建议 |
|---|---|---|---|---|---|
| B-01 | blocker | `chapters/02_hitchin_mirror.md:240,262,263,270,280,290,420,421`（9 处） | `KW06 §5.3 pp.69–70` / `KW06 §5.3 p.69` | KW06 目录实测 §5.2 Starts p.65、§5.3 starts **p.70**；p.69 属 §5.2。`t=±i`、`Ψ=∞` 等句实际在 §5.2 p.69；S 对 Ψ 的作用在 §5.3 p.70–71。 | 按句拆分：§5.2 p.69 与 §5.3 p.70–71 分别引用；至少把 `p.69` 从 §5.3 改为 §5.2。 |
| B-02 | blocker | `chapters/03_branes.md:17,19,31,35,257`（5 处） | `KW06 §6.4 p.91` / `§6.4 p.91–93` | KW06 目录：§6.3 starts p.89、§6.4 starts **p.93**。关于 `H_{B1,B2}`、开弦态空间与 `H_{B,B}` 的段落实际在 p.90–92（§6.3）。 | 改为 `KW06 §6.3 pp.90–92`（涉及局部算符处可细分到 p.92 脚注）。 |
| B-03 | blocker | `chapters/03_branes.md:261` | `§11.3 p.198`（同一行表格 `KW06 §11.3 p.198`） | KW06 目录：§11.2 starts p.196、§11.3 starts **p.201**；p.198 属 §11.2。 | 改为 `KW06 §11.2 p.198`；若指 §11.3 的膜型冲突，另查 p.201–207 的准确页。 |
| B-04 | blocker | `chapters/07_appendix_lit_figs.md:217,255,274,376`（4 处） | `KW06 §5.6 p.70–71 Table 2` | KW06 目录：§5.6 starts **p.77**；Table 2 实际在 **p.71**，属 §5.3（p.70–71）。同稿 `KW06 §5.3 p.71 Table 2` 的写法（03:261）才是对的。 | 改为 `KW06 §5.3 p.71 Table 2`；若也要引 §5.6，另写 `§5.6 p.77`。 |
| B-05 | blocker | `chapters/02_hitchin_mirror.md:375,381`；`chapters/03_branes.md:15,37,41,51`；`chapters/04_physics_to_glc.md:17,25`（8 处） | `W15 §1 p.2–3` / `W15 §1 p.3` / `W15 §1 p.3 n.1` / `W15 §1 p.4` | W15 v3 目录与正文：§1 仅至 **p.2**，§2 starts **p.2**；p.3–4 属 §2（`2+2=4`、边界条件范畴、脚注 1 在 p.3，均属 §2/§2.1）。 | §1 只引 p.1–2；p.3–4 的内容改引 `W15 §2`（或具体 §2.1），脚注 1 改 `§2.1 p.3 n.1`。 |
| B-06 | blocker | `chapters/04_physics_to_glc.md:193` | `W15 §4.1 pp.38–39` | W15 目录：§4.1 starts p.34、§4.2 starts **p.37**；p.38–39 属 §4.2「The Electric Eigenbranes」。 | 改为 `W15 §4.2 pp.38–39`（电本征膜/张量作用）。 |
| B-07 | blocker | `chapters/04_physics_to_glc.md:311,313`（3 处） | `W15 §2.6.3 p.17` / `§2.6.3 pp.16–18` | W15 目录：§2.6.3 p.14、§2.6.4 p.16、§2.6.5 p.17、§2.6.6 p.18；p.16–18 实为 §2.6.4–§2.6.6，p.17 属 §2.6.5。 | 按所引 SU(N) 纤维/线丛内容改 `§2.6.4–§2.6.6`，或精确到 p.17 的 `§2.6.5`。 |
| B-08 | blocker | `chapters/02_hitchin_mirror.md:182,230,336` | `W15 §2.6.1 pp.9–10`；`W15 §2.6.7 p.19`；`W15 §3.1 p.22` | W15 目录：§2.6.1 starts p.10（p.9 属 §2.5）；§2.6.7 starts p.20（p.19 属 §2.6.6）；§3 starts p.22、§3.1 starts p.23（p.22 属 §3 引论）。 | 分别改为 `§2.6.1 p.10`、`§2.6.7 p.20`、`§3 p.22` 或 `§3.1 p.23`，据句意定。 |
| B-09 | blocker | `chapters/05_quantum_6d_status.md:113`（同句 2 处） | `G21 §3.4 p.22–23` | G21 目录：§3.4 starts **p.26**；p.22–23 属 §3.2–§3.3（Gaudin Hamiltonians / 核的构造）。 | 改为 `G21 §3.2 pp.22–23`（或按句意精确到 §3.2/§3.3）。 |
| B-10 | blocker | `chapters/06_ramification_appendices.md:146` | `K10 §2.3 p.5–6` | K10 PDF 标题：§2.2 starts p.5、§2.3 starts **p.9**；p.5–6 属 §2.2（三维 TFT 的 2-范畴）。 | 改为 `K10 §2.2 p.5–6`。 |
| M-01 | major | `chapters/06_ramification_appendices.md:386`；`chapters/02_hitchin_mirror.md:389,407`；`chapters/03_branes.md:242,253`（对照 01:329,347；04:443,465；05:237,249；07:360,368 用 `##`） | 02/03/06 的「本章小结/核对表」用 `###`，01/04/05/07 用 `##`；06 核对表在附录 C 后 | 章级结构不统一；06 的「本章关键断言核对表」被合稿后编号为 **C.5**，不属于 §11，目录与章末接口均误导。 | 统一按 STYLE.md 用 `## 本章小结与易错点`、`## 本章关键断言核对表`；把 06 的核对表移入 §11 之后、附录 A 之前（或明确归入附录）。 |
| M-02 | major | `chapters/07_appendix_lit_figs.md:9,25,43,55,67,85,110,126,138`；正文 `D.7.1`/`D.7.2` 引用 | 源标题从 `### D.2` 开始，无 D.1；PDF 编译后自动编号为 D.1–D.9 | 源 Markdown 的 D.2–D.10 与 PDF 目录的 D.1–D.9 整体错位；正文/附录仍写 `D.7.1`、`D.7.2`（PDF 中对应 D.6.1、D.6.2），交叉引用错位。 | 补 D.1 标题或把源标题整体前移一位并同步所有正文引用；建议采用不依赖手写编号的自动编号并在校验中比对。 |
| M-03 | major | `chapters/07_appendix_lit_figs.md:93`；PDF 第 188 页（印刷页 187） | D.7.1 五列表格 GR25 行；`08_source_code/SY02-154_GaitsgoryRaskin_正特征几何Langlands从特征零` 路径 | 该长路径无断点，横向压入末列「定位」，与「不在」等文字重叠（Overfull 27.6pt）；同表 F.3 的 SHA-256 行还存在 94.6pt Overfull。 | 为长路径加 `\allowbreak`/`\texttt` 断点，或把路径列加宽/改为脚注；可缩短显示路径并保留完整路径在脚注。 |
| M-04 | major | `工程文件/sources.tsv:6`（W09-6D 行） | `08_source_code/SY02-62_从六维看几何Langlands（Witten）` 等 3 个字段 | 实际仓库路径为 `从六维看几何朗兰兹（Witten）`（`朗兹` 与 `Langlands` 不同）；`sources.tsv` 的 project_path/source_text_path/translation_pdf_path 全部不存在。附录 D 已改正，但底账未同步。 | lead 同步 `sources.tsv` 与 `SOURCE_INDEX.json`（附录 F.3 已登记，属已知未关项）。 |
| M-05 | major | `chapters/07_appendix_lit_figs.md:283,294`（另见 122,366） | `待 lead 提供 REVIEW 关闭记录后回填`；81 部 vs JSON 83 条 | 附录 F.3 保留 1 行未回填的审校记录；D.8/F.3 已承认 81 部与 JSON 83 条不一致但未统一。不是行内 `[待核]`，但仍是合稿交付前的未决项。 | 由 lead 关闭 R1/REVIEW_B 记录并回填；统一 81/83 口径或在正文明确两口径差异。 |
| m-01 | minor | 见附录 A.3（KW06 03:45；W15 04:313；G21 05:113；G16 05:95,99,244；W15 §1 范围项） | 引用页码范围包含邻节首页/末页（11 处） | 如 `KW06 §4.1–4.2 p.40–52` 含 §4.3 起始页 p.52；`W15 §2.6.1–2.6.2 pp.10–14` 含 §2.6.3 起始 p.14；G16/G21 的区间起点早于一节。 | 将区间端点收窄到所引节的实际页范围；或把相邻节号补进引用。 |
| m-02 | minor | `chapters/04_physics_to_glc.md:439`；`chapters/05_quantum_6d_status.md:81,89,101` | `### 与下一章的接口`；`#### 半 BPS 边界条件与 Nahm 极点` 等 3 个 H4 | 未按 `### N.M` / `#### N.M.K` 编号，层级体例不统一。 | 补上小节号（如 `7.7`、`9.3.1–9.3.3`）或在 STYLE 中明确“接口/专题小节可不编号”。 |
| m-03 | minor | `chapters/06_ramification_appendices.md:367` | `08_source_code/SY02-45_.../` | 不是可解析路径，而是 `...` 缩写；同句还有 `SY02-35_.../` 等非绝对路径写法。 | 补全路径，或明确写成「见附录 D 对应行」避免被路径检查器当成缺路径。 |
| m-04 | minor | `chapters/07_appendix_lit_figs.md:176,228` | `(G,\tau)\leftrightarrow({}^LG,1/\tau)` | 附录 E.2/E.4 复述讲义的 `1/τ` 简化，未像 §2.3 与 01:144 那样注明只适用于单边群、一般群为 `-1/(n_g\tau)`；属源内说明不一致。 | 在 E.2/E.4 加一句与 §2.3 相同的简化说明。 |
| m-05 | minor | `chapters/07_appendix_lit_figs.md:389`（F.4/参考文献区）与 D/E/F 标题 | 附录标题用全角空格 `附录 D　...`，A/B/C 用普通空格；小节有 E/F 编号而 D 无 D.1 | 纯格式不统一，不影响链接/内容。 | 统一标题空格与 D.1 起始编号；随 M-02 一并处理。 |

---

## 附录 A：清单

### A.1 未知简称 / 非源括号

- 源引用简称共 34 个，**全部**在 `sources.tsv` 35 条或已声明补充表内，**未知简称 0**。
- 声明补充核对：W11、W14、MW13（07:89–98，D.7.1）；GT24、AFO25、BZN16（07:100–108，D.7.2）；GR25（07:91，D.7.1）；GLC1–GLC5、SCHOLZE1252、BENZVI26 在 `sources.tsv`。
- 非源括号 4 组（不计入引用闭合）：
  - `〔编者按〕`：05_quantum_6d_status.md:163、177、247；
  - `〔附录 D〕`：05_quantum_6d_status.md:165。
- 结论：qa.py 报的 UNPARSED 仅上述 4 组；不存在未声明简称，也不存在〔〕内引用 `SOURCES.md`/`STYLE.md`/`EXTERNAL_SOURCES`/工程档案/任务书 的情况。

### A.2 印刷页越界

- 对 1211 组源引用、1768 个 token 按 `PAGE_RULES.md` 与补充页范围逐一检查：**越界 0**。
- 检查范围含 KW06(1–230)、W08(1–15)、F09(1–32)、W09N(1–37)、W09-6D(1–30)、K08QGL(0–17)、GW08B(1–88)、W15(1–77)、G16(1–54)、GW21(1–111)、G21(1–32)、K10(1–22)、KS07(1–55)、KSV10(1–60)、W07(1–63)、GW08SD(1–171)、GW08J(1–66)、GW06R(1–159)、FG20(1–87)、T11(1–164)、GW08Q(1–71)、GW08R(1–89)、T07(1–100)、W11(1–18)、W14(1–26)、MW13(1–60)、W21 slide 1–54、SCHOLZE1252/BENZVI26/GR25/GT24/AFO25/BZN16 等。
- 注意：**节-页不一致 ≠ 页越界**；KW06/W15 等条目页号都在该源总页数内，但 page 落在源 PDF 的另一节。

### A.3 节-页不一致清单（44 条，来自源 PDF 目录/章节标题核对）

> 依据：KW06 目录（§1–§12，p.1–230）；W15 v3 目录（PDF=印刷+2）；G16 v2 目录（PDF=印刷+3）；G21 v2 目录（PDF=印刷+1）；K10 PDF 章节；G16/G21 的区间端点按目录交叉核对。

| 源 | 引用（原值） | 正确节/页（源证据） | 出现位置 | 类型 |
|---|---|---|---|---|
| KW06 | §5.3 pp.69–70（2）、§5.3 p.69（7） | p.69 属 §5.2（§5.3 starts p.70） | 02:240×2,262,263,270,280,290,420,421 | 硬错 9 |
| KW06 | §6.4 p.91、§6.4 p.91–93 | p.90–92 属 §6.3（§6.4 starts p.93） | 03:17,19,31,35,257 | 硬错 5 |
| KW06 | §11.3 p.198 | p.198 属 §11.2（§11.3 starts p.201） | 03:261 | 硬错 1 |
| KW06 | §5.6 p.70–71 Table 2 | Table 2 在 §5.3 p.71；§5.6 starts p.77 | 07:217,255,274,376 | 硬错 4 |
| KW06 | §4.1–4.2 p.40–52 | §4.3 starts p.52 | 03:45 | 边界 1 |
| W15 | §1 p.2–3（3）、§1 p.3（3）、§1 p.4（2） | §1 仅 p.1–2；§2 starts p.2，p.3–4 属 §2（脚注 1 在 p.3 §2.1） | 02:375,381；03:15,37,41,51；04:17,25 | 硬错 5 + 边界 3 |
| W15 | §4.1 pp.38–39 | §4.2 starts p.37 | 04:193 | 硬错 1 |
| W15 | §2.6.3 p.17（2）、§2.6.3 pp.16–18（1） | §2.6.3 p.14–16；§2.6.4 p.16、§2.6.5 p.17、§2.6.6 p.18 | 04:311,313 | 硬错 3 |
| W15 | §2.6.7 p.19 | §2.6.7 starts p.20 | 02:230 | 硬错 1 |
| W15 | §3.1 p.22 | §3 starts p.22、§3.1 starts p.23 | 02:336 | 硬错 1 |
| W15 | §2.6.1 pp.9–10 | §2.6.1 starts p.10；p.9 属 §2.5 | 02:182 | 边界 1 |
| W15 | §2.6.1–2.6.2 pp.10–14 | p.14 属 §2.6.3 | 04:313 | 边界 1 |
| G21 | §3.4 p.22–23（2） | §3.4 starts p.26；p.22–23 属 §3.2–§3.3 | 05:113×2 | 硬错 2 |
| G21 | §5.1 p.29–31 | §5.1 starts p.30；p.29 属 §5 | 05:113 | 边界 1 |
| G16 | §1.2 p.5–6（2）、§1.3 p.6–7（1）、§3.1–3.2 p.15–17（1） | §1.2 starts p.6；§1.3 starts p.7；§3.1 starts p.16 | 05:95,99,244 | 边界 4 |
| K10 | §2.3 p.5–6 | §2.2 starts p.5、§2.3 starts p.9 | 06:146 | 硬错 1 |

**汇总**：硬错 33 条（KW06 19、W15 11、G21 2、K10 1）；边界 11 条（KW06 1、W15 5、G21 1、G16 4）。50 条分层抽样中命中 K10 这一条；扩展目录核对额外发现 KW06/W15/G21/G16 条目。

### A.4 缺路径

- **附录 D/F**：按 `os.path.exists` 对 06 的 15 个、07 的 62 个 `08_source_code/`、`datasets/`、`papers/` 路径检查：07 的 62 个全部存在；06 的 15 个中 14 个实际路径存在，另有 1 个非真实路径 `08_source_code/SY02-45_.../`（06:367，缩写占位）。**非缩写的实际路径缺失 0**。
- 底账 `sources.tsv` 第 6 行 W09-6D 三个路径字段仍指向不存在的 `...从六维看几何Langlands（Witten）...`（实际为 `...从六维看几何朗兰兹（Witten）...`）。
- 图版目录：`papers/PHYS-GLC-SURVEY/assets/` 与 `datasets/encyclopedia/assets/` 各 39 个 JPG；正文/映射只用 glp-01..36；`assets/figures/` 旧表述已不存在（当前 E.1 已改为 `assets/`，通过）。

### A.5 占位/待办

- 行内占位符（`<!--...-->`、`[待核]`、`[页待核]`、`TODO`、`TBD`、`待补`、`待核`）扫描：**0**（`???` 仅出现在图 5-5 图注，是对原讲义图的描述，不是占位符）。
- 过程性未决项：
  - 07:283、294：独立审校关闭记录「待 lead 提供 REVIEW 关闭记录后回填」，其中 294 明确为唯一保留的合稿回填行；
  - 07:122、366、378：81 部文档口径与 JSON 实收 83 条未同步（已登记，未统一）；
  - 07:293：仍写「全稿引用闭合……待合稿复核」，与本审计的闭合结论相比属于旧状态说明。

### A.6 可疑重合清单（40 字全滑动窗口）

- 参考文件：`datasets/encyclopedia/pages/geometric-langlands.md`（319,563 bytes）、`kapustin-witten.md`（31,801 bytes）。
- 方法：去除空白后取所有长度 40 的窗口做集合匹配，再合并为最大连续重合；结果写入 `audit_tmp/overlap_current.txt`。
- 结果：geometric-langlands **55** 段、kapustin-witten **27** 段；逐段检查分类：
  - **LaTeX 公式/符号串**（如 `\tau=\frac{\theta}{2\pi}+\frac{4\pi i}{e^2}`、`\operatorname{DMod}(\operatorname{Bun}_G)`、`\operatorname{IndCoh}_{\mathrm{Nilp}}(\operatorname{LocSys}_{{}^LG})`、`\Psi=\frac{\tau+\bar\tau}{2}+...`、`\mathrm{Gr}_G=...`）——最长 97 字；
  - **论文/书名**（如 `Mirror Symmetry,Hitchin's Equations,and Langlands Duality`、`Proof of the geometric Langlands conjecture III...`、`What is the Geometric Langlands Correspondence about?`、`Geometric Langlands in positive characteristic...`、`Geometric Langlands [after Gaitsgory, Raskin, ...]`）；
  - **仓库路径/链接**（`08_source_code/SY02-37_...`、`08_source_code/SY02-45_...` 等）。
- **未发现中文散文（非公式、非书名、非路径）的 40 字以上连续重合**。qa.py 的 50 字步长抽样命中 10/8 段，也全部是上述类别。

---

## 附录 B：机械统计

### B.1 各章字数与图

| 章文件 | 字符数 | 中文字符 | 图数 | H2/H3/H4 |
|---|---:|---:|---:|---|
| 00_front.md | 7,478 | 3,657 | 1 | 5 / 13 / 0 |
| 01_start_duality.md | 65,831 | 22,639 | 4 | 5 / 20 / 0 |
| 02_hitchin_mirror.md | 55,263 | 20,423 | 14 | 2 / 11 / 0 |
| 03_branes.md | 55,970 | 19,121 | 13 | 1 / 6 / 12 |
| 04_physics_to_glc.md | 67,688 | 23,888 | 4 | 4 / 11 / 5 |
| 05_quantum_6d_status.md | 57,124 | 23,360 | 0 | 4 / 10 / 3 |
| 06_ramification_appendices.md | 51,826 | 18,103 | 0 | 4 / 14 / 0 |
| 07_appendix_lit_figs.md | 50,322 | 13,792 | 0 | 5 / 18 / 0 |
| **合计** | **411,502** | **144,983** | **36** | — |

（非空白字符合计 372,010；`$` 每章均为偶数，逐行亦无不配对。）

### B.2 引用简称频次（按源 token 计，含同一〔〕内以；分隔的多源）

共 34 个，合计 1,768；未知 0。

| 简称 | 次数 | 简称 | 次数 | 简称 | 次数 |
|---|---:|---|---:|---|---:|
| KW06 | 567 | W15 | 203 | F09 | 144 |
| W08 | 117 | SCHOLZE1252 | 91 | W09N | 78 |
| GW21 | 70 | BENZVI26 | 53 | W07 | 52 |
| GW06R | 50 | FG20 | 39 | KSV10 | 39 |
| W09-6D | 39 | W21 | 32 | W11 | 27 |
| G16 | 23 | GW08B | 23 | K10 | 19 |
| W14 | 15 | G21 | 13 | K08QGL | 13 |
| MW13 | 13 | GR25 | 9 | GLC5 | 7 |
| T11 | 6 | AFO25 | 5 | GLC1 | 4 |
| GT24 | 3 | GW08R | 3 | T07 | 3 |
| GLC2 | 2 | GLC3 | 2 | GLC4 | 2 |
| GW08SD | 2 | | | | |

### B.3 PDF 构建/版面

- 命令：`PYTHONIOENCODING=utf-8 python 工程文件/assemble.py`，退出码 **0**；输出 `deliverables/规范场论与几何Langlands纲领_物理综述_v1.0.md/.pdf`。
- PDF **205** 页，A4，23.18 MB（PDF 构建时 `main.pdf`/deliverables 大小；`pdfinfo` 读取正常）。
- `main.log`：`!` **0**；`Missing character` **0**；`LaTeX Warning` 0；Overfull 总 **17**，其中 >10pt **9**（94.6、40.9、39.7、28.2、27.6、23.4、22.6、14.9、12.3pt），最大 94.6pt 位于 F.3 的 SHA-256 表格行；Underfull **14**。
- 目录：A、B、C、D、E、F 六个附录字母齐全；章节 0–11 + 附录 A–F；但 D 的小节在 PDF 自动编号为 D.1–D.9（源标题 D.2–D.10），且 06 的核对表在 PDF 中为 **C.5**。
- 封面：目视检查第 1 页，深蓝标题带内为中文白色标题（「规范场论与几何 Langlands 纲领」），无游离英文白字/白底白字；图 0-1 居中，底部题名与版本正常。通过。
- 附录 D 五列表格：第 179–190 页抽查，列数与表头正常，无竖排；**D.7.1（PDF 中 D.6.1）GR25 行长路径横向溢出并压到「定位」列**（第 188 页/印刷页 187，27.6pt Overfull），其余抽查页未见列间重叠。第 180–186 页的 D 物理/数学表未发现横向重叠或竖排。
- 其余 Overfull >10pt 集中在 F.5 参考文献的长 `\texttt` 路径、F.3 的 SHA 行与 D 表长路径；非 `!` 错误。

### B.4 复现命令（均在 `papers/PHYS-GLC-SURVEY` 下）

```text
PYTHONIOENCODING=utf-8 python 工程文件/qa.py
PYTHONIOENCODING=utf-8 python 工程文件/assemble.py
PYTHONIOENCODING=utf-8 python 工程文件/audit_tmp/audit2.py
PYTHONIOENCODING=utf-8 python 工程文件/audit_tmp/audit_overlap.py
PYTHONIOENCODING=utf-8 python 工程文件/audit_tmp/kw_validate.py
PYTHONIOENCODING=utf-8 python 工程文件/audit_tmp/toc_validate.py
PYTHONIOENCODING=utf-8 python 工程文件/audit_tmp/sample50.py
PYTHONIOENCODING=utf-8 python 工程文件/audit_tmp/stats.py
```

> 本报告只报告，不改章节文件、`sources.tsv`、`PAGE_RULES.md`。审计过程中下载到 `audit_tmp/pdfs/` 的源 PDF 仅用于页码核对；证据摘要与脚本输出已留在 `audit_tmp/`。
