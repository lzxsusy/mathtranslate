# SY22-03 工程简报（BRIEF）

## 一、底本

- 题名：*The 4d Superconformal Index from q-deformed 2d Yang-Mills*（从 $q$-形变二维 Yang–Mills 到四维超共形指数）
- 作者：Abhijit Gadde、Leonardo Rastelli、Shlomo S. Razamat、Wenbin Yan（颜文斌）
- 单位：C. N. Yang Institute for Theoretical Physics, Stony Brook University, Stony Brook, NY 11794 USA
- 出处：arXiv:1104.3850v1 [hep-th]，2011-04-19，**5 页**；预印本编号 YITP-SB-11-13；队列行 SY22-03 / P2022-0074 / §6.3 / 5 页
- 页映射：**原书页 = PDF 页**（offset 0，p1–p5，无偏移）
- 源文件：arXiv e-print `arxiv_src/src.tar.gz`（59,623 字节）解出 `arxiv_src/src/2dqYMindex26A.tex`（27,653 字节，541 行，latin-1 字节，含 GBK 中文名）与 `arxiv_src/src/youngsu2emb.eps`（100,072 字节，图 1）。`source/main.pdf`（154,859 字节）为对照用底本 PDF（L4，不入库）。
- 原件只读未改。工作副本 `工程文件/work/source_utf8.tex` 仅为 latin-1→UTF-8 解码件（L4 原文派生，按 `.gitignore` 不入库）。

## 二、目标

把底本完整译为中文 LaTeX 成品：数学零改动、中文书面语、全角标点；覆盖题名页（题名、四位作者、单位、摘要、预印本号、日期）、正文 §1–§5、图 1 及图注、致谢（含基金）、14 条参考文献；产出可复建源码、可发布 PDF，以及术语表、定义表、疑点清单、通读笔记、译前契约、逐块交接、独立审校、资料卡（00–04 + 论证地图 + 结构图）与投稿元信息。

## 三、结构与文件

```
SY22-03_从q形变二维Yang-Mills到四维超共形指数/
├─ source/main.pdf                对照底本（L4，不入库）
├─ arxiv_src/                    arXiv 原始 e-print：tex + EPS（L4，不入库）
├─ src.tar.gz                    原始下载件（L4，不入库）
├─ 源码/
│  ├─ main.tex                   由 工程文件/work/tools_build_main.py 生成（前导 + 源文宏区 + 题名/摘要 + 8 块 + refs）
│  ├─ refs.tex                   参考文献 14 条原文照录（tools_make_refs.py 生成）
│  ├─ chunks/ch01–ch08.tex       8 块译文（源 tex 行 64–437）
│  └─ figures/youngsu2emb.pdf    图 1：EPS→矢量 PDF（按 BoundingBox 裁边，未重画）
├─ 成品/SY22-03_从q形变二维Yang-Mills到四维超共形指数.pdf   （10 页）
├─ 资料卡/
│  ├─ 00-速览.md  01-概念.tsv（32 条）  02-命题.tsv（30 条）
│  ├─ 03-条款索引.md  04-术语文献勘误.md  02-论证地图.md
│  └─ figs/结构图.tex → 结构图.pdf / 结构图.png（TikZ，20 节点 N01–N20、29 边 E01–E29）
├─ 工程文件/
│  ├─ BRIEF.md  HANDOFF.md  STYLE_GUIDE.md
│  ├─ reports/审校.md            独立审校 review03 原文 + Lead 处理记录（第七节）
│  └─ work/
│     ├─ 通读笔记.md  glossary.tsv（91 条） definitions.tsv（20 条） 疑点清单.tsv（20 条，未解 0）
│     ├─ chunks.json（8 块） contracts/ch01–ch08.md（全部已审） handoff/ch01–ch08.md
│     ├─ src_chunks/ch01–ch08_src.tex（按源行切块）；source_utf8.tex（L4，工作副本，不入库）
│     ├─ TRANSLATE_RULES.md  tools_checkchunks.py  tools_matheq.py  tools_langcheck.py
│     ├─ tools_make_refs.py  tools_build_main.py  tools_finalize.py
│     ├─ fix_review.py（review03 修订脚本） fix_pages.py（最终页码同步脚本）
│     ├─ check_report.md  pages/  pages.json  fulltext.txt（PDF 分页文本，L4，不入库）
│     └─ pages_png/（临时页图，L4，不入库；目检后已删）
└─ 版权与署名.md
```

## 四、流程（实际执行）

1. **读口径**：任务书 §2–§4；playbook 00 / 01 / 06 / 17 / 23 / 48 / 51；两篇样板 SY22-01/02 的 BRIEF、STYLE_GUIDE、HANDOFF、tools、main.tex、资料卡与 SY22-02 投稿信息。
2. **取源与通读**：解包 `arxiv_src/src.tar.gz`；latin-1 解码为 UTF-8 工作副本；`translate_kit.py prep` 抽 5 页 PDF 文本；全文 541 行逐行通读，写 `通读笔记.md`（主旨／论证／体裁／阅读顺序 + 块页映射）。
3. **术语与疑点先冻结**：查 `01_corpus_zh/数语规范/TERMS.tsv` 与 `10_gmn_series/术语/glossary_master.tsv` 及样板 glossary；建 `glossary.tsv`（91 条，带 A/B/I 等级与依据）、`definitions.tsv`（20 条）、`疑点清单.tsv`（20 条，全部已解，未解 0；含 `归因`/`下一步` 列）。
4. **切块与契约**：按源行切 8 块（ch01 64–128、ch02 129–179、ch03 181–226、ch04 228–271、ch05 272–299、ch06 302–365、ch07 366–403、ch08 406–437），写 `chunks.json` 与 8 张中文契约卡（全部「已审」），落笔前先有通读笔记（mtime 早于所有 chunks）。
5. **分块翻译**：系统提示本会话委派深度为 1/1、不可再调用 `subagent`，故未启用译手子代理；8 块由 Lead 本人按契约逐块译出，每块完成即跑 `tools_checkchunks.py` 并写 `handoff/chNN.md`。**独立审校由总控另派 review03 完成**（只读，不看译手自述，报告原文见 `reports/审校.md`）。
6. **图**：Ghostscript `gswin64c -dEPSCrop -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pdfwrite` 把 `youngsu2emb.eps` 转矢量 PDF；因 EPS 无 EPSF 头，Ghostscript 按 A4 出页，再用 PyMuPDF 按 EPS `%%BoundingBox: 126 279 593 618` 无损裁切为 467×339 pt（33 个矢量绘制对象、0 位图、文字层标签完整）。`\includegraphics[scale=0.35]` 不变，仅文件名由 `.eps` 改为 `.pdf`，图内容未重画。
7. **装配与编译**：`tools_make_refs.py` → `tools_build_main.py` → `tools_finalize.py`（xelatex 三遍，MiKTeX）。修参考文献 Underfull（在 `\begin{thebibliography}{99}` 后加 `\raggedright\small`，纯排版）；关闭 hyperref PDF 书签（`bookmarks=false`）以避免节标题数学造成 6 条 bookmark 警告，不影响目录与链接。
8. **质检与独立审校**：逐块/公式/文风脚本、`translate_kit.py gate/check`、`tools/check_delivery.py`；目检成品全部 10 页（含图页与公式密集页）。review03 严重 0、一般 3、建议 3；按 R-01～R-06 全数修订并复跑。
9. **资料卡与结构图**：Lead 撰写 00–04、论证地图与 TikZ 结构图；逐条回查底本页码、引文、公式与成品页码；结构图 xelatex 编译并渲染 PNG 目检。
10. **收尾**：更新 BRIEF、HANDOFF、STYLE_GUIDE、check_report、版权与署名、`03_translations_meta/SY22-03/投稿信息.md`；未做任何 git 操作，未写 RELEASE_REGISTER/施工表。

## 五、关键决定

- **题名**：按任务给定中文题名《从 $q$-形变二维 Yang–Mills 到四维超共形指数》（目录名不改）；`main.tex` 题名中 `$q$` 用 `\texorpdfstring{$q$}{q}` 供 PDF 书签纯文本，渲染仍为数学 $q$。
- **切 8 块**：§1 按源行 129 分上下两块（指数/单字母 vs 广义箭图/结构常数），其余按节／子节；每块 3 条译注，共 24 条。块间只跳空行（180、227、300、301、404、405），正文源行 64–437 全覆盖。
- **题名页/摘要**：译入 `main.tex`，与八块同一数学 token 口径（`${\cal N}=2$`、`$4d$`、`$2d$`、`$q$`、`$T_N$` 原样；review03 R-06）。作者名保留拉丁，Wenbin Yan 依源 tex GBK 字节与底本 p1 作「颜文斌（Wenbin Yan）」。本地 PDF 的 `Dated: November 26, 2024` 是 arXiv 重编译戳，题名页日期取 arXiv v1 `2011-04-19`，预印本号 YITP-SB-11-13 照录；原文 `\pacs{}` 为空。
- **数学零改动**：源文 `\def\be{\begin{eqnarray}}` 等 13 个宏（源 tex 第 10–24 行）逐字抽入前导区；译块保留 `\be…\ee` 与每个字符。`\label` 6 个（index、letterpart、following、su2norm、conjecture、YT）、`\ref` 3 次（following 一次、YT 两次）、`\cite` 27 次、`\includegraphics` 1 次。`\label{conjecture}` 所在 $T_N$ 行无编号（`\nonumber`），照源。
- **译注**：`\zhnote` 定义为蓝色脚注「【译注】」；每条带 `[来源：…]`／`[译者按：…]`；R-02/R-03/R-04 修订后事实与语气均收紧，24 条原始字符数 95–158（均 ≤160）。译注内不写 `\cite`（用纯文本 [n]、arXiv 号），不扰动 cite 多重集。
- **参考文献**：14 条照录，`\bibitem` 键与底本一致；源 tex 中被 `%` 注释的标题行保留（不打印，与底本 p5 一致）；仅加 `\raggedright\small` 纯排版。
- **版式**：`article` 11pt + `ctex`（Fandol、UTF-8）单栏、A4、2.5 cm 边距、`fleqn`、行距 1.15、`\emergencystretch=6em`、`\tolerance=5000`、`\allowdisplaybreaks[1]`、`\raggedbottom`；目录单独起页（tocdepth=2）。成品 10 页：p1 题名/摘要，p2 目录，p3–p9 正文，p9–p10 参考文献。

## 六、当前状态（2026-12-21，最终）

- **S1 翻译：完成。** 8/8 块译文落盘（`源码/chunks/ch01–ch08.tex`）；通读笔记、glossary（91 数据行）、definitions（20 行）、疑点（20 行，未解 0）、chunks.json、8 张已审契约、8 张交接卡、BRIEF、STYLE_GUIDE、TRANSLATE_RULES 齐备。
- **S2 校对：完成。** 独立审校 review03（只读，对照源 tex/PDF 文本/现成页图）报告：严重 0、一般 3、建议 3；Lead 逐条采纳修订（见 `reports/审校.md` 第七节）。机器门：`tools_checkchunks.py` 8/8 PASS；`tools_matheq.py` 239 条公式片段（行内 208 + 行间 31）与源逐条一致，0 缺失 0 多出；`tools_langcheck.py` 8/8 OK；`translate_kit.py gate` ✓；`check` 全部通过；xelatex 三遍 0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Underfull / 0 Missing character / 0 undefined ref/cite / 0 hyperref warning；成品 10 页、337,793 字节、sha256 `65191792dd353b01e9c90e539a9470ae838fdc141722ab9fe2a9e45fbdab9492`。
- **S3 资料卡+导图：完成。** `资料卡/00-速览.md`、`01-概念.tsv`（32 条）、`02-命题.tsv`（30 条）、`03-条款索引.md`、`04-术语文献勘误.md`、`02-论证地图.md`（节点 20、边 29，与结构图一一对应）、`figs/结构图.tex` → `结构图.pdf`（1 页，76,388 字节）+ `结构图.png`（2428×1579，359,166 字节）；TikZ 编译 0 error/overfull/underfull/missing/undefined。
- **S4 登记/提交：不在本会话可写范围。** 未写 RELEASE_REGISTER.csv、未改施工表/统计/清单、未做任何 git 操作；由总控统一登记提交推送。

## 七、实测数量

- 底本 5 页 → 成品 10 页。
- 8 块；编号公式 21（1–21 连续，与底本一致）；行间环境 31（源 31/译 31）；行内数学片段 208（与源多重集相同）；机器核对公式片段合计 239。
- 正文汉字（不含译注、不含首行注释）3,057；译注 24 条／1,184 汉字；chunks 含译注合计 4,241（`tools_checkchunks.py` 口径含每块首行注释为 4,322：704/764/396/457/283/594/570/554）。
- 术语 91 条（表头另计，check 报 92）；定义 20 条；疑点 20 条（已解 20，未解 0）；译前契约 8 张（全已审）；译注 24 条。
- 参考文献 14 条（`\bibcite` 14，undefined 0）；图 1 幅（EPS→矢量 PDF）；成品字节 337,793，sha256 `65191792dd353b01e9c90e539a9470ae838fdc141722ab9fe2a9e45fbdab9492`。
- 审校：严重 0；一般 3（R-01/R-02/R-03，全修）；建议 3（R-04/R-05/R-06，全采纳）。

## 八、已知偏差与遗留

见 `HANDOFF.md`「已知偏差」与「遗留」。要点：单栏中文版式与 PRL 双栏不同（页数 5→10 属正常）；图 1 仅格式转换并按 BoundingBox 裁边；参考文献仅加 `\raggedright\small`；`\zhnote` 为外加蓝色脚注（原文无脚注，已标【译注】）；`\usepackage{amsmath,amssymb,,epsfig}` 双逗号等仅源导言区问题不进入成品；未联网外核参考文献书目；未做 git/登记。无未完成的 S1–S3 项。
