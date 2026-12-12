# SY22-02 工程简报（BRIEF）

## 一、底本

- 题名：*Darboux coordinates, Yang-Yang functional, and gauge theory*
  （Darboux 坐标、Yang–Yang 泛函与规范场论）
- 作者：N. Nekrasov（IHES / ITEP / SCGP）、A. Rosly（ITEP / SU-HSE）、
  S. Shatashvili（IHES / 都柏林圣三一学院）
- 出处：arXiv:1103.3919v2，26 页；Cargèse 2010 暑期学校
  "String Theory: Formal Developments and Applications"（2010-06-21 – 07-03）会议讲义，
  源文件首行注 "May 27, 2011 / final corrections Oct 27, 2013"；报告编号
  TCD MATH 11-05、HMI-11-04、IHES/P/11/16、ITEP-TH-16/11
- 页映射：**原书页 = PDF 页**（PDF 第 1 页即正文第 1 页，页码 1–26，无偏移）
- 源文件：arXiv e-print（`https://arxiv.org/e-print/1103.3919` → `src.tar.gz`，342,685 字节）
  解出 `DarbouxCargeseFin2013.tex`（2,102 行）+ 14 个图 PDF。**未限流，不必照 PDF 重建**；
  `source/main.pdf` 为对照用底本 PDF（L4，不入库）

## 二、目标

把底本完整译为中文 LaTeX 成品：数学零改动、中文书面语、全角标点、每块 3 条译注；
产出可复建的源码、可直接发布的 PDF，以及术语表、定义表、疑点清单、通读笔记、译前契约与投稿元信息。

## 三、结构与文件

```
SY22-02_Darboux坐标YangYang泛函与规范场论/
├─ source/main.pdf            对照底本（L4，不入库）
├─ arxiv_src/                 arXiv 原始 e-print：tex + 14 个图 PDF（L4，不入库）
├─ src.tar.gz                 原始下载件（L4，不入库）
├─ 源码/
│  ├─ main.tex                由 工程文件/work/tools_build_main.py 生成
│  ├─ chunks/ch01–ch08.tex    按节分块译文
│  ├─ refs.tex                参考文献原文照录（不译）
│  └─ figures/*.pdf           14 个图（\graphicspath 指向此处）
├─ 成品/SY22-02_Darboux坐标YangYang泛函与规范场论.pdf
├─ 工程文件/
│  ├─ BRIEF.md  HANDOFF.md
│  └─ work/
│     ├─ tools_build_main.py  拼 main.tex（前导 + 源文宏区 + 8 块 + refs）
│     ├─ tools_make_refs.py   生成 refs.tex（还原源文件损坏字符）
│     ├─ tools_finalize.py    xelatex 三遍 + 日志统计 + 拷成品
│     ├─ tools_checkchunks.py 逐块自查（环境/标签/公式/译注/标点/残留）
│     ├─ tools_matheq.py      公式片段多重集审计（984 条逐条比对）
│     ├─ tools_langcheck.py   翻译腔 / 未译英文 / 超长句审计
│     ├─ tools_checkchunks.py 附带的 strip/parse 工具被后两者 import
│     ├─ mk_tables.py         生成 glossary/definitions/疑点清单
│     ├─ mk_contracts.py      生成 8 张译前契约
│     ├─ TRANSLATE_RULES.md   分块翻译规则（译手必读）
│     ├─ 通读笔记.md  疑点清单.tsv  glossary.tsv  definitions.tsv  chunks.json
│     ├─ contracts/ch01–ch08.md（均「已审」）
│     ├─ src_chunks/ch01–ch08_src.tex（按节切好的英文源块）
│     └─ pages/  pages.json  fulltext.txt（PDF 分页文本，页码定位用；页图与临时 PNG 已删）
└─ 版权与署名.md
```

## 四、流程（七步）

1. **交接**：读 playbook 00 / 01 / 17 / 23 与样板工程 SY02-110 的 BRIEF、HANDOFF、tools、contracts。
2. **底本**：拷 PDF 到 `source/`；`curl` 取 arXiv e-print，得真源 tex（26 页 PDF 与 2,102 行 tex 逐页对应）。
3. **通读**：全文通读（tex 逐行读完），写 `通读笔记.md`（主旨/论证/体裁/阅读顺序四节 + 记号观察）；
   同时建 `疑点清单.tsv`（18 条，全部已解）。
4. **术语**：`glossary.tsv`（110 条）、`definitions.tsv`（16 条）；按节切 8 块并写 `chunks.json`
   （块边界 = 章节边界，定理/公式跨块引用最少）。
5. **分块译**：一块一个子代理（8 个并发），每块先读 `TRANSLATE_RULES.md` 与自己的契约；
   铁律是数学零改动，只译人话；每块 3 条 `\zhnote`。
6. **质检**：`tools_checkchunks.py`（8/8 PASS）、`tools_matheq.py`（984 条公式片段逐条一致）、
   `tools_langcheck.py`；整书 xelatex 三遍 → 0 error / 0 Overfull hbox / 0 Overfull vbox /
   0 Missing character / 0 未定义引用；渲染首页、目录、图页、公式密集页、文献页目视校对。
7. **回填**：`HANDOFF.md`、`版权与署名.md`、`03_translations_meta/SY22-02/投稿信息.md`；
   跑 `translate_kit.py gate` 与 `check`。

## 五、关键决定

- **按节切 8 块**（不是按 PDF 每 6 页切 5 块）：块边界与 §1.1–§1.3 / §1.4–§1.7 / §1.8–§1.10 /
  §2 / §3.1+§3.1.1 / §3.1.2–§3.1.5 / §4.1–§4.4 / §4.5+§5+致谢 对齐。
- **译文由源 tex 改写**（复制源块后逐句替换人话），数学、环境、`\label/\ref/\cite`、图表一字不差；
  不用 PDF 重建。`tools_matheq.py` 的 984 条公式片段逐条比对是这条决定的机器证据。
- **版式**：`article` + `ctex`（Fandol）、A4、2.5 cm 边距、`fleqn`（底本公式左起）、行距 1.15、
  `\emergencystretch=6em`、`\tolerance=5000`、`\allowdisplaybreaks[1]`、`\raggedbottom`。
  公式编号**在右**，与底本一致（底本 PDF 的编号 x 坐标 519–537 pt）。
- **定理名中文化**：底本是物理论文、正文无定理环境，仍按规范建了 定理/引理/命题/推论/定义/例/注。
- **`\uppercasenonmath` 置空**、`\contentsname/abstractname/refname/proofname` 中文化，
  全部放 `\AtBeginDocument{}`；`\zhnote` 为蓝色脚注、带 `\ifhmode\nobreak\fi` 防标号单独成行。
- **图**：14 个图 PDF 原样拷入 `源码/figures/`，用 `\graphicspath{{figures/}}`，
  `\includegraphics` 的选项与文件名**一字未改**；嵌在行间公式里的 `AtimesB.pdf` 连 `$$` 一起原样。
- **题名页**：中文题名 + 三位作者原文姓名 + 英文单位地址 + 中文摘要 + 四个报告编号；
  目录单独起页（`tocdepth=2`，到子节）。
- **`{\l}`（ł）的处理**：源文第 278、284、285 行用 `\l` 作共形因子，数学字体 lmmi10 无此字形
  （底本 PDF 上只印成一个 l）。为既保留原符号又不出缺字，前导区加 `\let\svl\l` +
  `\renewcommand{\l}{\text{\svl}}`，**数学未改**，另在 ch02 加译注说明。
- **源文件损坏字符**：tex 源共 15 个 U+FFFD（散文 2 处、文献表 13 处）。散文处按上下文补
  「——」与「“」并加译注；文献表处按上下文还原为连字符/引号（`tools_make_refs.py`），
  书目信息一字未改，均登记在疑点 y08。
- **中文与行内公式之间的空格**：8 块交稿时两种体例（有空格/无空格）并存，Lead 统一为
  **不加显式空格**（xeCJK 自带中西文间距），共调整 848 处，之后重编译复核。

## 六、当前状态（2026-12-12）

- 8 块全部交稿并通过 `tools_checkchunks.py`（汉字 12,972，译注 24 条）；
  `tools_matheq.py`：984 条公式片段与原文逐条一致；`tools_langcheck.py` 只剩 ch08 致谢里
  三个会议英文名（有意保留）。
- 成品 **32 页**、**947,820 字节**、sha256 前 16 位 **`4298de8a60c3ee85`**；
  编译 `errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0`
  （`underfull=2`，属正常断行提示）。公式编号 1–87，与底本 87 个编号公式一一对应。
- `gate`：✓ 通过；`check`：全部通过（黑名单 0、译注来源 0 缺失、引用闭合、无残留标记）。
- **资料卡（00–04）未做**：按任务书由后续 SY22-W0 卡统一制作；本工程只交译文与三表。
- 剩余：见 `HANDOFF.md` 的「遗留与建议」。
