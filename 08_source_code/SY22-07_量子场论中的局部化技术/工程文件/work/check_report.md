# SY22-07 质量门与实测记录

> 班次：2026-12-22 凌晨（Asia/Shanghai）。对象：SY22-07《量子场论中的局部化技术》，arXiv:1608.02952v5，底本 9 页。
> 执行：worker-07（主控）在本机实跑；Python 为 `C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`（`PYTHONUTF8=1`），xelatex 为 MiKTeX（`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`），渲染用 Artifex `mutool draw`。以下为最终实测原文/摘要，不是预估值。
> 本班未做 git/commit/push，未改施工表、RELEASE_REGISTER、根 `.gitignore`、MANIFEST、stats、inventory；这些由 Lead 负责（见文末）。

## 0. 取题与范围

- 工程根：`D:\数译发布\gitee_shuyi\08_source_code\SY22-07_量子场论中的局部化技术`；另写 `D:\数译发布\gitee_shuyi\03_translations_meta\SY22-07\投稿信息.md`。Lead 已将队列置「进行中」并建好骨架（`source/main.pdf`、`arxiv_src/*`、`work/pages/p001–p009.txt`、`orig_pages/orig_p1–p9.png`、`tools_*.py`、空目录与 `.gitignore`）；本班未动任何其他 SY22/SY02 工程、全局术语表或仓级台账。
- 本班未执行任何 git 命令的写操作（只做过只读 `git check-ignore -v` 核忽略规则）；未 `add/commit/push`、未 stash/reset/checkout。

## 1. 底本与输入核对

| 项 | 实测 |
| --- | --- |
| 底本 PDF | `source/main.pdf`，**287,193 字节**；SHA-256 `7530dd84b4cdfde8356a33257a6a8980500eae72e335f3c8c53e8b245db6eac2`；**9 页**；PDF 页=印刷页；Creator `LaTeX with hyperref package`，Producer `pdfTeX-1.40.12` |
| 源 TeX | `arxiv_src/SU.tex`，**348 行**，18,844 字节，SHA-256 `6e30433cab8271f743ee761f5d354ce801c6acced6a09e4dc8cafd0efc27cfa1`；`\section` 3、`\volcite` 24 次（17 键）、`\footnote` 2、`\includegraphics` 1、`\begin{quote}` 4；无 `\label`、无编号公式、无定理/定义环境、无表格 |
| 其他源 | `authordata.tex` 2,624 字节（20 作者、21 单位；`Silvu S. Pufu`）；`SU.bbl` 3,614 字节（17 个 `\bibitem{ContributionXX}`）；`interrelation.pdf` 25,145 字节（原图）；`SUdef.tex` 6,276 字节；`header.tex` 2,044 字节；`anc/LocQFT.pdf` 5,745,045 字节 |
| 原页文本 | `工程文件/work/pages/p001–p009.txt`（9 个）；原页图 `work/orig_pages/orig_p1–p9.png`（9 个） |
| L4 边界 | `source/`、`arxiv_src/`、`work/src_chunks/`、`work/pages/`、`work/orig_pages/`、`work/pages_png/`、`work/tmp/`、`fulltext*.txt`、`源码/main.aux|log|pdf|fls|out|toc|synctex.gz`、`源码/interrelation.aux|log`、`资料卡/figs/*.aux|log` 均被工程 `.gitignore` 排除（`git check-ignore -v` 实测 tmp 等命中；`源码/interrelation.pdf` **不**命中）。**成品 PDF 仍被根 `.gitignore` 的 `08_source_code/**/成品/*.pdf` 忽略，需 Lead 加例外。** |

## 2. 工作文件与计数（最终）

- `通读笔记.md`：四节（主旨/论证/体裁/阅读顺序）齐，>300 字；mtime 早于全部 `源码/chunks/*.tex`（gate 实测通过「通读早于落笔」）。
- `glossary.tsv`：**78 条数据**，79 行含表头（6 列：英文/中文/等级/依据/首次出现/说明）。
- `definitions.tsv`：**22 条** d01–d22（5 列，全部带来源页/源行）。
- `疑点清单.tsv`：**30 条** y01–y30（12 列，含归因/下一步）：**已解 23 + 存档 7（y04,y05,y06,y07,y08,y09,y11）+ 未解 0**。
- `chunks.json`：**6 块**；`contracts/ch01–ch06.md` 6 张，均含「本块断言清单」、`状态: 已审`、审阅签字「worker-07（SY22-07 主控）2026-12-22」。
- 译注：**11 条** `\zhnote`（ch01 2 / ch02 1 / ch03 2 / ch04 2 / ch05 3 / ch06 1），全部带 `[依据：…]`，无 TODO/待补/待核；原文脚注 **2 条**照译（`\footnote`），编译后脚注 1–13 连续。

| 块 | 源 tex 行 | 底本页 | 成品页（起） | 主题 | 汉字 | 译注 | checkchunks | matheq 行间/行内 |
|---|---:|---|---|---|---:|---:|---|---|
| ch01 | 48–86 | p2 | p2 | §1 前段：范围、30 年/近十年、两年半、两类章节、维数、非线性；原文脚注 1 | 461 | 2 | PASS | 0 / 0 |
| ch02 | 87–114 | p2 | p2 | §1 后段：全卷/arXiv 汇总/单篇引用格式与 4 个 quote | 84 | 1 | PASS | 0 / 0 |
| ch03 | 116–170 | p3–p4 | p3 | §2 开头 + [1]–[4] | 622 | 2 | PASS | 0 / 8 |
| ch04 | 172–243 | p4–p5 | p3–p4 | §2 [5]–[10] | 756 | 2 | PASS | 0 / 18 |
| ch05 | 245–328 | p5–p7 | p4–p5 | §2 [11]–[17] | 1007 | 3 | PASS | 0 / 16 |
| ch06 | 330–337 | p8 | p5–p6 | §3 全卷结构 + 图 + 原文脚注 2 | 76 | 1 | PASS | 0 / 0 |
| **合计** | | | **7 页** | | **3006** | **11** | **6/6 PASS** | **0 / 42** |

- 行内数学 42 个（ch03 8、ch04 18、ch05 16）与源逐字符一致；行间公式 0（源无）；无 label/ref/cite 计数漂移（源用 `\volcite`，逐键保留；导言展开 `\cite` 后成品 [1]–[17]）。
- 源行覆盖：ch01 48–86、ch02 87–114、ch03 116–170、ch04 172–243、ch05 245–328、ch06 330–337；块间行 171、244、329 为源文件空行。§1（行 48–114）、§2（116–328）、§3（330–337）全文与 `\includegraphics` 均覆盖。
- `refs.tex`：17 条 `\bibitem{ContributionXX}` 照 `SU.bbl` 逐字摘录（只加 `\raggedright`、导言 `\providecommand{\href}` 兼容）；不译不纠不删；`\volcite` 24 次：PZ1、PE2、BL2、MO1、DU2、WI3、MA1、PU1、DI1、HO2、ZA1、TA1、RR1、QZ2、MI1、PA1、KL1。

## 3. 静态/流程门实测原文（最终）

### 3.1 契约 + gate

```
$ python 04_playbook/tools/translate_kit.py contract <工程> --check
契约校验: 6 块
  ✓ ch01
  ✓ ch02
  ✓ ch03
  ✓ ch04
  ✓ ch05
  ✓ ch06
  ✓ 全部契约已填已审
(exit 0)

$ python 04_playbook/tools/translate_kit.py gate <工程>
G0 闸门: D:\数译发布\gitee_shuyi\08_source_code\SY22-07_量子场论中的局部化技术
  ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔
(exit 0)
```

### 3.2 逐块/公式审计（最终）

```
$ python 工程文件/work/tools_checkchunks.py -v
PASS ch01  (461 汉字, 2 译注)
PASS ch02  (84 汉字, 1 译注)
PASS ch03  (622 汉字, 2 译注)
PASS ch04  (756 汉字, 2 译注)
PASS ch05  (1007 汉字, 3 译注)
PASS ch06  (76 汉字, 1 译注)

合计：汉字 3006，译注 11，失败项 0
(exit 0)

$ python 工程文件/work/tools_matheq.py -v
PASS ch01  display=0 inline=0
PASS ch02  display=0 inline=0
PASS ch03  display=0 inline=8
PASS ch04  display=0 inline=18
PASS ch05  display=0 inline=16
PASS ch06  display=0 inline=0

合计：行间公式体 0 条，行内数学 42 条；失败 0
(exit 0)
```

### 3.3 translate_kit check（最终）

```
$ python 04_playbook/tools/translate_kit.py check <工程>
检查文件: 6 个 chunk，8,336 字符
环境数: 原文 0 个定理/定义类标记，译文 0 个
  [提示] 译注密度 2.7 条/千字（正常）
路线注: 0 条，缺页码 0 条
译注: 11 条，其中缺来源标记 0 条
术语表条目: 79，未在译文中出现的: 2

全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。
(exit 0)
```

（术语表 79 行含表头；未逐字出现 2 条仅为提示，非失败。译注密度提示为正常；checkchunks 注密度 11/3.006=3.66 条/千字 <5，无偏高提示。）

## 4. xelatex 三遍与视觉抽查（最终）

`tools_finalize.py` 对 `源码/main.tex` 连跑 3 遍，每遍 `exit 0`；最终成品拷入 `成品/SY22-07_量子场论中的局部化技术.pdf`：

```
pass 1 exit 0
pass 2 exit 0
pass 3 exit 0
passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0 underfull_hbox=0 underfull_vbox=0
pdf: …\成品\SY22-07_量子场论中的局部化技术.pdf
bytes: 302270
pages: 7
sha256_16: d61ad96751b6c29c
sha256: d61ad96751b6c29ce310ed2e8153ebb7ef6f18f9d1c59cbb77239e2e87b730de
(finalize exit 0)
```

- **编译过程（真实留痕）**：初次装配 `underfull_hbox=37`（源块段末 `\\` 空行 + p2 长 URL 脚注），经「删除段末 `\\`」「脚注不齐右行」后降 0；又先后修 TOC 溢到 p2（压缩题名页）、chunk 间段落粘连（chunk 末补空行）、注 10 跨页（精简为一行）与去掉源 `\newpage`（§3 正文接 p5、图在 p6）；每次重编三遍并重渲染目检。最终七项全 0，无 Overfull/Underfull/Missing/undefined。
- 渲染：`tools_render.py` 用 `mutool draw -q -r 150`（PyMuPDF 不可用）→ `work/pages_png/p01–p07.png`（1241×1754 px）exit 0；中文、公式、脚注完整（未用会缺 CMap 的 Poppler 判成品）。
- 目检（worker-07）：逐页看 p1–p7。p1：中文题名/英文原题/20 作者（5 行）/21 单位/摘要/关键词/原题题注/目录 4 条（概述 2、各篇贡献 3、全卷结构 5、参考文献 6）；p2：§1 四段 + 4 quote + 脚注 1–4（含原文脚注 1 两 URL）；p3：[1]–[6 开头]、脚注 5–7；p4：[6 续]–[13]、脚注 8–10（注 10 一行在 p4）；p5：[13 续]–[17]、§3 正文、脚注 11–13；p6：图（顶部）+ 文献 [1]–[11]；p7：文献 [12]–[17]。结论：无溢出、缺字、重叠或乱码；图内 17 节点中文清晰、21 边可见。
- 成品页数/哈希以最终 `源码/main.log` 与 `Get-FileHash` 实测：7 页 / 302,270 字节 / `d61ad967…b730de`。`源码/main.toc`：概述 2、各篇贡献 3、全卷结构 5、参考文献 6。

## 5. 主控自审摘要（详见 `reports/审校.md`）

- 抽检 7 页（≥5）：p1 题名/目录；p2 §1；p3 §2 [1]–[6]；p4 [6]–[13]；p5 [13]–[17]+§3；p6 图+文献；p7 文献。
- 逐项：无漏段/漏 quote/漏贡献（17/17）；无错译或语气升格；术语 grep 反例 0（局部化/配分函数/超对称指标/全纯块/F 极大化/面算子/矢量多重态/Wilson 环等）；42 行内数学一致；2 原文脚注+11 译注有据；17 `\volcite` 键/24 次引用与文献一一对应；图逐边核。
- **结论：严重 0；一般 4 项（G01–G04）均已修复关闭、0 遗留；建议 4 项（S01/S02 采纳，S03/S04 保留可选观感）。**
- 独立审校：**未做**（Lead 负责）；本报告不含独立审校结论。

## 6. S3 资料卡、论证地图与结构图实测

### 6.1 TSV / 地图 / 图件实测

| 交付 | 实测 |
| --- | --- |
| `00-速览.md` | 项目表、一句话定位、三条主线、已证/论证/假设、阅读路线、与其它资料卡关系、质量状态齐；数字与成品/报告一致 |
| `01-概念.tsv` | 表头 + **34 条数据**，每行 5 列（术语/英文/首次出现节/底本页码/一句话定义）；页码均为底本 p1–p8（题名 p1、§1 p2、§2 p3–p7、§3 p8）；概念含局部化技术、等变局部化、等变上同调、BVAB/Atiyah–Singer、库仑/Higgs 分支局部化、椭圆亏格、Jeffrey–Kirwan 留数、GW 不变量、Zamolodchikov 度量、刚性超对称、离壳超引力、压扁 $S^4$、矩阵积分、ABJM、自由能、F 定理/F 极大化、复 CS、3d/3d 对应、四维超对称指标、环面 Sasaki–Einstein、全纯块、AGT、三基本多重态、五维局部化、't Hooft 极限、非微扰完备化、六维 $(2,0)$ SCFT、章节关系图等 |
| `02-命题.tsv` | 表头 + **26 条数据** P01–P26 连续，每行 5 列（编号/位置/底本页码/陈述一句/用途）；覆盖摘要、§1、17 贡献（P09–P25）、§3；均为介绍性转述，未升格定理；P12 猜想、P17 量子模性猜想、P22 猜测、P23「支持……想法」、P25「人们相信」保留原文语气 |
| `02-论证地图.md` | **17 节点 N01–N17、21 边 E01–E21**；实线单向 16（E01–E16）+ 虚线双向 5（E17–E21）；每节点/边带底本页与成品页；含「这是什么图不是什么图」「诚实声明」；说明原图 15/16 互换与 N15=Minahan/N16=Pasquetti 订正 |
| `03-条款索引.md` | 节级索引（题名/摘要、§1–§3、文献）；17 Contribution 对照表（编号/键/原题/作者/底本页/成品页/中文主题/tex 行）；§1/§3 条款；**原文脚注 2 个 + 译注 11 条（脚注 1–13）逐条表**；17 节点中文对照（原图标签/中文重绘/地图节点/底本页/成品页）；17 条文献表（作者/题名/arXiv/底本页/成品页/`\volcite` 次数）；成品 7 页/底本 9 页映射；6 块源行/汉字/译注 |
| `04-术语文献勘误.md` | 术语冻结与仓库差异（localization 局部化 vs master 定域化、配分函数、超对称指标、全纯块、F 定理 vs F 理论、Wilson 环 vs line、面算子、矢量多重态、缩短多重态、Cartan/Weyl 拉丁等）；原文拼写/语法表 E01–E16；作者名 Silvu/Silviu/S. Pufu 不一致；原图 15/16 互换；脚注计数 2 vs 任务书 4；参考文献 xx/000 占位与未外核；译注 11/疑点 30（已解 23、存档 7） |
| `figs/结构图.tex` | 5,303 字节；TikZ standalone + ctex Fandol；节点 `(N01)`–`(N17)` **17 个且唯一**；`\draw` **21** 行（实线 16、虚线 `<->` 5），逐行注释 `% E01`–`% E21` **21 个唯一**；脚本解析首末节点与边表比对 `ALL OK True`；17 个节点均含底本页 `\pgtag`；图例、标题、原图编号订正注齐 |
| `figs/结构图.pdf` | **1 页**，**50,334 字节**，SHA-256 `d7baa531009140a471532e68878abf2f016d58af7a7eade6b384477736931bc1`；xelatex 日志 `errors=0 overfull=0 underfull=0 missing=0 warnings=0`，exit 0 |
| `figs/结构图.png` | **4512×2323 px**（`mutool draw -q -r 200`，200 dpi），**545,681 字节**，SHA-256 `8e24d8e2538de96705225f5d943919b0578353c0f25c1d07aa57cd64df198af1`；目检：标题/中文/公式清晰，17 节点无重叠越界，21 边无遮挡，图例与两种线型清楚，节点底本页标注正确 |

- 节点/边脚本核对（`资料卡/figs/结构图.tex`）：`nodes 17 unique 17`；`draws 21 solid 16 dashed 5`；21 条边逐条 `OK`（E01 N07→N08 … E16 N14→N15；E17 N06–N05 … E21 N13–N12），`ALL OK True`；页标 17 个：N08 p4–p5、N07 p4、N04 p3–p4、N09 p5、N06 p4、N03 p3、N05 p4、N01 p3、N02 p3、N10 p5、N13 p6、N14 p6、N17 p7、N11 p5、N12 p5–p6、N16 p6–p7、N15 p6。
- §3 原图中文重绘核对（`源码/interrelation.tex`）：`nodes 17 unique 17`；`draws 21 solid 16 dashed 5`；xelatex exit0，日志 `errors=0 overfull=0 underfull=0 missing=0`；`源码/interrelation.pdf` **1 页，22,563 字节**，SHA-256 `6030ba29403b91b711dc5865382eb0b08e679bd0096be6d66889c69ff67a1a62`；自然页约 36.6cm 宽，正文 `scale=0.4` 后约 14.6cm（<16cm 文本宽），无 Overfull。目检 PNG 预览：17 节点中文清晰、无重叠、21 边与原图一致。
- 两个图差异：`源码/interrelation.pdf` 是原图照排（Pasquetti 15、Minahan 16）；`资料卡/figs/结构图.pdf` 是 S3 地图（按正文订正 N15 Minahan、N16 Pasquetti，节点加底本页、图例与订正注）。拓扑（17 节点/21 边）一致；两者均已实测编译、渲染、目检。
- `资料卡/figs` 最终含 `结构图.tex/.pdf/.png` 与 gitignored 的 `.aux/.log`；无临时 crop/detail 图（临时文件在 `work/tmp/`，被忽略）。

## 7. 交付门与仓规如实记录

```
$ python tools/check_delivery.py "08_source_code/SY22-07_量子场论中的局部化技术"   # 在仓库根执行
== 08_source_code\SY22-07_量子场论中的局部化技术
  [ok] 交付完整
(exit 0)
```

- **`check_delivery` exit 0，`[ok] 交付完整`**（成品/源码/工程文件/资料卡五件套/版权/投稿信息齐；无 error、无 warning 输出）。
- `python tools/check_compliance.py --quiet`（只读，最终）exit 1，唯一违规为**他人存量**：
  `[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`；其余为既有 WARN（如 SY02-92…/SY05-26/SY08-03 标 Release 外链但无直链）。无一条指向 SY22-07。本班未修改该工程或台账。
- 未运行 `make_stats.py --write`、`tools/inventory.py --write`、`tools/build_manifest.py`（均属仓级写操作，本班不碰；由 Lead 处理）。未改施工表、RELEASE_REGISTER、根 `.gitignore`、MANIFEST、stats、inventory。
- **Lead 待补/仓级登记**：① 独立审校（可另派）并回填结论；② 根 `.gitignore` 增加 `!08_source_code/SY22-07_量子场论中的局部化技术/成品/*.pdf`（当前 `git check-ignore` 命中 `成品/*.pdf`，即成品 PDF 暂被忽略；`源码/interrelation.pdf` 不被忽略）；③ 施工表本行状态/完成时间/实测备注；④ `RELEASE_REGISTER.csv` 本行；⑤ MANIFEST、stats、inventory 按仓规更新；⑥ `git add` 本工程 + `03_translations_meta/SY22-07/` + 自己台账行 → commit/合流/双推与 `ls-remote` 核哈希（本班未做，不写未实值）。
- 本班写入范围仅：本工程根下文件（含修改/生成源码、资料卡、工程文件、成品）与 `03_translations_meta/SY22-07/投稿信息.md`。未动其他路径。

## 8. 最终哈希/大小汇总（可复核）

| 文件 | 字节 | SHA-256 |
| --- | ---: | --- |
| `source/main.pdf`（底本 L4） | 287,193 | `7530dd84b4cdfde8356a33257a6a8980500eae72e335f3c8c53e8b245db6eac2` |
| `arxiv_src/SU.tex`（L4） | 18,844 | `6e30433cab8271f743ee761f5d354ce801c6acced6a09e4dc8cafd0efc27cfa1` |
| `成品/SY22-07_量子场论中的局部化技术.pdf` | **302,270** | `d61ad96751b6c29ce310ed2e8153ebb7ef6f18f9d1c59cbb77239e2e87b730de` |
| `源码/interrelation.pdf` | 22,563 | `6030ba29403b91b711dc5865382eb0b08e679bd0096be6d66889c69ff67a1a62` |
| `资料卡/figs/结构图.pdf` | 50,334 | `d7baa531009140a471532e68878abf2f016d58af7a7eade6b384477736931bc1` |
| `资料卡/figs/结构图.png` | 545,681 | `8e24d8e2538de96705225f5d943919b0578353c0f25c1d07aa57cd64df198af1` |

- 工程根下文件总数 97（含 L4/忽略文件）；`源码`：main.tex、refs.tex、interrelation.tex/pdf、chunks/ch01–ch06.tex（6）；`工程文件/work`：通读笔记、glossary、definitions、疑点清单、chunks.json、check_report、contracts 6、tools 7、src_chunks 6、pages 9、orig_pages 9、pages_png 7、tmp 等；`资料卡`：00–04 + figs 3 个交付 + aux/log。
- 最终结论：**本班本地交付完整（S1–S3 + S4 本地文件），check_delivery exit0；差的是 Lead 的独立审校与仓级登记/提交推送，不是本工程内容缺口。**

## 9. Lead 终验回填（2026-12-22）

S1–S4 已全部完成。独立审校 `review07` 初评严重 0、一般 3、建议 5；Lead 已关闭 R07-02、R07-03，并采纳 R07-04/05/06/08 的修订或说明；R07-01（成品 p4 一处指代可再润色）作为不阻断签收的已知文风项留待再版，R07-07 可选润色保留。成品 PDF 未变：**7 页 / 302,270 字节 / SHA-256 `d61ad96751b6c29ce310ed2e8153ebb7ef6f18f9d1c59cbb77239e2e87b730de`**。Lead 独立重跑 gate/check/contract/checkDelivery/checkchunks/matheq 全通过；逐项处置与终验见 `reports/Lead验收记录.md` 及 `reports/独立审校_review07.md`。仓级登记、commit 与推送由 Lead 完成，最终哈希见施工表备注与 git 日志。

Lead 实跑摘要：`gate` exit0、`check` exit0、`contract --check` exit0、`check_delivery` exit0；`tools_checkchunks.py` 6/6 PASS、汉字 3006、译注 11、失败 0；`tools_matheq.py` 行内 42、失败 0；`源码/main.log` errors=0 / Overfull hbox=0 / Overfull vbox=0 / Underfull hbox=0 / Underfull vbox=0 / Missing character=0 / undefined=0；成品 7 页 302,270 字节，SHA-256 同上。资料卡 R07-02/03 已修，R07-04/05/06/08 已采纳；R07-01 为唯一已知可选文风项（不阻断签收）。
