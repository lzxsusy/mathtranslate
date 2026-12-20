# SY22-03 检查报告（最终实测，2026-12-21 Asia/Shanghai）

> 工程：`SY22-03_从q形变二维Yang-Mills到四维超共形指数`（底本 arXiv:1104.3850v1，5 页；成品 10 页）。
> 所有结果均为本工程最终文件（review03 修订、重编译、资料卡完成后）真实运行所得。Python：`C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`，`PYTHONUTF8=1`；xelatex：MiKTeX `bin\x64`。

## 一、开译闸门 G0：`translate_kit.py gate`

```
G0 闸门: D:\数译发布\gitee_shuyi\08_source_code\SY22-03_从q形变二维Yang-Mills到四维超共形指数
  ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔
exit=0
```

- 通读笔记 1 份（四节齐：主旨／论证／体裁／阅读顺序 + 块页映射），mtime 早于所有 `源码/chunks/*.tex`。
- 疑点清单 20 行数据，`状态` 全为「已解」，**未解=0**；`归因`、`下一步` 两列非空。
- glossary 91 数据行（≥3）；definitions 20 数据行（≥5，来源列 100% 有值）。
- chunks.json 8 块，`contracts/ch01–ch08.md` 8 张，全部无占位、`状态: 已审`、审阅签字非空、含「本块断言清单」。

## 二、静态检查：`translate_kit.py check`

```
检查文件: 8 个 chunk，17,543 字符
环境数: 原文 0 个定理/定义类标记，译文 0 个
  [提示] 译注密度 5.0 条/千字（>3 提示：读者成本高，只注「真会卡住」处）
路线注: 0 条，缺页码 0 条
译注: 24 条，其中缺来源标记 0 条
术语表条目: 92，未在译文中出现的: 12

全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。
exit=0
```

提示项解释（非失败）：
- 译注密度 5.0 条/千字：5 页快报仅 3,057 正文字（不含译注 1,184 字），24 条蓝色脚注按契约每块 3 条；每条对应真实易卡点（约化指数、$[x]_q$ 负序、$\eta_2$ 省略、$\chi_{hyp}$ 求和限、猜想语气等），经 review03 审读后压缩至原始字符数 95–158。
- 术语表 92 条／12 条未字面命中：因脚本把表头也当作一行参与统计，12 = **表头自身 1 条**（`英文`→`中文`）+ **11 条词形／数学模式差异**，不是漏译。11 条为：`4d / four-dimensional`、`2d / two-dimensional`、`twisted supersymmetric partition function`、`half-hypermultiplet`、`U(1) puncture`、`adjoint representation`、`q-deformed number`、`q-deformed dimension`、`q-dimension`、`q-deformed SU(3) Yang–Mills`、`dynamical deformation`；逐条见 `资料卡/04-术语文献勘误.md` §一。

## 三、逐块审计：`tools_checkchunks.py`（8/8 PASS）

脚本已增强：`load()` 在审计副本中把源文自定义 `\be/\bea/\ee/\eea` 展开为 `eqnarray` 环境后再核对环境与公式多重集（不改源文件）。

```
ch01  PASS  汉字 704，译注 3，34 行（原文 67 行）
ch02  PASS  汉字 764，译注 3，20 行（原文 53 行）
ch03  PASS  汉字 396，译注 3，37 行（原文 48 行）
ch04  PASS  汉字 457，译注 3，34 行（原文 46 行）
ch05  PASS  汉字 283，译注 3，24 行（原文 30 行）
ch06  PASS  汉字 594，译注 3，44 行（原文 66 行）
ch07  PASS  汉字 570，译注 3，17 行（原文 40 行）
ch08  PASS  汉字 554，译注 3，13 行（原文 34 行）

块数 8，失败 0
```

说明：脚本的「汉字」含每块首行注释的汉字，合计 4,322。去掉注释后（同一 `strip_comment`）：含译注 4,241；其中正文（不含译注）**3,057**，译注 **1,184** 汉字。逐块去注释含译注：697 / 757 / 389 / 450 / 276 / 562 / 563 / 547。

检查项（每块均核）：环境配对与同源计数（31 个行间 eqnarray 环境源 31 / 译 31；figure 1 个；无 theorem 类环境）、`\label` 序列（index, letterpart, following, su2norm, conjecture, YT）、`\ref` 多重集（following×1、YT×2）、`\cite` 多重集（27 次）、行内 `$…$` 计数与去空白多重集、章节命令与 `\item` 计数、数学环境无汉字、中文间无半角标点、`\zhnote` 2–3 条且带来源标记、无 TODO/FIXME/待补/待核/XXX/??? 残留。

## 四、公式审计：`tools_matheq.py`（增强版）

```
ch01 OK  公式片段 59 条，与原文一致
ch02 OK  公式片段 33 条，与原文一致
ch03 OK  公式片段 26 条，与原文一致
ch04 OK  公式片段 29 条，与原文一致
ch05 OK  公式片段 13 条，与原文一致
ch06 OK  公式片段 35 条，与原文一致
ch07 OK  公式片段 26 条，与原文一致
ch08 OK  公式片段 18 条，与原文一致
块数 8，不一致 0，公式片段合计 239
```

- 239 = 正文行内公式 208 + 行间 eqnarray 环境 31（macro 展开后抽取）；逐条去空白字符串与对应源块比较，Counter 差为空（0 缺失、0 多出）。
- 译注内另有解释性数学（不计入源文公式增删，已随 `\zhnote` 在审计前剥离）。review03 独立统计 208 行内式、31 行间环境、译注内 90 个行内式，结论与之一致；其发现的唯一差异 R-01（`1-q^{n}`→`1-q^n`）已回补后通过。
- 编号核对：成品 PDF 文本层抽得 `(1)`–`(21)` 连续；底本 PDF 同：p1 (1)–(6)、p2 (7)–(13)、p3 (14)–(20)、p4 (21)。`main.aux`：index→2、letterpart→3、following→7、su2norm→10、conjecture→21（该行 \nonumber，无打印编号，原文未 ref）、YT→图 1；`\bibcite` 14 条。

## 五、文风审计：`tools_langcheck.py`

```
ch01 OK
ch02 OK
ch03 OK
ch04 OK
ch05 OK
ch06 OK
ch07 OK
ch08 OK
块数 8，有问题 0
```

（「被……所」「进行……的讨论」「对于……而言」「使得……得以」等病灶 0；疑似未译英文连续 4 词 0；超长句 >95 汉字 0。）

## 六、xelatex 三遍与成品统计

`tools_finalize.py` 输出：

```
pass 1 exit 0
pass 2 exit 0
pass 3 exit 0
errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0 underfull_hbox=0 underfull_vbox=0
hyperref warnings: 0
pdf: …\成品\SY22-03_从q形变二维Yang-Mills到四维超共形指数.pdf 337793 bytes sha256: 65191792dd353b01e9c90e539a9470ae838fdc141722ab9fe2a9e45fbdab9492
pages: 10
exit=0
```

- `源码/main.log`：`Output written on main.pdf (10 pages).`；全日志 `Warning` 行 0。
- 成品 sha256（全文）：`65191792dd353b01e9c90e539a9470ae838fdc141722ab9fe2a9e45fbdab9492`。
- 修复记录：① 初版 2 处 Underfull \hbox（refs.tex 第 6–10、29–33 行，英文文献行）→ `tools_make_refs.py` 在 `\begin{thebibliography}{99}` 后加 `\raggedright\small`，0 Underfull；② 初版 6 条 hyperref "Token not allowed in a PDF string"（节标题数学）→ `bookmarks=false`，0 warning；③ 初版 p6 脚注 11 标号孤立一行（`\zhnote` 紧跟行间式后、下一 token 为 `\subsection`）→ ch04 把该注明移到「群特征标：」句后（仅位置调整）；④ 参考文献 [14] 初版溢到 p11 → `\small` 后收回 p10，全篇 10 页。
- 最终版面：p1 题名/摘要；p2 目录；p3 式 (1)–(5)；p4 式 (6)–(9)；p5 式 (10)–(13)；p6 式 (14)–(18)、§3.1/§3.2 起始；p7 式 (19)(20)、§4 起始；p8 式 (21)、图 1；p9 §5、致谢、参考文献 [1]、译注 22–24；p10 参考文献 [2]–[14]。

## 七、人工／目检记录

- **底本**：阅读源 tex 全 541 行；渲染并查看底本 p4 页面图（图 1、式 (21)、E7 公式、DOI 无）；`translate_kit prep` 抽 5 页文本用于页锚。
- **成品（最终版 `final_p01…p10.png`，110 dpi，临时渲染；目检后已按 L4 删除）逐页查看**：
  - p1 题名/作者（颜文斌）/单位/arXiv 日期/预印本号/摘要（含 ${\cal N}=2$ $4d$、$2d$ 等数学 token）；
  - p2 目录（§1 p3、§2 p5、§3 p5、§3.1 p6、§3.2 p6、§4 p7、§5 p9）；
  - p3 首页：式 (1)–(5)、脚注 1–3；p4：式 (6)–(9)、脚注 4–6；p5：§2、式 (10)–(13)、脚注 7–9；p6：式 (14)–(18)、脚注 10–12；p7：式 (19)(20)、§4、脚注 13–17；p8：式 (21)、图 1 及图注、脚注 18–19；p9：E7 长式、§5、致谢、参考文献起、脚注 20–24；p10：参考文献 [2]–[14]。
  - 未发现溢出、缺字、断图、孤立脚注标号；图 1 与底本 p4 视觉一致（矢量，标签 a–h、U(2)/U(3)/U(1)/U(2) 清晰）。
- **图 1 转换**：`源码/figures/youngsu2emb.pdf` 1 页 467×339 pt，33 个矢量对象、0 位图；`fig1_converted.png` 目检与底本 p4 同形。
- **结构图**：`资料卡/figs/结构图.pdf`（1 页，1165.2×757.6 pt = 16.18×10.52 in）xelatex 日志 0 error/Overfull/Underfull/Missing/undefined；PNG 2428×1579（150 dpi）目检：20 节点 N01–N20、各带底本页 p 标签；可见全部 29 条边，E17/E18 为虚线检验边，N20 为橙色虚线讨论节点；无节点重叠、无明显穿框（底部 E26 汇总边从下方绕行）。

## 八、独立审校：review03

- 报告：`工程文件/reports/审校.md`（一至六为 review03 原文，第七节为 Lead 处理记录）。
- 结论：**严重 0；一般 3；建议 3**。确认：8/8 行内式多重集与原文相同（208 条）、31/31 行间环境、`\cite` 27、`\ref` 3、`\label` 6；摘要与题录补审语义完整；图 1 为真矢量、标签齐；参考文献去布局命令后与源 439–539 行 101 行逐行一致。
- 已修：R-01 E7 分母指数回补 `{n}`；R-02 ch08 译注不再称摘要写 conjecture；R-03 ch07 译注改为「一般穿刺点无归一化通式、只举 E7；U(1) 的 331/NN1 显式给前因子」；R-04 ch03 译注去作者动机推测；R-05 12 条超长译注压缩（24 条 95–158 原始字符，0 超 160）；R-06 摘要改严格保留 `$4d$`、`$2d$` 等数学 token 并在 STYLE_GUIDE 留痕。修订后本报告第二至六节全部复跑结果即为最终结果。

## 九、交付完整性：`tools/check_delivery.py`

```
== D:\数译发布\gitee_shuyi\08_source_code\SY22-03_从q形变二维Yang-Mills到四维超共形指数
  [ok] 交付完整
exit=0
```

- 检查项：`源码/main.tex` 非空且 `\input` 的 8 个 chunks 与 refs 存在非空；`源码/chunks/` 非空；`chunks.json` 合法 8 块；通读笔记、glossary、definitions 非空；`成品/*.pdf` >100KB（337,793）；`工程文件/BRIEF.md`、`HANDOFF.md`、`版权与署名.md` 非空；`资料卡/00–04` 五件非空，`01-概念.tsv` 32 行（≥10）、`02-命题.tsv` 30 行（≥8）；`03_translations_meta/SY22-03/投稿信息.md` 存在；无 0 字节文件；warning 0。

## 十、资产计数与一致性

| 项 | 实测 |
|---|---:|
| 底本页数 / 成品页数 | 5 / 10 |
| chunks | 8 |
| 源 tex 行覆盖（正文块） | 64–437（368 非空行归属；仅跳过 6 个空行） |
| 编号公式 | 21（(1)–(21)） |
| 行间 eqnarray 环境 | 31 |
| 正文行内数学片段 | 208 |
| 公式片段合计（matheq） | 239，0 差异 |
| 正文汉字（不含译注、不含注释） | 3,057 |
| 译注条数 / 译注汉字 | 24 / 1,184 |
| chunks 含译注合计（不含注释） | 4,241 |
| 脚本口径汉字合计（含首行注释） | 4,322 |
| 术语表数据行 | 91（check 报 92 含表头） |
| 定义表数据行 | 20 |
| 疑点数据行 | 20（已解 20，未解 0） |
| 译前契约 | 8（全已审） |
| 译注原始字符范围 | 95–158（0 条 >160） |
| 参考文献 | 14（`\bibitem` 14，`\bibcite` 14） |
| 图 | 1（矢量 PDF，467×339 pt，33 对象，0 位图） |
| 成品字节 / sha256 | 337,793 / `65191792dd353b01e9c90e539a9470ae838fdc141722ab9fe2a9e45fbdab9492` |
| 资料卡概念 / 命题 | 32 / 30 |
| 结构图节点 / 边 | 20 / 29 |
| 结构图 PDF / PNG | 76,388 字节（1 页）/ 359,166 字节（2428×1579） |
| `check_delivery.py` | `[ok] 交付完整`，exit 0 |

## 十一、局限与未做项

- 未做 git add/commit/push（任务明令禁止）；未写 RELEASE_REGISTER.csv、未改施工表/统计/清单/其他工程/_meta。
- 未联网逐条外核参考文献与 DOI；只做源 tex ↔ 底本 PDF ↔ aux ↔ 正文 cite 一致性核对（见 04）。
- 未启用译手子代理（本会话委派深度限制）；独立审校由总控派 review03 完成；其余检查为 Lead 自检。
- 成品页数 10 与底本 5 的差异源于单栏中文 A4 版式与目录/脚注，非内容增删；详见 `HANDOFF.md` 已知偏差。
