# SY22-04 工程简报（BRIEF）

## 一、底本

- 题名：*5d Superconformal Field Theories and Graphs*（《五维超共形场论与图》）
- 作者：Fabio Apruzzi（Mathematical Institute, University of Oxford）、Craig Lawrie（Department of Physics and Astronomy, University of Pennsylvania）、Ling Lin（同 Penn）、Sakura Schäfer-Nameki（Oxford）、Yi-Nan Wang（Oxford）
- 出处：arXiv:1906.11820v2 [hep-th]，2019-07-02；底本 PDF **6 页**；PRL/PRD 风格 revtex4-1 双栏 letter（source/main.pdf，395,989 字节）
- 页映射：**底本页 = PDF 页**（offset 0，印刷页码 1–6 与 PDF 页一致）
- 源文件：arXiv e-print `src.tar.gz`（71,488 字节）已解包至 `arxiv_src/`：`CFD-PRL-ArxivV2-07-02-v2.tex`（843 行；正文 57–467 行、文献 480–840 行）+ 6 个图 PDF（`CFD-D2k.pdf`、`CFD-E6-E6-Top.pdf`、`CFD-E8-Rank1-All-Reduced.pdf`、`CFD-E8-Rank1-Top.pdf`、`CFDexample2.pdf`、`DkDkAllCompact.pdf`）。6 个图全被正文 `\includegraphics` 使用，无附录多余图；`source/`、`arxiv_src/` 为 L4，仅本机留存、不入库（工程根 `.gitignore` 已排除）。

## 二、目标

把底本完整译为中文 LaTeX 成品：数学零改动、中文书面语、全角标点；产出可复建源码、可直接发布的 PDF，以及通读笔记、术语表、定义表、疑点清单、译前契约、逐块/公式/排版审计、资料卡（00–04）、论证地图与 TikZ 结构图、投稿元信息。**不写** RELEASE_REGISTER / 施工表 / 全局术语表，**不做任何 git 操作**（总控统一登记/提交/推送）。

## 三、最终状态（2026-12-21）

**S1、S2、S3 全部完成。** 底本 6 页 → 成品 **10 页**；8 块译文；汉字 **2,991**；译注 **22**；术语 **66** 条；定义 **28** 条；疑点 **26** 条（25 已解 + 1 存档，未解 0）；编号公式 **16**；图 **2** 幅（6 个原矢量 PDF）；参考文献 **28** 条。
成品：`成品/SY22-04_五维超共形场论与图.pdf`，**394,493 字节**，sha256 `14dd26d7c4c6452c8e963b2558085b8a20ae7e08fd4f9f74cb5a927efe6ca454`（前 16 位 `14dd26d7c4c6452c`）。
独立审校 review04（总控派出，只读）核心快照 01:24:57 报严重 1 / 一般 1 / 建议 1 + 外围建议 1；全部采纳修订并复核，**严重 0、一般 0**（详见 `工程文件/reports/审校.md`）。

## 四、目录结构

```
SY22-04_五维超共形场论与图/
├─ source/main.pdf             对照底本（L4，不入库）
├─ arxiv_src/                  arXiv 原件：tex + 6 个图 PDF + src.tar.gz（L4，不入库）
├─ .gitignore                  已放好的 L4 排除规则（保留）+ 追加原始抽取文本/逐块英文源/结构图中间物排除
├─ 版权与署名.md
├─ 成品/SY22-04_五维超共形场论与图.pdf
├─ 源码/
│  ├─ main.tex                 由 tools_build_main.py 生成：article+ctex 前导 + 底本记号宏 + 题名/作者/摘要/关键词 + 8 块 + refs
│  ├─ refs.tex                 28 条参考文献照录（tools_make_refs.py 生成；仅显示层数字编号）
│  ├─ figures/                 6 个图 PDF（原样拷自 arxiv_src）
│  └─ chunks/ch01–ch08.tex     8 块中文译文（含 22 条 \zhnote）
├─ 工程文件/
│  ├─ BRIEF.md  HANDOFF.md  STYLE_GUIDE.md
│  ├─ reports/审校.md           review04 结论 + Lead 修订/复核
│  └─ work/
│     ├─ tools_split.py        按 chunks.json 的源行切 src_chunks
│     ├─ tools_make_refs.py    生成 refs.tex（照录、数字编号显示层）
│     ├─ tools_build_main.py   生成 main.tex（题名/作者/摘要直接写入）
│     ├─ tools_checkchunks.py  逐块结构/数学/译注/标点自查
│     ├─ tools_matheq.py       全部行间/宏公式体 + 行内数学多重集审计
│     ├─ tools_finalize.py     xelatex 三遍 + 日志统计 + 拷成品
│     ├─ tools_render.py       成品逐页渲染 PNG（pages_png/，gitignored）
│     ├─ tools_inspect.py      图 PDF 尺寸/页数检查（辅助）
│     ├─ 通读笔记.md  glossary.tsv  definitions.tsv  疑点清单.tsv  chunks.json
│     ├─ contracts/ch01–ch08.md（均「已审」）
│     ├─ src_chunks/ch01–ch08_src.tex（按源行切的英文源块，只读参考）
│     ├─ pages/p001–p006.txt  pages.json  fulltext.txt（translate_kit prep 抽取）
│     └─ check_report.md        实测门报告
└─ 资料卡/
   ├─ 00-速览.md  01-概念.tsv（29 条） 02-命题.tsv（18 条） 03-条款索引.md 04-术语文献勘误.md
   ├─ 02-论证地图.md（18 节点 N01–N18，24 边 E01–E24）
   └─ figs/结构图.tex → 结构图.pdf（1 页）+ 结构图.png（3421×2403 px，200 dpi）
```

## 五、流程与关键决定

1. **先通读后落笔**：读全部源 tex（843 行）与 `translate_kit.py prep` 的 6 页文本；先写 `通读笔记.md`（主旨/论证/体裁/阅读顺序 + 块页映射），再建 glossary/definitions/疑点/chunks.json/8 张契约（均状态「已审」），之后才写 chunk。
2. **按节/源行切 8 块**（`chunks.json`）：
   ch01 §I（源 91–170，p1–p2）；ch02 §II（172–228，p2）；ch03 §III（230–255，p2–p3）；ch04 §IV 开头至图 2（258–284，p2–p4）；ch05 §IV 余下（286–353，p3–p4）；ch06 §V（355–405，p5）；ch07 §VI（407–451，p5）；ch08 致谢（453–467，p5–p6）。题名/作者/摘要/关键词由 Lead 直接写入 `main.tex`（与样板一致），不占 chunk；参考文献 `refs.tex` 照录。
3. **子代理情况（如实）**：Lead（paper04）所在会话委派深度为 0，无法调用 `subagent`；按总控指示，Lead 本人完成分块翻译、逐块自查、装配与对抗性复核；**总控另派 1 名只读独立审校 review04**（不采信译手自述，只对原文/底本/译文快照），报告落盘工程外 `D:\数译发布\_p2022_work\review\review04_report.md`，其结论与修订记录在 `工程文件/reports/审校.md`。
4. **译文由源 tex 改写**：复制每个源块后逐句替换人话；数学、`\label/\ref/\eqref/\cite/\includegraphics`（除下述图高版式调整）、环境、公式编号一字不差。`tools_checkchunks.py` 逐块核 label/ref/cite 多重集、行内数学多重集、equation/align 体、环境计数、译注来源与标点；`tools_matheq.py` 另抽 `\be...\ee` 自定义宏公式体。
5. **版式**：底本 revtex4-1 双栏 PRL；成品用 `article`（11pt、a4paper）+ `ctex`（Fandol、scheme=chinese）、`geometry` 2.5 cm、`hyperref`、`newunicodechar`（把文本 θ 排成数学 θ 字形）；`\linespread{1.15}`、`\emergencystretch=6em`、`\tolerance=5000`、`\allowdisplaybreaks[1]`、`\raggedbottom`、`\graphicspath{{figures/}}`。单栏中文可读版。
6. **节号**：`\renewcommand{\thesection}{\Roman{section}}`，保持底本 I–VI；公式、图、参考文献编号自动生成（16 个编号公式、图 1–2、文献 [1]–[28]）。
7. **记号宏**：源 tex 第 30–53 行（`\be/\ee`、`\ba/\ea`、`\bsp/\esp`、`\nn`、`\mc`、`\ptl`、`\mb`、`\mbf`、`\bp/\ep`、`\fracs`、`\argmax/\argmin`）逐字抽取进 `main.tex`，原样使用；补充 `\providecommand{\it/\bf/\rm/\tt...}` 防新发行版移除旧式声明。
8. **译注**：`\newcommand{\zhnote}[1]{\ifhmode\nobreak\fi\footnote{\textcolor{blue!50!black}{【译注】#1}}}`；共 22 条，每条以 `[来源：原文 §x pN]` 或 `[译者按：…]` 开头，内容先登记于疑点/契约。`translate_kit check` 缺来源 0。
9. **图**：6 个原矢量 PDF 原样拷入 `源码/figures/`；式 (2)(3)(4)(10) 内嵌图选项与底本一致；图 1 为适配 A4 单栏把 `height=.5\textheight`→`.78\textheight` 并加 `\centering`；图 2 `height=.919\textheight`→`.90\textheight` 以消「Float too large by 1.94 pt」。图内容未改、未重画、图内英文标签未译；图注译中文。详见 `资料卡/04-术语文献勘误.md` 第四节与 HANDOFF「已知偏差」。
10. **参考文献照录**：`tools_make_refs.py` 从源 480–840 行抽出 `thebibliography`；保留 revtex 辅助宏（`\bibinfo`、`\bibfield`、`\Eprint` 等）使条目正文逐字保留；把 `\bibitem[作者-年标签]{key}` 改成 `\bibitem{key}`；`\makeatletter` 贯穿 bibliography 使 `\href@noop` 正常解析（初版曾因 `\makeatother` 提前而显示 "noop"，已修并回归）。数字编号 [1]–[28] 与底本 PDF 一致。
11. **参考文献显示层**：`\renewcommand{\natexlab}[1]{}` 隐藏 REVTeX 年份消歧后缀（底本数字 PDF 不显示）；`\unskip` 去掉句点前空格；条目正文、年份数字、arXiv 号未改。
12. **术语冻结**：见 `glossary.tsv` 与 `04-术语文献勘误.md`。新定/选定：Combined Fiber Diagram=组合纤维图（CFD）；marginal theory=边缘理论、marginal/top CFD=边缘/顶层 CFD；conformal matter=共形物质（CM）；Calabi–Yau threefold=Calabi–Yau 三维流形；flavor symmetry=味对称性（与全库「味对称」同义）；Chern–Simons level=Chern–Simons 能级；simply-laced=单边；wrapped M2-brane=缠绕的 M2-膜。未写全局表。
13. **独立审校闭环**：S1（严重）式 (11) 译注竖直链错误、G1（一般）式 (6) 列布局说反，均已改正并同步 definitions/疑点/契约/卡片；P1（建议）式 (5) 下标类型已分别点名；B1（外围建议）参考文献年份后缀与句点前空格已修；O1/O2 措辞已润。详见 `reports/审校.md`。

## 六、实测统计（最终）

- 块数 **8**；汉字 **2,991**（ch01 996 / ch02 554 / ch03 199 / ch04 254 / ch05 377 / ch06 248 / ch07 267 / ch08 96）；译注 **22**（3/3/3/2/3/2/3/3）。
- 术语表 66 条数据（`check` 行数 67 含表头；15 条仅以变体/全称出现，不阻断）；定义 28 条；疑点 26 条（`已解` 25、`存档` 1（y18 $Sp$ 计数口径）、`未解` 0）。
- `tools_matheq.py`：行间/宏公式体 **16** 条、行内数学 **113** 条，全部与源一致，失败 0。
- 编号公式 16 个；图 2 幅（6 个图 PDF）；参考文献 28 条；原文脚注 2 个保留；译注 22 条。
- xelatex 三遍每遍 exit 0：`errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；仅继承源文的 `amsmath Warning: Foreign command \over` 1 条（非阻断）。
- 成品 **10 页**，**394,493 字节**，sha256 前 16 位 `14dd26d7c4c6452c`。
- 资料卡：概念 29 条、命题 18 条；论证地图 18 节点/24 边；结构图 PDF 1 页（TikZ standalone，xelatex 无警告）、PNG 3421×2403 px（200 dpi）。
- `translate_kit.py gate` ✓ 通过；`check` 全部通过（8 chunk，15,092 字符；译注 22，缺来源 0；术语表条目 67，未出现 15；路线注 0；黑名单 0；悬空引用 0；残留 0）；`tools/check_delivery.py` 通过（见 `work/check_report.md`）。

## 七、已知偏差与遗留

见 `HANDOFF.md`「已知偏差」「遗留与下一步」；要点：单栏中文版代替 revtex 双栏；图 1/图 2 高度版式微调；图内英文矢量标签不译、不重画（图 2 侧转与原 PDF 一致）；DOE 编号 `DE-SC0013528Y` 照原文并注；$Sp$ 计数口径 y18 照原文不改数字、译注提示；参考文献未做外部数据库核验；未独立重算 207 等作者陈述；RELEASE_REGISTER/施工表/git 由总控处理。
