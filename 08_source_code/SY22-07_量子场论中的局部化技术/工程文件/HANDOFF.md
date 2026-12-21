# SY22-07 HANDOFF（最终交付）

> 2026-12-22 凌晨（Asia/Shanghai）。状态：**S1 翻译、S2 主控自审、S3 资料卡/论证地图/结构图、S4 本地工程文件全部完成**。本班为 worker-07 单主控执行；**未做 git / commit / push，未改施工表、RELEASE_REGISTER、根 `.gitignore`、MANIFEST、stats、inventory**（均留给 Lead）。独立审校 review07 已完成并由 Lead 回填整改/终验；前段为 worker-07 实测记录，最终状态以文首 Lead 回填与 `reports/Lead验收记录.md` 为准。全部门原文/摘要见 `work/check_report.md`，自审见 `reports/审校.md`。

## 一、接题与最终状态

- 任务：Lead 已将 SY22-07 队列置「进行中」并建骨架；本班直接完成 S1→S3 与 S4 本地文件。工程根 `D:\数译发布\gitee_shuyi\08_source_code\SY22-07_量子场论中的局部化技术`；另写 `D:\数译发布\gitee_shuyi\03_translations_meta\SY22-07\投稿信息.md`。
- 底本与题名：Vasily Pestun、Maxim Zabzine 等 20 人，*Localization techniques in quantum field theories*，arXiv:1608.02952v5 [hep-th]，2016-10-13，**9 页**（287,193 字节），专卷导言。中文短题/成品名：**量子场论中的局部化技术**。
- **翻译/制作实测**：底本 9 → 成品 **7 页**（**302,270 字节**；SHA-256 `d61ad96751b6c29ce310ed2e8153ebb7ef6f18f9d1c59cbb77239e2e87b730de`；前 16 位 `d61ad96751b6c29c`）；**6 块**；正文汉字 **3006**（ch01 461 / ch02 84 / ch03 622 / ch04 756 / ch05 1007 / ch06 76）；译注 **11**（全部 `\zhnote`、全部 `[依据：…]`）；原文脚注 **2**（照译，编译后脚注 1–13）；冻结术语表 **78** 条数据行（79 行含表头）；定义 **22** 条 d01–d22；疑点 **30** 条 y01–y30（**已解 23、存档 7：y04,y05,y06,y07,y08,y09,y11、未解 0**）；行内数学 **42**（ch03 8/ch04 18/ch05 16）；行间公式 **0**；图 **1**（§3 原图中文重绘）；参考文献 **17** 条照录（24 次 `\volcite` 调用覆盖 17 唯一键）。
- **S3**：概念卡 **34** 条（`资料卡/01-概念.tsv`，表头+34 行/5 列）；命题卡 **26** 条 P01–P26（`02-命题.tsv`，表头+26 行/5 列）；论证地图 **17 节点 N01–N17 / 21 边 E01–E21**（实线 16 + 虚线双向 5）；条款索引覆盖题名/摘要、§1–§3、17 Contribution、原文脚注 2+译注 11、图 17 节点对照、17 文献、成品页/底本页分列；TikZ `资料卡/figs/结构图.tex`（5,303 字节）→ `结构图.pdf`（**1 页，50,334 字节**，SHA-256 `d7baa531009140a471532e68878abf2f016d58af7a7eade6b384477736931bc1`）→ `结构图.png`（**4512×2323 px，200 dpi**，545,681 字节，SHA-256 `8e24d8e2538de96705225f5d943919b0578353c0f25c1d07aa57cd64df198af1`）；xelatex 日志 `errors=0 overfull=0 underfull=0 missing=0 warnings=0`；图目检无重叠乱码，节点均标底本页。
- **§3 中文重绘图**：`源码/interrelation.tex` → `源码/interrelation.pdf`（**1 页，22,563 字节**，SHA-256 `6030ba29403b91b711dc5865382eb0b08e679bd0096be6d66889c69ff67a1a62`）；xelatex 日志 `errors=0 overfull=0 underfull=0 missing=0`；17 节点/21 边，节点编号照原图（Pasquetti 15/Minahan 16）。
- **S2（主控自审）**：`tools_checkchunks.py -v` **6/6 PASS**（汉字 3006、译注 11、失败 0）；`tools_matheq.py -v` 行内 42 全一致、失败 0；xelatex 三遍每遍 exit0 七项全 0；`translate_kit gate` exit0、`check` exit0、`contract --check` exit0；成品逐页 MuPDF 渲染 p1–p7 并目检。自审：**严重 0；一般 4 项（G01–G04）全部修复关闭、0 遗留；建议 4 项（S01/S02 采纳，S03/S04 保留）**。详见 `reports/审校.md`。**独立审校未做（Lead）**。
- **S4（本地）**：`BRIEF.md`、`STYLE_GUIDE.md`、`HANDOFF.md`、`work/check_report.md`、`版权与署名.md`、`reports/审校.md`、`03_translations_meta/SY22-07/投稿信息.md` 已写；`check_delivery.py` 实测见 `work/check_report.md` §7（若仅余仓级登记，如实记录）。Lead 待补：独立审校、施工表状态/完成时间、RELEASE_REGISTER 行、根 `.gitignore` 的成品 PDF 例外、MANIFEST/stats/inventory、git 提交与推送。

## 二、最终质量门摘要（实测）

- `tools_checkchunks.py -v`：**6/6 PASS**，失败 0，汉字 3006，译注 11；无半角标点/残留标记/缺来源。
- `tools_matheq.py -v`：行间公式体 **0** + 行内数学 **42**，失败 0。
- `translate_kit.py gate`：✓ exit0（G0：通读笔记齐、疑点未解 0、术语/定义已登记、6 契约已审、通读早于落笔）；`check`：全部通过 exit0（6 chunks、8,336 字符、环境 0/0、译注 11 缺来源 0、黑名单 0、悬空引用 0、残留 0；术语表 79 行含表头、未逐字出现 2；译注密度提示 2.7 条/千字正常）；`contract --check` exit0（6 块全 ✓）。
- xelatex（MiKTeX + ctex/Fandol）三遍每遍 exit0：`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；成品 7 页/302,270 字节/sha256 `d61ad967…b730de`。
- 成品逐页 MuPDF（`mutool draw`）渲染 7 页并目检：p1 题名/作者/单位/摘要/关键词/原题题注/目录（4 条全在 p1）；p2 §1 全文+脚注 1–4；p3–p5 §2 [1]–[17]、§3 正文、脚注 5–13；p6 图+文献 [1]–[11]；p7 文献 [12]–[17]。无溢出、缺字、重叠；图中文清晰。
- 结构图与 interrelation 图 xelatex 日志均 0 error/Overfull/Underfull/Missing；结构图 Warning 0。
- `check_delivery.py`、`check_compliance.py` 等仓级门实测原文见 `work/check_report.md` §7。

## 三、重建命令

```powershell
cd "D:/数译发布/gitee_shuyi/08_source_code/SY22-07_量子场论中的局部化技术"
$PY="C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe"
$env:PYTHONUTF8="1"
# 0) 仅本机已有 arxiv_src/SU.tex 等与 source/main.pdf（L4，不入库）
& $PY 工程文件/work/tools_split.py            # 按 chunks.json 切 L4 源块 → work/src_chunks（被忽略）
& $PY 工程文件/work/tools_make_refs.py        # SU.bbl → 源码/refs.tex（17 条照录，只加 raggedright）
& $PY 工程文件/work/tools_build_main.py       # 生成 源码/main.tex
& $PY 工程文件/work/tools_checkchunks.py -v
& $PY 工程文件/work/tools_matheq.py -v
& $PY 工程文件/work/tools_finalize.py         # xelatex 三遍 + 七项统计 + 拷入 成品/
& $PY 工程文件/work/tools_render.py           # 成品逐页 PNG → work/pages_png（mutool，gitignored）
# §3 原图中文重绘（本目录 源码 下）
cd 源码
xelatex -interaction=nonstopmode -halt-on-error interrelation.tex
cd ..
# 资料卡结构图（资料卡/figs 下）
cd 资料卡/figs
xelatex -interaction=nonstopmode -halt-on-error 结构图.tex
mutool draw -q -r 200 -o 结构图.png 结构图.pdf
cd ../..
# 工程门/仓规（在仓库根）
cd "D:/数译发布/gitee_shuyi"
& $PY 04_playbook/tools/translate_kit.py gate  "08_source_code/SY22-07_量子场论中的局部化技术"
& $PY 04_playbook/tools/translate_kit.py check "08_source_code/SY22-07_量子场论中的局部化技术"
& $PY tools/check_delivery.py "08_source_code/SY22-07_量子场论中的局部化技术"
```

注意：`tools_finalize.py` 会覆盖 `源码/main.pdf`（自产编译结果，gitignored），不改 `source/main.pdf`（原底本 L4）；`work/src_chunks`、`pages`、`pages_png`、`orig_pages`、`tmp`、`fulltext*.txt` 均被工程 `.gitignore` 排除。`tools_render.py` 用 PyMuPDF 或回退 `mutool draw`；不要用本机 Poppler `pdftoppm/pdftotext` 判成品中文（缺 Adobe-GB1 CMap，会假缺字）。

## 四、目录与资产

- 根：`.gitignore`（只忽略 L4/中间品/tmp；不忽略 `源码/interrelation.pdf`）、`版权与署名.md`、`成品/SY22-07_量子场论中的局部化技术.pdf`、`源码/{main.tex,refs.tex,interrelation.tex,interrelation.pdf,chunks/ch01–ch06.tex}`。
- 工程文件：`BRIEF.md`、`STYLE_GUIDE.md`、`HANDOFF.md`、`reports/审校.md`；`work/{通读笔记.md,glossary.tsv,definitions.tsv,疑点清单.tsv,chunks.json,check_report.md}`；`work/contracts/ch01–ch06.md`；`work/tools_*.py`（7 个：split,make_refs,build_main,finalize,render,checkchunks,matheq）；`work/src_chunks`、`pages`、`orig_pages`、`pages_png`、`tmp`（L4/临时，忽略）。
- 资料卡：`00-速览.md`、`01-概念.tsv`（34）、`02-命题.tsv`（26）、`02-论证地图.md`（17 节点/21 边）、`03-条款索引.md`、`04-术语文献勘误.md`、`figs/{结构图.tex,结构图.pdf,结构图.png}`（aux/log 忽略）。
- 仓外元信息：`03_translations_meta/SY22-07/投稿信息.md`。
- **入库边界**：`source/`、`arxiv_src/`、`work/src_chunks`、`work/pages`、`work/orig_pages`、`work/pages_png`、`work/tmp`、`fulltext*.txt`、`源码/main.aux|log|pdf|fls|out|toc|synctex.gz`、`源码/interrelation.aux|log`、`资料卡/figs/*.aux|log` 均不入库；无底本 PDF、e-print、逐块原文、页图入库。**成品 PDF 被根 `.gitignore` 的 `08_source_code/**/成品/*.pdf` 忽略，需 Lead 加本工程例外**。

## 五、分块、页与原 PDF 对账

| 块 | 源 tex 行 | 底本页 | 成品页（起） | 内容 | 汉字 | 译注 |
|---|---:|---|---|---|---:|---:|
| ch01 | 48–86 | p2 | p2 | §1 前段：专卷范围、30 年/近十年、两年半、两类章节、维数、非线性；原文脚注 1 | 461 | 2 |
| ch02 | 87–114 | p2 | p2 | §1 后段：全卷/arXiv 汇总/单篇引用格式与 4 个 quote | 84 | 1 |
| ch03 | 116–170 | p3–p4 | p3 | §2 开头 + [1] PZ、[2] PE、[3] BL、[4] MO | 622 | 2 |
| ch04 | 172–243 | p4–p5 | p3–p4 | [5] DU、[6] WI、[7] MA、[8] PU、[9] DI、[10] HO | 756 | 2 |
| ch05 | 245–328 | p5–p7 | p4–p5 | [11] ZA、[12] TA、[13] RR、[14] QZ、[15] MI、[16] PA、[17] KL | 1007 | 3 |
| ch06 | 330–337 | p8 | p5（正文）–p6（图） | §3 全卷结构、关系图、原文脚注 2 | 76 | 1 |
| 合计 | | | 7 页 | | **3006** | **11** |

- 成品页：p1 题名页（含目录）；p2 §1；p3 [1]–[6 开头]；p4 [6 续]–[13]；p5 [13 续]–[17]、§3 正文；p6 图 + 文献 [1]–[11]；p7 文献 [12]–[17]。底本页：p1 题名/摘要/目录；p2 §1；p3–p7 §2；p8 §3+图；p8–p9 文献。

## 六、已知偏差与遗留

- 底本 9 页（amsart 单栏）→ 成品 7 页（A4 中文 article）：版式差异非增删；成品多出关键词（译者拟）与原题题注（明示非底本字段）。
- §3 原图 15/16 编号互换（原图 Pasquetti 15/Minahan 16；正文 [15] Minahan、[16] Pasquetti）：`源码/interrelation.pdf` 照原图重绘并在 ch06 译注 13 说明；`资料卡/figs/结构图.pdf` 与 `02-论证地图.md` 按正文订正（N15 Minahan、N16 Pasquetti）。原文拼写/语法小瑕（exampe、sublagebra、superymmetric、One of the major application、This analysis support、The chapters finishes）、作者名 Silvu S. Pufu（作者表）vs Silviu Pufu（[8]）vs S. Pufu（bbl）、bbl 的 `xx`/`000` 占位、Morrison 条无卷期占位，均照原记录不改。
- 任务书提「4 个原文脚注」，实测 `SU.tex` 只有 2 个 `\footnote`（p2、p8）；已按实测登记（`03-条款索引.md` §3.1、`04-术语文献勘误.md` §四、疑点 y12），不虚报。
- 文献未外部核验（未联网）；17 条照录，`\volcite` 24 次/17 键。
- 排版可选观感（未处理、不影响硬门）：部分拉丁作者名在行末按 LaTeX 规则断词（如 p3 Du-mitrescu、p4 Raza-mat）；p7 只有文献 [12]–[17]、末页大半空白。均无溢出/缺字/重叠。
- 无未解翻译阻塞；未解疑点 0。
- 结构性排版决定（均已在自审记录）：删除源块段末 `\\`（仅强制换行）→ 消 Underfull；导言脚注不齐右行 → 消 URL Underfull；题名页压缩（作者 5 行、单位 8.4/9.9pt、关键词与原题题注 `\small`）→ 目录留 p1；去掉源 §3 前 `\newpage`（仅分页命令）→ §3 正文接 p5、图在 p6；注 10 精简为一行 → 不再跨页。以上均未改正文文字/数学；如 Lead 不认可，可回退相应排版并从 `check_report.md` 复跑门。
- **仓级未做（Lead）**：独立审校、施工表状态/完成时间、RELEASE_REGISTER 本行、根 `.gitignore` 成品 PDF 例外、MANIFEST/stats/inventory、git 提交/合流/双推。本班未运行任何写仓级文件的命令（除写 `03_translations_meta/SY22-07/投稿信息.md` 与工程内文件）。

## 七、分工

- worker-07（主控）：读任务书/样板/playbook 要点；通读；术语/定义/疑点/契约；翻译 ch01–ch06；工具、拼装、编译、渲染；资料卡 00–04、论证地图、结构图；版权/BRIEF/STYLE/HANDOFF/check_report/投稿信息；自审。
- Lead：建骨架、置队列进行中；独立审校（可另派）；仓级登记、提交与推送；最终验收。

## Lead 终验回填（2026-12-22）

S1–S4 已全部完成。独立审校 `review07` 初评严重 0、一般 3、建议 5；Lead 已关闭 R07-02、R07-03，并采纳 R07-04/05/06/08 的修订或说明；R07-01（成品 p4 一处指代可再润色）作为不阻断签收的已知文风项留待再版，R07-07 可选润色保留。成品 PDF 未变：**7 页 / 302,270 字节 / SHA-256 `d61ad96751b6c29ce310ed2e8153ebb7ef6f18f9d1c59cbb77239e2e87b730de`**。Lead 独立重跑 gate/check/contract/checkDelivery/checkchunks/matheq 全通过；逐项处置与终验见 `reports/Lead验收记录.md` 及 `reports/独立审校_review07.md`。仓级登记、commit 与推送由 Lead 完成，最终哈希见施工表备注与 git 日志。
