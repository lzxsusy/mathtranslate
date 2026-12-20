# SY22-03 交接（HANDOFF）

## 状态（2026-12-21，最终）

**S1 翻译：完成；S2 校对：完成；S3 资料卡与导图：完成。** S4（RELEASE_REGISTER、施工表、统计清单、git 提交推送）不在本会话可写范围，由总控统一办理。工程内无未完成的 S1–S3 项。

- 底本 **5 页** → 成品 **10 页**；8 块全译（源 tex 第 64–437 行）；21 个编号公式、1 幅图、14 条参考文献照录、24 条译注。
- 委派说明：本会话的系统提示委派深度为 1/1（`remaining levels 0`），不能再调用 `subagent`；因此**本主控未派任何译手或审校子代理**，8 块译文与资料卡由 paper03 本人直接完成。**独立只读审校 review03 由总控另行派发**（只读，对照源 tex/PDF/现成页图，不看译手自述），报告副本与 Lead 逐条处理记录见 `工程文件/reports/审校.md`。合计外部子代理 1 个（review03，独立审校），本主控派发 0 个。

## 成品

- 路径：`成品/SY22-03_从q形变二维Yang-Mills到四维超共形指数.pdf`
- 页数：**10**（p1 题名/摘要，p2 目录，p3–p9 正文，p9–p10 参考文献）
- 字节：**337,793**
- sha256：`65191792dd353b01e9c90e539a9470ae838fdc141722ab9fe2a9e45fbdab9492`
- 编译：xelatex（MiKTeX，`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`）三遍，每遍 exit 0
  - `errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0 underfull_hbox=0 underfull_vbox=0`，hyperref warning=0
  - 编号公式 **1–21** 连续，与底本 21 个编号公式一一对应；aux：label index→(2)、letterpart→(3)、following→(7)、su2norm→(10)、conjecture→沿用计数器 21 但该行 `\nonumber` 无编号（原文未 `\ref`）、YT→图 1；`\bibcite` 14。
  - 版式：article 11pt + ctex Fandol 单栏、A4、2.5 cm 边距、fleqn、行距 1.15；目录单独起页。最终页分布：题名/摘要 p1；目录 p2；§1 p3–p4；§2 p5；§3 p5–p7（§3.1 p6、§3.2 p6–p7）；§4 p7–p9；图 1 p8；§5/致谢 p9；参考文献 p9–p10。式 (1)–(5) p3；(6)–(9) p4；(10)–(13) p5；(14)–(18) p6；(19)–(20) p7；(21) p8。

## 质检（最终实测）

```
gate  → G0 闸门: … ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔   (exit 0)

check → 检查文件: 8 个 chunk，17,543 字符
        环境数: 原文 0 个定理/定义类标记，译文 0 个
        [提示] 译注密度 5.0 条/千字（>3 提示：读者成本高，只注「真会卡住」处）
        路线注: 0 条，缺页码 0 条
        译注: 24 条，其中缺来源标记 0 条
        术语表条目: 92，未在译文中出现的: 12
        全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。   (exit 0)
```

说明：`check` 的「92/12」与「密度 5.0」都是提示而非失败——92 含表头 1 行（数据 91）；12 条未命中 = 表头自身 1 条＋11 条词形／数学模式差异（逐条见 `资料卡/04-术语文献勘误.md` §一）；短快报 24 条译注均按契约，密度偏高但每条对应真实易卡点。

逐块自制检查（`工程文件/work/tools_checkchunks.py`，已增强为在审计副本中把 `\be/\ee` 展开成 eqnarray 后核对环境与公式）：**8/8 PASS，失败 0**。汉字为脚本口径（含每块首行注释）：704/764/396/457/283/594/570/554，合计 4,322；去首行注释后含译注 4,241，其中正文（不含译注）3,057、译注汉字 1,184。

| 块 | 源 tex 行 | 底本页 | 成品页 | 汉字(去注释,含译注) | 译注 | 检查 |
|---|---:|---|---|---:|---:|---|
| ch01 | 64–128 | p1 | p3 | 697 | 3 | PASS |
| ch02 | 129–179 | p1–p2 | p4 | 757 | 3 | PASS |
| ch03 | 181–226 | p2 | p5 | 389 | 3 | PASS |
| ch04 | 228–271 | p2–p3 | p5–p6 | 450 | 3 | PASS |
| ch05 | 272–299 | p3 | p6–p7 | 276 | 3 | PASS |
| ch06 | 302–365 | p3–p4 | p7–p8 | 562 | 3 | PASS |
| ch07 | 366–403 | p4 | p8–p9 | 563 | 3 | PASS |
| ch08 | 406–437 | p4–p5 | p9 | 547 | 3 | PASS |

（上表「成品页」按源行范围粗分；精确到式／注的成品页见 `资料卡/03-条款索引.md`。）

另两项 Lead 自制审计：

- `tools_matheq.py`（已增强：审计副本展开 `\be…\ee`）：**239 条公式片段**（正文行内 208 + 行间环境 31）去空白后与源逐条一致，**0 缺失 0 多出**。R-01 修正前加强版会报 ch07 一处差异；修正后通过。审校 review03 独立复核 208 行内式与 31 行间环境，结论一致（行内多重集 8/8、行间 31/31）。
- `tools_langcheck.py`：8/8 OK（翻译腔病灶 0、超长句 0、未译英文残留 0）。
- 译注长度：24 条内容原始字符数（含 LaTeX 标记、不含外层 `\zhnote{}`）95–158，**0 条超 160**。
- 目检：修订后渲染并逐页查看成品 p1–p10（题名/摘要、目录、§1–§5、图 1 页、参考文献页）；无溢出／缺字／孤立脚注标号；图 1 为矢量、标签完整。
- 交付完整性：`python tools/check_delivery.py <工程>` 结果见 `工程文件/work/check_report.md`。

## 独立审校（review03）与处理

- 报告副本：`工程文件/reports/审校.md`（章节一至六为 review03 原文，第七节为 Lead 处理记录）。
- 结论：**严重 0；一般 3；建议 3**。核心：208 行内式 + 31 行间环境逐 token 比对；仅 ch07 E7 长式一处 `1-q^{n}` 被写成 `1-q^n`（等价）；摘要与参考文献补充审读无误；图 1 转换矢量标签齐；参考文献去布局命令后 101 行逐行一致。
- 逐条采纳（全修）：
  - R-01（一般）：`ch07.tex` E7 分母指数回补源文冗余花括号 `1-q^{n}`；渲染不变。
  - R-02（一般）：`ch08.tex` 第 1 条译注不再称摘要写 conjecture；改为「正文多处写 conjecture，讨论用 compelling evidence，摘要沿用较强的 identify/evaluate；译文照原文保留各自语气」。摘要主译文未降格。
  - R-03（一般）：`ch07.tex` 第 2 条译注收紧为「一般（generic）穿刺点未给归一化通式，只以 E7 为例；U(1) 穿刺点的 331 与 NN1 公式显式给了前因子」。
  - R-04（建议）：`ch03.tex` 第 1 条译注删去作者动机归因，改为「按此定义可直接核对后文 $[n]_q=\chi_n(q^{1/2})$」。
  - R-05（建议）：12 条超 160 字符译注全部压缩；复测 24 条 95–158，0 条超限；译注汉字 1,510→1,184；正文未改。
  - R-06（口径）：摘要改为严格保留源文数学 token（`${\cal N}=2$`、`$4d$`、`$2d$`、`$q$`、`$T_N$`），并在 `STYLE_GUIDE.md` §二记明题名/摘要与八块同口径；语义不变。
- 修订后全门复跑通过（见上）；资料卡页码已按最终 10 页版面同步（fix_pages.py）。

## 目录结构（发布相关）

- `源码/main.tex`：由 `工程文件/work/tools_build_main.py` 生成。含 article+ctex(Fandol) 前导区、`\zhnote` 定义、源 tex 第 10–24 行记号宏逐字抽取（`\be`、`\ee`、`\d`、`\L`、`\l`、`\half`、`\a`、`\b`、`\g`、`\e`、`\Tr`、`\arraystretch{1.8}`）、题名页/摘要、`\input{chunks/ch01..ch08}`、`\input{refs}`。
- `源码/chunks/ch01.tex`–`ch08.tex`：8 块译文。首行注释注明源块与行号。
- `源码/refs.tex`：`tools_make_refs.py` 从源 tex 第 439–539 行照录（14 条 `\bibitem`；被注释的标题行保留；仅加 `\raggedright\small`）。
- `源码/figures/youngsu2emb.pdf`：EPS 的等价矢量 PDF（467×339 pt，33 个矢量对象，0 位图，文字标签完整）。
- `成品/`、`资料卡/`（含 `figs/结构图.tex/.pdf/.png`）、`版权与署名.md`、`工程文件/{BRIEF.md,HANDOFF.md,STYLE_GUIDE.md,reports/,work/}`。
- 投稿元信息：`D:\数译发布\gitee_shuyi\03_translations_meta\SY22-03\投稿信息.md`。
- `.gitignore`（工程根）：原有 L4 规则保留（`source/`、`arxiv_src/`、`src.tar.gz`、`源码/*.aux|log|toc|out|synctex.gz`、`工程文件/work/pages_png/`、`工程文件/work/*.png`），并追加排除 `工程文件/work/pages/`、`工程文件/work/fulltext.txt`、`工程文件/work/source_utf8.tex`（原始 PDF 抽取文本与整份源 tex 工作副本，属 L4，不入库）。

## 重建命令

```powershell
$py = 'C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
$proj = 'D:\数译发布\gitee_shuyi\08_source_code\SY22-03_从q形变二维Yang-Mills到四维超共形指数'
$env:PYTHONUTF8='1'; $env:PYTHONIOENCODING='utf-8'
cd $proj
& $py 工程文件\work\tools_make_refs.py      # 生成 源码/refs.tex（需 arxiv_src/src/2dqYMindex26A.tex，L4 本地）
& $py 工程文件\work\tools_build_main.py      # 生成 源码/main.tex
& $py 工程文件\work\tools_finalize.py        # xelatex 三遍 + 日志统计 + 拷 成品/（exit 0 才过门）
& $py 工程文件\work\tools_checkchunks.py     # 8/8 PASS
& $py 工程文件\work\tools_matheq.py          # 239 条公式片段一致
& $py 工程文件\work\tools_langcheck.py       # 8/8 OK
cd D:\数译发布\gitee_shuyi
& $py 04_playbook\tools\translate_kit.py gate  $proj
& $py 04_playbook\tools\translate_kit.py check $proj
& $py tools\check_delivery.py $proj
```

资料卡结构图重建：`cd 资料卡\figs; xelatex -interaction=nonstopmode 结构图.tex`，再用 PyMuPDF 以 150 dpi 渲染 `结构图.pdf` → `结构图.png`（2428×1579）。图 1 重建：`gswin64c -dEPSCrop -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pdfwrite -sOutputFile=…\youngsu2emb.pdf arxiv_src\src\youngsu2emb.eps`，再用 PyMuPDF 按 Rect(126, 224, 593, 563)（A4 高 842 − EPS BoundingBox）裁切为 467×339 pt。

## 已知偏差（均有理由，未擅改数学）

1. **单栏中文版式**：底本为 PRL 双栏 5 页；译文按样板用 ctex 单栏 A4、11pt、行距 1.15、目录单独起页，成品 10 页（p1 题名/摘要、p2 目录、p3–p9 正文、p9–p10 参考文献）。页数 5→10 是版式差异，不是漏译或增译；正文源行 64–437 全覆盖，题名页与参考文献另由 main/refs 覆盖。
2. **图 1 的格式转换**：源 `\includegraphics[scale=0.35]{youngsu2emb.eps}` 的 `.eps` 改为 `.pdf`（xelatex 不直接读 EPS）。Ghostscript 输出为 A4 页（源 EPS 无 EPSF 头），用 PyMuPDF 按 EPS BoundingBox 无损裁边至 467×339 pt。矢量、文字标签、图注与 `scale=0.35` 均保留，未重画任何数学内容；review03 核实 33 个矢量对象、0 位图、a–h 与 U(2)/U(3)/U(1)/U(2) 标签齐全。
3. **参考文献加 `\raggedright\small`**：紧接 `\begin{thebibliography}{99}` 之后，仅排版，用于消除 2 处 Underfull \hbox 并让 [14] 留在 p10；条目内容、顺序、键与源 101 行逐行一致（去该布局命令后）。
4. **关闭 PDF 书签（`\usepackage[bookmarks=false]{hyperref}`）**：节标题含 `$SU(2)$` 等数学，hyperref 书签字符串会产生 6 条 "Token not allowed" 警告；关书签后日志 0 warning，目录、`\ref`/`\cite` 超链接功能保留。PDF 侧栏书签因此为空，正文与链接不受影响。
5. **`\zhnote` 是外加的蓝色脚注**：原文没有脚注；24 条译注以「【译注】」标识，来源为原文页码／式号或原文所引文献；不代表原作者。短快报 24 条使 `check` 提示密度 5.0 条/千字（>3 的提示），每条都在契约与疑点清单中有落点，未删。
6. **摘要/题名的数学 token 口径**：与八块一样保留 `${\cal N}=2$`、`$4d$`、`$2d$`、`$q$`、`$T_N$` 原样（review03 R-06 选严格口径）；中文叙述中「四维／二维」并存属自然译写。题名 `$q$` 用 `\texorpdfstring` 仅影响已关闭的书签字符串。
7. **源 tex 编码与笔误**：源 tex 为 latin-1 字节，作者中文名以 GBK 存为 `D1 D5 CE C4 B1 F3`（解码「颜文斌」，与底本 p1 一致）；`diagarms`、`we are lead`、`is new tool` 等英文拼写/语法笔误中译无痕；`..`、`DOE DEFG-0292-ER40697`、`\overline\square` 的 PDF 文本层丢失等照源处理；`\usepackage{amsmath,amssymb,,epsfig}` 仅源导言区，不进入译文前导区。全部登记 `疑点清单.tsv`（y01–y20）与 `资料卡/04-术语文献勘误.md`。
8. **`\label{conjecture}` 的 aux 号码**：它在无编号的 $T_N$ 猜想行（`\nonumber`），aux 沿用 eqnarray 计数器显示 21，但成品与底本均不打印编号，原文也未引用它；译文照源保留宏，不改。
9. **`\eta_2` 与 `\chi_{hyp}` 的原文省略**：$\eta_2$ 是 §1 $\eta_N$ 的 $N=2$ 特例（原文未重述）；$\chi_{hyp}$ 的 $\sum_{i,j}$ 未写求和限（按上下文 $i,j=1,2,3$）。均只在译注说明，不补写公式。

## 遗留与建议

- **无未完成的 S1–S3 项**。审校严重/一般/建议全部处理，机器门全部通过。
- S4（RELEASE_REGISTER.csv 追加、施工表状态、统计/清单 `--write`、git add/commit/push）按任务书由总控负责；本工程未做任何 git 操作，也未改施工表/统计/清单/其他工程。
- 参考文献只做了「源 tex ↔ 底本 PDF p5 ↔ aux 14 个 bibcite ↔ 正文 cite」一致性核对，**未联网逐条外核**期刊卷页与 DOI；投稿前如需要可在发布页补 DOI。
- `资料卡/01-概念.tsv` 32 条、`02-命题.tsv` 30 条（含无编号猜想/检验），均带底本页（01 第三列、02 第二列），并另附成品页（02）；`check_delivery.py` 要求 ≥10/≥8 已满足。`03-条款索引.md` 的译注成品页码已按最终版面同步（脚注 1–24 落页：1–3 p3、4–6 p4、7–9 p5、10–12 p6、13–17 p7、18–19 p8、20–24 p9）。
- 临时页图目录 `工程文件/work/pages_png/`（底本源页图、转换预览、成品渲染图）与 `__pycache__/` 已在目检后删除（L4）。`工程文件/work/pages/`、`fulltext.txt`、`source_utf8.tex`（原始 PDF 抽取文本 / 整份源 tex 工作副本）仍在本机但已在 `.gitignore` 排除，不入库。
- 若日后要投稿 mathtranslations，可附本工程的 00-速览与术语表；成品使用 ctex Fandol，需 TeX Live 2023+ 或 MiKTeX 带 fandol。
