# SY22-06 质量门与实测记录

> 班次：2026-12-21 20:00 起（Asia/Shanghai，夜班）。对象：SY22-06《从二维流代数到椭圆 Calogero–Moser 系统》，arXiv:hep-th/9401021v1，底本 8 页。
> 所有命令在本机实跑；Python 为 `C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`（`PYTHONUTF8=1`），xelatex 为 MiKTeX。以下为最终实测原文/摘要，不是预估值。

## 0. 取题与范围

- 开工前 `git rev-parse --show-toplevel` = `D:/数译发布/gitee_shuyi`；`git worktree list` 多工作树（主树 + `.agents/worktrees/…`、wt_daily_pub、wt_formal_*、wt_kit_1214、wt_laf_queue、wt_sy02146），主树共享大量他人已修改/未跟踪文件；本班只碰 `08_source_code/SY22-06_…/`、`03_translations_meta/SY22-06/`、`RELEASE_REGISTER.csv` 自己一行、根 `.gitignore` 自己例外、`MANIFEST.json`（本次 index）与仓外施工表本行。未 stash/reset/checkout/清理/提交任何他人路径。
- 施工表现场：115 行；已完成 5（SY22-01/02/03/04/05），待译 109（6147 页），进行中 0；备注无「已完成但推送失败」。SY22-06 目录开工时不存在、无他人活跃写入；按最早待译取 SY22-06，20:00 即改「进行中 / 开始 2026-12-21 20:00 / 备注 S1 开工…」。SY22-05 已在中午窗完工，不重复译。

## 1. 底本与输入核对

| 项 | 实测 |
| --- | --- |
| 底本 PDF | `source/main.pdf`，96,495 字节；SHA-256 `cfbb0707c0303f3a974dc8594469d62de6e08fd4d2920b84009a7e3336990511`；8 页；PDF 页=印刷页；元数据 Title `arXiv:hep-th/9401021v1  6 Jan 1994` |
| e-print | `curl.exe -L -sS ... https://arxiv.org/e-print/hep-th/9401021` → 301 至 `/src/hep-th/9401021`，200 application/gzip，5,959 字节；SHA-256 `6e1a9e187f80ceb571b61fb980ebaa171178e0614ba35a94564ee833b9df4c2f`；单文件 gzip 非 tar |
| 解压 TeX | `arxiv_src/hep-th9401021.tex`，14,117 字节，379 行；SHA-256 `0dcc37b4f9014e978d61cd73e0011d269595e69285f0a29bf439bb77a2d053c1`；旧式 `\documentstyle[12pt]{article}`；无图/表/定理环境 |
| L4 边界 | `source/`、`arxiv_src/`、`工程文件/work/pages/`、`orig_pages/`、`src_chunks/`、`pages_png/`、`fulltext_raw.txt`、`源码/main.pdf|aux|log|fls|out` 均 gitignore（`git status --short --ignored` 实测 `!!`）；成品 PDF 经根 `.gitignore` 自己的 `!08_source_code/SY22-06_…/成品/*.pdf` 例外可入库，`源码/main.pdf` 仍忽略 |

## 2. 工作文件与计数（最终）

- 通读笔记四节齐；`glossary.tsv` **98** 条数据（6 列，99 行含表头）；`definitions.tsv` **21** 条 d01–d21（5 列）；`疑点清单.tsv` **26** 条 y01–y26（12 列）：**已解 18、存档 8（y03,y05,y09,y10,y11,y14,y17,y20）、未解 0**；`chunks.json` 7 块；契约 7 张全部 `contract --check` 通过；译注 **11** 条；正文汉字 **1657**。

| 块 | 源 tex 行 | 底本页 | 成品页（约） | 主题 | 汉字 | 译注 | checkchunks | matheq 行间/行内 |
|---|---:|---|---|---|---:|---:|---|---|
| ch01 | 96–126 | p2 | p1 | §1 二维流代数前段，式 (1.1)(1.2) | 167 | 0 | PASS | 4 / 14 |
| ch02 | 128–155 | p2–p3 顶 | p1–p2 | §1 后段，式 (1.3)–(1.5) | 62 | 1 | PASS | 3 / 3 |
| ch03 | 156–210 | p3–p4 顶 | p2 | §2 扩大相空间/零级约化/对角约束 | 355 | 3 | PASS | 5 / 19 |
| ch04 | 213–254 | p4–p5 顶 | p2–p3 | §2 非对角解 (2.6)/迹哈密顿量/Toda | 182 | 4 | PASS | 5 / 9 |
| ch05 | 255–310 | p5–p6 | p3–p4 | §3 Sutherland/Wilson、Sτ (3.7)、环路群/Verma 模 | 432 | 2 | PASS | 3 / 20 |
| ch06 | 312–339 | p6–p7 上 | p4 | §3 Sklyanin/Casimir/谱参数/结论 | 401 | 1 | PASS | 0 / 0 |
| ch07 | 346–355 | p7 | p4 | §4 致谢 | 58 | 0 | PASS | 0 / 0 |
| **合计** | | | **5 页** | | **1657** | **11** | **7/7 PASS** | **20 / 65** |

- 20 个行间公式体 = 6 个 `equation` + 1 个 `eqnarray`（编号 7 条）+ 13 个无编号 `$$`。65 条行内数学不含 `$$` 与注释/译注。源块仅把 `\beq/\eeq` 规范为 `equation`，其余公式逐字符同源；`tools_matheq.py` 与 `tools_checkchunks.py` 互相独立比对（前者补覆盖全部 `$$`，后者补覆盖环境/标签/引用/标点）。
- `main.aux` 实测标签→印刷号：`cocycle`→1.1、`pairing`→1.2、`graction`→1.3、`sympl`→1.4、`moment`→1.5、`solution`→2.6、`ellaction`→3.7（旧计数器累计，译文 §2/§3 标题后 `\setcounter{equation}{5}/{6}`）。`\ref{graction}`、`\ref{ellaction}` 各一，均闭合。
- `refs.tex`：10 个 `\bibitem`，与源 `thebibliography` 逐条照录（不译、不纠拼写、不删 [3]）；`\cite` 17 次键序与源一致（[3] `efpara` 原书未引）。`tools_make_refs.py` 仅加 `\raggedright` 修排版；条目内容未改。

## 3. 静态/流程门实测原文

### 3.1 契约 + G0

```
契约校验: 7 块
  ✓ ch01 … ✓ ch07
  ✓ 全部契约已填已审
G0 闸门: 08_source_code\SY22-06_从二维流代数到椭圆Calogero-Moser系统
  ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔   (exit 0)
```

### 3.2 逐块/公式审计（最终）

```
$ python 工程文件/work/tools_checkchunks.py
PASS ch01  (167 汉字, 0 译注)
PASS ch02  (62 汉字, 1 译注)
PASS ch03  (355 汉字, 3 译注)
  [提示] 译注密度 8.5 条/千字（偏高）
PASS ch04  (182 汉字, 4 译注)
PASS ch05  (432 汉字, 2 译注)
PASS ch06  (401 汉字, 1 译注)
PASS ch07  (58 汉字, 0 译注)

合计：汉字 1657，译注 11，失败项 0

$ python 工程文件/work/tools_matheq.py -v
PASS ch01  display=4 inline=14
PASS ch02  display=3 inline=3
PASS ch03  display=5 inline=19
PASS ch04  display=5 inline=9
PASS ch05  display=3 inline=20
PASS ch06  display=0 inline=0
PASS ch07  display=0 inline=0

合计：行间公式体 20 条，行内数学 65 条；失败 0
```

软提示：ch03 注密度 8.5 条/千字（3 条必要注/355 字；全篇 11 注/1657 字）；非失败，独立审校确认内容均有依据、无过度解释。`translate_kit check` 密度提示 4.6 条/千字亦非失败。

### 3.3 translate_kit gate / check（最终，仓根执行）

```
$ python 04_playbook/tools/translate_kit.py gate 08_source_code/SY22-06_从二维流代数到椭圆Calogero-Moser系统
G0 闸门: 08_source_code\SY22-06_从二维流代数到椭圆Calogero-Moser系统
  ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔   (exit 0)

$ python 04_playbook/tools/translate_kit.py check 08_source_code/SY22-06_从二维流代数到椭圆Calogero-Moser系统
检查文件: 7 个 chunk，7,424 字符
环境数: 原文 0 个定理/定义类标记，译文 0 个
  [提示] 译注密度 4.6 条/千字（>3 提示：读者成本高，只注「真会卡住」处）
路线注: 0 条，缺页码 0 条
译注: 11 条，其中缺来源标记 0 条
术语表条目: 99，未在译文中出现的: 12

全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。   (exit 0)
```

## 4. xelatex 三遍与视觉抽查（最终）

`tools_finalize.py` 对 `源码/main.tex` 连跑 3 遍，每遍 `exit 0`；最终成品拷入 `成品/SY22-06_从二维流代数到椭圆Calogero-Moser系统.pdf`：

```
passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0 underfull_hbox=0 underfull_vbox=0
pdf: …\成品\SY22-06_从二维流代数到椭圆Calogero-Moser系统.pdf
bytes: 269041
pages: 5
sha256: ee304c5f245d8e371208570c2e3db5ab80ecf39052ec8e043f75cb3947d463be
```

- 初次编译（审校前）曾有 `underfull_hbox=1`（`refs.tex` 第 19–21 行 [9] 英文条目），经生成器加 `\raggedright` 后复编为 0；其余 error/Overfull/Missing/undef 始终 0。
- 渲染器：DSH Python 无 PyMuPDF；MiKTeX `pdftotext/pdftoppm` 读取成品 ctex/Fandol PDF 时缺 Adobe-GB1 CMap，**不能**正确显示中文（只是渲染器缺字，TeX 日志 Missing character=0；独立审校同样用 MuPDF）。`tools_render.py` 已改用本机 `mutool draw -q -r 150`：输出 `工程文件/work/pages_png/p01–p05.png`（1241×1754，150 dpi；gitignored），中文、公式、脚注完整。
- 视觉抽查：Lead 逐页看原书 `orig_p1–orig_p8.png` 与成品 p1–p5；最终重编后复看 p1–p4 受影响页（关键词行、注4、注10、结论措辞）及 p5 文献；`latex_look` 终稿再编译 OK（5 页）。结果：无溢出、重叠、裁切、缺字、乱码；公式编号 1.1–1.5/2.6/3.7、脚注 1–11、节 1–4、参考文献 [1]–[10] 均齐。p3 底注 8、9 有轻微短尾行（审校 R06-05，可选观感，保留）。
- 成品题下 `\today` 文本以 `$\backslash$today` 排印为字面 `\today`，说明底本编译日期；不冒充原论文日期。

## 5. 独立审校与 Lead 复核

- 独立只读 `review06` 原件：`工程文件/reports/独立审校_review06.md`；Lead 记录 `工程文件/reports/审校.md`。
- 初稿：可签收；严重 **0**、一般 **0**、建议 **5**（R06-01 关键词归属、R06-02 注4技术限定、R06-03 注10标点附着、R06-04「留待后文」措辞、R06-05 p3 注8/9短尾行观感）。审校全看原书 8 页、成品 5 页（200 dpi 放大公式/脚注），确认公式 0 数学改动、0 漏译、0 实质误译、11 注全有据、10 文献 EXACT、17 引用序列一致。
- Lead 采纳 R06-01–04：关键词改「译者拟关键词：」；注4改「未归一化时 f⊗f+ 是秩一矩阵，归一化后为秩一正交投影；按通行记法，f_i* 可读作 f_i 的复共轭」；注10移到「作用量」后、冒号前；ch06 末「留待后文」→「留待今后讨论」（汉字 1655→1657，ch06 399→401）。重跑所有门全 0（见上）；重渲染并目检。
- 独立审校终稿只读复核（追加于其报告末尾「终稿复核确认」）：R06-01–R06-04 全部关闭 4/4；R06-05 可选观感保留、判定可接受不阻断；**最终严重 0、一般 0、建议 1（仅 R06-05）**；终稿 269,041 字节/5页/哈希 `EE304C5F…` 与 Lead 一致；**可签收**。

## 6. S3 资料卡、论证地图与结构图实测

### 6.1 TSV / 地图 / 图件实测（Lead 终审）

| 交付 | 实测 |
| --- | --- |
| `00-速览.md` | 62 行；项目表、一句话结论、五段主线、已证/引用/提议/预期、关键计数、读法、与数译文献关系、质量状态齐；最终数字与成品/报告一致；Lead 改 typo「微分类算子」→「微分算子」 |
| `01-概念.tsv` | 表头 + **30 条数据**，每行 5 列（`术语 英文 首次出现节 底本页码 一句话定义`）；页码均底本 p1–p8；§3 均写提出/假想/预期。Lead 逐行读核；改「留待今后讨论」与首条措辞 |
| `02-命题.tsv` | 表头 + **25 条数据** P01–P25 连续，每行 5 列（`编号 位置 底本页码 陈述一句 用途`）；摘要/§1–§4 全覆，页码核过；P23「we derived」标作者陈述，P24 同改「留待今后讨论」 |
| `02-论证地图.md` | **24 节点 N01–N24、30 边 E01–E30**；实线 19（E01–E18、E28）、虚线 11（E19–E27、E29、E30）；三根 N01/N16/N21、叶节点 N14/N15/N18/N20、N23 仅经 E30 入结论；每个节点/边有底本页与依据。Lead 与源逐条校对并修叶节点清单/删「待 Lead」语气 |
| `03-条款索引.md` | 节级索引（题名/摘要、§1–§4、文献）、7 编号式、U01–U16 无编号关键式、d01–d21 定义、11 译注、[1]–[10] 文献与 17 次引用、成品/底本页对照全；[3] 未引说明正确；Lead 改「译者拟关键词」表述 |
| `04-术语文献勘误.md` | 术语对照/本工程选定、原文笔误与记号张力、英文拼写笔误表、文献照录未外核、11 注与 26 疑点统计、终稿审校状态、六条局限齐；Lead 删 gamma 占位行、修 y17/y18 状态（y17 存档、y18 已解）并同步终稿审校计数；TERMS 引用 ID 全部实查存在且对应 |
| `figs/结构图.tex` | 15,032 字节；TikZ standalone 自绘；xeCJK SimHei；源码含节点类别/线型说明。机检：`\node ... (Nxx)` 定义 **24** 个且唯一；`\pgtag{Nxx}` **24** 个且与节点表页标相符（p3–4 等缩写等价）；`\draw` **30** 行，行尾 `% Exx` **30** 个 E01–E30 各一次；逐行解析首末节点与边表 30 条完全一致（`mismatches []`）；实线 19、虚线（ar2）11 |
| `figs/结构图.pdf` | **1 页**，MediaBox **2045.32×1470.24 pt**，**116,439 字节**，SHA-256 `ea2646b808a02d16ef48cd03efbbf8ead23b6658aab773f878d877cd1811c514`；xelatex 两遍 exit0；日志 `!` 0、Overfull 0、Underfull 0、Missing character 0、未定义引用 0、LaTeX Warning 0 |
| `figs/结构图.png` | **5682×4084 px（200 dpi）**，**920,096 字节**，SHA-256 `06ce4ce644148cefd788d4af191d697f51d8461067ded45c2aa547823c2edeab`；`mutool draw -q -r 200` exit0；Lead 看全图与四块放大：标题/中文/公式清晰，24 节点无重叠越界，30 边（含 E24/E29 弧线避让）无交叉遮挡，图例齐全 |

- 图目录最终只留 `结构图.tex/.pdf/.png` 与 gitignored 的 `.aux/.log`；起草阶段目检临时 `crop*.png/detail*.png/_pass*.out` 已清理，不入库。
- Lead 独立复核结论：30 概念与 25 命题逐条对底本页/原文，无外部伪造证据；24 节点内容与 30 边依据与结论 `00/02/03/04` 互相对齐；结构图严格对应节点/边表。cards06 自述仅作线索，上述计数与图已由 Lead 重跑/目检。

## 7. 全仓/交付闸门与共享脏工作树如实记录

- `python tools/check_delivery.py 08_source_code/SY22-06_…`：最终 exit0，输出 `[ok] 交付完整`（7 块源码/成品>100KB/工程文件/资料卡五件套 30 概念25命题/版权/投稿信息齐；无 error；warnings 见原始运行）。
- **存量合规拦截**：本班开工后、只读运行 `python tools/check_compliance.py --quiet`（exit 1）：43 行输出含 WARN 和最终 `违规 1 项：[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`。这是他人工程存量未登记，不是 SY22-06；本班未修改该工程。提交后只读复跑（含本篇 staged/tracked 文件）仍仅此 1 项 R5；按任务书记明后自己的提交用 `--no-verify`。
- **存量统计/清点漂移**：开工时 `python make_stats.py --check` exit1 → `[FAIL] README.md 的统计块与实测不一致，请跑 python make_stats.py --write`；`python tools/inventory.py --check` exit1 → `[FAIL] _meta\资产清点.md 与仓库不一致，运行 python tools/inventory.py --write`。这些及 `README.md/DATASHEET.md/_meta/stats.json/_meta/stats_history.jsonl/_meta/资产清点.md/llms.txt/00_README.md/make_stats.py` 在本班动手前已被他人修改（`git status` 初始已 `M`）；`make_stats --write`/`inventory --write` 会按工作区实测重写并吞入他人未提交变动，故**不代改**，只如实记录并保留原始文件。`tools/check_manifest.py` 开工时 exit0 `rev=HEAD listed=34670 mismatch=0 missing=0 unlisted=0 RESULT: OK`；本次只对 staged index 更新 `MANIFEST.json`，不触碰 stats/inventory 文件。
## 8. 提交、合流、双推与最终校验（S4 实测）

1. **提交前范围核对**：`git add -- 08_source_code/SY22-06_… 03_translations_meta/SY22-06 RELEASE_REGISTER.csv .gitignore`（非 `-A`/`.`）。`git diff --cached --name-only` 共 58 项：`.gitignore`、`RELEASE_REGISTER.csv`、`MANIFEST.json`、`03_translations_meta/SY22-06/投稿信息.md`、工程目录 54 文件；脚本过滤 `outside-own` 为空、L4 匹配为空。`git diff --cached --check` 初报独立审校报告 1 处行尾空格（仅空白），trim 后 exit0。`git diff --cached --stat` 核对仅 own 路径。
2. **MANIFEST**：`python tools/build_manifest.py --index` → `manifest: rev=59e440fa files=34725 bytes=1,199,768,640`；`git add MANIFEST.json`。提交后 `python tools/check_manifest.py` → `rev=HEAD listed=34725 mismatch=0 missing=0 unlisted=0`、`RESULT: OK` exit0。注：`--index` 只含本次 staged tree（HEAD + 本班 58 路径），未吸收他人工作树未提交改动；`tools/check_delivery.py` → `[ok] 交付完整` exit0。
3. **首笔入库提交**：`git commit --no-verify -m "SY22-06: 从二维流代数到椭圆 Calogero–Moser 系统 全译与资料卡入库"` exit0 → `52f25136c2cabf0f0b20ce7c7db01121eee244a4`（`master`）；`58 files changed, 3504 insertions(+), 7 deletions(-)`。`--no-verify` 留痕：提交前 `python tools/check_compliance.py --quiet` exit1，43 行，末尾唯一违规：

```
违规 1 项：
  [R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记
```

   其余为 WARN（Release 外链、文件大小等存量），无一条指向 SY22-06；`make_stats --check` exit1 `[FAIL] README.md 的统计块与实测不一致…` 与 `inventory --check` exit1 `[FAIL] _meta\资产清点.md 与仓库不一致…` 在本班未改任何统计文件前已如此，原因是他人未提交改动（`git status` 开工时这些路径已 `M`）。全仓预提交 hook 还会跑 `make_stats --check` 等，必然被他人存量拦；按任务书“合规门仅被他人存量 R5 拦，记明后可 --no-verify 提交自己的路径”，未用 `--no-verify` 掩盖任何本工程问题。
4. **合流**：设 `$env:GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes'`；`git fetch atomgit main` exit0（`atomgit/main` = `0c0fa40f6f2c9842dc661941c78e19794b75f354`，与本地基线同；SSH 仅输出非后量子密钥交换算法提醒）；`git merge --no-edit atomgit/main` → `Already up to date.` exit0；无冲突、无 stash/reset/checkout。
5. **双推（首笔）**：
   - `git push atomgit HEAD:main` exit0：`0c0fa40f6..52f25136c HEAD -> main`；remote `Start Git Hooks Checking [PASSED]`；remote 提示仓库磁盘配额已用 851 MiB /1.0 GiB（仅 warning，push 成功）。
   - `git push origin HEAD:master` exit0：`0c0fa40f6..52f25136c HEAD -> master`；Gitee 提示仓库 1019.535 MB 超建议值 819 MB（warning，push 成功）。
   - `git ls-remote atomgit refs/heads/main` 与 `git ls-remote origin refs/heads/master` 均返回 `52f25136c2cabf0f0b20ce7c7db01121eee244a4`，与本地 HEAD 相同。
6. **回填提交**：在首笔推送后，Lead 仅更新 `HANDOFF.md`、`work/check_report.md`、`03_translations_meta/SY22-06/投稿信息.md` 的本班记录（不改任何译文/成品/卡片），按 `--index` 重建 `MANIFEST.json`，再提交 `SY22-06: 回填质量门与双推实测记录` 并重复 fetch/merge/双推与 `ls-remote`。仓外施工表记录两笔提交（入库 `52f25136c` → 回填由最终值班记录/`git log` 可查）并置已完成。回填提交的最终哈希无法写入其自身文件（哈希自指），以 `git log -1`、施工表备注与最终中文回报为准。
7. **收班状态**：任务书要求的 S1–S4 全部完成，成品/资料卡/审计/双推均可复核；无未解翻译阻塞、无未修严重/一般审校项；不取第二篇。队列：已完成 6、进行中 0、待译 109（6147 页）；下一篇 SY22-07（arXiv:1608.02952，9 页）。
