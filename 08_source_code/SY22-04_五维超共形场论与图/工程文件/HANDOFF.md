# SY22-04 交接（HANDOFF）

## 状态

**S1、S2、S3 全部完成，可交付总控登记/发布。** 底本 arXiv:1906.11820v2 **6 页** → 成品 **10 页**；8 块全译并通过逐块自查、公式审计、`translate_kit.py gate` 与 `check`、xelatex 硬门、独立审校 review04 与修订复核。资料卡 00–04、论证地图、TikZ 结构图（PDF/PNG）齐备。本工程未做任何 git 操作；未改施工表、RELEASE_REGISTER、全仓统计/inventory、全局术语表、其他工程或 `_meta`；唯一工程外写入为总控另派的 review04 报告（在 `D:\数译发布\_p2022_work\review\`，非 Lead 写）。

- 日期：2026-12-21（Asia/Shanghai）
- 工程：`D:\数译发布\gitee_shuyi\08_source_code\SY22-04_五维超共形场论与图`
- 子代理：**Lead 未派子代理**（会话委派深度 0，不能调用 subagent）；**总控另派 1 名只读独立审校 review04**，其报告与修订记录见 `工程文件/reports/审校.md`。Lead 本人完成翻译、自查、装配、审校意见修订与 S3。

## 成品

- 路径：`成品/SY22-04_五维超共形场论与图.pdf`
- 页数：**10**
- 字节：**394,493**
- sha256 前 16 位：**`14dd26d7c4c6452c`**
- sha256：`14dd26d7c4c6452c8e963b2558085b8a20ae7e08fd4f9f74cb5a927efe6ca454`
- 编译：xelatex（MiKTeX，`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`）三遍，每遍 exit 0
  - `errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`
  - 日志仅 1 条继承底本源文的 `Package amsmath Warning: Foreign command \over`（源 `m\over 2` 写法；不阻断）；无 `Float too large`、无 `LaTeX Warning`、无 Overfull/Underfull。
- 公式编号 **1–16**（全部 16 个编号公式）；图 **1–2**；参考文献 **[1]–[28]**。
- 成品页映射（供资料卡/总控核对）：§I p1、§II p2、§III p3、§IV p3、§V p7、§VI p8、致谢 p9、参考文献 p9–p10；图 1 p4、图 2 p6；式 (1) p2、(2)(3)(4) p3、(5)(6) p5、(7)(8)(9)(10)(11) p7、(12)(13)(14)(15) p8、(16) p9。

## 质检

```
gate  → G0 闸门: D:\数译发布\gitee_shuyi\08_source_code\SY22-04_五维超共形场论与图
        ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔
        exit 0

check → 检查文件: 8 个 chunk，15,092 字符
        环境数: 原文 0 个定理/定义类标记，译文 0 个
        [提示] 译注密度 4.5 条/千字（>3 提示：读者成本高，只注「真会卡住」处）
        路线注: 0 条，缺页码 0 条
        译注: 22 条，其中缺来源标记 0 条
        术语表条目: 67，未在译文中出现的: 15
        全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。
        exit 0
```

逐块自制检查（`工程文件/work/tools_checkchunks.py -v`）：**8/8 PASS**，合计汉字 **2,991**，译注 **22** 条：

| 块 | 内容（底本页） | 源 tex 行 | 汉字 | 译注 | 检查 |
| --- | --- | --- | ---: | ---: | --- |
| ch01 | §I 引言（p1–p2） | 91–170 | 996 | 3 | PASS |
| ch02 | §II 从图得到 SCFT（p2） | 172–228 | 554 | 3 | PASS |
| ch03 | §III 秩一理论（p2–p3） | 230–255 | 199 | 3 | PASS |
| ch04 | §IV 开头至图 2（p2–p4） | 258–284 | 254 | 2 | PASS |
| ch05 | §IV 余下（式 (6)–(9)，p3–p4） | 286–353 | 377 | 3 | PASS |
| ch06 | §V $(E_6,E_6)$ CM（p5） | 355–405 | 248 | 2 | PASS |
| ch07 | §VI BPS 态（p5） | 407–451 | 267 | 3 | PASS |
| ch08 | 致谢（p5–p6） | 453–467 | 96 | 3 | PASS |

- `tools_matheq.py -v`（Lead 自制，补 `\be...\ee` 自定义宏）：**行间/宏公式体 16 条、行内数学 113 条，全部与源一致，失败 0**。
- `translate_kit check` 的「术语表条目 67，未出现 15」：67 为 glossary.tsv 非空行数（含表头，数据 66 条）；15 条是表头词条的变体/全称（如 `5d superconformal field theory (5d SCFT)`、`Combined Fiber Diagram (CFD)`、`descendant CFD / descendant SCFT`、`marked vertex / unmarked vertex`、`Chern–Simons level` 等）未以逐字形式出现在译文中（正文用了简称 CFD、中文「组合纤维图」等），属登记冗余，不阻断，不删。
- `python tools/check_delivery.py 08_source_code/SY22-04_五维超共形场论与图`：**PASS / 0 error**（实测输出见 `工程文件/work/check_report.md`）。
- `card_spec_check.py` 是 `datasets/*.json` 资料卡的校验器，本工程按样板交 00–04 的 md/tsv 卡（非 JSON schema），不适用；本工程自做 TSV 列数校验：`01-概念.tsv` 29 数据行 5 列、`02-命题.tsv` 18 数据行 5 列，全部合法。
- 目检（PyMuPDF 渲染 120 dpi，`工程文件/work/pages_png/` 已 gitignore、交付前删除）：p1 首页（题名/作者/单位/摘要/关键词/§I）、p2 §II、p3 §III+式 (2)(3)(4)、p4 图 1、p5 §IV+式 (5)(6)+修订后脚注、p6 图 2、p7 §V+式 (7)–(11)+修订后脚注 17、p8 式 (12)–(15)、p9 式 (16)+致谢+参考文献起、p10 参考文献末。全部页面看过，无缺字/溢出/断图。
- 结构图：`资料卡/figs/结构图.tex` 经 xelatex（xeCJK SimHei）编译 1 页无警告；`结构图.png` 3421×2403 px，200 dpi；18 节点 N01–N18、24 边 E01–E24 与 `02-论证地图.md` 逐条对应（已目检无重叠、无截断）。

## 独立审校（review04）与修订

- 独立审校报告：`D:\数译发布\_p2022_work\review\review04_report.md`（2026-12-21 01:30:02，核心快照 01:24:57；不随本工程入库）。本工程留档：`工程文件/reports/审校.md`。
- 问题：核心 8 块严重 **1**、一般 **1**、建议 **1**；外围参考文献显示建议 **1**；疑似 0。经 Lead 逐条修订并重新编译复核，**严重 0、一般 0**；建议与外围建议均已采纳。
  - **S1（严重）** ch06 式 (11) 译注把竖直链误述为「顶部 `[2]` 直接接 $SU(3)_0$、$SU(2)$ 也直接接 $SU(3)_0$」的叉形。实际 `\overset` 的 array 自上而下 `[2]`、`|`、`SU(2)`、`|` 叠在 $SU(3)_0$ 上，只有一条链 $SU(3)_0$–$SU(2)$–$[2]$，顶部 `[2]` 接在竖直 $SU(2)$ 上。**已改正 ch06 译注**（并同步 `definitions.tsv` d28、`疑点清单.tsv` y24、`contracts/ch06.md`、`02-命题.tsv` P15）；式 (11) 主式照录未动；渲染 p7 脚注 17 目检确认。
  - **G1（一般）** ch05 式 (6) 译注把列布局说反。实际左列只放 $\kappa$ 三支；右列花括号内每行先写 $G_F$，同行右侧才是 $m$ 条件。**已改正 ch05 译注**；主式未动；渲染 p5 脚注 14 目检确认。
  - **P1（建议）** ch04 式 (5) 译注把下标类型并列含混：已写明 $SU(k-2)_\kappa$ 的 $\kappa$ 是 Chern–Simons 能级（此处 0），$Sp(k-3)_0$、$Sp(k-3)_\pi$ 的下标是离散 θ 角 $0,\pi$，不是 CS 能级；渲染 p5 脚注 12 复核。
  - **B1（外围建议）** refs 显示层：已用 `\renewcommand{\natexlab}[1]{}` 隐藏年份消歧后缀、`\unskip` 去句点前空格；实测成品文本 `2019a/b/c`、`2018a/b`、`[hep-th] .`、`appear .` 均 0 处，`(2019)` 5 处、`(2018)` 6 处与底本 PDF 一致；并去掉重复 `\makeatletter`。
  - O1/O2（可选文字）：ch01「一律」改「一般」，统一「规范理论描述」，ch05「更纯组合地」改「完全以组合方式」，ch01 一句改顺；不改数学。
- 独立审校确认：除上述外，主译文无漏段、无公式错、无引用/图环境错、无术语误用；摘要/致谢/参考文献完整；详细通过项与 evidence 见 `reports/审校.md`。

## 目录结构（发布相关）

- `源码/main.tex`：`tools_build_main.py` 生成；article 11pt A4 + ctex(Fandol) + geometry 2.5cm + hyperref + newunicodechar；`\thesection=\Roman{section}`；`\zhnote` 蓝色脚注；源记号宏第 30–53 行逐字抽取；题名/作者/单位/摘要/关键词与 arXiv 元信息直接写入。
- `源码/chunks/ch01–ch08.tex`：8 块译文（22 条 `\zhnote`）。
- `源码/refs.tex`：28 条参考文献照录（`tools_make_refs.py` 生成；数字编号显示层）。
- `源码/figures/`：6 个图 PDF（原样拷自 `arxiv_src/`）。
- `成品/`、`版权与署名.md`、`工程文件/{BRIEF.md,HANDOFF.md,STYLE_GUIDE.md,reports/审校.md,work/}`。
- `资料卡/{00-速览.md,01-概念.tsv,02-命题.tsv,03-条款索引.md,04-术语文献勘误.md,02-论证地图.md,figs/结构图.tex,figs/结构图.pdf,figs/结构图.png}`。
- 工程外：`03_translations_meta/SY22-04/投稿信息.md`（本次唯一获准的工程外写入）。

## 重建命令

```bash
cd "D:/数译发布/gitee_shuyi/08_source_code/SY22-04_五维超共形场论与图"
PY="C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe"
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8

# 0) 首次：解包原件（本机已有 arxiv_src；源包 src.tar.gz 在 arxiv_src/）
#    tar -xzf arxiv_src/src.tar.gz -C arxiv_src
#    figures 由 arxiv_src/*.pdf 拷入 源码/figures/

# 1) 三表/契约/源块/译文已在工程内；按需重生源块
"$PY" 工程文件/work/tools_split.py
"$PY" 工程文件/work/tools_checkchunks.py -v
"$PY" 工程文件/work/tools_matheq.py -v

# 2) 生成 refs.tex 与 main.tex，再三遍 xelatex + 统计 + 拷成品
"$PY" 工程文件/work/tools_make_refs.py
"$PY" 工程文件/work/tools_build_main.py
"$PY" 工程文件/work/tools_finalize.py
"$PY" 工程文件/work/tools_render.py        # 可选：成品逐页 PNG 到 work/pages_png/（gitignored）

# 3) 资料卡结构图
cd 资料卡/figs
"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex" -interaction=nonstopmode 结构图.tex
# PNG：PyMuPDF 以 200 dpi 渲染 结构图.pdf -> 结构图.png

# 4) 闸门（在仓库根执行）
cd "D:/数译发布/gitee_shuyi"
"$PY" 04_playbook/tools/translate_kit.py gate  "08_source_code/SY22-04_五维超共形场论与图"
"$PY" 04_playbook/tools/translate_kit.py check "08_source_code/SY22-04_五维超共形场论与图"
"$PY" tools/check_delivery.py "08_source_code/SY22-04_五维超共形场论与图"
```

- 单块自查：`python 工程文件/work/tools_checkchunks.py ch07 -v`；公式审计：`tools_matheq.py -v`。
- 注意：`tools_checkchunks.py` 已适配本工程（默认块列表读 `chunks.json`；比对时屏蔽 `\text/\mbox/\hbox` 内人话；`\cite/\ref` 参数折叠空白后比多重集），不是样板原件，样板未改。

## 已知偏差（均有理由，未擅改数学）

1. **版式**：底本 revtex4-1 双栏 PRL 6 页 → 成品 article+ctex(Fandol) A4 单栏 10 页。节号仍罗马 I–VI，公式/图/文献编号一致。此为任务书允许的「中文可读版」。
2. **图件版式微调（内容未改）**：图 1 `\includegraphics*[height=.5\textheight]`→`[height=.78\textheight]` 并加 `\centering`（A4 单栏下可读；作为 [p] 浮体独占 p4，居中）；图 2 `[height=.919\textheight]`→`[height=.90\textheight]`（消 `Float too large by 1.94pt` 警告）。文件名、星号/非星号、其余式 (2)(3)(4)(10) 的选项未改。两处均为矢量缩放，比例保持。
3. **图内英文/数学标签未译、未重排**：6 个图 PDF 为矢量文字，但按任务书「原则上保留原图不改数学标注」，原样保留 INCLUDING 图 1 的节点与 `G_F=E_8`、`E7`、`SO(10)` 等及图 2 数百个标签；仅图注译中文。图 2 为底本横向整页图（`/Rotate 270`），成品中方向与底本 p4 一致（侧转阅读），不是本工程引入的旋转。详见 `资料卡/04-术语文献勘误.md` 第四节。
4. **参考文献显示层**（不改条目文字）：REVTeX `\bibitem[作者-年标签]{key}`→`\bibitem{key}`（article 数字编号）；`\natexlab` 的 a/b/c 后缀不显示（底本数字 PDF 也不显示）；`\unskip` 去句点前空格；`\href@noop` 重新定义使无 DOI 条目不再出现 "noop"（如 [4][8][9][13][27] 的年份）；`\raggedright` 用于参考文献消 Underfull。28 条条目正文与源逐 token 相同（review04 核过），年份数字未改。
5. **源文拼写/语法**：`an renormalization group`（p1）、`ommited`（p2）、`as discussed anon`（p2）、`Giving mass ..., populates`（p3）等为原文问题，中译按语义处理，登记于 `疑点清单.tsv` y13–y16 与 `04-术语文献勘误.md`；不改原文源。`ommited` 等中文无痕，未加注。
6. **DOE 编号 `DE-SC0013528Y`**（p6 源 459 行）：照录并加 ch08 脚注 22；疑点 y26。
7. **$Sp(k-3)$ 计数口径**（p3 源 316–321 行）：原文「最低两个纯 $Sp$；$2k$ 个有对偶 $SU(k-2)$ 描述；唯一纯 $Sp(k-3)_0$」按字面有表面重叠；译文**照原文不改数字**，ch05 脚注 15 与疑点 y18（存档）说明「可能把纯 $Sp(k-3)_\pi$ 也计入有 $SU$ 对偶的 $2k$ 个」。未获作者后续澄清，不阻塞交付。
8. **θ 字形**：成品正文写「θ 角」（源为 `theta angle` 的英文词，公式里用 $\theta$）；前导区 `\newunicodechar{θ}{\ensuremath{\theta}}` 仅解决 Latin Modern 文本字体无 θ 字形的问题（初编译 `Missing character` 4 处已清零）；不改数学。
9. **英文保留**：人名、基金、机构、会议、期刊名、arXiv、基金编号、图内标签、参考文献均为有意保留；`Chern--Simons` 等连字号按源文排版。
10. **译注的补充**：22 条 `\zhnote` 中解释性内容（如 `$R_n$` 两分量是 $SO(4)\cong SU(2)\times SU(2)$ 指标、$n$ 是模空间维数不是洛伦兹自旋、$F_i$ 是标记曲线、$Sp$ 计数口径）为译者按原文/标准记号所加，均带 `[译者按]`/`[来源]`，不改原文数学；如发布需可统一删除 `\zhnote`。
11. **`\hbox{SCFT 味对称性 $G_F$}`**（式 (6) 表头）：源 `\hbox{SCFT Flavor Symmetry $G_F$}` 的人话已译；`$G_F$` 与表体数学未改。这是行间公式中唯一翻译的人话。
12. **原文脚注**：两个脚注均保留：单边情形（含 `\cite{ALLSWPartI}`）与补充材料链接（URL 原样 `https://people.maths.ox.ac.uk/schafernamek/CFD/`，成品可点）。原文无脚注编号的「附录/补充材料」正文只在 §IV、§V 处提及，无遗漏。

## 遗留与下一步

- **待总控**：按总控分工，由总控把 SY22-04 写入 `RELEASE_REGISTER.csv`/施工表「已完成」并统一 git add/commit/push；本工程未跑任何 git 命令，也未改这些仓库级台账/统计。若总控需要统计：本工程仅新增 `08_source_code/SY22-04_五维超共形场论与图/`、`03_translations_meta/SY22-04/投稿信息.md`；未触碰其他路径。
- **残留**：无未解疑点；y18 $Sp$ 计数口径为「存档（照原文）」，若日后拿到作者澄清可在 04-勘误/译注更新（不涉数学公式）。`check` 的译注密度提示（4.5 条/千字）为提示非失败；22 条注均对应真实易错点（独立审校亦检验了全部 22 条）。`check` 的 15 条术语未逐字出现为变体/全称，不删。
- **建议**：发布时建议同时附 `资料卡/02-论证地图.md` 与 `资料卡/figs/结构图.pdf`，便于读者先看 CFD 框架图；若发布平台支持 href，图 2 为横向页，可提示侧转阅读。
- **L4**：`source/`、`arxiv_src/`（含 `src.tar.gz` 与解包的 tex、图 PDF）已由原有规则 gitignore；本工程在原 `.gitignore` 末尾**追加**了 `工程文件/work/pages/`、`pages.json`、`fulltext.txt`、`src_chunks/`、`__pycache__/`、`资料卡/figs/*.aux`、`资料卡/figs/*.log` 的排除（原有 L4 规则原样保留，未删改）。临时页图 `工程文件/work/pages_png/` 已删除；临时 `_*.txt`/`_check_raw.md`、`结构图.aux/log` 已删除。`source/main.pdf`、`arxiv_src/` 仅本机保留，不入库。
- **不要把 `source/`、`arxiv_src/`、`src.tar.gz` 推入仓库**；工程根 `.gitignore` 现有规则已覆盖它们及原始抽取文本/逐块英文源（L4 派生）。
