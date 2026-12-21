# SY22-05 工程简报（BRIEF）

## 一、底本

- 题名：*Class $\mathcal S$ Anomalies from M-theory Inflow*（《Class $\mathcal S$ 反常：来自 M 理论流入》）
- 作者：Ibrahima Bah、Federico Bonetti（Johns Hopkins University）；Ruben Minasian（Institut de Physique Théorique, Université Paris Saclay, CNRS, CEA）；Emily Nardoni（University of California, Los Angeles）。
- 出处：arXiv:1812.04016v1 [hep-th]，2018-12-10；底本 PDF **6 页**（482,632 字节；本机 `source/main.pdf`，offset 0，印刷页 = PDF 页）。
- 体裁：hep-th 研究快报（letter），源 `revtex4-1` 的 `aps,prl,twocolumn,superscriptaddress,amssymb` 双栏 10pt；无定理—证明环境，无原书 `\footnote`；6 节、37 个编号公式、2 幅图、12 条参考文献。
- 源文件：arXiv e-print `src.tar.gz`（220,198 字节）解包得 `Inflowarxiv.tex`（31,740 字节，837 行）、`Inflowarxiv.bbl`（8,918 字节）、`coordinates2.png`（177,405 字节）、`cycles.png`（49,635 字节）。`source/`、`arxiv_src/` 为 L4，仅本机保留，不入库。
- 任务队列：`D:\数译发布\全景物理数学2022_参考文献\施工表.tsv` 的 SY22-05 行（编号 P2022-1111，§9.1，W1，6 页）。2026-12-21 12:00 开工时现场计数：已完成 4、待译 111、进行中 0；SY22-05 目录不存在、无别的会话占用，故按工程号取最早待译并置「进行中」。

## 二、目标

按唯一任务书 S1 翻译 → S2 校对 → S3 资料卡/论证地图/结构图 → S4 登记/质量门/提交推送，把本篇做成可复核的完整交付：数学零改动、术语冻结、原文笔误或记号张力照排加译注、xelatex 硬门与 `translate_kit gate/check`、`check_delivery.py` 真跑；独立只读审校严重项清零。只推进这一篇，不贪第二篇。

## 三、最终状态（2026-12-21 中午窗口）

**S1 翻译、S2 校对、S3 资料卡、S4 登记/质量门/提交推送全部完成。**

- 底本 6 页 → 成品 **9 页**；8 块译文；正文汉字 **4025**；译注 **14** 条；术语 **110** 条数据行；定义 **26** 条；疑点 **24** 条（未解 0，其中已解若干、存档若干）；编号公式 **(1)–(37)**；图 2 幅（两幅原图 PNG，未重绘）；参考文献 **12** 条（照录）。
- 成品：`成品/SY22-05_ClassS反常与M理论流入.pdf`，**9 页**，**508,702 字节**，SHA-256 `6d0773cbdef7afdbb40cef7b6834866b0daff62d0ac6c524aa342b0f107e95e4`（前 16 位 `6d0773cbdef7afdb`）。
- 独立审校 review05：见 `工程文件/reports/独立审校_review05.md`；Lead 逐条处理与复测见 `工程文件/reports/审校.md`。**最终严重项 0、一般项 0。**
- 质量门：见 `工程文件/work/check_report.md`（`translate_kit gate`、`check`、`check_delivery`、全仓统计/合规的实测原文、逐块与逐式审计、渲染目检）。
- Git：见 `HANDOFF.md` 与 `work/check_report.md` 的 commit、atomgit/origin 推送与 `ls-remote` 哈希。

## 四、目录结构

```
SY22-05_ClassS反常与M理论流入/
├── source/main.pdf                    底本（L4，gitignore）
├── arxiv_src/                         e-print 源（L4，gitignore）
├── .gitignore                         排除 source/、arxiv_src/、src.tar.gz、编译中间品、work/pages、pages.json、fulltext、src_chunks、临时页图等（handoff/reports 入库）
├── 版权与署名.md
├── 成品/SY22-05_ClassS反常与M理论流入.pdf
├── 源码/
│   ├── main.tex                       由 tools_build_main.py 生成：article+ctex(Fandol)+题名/作者/摘要/关键词+8块+refs
│   ├── refs.tex                       12 条 bbl 照录（tools_make_refs.py）
│   ├── chunks/ch01–ch08.tex           8 块译文，14 条 \zhnote
│   └── figures/coordinates2.png, cycles.png  原图副本
├── 工程文件/
│   ├── BRIEF.md  HANDOFF.md  STYLE_GUIDE.md
│   ├── reports/独立审校_review05.md   只读独立审校报告（original）
│   ├── reports/审校.md                Lead 的 S2 自审、独立审校问题处理与复核
│   └── work/
│       ├── 通读笔记.md  glossary.tsv  definitions.tsv  疑点清单.tsv  chunks.json
│       ├── contracts/ch01–ch08.md      8 张译前契约（均「已审」）
│       ├── handoff/ch01–ch08.md        译手交接（初译与自检，非验收证据）
│       ├── src_chunks/ch01–ch08_src.tex  L4 派生英文源块（gitignore）
│       ├── pages/…  pages.json  fulltext.txt  pages_png/  （L4 派生，gitignore）
│       ├── tools_split.py  tools_make_refs.py  tools_build_main.py  tools_finalize.py  tools_render.py
│       ├── tools_checkchunks.py  tools_matheq.py
│       └── check_report.md            全部门实测留痕
└── 资料卡/
    ├── 00-速览.md  01-概念.tsv  02-命题.tsv  03-条款索引.md  04-术语文献勘误.md
    ├── 02-论证地图.md
    └── figs/结构图.tex → 结构图.pdf → 结构图.png
工程外：03_translations_meta/SY22-05/投稿信息.md
（实际入库以 git add 明确路径为准；handoff/report 不属 L4，保留为过程记录。）
```

## 五、流程与关键决定

1. **先通读后落笔**：Lead 从头到尾读任务书、规程、两篇样板最终形态；下载 e-print，`translate_kit prep` 抽 6 页全文；通读 `Inflowarxiv.tex` 837 行与原页图；先写 `通读笔记.md`（四节）、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`chunks.json`，手写 8 张契约（已审），`translate_kit gate` 通过后才派译手写作。
2. **分块**：按节/自然边界分 ch01–ch08：§I p1；§II 两段 p1–3；§III p2–3；§IV 两段 p3–4；§V p4–5；§VI+致谢 p5。源行范围见 `chunks.json`/`通读笔记.md`；`ch08` 源行截至 830（含 `\end{acknowledgments}`）。
3. **译手并行**：Lead 以 `subagent` 派 8 个分块译手（tr01–tr08），每人只写自己的 `源码/chunks/chNN.tex` 与 `work/handoff/chNN.md`、只读自己的源块/契约/术语，不改共享文件、不跑 git/xelatex。Lead 再逐块读全部译稿对源审读、润色中文（不改数学），并用 checker 对照。
4. **数学保真**：所有行内/行间数学逐字照源；只允许公式中 `\text{...}` 的整词人话译写（如 `for`→`当`、`in cohomology`→`在上同调中`）。`tools_checkchunks.py` 逐块对 label/ref/cite、全部数学环境与行内数学多重集、环境/section 计数、标点、残留、译注来源；8/8 PASS。`tools_matheq.py` 补充统计 25 个 `equation`/`align` 体与 399 条行内数学全同；它不单独统计 eqnarray/gather，后两者及全部环境由 `tools_checkchunks.py` 覆盖。正式 PDF 印刷公式号 (1)–(37) 连续且与底本同序。
5. **版式**：底本 revtex4-1/prl 双栏 6 页 → article+ctex(Fandol)、A4 单栏 11pt、2.5cm 边距；`\thesection=\Roman{section}` 保持 I–VI；图 1/图 2 原 PNG 原尺寸 `7.7cm`/`3.3cm`，图注译中文、图内拉丁/数学标签原样；参考文献数字编号 [1]–[12]，bbl 条目正文逐字保留。
6. **译注**：14 条 `\zhnote` 蓝色脚注，每条以 `[依据：原书 …]` 或 `[译者按…]` 开头；`translate_kit check` 缺来源 0、悬空引用 0、黑名单 0。
7. **资料卡 S3**：Lead 另派 cards05 起草五件套/论证地图/TikZ；Lead 逐条抽查页码、引文、数学与节点边一一对应（详见 `reports/审校.md`）。结构图在本机以 MiKTeX xelatex 编译，PNG 用 PyMuPDF 渲染。
8. **S4**：更新投稿信息、RELEASE_REGISTER 一行、必要统计/清单；`gate/check/check_delivery` 真跑；只 `git add` 本工程与本次元信息/台账，提交并合流双推、`ls-remote` 核 hash。共享脏树中他人改动一律不碰。

## 六、实测统计（最终，正文口径）

| 块 | 源行 | 底本页 | 汉字 | 译注 | 主题 |
|---|---:|---|---:|---:|---|
| ch01 | 51–79 | p1 | 550 | 1 | §I 引言 |
| ch02 | 82–154 | p1–p2 | 399 | 1 | §II 膜堆叠、R-对称、式 (1)(2) |
| ch03 | 158–286 | p2 | 593 | 3 | §II 光滑化、下降、式 (3)–(9) |
| ch04 | 292–368 | p2–p3 | 295 | 1 | §III 体贡献、式 (10)–(12) |
| ch05 | 375–483 | p3–p4 | 621 | 1 | §IV 坐标/单极子/Taub–NUT、图 1–2、式 (13)–(15) |
| ch06 | 486–633 | p3–p4 | 567 | 3 | §IV E4/分拆/味群/局部 I8、式 (16)–(25) |
| ch07 | 639–713 | p4–p5 | 276 | 3 | §V 结果、Young 图、CFT 比较、式 (26)–(36) |
| ch08 | 718–830 | p5 | 724 | 1 | §VI 全息、式 (37)、致谢 |
| **合计** | | | **4025** | **14** | |

- 术语表 110 条数据行（另有表头；`translate_kit check` 报 111 行）；定义 26 条 d01–d26；疑点 24 条 y01–y24（未解 0；已解 20、存档 4：y13、y14、y15、y19，均照原文或原记号保留并有归因/下一步）；其中 y19 为式 (33) $n_h^{\rm inf}$ 与式 (26) $-n_v$ 系数命名张力的原文疑点，只标疑不宣判笔误。
- 结构公式环境：equation 24、eqnarray 6、align 1、gather 1；编号公式 37；图 2；参考文献 12。正式 PDF 文本确认 (1)–(37) 全部出现。
- 资料卡最终数量见 `资料卡/00-速览.md` 与本文件更新后的第七节。

## 七、已知偏差与遗留

见 `HANDOFF.md`“已知偏差”“遗留与下一步”与 `资料卡/04-术语文献勘误.md`。要点：单栏中文版式使页数由 6 → 9；图内拉丁/数学标签不译；式 (33) 命名张力、式 (14) 的 $\eta_0$ 未显式定义、式 (22) 的 $S[\,]$ 照原；[1] 重复 `arXiv:arXiv:` 前缀照 bbl；未读取配套论文 [7] 全文，未对外部文献条目逐条联网改订；无未解数学翻译阻塞。
