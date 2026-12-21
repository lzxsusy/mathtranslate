# CHANGELOG

> **历史快照**（2026-11-21）：日志按日期如实保留，其中统计数字（工程数、段数、页数、体积）为当日口径，不再回改；引用请以 `_meta/stats.json` + `_meta/口径.md` 为准。

## 2026-12-22 · SY02-224 Kapustin《四维规范理论中的 Wilson–'t Hooft 算符与 S 对偶》全译、资料卡与导读

- 新增工程 `08_source_code/SY02-224_四维规范理论中的Wilson-tHooft算符与S对偶（Kapustin）/`，登记 `03_translations_meta/SY02-224/投稿信息.md` 与 `RELEASE_REGISTER.csv`（L2 公开·受限、成品随仓、合规）。底本 Anton Kapustin, *Wilson-'t Hooft operators in four-dimensional gauge theories and S-duality*, arXiv:hep-th/0501015v3（2006-05-14；v1 2005-01-04），Phys. Rev. D 74, 025005 (2006)，官方 v3 PDF **34 页**（arXiv Comments 写 32 pages，以实测 34 为准）。
- **原始 arXiv LaTeX 源码已找到并随工程保存**：`工程文件/work/arXiv源.tex` 是 e-print gzip 解压所得 `wilson.tex` 原貌（74,590 字节，SHA-256 `a99ad08e…775994`）；`pdflatex` 两遍重建 34 页。官方底本 PDF/页图只留仓外，不入库。
- **全文中文译注本**：`成品/…pdf` **26 页 A4**，500,394 字节，SHA-256 `ffdfa4bf3df6b72d5d60db54c776f3fbd57949b410ea922175b435102329b39f`；8/8 块全译（`源码/chunks/ch01–ch08.tex` + `main.tex`/`preamble.tex`/`refs.tex`），正文 12,874 汉字（含摘要与前置导读 15,742），21 条蓝色【译注】、34 个原页锚；`\label` 26/26、唯一 `\cite` key 34/34、equation 20/20、align 1/1、multline* 1/1；成品 22 个编号公式 (3.1)–(3.8)(4.1)–(4.13)(A.1)。从干净中间件三遍 XeLaTeX exit 0，**0 error / 0 Overfull / 0 Underfull / 0 Missing character / 0 Warning / 0 undefined**；`tools/qa_structure.py` → `[OK]`；成品与源码摘要见 `工程文件/reports/编译报告.md`、`结构核对.txt`。
- **资料卡五件套**：`资料卡/00-速览.md`；`01-概念.tsv` 26 条；`02-命题.tsv` 19 条（P13–P14 的 $S$、$ST^qS$ 作用明确标为拟议/依赖 S 对偶猜想）；`03-条款索引.md`（按节、22 公式、label、34 条有效文献）；`04-术语文献勘误.md`（术语决定、文献说明、E01–E13、21 条译注索引）。
- **导读笔记**：顶层 `导读笔记.md`（约 5,581 汉字，8 节、六道自测、十二个易错点）；其 LaTeX 版 `源码/front/导读.tex` 排入译本前置（p.1–5，p.6 目录后为正文）。`latex_look` 逐页目检 p.1/4/5/14/17/22/23/24/26，均无裁切重叠；详见编译报告。
- **术语与疑点**：`glossary.tsv` 133 条（4 备用、129 使用）；`通读笔记.md`、`疑点清单.tsv` 16 条（已解 15、待核 1、未解 0）。原稿 `classifed`/`Mayorana` 拼写、§1 p.4 `τ` 漏 `i`、注释掉的 `\bibitem{WY}` 记入勘误；p.17 `Λ_mw∈t,Λ_cr∈t` 与附录 `Φ∈t^*` 的明显集合排误在译文改 `\subset` 并逐处出注（E11/E12/E13），原始 TeX 不动；`[A_0,B]=O(r)` 原文照录留待专家（D10）。
- **论断边界**：$S$ 对偶仍是猜想；$S:(\mu,B)\mapsto(-B^*,\mu^*)$ 与 $ST^qS$ 作用是自洽证据，不是证明；非单边 $q=2$ 对 $\so,\sp,F_4$、$q=3$ 对 $G_2$；自由 Maxwell 的 $\hat g=2\pi/g$ 与 §4.6 非阿贝尔归一化的 $\hat g=4\pi/g$ 不可混代；弱耦合树图 $j(j+1)$ 对 $j^2$ 明示双方需高阶修正，混合 BPS 原文未完整处理。
- **独立审校闭环**：审校给出 S=2（自由 Maxwell 的 $\hat g$ 误写、对偶群指数核与权格混淆）、G=4（§1 $\tau$ 漏 $i$ 未注、附录 Φ 的两处页码、§2 范围及未编号式页码、导读两处 $T$ 归一化表述）、A=3（摘要 We show 语气、导读两处用词、两处小笔误）；已全部修正并于终稿前回执 `工程文件/reports/独立审校报告.md` 第六节。G1 新增译注后重调上下边距与脚注断行并冷重编三遍，终稿仍 26 页、0 Warning/0 Overfull/0 Underfull。
- **质量边界**：全库 `tools/check_compliance.py` 唯一报错为既有未登记工程 SY02-145（与本工程无关），本工程的登记行未产生新告警。全库统计 `_meta/stats.json` 因工作区有大量他人未提交改动未强推重算，本工程实测数字见 `reports/stats.json`。


## 2026-12-16 · SY02-51《规范场论与 Langlands 对偶》二校 v1.1（交换图修复 + 资料卡五件套）

- 二校：对照 arXiv:0906.2747v1 的 `bourbaki.tex` 源码与 PDF 重校。修复 (5.3) 三角的箭头/标签错误、(3.1) 竖排误排、(2.4)/(5.2) 方框缺失；§6.1 两幅奇异纤维图裁去英文标签、加中文标签并等高排版；校正 $\overline{\mathbb Q}_\ell$、$H_{\check\omega_1,x}$、$\mathcal E$/$\mathcal F_{\mathcal E}$、分支 $\mathbf F_i$ 等记号；补回作者资助脚注、代数丛脚注、Weil 群/函子性脚注锚点；统一 D-模、摩天层、Galois、阿代尔、仿射 Grassmann 形等术语。
- 译注与导读：新增 18 条译注；配套 `成品/…_导读笔记.md`（18 条批注）与 `成品/…_二校报告.md`。成品 v1.1 30 页，`xelatex` 两遍 0 error / 0 Overfull / 0 Missing character。
- 资料卡五件套：`资料卡/` 下 `00-速览.md`、`01-概念.tsv`（34 条）、`02-命题.tsv`（27 条）、`03-条款索引.md`（14 节）、`04-术语文献勘误.md`（52 条术语）。
- 登记：`RELEASE_REGISTER.csv` 的 SY02-51 行改为 v1.1、成品随仓；`03_translations_meta/SY02-51/投稿信息.md` 同步。

## 2026-12-13 · SY02-146 Gaitsgory《几何朗兰兹理论的近期进展》中译注本 v1

- 新增工程 `08_source_code/SY02-146_几何朗兰兹理论的近期进展（Gaitsgory）/`。底本：Dennis Gaitsgory,
  *Recent progress in geometric Langlands theory*, arXiv:1606.09462v2（2016-09-10，22 页；Séminaire Bourbaki
  2016-02-16 报告文本的英文版）。开工前查重：本库无该文全译/节译（`RELEASE_REGISTER.csv` 与 `08_source_code/`
  均无 1606.09462）；队列见 `03_文献资料/未译清单_2026-12-05.md` 与 `待完成清单_几何朗兰兹.md` A03。
- **4 块全译**（§1 引言 / §2 Hecke 作用 / §3 整体非分歧 / §4 局部几何朗兰兹 + 文献）：成品 **19 页**；
  三遍 xelatex **0 error / 0 Overfull / 0 Missing character / 0 未定义引用**；源/译环境数逐块相等
  （0/0、6/6、13/13、8/8）；`\srcpage` 页锚 22 个覆盖 p1–p22；24 条文献照排。
- **术语与疑点**：`work/glossary.tsv` 112 条、`definitions.tsv` 12 条、`疑点清单.tsv` 24 条全 `已解`；
  原文笔误 E1–E14 逐条登记（摘要 "The is"、Grothedieck、reason reason、inifinite 等），译文按语义处理，不悄悄改数学。
- **资料卡**：五件套 `00-速览`、`01-概念.tsv`（38 条）、`02-命题.tsv`（12 条）、`03-条款索引`、
  `04-术语文献勘误`（术语 112 条 / 文献 24 条 / 勘误 E1–E14）；结构化卡 `datasets/sy02146/` **19 张**
  （14 concept + 3 derivation + 2 correction），`card_spec_check.py --set sy02146 --strict` **hard=0 / warn=0**；
  `tools/gen_index.py` 校验 19 张卡的 quote / anchor / related，0 issue，重建 `index.jsonl` 与 `verification.jsonl`。
- **登记**：`RELEASE_REGISTER.csv` 新增 SY02-146 行（L2 公开·受限，成品随仓）；`03_translations_meta/SY02-146/投稿信息.md`；
  `.gitignore` 加本工程成品 PDF 白名单（与 SY03-20、SY07-10 等公开成品同口径）。
- **施工说明**：本工程在独立 worktree `D:/数译发布/wt_sy02146`（branch `sy02-146`）施工，未触碰主检出的 1664 项
  未提交改动；`make_stats.py --write` 按本 worktree 的跟踪文件重算。

## 2026-12-10 · 术语清洗：thimble 全库统一为「顶针」

- **裁定**：`Lefschetz thimble` / `thimble` 一律译「Lefschetz 顶针」/「顶针」，弃用旧译「厚片」。依据：thimble 直译；香蕉空间无 thimble 专条（2026-12-10 经 `legacy/w/api.php` 复核：全站 `thimble` 0 命中，`顶针`、`厚片` 命中均为无关分词/「加厚」），不作社区标准援引。用户 2026-12-10 拍板全库统一。
- 台账：`01_corpus_zh/数语规范/_清洁/裁定表.tsv`、`正文迁移表.tsv`、`变体映射.tsv` 各加一行；`TERMS.tsv` T2009 `thimble` 中文改「顶针」、新增 T2777 `Lefschetz thimble → Lefschetz 顶针`（A 级 frozen）；`termbase.jsonl` 同步。
- 正文迁移：`tools/term_migrate.py` 单条目映射对 SY02-102 / SY02-109 / SY02-125 / SY02-128 四部工程执行，**124 处 / 17 个 .tex**；另手工改脚注内 5 处（term_migrate 默认跳过 `\footnote{}`）。四张 `04-术语文献勘误.md` 与 36 个资料卡/工程 md、tsv 同步改词并注明 2026-12-10 统一。
- 受影响成品重编译（三遍 xelatex，0 error / 0 Overfull / 0 Missing character）：SY02-125《Chern–Simons 理论的解析延拓》89 页、1,039,640 字节、sha256 前 16 `71ff345547db2178`；SY02-128《五膜与纽结》106 页、1,148,925 字节、sha256 前 16 `04dedc1f9d848546`。两份 `资料卡/00-速览`、`工程文件/BRIEF`、`STATUS`、`03_translations_meta/投稿信息.md` 的哈希已同步。
- 验收：`term_align.py` 对 SY02-102/109/128 各 0 冲突；SY02-125 残留 3 个与本词无关的旧冲突（semistable / monodromy / cocharacter），报告存 `工程文件/reports/term_alignment.tsv`，留待后续术语清洗。
- **冻结机制**（负责人要求“以后冻结数据表”）：新增 `_清洁/冻结术语.tsv`（执行清单）与 `tools/term_freeze.py`；`translate_kit.py gate` 现在会调用它，正文 `.tex` 出现「弃用」译名即拦下（`--legacy` 只降为提醒）。`--check-all` 全库 0 违规；已用负例（含「Lefschetz 厚片」的临时工程）验证能拦住。规范说明见 `数语规范/README.md` §3.5。

## 2026-12-09 · SY02-132 Lafforgue《非线性 Poisson 公式与 Langlands 函子性原理》中译注本 v1

- 新增工程 `08_source_code/SY02-132_非线性Poisson公式与Langlands函子性原理/`。底本：Laurent Lafforgue,
  *Formules de Poisson non linéaires et principe de fonctorialité de Langlands*，作者自印讲稿 2013，
  **29 页**（2013-05-26/27 东京 Takagi 研讨会、2013-11-08 清华「Loo-Keng Hua Distinguished Lecture」底稿）。
  开工前查重：本库无该文全译/节译；最接近的 SY02-60 是同作者 2014 年 Japan J. Math. 那篇，篇目不同。
- **9 块全译**（S1 单会话施工，每块只读契约卡 + 本块原文 + 术语表）：成品 **21 页**（书名页 + 目录 + 正文 19 页），
  中文 **6,475 字**；三遍 xelatex **0 error / 0 Overfull / 0 Underfull / 0 Missing character / 0 undefined**。
- 结构全照原文：§1–§10 + 引言 + 参考文献；命题 7、引理 7、定理 5、推论 1、定义 2、注 6，
  原文不编号者译文亦不编号；`\srcpage` 页锚 30 个覆盖 p2–p29；无图、无索引。
- **11 条批注**（`工程文件/work/疑点清单.tsv` Q01–Q11，全部已解）：含 §2 命题 (ii) 的 $\overline\psi_x$
  文字层丢失上划线（页图确认原文有横线）、§6 定理的 $M_n/M_r$ 混写、§7 $I^N$ 定义两处「逆」的指代歧义。
  一律照原文译 + 批注，未改正文。
- 流水线：`translate_kit.py gate` 与 `check` 通过；S3 三线验收（术语 grep 异译 0、定理类环境计数逐类一致、
  每 5 页抽样差异 0），其中 G3 修掉一处 TOC 重复条目（`\section*{参考文献}` 后多余的手动 `\addcontentsline`）。
- 资料卡：`00-速览`、`01-概念.tsv`（12 条）、`02-命题.tsv`（13 条）、`03-条款索引`、`04-术语文献勘误` 五件套；
  `精选片段.md` 9 条判定链；`成品/` 交 PDF + 页码对照。
- 成品 PDF 按 17 号 §3.2 仅作工程件入库（底本为作者自印讲稿，非 arXiv），不单发 Release；`RELEASE_REGISTER.csv` 已加一行（L2 公开·受限）。

## 2026-12-06 · SY02-110–114 五卷入库，威腾 12 篇滚动队列启用

- 12-05 晚批三卷：`SY02-110`《代数圈与 Hitchin 系统》（2407.05177v3，48 页 → 49 页）、
  `SY02-111`《复现与反常层》（2512.22718v1，44 页 → 46 页）、
  `SY02-112`《正特征下驯顺分歧的几何朗兰兹对应》（1810.12491v3，37 页 → 42 页）。
  成品、源码与资料卡五件套均已入库。
- `SY02-111` 的 resurgence 译名由「重生」改为「复现」：依据《首都师范大学学报（自然科学版）》
  2024 年申文等《Resurgence 理论及其应用》的术语建议；证据与取舍记入该工程
  `资料卡/04-术语文献勘误.md`，批次记录见 `_meta/并行翻译批次_2026-12-05_晚班.md`。
- 12-06 上午两卷：`SY02-113`《Wilson–'t Hooft 算符代数》（Kapustin–Saulina，0710.2097v1，
  56 页 → 39 页）与 `SY02-114`《Nahm 极点边界条件》（Mazzeo–Witten，1311.3167v2，61 页 → 52 页）；
  两卷三遍 xelatex 0 error / 0 Overfull / 0 Missing character，`translate_kit.py gate` 与
  `check` 均通过。
- 同日启用 `_meta/威腾文献翻译队列_2026-12.tsv`：12 篇、排到 12-11，每日 2 篇；
  `SY02-115`《四维拓扑规范理论中的曲面算子与 Langlands 对偶》（1002.0385v1，61 页）、
  `SY02-116`《规范理论与野分歧》（0710.0631v1，63 页）、
  `SY02-117`《膜、瞬子与 Taub–NUT 空间》（0902.0948v2，64 页）三卷已完成（成品 55 / 58 / 66 页，`gate` 与 `check` 通过），已随本批提交入库。
- 统计：译注工程 222 部（210 部带 LaTeX 源码）；数字由 `python make_stats.py --write` 刷新。

## 2026-12-01 · SY02-67 Frenkel–Gaiotto《边界条件、D-模与共形块的量子 Langlands 对偶》全译

- 新增工程 `08_source_code/SY02-67_边界条件、D-模与共形块的量子 Langlands 对偶（Frenkel–Gaiotto）/`。
  底本：Edward Frenkel & Davide Gaiotto, *Quantum Langlands dualities of boundary conditions,
  D-modules, and conformal blocks*, arXiv:1805.00203v2（2020-04-02，**87 页**；刊
  *Comm. Number Theory Phys.* 14 (2020) 199–313）。
- 全文 **27 块全译**：成品 **86 页**（题名页 + 摘要 + 译者说明 + 目录 + 正文 76 页 + 参考文献 69 条），
  中文字符 47,790；三遍 xelatex **0 error / 0 Overfull / 0 Underfull / 0 Missing character / 0 undefined**。
- 编号全照底本：47 个编号公式、5 个猜想、6 条注、3 幅图、6 张表；§2/§9/§11 原文无编号公式，译文亦不补。
  唯一 `\xymatrix`（§6 的 A-膜/B-膜方框图）改为 `tikzcd`。
- **48 条译注**（`资料卡/05-原文勘误详注.md`），覆盖原文排印问题五类：虚词脱落 18、括号不配对 4、
  符号大小写或下标 5、拼写 8、指代交叉引用 4；另列 4 条「不是原文错误」的假问题。
- 术语 421 条（`工程文件/work/glossary.tsv`），固定短语与不译词单列；`\ka`、`\LG` 等宏沿用原文定义。
- 资料卡：`00-速览`…`05-原文勘误详注` 五件套 + `SY02-67.jsonl` **32 张卡**
  （1 work / 15 concept / 5 conjecture / 3 chain / 2 example / 1 definition / 4 term / 1 errata），
  `evidence_quote` 32/32 回原文页逐字核验。卡集随后入 `datasets/fg20/`（另提交）。
- 台账：`RELEASE_REGISTER.csv` 登记 SY02-67（arXiv 预印本，风险低，L2 公开·受限，随仓公开）；
  `_PDF清单.tsv` 登记成品 86 页 / 836,275 B；`03_translations_meta/SY02-67/投稿信息.md` 与
  `版权与署名.md`（stamp_copyright 生成）已就位。
- 字体：`fontset=windows`（SimSun/SimHei）。fandol 版本 PDF 的 poppler 文本层全丢（Adobe-GB1 缺字体），
  换字体后中文可复制检索、字体已嵌入。


## 2026-11-28 · DAG01/DAG02 Gaitsgory–Rozenblyum《导出代数几何》两卷全译

- 新增/补完两卷工程：`08_source_code/DAG01_导出代数几何第一卷/`（477 页，12 章 77 单元）与
  `08_source_code/DAG02_导出代数几何第二卷/`（405 页，9 章 69 单元 + 7 卷首卷末行）。
  底本：*A Study in Derived Algebraic Geometry* Vol. I / Vol. II（作者公开电子稿；AMS MSM 221, 2017）。
- 第二卷 2026-11-28 收卷：467 页 → 405 页，三遍 xelatex **0 error、0 缺字**，Overfull 12 处 ≤5.5pt；
  编号段落逐段对应（`0.1.1.`、`1.2.3.` 照录），定理/命题/推论带原文编号；原书笔误照译加注，
  `errata-vol2.tsv` 81 条（两卷合计 246 条）。人名、定理名、缩写保留英文。
- 术语：`TERMINOLOGY.md` 冻结表 485 行（同一英文词唯一中文；ind-/inf-/pro- 前缀保留英文；
  QCoh/IndCoh/Ind/Pro/DAG 不译）；第二卷新增 64 条进 §9.1 待议区（3 条冲突待裁）。
- 查证：`07_refs_nlab/cards-dag-vol1/` 67 张、`cards-dag-vol2/` 17 张（源库 81 张，
  `check --strict` 0 error 0 todo）；缺口 42 条（G-001–G-042，第二卷新增 20 条）。
- 质量：`term_check.py --strict` 184 个 .tex 0 可疑；`check_all2.py` 75 个节文件 0 问题；
  五组独立审计（ch01–ch04、ch05、ch06、ch07、ch08 + 跨章一致性 + 页级覆盖），A 级问题全部返修重编。
- 发布：两卷源码与成品 PDF 随仓（台账 DAG01/DAG02 登记「随仓公开」，权利人通知即撤）；
  原文 PDF 一律 L4 禁入。


## 2026-11-28 · 百科页《几何 Langlands 对应是什么》v1.0 重写（Ben-Zvi 2026 底本 + Scholze 1252 主线）

- 重写 `datasets/encyclopedia/pages/geometric-langlands.md`（v0.3 → v1.0.1，790 行 / 约 84 KB）：
  底本换成 David Ben-Zvi, *What is the Geometric Langlands Correspondence about?*
  (AMS Current Events Bulletin, arXiv:2605.23167v1, 2026)，证明主线换成 Peter Scholze,
  Séminaire Bourbaki 1252 (2026) 中译（SY02-45），细节接陈麟讲义（SY02-33）与 Laumon 906（SY02-46）。
  旧 v0.3（Laumon 2002 底本）归档到 `work/geometric-langlands-v0.3-2026-11-27.md`；
  `kapustin-witten.md`、`langlands-program.md` 两个旧导航页保留不动。
- 结构：0 导读 / 1 命题形状 / 2 陈述 / 3 为什么 / 4 具体化 / 5 证明地图 / 6 证明细节 / 7 现状，
  附录 A 年表、B 资料卡索引、C 总证明图；5 张分节 mermaid + 1 张总图。
- 导航：正文 95 处 `{{card:…}}` 指向 60 张唯一资料卡（取自 benzvi_glc、glc、raskin_glc、sy0246），
  出处 202 个〔…〕标记，全部落到仓库内可追溯的中译 PDF / 底本页；`compiled_from` 60 条
  （sha256 前 16 位）与正文、附录 B 三方集合相等；`check_survey.py` 报 0 missing、0 dead link。
- 流程：5 名起草者分写 §0–1 / §2 / §3–4 / §5 / §6–7（各带资料卡表、出处对照、mermaid、易错点），
  lead 统稿（work/survey-v1/assemble.py），再派 2 名独立审校（R1 覆盖 §0–4、R2 覆盖 §5–end）。
  R1 报 30 条（P0 1 / P1 17 / P2 12），R2 报 P1 6 + P2 一批；已逐条修掉 P0 与全部 P1，
  P2 一并处理；报告留在 `work/survey-v1/reports/`，交接见 `work/survey-v1/HANDOFF.md`。
- 遗留：§2.3 的 FGV 一栏仍标「仓库无中译，待核」；§5.4「技术门槛最高」等为编者判断（已标注）；
  R2 后的修改未二次全量送审；`check_survey.py` 的 entries 解析对 front matter 恒报 0（工具 bug）。
- 综述页后经独立校对入库（`ff43465f`）；物理侧统一见下条。
- 物理侧统一（同日）：`kapustin-witten.md` v0.1 → v1.0.0，保留为综述页的物理配套导航：两页互链并写明分工（数学页给定理、物理页给机制）；9 条 `compiled_from` 由 `pending` 换成真实 sha256 前 16 位（其中 `kw/concept/canonical-parameter` 更正为 `kw/deriv/canonical-parameter`）；8 处插入 kw06 卡宏；新增 §15 资料卡索引；出处页脚统一为「中译 p.14，原版 p.19–20」，并删去仓库外绝对路径。综述页 §7.4 改为约 150 字的接口段；`langlands-program.md` 增物理侧入口。验证：KW 9 卡 / 13 词条 / 9 条 hash 全对，三页本地链接 0 dead；脚本 `work/survey-v1/unify_kw.py`；§12/§14 另补仓库内中译注本（SY02-37，176 页、216 条译注）与分层解经（SEM-0604151，219 页、1330 个页锚）的落点链接。

## 2026-11-27 · SY02-48 Ben-Zvi《几何 Langlands》（UT Austin M390C 2021 春）课程讲义中译

- 新增工程 `08_source_code/SY02-48_Ben-Zvi几何Langlands课程讲义/`：David Ben-Zvi 讲授、Arun Debray
  live-TeX 记录，*M390C Notes: Geometric Langlands*，UT Austin 2021-01-19 至 2021-06-03，**31 讲 89 页**，
  文稿生成于 2021-06-03（文本层干净，仅 1 幅嵌入图）。中译注本 **107 页**，xelatex 三遍 0 error /
  0 Underfull / 11 处 Overfull（最大 15.1pt，约 5mm，均为中英混排行内公式，已登记为已知限制）。
- 编号条目 **78 条**（例 42、注 17、定理 10、定义 8、引理 1），全部由 LaTeX 环境自动编号（`讲次.序号`），
  与 `资料卡/03-条款索引.md`、`工程文件/work/条目总表.tsv` 三方对账一致；底本 8 处连字 `Deﬁnition`
  造成的计数偏移已在译文中修正。31 讲逐页对译，页锚 `\srcpage` 与底本印刷页一一对应（印刷页 = PDF 页）。
- 术语 **306 条**开工前冻结（新增 91 条，含 topological field theory 拓扑场论、defect 缺陷、
  Pontrjagin/Cartier/Tannakian 对偶与重构、affine Grassmannian 仿射 Grassmann 簇、shtuka 不译等）；
  表外词保留英文并写入各讲报告 §二，未自行造词。译注 **44 条**（术语 24、原文笔误 17、省略说明 3），
  每讲 ≤ 6 条；原文口头插话与 `(TODO: …)` 自注照译保留。
- 原文疑误 **20 余条**集中登记在 `资料卡/04-术语文献勘误.md`（照录原文、加译注、不臆改）：p28 的
  `W^{un}`/`W^{ur,ab}` 混用、p31 的 `H^1(Σ;O)/H^1(Σ;Z)` 写法、p36 的 `2g+2` 与 `2g−2` 自相矛盾、
  p68 的 `π_{≤1}X` 应为 `π_{≤1}M`、p79 的 `Varshovsky`、L31 的 `sinilar`、`p` 与 `ρ` 混用等。
- 文献 **17 条**外核：13 条 arXiv 号全部可解析；两处出入——[Cam17] 实际题名 *Geometric class field theory
  and Cartier duality*、作者为 Campbell 与 Andreas Hayash（底本作 Unramified、单作者）；[Lau91] 底本所标
  `arXiv:alg-geom/9603004` 实为另一篇 *Transformation de Fourier generalisee*，与所引 ICM 1990 报告非同篇。
  其余 4 条非 arXiv 条目（Kno94/Mac80/RV99/Wit82）出版信息一致。参考文献表已清除底本混入的页眉污染，
  URL 全部改为 `\url{}`，Overfull 归零。
- 资料卡五件套：`00-速览`（一句话「几何 Langlands = 二维 TFT 的谱分解」+ 三条主线 + 讨论班路线）、
  `01-结果清单`（10 条定理 + 8 条定义，逐条带原文页码与论证强度）、`02-论证地图`（逻辑链、
  四个技术支柱、按需读法）、`03-条款索引`（78 条，讲/编号/类型/原文页/首句）、
  `04-术语文献勘误`（28 词冻结表 + 17 行文献外核 + 10 条原文笔误 + 91 条新增术语四类）。
- 对齐卡 2 张 gap 卡：`datasets/leanstmt/cards/statements/bz21-g01.json`（几何 Satake，p71–76）与
  `bz21-g02.json`（Gaitsgory 消灭定理，p79–80），Lean 形态 `lean/ShuyiFormal/BZGL/Gaps.lean`
  （占位定义 11 个、两定理各含 `sorry`，`scope:"gap"` + `verification.status:"gap"`）；
  `lint_cards.py cards --strict` → 47 卡 0 error 0 warning。Lean 实测因 mathlib 拉取被网络重置
  （`curl 55` / `could not fetch … from promisor remote`）未能通过，卡内 checker 如实记「未运行 Lean」。
- 流程：8 名译手按讲分包（L01–04 / 05–08 / 09–12 / 13–16 / 17–20 / 21–24 / 25–28 / 29–31）→
  每讲 `工程文件/tools/check_sections.py` 31/31 OK（页锚序列、条目数、环境配对、禁用命令）→
  整篇 xelatex 三遍 → 术语一致性抽查（统一「特征」系、「摩天层」；无「点层/滑轮/拓扑缺陷」）→
  `python make_stats.py --write`、`tools/check_numbers.py`、`tools/build_norm.py --check` 全通过。
- 资料卡第二遍（同日，按用户要求重做）：`00-速览` 增加课程结构四段表、31 讲一览与五处精读段；
  `01-结果清单` 改为译本号/原文号双列，补齐 8 条定义与 11 条关键公式，例子按主题归类，贯穿断言由 4 条
  增至 5 条（新增「朴素猜想是错的」）；`02-论证地图` 增加 31 讲角色表与页码化逻辑链；`03-条款索引`
  按正文顺序重新生成，78 行 0 warning；`04-术语文献勘误` 汇总各讲报告，勘误由 10 条扩至 **38 条**，
  文献外核 17 条。参考文献表同时按外核结果修正 [Cam17] 题名与合著者、删去 [Lau91] 误标的 arXiv 链接；
  重编三遍仍为 **107 页 0 error**（11 处 Overfull 不变）。
- 已知限制：第 10 讲底本只有标题（p29，47 字符，无正文），译本只给节标题与说明，不补写；
  第 25 讲底本标题为空，译本作「无标题的一讲」；讲义为课堂记录，若干定理只给陈述与路线，未逐行证明，
  `01-结果清单` 已按「证明/陈述/假设」标注地位。

## 2026-11-27 · SY02-46 Laumon 布尔巴基 906《Drinfeld–Langlands 对应：FGV 的工作》中译

- 新增工程 `08_source_code/SY02-46_Laumon布尔巴基906Drinfeld-Langlands对应/`：Gérard Laumon,
  *Travaux de Frenkel, Gaitsgory et Vilonen sur la correspondance de Drinfeld–Langlands*,
  Séminaire Bourbaki 54e année (2001–2002) exposé n° 906, Juin 2002, 19 页；底本 arXiv:math/0207078v1
  （法文 dvips 单行本，页眉 `906--NN`）。中译注本 **15 页**，xelatex 三遍 0 error / 0 Overfull / 0 Underfull。
- 编号条目 **20 条**（定义 4、引理 8、定理 4、命题 2、推论 1、注 1）+ 编号公式 2 条（(0.1)、(1.3)），
  逐条与 `资料卡/03-条款索引.md` 及 `check_sections.py` 对账；第 0 节照原文记作 $(0.n)$。
- 术语 **146 条**开工前冻结；`工程文件/tools/check_terms.py` 覆盖率 142/142（4 条参考词条不强制），
  异译黑名单 0 命中、禁用命令 0 命中；为核对 dvips 文本层的重音伪码，给该脚本补了 `\ell` 与
  LaTeX 重音（`\'e`、`\"u`、`\c{c}`）的还原，避免「Euler–Poincaré 示性函数」「Plücker 关系」假阴性。
- 译注 **8 条**（术语背景 4、原文笔误 4），每条注明依据等级；原文疑误 **12 条**登记在
  `资料卡/04-术语文献勘误.md`（照录原文、不改正文）：`d>in(2g−2)`、`c(g,n)/c(n,g)`、
  p11 的 `Fib'_i`、p13 引理 5.2 末句两处下标、p17 的 `Ỹ^d_n` 与 `Mod^d_i`，以及 5 条文献条目出入。
- 资料卡五件套：`00-速览`、`01-结果清单`（按 §0–§7 逐条带页码）、`02-论证地图`（依赖图 + 三个「为什么」）、
  `03-条款索引`（20 条 + 2 公式 + 译稿行号锚点）、`04-术语文献勘误`（40 术语 + 21 条文献外核 + 12 条原文疑误）。
- 可抽取卡片集 `datasets/sy0246/`：13 张 concept + 1 张 correction；每张卡的 `sources.quote` 为法文逐字
  （由 `工程文件/tools/make_cards.py` 从 `work/src/pNN.txt` 机械截取，`cards_data.py` 为唯一真源），
  `verification.checks` 至少 3 条、含 E1（底本 PDF `#page=N` / TeX 源码）与 E2（FGV、Gaitsgory、Braverman–Gaitsgory 原文）；
  `python tools/card_spec_check.py --set sy0246 --strict` → `cards=14 hard=0 warn=0`。
- 对齐卡 1 张：`datasets/leanstmt/cards/statements/laumon906-g01.json`（定理 1.2 的 gap 卡），
  Lean 形态 `datasets/leanstmt/lean/ShuyiFormal/Laumon906/Gaps.lean`；盲回译者独立指出占位 `pullback`
  漏了态射参数，已修正并写入卡片 notes。`lint_cards.py` → 45 卡 0 error（为旧式 arXiv 号 `math/0207078v1`
  扩展了 arxiv 字段校验）。
- 流程：7 名译手分包（s00–s09）→ 每节 `check_sections.py` + `compile_section.py` → 整篇 xelatex 三遍 →
  3 名独立审校逐句对读法文 TeX（`工程文件/reports/review-r1/r2/r3.md`，共 8 条问题，含 2 条 critical：
  s06 基本图图注的投影对象、s08 纤维积下标）→ 全部修正并复编译 → `check_terms.py` → 10 页人眼并排抽检。
- 参考文献 **21 条**逐条外核（arXiv / DOI / Numdam / zbMATH），15 条一致、6 条有出入（[B-L] 1974→1994、
  [Lau 2] 的 arXiv 号、[Lau 3] 已刊、[L-M] 1999→2000、[Il] 题名、[B-D] 缺年份），出入只登记不改原文。

## 2026-11-27 · SY02-45 Scholze 布尔巴基 1252《几何 Langlands 的证明》中译

- 新增工程 `08_source_code/SY02-45_Scholze布尔巴基1252几何Langlands的证明/`：Peter Scholze,
  *Geometric Langlands [after Gaitsgory, Raskin, ...]*, Séminaire Bourbaki 78e année (2025–2026) n° 1252,
  Mars 2026，56 页 12 节 + 参考文献。中译注本 **45 页**，xelatex 0 error。
- 编号条目 **57 条**（注 32、定理 14、定义 3、猜想 2、推论 2、假设 1、问题 1、命题 1、例 1），
  与 `工程文件/work/条目总表.tsv` 及 `check_sections.py` 双向对账；任务书所称「89 条」系按类型名出现次数粗估
  （含行首交叉引用），已在 `资料卡/04-术语文献勘误.md` §⑤ 说明口径。
- 术语 **123 条**开工前冻结（另 6 条 affinoid/perfectoid/diamond/prism/solid/isocrystal 本文未出现，单列）；
  `工程文件/tools/check_terms.py` 覆盖率 123/123、异译黑名单 0 命中；香蕉空间增量 19 条追加到
  `SY02-41/工程文件/work/术语外部核对_香蕉空间.md` 末尾（只记增量）。
- 资料卡五件套：`00-速览`、`01-结果清单`、`02-论证地图`（12 步路线 + 四支柱 + 依赖图 + 给 12_sandbox 的接入建议）、
  `03-条款索引`（57 条全覆盖）、`04-术语文献勘误`（冻结表 + 香蕉空间增量 + 56 条文献外核 + 2 处原文笔误 + 方法局限）。
- 对齐卡 1 张：`datasets/leanstmt/cards/statements/sch1252-g01.json`（gap 卡，几何 Langlands 等价陈述），
  Lean 形态 `datasets/leanstmt/lean/ShuyiFormal/Scholze1252/Gaps.lean`；`lint_cards.py cards --strict` 0 error。
- 流程：8 名译手分包 → 每节 `check_sections.py` + `compile_section.py` → 整篇 xelatex 5 遍 → 独立审校
  （`工程文件/reports/审校.md`）→ `check_terms.py` → 12 页人眼并排抽检（`工程文件/work/抽检记录.md`）。
- 参考文献 56 条逐条 Crossref / arXiv 外核，卷期页无误；2 处检索未命中的（Drinfeld 1983、Fargues 2025）经人工复核确认原文正确。


## 2026-11-27 · 术语对照表与对齐声明（对外发布）

- 新增 `01_corpus_zh/数语规范/术语对照_香蕉空间.tsv`（54 条）：英文 ↔ 本库译名 ↔ 香蕉空间译名，
  「关系」列分**一致 24 / 异名 2 / 分歧（本库冻结）11 / 分歧（保留原文）6 / 无专条 11**。
- 新增 `01_corpus_zh/数语规范/术语对齐声明.md`（v1.0）：说明为何**不重写既有译文**——
  外部来源自身不统一（同一站点“完全胚/完美胚”并存、“钻石”无专条）、教材写法彼此不同、
  仓库内四十余部译稿已互相引用；改为发布对照表让读者双向转换，并承诺新工程优先取外部写法。
- 璞玉条款的术语取词顺序随之调整：**新工程优先取香蕉空间写法，本库冻结值次之**（旧工程不回改，分歧在对照表里可查）。
- 新增校验脚本 `tools/term_align_check.py`：表头、关系取值、本库译名须在 `TERMS.tsv` 或工程
  glossary 有据、英文不重复。
- 顺带补齐 10 条此前只在工程 glossary、未进主干表的术语：完满环、倾斜等价、adic 谱、液态、
  Witt 环、Frobenius 态射、Huber 环、Tate 代数、刚性解析簇、Lubin–Tate 理论（主干表 215 → 225 条）。

## 2026-11-27 · 术语基清洁第二轮：排版规则、等级回填、正文迁移

- **排版规则改口**：`01_corpus_zh/数语规范/README.md` §3.2 原写「中文与拉丁之间一律不加空格」，
  与全库译文相反（实测 2871 个 tex：`Borel 子群` 265 : `Borel子群` 14、`Galois 群` 185 : 17）。
  改为「拉丁词与汉字之间加一个半角空格，单字母记号紧贴」，并记入 `_清洁/裁定表.tsv`。
- **termbase 等级回填**：`termbase.jsonl` 无 `level` 字段，`build_norm.py` 默认按 D 计，造成
  88 条「等级不一致」噪声。按 (外文, 中文) 匹配冻结表最好等级回填 120 行 → 冲突 138 → **85**。
- **正文术语迁移**：`tools/term_migrate.py` 按 `_清洁/正文迁移表.tsv` 的 20 条规则（支持 `re:`）
  改 280 个 `.tex`、约 1800 处：叠 842、局部系统 272、幂幺 236、摩天层 187、菱形 94、
  驯顺分歧 79、完满 63、固体 23、光滑 19、分次 116、常值层 13、leg 106。
  保护 `\yizhu`/`\footnote`；抽查 SY02-05 重编译 308 页 0 error。
- **冻结主干表**：新增 `terms_frozen_几何Langlands主干.tsv`（215 条，A 118/I 92/B 5），
  `build_norm.py` 的一外多中排序改为「冻结优先 → 等级 → 用例数」。
- **待裁**：`_清洁/` 三张表之外的 21 个热文件（SY02-42/43/44/45 在建）留待各工程完工自检。

## 2026-11-27 术语清洁（全库）

- 新增全库冻结表 `01_corpus_zh/terms_frozen_几何Langlands主干.tsv`（215 条，合并 SY02-26 的 207 条与 SY02-41 的 8 条，两工程冲突 0）。
- 新增 `01_corpus_zh/数语规范/_清洁/{裁定表.tsv,变体映射.tsv,正文迁移表.tsv}`：本次裁定 40 余条（stack=叠、affine Grassmannian=仿射 Grassmann 簇、unipotent=幂幺、tame ramification=驯顺分歧、leg 不译等），并记录既有冻结依据。
- `tools/build_norm.py`：一外多中的候选排序改为「冻结表优先 → 等级 → 用例数」，避免新工程用 A 级把全库裁决挤掉。
- 新工具：`tools/term_migrate.py`（按映射表迁移译文，保护 `\yizhu`/`\footnote`、长词优先、跳过近期改动文件、支持 `re:` 正则规则）、`tools/term_clean.py`（termbase 体检与变体归一）、`tools/term_intake.py`（外部教材术语表投稿箱导入，出 B 级冻结表与差异报告）。
- 正文迁移：`08_source_code` 284 个 `.tex`、1802 处（叠 842、局部系统 272、幂幺 236、摩天层 187、菱形 94、驯顺分歧 79、完满 73、固体 23 等），另 9 个工程 `glossary.tsv` 同步；SY02-42/43/44/45 等在写工程按 mtime 自动跳过。抽查 SY02-05 重编译 308 页、0 error。
- 台账：`CF-2026-11-23-01`（stack 栈/叠）与 `CF-2026-11-23-02`（affine Grassmannian）关闭；冲突总数 91 → 138（新增主要来自并入 215 条冻结表与「等级不一致」噪声），**一外多中由 23 高 + 5 中降为 0**。

## SY02-43《一般线性群的局部 Langlands 对应》（Zijian Yao 哈佛 2017 秋讲义）中译注本 + 29 张资料卡 — 2026-11-27

- **底本与译本**：Zijian Yao, *Notes on Local Langlands for GLn*，哈佛大学 2017 年秋学习讨论班讲义，作者自印、pdfTeX 排版（PDF 生成 2019-10-11），36 页，正文多处自述 work in progress。中译注本 **37 页**，xelatex 三遍 **0 error / 0 Overfull / 1 Underfull**。37 条编号结果（定理 10 + 引理 20 + 推论 6 + 命题 1）编号与底本逐条对齐；译注 5 条（橙色框）、本节重点 5 处（蓝色框）；原注 11 条全文译出置文末。
- **留白照录**：§3.3.2、§3.3.4、§3.4、§3.5.1、§3.6.1–3.6.2、§5、§6 底本只有标题或写明「to be added in second draft」，译本保留标题并标「底本此处未写」，不代拟正文。
- **疑误 4 条**：p25 超尖点支撑求和起点应作 $j=0$（底本作 $j=1$）、p26 注 10 应写 $(\Art^{-1}\chi_1\oplus\Art^{-1}\chi_2,0)$、p21「local number field」应为 $p$ 进域、p13 注 2 与 p28 注 11 被页脚截断；正文照排，仅会误导处加 A 级译注。
- **术语**：按用户要求先核香蕉空间（`bananaspace.org`）。该站由 Cloudflare 挡代理，改用浏览器读站内 API 逐词检索：50 个检索词**只有 8 个有专条**（局部域、导子、测度、深度、局部类域论、一般线性群、迹、特征标），**「超尖点」「容许表示」「Weil–Deligne」「惯性群」「驯惯性」「野惯性」全部零命中**——该站对 $p$ 进表示论覆盖极薄。有据者照用（惯性群、尖点表示、局部 Langlands 对应、Langlands 纲领、`L 函数` 空格写法），无据者沿本库冻结译名（超尖点、容许表示、非分歧、分歧的、新向量、L-参数）。逐条证据见 `工程文件/work/术语外部核对_香蕉空间.md`，与站内用词不一致的 4 处（`L 函数`/`L-函数`、惯性群/惯性子群、对应/纲领、佐竹/Satake）在 `资料卡/04-术语文献勘误.md` §五 说明理由。
- **资料卡**：`datasets/yao17/` **29 张**（23 概念 + 6 推导），五轨 O（总览与主陈述）/A（Weil–Deligne 侧）/B（自守侧）/C（分类与不变量）/D（惯性 Langlands 与类型）；每卡锚底本印刷页（1–36，PDF 页 = 印刷页），`anchor` 形如 `A p.8`；含 `MAP.md`（骨架图与六张推导卡位置）、`index.jsonl`、`md/` 渲染版、`tools/` 与 `workflow/`。`lint_cards.py --strict` 与仓级 `card_spec_check.py --set yao17 --strict` 均 **0 error / 0 warn**。
- **工程**：`源码/{main.tex,preamble.tex,macros.tex,sections/*.tex}`（front + §1–§4 正文 + §5–§6 标题 + 文献与原注）、`工程文件/{00_开工必读,BRIEF,STYLE_GUIDE}.md`、`work/{通读笔记.md,疑点清单.tsv（21 条，未解 0）,glossary.tsv（65 条）,术语外部核对_香蕉空间.md,原文/fulltext.txt}`、`资料卡/` 五件套。
- **台账与说明文件**：`RELEASE_REGISTER.csv` 第 147 行（SY02-43）；`03_translations_meta/SY02-43/投稿信息.md`；`_meta/文献补遗.tsv` 新增 **LL-C08** 并在 `04_playbook/20_朗兰兹纲领文献补遗_2026-11.md` 表内标「入库」；`datasets/README.md` 加 `yao17/` 一行与目录树一行；`.gitignore` 为成品 PDF 加一条例外（底本为未出版自印讲义，台账登记「随仓公开」）。
- **统计**：`make_stats.py --write` 后 **147** 部译注工程（133 部带完整 LaTeX 源码）、16,307 个跟踪文件 / 537.2 MB、2,778 个 `.tex`；`make_stats.py --check`、`tools/check_numbers.py`、`tools/check_compliance.py` 全通过（`build_norm.py --check` 未跑：该表是全仓跨工程统计，任何新增工程都会整体漂移，按 SY02-42 先例不回改）。
- **说明**：本批实物（27 个 SY02-43 文件 + 73 个 yao17 文件 + 台账 4 处改动）在一次并行会话的 `git add -A` 中被一并卷入提交 `7ad52005`（标题为「feat(termbase)」），故在此补记，便于日后按条目检索。

## 12_sandbox 形式化立项 + leanstmt 可复现工程文件（车道 A1）— 2026-11-27

- **立项**：`12_sandbox/docs/04_形式化立项_2026-11-27.md` —— 两条车道并行。**车道 A（地基）**：把 `datasets/leanstmt/` 做成「clone 后一条命令能跑」；**车道 B（定义库）**：从几何 Langlands 主干挑一条能走到底的链，把占位定义换成真定义。附节拍表（周一/三/六 19:00）、验收清单与五项止损（定义无底洞、陈述弱化、版本漂移、先建 API、语料膨胀挤占算力）。
- **判断依据**：L0/L1 已经过剩（43 部译注 / 2267 页 / 1764 张资料卡 / 43 张对齐卡），瓶颈在 L2 定义库与工程，故形式化不排在翻译之后。
- **车道 A1 完成**：`datasets/leanstmt/lean/{lakefile.lean,lean-toolchain,lake-manifest.json}` —— Lean 钉 `v4.36.0`，mathlib 钉 `d33c49ca43873d3746194325da62640cc893c9d9`（原 `shuyi/formal/lakefile.lean` 写 `@ "master"`，会漂），manifest 的 `inputRev` 同步为该 rev。A2 Dockerfile / A3 CI / A4 复现指南待做。
- **基线实测**（`lean` 直跑 + `LEAN_PATH` 指向已编译 olean）：8 个 `.lean` 全部 exit=0、0 error、**22 处 sorry = 22 张 gap 卡**；`grep -rn ":= PUnit"` 命中 **21 处**占位（`Witten2008/Gaps.lean`、`ScholzeFF/Gaps.lean`、`GNO1977/Gaps.lean`）——这是车道 B 的第一张账单。记录在 `12_sandbox/docs/工作日志.md`。
- **工具修正**：`make_stats.py` 的 Lean 计数只数 `lean/ShuyiFormal/**`，不再把 `lakefile.lean` 当陈述层源码。

## SY02-41《局部 Langlands 对应的几何化——Berkeley 讲义》中译注本 + 资料卡五件套 — 2026-11-27

- **底本与译本**：Peter Scholze 讲授、Tony Feng 记录的 *Geometrization of the local Langlands correspondence*，UC Berkeley 课程（首讲 Oct 30、末讲 Feb 12，讲义只印月日，按周一/周五排课推断为 2020–2021 学年），自印 pdfTeX 1.40.17，2022-03-19 生成，148 页 / 27 讲 / 484 条编号条目。中译注本 **152 页**，xelatex 三遍 **0 error**，11 处 Overfull（均数个 pt）；24 幅手绘示意图全部 TikZ 重绘（`\figP{...}`，图内英文标签中文化），译注 30 条（A/B/I 分级），术语表 215 条。
- **术语**：沿用 SY02-26 已冻结译名（完满空间、菱形、倾斜、adic 空间、等晶体……），开工前按用户要求先核香蕉空间（bananaspace.org）：其用词为「完全胚空间／钻石／斜置／正置／进制空间」。判据取**导航框、正文例句与 transbox**（页面「块」明列 shtuka = 块、leg = 爪；「错致层」= perverse sheaf；「解析叠」transbox 给 analytic stack = 解析叠、condensed anima = 凝聚态生象），逐条对照与取舍理由记入 `资料卡/04-术语文献勘误.md` §二。结论：核心五词从本库（跨工程一致性），本库无先例者（解析环/解析叠/棱镜/凝聚态生象）采香蕉空间。
- **逐页对译**：每页原文用 `p.NN` 边注标出，可与底本逐页对照；`\srcpage` 页锚 148 个全部落位。
- **外部核验**：22 条参考文献全部核到卷期页——Crossref 为主，Crossref 未收录的（Münster J. Math.）与疑似著录错误（RR96 页码）转 zbMATH；纠正 2 条底本著录（RR96 页码、BFHHLWY 缺卷期），核实 4 条讲义/预印本（DHKM arXiv v3、F17 法文预印本、S17 与 Berk 站点 PDF 均 200）。另核原文本体：开课年份未印，用 27 个日期与 2020–2021 学年周一/周五排课比对，25 个吻合、2 个（Nov 5、Nov 21）疑为 Nov 6/Nov 20 之误。原文 39 处笔误与内部不一致（如 p.40/p.41 的 $\mathcal O(1/(n-1))$ 与 $\mathcal O(1/n)$、p.109 的 $j\colon U\hookrightarrow\Bun^b_G$）逐条登记，正文照原文排印，仅会误导处加 A 级译注。
- **资料卡五件套**：`00-速览.md`（一页读懂 + 3 小时讨论班路线）、`01-结果清单.md`（135 条主要结果，每条带原文页）、`02-论证地图.md`、`03-条款索引.md`（484 条全覆盖）、`04-术语文献勘误.md`（术语冻结表 + 香蕉空间对照 + 22 条文献核验 + 39 条勘误）。
- **对齐卡**：3 张 gap 卡进 `datasets/leanstmt/cards/statements/scholzeff-g01..g03.json`（FF 曲线上 $\mathrm{Pic}\cong\mathbb Z$、$GL_n$ 超尖 ↔ $n$ 维 Weil 表示、几何 Satake 的 Tannaka 形式），Lean 语句经 `lean` 直跑 exit=0（`lake` 因 mathlib 包 git 检出失败，改 `LEAN_PATH` 指向已编译 olean），盲回译由独立 subagent 完成；`lint_cards.py --strict` cards=43 errors=0；`check_lean.py` 静态 0 problem。
- **工程**：`源码/{main.tex,preamble.tex,sections/*.tex}`、`工程文件/{BRIEF.md,STYLE_GUIDE.md,work/,reports/}`（27 份逐讲报告 + 215 条疑点清单 + 条目总表）、`工程文件/tools/{check_sections.py,diff_items.py,index_items.py}`（编号/页锚/交叉引用/禁用命令四类自动核验；检查器 v3 支持 fact / exercise / 条目回指去误报）。**新发现并修好的结构缺口**：原文有独立条目类型 Fact（第 19、20 讲共 5 条）与 Exercise，preamble 补 `\newtheorem{fact}[theorem]{事实}`、`\newtheorem{exercise}[theorem]{练习}`，否则全讲编号会整体错位。
- **台账**：`03_translations_meta/SY02-41/投稿信息.md`（推荐等级 A）、`RELEASE_REGISTER.csv` 第 146 行登记。

## SY02-15《相对朗兰兹对偶》v1.1 校对 + 卡片外部核验 + 思维导图/研读笔记 — 2026-11-27

- **校对**：4 路并行逐章改稿，共 **95 处**（ch01–04 20、ch05–08 45、ch09–12 10、ch13–15 20），每处在 `工程文件/work/reports/校对v1.1_*.md` 记「行号｜原文页/英文原句｜原译｜改译｜依据」。主要修正：不交并→无交并、Hamilton→哈密顿、示性函数、$\mathbb F_p$ 上划线、raviolo 图题、几何 Satake 等价全称、图示箭头/三角图还原、漏译与病句。重编译 **65 页、0 error / 0 Overfull**；v1.0→v1.1 文本 diff 172 块。
- **译名**：按香蕉空间（bananaspace.org）约 120 个标题核对，采用「无交并」「几何 Satake 等价」；「栈」保留并注「叠」、「仿射 Grassmann 流形」收异名「仿射 Graßmann 形」；记录见 `工程文件/work/术语外部核对_香蕉空间.md` 与 `work/glossary.tsv`（新增奇迹对偶、摩天楼层、超球空间）。
- **卡片外部核验**：4 条独立审计轨（O+A 10 卡 / B 8 / C 10 / D 6），覆盖 **34 卡、95 条断言**：supported 56、partial 28、unverifiable 6、conflict 5。5 条 conflict 已就地改卡：`shearing`（改为 $\operatorname{SHV}(X_F/G_O)\simeq\mathrm{QC}^{	ext{fatslash}}(\check M/\check G)$，BZSV (11.19)）、`e3-structure`（$E_3$ 不推出对称幺半）、`derived-satake`（只到 monoidal）、`hyperspherical-structure`（$S$ 是 $H$-表示）、`hyperspherical-variety`（$T^*X$ 加条件）。另按审计加限定 6 处（8.19 单向、秩一自由 We expect、例 11.17/11.18 笔记自算、内积只对 $T_Ve$、$L(z,\check M)$ 是行列式商、provenance B→A）。`verification.jsonl` 47 卡 / 34 audited / 95 断言；`lint_cards.py` 47/0/0。
- **E 轨补核（第二批）**：`audit-e` 覆盖 13 卡 28 条断言（supported 18、partial 7、unverifiable 3、conflict 0；1 条 major 为 D 轨 `trace-formula-hom` 重复计数，已去重）。累计 **45 卡 / 123 条断言**：supported 74、partial 35、unverifiable 9、conflict 5。未核验的 2 张为推导卡（`l-sheaf-fiber`、`zeta-unfolding`，卡内推导 E3）。据 E 轨给 `fixed-points`、`l-sheaf`、`whittaker-sheaf`、`tate-example` 补 4 条 pitfall 限定。
- **新增资料卡两件**：`资料卡/05-思维导图.png`（3000×1810，六支，生成脚本 `datasets/lawrge24/tools/make_mindmap.py`）与 `资料卡/06-研读笔记.md`（12 节 + 校对/核验记录，含可再生产 A/B/C 与 5 个可检验问题，所有断言标原文页或外部文献）。
- **成品**：`成品/相对朗兰兹对偶_LAWRGE2024_v1.1.pdf`（65 页，A4，2,151,201 B）；v1.0 保留。成品 PDF 仍按 `.gitignore` 不入库，Release 状态不变。
- **台账**：`03_translations_meta/SY02-15/投稿信息.md` 升 v1.1；`RELEASE_REGISTER.csv` 第 116 行补校对/核验/两件资料卡；`datasets/README.md` v0.27 行与 `datasets/lawrge24/README.md` 核验表同步。

## SY02-15《相对朗兰兹对偶》（LAWRGE 2024 工作坊笔记）中译注本 + 47 张资料卡 — 2026-11-27

- **底本与译本**：*LAWRGE 2024 NOTES — Relative Langlands Duality*，Ben-Zvi / Sakellaridis / Venkatesh 主讲的工作坊参会者笔记（2024-12-03，73 页，15 讲，无 arXiv、无正式出版信息，开篇自述「极不完整、未校订」）。中译注本 65 页（封面 1 + 译者说明 1 + 目录 2 + 正文 61），2026-11-21 v1.0、2026-11-22 补译注标记；0 error / 0 Overfull / 0 Missing character / 0 未定义引用，167 个编号对象与原文逐条对齐，图 12 张、脚注 1–12 保号、译注 3 条、疑点清单 12 行（未解 0）。
- **本轮不重译**：用户提供的 PDF 与工程内 `工程文件/work/原文/chNN.txt` 逐讲核对——15 个标题逐字相同，末段几乎逐字相同且同带字体缺字 `��Fq`，确认同一底本、同一抽取链；仅补卡片层与登记。
- **新增 `datasets/lawrge24/`**：**47 张卡**（41 概念 + 6 推导），六轨 O（总览）/A（TQFT 与算术–拓扑字典，§1–§3）/B（raviolo、Hecke、Satake，§4、§7）/C（球簇与对偶群，§8–§10）/D（Plancherel 与局部范畴化，§8、§11）/E（周期层与 L-层，§5、§12–§15）。一卡一 JSON，锚**原文 PDF 页**（1–73）；`quote` 逐字取自原文分页文本并经 lint 逐条命中；概念卡正文 400–800 汉字、`key_points` 5、`pitfalls` 3、`related` ≥4；推导卡 7 步、每步带 `locator` 与 A/B `provenance`。`lint_cards.py` → **cards=47 errors=0 warnings=0**；`index.jsonl` 47 条、`taxonomy.md` 六轨总表、`verification.jsonl` 47 条全 `source-only`；附 `README.md`、`SCHEMA.md`、`_BRIEF.md` 与 5 个工具脚本。全部 `status: draft`——原文自述不完整，卡片只作读懂笔记的地图，不作定理级引用。
- **译名核对**：按用户要求先查香蕉空间（bananaspace.org），22 词记录见 `工程文件/work/术语外部核对_香蕉空间.md`；采用「无交并」「几何 Satake 等价」（全称），保留「栈」并注「叠」、「仿射 Grassmann 流形」收异名「仿射 Graßmann 形」。该站对相对 Langlands 覆盖极薄（搜「朗兰兹」仅命中「局部类域论」一条），记录中如实标注缺口，不伪称社区标准。已发布 v1.0 正文不动，术语统一留 v1.1。
- **台账**：`RELEASE_REGISTER.csv` 第 116 行补资料卡信息；新建 `03_translations_meta/SY02-15/投稿信息.md`；`datasets/README.md` 登记 `lawrge24/`（v0.27）。
- **统计**：`python make_stats.py --write` 重算 `_meta/stats.json` → **143 部工程（129 部带源码）/ 15,887 个跟踪文件 / 约 531 MB / 46 个数据集 / 1,777 张资料卡**；`DATASHEET.md` 升 v1.5.0。

## SY02-38《朗兰兹纲领入门课程讲义》（Anschütz, 含 Heuer 三讲）中译注本 + 53 张资料卡 — 校对轮 2026-11-27

- **本轮内容**：译名对齐中文数学社区 + 四路独立校对（104 条意见：严重 5 / 中等 43 / 轻微 52），按意见修稿并复核排版。
- 译名：以仓内 `01_corpus_zh/数语规范/TERMS.tsv`（2214 条）与 138 部源码的用字频次交叉，外部抽查 GRID 名词库；确认本库与中文数学社区一致采用「人名/定理名保留拉丁，普通名词译中文」，故 Hecke/Langlands/Satake/Frobenius 等不改汉字。改 2 处：`幺幂根基`→`幂幺根`、`Hermite 对称域`→`埃尔米特对称域`（正文 6 处 + glossary + 6 张卡）。报告 `工程文件/work/reports/译名社区对照.md`。
- 校对修订要点：`lecture03` 的 $|\det|^{-1/2}|ci+d|$ 关系式方向、`lecture04` 的 $Y$ 矩阵分解符号、`lecture05` 恢复底本原式 $\Af^S=\Q\otimes_{\Z}\widehat{\Z}^S$（第 1 轮误判为笔误，本轮推翻）、`lecture08` 的 $E^{(p-1)}\!\to\!E^{(p^{-1})}$ 12 处、`lecture12` 的 Satake 多项式通项 $X^i\!\to\!X^{n-i}$、以及全书 `等类→同构类`、`单根→幂幺根` 等通稿。四份报告在 `工程文件/work/reports/校对_rev-{a,b,c,d}.md`。
- 排版：中文粗体改用 `\setCJKmainfont{SimSun}[AutoFakeBold=2.5]` 后生效；PDF 第 24 页 2.17pt vbox 溢处以 `\vfuzz=3pt` 抑制（已在流程记录中注明属抑制而非消除）。
- 复编译：**101 页、0 error、0 Overfull**；疑点清单 39 条（全部已解）、errata 38 条；`lint_cards.py` 53 张 0 error、`verify_quotes.py` 179 条 0 问题。

## SY99-04《上同调类域论讲义》（Raskin, MIT 18.786）中译注本 + 27 张资料卡 — 2026-11-27

- 新增 `08_source_code/SY99-04_上同调类域论（Raskin 讲义）/`：Sam Raskin 讲授、Oron Propp 整理的 *Lectures on Cohomological Class Field Theory*（MIT 18.786《数论 II》2016 年春季课程讲义，2017-08-21 整理版，**119 页 / 23 讲 / 印刷页 1–115**，经 MIT OCW 公开）全文中文译注本，**91 页**。首译 2026-11-25（自动流程 + 人工合稿），本轮为**校对轮**。
- **核对底气**：找到 MIT OCW 上公开的同一份底本 PDF，`pdftotext -layout` 重抽一份排版保真文本（349,524 字节 / 6,022 行），`pdftoppm -r 150` 逐页渲图，**23 讲逐讲对照页面核对**（页眉页码关系 physical = printed + 4）。旧流程只有文本层抽取，公式上下标普遍错位；本轮全部按原图重排。
- 编译：`cd 源码 && xelatex main` 三遍 **91 页 / 0 error / 0 undefined reference**；`pdftotext -enc UTF-8` 与工程内成品 PDF **文本逐字节相同**（源码可独立重建成品）。成品 `成品/SY99-04_上同调类域论（Raskin）_中译注本_2026-11-26.pdf`，681,798 字节，sha256 `788574fecfa6d9dfb995a6b4e4e9d517dc01577764cdd032ab450bdeb2a24205`。
- **校对轮统计**（`工程文件/ERRATA.md`，29 条，逐条带讲次与 `源码/chunks/` 行号）：原文排印/表述有误 **22** 处已订正并留 `% [原文疑误：…]` 注释（不进 PDF）；交换图按原 PDF 复原 **4** 幅（第 18 讲推论 18.7、第 19 讲断言 19.4、第 20 讲断言 20.13、第 23 讲断言 23.10；第 17 讲断言 17.2 的图另计于正文改写）；原文如此、仅加注 **2** 处；抽取乱码已核无误 **1** 处。原先 14 条 `% [TODO: 公式待核]` 全部结清。
- 典型的四处易看错的图（旧译全错，均按原图复原）：断言 19.4 上下排左右顺序与箭头方向、竖直箭头是 lcft 同构「$\|$」；断言 20.13 蛇引理图另有整行 $0\to0\to0$、$\varphi$ 在下排向左箭头、$\psi$ 在右列第二处竖直箭头；断言 23.10 左端花括号把同两项括在一起并标 $\times[F(\zeta_p):F]$（旧译把标签错当同层箭头间的映射）；断言 17.2 的复合是「包含 + 两个范映射」，故取 $m$ 次幂而非 $n$ 次幂。
- 新增 `datasets/raskin_lcft/`：**27 张资料卡**（概念 12 + 推导 5 + 勘误 10），五轨 A（第 1–5 讲 局部类域论与希尔伯特符号）/B（第 6–12 讲 同调代数工具）/C（第 13–17 讲 无界复形 Tate 上同调与消没定理）/D（第 18 讲 范数群与 Kummer）/E（第 19–23 讲 布劳尔群与两个不等式）；印刷页 1–107 覆盖 81 页，27 个推导步骤（每步带 `locator` 与 A/B/C 来源）、22 条定理陈述、70 条 pitfalls、13 条 gaps；`lint_cards.py --strict` **0 error / 0 warn**、`index.jsonl` 27 条、`render_md.py` 27 卡；附 `SCHEMA.md`、`MAP.md`（逐讲矩阵）、`workflow/PRODUCTION.md`。
- 术语：译前冻结 102 条（sha256 前 16 位 `7820a349c8c20eaa`）并追加 7 条，共 **109 条**（`工程文件/work/glossary.tsv`）；`cocycle` 全书统一「上闭链」；$X^{hG}$（上标，不变子模）与 $X_{hG}$（下标，余不变商）分列，不混用。
- 台账：`RELEASE_REGISTER.csv` 增 SY99-04 一行（讲义；演绎作品，底本权利归原作者；风险中；L2 公开·受限（可撤下）；**成品随仓公开，成品在仓=是**，底本 PDF 属 L4 禁入不入库）；`03_translations_meta/SY99-04/投稿信息.md` 已建；`datasets/README.md` 的「数据集类型」表与目录树各加一行；`datasets/README.md` 版本记 `v0.28`。
- 口径：统计跑 `make_stats.py --write` 重算 `_meta/stats.json`，本条目里的数字随后由 `check_numbers.py` 校验。

## SY02-39《Drinfeld chtoucas 与 Langlands 对应》（Lafforgue, IHES/M/02/45）中译注本 + 18 张资料卡 — 2026-11-26

- 新增 `08_source_code/SY02-39_Drinfeld-chtoucas与Langlands对应（Lafforgue）/`：Laurent Lafforgue 2001 年 2 月在孟买 Tata 基础科学研究所十二小时课程的法语笔记（IHES 预印本 **IHES/M/02/45**，Juin 2002，57 页 PDF / 印刷页 1–56）全文中文译注本，**42 页**。
- **底本抢救**：原 PDF 文本层由 2002 年 Ghostscript 5.10 以 **Type3 位图字体**生成，`pymupdf`/`pdftotext`/`mutool` 抽取全部乱码（`tesseract.js` 路线输出空文本）；改为 150 dpi 灰度渲染 57 页 PNG，6 批子代理逐页读图转录 + 主译逐页复核，`\origpage{1..56}` 共 56 个连续无重。
- 编译：MiKTeX `xelatex` 两遍 **42 页 / 0 error / 0 Overfull / 0 Underfull / 0 undefined / 0 缺字**；`\proofname` 改「证明」，PDF 内 `Proof.` 计数 0。修掉的坑：`\centering` 放进 `p{}` 单元格导致 `Extra alignment tab`（改用 `\multicolumn{1}{c}{}`）；正文直写 Unicode `φ`/`τ` 掉字（改 `$\varphi$`/`$\tau$`）；`\ul` 原子盒不可断行导致 121.6 pt Overfull（拆两段 + `\linebreak[0]`）。
- 译注 **42 条**；原文 **9 处笔误**照录并加注（p.9 展示式缺 $\subset$、p.20 `comment $u$ dégénère` 应为 $v$、p.21 两个 (ii)、p.27 $\mathcal F_s$ 疑为 $\mathcal E'_s$、p.33 「凸」与图不符、p.37 `ne présente par`、p.40 `peut-être transformé`、p.41 $M,M'=2$、p.55 `Landlands'`），登记于 `工程文件/reports/02_疑点清单.tsv`（16 行，未解 0）。
- 新增 `datasets/lafforgue02/`：**18 张资料卡**（概念 14 + 推导 4），两轨 A（对应/chtouca/截断/可忽略性/迹公式）/B（fourre-tout/完整同态/$\varphi$-格/退化子/紧合性赋值判据）；`lint_cards.py` **0 error**、`index.jsonl` 18 条、`render_md.py` 18 卡；附 `SCHEMA.md`、`MAP.md`、`workflow/PRODUCTION.md`。
- 术语：`chtouca`、`fourre-tout` 保留原文不译（循 SY02-18 对 `shtuka` 的先例）；`cohomologie essentielle` = 本质上同调、`cohomologie négligeable` = 可忽略上同调。
- 台账：`RELEASE_REGISTER.csv` 增 SY02-39 一行（讲义；演绎作品，底本权利归作者与 IHES；风险低；L2 公开·受限（可撤下）；成品随仓公开）；`03_translations_meta/SY02-39/投稿信息.md` 已建。统计跑 `make_stats.py --write` 重算（**142 部工程 / 128 部带源码 / 1,676 张卡 / 42 个数据集**）。

## SY02-38《朗兰兹纲领入门课程讲义》（Anschütz，含 Heuer 三讲）全书中译 + 53 张资料卡 — 2026-11-26

- 新增 `08_source_code/SY02-38_朗兰兹纲领入门课程讲义/`：J. Anschütz *Lecture notes for an introductory course on the Langlands program*（2020-07-22 修订稿，**103 页**，其中第 7、8、10 讲由 Ben Heuer 撰写）的全文中文译注本。口径号 LL-E02（原判「候补」，本轮立项）。
- 流水线：`translate_kit.py prep`（103 页 → `work/pages/pNNN.txt`、`fulltext.txt` 6,032 行、18 块）→ 通读（`通读笔记.md` 六节含机器可读 YAML）→ `疑点清单.tsv` **25 条全部 `已解`** → 术语冻结（`glossary.tsv` 约 100 行、`definitions.tsv` 21 行，对齐 SY02-09 与 SY02-24）→ 分章译（Lead 讲 1–2；7 名译手分讲 3–12）→ 编译校订 → 资料卡 → 登记。
- 编译：`xelatex` 三遍 **101 页（含术语索引 1 页） / 0 error / 0 Overfull / 0 Undefined control**（3 处 Underfull 无害）。修掉的坑：`unicode-math` 下 `\Z`、`\R` 紧跟 `_ ^ \widehat` 触发 `\__um_group_begin:`，整套退回 `amssymb + mathtools` 的 CM 数学；`\t \k \b` 与 LaTeX 内置命令冲突；elegantbook 默认封面留 `example-image` 灰框 → 自绘 titlepage；5 处 Overfull（`aligned` 断行、`smallmatrix`、`gathered`、`emergencystretch`）。
- 译注约 **90 条**，其中 6 条记原文笔误（`errata.tsv`：p.22 `ωω^k`→`ω^{⊗k}`、p.43 `Γ_0(m)` 的 `c≡1`→`c≡0`、p.68 `E(F_p)`→`E[p](\bar F_p)`、p.81 `G_k` 求和下标、p.82 定理 10.8 的 `ℓ/p` 混用、p.89 Casimir 中间步），正文按校正后含义译、原文写法留在译注。存疑未擅改 4 处：p.59 定理 (2) 的 `Γ(N)∩Γ₀(pⁿ)`、p.60 遗忘态射方向、p.62 脚注 14 底本缺正文、p.74 单射性一步。
- 新增 `datasets/sy0238/`：**53 张资料卡**（概念 48 + 推导 5），十轨覆盖 adèle 化/自守表示/Hecke 代数/模形式/Galois 表示/模 p 与 Deligne–Serre/一般群与 L-群/Shimura 簇；`lint_cards.py --strict` **0 error**，`verify_quotes.py` 核 **179 条** `sources[].quote` 逐字命中、0 问题；附 `SCHEMA.md`、`SOURCE.md`、`notes.md`（核对与勘误节）、`errata.tsv`（28 行）。
- 新增思考链两条（`09_thinking/chains/`，并登记 `index.csv`）：`SY02-38-WF01`（字体退回 CM、页标记用注释、疑点清单先清零 三条决定性判断；6 决策 / 6 自纠）、`SY02-38-KB01`（本地知识库插件 `kb_locate/kb_ctx/kb_get` 六用例实测：**覆盖率与答案性脱钩**，100% 覆盖率可命中错误条目；6 问题 + 5 建议）。
- 台账：`RELEASE_REGISTER.csv` 增 SY02-38 一行（讲义；演绎作品，底本权利归原作者；风险低；L2 公开·受限（可撤下）；**成品随仓公开，成品在仓=是**，`.gitignore` 增白名单）；底本 PDF 属 L4 禁入，不入库。
- 统计未手改：跑 `make_stats.py --write` 重算 `_meta/stats.json`。

## GRASSMANN-精读《Grassmannians, Moduli Spaces and Vector Bundles》全书精读 + 90 张资料卡 — 2026-11-26

- 新增 `08_source_code/GRASSMANN-精读_格拉斯曼模空间与向量丛精读/`：Clay Math. Proc. 14（AMS/Clay 2011，9 篇独立论文，中译本 170 页）的逐章精读与审校工程。BRIEF（Phase 0–4 与质量门）、STATUS（全部完成）、9 个工具、13 份任务书、`产出/{导读,批注,笔记,汇总}` 71 个文件。
- 九章并行（9 个 subagent；并发上限 8，ch9 在 reader8 交卷后补位）：每章六件套 = 导读（≥1200 字）+ 批注（≥12 条，五类）+ errata（10 列）+ 笔记（≥1500 字）+ 卡片候选 + 章报告。总产出：导读 **15,669** 汉字、笔记 **19,421** 汉字、批注 **159** 条、errata **58** 条。
- errata 合并（`tools/merge_errata.py`）：**58 条**，high 2 / medium 18 / low 38；类型 original-error 22、translation-error 14、term 11、formula 5、typo 4、numbering 2；`existing-note-wrong` **0 条**（81 条已有译注逐条复核，内容全对；仅 ch05 有 5 条页码元数据 +1）。三条实质发现：ch2 两处「把点对粘合」实为「用 $\mathbb{P}^1$ 接桥」（high）；ch4 定义 5.1 的 $\beta\in A$ 与权 $\alpha\in t^*$ 类型错位；ch9 §4 扭转符号与 §6 算例维数 6≠5。
- 新增 `datasets/grassmann/`：**90 张资料卡**（73 概念 + 17 例子），十轨 A + 1–9，90 张渲染 Markdown，`MAP.md`（三条路线 + 15 条跨章依赖）、`index.jsonl`、`validate_cards.py` / `build_index.py` / `render_md.py`；`--strict` 0 error。
- 新增思考链 `09_thinking/chains/GRASSMANN_2026-11-25_九章精读流水线.md`（并在 `index.csv` 登记）：九章并行、errata 10 列口径、四组卡手、页表偏差（ch4 +2、ch9 −6）等 6 条决策与 6 条自纠。
- 统计未手改：跑 `make_stats.py --write` 重算 `_meta/stats.json`；`00_README.md`、`DATASHEET.md` 与 `datasets/README.md` 的计数同步（39 个集 / 1,563 张资料卡，以 `make_stats.py` 实测为准）。

## SY02-36《约化群的 Kloosterman 层》（Heinloth–Ngô–Yun）全书中译、入库与资料卡 — 2026-11-25

- 新增 `08_source_code/SY02-36_约化群的Kloosterman层`。底本是 Jochen Heinloth、Bao-Châu Ngô、Zhiwei Yun 的 *Kloosterman sheaves for reductive groups*（arXiv:1005.2765v1，2010-05-16，**58 页**；已发表版 *Ann. of Math.* **177** (2013) 241–310）。入库前已核查全库与知识库：**无既有译本、无资料卡**（`grep -ril kloosterman` 只命中引文），故为**新译**，不是校订。
- 译本 `源码/main.tex`（ctexart + fandol）分 15 块（`源码/chunks/ch01–ch15`），覆盖 §0 引言到 §11 四个附录与 36 条参考文献；`工程文件/work/` 下有 `fulltext.txt`、`pages/`、`glossary.tsv`（37 条）、`definitions.tsv`（15 条）、`通读笔记.md`、`疑点清单.tsv`（11 条，全部已解）、`contracts/ch01–ch15.md`（全部 `状态: 已审`）。
- **编号逐条对齐原文**：主定理沿用全局编号 1–4；引理/命题/推论/定义/注/猜想与编号公式**共用一个按节计数器**，用 `\newtheorem{lemma}[equation]` + `\numberwithin{equation}{section}` 复现；引言置为 §0（`\setcounter{section}{-1}` + `\thesection` 对负号的处理）。终稿把 §0–§11 的每一条编号（1.1–11.2）与原文核对为连续且逐条同号，缺号只出现在原文本身缺号处。
- 编译：`xelatex` 三遍 **61 页 / 0 error / 0 缺字 / 0 undefined / 2 Overfull（0.82pt、2.41pt）**。修掉的坑：`\AA` 与 LaTeX 内置 Å 冲突（改 `\Aff`）、`\Vec` 已被宏包占用（改 `\renewcommand`）、tikzcd 引号标签内不能出现 `]` 与裸括号（加花括号保护）、8 处超宽公式改 `aligned/split`。
- 三条**译注**（均带 `[来源：…]`）记原文笔误：注 2.5 的 $I(1)/I(0)$ 应为 $I(1)/I(2)$；注 5.14 引作 "Definition 2.2" 实为定义 2.4；§11 第二步末句「$=-1$」与小标题「$=0$」及代入结果矛盾，按 $0$ 译。另有 15 条 `\routenote` 标出每块对应的原文页码。
- 资料卡五件套 `资料卡/{00-速览,01-结果清单,02-论证地图,03-条款索引,04-术语文献勘误}`：00 含节级页码对照（原文 pX / 译本 pY）与「已证 vs 猜想」分流；01 列全 53 条编号陈述（定理 4、命题 4、引理 19、推论 6、定义 1、注 14、猜想 4、表 2）；03 为 60 余条编号环境的条款索引 + 编号公式缺号说明 + 译注/路线注清单；04 含 37 条术语、36 条文献分组与 7 条勘误。
- 台账：`RELEASE_REGISTER.csv` 增 SY02-36 一行（arXiv 预印本；演绎作品，底本权利归原作者；风险低；L2 公开·受限；**成品不公开，成品在仓=否**）。底本 PDF 属 **L4 禁入**，按 `COMPLIANCE.md` R1/R2 **不入库、不给直链**；成品 PDF 存 `成品/`（被 `.gitignore` 忽略）本地交付，源码与资料卡随仓。
- 统计未手改：跑 `make_stats.py --write` 重算 `_meta/stats.json` 与 README 的数字块，再跑 `tools/build_site.py` 刷新站点。

## SY02-17《仿射 Grassmann 簇与几何 Satake 等价》全本校订 + 17 条 nLab 译注 — 2026-11-25

- 校订 `08_source_code/SY02-17_仿射Grassmann簇与几何Satake等价`（朱歆文 Xinwen Zhu，arXiv:1603.05593v2，95 页）。v1.0 已交 89 页全译（2026-11-22），本轮是**逐行校对 + 批注**，不是重译；全文 22 个 chunk（3,318 行）读完。
- 结构对账（`scripts/check_align.py`）：定理类环境两侧各 **212 个**，label 序列逐位相同、类型逐一相同；显示公式原文 **220** / 译文 **297**（多出部分是 `\varinjlim`、`\xymatrix`→tikz、`split`→`array` 等写法差异，无整条漏译）；`\label` 原文 214 / 译文 215，无缺失。
- 文字修正 **13 处**（`scripts/fix_text_round1.py`）：§5.4 一句语义拧了（「显出……对称性的对称性」）、§5.1 `strata` 未译（→层片）、§2.3 脱字「这也命题等价」、§0.3 定冠词直搬（「那个圆盘」→「圆盘」）、§1.3 语序等；机械体检（`lint_cjk.py` / `lint_english.py`）命中 0。
- 参考文献 **22 条**重写（`scripts/check_bib.py` 两级核对 + `fix_bib.py`）：v1.0 系统性把「会议年」当「出版年」并丢丛书名——BBD 1981→**1982**（Astérisque 100）、KL 1979→**1980**、Sp/Ti 1977→**1979**、SGA4.5 补「Lecture Notes in Math. 569 / Cohomologie étale」等，导致 `,  (1977), 3--27.` 空括号；preprint 条目补回 MVy 的 arXiv:0712.4160、RZ 的「Appendix to Z11」、Sch/St 的链接、Yu 的 These Proceedings。复算 **硬问题 0 / 可选项 7**（题献类）。
- 原文笔误 **2 处**按纪律分流：§1.3 例 1.3.12 的 $\pi_0(G)=\bZ$（实质错误）按文意译出并**加译注**、登记疑点清单（E5）；§5.6 的 $(A_2)$（漏 `\m`）直接补正并登记 `work/typos.txt`（E6）。
- **17 条译注**（`\zy`，manyfoot 独立序列，译1–译17 连续，每条带 `[来源：…]` 或 `[译者按`）：14 条据 nLab（词条名 + 永久链接 + last revised 日期），3 条为译者按 + A 级文献。查证时逐页读过原页，实测 `central extension`（2025-02-16）、`Langlands dual group`（2014-09-07）**只有导引/参考文献而无定义**，`fusion product` **无词条（404）**，均如实记录、不冒充依据；Stacks `Tag 022Y` 实测为 §39.10 *Actions of group schemes*，未引。细则见新增 `资料卡/05-卡点与nLab批注.md`。
- 排版：新增 `\usepackage{xurl}`（译注里的长 URL 需任意位置断行，缺它会新增 Underfull）；重编译 **90 页 / 0 error / 0 Overfull / 0 缺字**，Underfull 4 条（全在参考文献区，与 v1.0 同）。
- 资料卡 5→**6 件**（新增 05），`04-术语文献勘误.md` 补 E5/E6 与文献第二轮审计；`精选片段.md` 8→**12 条**判定链（nLab 空壳、会议年 vs 出版年、原文笔误分流、xurl）；新增 `工程文件/reports/校订报告_R2_2026-11-25.md`；BRIEF 补译注机制/xurl/笔误分流三条坑。
- 台账：`RELEASE_REGISTER.csv` SY02-17 行更新（90 页、译注 17、参考文献硬问题 0、勘误 E1–E6、复核日期 2026-11-25）；成品 `成品/…_v1.1.pdf` 本地交付，v1.0 一并保留，成品仍不入仓。

## SY04-04《膜与层》（Nekrasov–Okounkov）全书校订、入库与资料卡 — 2026-11-24

- 新增 `08_source_code/SY04-04_膜与层（Nekrasov–Okounkov）`。底本是 Nikita Nekrasov、Andrei Okounkov 的 *Membranes and Sheaves*（arXiv:1404.2323v1，2014-04-09，**77 页正文 / 9 节 / 39 条文献**）。与多数工程不同，本篇**来件已带完整中译**（`源码/MDT_zh.tex`，3,114 行、87 KB、65 页），本轮工作是**对照校订 + 修编译 + 出资料卡**，不是重译。
- 编译：来件 PDF（65 页）与来件源码对不上——在当前 LaTeX2e（2026-11）下源码编不过。三类根因已修：①**158 处**数学上下标后紧跟裸文本字体宏（`ds_\textup{TN}^2`、`\tO_\MM`）未加花括号；②§2.3 交换图 `tikzcd` 箭头指向空网格，报 `No shape named tikz@f@1-3-2`，按三行网格重排并给标签内宏加括号；③`\newcommand{\bPhi}{\mathbf{\Phi}}` 在 TU 编码下无希腊大写字形，改 `\boldsymbol{\Phi}`（原报 6 条 `Missing character: There is no ^^H`）。修后 `xelatex` 两遍 **65 页 / 0 error / 0 缺字 / 0 undefined**（已在仓内 `源码/` 实测复现；成品 PDF 按 R3 不入库）。
- 结构审计：`\label` 129、`\ref` 71、`\eqref` 95、`\footnote` 9、`\begin{equation}` 67 **与底本逐项相等**；`\cite` 55（底本）对 54 的差额来自底本一段被作者 `%` 注释掉的正文，非漏译；`\bibitem` 39 条键集一致。编号陈述 **21 条**（底本 23 条，其中 2 条引理被原作者 `%` 注释）。
- 校订 **20 处（P1 16 / P2 4）**，另 3 条核验后判定不改（共 22 行记录，见 `工程文件/校对报告.md`）：扭结→扭变（twisted 误作 knot）、外部代数→外代数、minimal resolution 最小分解→最小解消、toric chart 环面图→环面坐标卡（与 toric diagram 区分）、fixed locus 不动点→不动点轨迹、「蕴含」方向译反、*The proof below*「上面的证明」→「下面的证明」、删「迄今为止」（*by far*）、`specializes`/`numerous`/`torsion-free` 三处英文残片、「唯一的极点」→「仅有的极点」等。
- 审议后**不改并归档**（`资料卡/04-术语文献勘误.md`）：proper=固有（主流「紧合」只入档）、cycle=循环、n-fold=「n 重流形」、§5.5 指数 `x^{b_j-a_i}`（底本作 `b_j-a_j`，判为译者修原书笔误，按 `07` 判据保留）、`\subsubsection{\ }` 空标题印出的 2.3.4/5.5.7 编号、xymatrix→tikz-cd 的现代化改写。
- 资料卡五件套 `资料卡/{00-速览,01-结果清单,02-论证地图,03-条款索引,04-术语文献勘误}`，页码一律「原文 pN / 译本 pM」（两版节级目录逐节对齐，见 `工程文件/BRIEF.md`）；术语表 `工程文件/work/glossary.tsv` **53 条**（A 底本自用 / B 数学名词 / I 本库既有）。
- 台账：`RELEASE_REGISTER.csv` 增 SY04-04 一行（arXiv 预印本；演绎作品，底本权利归原作者；风险低；L2 公开·受限；**成品不公开，成品在仓=否**，PDF 本地交付，如需公开再走 Release 外链并回填直链）。
- 未做（已在 BRIEF「状态」列明）：未并入 `01_corpus_zh/zh_paragraphs.jsonl` 与 termbase（未跑 `build_norm`）、未出 `datasets/` 机器卡、未做二次独立复核（卡片强度标 `checked` 而非 `verified`）、§2.4 与 §8.1 未逐句精读。统计数字未手改（`make_stats.py --check` 在本轮前已因他人未提交改动报 FAIL，本轮未处理）。

## SY02-32《迹公式与函子性——一个纲领的开端》（Frenkel–Langlands–Ngô）全书中译、入库与资料卡 — 2026-11-24

- 新增 `08_source_code/SY02-32_迹公式与函子性_一个纲领的开端`。底本是 Edward Frenkel、Robert Langlands、Ngô Bao Châu 合著的法文预印本 *Formule des traces et fonctorialité : le début d'un programme*（arXiv:1003.4578v2，2010-09-29，54 页）。**原文为法文**，无通行中译；按用户指定收于 SY02（几何朗兰兹与电磁对偶）系列，编号顺延为 SY02-32。
- 全书译毕：`源码/sections/` 9 个 tex（导引、§1–§5、文献），**39 页**，xelatex 两遍 **0 error / 0 Overfull / 0 undefined**；保留原文 **72 处编号公式**（(1.1)–(5.13)）与 **10 条编号断言**（Lemma 2.6 … Lemma 5.13），页锚 `\srcpage` 覆盖 p.1–54 共 **58 处**。
- 体例：译文另加 **14 条译注**（`\yizhu`，每条带 `[来源：…]` 或 `[依据：原书 p.N]`），使译本脚注为连续编号，与原书 10 条脚注不一一对应（已在 SPEC/README/译者说明注明）。原文笔误一律照录 + 出注，登记勘误 **E1–E16**（含 (1.7)(1.8) 求和指标、p.32 交叉引用、(1.6) 余项指数、`Tan_b` 下标、证明中 `a_i` 当为 `b_i` 等）。
- 资料卡：`datasets/sy02-32/` **31 张**（24 概念 + 7 推导），轨 A/B/C/D/E，`status=draft`、`rights=rewritten`；A 类来源 31 条逐字法语引文经 `verify_quotes.py` **31/31 命中**，`lint_cards.py --prefix sy32` 报 **0 错误**。检索层 `kb/cards/sy32.jsonl` 31 条已入 `kb/shuyi.db`。
- 叙述五件套：`资料卡/{00-速览,01-结果清单,02-论证地图,03-条款索引,04-术语文献勘误}`；工程 `README.md`、`精选片段.md`（12 段）、`03_translations_meta/SY02-32/{投稿信息,精选片段}`。
- 分章审校：四路子智能体并行审（rev-a 导引+§1、rev-b §2+3.1–3.2、rev-c §3.3–3.5、rev-d §4+§5+文献），共 **113 条**（高 6 / 中 39 / 低 68），高、中全修，报告存 `工程文件/reports/review-{a,b,c,d}.md` 与 `分章报告.md`。
- 台账：`RELEASE_REGISTER.csv` 增 SY02-32 一行（预印本；演绎作品，底本权利归原作者；风险低；L2 公开·受限；**成品不公开，成品在仓=否**，PDF 只放本地 `成品/`）。
- 统计：`python make_stats.py --write` 后工程数 133→134、带 tex 工程 120→121、资料卡 1,356→1,387；`tools/build_manifest.py` + `check_manifest.py` 报 mismatch=0 / missing=0 / unlisted=0。

## SY07-11《局部化与约化李群的表示论》（Miličić）全书中译、入库与资料卡 — 2026-11-23

- 新增 `08_source_code/SY07-11_局部化与约化李群的表示论（Miličić）`。底本是 Dragan Miličić 的作者自排讲义 *Localization and Representation Theory of Reductive Lie Groups*（pdfTeX 1.40.18，2017-10-22；133 PDF 页 / 129 印刷页，6 章 27 节，229 条编号条目）。**收到的底本文件名是 `benzvi__book.pdf`，内容与 Ben-Zvi 无关**，按作者归入 SY07 系列（前作 *Lectures on Algebraic Theory of D-Modules* 是 SY07-10）。
- 全书译毕：`源码/chapters/` 20 个 tex、5,123 行、**42,788 汉字**；xelatex→makeindex→xelatex×2 共 **150 页**，0 error / 0 Overfull / 0 Underfull / 0 缺字 / 0 undefined。体例保留原书「节.条」编号（`\thesection` 改纯序号），并发 **42 条校注**（`annote` 环境，每条带 `[来源：底本 p.N]`）、登记 **43 条疑点**（笔误 28 / 跳步 6 / 记号 4 / 外引 3 / 概念 2，全部已解）。
- 术语 **134 条**（`工程文件/work/术语表.tsv`），正文、`成品/术语对照表.md`、书末**术语索引**三处同步：`工程文件/tools/insert_index.py` 按术语表在首次出现处插 `\index{拼音@显示名|hyperpage}`，101 条入索引、75 处落页，`main.ind` 由 makeindex 生成。
- 工具：`fix_labels.py` 跨单元统一标签（266 个标签、141 处引用，复查 0 退化）；`insert_index.py`（幂等）；`make_corpus.py`（切段入语料）；`工程文件/work/sub/harness.tex` 供分单元独立编译（每单元私有 `/tmp/u-<单元>/`）。
- 语料层：`01_corpus_zh/zh_paragraphs.jsonl` 追加 **793 段 / 41,276 汉字**（pkg=`SY07-11`），`termbase.jsonl` +93 条；两个文件分别增至 50,115 行与 1,913 行。
- 资料卡：新建 `datasets/mloc/`（SCHEMA、taxonomy、lint、`verification.jsonl`），**44 张** concept 卡（track A 5 / B 5 / C 5 / D 6 / E 10 / F 5 / G 8），全部 `verification=source-only`；`verification.jsonl` 原文对齐 **43/43 match、broken 0**，`pdf_pages − pages = 4` 全部成立（lint 硬校验）。
- 台账：`RELEASE_REGISTER.csv` 增 SY07-11 一行（讲义、风险中、L2 公开·受限、**成品在仓=否**——按纪律书籍不发成品 PDF，`成品/` 只留术语对照表、交付报告与预览）。
- 工作流与思考链：`工程文件/精选片段.md` 与 `02_trajectories/SY07-11_精选片段.md` 各 12 条判定链（底本认错、页码映射、术语裁决、编号统一、标签去重、`D_λ=D_{X,λ+ρ}` 裁定、校注门槛、引理编号错位不改书、并发撞车教训、索引三处同步、四零闸门、mloc 与 dmod 立卡边界）。
- 插件测试并记录问题（`工程文件/work/kb插件测试笔记.md`）：`kb_search`/`kb_brief` 多词查询为严格 AND 且无部分命中回退，长查询几乎必然空手，提示语「库里没有已核卡片覆盖这个主题」会误导；卡片页码为启发式抽取；`kb_stats` 未提示「默认只查已核」；`hindsight_*` 全部 401（api key 未配置）。

## SY02-10《几何朗兰兹对偶是什么？》补回丢失的引言（v1.1） — 2026-11-23

- **修 bug**：底本 Ben-Zvi, *What Is the Geometric Langlands Correspondence About?*（arXiv:2605.23167v1，34 页，2026-05-22）在摘要与 §1 之间有一段**不编号的引言**（原文 pp.2–3：谱定理与傅里叶变换 → 盲人摸象 → GLC 证明里程碑 → 全文路线图 → *Caveat lector* → 致谢），v1.0 译本整段遗漏。本轮新增 `源码/chunks/ch0.tex`（五段全译）并在 `main.tex` 中 `\input{chunks/ch0}`，位置在 `chunks/ch1` 之前；TOC 以无编号条目「引言 … 5」出现，与原文顺序一致。
- 成品由 48 页增至 **49 页**（印刷页码：译者说明 1 / 摘要 2 / 目录 3–4 / 引言 5 / 正文 6–33 / 参考文献 34–42 / 译注汇总 43–45 / 术语表 46–48）；xelatex 三遍 exit 0，Overfull 仍为原有 2 条（ch5、ch6），无新增告警。
- 译注 **12 → 14 条**：新增「引言　GLC 的两个阶段（A 级）」（Phase I 自 [Dri83, Lau87] 到 GL_n Hecke 本征层 [FGV01, Gai04]、综述 [Fre04, Gai17a]；Phase II 自 [BD] 经 [AG15] 至 2024 年证明）与「引言　Current Events Bulletin（B 级）」（AMS 联合数学会议综述系列）；`chunks/notes.tex` 汇总同步补两条，`工程文件/reports/03_nLab批注清单.md` 重排为 14 行（引言两条为 #1/#2）。
- 元数据：`工程文件/投稿信息.md` 升 v1.1（页数构成、14 条译注、latexmk 编排、建议阅读顺序，新增「修订记录」）；`README.md`、`BRIEF.md`、`STYLE_GUIDE.md`、`00_开工必读.md`、`reports/02_疑点清单.md` 与工程根 `投稿信息.md` 同步计数（.tex 11 → 12）；按「08 为源、03 为派生」把上述改动同步到 `03_translations_meta/SY02-10/`。
- 成品：`几何朗兰兹对偶是什么_中译注本_v1.1.pdf`（49 页，1.34 MB）与 `源码_v1.1.zip`，存于仓外投稿包与作者工程目录；按 `RELEASE_REGISTER` 该工程「成品在仓=否」，不入库。
- 语料层：`01_corpus_zh/zh_paragraphs.jsonl` 中 SY02-10 仍为 v1.0 的 **183 段**，ch0 五段待下一轮语料流水线重跑时纳入（本轮不手工改写 jsonl，以免与生成器 schema 不一致）。

## SY02-27《无穷范畴讲义》（陈麟）全书中译注本与资料卡 — 2026-11-23

- 新增 `08_source_code/SY02-27_无穷范畴讲义`：陈麟（Lin Chen，清华大学求真书院）*Lectures on Infinity Categories*（2024 年秋课程讲义，27 讲，203 PDF 页，未正式出版）全书翻译。译本 219 页，xelatex 三遍 **0 error / 0 undefined / 0 missing character**；底本 PDF 不入仓（存于仓库外 `_底本/SY02-27/`）。
- 体例：`\lecture` 每讲重置节号，全部编号对象（编号段落、Definition/Theorem/Exercise 等）共用一个 `nitem` 计数器，复现原书“定义 2.2”“2.1.”式编号；附录按讲重置 A/B。正文 1326 个 + 附录 129 个编号对象，全部带 `L<讲>-<节>.<序>` 标签；`check_numbers.py` 27 讲 27/27 通过。
- 译注 66 条（`\yizhu`，均标 A/B/I 或“译者按”）；底本笔误经核实记入 `资料卡/04-术语文献勘误.md` E1–E14（径改 2、照录出注 12）。第 3 讲 5 幅编号图（PDF p019–p020）以 TikZ 重绘；第 1 讲一幅未编号 2-态射示意图从略并说明。
- 工程文件：`BRIEF.md`、`STYLE_GUIDE.md`、`work/{通读笔记,疑点清单,glossary(约 190 条),lecture_pages}`、`work/src/lec01–27.txt`、`tools/{extract_src,compile_chunk,check_numbers}.py`、`build.sh`。
- 资料卡五件套：`00-速览`、`01-概念` 264 条、`02-命题` 286 条、`03-论证链` 11 条、`04-术语文献勘误`（E1–E14）；`index.jsonl` 554 行（概念 + 命题 + 对齐），`cards/` 550 个 JSON，`alignment.jsonl` 4 张（拟范畴 / Yoneda / 伴随 / 稳定化，status=gap）。
- 登记：`RELEASE_REGISTER.csv` SY02-27 一行；`03_translations_meta/SY02-27/投稿信息.md`；风险中、L2 公开·受限（可撤下）、成品随仓公开。

## SY01-07《几何内窥与镜像对称》审校、资料卡与对齐卡 — 2026-11-23

- 对 Frenkel–Witten *Geometric Endoscopy and Mirror Symmetry*（arXiv:0710.5939v3，130 页）中译注本完成 13 块逐页对照审校，正文修订 18 处（P1 9、P2 9），记入 `工程文件/work/audit/fixes.tsv`；成品 97 页，xelatex 三遍 0 error、无 Label warning，入 `工程文件/deliverable/`。
- 182 条批注全部补齐 v2.1 §2.5.6 来源标记（Tutor Note 135、原文疑误 29、存疑 12、背景补充 6）；5 条页码来源抽查通过，记入 `work/audit/source_spotcheck.md`；`审校批注索引.md` 按 182 条重建。
- 新建资料卡五件套（00 速览 / 01 结果清单 / 02 论证地图 / 03 条款索引 / 04 术语文献勘误），并登记 `kb/cards/SY01-07.jsonl`（work 卡，draft）。
- 新增 leanstmt 对齐卡 `leanstmt/fw08-g01`（定理 7.1 的奇偶判据，gap）：Lean 侧只记录 `IsAutomorphic S ↔ S.length % 2 = 0` 的语句骨架，明确标注自守表示/adele/局部 L-包缺口；`lake env lean` exit 0，`lint_cards.py --strict` 0 error，已进 `index.jsonl`。
- 留下：定理 7.1 的忠实形式化、其余章节对齐卡、`RELEASE_REGISTER` 复核与最终提交。

## SY02-08《圈群的 Langlands 对应》v2 校订译注本 — 2026-11-23

- 重校 `08_source_code/SY02-08_圈群的Langlands对应`：Frenkel *Langlands Correspondence for Loop Groups*（CUP 2007，Cambridge Studies in Advanced Mathematics 103）中译注本，364 页，三遍 xelatex **0 error / 0 Overfull / 0 Missing character / 0 undefined reference**。
- 逐章对照原书 150 dpi 页图复核：正文改动 149 处（误译、漏译、术语、中文、编号、记号），公式仅改 7 处旧译转写错误（页图 + 第二独立出处，逐条见 `工程文件/reports/formula-fixes.tsv`）；原书 96 条疑似笔误保留原文并以译注说明。
- 旧版 372 条源码 Tutor Note 合并去重后升级为 **243 条编译可见译注**（241 条带可追溯来源，2 条【译者按（无外部依据）】），未引黑名单来源。
- 新增两章（不改原书编号）：**前置知识导引**（李代数/中心扩张/仿射 Kac–Moody/顶点代数/Wakimoto/D-模/Hecke 算子，中文 PDF p.1–5）与 **2007 年之后的进展**（2024 Gaitsgory–Raskin 五篇预印本、q-Langlands、Arakawa、Kapustin–Witten 后续，p.319–325；逐条标已证/部分/猜测/未核实）。
- 术语统一：本征层、旗簇、外尔群、极小、紧合、幂幺、留数；附录 B 术语表 + `工程文件/work/glossary.tsv` 206 条。
- 资料卡五件套 + `资料卡/对齐卡/index.jsonl` 6 张（rights=rewritten）；`投稿信息.md` 由 C 升 **A（首发推荐）**；`RELEASE_REGISTER.csv` 成品在仓=是。
- 权利：底本为在版图书，译本为演绎作品，底本权利归作者/出版方；仅学术研读，权利人通知即撤。

## 《顶点代数与代数曲线（第二版）》全书中译注本 + 资料卡 — 2026-11-23

- 新增 `08_source_code/SY02-25_顶点代数与代数曲线（第二版）`：Frenkel–Ben-Zvi *Vertex Algebras and Algebraic Curves*, 2nd ed.（AMS Colloquium Publications 61，2004）全书翻译，20 章 + 导论 + 附录 A；译本 346 页，xelatex 三遍 **0 error / 0 undefined / 0 missing char / 0 Overfull**。
- 译注 148 条（带来源或【译者按】）、编号断言 370 个、带号公式 338 条（编号照录原书）、术语 434 条、勘误 146 条（34 块，逐条附判据）、34 份分块报告。
- 体例：`\para` / `\statement` 照录原书编号，`\stmtlabel` 让 `\ref` 显示原书编号；书末补「常用记号」与「汉英术语对照表」（434 条）替代原书索引。
- 资料卡五件套（00 速览 / 01 概念 / 02 命题与证明骨架 / 03 论证链 / 04 术语文献勘误）+ 对齐卡 `index.jsonl`。
- 权利：底本为在版图书，按 COMPLIANCE R3 **成品 PDF 不入库**（本地留 `工程文件/deliverable/`，可由源码重建）；`RELEASE_REGISTER.csv` 登记 SY02-25（成品在仓=否）。
- **第二轮校对**：依作者官网勘误文件 <https://math.berkeley.edu/~frenkel/BOOK/corrections.pdf>（4 条，针对 2001 年第一版，其中第 1 条第二版未吸收）重新通校全书。10 个校对组逐块重读页面图，记 92 条发现：误译 9、漏译 9、公式 17、术语 23、中文 6、原书缺陷 25、未定 3。实质修补包括第 11 章 §11.2.3 末整两段漏译、第 7 章交换图包含箭头方向、第 2 章换指标误读为删因子；原书缺陷 18 条新增入勘误（E127–E144），2 条经复核判为误报。记录见 `工程文件/校订记录-第二轮.md`。
- **第三轮通读比对**：4 个 agent 分片把译文与底本逐段对照（34 块全覆盖），记 33 条发现：数学 11、漏译 1、术语 11、中文 5、未定 5；28 条已改进正文。实质修补包括第 19 章 §19.6.3 补译漏句、第 18 章帽/波浪号记号的统一、第 19 章 §19.6.3 两条译注自相矛盾、第 11–16 章若干上标/花体/半直积与术语。未定 5 条由 Lead 逐条定夺：2 条入勘误（E145 径改、E146 照排加注），3 条判为不需改。另修掉两处 Markdown 残留（`**…**`）与参考文献 3 处法语重音（`` `e ``→`` \`e ``）。记录见 `工程文件/校订记录-第三轮.md`。
- 资料卡据此给 5 张卡加 `note`（§1.2.1 场条件精确界、作者勘误吸收情况、§19.6.3「不分裂」读法、§20.3.4 漏下标、§20.3.5 下标不一致）。

## lbook04 资料卡：全书 56 张 — 2026-11-23

- 新增 `datasets/lbook04/`：为《朗兰兹纲领导论》第 1–11 章新建 56 张概念卡（五轨 O/L/M/T/G），覆盖 L 函数、模形式与自守表示、Tate 与迹公式、GL_n 的 Langlands 纲领；第 12 章沿用 `gaits04/`（23 张）。
- 每卡带 `annotations`（96 条批注：易错预警 / 含糊点拨 / 背景直觉）、原书印刷页锚与中译本 `chNN.tex` 行号锚、`verification: source-only`；`python tools/build.py` 生成 JSON、索引、核验台账与 Markdown 渲染，0 错误 0 警告。
- 站点重建：`site/p/SY02-24.html` 上线（成品不公开，源码与工程文件入口可点）；`_meta/stats.json` 与 README 统计块刷新。

## 《朗兰兹纲领导论》全书 12 章中译注本 — 2026-11-23

- 新增 `08_source_code/SY02-24_朗兰兹纲领导论_全书中文译注`：Bernstein–Gelbart 编 *An Introduction to the Langlands Program*（Birkhäuser 2004）十二章全译，234 页，xelatex 三遍 0 error / 0 undefined / 0 Overfull / 0 缺字。
- 译注 154 条（A/B/I 分级并标来源）、术语 126 条、TeX 10,878 行；每章附通读笔记与疑点清单（`工程文件/notes/`）。
- 页次：底本 PDF 相对印刷本缺 6 页，偏移 8→2，对照表见 `工程文件/PAGE_MAP.md`。
- 权利：底本为在版图书，按 COMPLIANCE R3 成品 PDF 不入库，仅登记源码 L2 与工程文件；`RELEASE_REGISTER.csv` 已登记 SY02-24（成品在仓=否）。


## 微信「几何朗兰兹纲领」六篇讲稿收口：SY02-20 / SY02-21 / SY02-22 中译注本 — 2026-11-22

- **本轮补齐选篇后半**（前篇 SY02-16 选 02、SY02-17 选 01、SY02-18 选 04，见下条）：SY02-20 取 03（Zhu, *Geometric Satake, categorical traces, and arithmetic of Shimura varieties*, arXiv:1810.07375, 50 页），SY02-21 取 05（Dhillon, *An informal introduction to categorical representation theory and the local geometric Langlands program*, arXiv:2205.14578, 83 页），SY02-22 取 06（Yun, *Lectures on Springer theories and orbital integrals*, arXiv:1602.01451, 62 页）。至此微信那个压缩包里的六篇讲稿**全部译完**：02→SY02-16、01→SY02-17、04→SY02-18、03→SY02-20、05→SY02-21、06→SY02-22。
- **SY02-20**（59 页，25 块）：编号对象 **140**（75 定理类 + 65 编号公式），orig/mine **140 / 140，mismatch 0**；文献 48 条；译注 9 条；术语 179 条；疑点 32 条全解；勘误 **E01–E22**。关键判断：① 原文 1185–1190 行的注被 `\quash{}` 包住、PDF 中不出现，译文同样剔除，否则其后编号整体错一位；② 此文定理与公式是**两套独立计数器**（`[subsection]` 与 `\numberwithin{equation}{subsection}`），不能照搬 SY02-17 的合并计数器；③ `refs_check.py` 按小节比对 `\ref/\eqref/\cite` 多重集，抓出 §4.3 标题与开头两段整块漏译、§5.1 少一个 `\eqref{Sat isom}`——只靠编译通过发现不了这类缺口。
- **SY02-21**（105 页，26 块）：编号条目 **288**（定理 4、定义 1、注 66、例 54、编号段 163）＋编号公式 72＋表 3，逐小节无缺号；文献 **151** 条（嵌原包 `samplez.bbl`，保持 amsalpha 原序）；译注 4 条；术语 77 条；疑点 10 条全解；勘误 9 条。体例复现：原文 amsart「定理与 `\sss` 段同挂 `subsubsection`、编号在前带句点、编号不加粗」，用 `\newtheorem[…][subsubsection]` + 自定义 `\newtheoremstyle` + `\ssszh` 三件套复现；`\on{\acute e tale}` 在 8pt 上标请求 OT1 槽位 19 导致 5 处 `Missing character`，改写 `\text{étale}` 清零。
- **SY02-22**（71 页，4 块）：编号对象 **250**，按 `pcmi.cls` 机制（`\subsubsection` 消耗 equation 计数器）写 `sim_numbering_sy022.py` 双向推演、250 条序列逐一吻合；文献 56 条；译注 8 条；术语 112 条；疑点 14 条全解；勘误 4 条（positive loop group、`b_i`、Jacobson–Morosov 拼写、`\Fox` 笔误）。踩坑记档：`\newtheoremstyle` 第 9 参必须直接写 `#1#2#3`、第 7 参给 `{\relax}`，否则报 `You can't use '\ ' after \the`；`\thesubsubsection` 多前缀会印出「0.0.1.1」。
- **术语统一**：全仓「非阿基米德局部域」136 处 vs 「非 Archimedes 局部域」11 处，本轮把 SY02-16/17/18 三处统一为**阿基米德**（34 / 89 / 46 页页数不变，0 error / 0 Overfull / 0 缺字）；SY02-21 的 `p-adic group`／`Archimedes` 是作者原词，其「译者说明」已声明保留原样，不改。
- **统计与台账**：`RELEASE_REGISTER.csv` **122 行**（新登记 SY02-20/21/22，并据其 BRIEF 补登记并发会话在建的 SY01-30）；`make_stats.py --write` → **122 部 / 109 部带 LaTeX 源码 / 11,739 个跟踪文件 / 406.6 MB / 1,095 张资料卡**；`build_manifest.py` + `check_manifest.py`（mismatch 0 / missing 0 / unlisted 0）、`check_numbers.py`（0 处退役数字）、`check_compliance.py`（通过）、站点重建 122 工程。
- **交付齐备**：三工程均含 BRIEF、通读笔记、疑点清单（未解 0）、术语表、逐块 reports、资料卡 5 件、精选片段（11 / 12 / 11 条判定链）、投稿信息、编译说明、build 脚本与 `.gitignore`；成品 PDF 按 L3 不入库。

## 工程文件改造 + SY01-30《三维镜像对称》中译注本（Webster–Yoo） — 2026-11-22

- **工程文件改造（全仓 110 个工程）**：新增 [`04_playbook/17_仓库理念与上传规范.md`](04_playbook/17_仓库理念与上传规范.md)（v1.0），写清四件事——① 为什么做这个仓：把数学搭成 coding 沙盒式工作台，译文可回原文页行、术语记号唯一登记、定理陈述有自然语言与 Lean 双版本、全部脚本可复跑；目标不是让模型多做数学题，而是训练推理，再以 NL↔形式语言对齐换取数学理解，反哺模型本身。② 五层资产与三层产出（可读译注本 < 术语/资料卡/语料 < 对齐卡），口号「页数是库存，对齐才是产能」。③ 该传什么（完成最低配置 / 可传但要标状态 / 绝对不传：在版图书全文、未脱敏会话、密钥、`__pycache__`、本机绝对路径）与口诀「能被人复核的留下；只能被自己相信的别留；能重跑的不要存结果，存命令」。④ 开工五件事、收工五件事、三道闸门。配套 [`tools/gen_start_here.py`](tools/gen_start_here.py) 为每个工程生成 `工程文件/00_开工必读.md`（约 40 行摘要，带 `generated-by` 标记、只覆盖带标记或空文件；**written 110, skipped 0**）；根 `README.md` 与 `04_playbook/README.md` 加指针（后者把「先读 17」列为开工闸门之前的一项，必读顺序表新增第 15 行）。
- **新工程 SY01-30**：底本 Ben Webster & Philsang Yoo, *3-dimensional mirror symmetry*, arXiv:2308.06191v1（23 页，*Notices of the AMS* 约稿综述）。六块译文（§1+致谢 / §2.1–2.3 / §2.4–2.5 / §3+3.1 / §3.2 / §4–5）并行译出后合并；成品 **PDF 30 页（印刷页 29）**，`xelatex → biber → xelatex ×2`，**0 error / 0 Overfull / 0 undefined / 0 缺字**；术语表 165 条（由 `work/glossary.tsv` 生成）、译注 10 条框注 + 1 条行内、资料卡五件套、`投稿信息.md` 与台账行（arXiv 预印本 / Release 外链 / 合规）。
- **两处原文保真发现**：① 原文把 §2.5「Future Direction」与 §5「Future directions」整节包在 `\newcommand{\maybelater}[1]{}` 里，宏体为空 ⇒ 这两节**原文 PDF 根本不印**；译本按「只译原文印出的内容」不译，主旨与源行号登记于 `资料卡/04-术语文献勘误.md` §1。② 原文随包 `.bbl` 是 biblatex **format 3.2**，本机 biblatex 3.3 直接使用会报 `wrong format version` 并产出空文献表（原文自身亦然）；写 `bbl2bib.py` 反推 `源码/main.bib` **30 条**，改由 biber 重建，`.bbl` 不入库。
- **编译适配（不改数学）**：补回原文 `main.tex` 里漏收的 `\alg`、`\sPoin` 与 `\tikzset{MyPersp,MyPoints}`；命题 3.8 的引用从标题移入陈述句末（原文写法在中文版越界 5.66pt）；柱体图 `wrapfigure` 宽度 `.14→.19\textwidth`；`work/sy0130/split.py` 修一处注释判定 bug（曾把「空白开头且含 `%`」的 tikz 行当整行注释删掉，图内 `\def\h`/`\def\a` 因此丢失，已补回）。
- **原文勘误**：`资料卡/04-术语文献勘误.md` 登记 14 条（Intrilligator、Contantin、Aganagíc、Rimanyí、bordism 态射应相对边界固定、自由标量作用量缺 1/2、`\mathcal C^\infty` 混用、BFN 定义 `g_{pm}`、BFM 的 `G/G^\vee` 前后矛盾、align 与 tikz 排版小疵、§4.5 重句、`\phil`/`\ben` 内部批注、`\arxiv` 段落实为印出）与原文漏编的 `dimofteMirrorSymmetry2020`（arXiv:1908.00013，行内译注说明，不伪造文献条目）。
- **统计与台账**：`RELEASE_REGISTER.csv` 现 **119 行**（SY01-30 行由并发会话先行登记，本轮补正备注与成品页数）；`make_stats.py --write` / `--check` 同步 README 统计块（**119 部 / 106 部带源码 / 1,095 张资料卡 / 21 个集**）；`tools/check_numbers.py` 的退役表随实测更新（106 部、1,095 张已是当前值，不再拦）；`build_site.py` 从 `_meta/stats.json` 重生成站点（119 工程 / 1,095 卡 / 1,820 术语）。

## SY02-17《仿射 Grassmann 簇与几何 Satake 等价》与 SY02-18《shtuka 及其模空间导论》中译注本 — 2026-11-22

- **选篇顺序**：按「与几何朗兰兹的关键程度、可保存程度」从微信收到的 6 篇讲稿中先选 01（Zhu, *An introduction to affine Grassmannians and the geometric Satake equivalence*, arXiv:1603.05593, 95 页）与 04（Yun, *Introduction to Shtukas and their moduli*, arXiv:2411.10248, 38 页）：01 是几何 Satake 这一技术核心的标准入门，04 是数论侧入口并与已完成 SY02-16 的 §2/§3 直接衔接；03 与 01/02 内容重叠、05 自述「非正式」、06 属背景工具，排在后面。
- **SY02-17**（`08_source_code/SY02-17_仿射Grassmann簇与几何Satake等价/`）：五讲 + 附录，22 个 chunk 共 3,273 行，82 条文献；成品 **89 页**，0 error / 0 Overfull / 0 缺字。编号体制照 `pcmi.cls`：`\numberwithin{equation}{subsection}` 且定理类与公式共用计数器，印刷为「定理 1.1.3」「(1.2.1)」；`\xymatrix` 三角图改 plain tikz。**PDF 文本层抽不出中文**（`Unknown font tag 'F7'`），编号对账改用两条独立通道：标签集合对账（原文 193 / 译文 214，唯一差 `Lecture IV` 已补）+ 源码计数器模拟（284 个编号对象与原 PDF 首现序列逐条吻合）。
- **SY02-18**（`08_source_code/SY02-18_shtuka及其模空间导论/`）：6 节 22 小节，5 个 chunk 共 1,630 行，44 条文献；成品 **46 页**，0 error / 0 Overfull / 0 缺字。关键体例：原文 `\newcommand\sss{\subsubsection}` 与定理类共用 `subsubsection` 计数器（amsart 下小标题不显示编号但仍步进），译文以 `\ssszh` 宏复现，题头由自定义 `\newtheoremstyle` 渲染为「2.3.3. 引理.」；`sim_numbering.py diff` 结果 **57 / 57，mismatch 0**，5 处 `\xymatrix` 全部改 `tikz-cd`。
- **工程量**：两工程均配齐 BRIEF、通读笔记、疑点清单（全「已解」）、术语表、逐块 reports、资料卡 5 件、精选片段（8 条判定链）、投稿信息、编译说明、build 脚本、`.gitignore`；`03_translations_meta/SY02-17`、`SY02-18` 各放投稿信息与交付报告。
- **台账与同步**：`RELEASE_REGISTER.csv` 增至 **118 行**（两行均为 arXiv 预印本 / Release 外链 / manual / 合规）；`make_stats.py --write`、`build_manifest.py`（files=11,194）、`check_manifest.py`（mismatch=0 missing=0 unlisted=0）、`check_numbers.py`（0 处退役数字）、`check_compliance.py`（通过）全部跑过；`00_README.md`、`DATASHEET.md` 的部数与底本分布同步为 118 部（arXiv 49 部）。

## SY02-19《几何朗兰兹的一个算术应用》中译注本（Raskin, PSPM 112.1） — 2026-11-22

- **新工程** `08_source_code/SY02-19_几何朗兰兹的一个算术应用/`：Sam Raskin, *An arithmetic application of geometric Langlands*, Proc. Sympos. Pure Math. **112.1** (2025), 42 页，DOI `10.1090/pspum/112.1/02062`。作者主页 PDF 与 arXiv 均无公开版（arXiv API `totalResults=0`），以微信所收出版社排版 PDF 为唯一底本。选篇理由：这是 AGKRRV 谱分解系列唯一一篇面向算术应用的综述性长文，核心是回答 Michael Harris 的问题——平凡 Langlands 参数处不存在处处无分歧的尖形式（定理 A），且完整展示“谱侧 Eisenstein 级数 = Weyl 特征标 × 曲线 zeta 因子”的显式计算。
- **底本处理**：`scripts/extract_source.py` 抽 42 页文本层（133K 字符）与 42 张 170 dpi 位图；文本层数学符号严重损坏（连字 ﬀ、上下标压平），所有公式回页面图像逐符号核对。原文无参考文献节标题，32 条文献按正文 `[n]` 重排并补全法语重音。
- **规模**：13 个翻译单元（ch00 开篇与 §1；ch02a–ch02d §2；ch03a–ch03d §3；ch04a–ch04d §4 与文献），译文源码约 2,300 行；成品 **56 页**（封面 1 + 译者说明 1 + 目录 1 + 正文 50 + 文献 3）。
- **编号对账**：`\newtheorem{thm}{定理}[subsubsection]` + `\numberwithin{equation}{section}` 复现原文 1.2.4.1、(2.3)、(3.11) 的印刷形态；`\pnum/\pnumt` 递增 subsubsection 计数器复现 run-in 编号段。逐节核对 `\pnum` 计数与原文段落数：2.1(13)、2.2(9)、2.3(2)、2.4(5)+2.5(6)、3.1(3)+3.2(6)、3.3(1)+3.4(3)、3.5(2)、3.6(3)+3.7(2)、4.1(2)+4.2(3)、4.3(3)+4.4(6)、4.5(6)+4.6(6)、4.7(2)，**全部对齐**；42 个编号公式、16 个定理类环境、52 条作者脚注、31 张 tikzcd 图。
- **图与脚注**：原文 31 张交换图全部用 tikz-cd 重画，中文标签包 `\text{}`；作者脚注保原编号，译注用 manyfoot `\zy` 独立序列（标记「译 n」），解释性译注均带 `[来源：A/B/I…]` 或 `[译者按（上下文推断，无外部依据）]`。
- **编译与审计**：xelatex 三遍，**0 error / 0 Overfull / 0 Missing character / 0 undefined**；仅 stmaryrd 粗体回退一条字体提示与 5 条 Underfull（`\sloppy` 造成）。逐页目检封面、定理 A、定理 4.7.2.1、引理 4.6.6.4、文献页；定理 4.7.2.1 与 (4.17) 两张宽图改 `\scriptsize`/`\small` + 加大列距后归位。
- **原文缺陷**：`资料卡/04-术语文献勘误.md` 登记 **E1–E10**：两处 `[?]`（据上下文应为 [2]）、§2.2 的 `O_X`（应为 `O_S`）、OCR 的 `H°`、§4.6.5 缺字 `ε_y`、[13][21][22][28][30] 法语重音脱落、§3.6 末脚注标记后残留 `here.`、§4.4 的 `V^λ` 与 `\bar λ` 混用、§4.7 复杂记号。会改变数学内容的一律照录正文 + `% [Tutor Note]` + 登记，不擅改；`疑点清单.tsv` 18 行全部「已解」。
- **交付物**：`投稿信息.md`、`精选片段.md`（12 条判定链）、`工程文件/{BRIEF.md, reports/ch00…ch04d（13 份）, scripts/extract_source.py, work/{通读笔记.md, 疑点清单.tsv, glossary.tsv（89 条）, 原文/full.txt, pages/ ×42}}`、`源码/{main.tex, preamble.tex, preamble_macros.tex, 编译说明.md, chunks/ ×13}`、`资料卡/` 五件套（00-速览 / 01-结果清单 / 02-论证地图 / 03-条款索引 / 04-术语文献勘误）、`成品/几何朗兰兹的一个算术应用_PSPM-112.1_v1.0.pdf`（不入库）；`03_translations_meta/SY02-19/` 放投稿信息与交付报告副本。
- **同步**：`RELEASE_REGISTER.csv` 新增 SY02-19（出版社 PDF 底本，成品 Release 外链）；台账与工程计数由 `make_stats.py --write` 同步；`build_manifest.py`、`tools/check_manifest.py` 通过后推 Gitee / GitHub / AtomGit 三远端 master。

## ggl 资料卡包 ggl13 / ggl22 入库 + 原文 PDF 误入仓的清理 — 2026-11-22

- **新包**：`datasets/ggl13/`（Witten《Khovanov 同调与规范理论》arXiv:1108.3103，12 卡 + 40 条带 `quote` 的 A 类出处 + errata 5 条）、`datasets/ggl22/`（Gaiotto–Witten《N=4 超 Yang–Mills 理论中边界条件的 S-对偶》arXiv:0807.3720，172 页，20 卡 + errata 2 条）；`datasets/ggl19/` 补 `trace.md`/`workflow.md`/`train.jsonl`（13 条）。三包均含 `XREF.md`（arXiv 版本史 + INSPIRE 引文）、`errata.tsv`、`train.jsonl`。
- **合规事故**：`datasets/ggl19/external/qgl2008.pdf`（arXiv:0811.3264 原文，871 KB）随 `1eca8b75 重建 MANIFEST` 入仓并推到 Gitee / AtomGit，**绕过了 `check_compliance.py` 原有的 PDF 命名规则**（文件名不含 arXiv、体积 < 3 MB、不在「原本」目录）。
- **处理**（当日）：① 移出工作区与索引；② `.gitignore` 增 `datasets/*/external/*.pdf|png|jpg`；③ `package.py ship` 起跳过 `external/` 下的 PDF/图片并打印跳过清单；④ `check_compliance.py` 增两条红线判定（`datasets/` 下任何 `.pdf`、`*/external/` 下任何图片）；⑤ `COMPLIANCE.md` R1 补注该情形；⑥ **重写历史**：用 `git-filter-repo --path … --invert-paths`（`git filter-branch` 在本机 MSYS git 下报 `fatal: not a git repository` 不可用），master `6c7d5ad6 → 35db47ce`、新 tip `222d2ba8`，force-push 到 Gitee（master/main）与 AtomGit（main），本地 `reflog expire + gc --prune=now` 后旧 blob 已不可达（`git cat-file -e` 失败）。
- **残留风险（待跟）**：Gitee 上**旧 commit 仍可取**——`/raw/6c7d5ad6/datasets/ggl19/external/qgl2008.pdf` 实测 200、891430 字节（当前 master 已 404）；服务端 gc 前该链接一直有效，需向 Gitee 反馈或等其回收。AtomGit 的 raw 路径由 SPA 接管（旧 commit 也返回 200 + 6156 字节 HTML），无法从外部确认，按已清理记录。GitHub 远端本机无可用密钥且从未包含该提交，未处理。

## SY02-16《算术与几何朗兰兹纲领》中译注本（ICM 2022 综述） — 2026-11-22

- **新工程** `08_source_code/SY02-16_算术与几何朗兰兹纲领/`：朱歆文（Xinwen Zhu）*Arithmetic and Geometric Langlands Program*（ICM 2022 邀请报告综述，arXiv:2504.07502，26 页）全文逐句中译。选篇理由：微信收到的《几何朗兰兹纲领_好读讲义综述打包.zip》里六篇文献，只有这一篇标题即「算术与几何朗兰兹纲领」，且 26 页可在单次会话内做到逐句质量；其余五篇（Zhu 仿射 Grassmann 讲义 95 页、Zhu 几何 Satake 与 Shimura 簇 50 页、Yun shtuka 38 页、Dhillon 局部几何朗兰兹 83 页、Yun Springer 62 页）未译，已列入 `BRIEF.md` 备查。全库 grep 六个 arXiv 号确认无重复工程。
- **底本处理**：作者提供 LaTeX 源码（gzip 单文件，本机无 `gzip`/`unzip`，用 Python `gzip` 解压），以源码为底本、公式回 170 dpi 页面位图逐符号核对；`scripts/extract_source.py` 抽文本层与 26 张位图，`scripts/port_macros.py` 从原文前言移植 **325 个宏**（关键修正：先去行尾 `%` 注释，否则 `\Rep`/`\Shv`/`\Gr`/`\Sym`/`\xch`/`\xcoch`/`\Iw`/`\Sat`/`\Sph` 会漏）。
- **结构**：12 块（ch00 开篇与记号 / ch01a–ch01c §1 / ch02a–ch02c §2 / ch03a–ch03d §3 / ch04 文献），译文源码 1003 行；成品 **34 页**（封面 1 + 译者说明 1 + 目录 1 + 正文 25 + 参考文献 6）。
- **编号对账**：`\newtheorem{thm}{定理}[subsection]` + `\numberwithin{equation}{section}` 复现原文 1.1.2、(2.3) 的印刷形态；`scripts/numbering.py orig/mine/diff` 双向核对，**58 个编号对象**（37 定理类 + 21 公式）与原文逐条一致；`\label` 沿用原文 key，107 处 `\ref`/`\eqref`。
- **图与脚注**：原文两张 `\xymatrix` 图（互反律方框图、范畴化路线图）用 tikz 重画（tikz-cd / plain tikz，中文标签一律包 `\text{}`）；作者脚注 8 条保原编号；译注 4 条用 `\zy`（manyfoot 独立序列，标记「译 1–译 4」，不占作者计数器）。
- **编译与审计**：xelatex 三遍，**0 error / 0 Overfull / 0 Missing character / 0 undefined / 0 multiply-defined**（仅 stmaryrd 粗体回退一条字体提示）。逐行 bbox 审计（版心 x∈[73.7, 521.6]pt）抓到 §3.3 一处超宽公式——**LaTeX 未报 Overfull**，改 `aligned` 断行后归位。
- **原文缺陷**：`资料卡/04-术语文献勘误.md` 登记 **E1–E10**（Tanniyama、non-archimidean、insdie、content→context、prospectives ×2、surveybut、hypersepcial、定理 1.2.4 的 `\hat S^\chi`、定理 2.2.4/推论 2.2.5 的 `{}^{cl}\Loc`、定义 2.3.1 的 `\Aut(\xi)`、1035 行 `$b,b$`）。会改变数学内容的（公式 (3.2) 指标 $i$/$j$ 混用、§3.4 的 $\Pi_0\times\Pi_1$）照译原式 + 加译注，不擅改；`疑点清单.tsv` 14 行全部「已解」。
- **交付物**：`投稿信息.md`、`精选片段.md`（12 条判定链）、`工程文件/{BRIEF.md, reports/ch00…ch04（12 份）, scripts/ ×3, work/{通读笔记.md, 疑点清单.tsv, glossary.tsv（51 条）, numbering_orig.txt, 原文/}}`、`源码/{main.tex, preamble.tex, preamble_macros.tex, 编译说明.md, chunks/ ×12}`、`资料卡/` 五件套、`成品/算术与几何朗兰兹纲领_arXiv-2504.07502_v1.0.pdf`（不入库）；`03_translations_meta/SY02-16/` 放投稿信息与交付报告副本。
- **同步**：`RELEASE_REGISTER.csv` 新增 SY02-16（arXiv 预印本，成品 Release 外链）；台账 **115 行**；工程 **115 部**（102 部带 LaTeX 源码）；`DATASHEET.md`、`00_README.md` 计数同步；`make_stats --write`、`build_site`、`build_manifest`、`check_manifest`（mismatch=0 missing=0 unlisted=0）、`check_numbers`（0 命中）、`check_compliance` 全过。

## 统计口径收口 + 数语规范 + 说明文件重写 — 2026-11-21

- **问题**：同一统计在 README / 00_README / DATASHEET / datasets/README / site / CHANGELOG 六处各写各的（工程数、带源码数、语料段数、资料卡数分成六套），`AUDIT_2026-11-15` 与 `ASSESSMENT_2026-11-20_产出作用` 已各点过一次。
- **机制**：`make_stats.py` 重写（189 → 约 370 行），新增 `--write/--check/--json`，统计写入 `_meta/stats.json`；README 统计块改 13 项自动生成；新增 `_meta/口径.md`（指标定义 + 退役数字表 + 历史快照清单）与 `tools/check_numbers.py`（退役数字闸门，56 个文件 0 命中）；`tools/build_site.py` 改读 `_meta/stats.json`，站点数字不再手写。
- **新口径**（`_meta/stats.json`）：113 部工程 / 100 部带 LaTeX 源码 / 1 万级跟踪文件 / 41 部成品 PDF 50.8 MB / 49,322 段语料（唯一 47,756，含公式 86%，汉字 4,055,500）/ 82 个工程有正文 / 术语 1,820 条 / **资料卡 1,034 张（18 集）** / **对齐卡 39 条（21 certified + 18 gap）** / 402 条轨迹。
- **退役**：全库页数（无脚本可复算）与由此派生的单页成本数字；旧工程数、旧段数、旧资料卡数、旧文件数一律不再使用，历史报告保留原值并加「历史快照」标记。
- **数语规范**（新）：`01_corpus_zh/数语规范/`——`README.md`（总则）、`STYLE_NL.md`（中文语体）、`STYLE_FORMAL.md`（对齐卡规范）；`tools/build_norm.py` 生成 `TERMS.tsv` **1,847** 条（A 170 / B 152 / I 114 / D 1,411）、`SYMBOLS.tsv` **76** 条、`CONFLICTS.tsv` **76** 组（一外多中 12 / 一中多外 28 / 等级不一致 33 / 空格连字符 3）、`MACROS.tsv` **550** 个跨工程同名不同义宏（初版 405，随新工程增加）；`--check` 作提交闸门。
- **说明文件**：`README.md` 新增「从给人读的译本到可对齐的中文数学底稿」定位段、数语规范章、形式化对齐章；`DATASHEET.md` 升 **v1.3.0**（五层资产）；`00_README.md`、`datasets/README.md`（补 kshms 83 卡、ggl19 12 卡、sy0117 36 卡、v0.24）、`04_playbook/15`（新增 §6.5 资料卡→对齐卡 7 步流程，季度目标改 100 条 certified）、`04_playbook/README.md`（纪律 v2.1）同步改数。
- **测试**：`make_stats --check` OK、`check_numbers` 0 命中、`build_norm --check` 一致、`ds_lint` 119 条 0 错 0 警、`entry_lint` 0/0、`check_compliance` 通过（7 条既有提示）、`make_train_subset` 44,372 段；站点与 11 份说明文件 0 断链；**独立复跑 Lean 对齐卡**：仓内 6 个 `.lean` 与工作工程逐字节相同，在 `leanprover/lean4:v4.36.0` + mathlib `d33c49ca` 上 `lake env lean` 全部 exit 0、0 error，三个 `Statements.lean` 0 `sorry`，`Gaps.lean` 合计 22 处 `sorry` / 18 条声明，与卡片 `sorry_count` 对账一致。详见 `AUDIT_2026-11-21_口径与测试.md`。

## SY02-14《Hitchin 可积系统的量子化与 Hecke 特征层》中译校订本 + 资料卡 43 张 — 2026-11-21

- **新工程** `08_source_code/SY02-14_Hitchin可积系统的量子化与Hecke特征层/`：Beilinson–Drinfeld *Quantization of Hitchin's Integrable System and Hecke Eigensheaves*（作者自印 To appear，pdfTeX 2020-11-03 重排版，386 页）全书中译。
- **提取管线**：底本有文字层但 pdfTeX 把数学压平（`Σ`→`P`、`↦`→`7`、上下标全丢）。自写 `extract2.py` 解析 PDF content stream，按字符码回查 MiKTeX 原版 CM/Euler/AMS 字体的 `/Encoding` 重建符号与上下标，8 秒提取 386 页，正文与符号可用；任何公式仍回页面图像逐符号核对。
- **规模**：41 个翻译单元并行 + 11 路校订；译本 **194 页**，`\SourcePage` **379** 个（覆盖原书 p.3–380，书页号 = PDF 页号）、`\bdp` **615** 个编号段落、`\tag` **405** 个编号公式（照抄原书按章连续编号）、`\bdsec` 55 个、Tutor Note **173** 条。
- **编译**：xelatex 三遍，**0 error / 0 Overfull hbox / 0 Missing character**（9 Underfull），TOC 68 条；成品按纪律不入 git。
- **校订**：逐页对照页面图像，P1/P2 判据见 `04_playbook/07`；九路日志在 `工程文件/校对/`。典型修正：`\rtimes`→`\ltimes`（原书 p.163 字形 ⋉，6 处）、`\mathcal{P}ic` 花体回退（曾误改正体，600 dpi 核对 p.293 后改回）、strata「层」→「分层」、`U^{\natural}`→`U^{\flat}`、`p_{U_i\Omega}` 补上标点、D-模花体 `\mathcal{D}` 归并 100 处。
- **原书笔误一律照录 + `% [Tutor Note: ...]` 批注**：p.136 `L_1∩L_2` 应为 `L_+∩L_-`、p.329 `[[x_{m+n},…,x_{m+n}]]` 应为 `m+1` 起、p.332 `Ker(A_{n+2}→A_2)` 应为 `A_n`、p.366 引不存在的 7.15.7(iii)、p.370 `Aut^0_2O` 无定义等。
- **工程文档**：`工程文件/{SY02-14_交付报告.md, 精选片段.md, work/{通读笔记.md, 疑点清单.tsv（38 条，未解 0）, 术语表.md（233 行，开译前冻结）, 符号表.md, 翻译须知.md, 校对须知.md}}`、`投稿信息.md`。
- **资料卡** `datasets/bdh/`：**43 张**（29 概念 + 14 勘误），覆盖 §0–§10；每张概念卡至少 2 条批注、≥3 关键点、≥1 公式、≥2 坑；锚到中译本源码行号，`pages` = `pdf_pages`；全部 `reviewed` + `source-only`；`make_cards.py --strict` 无 error 无 warning。
- **同步**：`RELEASE_REGISTER.csv` 新增 SY02-14（作者自印本，成品「申请获取（暂无外链）」）；`03_translations_meta/SY02-14/` 放投稿信息与交付报告副本；`datasets/README.md` 表格、目录树、v0.23 条目。

## SY01-17《同调镜像对称性浅入门》第四轮校订：首次对照英文原书 +《中英术语表》v4.0 — 2026-11-21

- **首次对照原书**：取得 CUP 2021 原书 PDF（365 页扫描本），按页切分交 12 名审稿人逐段对照中译复核，主校逐条复核；逐章修订 **101 处**（各章 6/7/5/3/10/22/4/18/6/7/8/5），逐条见 `工程文件/work/review3/chNN.json`。
- **术语统一 208 处**：解消→消解 11、保典解消→crepant 消解 3、泛型→通有 20、温和代数→gentle 代数 68、相干层/拟相干层→凝聚层/拟凝聚层 97、吹起→爆破 7、区分三角→正合三角 1、盘泡→圆盘泡 1；索引键同步改写。
- **阿米巴译注**：第 8 章首见处加脚注（amoeba 源自希腊语「变形虫」，复环面超曲面在逐坐标对数映射下的像，Gelfand–Kapranov–Zelevinsky 引入）；`frontmatter_note.tex` 补术语说明。
- **新编《中英术语表》** `术语表.md`：323 条、30 条关键术语释义、保留英文清单、变更记录、外部依据、附录 A 分章表、附录 B 英文索引；机器可读 `glossary.tsv`。香蕉空间核对：箭图/环簇/三角范畴（正合三角）/镜像对称条目；amoeba 无条目，故保留并释义。
- **编译级修复**：第 6 章 `% [Tutor Note: ...]` 与正文同行导致整句被注释吞掉，已拆行；ch05 例题编号按原书统一为 5.9/5.13。
- **资料卡**：`datasets/sy0117` 增至 **36 张**（24 概念 + 12 勘误），新增 amoeba、toric-variety、crepant-resolution、gentle-algebra；全部锚点按本轮行号重锚，`make_cards.py --check` 通过。
- **编译**：365 页，0 未定义引用、0 重复书签、1 Overfull hbox、0 缺字；成品 20,224,211 B（sha256 前缀 `efa03fe0`），按纪律不入 git。
- **同步**：`08_source_code/SY01-17_…/{源码,工程文件,投稿信息.md}`、`03_translations_meta/SY01-17/`、`datasets/sy0117/`、`RELEASE_REGISTER.csv`；`工程文件/README.md` 升 v4.0。

## SY01-26 增补：五次三维簇瞬子数的可复现计算包 + 附录 C 新译注 — 2026-11-21

- **可复现计算包** `工程文件/核对与复算/quintic_gw/`：两个互相独立的程序从 §5.6.4 式 (5.72) 出发重算 $n_1,\dots,n_{10}$——`quintic_gw.py`（纯标准库、有理数精确算术 + Lagrange 反演，0.01 s）与 `quintic_gw_contour.py`（mpmath 60 位、围道积分 + 牛顿迭代，约 40 s），结果与文献及第 2 章表格逐位一致；附 `README.md`（公式推导、运行方法、网上现成程序调查：Gathmann 的 Maple 脚本、Straat 论文的 `quintic.py`、Rust crate 硬编码表）与实跑输出 `out_exact.txt`／`out_contour.txt`。
- **附录 C**：新增「第 5 章」小节与 p133 译注（原书 PDF 页，= 印刷 p110），指向上述目录与仓库地址；总条数 93→94；顺带修掉 p27 条里漏进的 Markdown 星号（`**…**` → `\emph{…}`）。
- **同步**：`README.md`、`工程文件/SY01-26_交付报告.md`（新增 §十）、`RELEASE_REGISTER.csv`、`工程文件/核对与复算/五次簇GW不变量复算.md`（新增 §九）、`03_translations_meta/SY01-26/` 副本。
- **编译**：仍为 412 页，0 undefined reference/citation；`成品/` 与桌面副本已更新（md5 一致）。

## SY03-22《广义 Argyres–Douglas 理论》中译注本（45 页）+ 新工序「译中验算」 — 2026-11-21

- **新增工程** `08_source_code/SY03-22_广义 Argyres-Douglas 理论/`：Dan Xie《General Argyres–Douglas Theory》（arXiv:1204.2270v2 [hep-th]，2016-07-12，Prepared for submission to JHEP）全文译注，8 节 + 致谢 + 67 条参考文献，**45 页**；**20 幅插图**按原 PDF 的 1:1 pt 坐标重绘为 TikZ 黑白线稿（每个文件只含一个 `tikzpicture`，标注保留原文 ASCII），4 张表、151 条编号公式；xelatex 两遍 **0 error / 0 Missing character / 0 Overfull hbox**；`translate_kit.py gate` 与 `check` 全过（黑名单 0、译注来源 0 缺失、引用闭合、无残留标记）。
- **术语**：45 条候选由两名术语译手独立出提案，逐条裁定后冻结 **132 条**（`工程文件/work/glossary.tsv`）。abelianization / spray / class S / magical / lamination space 一律**保留英文**；非正则奇点（irregular singularity）、完备理论（complete theory）、箭图支链（quiver leg/tail）、驯顺/野分歧（tame/wild ramification，§8 刻意换用的几何 Langlands 词汇，不可回译为「正则/非正则奇点」）等定名与理由记入 `工程文件/STYLE_GUIDE.md`。
- **疑点**：**32 条**全部有结论（未解 0），15 处标【原文如此】并给出正确形式或判定依据；原则是正文照录、不动数字，改正版只进译注。
- **新工序** `04_playbook/16_译中验算与原文缺陷发现.md`（v1.0）：把「译注＝对原文的一次独立复算」固化成工序——五条复算手法（反算幂次或分母、双路记账、边界代入、维数检查、图数格点）、判定三分（排印瑕疵 → 径行订正不出注／笔误 → 照录 +【原文如此】+ 译注且须算出正确形式／论证缺口 → 必须指出哪一步不成立，标【译者按（无外部依据）】，不许替作者改论证）、四条红线。本次首次实战即撞出 **§6.1 式 (6.6) 的论证缺口**：由 $j_1/k_1\le j_2/(k_2-1)$ 推不出与 $j_1/k_1>j_2/k_2$ 的矛盾（$k_2>1$ 时二者可并存），结论本身仍由后文（只剩两 block 且 $k_2=1$）支撑，故原样保留并注记；另 5 处笔误：(5.23) 的 $\omega$ 项幂次应为 $z^{3n-1}$、(5.24) 的 $[u_{3n+1}]$ 分母应为 $3n+3$、表 4 的 Base dimension 列与 (5.19) 自相矛盾、(6.8)(6.9) 的 $\omega$ 指数应为 $k$ 而非 $n$、§6.3.1 两处把 $Y_3$ 写了两遍。
- **台账**：`RELEASE_REGISTER.csv` 增 SY03-22 行（状态合规；成品按惯例走 Release 外链，`.gitignore:57` 已排除 `08_source_code/**/成品/*.pdf`，故成品尚未上传、暂记「申请获取（暂无外链）」），`03_translations_meta/SY03-22/投稿信息.md` 同步。

## SY01-26 Cox–Katz 收尾：官方勘误 99 条逐条比对 + 命题 5.5.4 依作者更正重写 — 2026-11-20

- **勘误比对（主任务）**：AMS 2020-01-29 版 `typos.pdf` 98 条逐条定位译本（`\SourcePage{N}`，PDF 页 = 印刷页 + 23）并判定，另补入原表漏收的 page 54 line 12（编号 9a），共 **99 条**：已修 43、已吸收 49、不适用 7、**无未判定**。改动落在 `chapters/chapter03/04/05/06/07/08/09/10/11/12.tex`、`preface.tex`、`appendixA.tex`、`references.tex`；每条依据（`chapters/chapterXX.tex:行号`）写入 `工程文件/校对/官方勘误2020/官方勘误2020对照表.md` 的「备注」列。
- **命题 5.5.4 重写**：作者 2001-10-14 的 *Correction to Proposition 5.5.4*（`554.pdf`）指出原书 p98 命题 as stated 有误；AMS 勘误表的处理是把 p98–p101 整段从列表里抽掉，本译本改为**照更正版重写正文**：(5.43) 符号写法加一句等价性说明、命题改为 $Q\widetilde I$ 满足 $\mathcal A$ 方程组且 $\widehat\beta=(0,\ldots,0,-1,\ldots,-1)$、(5.47) 化单项式、$\Box'_\beta=A-q^\beta B$ 与 (5.51)(5.52) 重写、引入 $C,S,T,U$ 四记号完成逐项相消、删去 p100 末三行括注、p101 补 $q_1=-z$ 的变量替换。`译注.md` 末节「据作者 2020 更正重写 · 命题 5.5.4」记全过程。
- **(5.43) 复核（E5）**：正文仍作 $(-1)^{\sum_ic_1\cdot\beta_j}\prod\lambda_\rho^{D_\rho\cdot\beta_j}/\prod\lambda_{r+i}^{c_1\cdot\beta_j}$，与勘误的 $(-\lambda_{r+i})$ 写法等价；重写未改动该因子，`原文笔误表` E5 补注说明。
- **编译**：`latexmk -xelatex` 三遍 + biber，**412 页**（原 410，+2），0 未定义引用、0 未定义 citation、2 处 Overfull；成品同步覆盖到 `成品/`。遗留：`chapters/appendixC.tex` 若干行正文模式内含字面 Unicode 数学符号（ℏ、∏、∫ 等），xelatex 报 90+ 条 "Missing character"（前任遗留，未在本轮处理）。
- **一致性**：`audit_terms.py` 与 `pdftotext | grep` 的「单值化/虚基本类/通用族/线性束」计数均为 0；`RELEASE_REGISTER.csv`、`03_translations_meta/SY01-26/`、项目 `README.md`、`CHANGELOG.md`、`交付报告` 五处页数与条目数已同步。

## 产出作用审计 + 思考链纪律与工具 + 形式化路线 — 2026-11-20

- 新增 `ASSESSMENT_2026-11-20_产出作用.md`：按“有没有用”审计 33 天产出（95 部/11,404 页、200,366 次调用、¥2,437.38；结论：页数已过拐点，稀缺的是 240 条核验断言、153 个校对 JSON、402 条轨迹）。
- 新增 `ASSESSMENT_2026-11-20_AI消耗.md`：成本侧报告（输出 token 45.6%、缓存命中 98.61%、¥0.21/页）。
- 新增 `09_thinking/`：L0 raw → L1 候选卡 → L2 人工批准链 → L3 审计；硬纪律 R1–R12；一条链七段（任务/关键片段/决策与替代方案/自纠与回退/验证证据/逆转条件/交付物）；`_TEMPLATE.md` + `index.csv`。
- 新增 `tools/thinking_audit.py`：`scan / rank / extract / approve / check / coverage / report`；272 个子会话试跑得到 12 张候选卡（3,952 万字符 reasoning 压到 9KB/张）。
- 新增 `04_playbook/15_形式化与自然语言对齐_2026-11.md`：Lean 陈述层做验证器，T1–T4 课程，2026-Q1 1,000 条 NL↔Lean 对齐。
- 更新 `README.md`、`00_README.md`、`04_playbook/README.md`、`04_playbook/11_资源受限路线_v1.md`：统计口径统一到 105 部/92 部源码/10,043 文件/442.9MB/49,035 段/95 部 11,404 页；补入 `09_thinking`、审计报告与形式化路线入口；修正主题分布表（含 SY08-01）。

## SY05-26 Gaiotto–Witten《通过膜探测量子化》中译注本（69 页）— 2026-11-20

- 新增 `08_source_code/SY05-26_通过膜探测量子化/`：D. Gaiotto、E. Witten, *Probing Quantization Via Branes*（arXiv:2107.12251v2，2021-08-11，101 页；原文日期 2020-05）全文中译注本，`ctex` + XeLaTeX，成品 **69 页**（书名页、译序、目录、§1–§5、附录 A–D、致谢、文献），正文约 **5.57 万字**。
- 底本策略：不用 PDF 重排，改用作者 arXiv LaTeX 源码（`Draft_D.tex`，4335 行）。公式、编号、图位置、参考文献（**55 条**）全部原样沿用，译文只改文字与章节标题；源码中注释掉的旧节（Gauged quantization、More On Cotangent Bundles 等）不在 PDF 成文中，未译。PDF 仅用于核对与页面图。
- 工序：源码 4335 行通读 → `work/通读笔记.md`（行号→印刷页结构表、逐节论证骨架）与 `疑点清单.tsv`（Q01–Q22，**未解 0**）→ 术语冻结约 100 条（`work/glossary.tsv`）→ 按小节切 31 个 tex 分块翻译 → 两遍 xelatex。
- 质量：`main.log` 0 error / 0 undefined / 0 overfull（4 处 underfull，badness 1043–2134）；逐页目检书名页、§3.1、附录 C/D 与目录；图 10 幅全部加载（`6.pdf` 经 `pdftocairo` 重新蒸馏，`Correspondence.pdf` 统一改小写）。
- 批注：译注 **4 条**（Groenewold–Van Hove 障碍、亚辛校正与 $\mathrm{Spin}^c$、线丛的复幂、与几何 Langlands 的关系；来源分别 A/I/I/A）、校勘 **2 条**（§3.7 联络共轭方向、附录 A $[\hat z^3,\hat{\bar z}^3]$ 的 $\bar z^2$ 笔误）、概念卡片 **1 张**；另汇总 12 条原文笔误（Stiefel–Whitney、ultraviolet、Eguchi–Hanson、$v_s\to c_s$ 等）。
- 交付：`BRIEF.md`、`STYLE_GUIDE.md`、`build.ps1`（编译 + 质量门，PowerShell 5.1 下已验证）、`work/{通读笔记,疑点清单,glossary}`、`deliverable/{术语对照表,译注汇总,工程总结,阅读参考指南,统计数据}`、`投稿信息.md`（工程内与 `03_translations_meta/SY05-26/` 各一份）。
- 合规：底本为 arXiv 预印本，按 `RELEASE_REGISTER.csv` 登记（源码 L2 公开·受限，成品 Release 外链，原文 L4 禁入，`auto`，合规）；底本 PDF、页面图（`work/pages/`，30 MB）、作者源码（`work/原文/`）与成品 `源码/main.pdf` 均不入库，项目内 `.gitignore` 兜底。**未做资料卡**（按用户要求，待正文稳定后补）。
- 已知遗留：译注偏少、无 B 级来源交叉、§2.8 一处 $\alpha$ 方向按约定改而未加校勘框；详见 `deliverable/工程总结.md` 第六节。

## SY01-17 Bocklandt《同调镜像对称性浅入门》中译二轮校订 + sy0117 32 张资料卡 — 2026-11-20

- 二轮独立校订：12 章各由一名审稿人通读，主校逐条复核；共 **89 处**修订（ch01 8、ch02 6、ch03 4、ch04 9、ch05 11、ch06 8、ch07 9、ch08 14、ch09 7、ch10 3、ch11 6、ch12 4），只改确定的误译/漏译、数学错误、记号错误与体例错误，纯风格问题不改。用二轮结果覆盖 `reports/ch01.md`–`ch12.md`、`审校报告.md`、`审校批注索引.md`、`reports/notes_index.md`、`appendix_notes.tex`；首轮原件仅本地备份于 `reports/_v1_archive/`，不随仓。
- 代表修正：ch01 `Top_*` 态射补“连续”；ch02 面映射补回 $x_0$；ch05 辛形式补 $i$ 与 $dz\wedge d\bar z$；ch07 统一“反 Fano/一般型”术语并修例 7.90 矩阵阶数；ch08 三维 LG 模型统一为 $UV=W_t$；ch10 三穿孔球面改 $\mathbb C\setminus\{0,1\}$；ch11 删除定理中未使用的 $A$；ch12 $\Lambda_Z\to E_Z^{\pm}$。
- 90 条校订批注保留，仅 ch10 批注 $2-k\to k-2$；本轮未新增或删除批注。本机无英文原书与页面图像，二轮以中译内部数学一致性、记号、术语、交叉引用与体例自洽为主，**未逐页对照英文原文**，报告如实说明。
- 新增 `datasets/sy0117/`：**20 张概念卡 + 12 张勘误卡 = 32 卡**；每张概念卡至少 1 条批注（易错预警/含糊点拨/背景直觉），勘误卡记 `location/original/corrected/why/note`；anchor 全部指向 `08_source_code/SY01-17_同调镜像对称性浅入门/源码/chapters/chNN.tex:A-B`；`tools/make_cards.py --check` 输出 `OK 32 cards (20 concepts, 12 corrections)`；全部 `reviewed` + `source-only`。
- 更新 `08_source_code/SY01-17_同调镜像对称性浅入门/` 的源码与工程文件；`README.md` 升 v3.0（89 处修订、90 条批注、32 张卡）。重编译 **365 页**，`undefined_refs=0 duplicate_dest=0 overfull=0 missing_glyph=0`。
- 合规：底本为在版图书，按 `RELEASE_REGISTER.csv` 的 SY01-17 条目（成品不公开、L4 禁入）执行；仓库只收源码、工程文件与资料卡，不收 PDF、不收原书扫描件。

## SY01-26 Cox–Katz《镜像对称与代数几何》中译校订本 + 逐页对照全校订 + 24 张资料卡 — 2026-11-20

- 新增 `08_source_code/SY01-26_镜像对称与代数几何（Cox–Katz）/`：David A. Cox、Sheldon Katz *Mirror Symmetry and Algebraic Geometry*（AMS Mathematical Surveys and Monographs **66**, 1999；ISBN 978-0-8218-1059-0，xx + 469 页）全书中译本的校订版。底本扫描件 495 页、纯图像无文本层；译本原 403 页，校订后 **410 页**（新增附录 C 译注汇编 7 页），XeLaTeX 三遍 + biber，0 Overfull。
- 原文数字化：第一轮 RapidOCR 200 dpi 有整行丢失（如 p14 丢一整行），弃用；第二轮 300 dpi、`det_limit_side_len=1600`、8 进程 OCR 全部 483 页（PDF p13–495），正文完整，公式仍不可辨处逐条记 `skipped`（632 条），不臆断。
- 切块与对照：按 `\SourcePage{N}`（N = PDF 物理页 = 印刷页 + 23）每 3 页一单元，共 **153 个单元**；子智能体每批 8 个并行逐句对照中英，产出 **209 条**问题（术语 89、错译 34、增译 28、记号 24、病句 14、漏译 13、数学 3、指代 1），机械替换 **136 条**（0 条失配），其余并入术语归一。
- 术语裁决（与库内 27 个 SY01 工程对照）：monodromy 全书旧译「单值化」**149 处**改「单值性」（单值化专指 uniformization）；「虚基本类」**140 处**改「虚拟基本类」（库内主流 75:5）；通用族→万有族 2 处、线性束→线性系 1 处。保留并说明理由：消失圈、代数叠、多胞形、自反多胞形（本书内部一致，改动 138 处收益不抵风险）。裁决表见 `工程文件/校对/术语对照与冲突.md`。
- 高风险复核：对记号/同调/公式类问题用第二份高分辨率印刷扫描逐页渲染核对——u47 的 `Δ∩M`（原书写 Δ∩M，译本误作 Δ°∩N）、u81 的 homology class（译本误作上同调）、u94 漏掉的 `1/(2πi)^d` 三项抽查全部属实；并顺带核出原书 3 处笔误。
- 译注：**92 条**编为「附录 C 译注汇编」，按原书 PDF 页排序，内容为 OCR 不可辨处的处理、术语与记号歧义、作者跳步说明；正文不加脚注，避免破坏与原书页码的对位。另有 `工程文件/校对/译注.md`（全文，含被筛除项）与 `原文笔误表.md`（5 条勘误 + 3 条存疑，含 AMS 官方勘误 p16 `d=0`、p99 (5.47)→(5.48) 与 (5.51) 补 `(-1)^{s_β}`）。
- 术语表：`成品/SY01-26_术语表.md` **133 条**（中文/英文/首现页/章/说明），首现页用 PDF 物理页。
- 资料卡：`资料卡/` **24 张**（MS-01…MS-24；L0 5 / L1 12 / L2 7），按 playbook 13 号十一节硬模板；每张要求最小例子能算出具体数字（如五次三维簇 `h^{2,1}=101` 的 Jacobian 环计数、`n_2=609250` 的级数系数核对），并与 SY01-24 术语表、SY01-25 资料卡逐条对照，冲突登记 `资料卡/_冲突表.md`；状态一律 `draft`（冷启动盲测未做）。
- 工作流：`工程文件/工作流/` 收录 12 步流水线的 README、14 个脚本（OCR、切块、套用、术语归一、报告、页渲染、术语审计）与两份 workflow 脚本（校对 153 单元、资料卡 24 张），可复现。
- 合规：底本为在版图书，按 `COMPLIANCE.md` §4 **R3 成品不公开**——校订版 PDF 只在本地 `成品/`，不入 git、不发布、不给直链；原书扫描件与 OCR 全文 L4 禁入。台账 `RELEASE_REGISTER.csv` 已追加 SY01-26；`03_translations_meta/SY01-26/投稿信息.md` 与工程内同名文件一致。

## SY08-03 Thomas《给数学家的导出范畴》中译注本（28 页）+ 校勘 10 条 + 精读指南 — 2026-11-20

- 新增 `08_source_code/SY08-03_给数学家的导出范畴/`：R. P. Thomas, *Derived categories for the working mathematician*（arXiv:math/0001045，v1 2000-01-07 / v2 2001-10-17，13 页；会议版 Winter School on Mirror Symmetry, Harvard 1999，AMS/IP Stud. Adv. Math. 23 (2001) 349–361，Zbl 1008.18011）全文中译，`ctex` + XeLaTeX，成品 **28 页**（书名页、译序、目录、正文 6 节、附录 A–D、文献）。
- 选篇理由：这是“导出范畴”最常被引用的一篇讲稿，作者是 Donaldson 的学生；全文 13 页却把链复形、拟同构、局部化、锥与三角、导出函子五件事串成一条线，适合作为进入导出范畴的第一篇精读材料，也与既有 SY08-02（Orlov《凝聚层的导出范畴》）互补。
- 工序：原文两遍通读 → `工程文件/work/通读笔记.md`（六节论证地图）与 `疑点清单.tsv`（D01–D15，`未解`=0）→ 术语冻结 76 条（`work/glossary.tsv`，与 SY08-02 译法对齐）→ 分块落盘 `sections/01_intro … 06_derived` → 三遍 xelatex。
- 质量：0 error / 0 undefined / 0 overfull / 0 缺字；逐页 110 dpi 目检书名页、译序、§4、§5 两图、附录 A/B/D。自查脚本 `work/check.py`：黑名单来源 0 处、译注与概念卡片来源标记 100%、标签全部有定义、禁用句式 0 处、术语均有表。
- 译注 20 条（橙框，每条末句带 `[来源：…]`）、概念卡片 3 张、本节重点 6 段、“校勘”红框 7 个；附录 B 逐条校勘记 **K1–K8 + S1–S2**：K1 引言节号错位（实为 §2–§6）；K2 “末三个箭头”应为“末三项”；K3 §3 的“同调相同却不同构”例子不成立（给正确反例 $A=\C[\epsilon]/\epsilon^2$）；K4 全纯 de Rham 复形被误称 Dolbeault、Hodge 指标互换；K5 “内射层 $\subset$ 拟凝聚层”应为拟凝聚层中的内射对象；K6 Leray 与 local-to-global 谱序列记号残缺；K7 对偶公式 $\R\mathcal Hom(A,B)\cong B\Ltimes A^\vee$ 缺“$A$ 完美”条件（反例：光滑曲线上 $A=B=k_x$，左边 $k\oplus k[1]$，右边 $k[1]\oplus k[2]$）；K8 “rather then”拼写。S1 $\R\Gamma=\R H^\bullet$ 记号、S2 同调/上同调指标混用，标“存疑”保留原文。
- 精读：附录 D 给论证地图、逐节导读、五个关键论证拆解（Whitehead 用锥证明、锥的两种上同调、分数演算、阿贝尔范畴为何无核余核、de Rham 即导出函子）、后续三条线（dg 范畴、稳定 $\infty$-范畴、导出代数几何）与五道带提示的习题。
- 图：原文两张 EPS（fig2dev）转 PNG 目检后，用 TikZ 重绘（X—f→Y→C_f 的锥、以及 Dold–Puppe 序列的悬挂双锥），不携带原始 EPS。
- 合规：底本为 arXiv 预印本，按 COMPLIANCE R3 登记 `RELEASE_REGISTER.csv`（源码 L2 公开·受限，成品 Release 外链，原文 L4 禁入，`auto` 判定，合规）；`03_translations_meta/SY08-03/投稿信息.md` 与 `_PDF清单.tsv` 已登记；成品 PDF 不随仓（`源码/` 内已清编译产物）。`tools/check_compliance.py` 通过（仅 3 条既有/预期 WARN）。

## leanstmt C 批：GNO 1977 陈述对照语料 13 卡 + 扫描件 OCR 管线 — 2026-11-19

- 底本：R. Goddard, J. Nuyts, B. S. Olive, *Gauge Theories and Magnetic Charge*, Nucl. Phys. **B125** (1977) 1–28（DOI 10.1016/0550-3213(77)90221-8；报告号 CERN-TH-2255）。原文无公开 arXiv 号；从 CERN CDS record 422230 取影印 PDF（38 页、600 dpi 1-bit 扫描、无文字层），自解 Anubis v1.27 challenge 后下载。
- OCR：`mutool draw -r 300` 渲 38 页 → PIL 合 300 dpi PDF（15.9 MB）→ `convert_file(ocr:true)`（tesseract.js/eng）；另用 node+tesseract.js 逐页 OCR 带 `[[PDF p.N]]` 标记。页脚数字不可靠，语料一律按节号+式号定位。
- 新增 `datasets/leanstmt/cards/statements/gno1977-*.json` **13 张**（`s01`–`s06` certified、`g01`–`g07` gap），三批合计 **39 卡 = 21 certified + 18 gap**；轨道 `GNO77`；SCHEMA v0.3。
- certified 6 条均为群论/单变量骨架：权的整性 `exp(2πiz)=1 ↔ z∈ℤ`；狄拉克量子化式 (1.3) 的 U(1) 特例 `exp(4πiz)=1 ↔ 2z∈ℤ`；中心元 `ζ^N=1`；有限对偶同阶 `|Hom(H,U(1))|=|H|`；式 (1.6) 有限群双对偶 `(ℤ_N)^∨∨≅ℤ_N`；Weyl 反射 `p↦−p` 保持量子化条件。
- gap 7 条：根格/权格构造 H^∨（`dual_group_construction`）、磁权=H^∨ 的权（`magnetic_weights_are_weights`，GNO 主定理）、磁荷共轭到 Cartan 组合（式 (1.5)）、拓扑量子数 π₂(G/H)≅π₁(H)、单极解渐近行为（式 (1.1)(1.2)）、非半单 H 推广（§6）、附录 D 磁权表。
- Lean：`formal/ShuyiFormal/GNO1977/{Statements,Gaps}.lean`；`check_lean.py --run` 六个文件全部 exit 0（GNO1977/Statements 0 sorry、Gaps 7），`verification.jsonl` 39 行；`lint_cards.py --strict` 0 error 0 warning；`build_index` 39 行、`render_md` 39 篇。
- 工程：`make_cards.py` 扩为三批生成器（`tools/gno77_data.py` 数据表）；`lint_cards.py` 的 `source.arxiv` 规则放宽为「arXiv 形式或 `Nucl. Phys.` 起头」；`workflow/PRODUCTION.md` 增 §七（含 CDS/Anubis、OCR 管线、页映射、编译备注）；`ROADMAP.md` 记 C 批已落地并修 DOI；`datasets/README.md` 记 v0.20。

## SY02-13 Gaitsgory《几何朗兰兹的非正式导论》中译注本（15 页）+ dataset gaits04（23 卡） — 2026-11-19

- 新增 `08_source_code/SY02-13_Gaitsgory_几何朗兰兹非正式导论_中文译注/`：D. Gaitsgory, *Informal Introduction to Geometric Langlands*（Bernstein–Gelbart 编 *An Introduction to the Langlands Program* 第 12 章，Birkhäuser 2004，原书 pp. 269–281 = PDF 271–283，13 页）全章中译，`ctexbook` + XeLaTeX，成品 **15 页**（题页、译者说明、目录、正文 9 页、文献）。
- 选篇理由：全书 12 章中唯此章从「函数域自守形式 → 向量丛 → 层」走完几何化，且作者自称是「进入几何朗兰兹的一张地图」。
- 工序按 v2.1：原文两遍通读 → `工程文件/通读笔记.md`（三句话主旨、逐节论证地图、体裁清单）与 `工程文件/疑点清单.tsv`（17 条，8 列，`未解`=0）→ 术语冻结（`工程文件/术语表.tsv` 109 条）与 `符号表.tsv` 44 条 → 150 dpi 页图逐符号核公式（`工程文件/公式核对记录.md`；pdftotext 提取件公式全乱码，一律不采信）→ 分节落盘 → 三遍 xelatex。
- 质量：0 error / 0 undefined / 0 overfull / 0 缺字，7 处 Underfull（中文-数学混排）；逐页 110–130 dpi 目检，TOC 6 项、节号 1–4 与原书一致。
- 两条术语决定：① Hecke eigen-sheaf 作「Hecke 本征层」而非「Hecke 特征层」，因 §4.3 的 character sheaf 必须作「特征层」（SY02-11 旧译已在译者说明里交代改译理由）；② 原书「小节号与命题共用一套编号」照原书保留，`\ob` 与 `othm` 共用计数器。
- 排版取舍：不作页边码（右边界 2.6 cm 易 overfull），改在译者说明里给 13 行「原书页 ↔ 内容」对照表；8 条译注的来源统一 `\raggedleft` 独占一行，避免满行时被挤到行首。
- 同批新增 `datasets/gaits04/`：**23 张概念卡**，六轨 O（总览 1）/A（阿代尔与球表示 7）/B（尖点与 Langlands 对应 4）/C（向量丛与 Hecke 4）/D（层化与猜想 5）/E（附录 2）。每卡**至少一条批注**（共 23 条，类型限易错预警 / 含糊点拨 / 背景直觉），8 条译注按主题落入 `satake`、`unramified-lisse`、`bun-bijection`、`hecke-correspondence`、`bun-stack`、`eigensheaf`、`sheaf-function`、`character-sheaf` 八卡。每卡带原书页与 `ch12_sec*.tex:A-B` 行号锚；`python tools/make_cards.py --check` → 23 卡、0 错误、0 警告；全部 `reviewed` + `source-only`，按规则不标 `published`。
- 合规：底本为**在版图书**，按 COMPLIANCE R3 与 SY02-08 先例登记为「成品不公开」——译本 PDF 不随仓（`成品/说明.md` 给出本地编译方式）；原书文本层抽取、`work/pages/` 页面图均未入仓。`RELEASE_REGISTER.csv` 新增 SY02-13 行（图书、风险高、源码 L2 公开·受限、成品不公开、原文 L4 禁入、人工判定、合规）。
- 遗留：`site/catalog.json` 与 `site/p/` 仍停在 SY01 批次（SY02-11/12/13 均未登记），站点未重生成；gaits04 尚未做外部核验（`source-only`）。

## leanstmt B 批：Witten 2008 陈述层形式化（14 卡） — 2026-11-19

- 新增 `datasets/leanstmt/cards/statements/witten2008-{s01..s05,g01..g09}.json`：据 Witten, *Mirror Symmetry, Hitchin's Equations, and Langlands Duality*（arXiv:0802.0999v1，15 页；**印刷页 = PDF 页**）裁出 **14 张陈述卡**（5 `certified` + 9 `gap`），轨道 `W08`；与 A 批合计 26 卡（15 certified + 11 gap）。
- certified 5 条（都真编译、0 sorry）：① SL(N,ℂ) 的中心 = μ_N（`center_sl`，原文 §2：SU(N) 的对偶 PSU(N) 的离散核）；② 有限字符群基数 `|Hom(ℤ_N,U(1))| = N`（`card_dual_zmod`）；③ 典范同构 `ℤ_N ≃+ Hom(ℤ_N,U(1))`（`dual_zmod_equiv`）；④ 非正则奇点系数在 z = λw 下的伸缩律 `λ·(c/λ^{m+1}) = c/λ^m`（`coefficient_scaling`，§5 式 (5.1) 的重标度）；⑤ `Maps(Σ, Maps(C,G)) ≃ Maps(Σ×C, G)`（`gauge_maps_curry`，§6.1）。
- gap 9 条（各带中文 docstring 说明缺什么）：Y(G,C) 复辛与维数、A/B 模型、Hitchin 方程 (2.1)、解 ↔ 平坦联络 ↔ 希格斯丛、Hitchin 纤维化、**主定理镜像对称**、tame ramification 单值、wild/辫群、四维提升与 `Bun_G` 无整体商。
- 环境与复核：`leanprover/lean4:v4.36.0`、mathlib `d33c49ca43873d3746194325da62640cc893c9d9`；`lake env lean` 四个文件全部 exit 0（Statements 0 sorry、Gaps 2 / 9），`verification.jsonl` 26 行机器可复算；`lint_cards.py --strict` → `cards=26 ids=26 errors=0 warnings=0`；`build_index.py` 26 行、`render_md.py` 26 篇。
- 工程改动：轨道拆为 `W15`/`W08`，`SCHEMA.md` 升 v0.2（`source.pages` 两批约定：2015 印刷页 = PDF 页 − 1、2008 印刷页 = PDF 页；`leanstmt/witten2008-<key>` id 前缀），`README.md`/`MAP.md`/`ROADMAP.md`/`workflow/PRODUCTION.md` §六 同步；`tools/make_cards.py` 重写为两批生成、2008 批数据内联，A 批数据抽到 `tools/cards15_data.py`；`tools/lint_cards.py` 的 sorry 计数改为先剥注释（避免注释里提到 "sorry" 被判成 certified 卡所在文件含 sorry）。同批更新 `datasets/README.md` v0.19。

## dataset cdm14《晶体与 D-模》资料卡（35 张） — 2026-11-19

- 新增 `datasets/cdm14/`：据 SY02-12 译注本裁出 **35 张**资料卡（27 概念 + 8 推导），八轨 A（de Rham 预栈与晶体定义 4）/B（左/右晶体、$\Upsilon$、Kashiwara 6）/C（下降与归纳函子 6）/D（$t$-结构 8）/E（与 D-模的关系 4）/F（扭化 4）/G（扭晶体 2）/O（总览 1）。每卡一 JSON，字段与 gtgl15 同规范（`SCHEMA.md` 已改写为 cdm14 版：id 前缀 `cdm14`、页 1–65、来源 A/B/C/D）。
- 内容主线：$Y_{\mathrm{dR}}$ 的定义与保极限 → 左右晶体与 $\Upsilon$ 等价 → Kashiwara 引理 → h/fppf 下降与 $\ind^r$ 的单子性 → 两个 $t$-结构（含 $[-n]$ 平移、左完备、Gorenstein、$D(\heartsuit)\simeq\Crys^r$）→ 积分变换与 $D^l_X\simeq\mathrm{Diff}_X$ → 晶体 $\simeq$ D-模 → gerbe/扭化 $\mathrm{Tw}(Y)\simeq\tau^{\le2}(H_{\mathrm{dR}}\times_H*)[2]$ → 扭晶体。
- 质量门禁：`python tools/lint_cards.py cards --strict` → `cards=35 ids=35 dup=0 errors=0`；`build_index.py` 35 条；`render_md.py` 35 卡。推导卡逐步带 `locator`（印刷页）与 `provenance` A/B/C，非 A 步一律在 `gaps` 登记；每卡 `provenance_note` 点名「最没把握处」。
- 同批更新：`datasets/README.md` 十类表、目录树与版本记录 `v0.18`；`RELEASE_REGISTER.csv` 的 SY02-12 备注补「另附 cdm14 资料卡 35 张」；SY02-12 的 CHANGELOG 条目「遗留」改为「资料卡已裁，见 datasets/cdm14」。

## SY02-12 Gaitsgory–Rozenblyum《晶体与 D-模》中译注本（73 页） — 2026-11-19

- 新增 `08_source_code/SY02-12_晶体与D-模（Gaitsgory–Rozenblyum）/`：Dennis Gaitsgory, Nick Rozenblyum, *Crystals and D-modules*（arXiv:1111.2087v4，2014-10-02，65 页，未正式出版预印本）全书中译，`ctexbook` + XeLaTeX，成品 **73 页 A4**（正文 67 页 + 前置 4 页 + 参考文献 2 页），含译注 10 条、重画交换图 33 幅。
- 底本是导出代数几何里「晶体 = de Rham 预栈上的（归纳）凝聚层」这一路线的纲领性文本：§1 定义 de Rham 预栈 $Y_{\mathrm{dR}}$ 并证 laft 保持性；§2 左/右晶体与 $\Upsilon:\mathrm{Crys}^l\to\mathrm{Crys}^r$ 的等价、Kashiwara 引理；§3 h/fppf 下降与归纳函子；§4 两个 t-结构、$\mathrm{Crys}^r\simeq D(\mathrm{Crys}^r)^\heartsuit$；§5 与 D-模的等价；§6 扭化的 Picard 群胚 $\mathrm{Tw}(Y)\simeq\tau^{\le2}(H_{\mathrm{dR}}(Y)\times_{H(Y)}*)[2]$；§7 扭晶体。全书编号 277 条（编号段 174 + 定理类 103），中译本逐条沿用原编号，`\ref` 回指原书。
- 工序按 v2.1：先通读并交 `工程文件/work/通读笔记.md`（论证地图 + 20 条卡点）与 `工程文件/work/疑点清单.tsv`（58 条，8 列，`未解`=0）；术语先冻结（`工程文件/work/术语表.tsv`，133 条，列 en/zh/依据/备注）；每章对照 `工程文件/work/pages/` 的 65 页 150 dpi 页面图逐符号核公式，`pdftotext` 文本只作索引；交换图全部 `tikz-cd` 重画，不截图。
- 译注 10 条，全部带来源：9 条 A 级（原书节号、[GR1]、[IndCoh]、[GL:Stacks]、[BB]），1 条「译者按（上下文推断）」解释 §3.4.5 的 $k[\alpha]$（$\deg\alpha=-2$）反例机制；B 级来源 0 条、黑名单来源 0 条。主题覆盖：为何需要导出环、右晶体为何必须用 $\mathrm{IndCoh}$、形式邻域与形式完备化技巧、「那个」t-结构与反常 t-结构、Gorenstein 的「分次线丛」、晶体对 D-模的推广、扭化群胚与 TDO。
- 原文笔误 **13 处**只登记不改（`comaptible` p.9、`aribitrary` p.12、`th n-coconnective` p.14、`duaizing` p.21、`Corollaty` p.31、`indices` p.33、`functior` p.35、`ket(j` p.36、`Expilcitly` p.42、`amplidude` p.62、`forgeftul` p.63、`an an equivalence` p.63、脚注 12 `footnone`），译文按原意处理；另有一处 `transpoistion` 经检索确认原文并无此词，早先记录撤回。
- 成品：`成品/晶体与D-模（Gaitsgory–Rozenblyum）-译注本.pdf`（73 页，随仓入库）；`成品/SY02-12_交付报告.md`（交付物、关键数字、六道工序、译注表、笔误表、校订层次、遗留问题）；`工程文件/build.sh`（干净目录三遍 xelatex + 页数/Overfull/未定义引用检查，当前 **Overfull 0 / 未定义引用 0**）。
- 台账与元数据：`RELEASE_REGISTER.csv` 新增 SY02-12（arXiv 预印本，风险低，源码 L2 公开·受限，**随仓公开 / 成品在仓=是**，原文 L4 禁入，人工判定，合规，2026-11-19）；`03_translations_meta/SY02-12/投稿信息.md` 与工程根同名文件一致；README 主题分布表更新为 84 部 / 10,376 页（SY02 9 部 / 1,078 页）。`tools/check_compliance.py` 通过（2 条既有提示）。
- 合规：底本 PDF、`en_full.txt`/`en_raw.txt` 文本层抽取与 `work/pages/` 页面图均属 L4，未入仓；`.gitignore` 新增 `08_source_code/**/工程文件/work/en_*.txt` 与 `*_raw.txt` 两条排除规则，并为 SY02-12 成品 PDF 增加随仓例外（与 SY03-20 同属未正式发表 arXiv 预印本，台账登记「随仓公开」）。
- 遗留：术语索引与资料卡按约定等主人验收后再裁；本工程未做 index，未附预览 PNG。（2026-11-19 补：主人验收后已裁出 `datasets/cdm14/` 35 张资料卡。）

## SY03-20 Witten《规范理论与几何朗兰兹续谈》校订译注本 + dataset gtgl15（40 卡） — 2026-11-19

- 新增 `08_source_code/SY03-20_规范理论与几何朗兰兹续谈/`：Edward Witten, *More On Gauge Theory And Geometric Langlands*（arXiv:1506.04293v3，2017-07-28，79 页，未正式出版预印本）既有中译（62 页）→ **校订译注版 77 页**（源码 50 项 / 工程文件 / 成品）。正文 62 页 + 参考文献 2 页 + 附录 A 译注汇总 8 页 + 附录 B 术语对照表 3 页 + 中文概念索引 2 页。
- 校订：四位校订译手一人一章（§1–2.6.3 / §2.6.4–3.4.1 / §4–5 / §6–7）逐段对照 79 页原文，正文改动 **12 行**（P1 1 行：essentially 漏限定词；P2 11 行 7 组：术语统一 7 行、记号 2 行、专名 1 行、句义精度 1 行）。最重的是 §3 开头 "which was essentially described" 的限定词 essentially 原译漏（「实际上」→「实质上」）、"one-form" 原译「单形式」2 处；另有宏与记号统一、Stiefel–Whitney 专名、其余 5 处「一形式」统一为「1-形式」。逐条见 `工程文件/reports/ch0N_issues.md`。
- 译注 **57 条**（part1 15 / part2 13 / part3 17 / part4 12），每条带 `[来源：…]`：A 级原始文献为主（Witten 1988/1998/2008、KW 2006、Hitchin 1987×2、GNO 1977、Deligne 1987、Quillen 1985、RSW 1989、Donagi–Gaitsgory、Frenkel–Witten、Hausel–Thaddeus 等），B 级 nLab/Stacks 少量且均 web_fetch 实测 200、记 Last revised 与 2026-11-19 访问日期并与 A 级互证；黑名单来源 0 命中、「译者按（无外部依据）」0 条。附录 A 按节重列，编号「节号-序号」；附录 B 92 条中英对照（中文/英文/首见节），由 `\index{english@中文}` 机械生成。
- 原文疑误 **27 处**只登记不改（保留译文原样），其中特别影响阅读的 3 处加译注说明：$q'$/$q''$ 重复、§2.6.5 偶 $N$ 的 $K^{1/2}$ 依赖、§3.4.1 脚注曲率 $2\pi i\Sigma$ 与式 (3.38) 的 $i\pi$ 归一化差因子 2。
- 工程工具：`工程文件/tools/` 新增 `check_part.py`（UTF-8/LF/括号/$/环境配对/未转义 %）、`gen_appendix.py`（由 part 文件机械生成附录 A/B 与 `译注清单.tsv`）、`wrap_urls.py`（译注内裸 URL 包 `\url{}`）、`build.sh`（xelatex→makeindex→xelatex→xelatex + 日志审计 + 预览 PNG）。最终编译 **0 error / 0 undefined / 0 overfull**（109 条 warning 全为既有 hyperref PDF 字符串与 `\large` in math mode 字体警告，已登记疑点清单）。
- 字体：源码不随包字体；中文字体换装为**可检索方案**——`preamble.tex` 用 `\IfFontExistsTF` 链选 SimSun（宋体，正文）+ SimHei（黑体，粗体与标题）+ KaiTi（楷体），无 SimSun 时退 Noto Serif SC，再退 Fandol 并警告。原因：Fandol 的 OTF 缺 post 字形名，xdvipdfmx 写不出 ToUnicode CMap，旧成品 `pdftotext` 抽出 101 KB 却 0 个汉字、0 个「译注｜」；换装后 `pdffonts` 各字体 `uni=yes`、`pdftotext` 抽出 290 KB 中文（含 57 条译注与中文索引）、0 处 Missing character，页数仍 77、0 error / 0 undefined / 0 overfull；成品约 760 KB，源码 768 KB。`compile.py` 的字体清单校验改为 `fonts/` 存在时才执行，`build.sh` 的 ROOT 改为按脚本位置自动推导（两处均可移植）。
- 新增 `datasets/gtgl15/`：据本文裁切的 **40 张**资料卡（30 概念 + 10 推导），六轨 A（Hitchin 几何与谱曲线 17）/B（对偶环面与 T-对偶 4）/C（膜、线算符与本征膜 10）/D（'t Hooft 算符与赫克修正 3）/E（行列式线丛与本征值 4）/O（总览 2）；每卡带 arXiv 印刷页锚（印刷页 = PDF 页 − 1）、来源定位、pitfalls 与 provenance A/B/C；`lint_cards.py --strict` 0 error、`index.jsonl` 40 条、`render_md.py` 40 卡。维数类断言经复核按原文 eq (2.6) 更正（$\dim_{\mathbb C}M_H=2(g-1)\dim G$、$\dim_{\mathbb R}M_H=4(g-1)\dim G$；$\mathcal M\subset M_H$ 为复 Lagrangian、复维是环境的一半），修订记录见其 `workflow/PRODUCTION.md`。
- 既有资料卡核验并**直接修复**（仓主要求保证正确性）：独立核验员交叉核对 `datasets/kw06/`（67 卡）与 `datasets/glc/`（154 卡，重点 53 张），随后按核验结论把问题**直接修入数据集**，不再只上报。kw06 共改 **10 张卡、22 个文本点**：A 类 4 条 = (1) 把 *simply-laced*（单边）系统性误译为「单连通」——`mirror-symmetry.json`、`table1-and-ng.json`（含 title/步骤/标题）、`sdual-sl2z.json` 共 3 卡 6 处，反证 KW2006 印刷 pp.11–12（$F_4,G_2,\mathrm{Spin}(2k+1),\mathrm{Sp}(k)$ 单连通却 $n_g\ne1$）；(2) `geometric-langlands.json` 把 $M(G,C)$ 误注为「稳定 Higgs 丛」（KW2006 p.5 为全纯 $G$-丛模空间）；C 类 6 条（「一般纤维」×3、$\Xi$ 恒等加归一化说明与出处、$n_g$ 补 $B/C$ 族、术语「花边数」改直陈 `lacing number`、残留 simply-laced 统一）。glc **未见数学错误**，唯一实质问题是同一符号 $d_i$ 在 `hitchin-base`（指数）与 `hitchin-fibration`（次数）含义差 1，属约定差异，已在两卡互注并同步 `verification.jsonl` 的 note（不改 verdict/alignment）；另 kw06 `hitchin-fibration` 也补了 $d_i$ 约定说明。修后 kw06 `lint_cards.py cards --strict` → 67 卡 0 error、glc `lint_glc.py` → 154 卡 0 error 0 warning，两包 `index.jsonl`/`md/` 全部重生成。ch14.tex 第 23 行译注「次数」经核确属口误（英文原书 p.67 作 exponents），该文件属另一工程、不在本仓写作用域，仅记录。逐条反证与修复清单见 `工程文件/校对记录/既有资料卡问题上报.md`（30 KB、150 行）。
- 台账 `RELEASE_REGISTER.csv`：SY03-20 由「成品不公开/成品在仓=否」改为 **随仓公开、成品在仓=是**、复核日期 2026-11-19（底本为未正式出版 arXiv 预印本，依 COMPLIANCE R3 第二款）；`tools/build_release_register.py` 的 SY03-20 人工判定同步更新，并修正「随仓公开」工程的成品在仓状态判定（原先一律标「违规待清」）。
- 同步更新：`03_translations_meta/SY03-20/投稿信息.md`（与工程内同名文件一致，补齐 arXiv 编号与版本、译者署名、版本号、术语索引、分类）；`datasets/README.md` 十类表、目录树与版本记录 `v0.15`。
- 同日补记：成品 PDF 按新字体重出并核验（`pdftotext` 中文/公式/脚注/索引均可抽取，`pdffonts` 全字体 `uni=yes`）；两份 `投稿信息.md` 同步成品体积（约 760 KB）与字体策略；`datasets/README.md` 记 `v0.16`（资料卡修复 + 字体换装）。

## dataset functoriality 补交换图（42 张）+ 术语/记号冻结表入库 — 2026-11-19

- **交换图**：仓主要求「复杂交换图不画出来就没用」。资料卡 schema 新增可选字段 `diagrams`（tikz-cd 自足源码，≤4 张/卡，禁 `%`/`$$`/equation，标题 ≤40 字），并在 `SCHEMA.md` 写死原则「凡是原文用交换图讲清的一步，卡里必须把图也画出来，只写文字的『复合满足结合律』读者无法复核」。本轮给 **14 张推导卡**（26 图）与 **14 张概念卡**（16 图）补图：其中 18 张直取原文/中译本的交换图（式 (20)(54)(76)(80)(93)(95)(107)(111)(112)(113)(133)(135)(136)(140)(144) 等），其余按定义/定理重排为论证骨架并在 `note` 注明「原文未画」，不改箭头方向、标号与同伦标记。
- **工具**：新增 `tools/check_diagrams.py`——每图 `standalone` + tikz-cd 单独编译，失败回报首条 TeX 错误，`--png` 用 mutool 渲染 `md/diagrams/<slug>-<n>.png`，`--only` 过滤；`lint_cards.py` 增 `diagrams` 结构校验；`render_md.py` 增「交换图」节（PNG 链接 + tikz 源码块）。实测 **42/42 图编译通过**，PNG 逐张目检无乱码/断箭头。
- **术语冻结**：新增 `01_corpus_zh/terms_frozen_FUNCTORIALITY.tsv`（**209 条**：A 124 / B 77 / I 8，列同 SY02-09：英文/中文/等级/依据/首次出现/备注，备注含拼音索引键 `key=…` 与 D07 辛同胚裁决等）与 `01_corpus_zh/symbols_frozen_FUNCTORIALITY.tsv`（**76 条**记号：记号 / LaTeX 源码 / 读法 / 含义 / 首次出现 / 依据，按「导言区宏—辛拓扑与基本几何—Floer 与 A∞ 范畴—拼接 Floer 与对应—组合模型与应用」五组）。术语基 `01_corpus_zh/termbase.jsonl` 追加 **190 行**（`pkg=FUNCTORIALITY`、`status=confirmed`、`src_format=tsv`，19 条与既有全局条目重复者已跳过；旧 1630 行逐字节未动）。
- **复核**：术语表与译文的一致性抽查（`grep` 全书）——「干净」4 处、0 处「洁净」；「拼片」11 处、0 处「补片」；「哈密顿」28 处、0 处拉丁 Hamilton；唯一真冲突是 grading 旧注作「分级」而正文 19 处作「分次」，已把冻结表与 termbase 统一为**分次**。B 级依据只用已核 HTTP 200 的 nLab 页面（77 条，页面名与 URL 全记），无编造页码。
- **同步更新**：`datasets/functoriality/README.md`（规模行加 42 图、入口加交换图、质检命令加 `check_diagrams.py`）、`datasets/README.md`（十类表加交换图说明、版本记录 `v0.14`）、根 `README.md` 的 `01_corpus_zh/` 节（两张冻结表与新 pkg 说明）、`index.jsonl` / `md/`（83 卡重渲染，含图）/ `MAP.md`。
- 说明：全部卡仍为 `status: "draft"`、`rights: "rewritten"`；图为自绘/重排，不复制原文整图。

## dataset functoriality —— Abouzaid–Bottman《范畴辛几何中的函子性》资料卡（83 张）— 2026-11-19

- 新增 `datasets/functoriality/`：Abouzaid & Bottman, *Functoriality in categorical symplectic geometry*（arXiv:2210.11159v1，2022-10-20，68 页、43 图）中文译注本的资料卡 **83 张**——概念 56 / 推导 14 / 勘误 13，四轨 A（第 1–2 章 Floer、Fukaya、操作子原理、带曲率 A∞ 与边界上链）/ B（第 3 章 凝聚层与拉格朗日对应、拼接 Floer、Φ#、A∞-双模、伴随、辛约化）/ C（第 4 章 巫曲线与巫球、(A∞,2)-范畴 Symp、相对 2-操作子）/ D（第 5 章 Dehn 扭转、Khovanov、Floer 场论、HMS、形式群、Barr–Beck）。
- 页码锚：以 `pdftotext -layout` 逐页抽英文原文，按作者 LaTeX 的 `\section/\subsection` 顺序建 35 条「节号 → 印刷页区间」映射（PDF 页 = 印刷页），卡内 `sources.pages` 与 anchor 全部照该表；页锚覆盖 p.2–65 共 41 个印刷页。勘误卡 13 张对应译注登记的原文笔误（p.3、p.9、p.24、p.26、p.31、p.39、p.40、p.52、p.56×2、p.61、p.64、p.65），每张给「原文—应作—依据」三层。
- 质量：`lint_cards.py cards --strict` **0 error / 0 warn**（字段、长度、id 与文件名一致、related 可解析、页码 1–68、anchor 以「原书 p.」开头、禁本机绝对路径）；`audit_pages.py` 0 issue（页码落在所属节区间、跨度 ≤3 页、anchor 页码自洽）；`check_formulas.py --corpus book/` **232/232** 条公式在中译本 5 个章节源码中逐字命中；73 个推导步骤、266 条 pitfalls，推导卡每步带 `provenance`（A 原文明写 / B 补出 / C 判断）与 `locator`。
- 生成物：`index.jsonl` 83 行、`md/` 83 张 Markdown + `md/index.md`、`MAP.md`（mermaid 骨架 + 逐节卡表，由 `tools/gen_map.py` 生成）；`tools/` 另含 `lint_cards.py`、`audit_pages.py`、`build_index.py`、`render_md.py`、`check_formulas.py`；`workflow/PRODUCTION.md` 记来源三级、硬性规则与终审标准，`workflow/cards_plan.tsv` 为 70 条写作清单。
- 同步更新：`datasets/README.md` 的十类数据表、目录树与版本记录加 `v0.13`。
- 说明：全部卡 `status: "draft"`、`rights: "rewritten"`；第 5 节的 expectation 5.14/5.15 与 conjecture 5.6 按「预期」「猜想」措辞，未升格为定理。

## SY01-24 Siebert《镜像对称：代数几何专题讲义》中译注本（三校）+ dataset siebert — 2026-11-19

- 新增 `08_source_code/SY01-24_镜像对称（Siebert 讲义中译本）/`：Siebert 讲授、Van Dyke 记录 *Mirror Symmetry*（Fall 2019 课程讲义，108 页，未出版）→ 中译注本 **103 页**（源码 50 项 / 工程文件 / 成品）。
- 三校：正文改动 **32 行**（概览 1、ch01 4、ch02 6、ch03 4、ch04 5、ch05 3、ch06 9），类别为数学陈述 12 / 术语 11 / 表述 8 / 漏译 1。最重的是把数学条件译错的四处：ch02「阶为 $a$」应为「满足 $\varphi^a=\mathrm{id}$」、ch02 étale locally 误作「平坦局部」、ch03 命题 3.12 把局部完全交收窄成光滑、ch05 定理 5.3 自加光滑性假设且结论缺 $h$；另有 ch06「完美复形↔紧对象」方向说反、Polishchuk 刚性定理引成命题 3.1（应 3.7）。
- 依据：逐句对英文原文 + **nLab 与 Stacks Project** 相关条目 30 余条（条目名与 Last revised 日期全部记在 `工程文件/校对/三校汇总.md` 第 6 节；nLab 取不到的 13 条已如实列出）+ 回查上一轮术语表。
- 术语改定：单值化→**单值变换**（库内用量 272:78 支持）、退行锥→**回收锥**、向法锥变形→**形变到法锥**、上边界→**上边缘**；保留并说明理由：吹起、可表态射、丰/甚丰、接合部。新增 `成品/SY01-24_术语表.md`（70 条：中文/英文/原书首现页/本轮裁决）。
- 新增 `datasets/siebert/`：按原书分节裁出的 **75 张**数学资料卡（概念 46 / 推导 14 / 勘误 15；track A 概览与第 1 章 15、B 叠 11、C GW 与虚技术 11、D 环面几何 12、E 环面退化 12、F 同调镜像对称 12、O 术语 2），印刷页 7–106 覆盖 84 页，97 个推导步骤、84 条定理陈述、324 条 pitfalls、61 条 gaps；schema 与 `datasets/seidel` 同构，`lint_cards.py --strict` 0 error 0 warn，`index.jsonl` 75 条、`render_md.py` 75 卡 + index.md。
- 说明文件同步更新：`工程文件/使用说明.txt` 按三校重写（编译链、源码 50 项清单、本轮改动、原文问题 10 条）；`03_translations_meta/SY01-24/投稿信息.md`（与工程内同名文件一致）；`README.md` 统计块经 `make_stats.py --write` 重算（100 部工程 / 8696 文件 / 372.6 MB / 1662 个 .tex / 2125 张图 / 术语 1630 条）；`00_README.md` 的语料与工程数（49,035 段、100 部、1,630 条术语）与「成品 PDF 去向」表述按 R3 更正；`datasets/README.md` 版本记录加 `v0.12`。
- 台账 `RELEASE_REGISTER.csv` 追加 SY01-24（讲义、L2 公开·受限、**成品随仓公开**、原文 L4 禁入）；原文 PDF 不随仓、不发布、不给直链。
- 编译：XeLaTeX → Biber → XeLaTeX×2 → makeindex → XeLaTeX；103 页、0 Overfull、`main.ind` 70 条唯一词条；`工程文件/使用说明.txt` 已按本轮改定重写。

## SY07-10 Miličić《D-模的代数理论讲义》中文校订批注本 — 2026-11-19

- 新增 `08_source_code/SY07-10_D-模的代数理论讲义（Miličić）/`：英文讲义 150 页 → 中译本校订批注本 **153 页**（源码 / 工程文件 / 成品）。
- 校订：283 条编号条目与原文**逐条对齐（37 节零差异）**；改动 **79 处**（P1 25 / P2 44 / P3 10）。最重的是第 I 章 §10 整段漏译 6 条（10.5–10.10，已补译）与 §12–§13 把逆像 $i^+$ 全按直像 $i_+$ 录入 33 处（Kashiwara 定理陈述因此失真）。
- 体系：定理编号由 `[chapter]`（显示 1.1…1.79、与正文「节.序号」引用全盘错位）改为节内编号，恢复原书体系；术语统一（holonomic→完整、正像→直像）。
- 校注 **17 条**（I8/II2/III2/IV3/V2），每条末句标来源：Stacks Tag 00IN/00IP/00KE/0055/00LA/07BK/01BD/01BU/0A6Y 与 8 个 nLab 条目（附 Last revised）。
- 新增 `datasets/dmod/`：**61 张** D-模资料卡（59 概念 + 2 例子，九轨 O–H）；lint 0 错、原文对齐 `match 61 ／ broken 0`、`external-confirmed` 17 ／ `source-only` 44 ／ `rejected` 0。
- 台账 `RELEASE_REGISTER.csv` 追加 SY07-10（随仓公开，成品在仓=是）；`tools/check_compliance.py` 通过。

## dataset seidel 复核与扩卡 — 2026-11-19（70 张）

- 规模：54 → **70 张**（32 概念 + 8 推导 + 30 校订），补 operad、HPT、Kadeishvili、Yoneda、映射锥、拟同构、例外对象、directed A∞、Maslov 类、谱序列、Pin、Serre 函子、Dehn 扭转、PL 公式、LF 的 Fukaya 范畴、A_m 奇点 16 张概念卡。
- 复核：24 张旧概念/推导卡对照原书页图与 nLab/arXiv 逐条重审，**全部查出错误并改正**（含 theorem-b-construction 的包含方向、split-generation 的分裂闭包、matching-cycle 的构造、A∞ 符号约定）。
- 校订卡：30 张覆盖 `修订总表.tsv` 40/40 行，逐张回页图；12 张页码修正；新增 p183 `\subset`→`\in` 原书排印笔误登记。
- 两处拟修订经核不成立，正文已回退、卡改为“复核否决”记录：`section-6.tex:7`（p87 作 In fact）、`section-14-a.tex:44`（p199 作 explains）。有效修订 31 → **29**。
- 证据：`work/review/verification*.jsonl`、`report-verify-*.md`、`correction-coverage.tsv`；`lint_cards.py --strict` 0 error。

## dataset seidel — 2026-11-19（Seidel《Fukaya categories and Picard–Lefschetz theory》资料卡 54 张）

新增 `datasets/seidel/`：把全书校订工程（301 页译注本、187 条译者注、31 处译文修订 + 9 条术语统一）
裁成 **54 张资料卡**，按三条轨道组织（A：A∞ 与三角范畴；B：Floer 与 Fukaya 范畴；C：Picard–Lefschetz 理论）：

- 概念卡 16（A 6 / B 6 / C 4）：A∞ 代数与范畴、扭曲复形、Karoubi 完备化、分裂生成、正合三角；正合 Lagrangian、
  Floer 复形、Maslov 指标、行列式线、膜结构、Fukaya 范畴；Lefschetz 纤维化、消失圈、匹配圈、顶针。
- 推导卡 8（A 6 / C 2）：μ^d 分次、扭曲微分、映射锥、分裂生成、PL 归纳、定理 B 构造、变异、directed dg。
  每步带 `text/why/locator/provenance`，provenance 分 A（原书）/B（由原文推出）/C（上下文推断）。
- 校订卡 30（A 5 / B 12 / C 13）：一卡记一处初版错译，字段 `page/original/corrected/why/note`；
  由 `精选数据/修订总表.tsv` 的 40 行机械聚合（operad 2 条并 1、thimble 9 条并 1），页码取修订理由中的印刷页或
  `page_map.csv`，不手填。已知缺口：`section-10-cd.tex:41` 两条 H³→H² 因同 slug 合并为 1 卡。
- 结构：`SCHEMA.md`（csw 体系的 seidel 版，三卡型 + 三轨）、`cards/{concepts,derivations,corrections}/`、
  `index.jsonl`（54 行）、`md/`（54 卡 + index.md，按类型分目录）、`MAP.md`（三章骨架图）、
  `workflow/PRODUCTION.md`（输入、写卡规则、G0–G5 门禁）、`tools/{lint_cards,build_index,render_md}.py`。
- 工具链自检：`lint_cards.py --strict` **54 卡 0 error / 0 warn**；`render_md.py` 54 卡 + 索引。
- 权利：全部 `rewritten`；单处引文 ≤60 字（超长截断并在 `note` 注明），不复制原文段落；底本为 EMS 在版图书，
  译文与 PDF 不入公开仓库，只有卡片以 CC BY 4.0 发布。
- 材料来源：校订工程的 12 份分章报告、`译者注总表.tsv`（187 行）、`修订总表.tsv`（40 行）、`errata.md`；
  卡片与注文共享同一页码锚（印刷页 = PDF 页 − 8）。

## dataset glc — 2026-11-18（陈麟《几何 Langlands 讲义》资料卡 154 张，逐卡外部核验）

新增 `datasets/glc/`：把陈麟《Introduction to Geometric Langlands Theory》（清华 2023 秋讲义，
2025-08-08 修订，85 页、16 章 119 节）逐条裁成 **154 张概念卡**，按九条轨道组织
（O 总览 4 / A 整体类域论 4 / B Hecke 与 Satake 9 / C Whittaker 与 Laumon 20 / D Fourier 与洁净性 19 /
E 因子化与 Ran 空间 18 / F 消失与范畴猜想 30 / G 谱侧与 Hitchin 20 / H 局部等价与证明架构 30）。

- 硬要求「不能有错」的落地：**8 名 drafter 起草 + 16 名 verifier 一章一人独立核验**（两拨人不相交）。
  verifier 逐句与译本锚点对齐，再去 nLab / Stacks Project / 讲义参考文献逐字找依据，记录「哪句支持哪条断言」。
  结果：**external-confirmed 66 / source-only 88 / rejected 0**；`alignment=error` 9 条，已全部改正并复验。
- 抓到的 9 处实质错误包括：量子局部 GL 的「水平 $\kappa$」与「临界水平」混用、Whittaker 特征函数的指数符号、
  $\operatorname{QLisse}$ 的定义（应为 $\operatorname{IndLisse}$ 的左完备化）、范畴迹的单位/余单位对调、
  Fourier–Deligne 变换的 $t$-正合性、平均函子的基础情形、消失定理的秩条件 $k<\operatorname{rank}E$、
  $P=G$ 的归属、整体函子的提升方向。明细见 `datasets/glc/README.md` 修订表与 `verification.jsonl`。
- 结构：`SCHEMA.md`（csw v1 + `verification` 扩展）、`cards/concepts/*.json`、`verification.jsonl`（154 行台账）、
  `index.jsonl`、`md/`（154 个）、`taxonomy.md`、`MAP.md`、`workflow/PRODUCTION.md`（四闸 + 本批执行记录）。
- 工具链：`tools/lint_glc.py`（含 verification 交叉校验，`published` 不得是 source-only）、`build_index.py`、
  `render_md.py`、`gen_docs.py`，全部随仓；lint **154 卡 0 error / 0 warning**。
- 权利：全部 `rewritten`，不复制原文；`sources` 标章、节、条目号与印刷页。
- 根 `README.md` 新增「资料卡试点：几何 Langlands（`datasets/glc/`）」小节。

## dataset csw — 2026-11-17（Witten 1989 资料卡 40 张）

新增 `datasets/csw/`：把 Witten 1989（*Quantum Field Theory and the Jones Polynomial*，CMP 121, 351–399）
拆成 **31 张概念卡 + 9 张例子卡**，九条轨道（O 总览 / A 三维理论 / B 相空间 / C 几何量子化 / D 穿刺点与 BWB /
E WZW / F 对偶 / G 计算 / H 边界），与 `papers/WIT-1989-JONES/` 的 49 页讲义、97 页注疏本、六场研讨班记录配套。

- 结构：一卡一 JSON（`cards/`），渲染版 `md/`，索引 `index.jsonl`，依赖图 `MAP.md`，总表 `taxonomy.md`；
  规范 `SCHEMA.md`（概念卡 17 个必填字段、例子卡 16 个，`proof.status=sketch` 必须写 `gap_note`）。
- 工具链：`tools/_data1..5.py`（源数据）→ `build_cards.py` → `lint_csw.py` → `render_md.py` → `gen_docs.py`，
  全部随仓，`lint` 结果 **40 卡 0 error / 0 warning**。
- 队伍与流程：`workflow/PRODUCTION.md` 记录 Lead + historian/bibliographer/archivist/verifier 五角色、
  四道闸（结构 / 证据 / 内容 / 入库）与纠错流程；卡片的“原子断言”来自研讨班 `sessions/s1..s6` 的 claims。
- 权利：全部 `rewritten`，不复制原文；`sources` 逐条标印刷页与 tex 锚点。
- 根 `README.md` 新增「资料卡试点：Chern–Simons 与共形场论」小节，`datasets/README.md` 十类数据表增 `csw/` 一行。

## translation SY02-09 — 2026-11-17（成品 PDF 随仓公开）

袁瑶（Yao YUAN）*Langlands 纲领导论*（2020 年春季课程讲义，未出版，原稿 198 页）中译注本随仓发布：
`成品/Langlands纲领导论_中译注本.pdf`（162 页，11.3 MB）+ 两张预览图。

- 由仓内 `源码/` 原样重编：`xelatex → makeindex → xelatex ×2`，0 error / 0 Overfull / 0 未定义引用。
- 底本为公开课程讲义（未出版），台账 `成品级别=随仓公开`、`成品在仓=是`；R3 对在版图书仍不放行。
- `.gitignore` 增该工程 `成品/*.pdf` 反向规则；`投稿信息.md` 的成品说明同步。

## translation SY07-09 — 2026-11-17（陈麟《代数几何讲义 I》中译注本 + 定义与定理资料卡 366 张）

新增工程 `08_source_code/SY07-09_代数几何讲义I（陈麟）/`：Lin Chen（陈麟）*Notes for Algebraic Geometry 1*
（2025 年秋季课程讲义，英文，原书 171 页）的整本中译注本，以及从译注本逐条裁出的资料卡。

- 译注本 195 页：31 节（§0–§30）+ 附录 A（阿贝尔范畴）+ 附录 B（术语英中对照）+ 参考文献；
  定理类编号与原书逐条对应（「节.小节.序号」），205 条译注，引用 Stacks Project 123 个不同 Tag、nLab 15 条
  （均记 Last revised），术语 226 条；编译 xelatex ×2，0 error / 0 Overfull / 0 未定义引用 / 0 缺字。
- 资料卡 64 页 366 张：定义、定理、命题、引理、推论、断言、预备定义、命题—定义 8 类；
  每张标「§小节 · 原书页」，卡内交叉引用全部换成字面编号（全文无 `??`），书末附条目索引。
  生成链为 `工程文件/tools/extract_cards.py`（讲义源码 → cards.json）与 `gen_deck.py`（→ tex → pdf），两脚本随仓。
- 两份成品 PDF 随仓（`成品/`，共 1.7 MB）：底本为公开课程讲义、未出版，台账记
  `成品级别=随仓公开`、`成品在仓=是`；`check_compliance.py` 新增「台账驱动的成品放行」——
  登记为随仓公开的工程，其 `成品/*.pdf` 才通过 R3，其余工程仍按原红线拦截。
- 原书笔误 50 余处（Algbera/Algera、Haussdorff、Principle open subschemes、$f_*$ 与 $i_*$ 互换等）
  一律不改编号与结构，正文按正字排印并在译注或《疑点清单》说明；疑点 55 条全「已解」。

## translation SY07-08 v1.1 — 2026-11-17（术语更正：presheaf 前层 → 预层）

仓主指出 presheaf 的标准中文译名是**预层**（本库术语基原本就有 `前層 → 预层` 一条），
而 SY07-08 初稿误作「前层」。本次全量改正，并把判据写进术语基与工程纪要：

- 术语基 `01_corpus_zh/termbase.jsonl`：`前層 → 预层` 由 `candidate` 升级为 `confirmed`（等级 A、记裁决来源）；
  新增 `presheaf 预层`、`constant presheaf 常预层`、`morphism of presheaves 预层态射` 三条英文条（1627 → 1630 行）。
- SY07-08 正文：32 个文件「前层 → 预层」（21 个块共 72 处含索引项），索引键 `qianceng → yuceng`、
  `changqianceng → changyuceng`；重编译 **209 页 / 0 未定义引用 / 0 Overfull / 0 缺字**，条目编号仍 12 节全连续（210 条）。
- 审计方向翻转：`check.py` 禁用术语由「预层」改为「前层」，`normalize.py` 规则改为「前层 → 预层」，防止回退。
- 交付报告新增「术语更正记录」一节；`工程文件/工作流与决策纪要.md` §3 记录决策链与教训
  （**开译前先 grep 术语基，库里有条目者不得自行「通行译法」式新造**）。
- 成品 PDF 依 COMPLIANCE v1.0 不随仓；仓内只更新交付报告、术语表与三张预览图。

## datasets v0.10 — 2026-11-17（kw06：Kapustin–Witten 资料卡 67 张）

`datasets/kw06/`：把 K–W 2006 的三份工作底稿（219 页解经本、46 页导读讲义、第二期研讨班八轮报告）
压成**概念卡 + 推导卡**：40 张概念卡、27 张推导卡、约 100 个推导步骤。

- 每张卡都带印刷页锚（`B p.N`，必要时带式号）、常见误解（≥2）、相关卡；概念卡另有核心公式与
  「定理 + 证明或缺口」（complete / sketch / gap 三态诚实标注）。
- 推导卡每步四栏：`text`（做了什么）/ `why`（为什么必须这样）/ `locator`（原文页）/ `provenance`
  （A 原文写了 / B 原文暗示我们补的 / C 我们的判断）。
- 工具链：`tools/draft_cards.py`（从解经本 JSONL 起草）、`tools/lint_cards.py`（--strict 0 error）、
  `tools/audit_pages.py`（134 条 B 底本 anchor 逐条回页文本核，0 issue）、`tools/build_index.py`、
  `tools/render_md.py`（67 份可读 Markdown + 索引）。
- 骨架图 `MAP.md`（mermaid，四维→扭化→紧化→二维→Langlands→回到四维）、分类 `taxonomy.md`、
  规范 `SCHEMA.md`；全部 `rights: rewritten`、`status: dev`（机器自检 + 抽核，未人类逐卡认证）。

## lecture-notes v1.0 — 2026-11-17（Kapustin–Witten 十讲导读讲义）

`05_seminar_witten/seminars/SEM-0604151/lecture_notes/`：46 页 TeX 讲义，
把 231 页原文压成十讲，供第一次读原文的人用（形态上区别于 219 页解经本与研讨班报告）。

- 结构：写在前面（三条读法 / 前置 / 记号 / 十讲地图 / 三条诚实提醒）+ 八讲正文 + 附录 A 术语 90 条、
  B 习题 30 题（均带提示）、C 参考文献与阅读路线。
- 每讲统一五件：本讲目标 → 正文（2,200–3,200 汉字）→ 本讲核心 → 跟读提示（原文页段）→ 自检问题；
  断言带 `\src{B p.N}` 页锚，可回原文逐条核对。
- 质量：两遍 xelatex 0 error、0 overfull、0 missing character；`tools/check_lectures.py --strict` 0 issue。
- 附带：第 3 讲把 (3.52) 的正确形式与「OCR 把倒数读反」的坑写进正文（对应解经本 v1.2 勘误）。
- 已知薄弱：§1.4 可解性依赖 T-对偶直觉、§2.3 GNO↔^L G 只给一行、§8.1 三类膜四维推导未展开。

## seminar v1.0 — 2026-11-17（SEM-GL2 第二期八轮 + 合册）

`05_seminar_witten/seminars/SEM-GL2/`：威腾讨论班第二期结项（draft-v1.0）。

- **组织**：三文本轮读。B = Kapustin–Witten 2006（hep-th/0604151，231 页）切八节 U01–U08，
  D = Frenkel《Gauge Theory and Langlands Duality》（arXiv:0906.2747，32 页）与
  C = Witten《Mirror Symmetry, Hitchin's Equations, and Langlands Duality》（arXiv:0802.0999，15 页）
  为全员通读的前置导读。每轮五拍：报告 → 三席质询 → 修订（before/after diff）→ 证据核验 → 独立复算 → 语料入库。
- **产出**：8 份定稿报告（合计约 10 万汉字、约 2,100 处 `B p.N` 页锚）、8 份讲义、
  112 条七类语料（reasoning 24 / concept 24 / challenge 16 / misconception 16 / qcard 16 / meta 8 / crosswalk 8）、
  8 份 verify + 8 份 recalc（复算脚本可重跑）、合册 198 页 PDF、三文对读表 20 主题、盲区清单 40 条、训练价值终评。
- **质量门**：每轮 `check_round.py` 0 error / 0 warn；语料 `check_package.py` 112 条 0 error；
  合规 `--compliance` 0 error（无原文、页图、逐页文本、整节译文、本机路径）。
- **副产物（真收获）**：讨论班抓出已发布解经本 SEM-0604151 的 **6 处实质错误**并回原页图核对后重编：
  (3.52) 共轭位置写反（v1.2，5 处）；§4.2 (4.11)(4.20)、§10.5 (10.36)(10.41)(10.42)、§12.3 复 Hitchin
  的下标 bar 丢失一族（v1.3，5 文件 8 式）。教训：locator 对得上不等于公式对，文本层抽取会系统性丢上划线。
- **局限**：单次讨论水平；语料未经人类认证，只能标 dev；证据抽核是抽样；B 的严格化路线未展开。

## datasets v0.9 — 2026-11-16（路径积分资料卡：50 张）

新增 `datasets/pathintegral/`：把李思《量子力学与几何》第 2 章「路径积分形式」拆成
**1 张总览 + 29 张概念卡 + 20 张例子卡**。五条轨道：A 定义与时间切片 → B 高斯与谐振子
（精确答案）→ C 渐近方法与半经典 → D 格林函数、WKB 与隧穿 → E 威克图、Moyal 与量子 HKR。

- 概念卡：定义、要点、公式、定理与逐步证明（每步有 `why`）、易错点、相关卡、逐条出处；
  例子卡：设定 → 计算 → 结果 → 可独立复核的 `check`。共 65 条定理、219 个证明步骤、
  109 个例子计算步骤、145 条公式、207 条易错点。
- 配套：`README.md`（概念卡/例子卡用法、三条推荐路线、页码约定）、`taxonomy.md`（50 张总表）、
  `MAP.md` + `map.svg/png`（五轨脉络图）、`SCHEMA.md`、`index.jsonl`、`md/`（50 张渲染版）、
  `tools/`（lint、页码审计、索引、Markdown、地图、总表）、`workflow/`（生产协议与提示词）。
- 质量门：`lint_pi.py` 50 卡 0 错 0 警告；`audit_pages.py` 0 问题；中文散文与底本比对
  无连续 20 字相同片段（最长 14 字）。独立审校修掉：伽马函数拉普拉斯推导漏 `λ^s`、
  拉普拉斯端点半高斯误用、斯托克斯射线与反斯托克斯射线混淆、位置完备性循环论证、
  虚时间记号冲突、预解核 `iε` 跳步、WKB 前因子的方向分支与 `m/ℏ` 因子、自由格林函数
  符号解释等。
- 书中存疑（未擅改底本，在对应卡 `pitfalls` 注明）：p.83 动量本征态归一约定；p.90
  §2.3.1/§2.3.2 页码边界；p.120 例 2.7.3 的 `A` 应为 `A²`；p.123 起格林函数端点次序；
  p.144 例 2.8.8 的 `Aut(Γ)` 应为 `D4` 而非 `Z2³`；命题 2.8.11 证明漏 `i/(2πn)`；
  ch02a.tex:1451 斯托克斯射线判据与上文矛盾；§2.5.2 与 §2.5.3 的指数符号约定不一致。
- 权利：全部 `rights: "rewritten"`；公式照录，出处逐条标原书印刷页（80–160）。
- 文档：`datasets/README.md` 升为十类并加 `pathintegral/` 行；根 README 增加「资料卡试点：
  路径积分」入口与框架地图。

## datasets v0.8 — 2026-11-16（几何量子化资料卡：48 张）

新增 `datasets/geoq/`：把李思《量子力学与几何》第 5 章「几何量子化」拆成
**1 张总览 + 27 张概念卡 + 20 张例子卡**，每张卡可单独抽出使用。

- 概念卡：定义、要点、公式、定理与逐步证明（每步有 `why`）、易错点、相关卡、逐条出处；
  例子卡：设定 → 计算 → 结果 → 可独立复核的 `check`。共 55 条定理、214 个证明步骤、
  97 个例子计算步骤、163 条易错点。
- 配套：`README.md`（概念卡/例子卡用法、复习与教学、三条推荐路线、页码约定）、`taxonomy.md`（48 张总表，逐卡标
  印刷页与源码行）、`MAP.md` + `map.svg/png`（四轨脉络图）、`SCHEMA.md`、`index.jsonl`、
  `md/`（48 张渲染版，供阅读/打印/Anki）、`tools/`（lint、页码审计、索引、Markdown、
  地图）、`workflow/`（生产协议与可复用提示词）。
- 质量门：`lint_geoq.py` 48 卡 0 错 0 警告；`audit_pages.py` 0 问题；中文散文与底本
  比对无连续 20 字相同片段。两轮独立审校修掉 18 处数学/记号问题（星交换子 ℏ 因子、
  极化局部解空间维数、马斯洛夫计数、哈密顿向量场符号、$G_0/G_1$ 次序等）。
- 书中三处存疑：p.276 归一化系数、p.280 Segal–Bargmann 变换指数、ch05b.tex:1426
  特例符号；均未擅改底本，在对应卡 `pitfalls` 注明。
- 权利：全部 `rights: "rewritten"`；公式照录，出处逐条标原书印刷页（250–296）。
- 文档：`datasets/README.md` 升为九类并加 `geoq/` 行；根 README 增加「资料卡试点」
  入口与框架地图。

## datasets v0.7 — 2026-11-16（第一本书拆完：43 个词条）

在 v0.6 的 17 条基础上补齐 Tachikawa 全书：**43 个词条、187 条定理、130 个例子**；
128 条证明为 `complete`（原书没证的标【补】），59 条为 `sketch` 并写 `gap_note`。

- 新增词条（26）：奇异同调、CW 复形、上同调环、Hurewicz；示性类、陈类、Stiefel–Whitney、
  Euler 类、Pontryagin 类；分类空间、Thom 同构、Chern–Simons；Čech 上同调、群上同调、反常；
  旋量、Clifford 代数、Bott 周期；K 理论、十重分类；eta 不变量、配边、广义上同调、指标定理；
  toric code、瞬子。
- 代表性补证：∂²=0、cup 积 Leibniz 法则、Euler–Poincaré 公式、Poincaré 引理、Stokes 广义定理、
  Hurewicz（S^n 特例）、dCS=tr F²、大规范变换量子化、BPST 自对偶与 8π²/g²、2^{2g} 简并。
- 代表性计算：CP^n 的 c(TCP^n)=(1+c)^{n+1} 与陈数、RP² 的 w1/w2、S² 的 e 积分=χ=2、
  K(S²)=Z⊕Z、KO(S^n) 表、十重分类读数、S³ 上 CS 作用量 −2π、Landau 能级 η̃、K3 的 Â=2。
- `datasets/encyclopedia/README.md` 更新为「第一本已拆完」，列出全部 43 条；README/目录树/统计同步。
- 状态：1 条 reviewed、42 条 draft；独立复核后升级（复核重点：标【补】的证明与页码）。

下一步：复核已写词条并升级；接入用户提供的带答案习题集与人工精选例子；超对称场论词条（长期重点）。

## datasets v0.6 — 2026-11-16（词条库：按概念而不是按书组织）

新增 `datasets/encyclopedia/`：第一本供料是立川裕二《物理学家用代数拓扑》，但分类轴是**概念词条**，
不是书或章节。17 个词条、74 条定理、50 个例子；59 条证明为 complete（原书没证的标【补】），
15 条为 sketch 并写 gap_note。

- `datasets/encyclopedia/README.md`：定位（改写而非搬运）、词条字段、六条写作纪律（自足、证明完整、
  例子要算、改写不复制、页码真实、诚实标注）、权利边界（`rights: rewritten`；单处引文 ≤60 字，
  累计 ≤10%；不复制图）。
- `datasets/encyclopedia/ENCYCLOPEDIA.md`：词条 JSON 规范（definition / theorems[proof.steps] /
  examples / physics / pitfalls / related / sources）。
- `datasets/encyclopedia/taxonomy.md`：约 45 个词条的总表与出处页码，SUSY 类目先占位。
- `datasets/encyclopedia/entries/`：17 个 JSON。几何（流形、定向、连通和、李群）、丛论（纤维丛、
  主丛、向量丛、切丛、自旋结构）、同伦（同伦群、长正合列、Hopf 纤维化、覆盖空间）、上同调
  （微分形式、de Rham、Stokes、Mayer–Vietoris）。demo 词条流形为 reviewed，其余 draft。
- `tools/entry_lint.py`：id/路径一致、类目白名单、summary 长度、complete 证明 ≥2 步且每步有 why、
  sketch 必须有 gap_note、例子必须有 computation/result、页码 1–207、与译稿 12 字重合告警
  （按符号断句，避免公式把句子拼成假重合）、`--index` 生成 index.jsonl。
- 合规：`COMPLIANCE.md` §11 增第 9 条——只收改写词条，不收原书/译本章节；单处引文 ≤60 字、
  累计 ≤10%；不复制原图；pages 必须真实；有异议按 §8 撤下。
- `datasets/README.md` 升为「八类数据」，加 `encyclopedia/` 行与 `rights: rewritten`。

后续：第二批 ch6–ch8（同调、示性类、Chern–Simons）、第三批 ch9–ch13（群上同调、旋量、K 理论、
指标定理）；用户将提供带答案的习题集与人工精选例子；超对称场论词条是长期重点。

## datasets v0.5 — 2026-11-16（SEM-0604151 讲义生产的数据流）

把「K–W 2006 分层解经本」的制作过程本身作为数据发布：不只是成品，还有**怎么一步步做出来的**。

- 新增 `datasets/traces/KW06-04.lead.jsonl`（52 条）：决策流。清点 421 份材料 → 确认底本无中文全译本 →
  定四层结构与 S1–S8 编号 → 派 12 个写作单元（并发上限 8，4 个被拒后补派）→ 整合修（重复 label、
  私有宏、伪引用）→ 机器审计 → 首版 207 页 → 用户反馈 → 四张交换图 + 附录 D 60 条 → v1.1 219 页。
  每条带 `action`（read/tool/write/check/fix/decide/think/report）、`observation`、`decision`、`error`；
  `fidelity="reconstructed"` 标明是从会话摘要重建，不是原始事件导出。
- 新增 `datasets/traces/KW06-04.units.jsonl`（17 条）：15 个写作单元（lead + 2 结构层 + 4 骨血 + 2 细度 +
  1 对照 + 1 语料 + 1 讨论班 + 3 问答录）的回执：交付统计（页数/锚点/A-B-C/图表）、自编译结果、
  **最弱两处**。弱项不是装饰：它们被原样写进书的前言「已知薄弱处」。
- 新增 `datasets/workflow/KW06-04_讲义生产协议.md`：可复用协议——分层产品定义、并发分工模型、
  writer 提示词模板、共享约定（页码映射 / 公式号核对 / A-B-C 三级标注）、5 道验收门、
  **13 条环境坑与对策**（Windows PowerShell 无 pwsh、.ps1 无 BOM、xeCJK `\colorbox` 崩溃、
  tikz-cd 文本模式、`\shortstack`、圈号缺字、Poppler 缺 Adobe-GB1、CRLF 文件、Select-String 忽略大小写等）。
- 语料侧：该工程 `derivation/dialogue.jsonl` 60 条（附录 D 的机器可读版，A 级、带原文短引与页锚）
  与既有 308 条推导链一并发布在 `05_seminar_witten/seminars/SEM-0604151/`。
- `ds_publish --write`：12 个可发布文件、0 条被阻（trace 记录无 rights 字段，按规则视为可发布）。
- 训练视角：这批数据的价值在「错误 → 修复」的配对（报错文本 + 修法）与「验收门」的判定过程，
  不是成品文字的又一次誊写；因此 trace 保留 `error`/`outcome=partial` 的记录，不做美化。

## datasets v0.4 — 2026-11-16（第一批 L0 修正与三张跨工程精读卡）

按"先修余料、再补理解"的顺序做了第一批实活，并把成本记下来，作为是否上量的依据。

- 新增 `tools/ds_fix_l0.py`：读 `harvest_queue.jsonl`，按 `para_id` 回改 `01_corpus_zh/zh_paragraphs.jsonl`；
  默认只 `--dry-run`，`--apply` 才落盘；删除 `meta_block`/`template` 段，去尺寸残渣、合并空白、展开未定义宏；
  改动留档 `datasets/fixes/l0_batch01.jsonl`（before/after 各截 2,000 字）。
- 关键实现：宏**不能全局展开**。`SY01-17` 的导言把 `\R`、`\C` 定义为 `\mathcal{R}`、`\mathcal{C}`，全局换成
  `\mathbb{R}` 会改错语义；改为按工程扫 `源码/**/*.tex|sty` 的 `\newcommand`/`\DeclareMathOperator` 建表，逐工程展开。
- 第一批（队列前 50 条）：44 条修正、3 条删除、3 条无改动；语料 49,038 → 49,035 段，4,035,712 → 4,035,682 汉字。
- 新增 3 张跨工程 L2 精读卡：`SY01-01` 谱流（分次自同构的显式作用，补原文一句带过的构造）、
  `SY01-09` SYZ 猜想的启发式推导（A-膜模空间 = X̌、逐纤维 T 对偶、两处 resp. 的交叉对应）、
  `SY03-08` Chern–Simons 形式在规范变换下的全导数项（符号与左右作用约定绑定）。
- `datasets/PUBLISH.json` 重生成：10 个可发布文件、0 条被阻；`candidates/` 与 `fixes/` 属内部台账，不参与发布清单。
- 成本：L0 约 0.5 人时/50 条；L2 单卡 AI 起草 2–3 分钟、人工复核 8–12 分钟。

## datasets v0.3 — 2026-11-16（存量回收：`ds_harvest.py` 与五级标注）

不追 Lean，不追"再译几篇"；把库里已经译过、但价值没榨干的"余料"找出来，补成可训练的中文数学推理数据。

- 新增 `tools/ds_harvest.py`：确定性打分（不调用模型），规则为 `flags`（meta_block / orphan_number / empty_ref /
  overlong / junk_trimmed / layout_residue）、未展开宏（`\R \C \Z \Hom \dd \mathrm \ref` 等）、悬空引用、碎片/超长段、
  本机路径残留、工程尚无精读卡；输出 `datasets/candidates/harvest_queue.jsonl`（每工程上限 25 条 + 术语候选 200 条）。
- 首跑：2,009 个段落候选、1,412 条 `status=candidate` 术语；选定 700 条入队。最高频信号是"工程尚无精读卡"（1,985 段），
  其次是未展开宏（374）、碎片段（321）——说明存量里最大的一块价值是"还没被理解"，不是"还要再译"。
- 新增 `datasets/workflow/余料回收.md`：三种采样（审计/主动/覆盖）、五级标注（L0 修正→L1 术语→L2 精读→L3 数学条目→L4 对话流）、
  "AI 提议 + 规则校验 + 人工抽检"流程、质量指标；明确不做 Lean 形式化，校验靠可复核的证明步骤与依赖。
- `datasets/README.md`、`README.md`、`datasets/math/README.md` 同步：`math/` 的校验以人工复核为主，形式化有现成产物才收录。

## datasets v0.2 — 2026-11-16（转向数学与推理：`datasets/math/`）

方向调整：模型缺的不是「译法」，而是数学理解、证明能力与**中文推理链**——研究级中文数学语料近乎空白，
现有数学语料以英文为主（NuminaMath 86 万条英文 CoT），中文数据集中在 K-12 题库。据此把数据集主力从
`parallel/`（翻译对齐）转到 `math/`（数学推理条目），`parallel/` 降为术语与表达的小样本。

- 新增 `datasets/math/README.md`：记录定义（`kind/statement/context/proof/proof_steps/dependencies/
  difficulty/verification/rights`）、生产流程（选点→自足化→写证明→挂依赖→校验→门禁）、扩量顺序、
  反面清单；设计参照北大 AI4Math 的三条经验（命题级检索、层级展开、形式化反馈）。
- 新增 `datasets/schema/math.schema.json`（draft-07）；`verification.kind ∈ {lean,human,none}`，
  `status ∈ {checked,sketch,unchecked}`，标 `lean` 必须给编译过的 `artifact`。
- 试点 `datasets/math/SY05-25.sec1.jsonl`：6 条中文数学记录——复辛流形定义、Riemann–Hilbert 对应、
  Y(G,C) 的复辛结构（含非退化性的 gap）、A/B 模型的几何前提、广义复结构形变、量子几何 Langlands；
  每条带 `proof_steps`（含 `gap`）与 `dependencies`，难题标 `sketch` 而非 `checked`。
- `tools/ds_lint.py` 支持 `math/`：字段、id、`kind/lang` 枚举、`verification` 结构、字数上限
  （陈述 ≤4,000 / 证明 ≤12,000 / 单条 ≤24,000）；`ds_lint` 47 条 0 错，`ds_publish --check` 7 文件 0 blocked。
- `COMPLIANCE.md` §11 增第 8 条「数学校验诚实」；`datasets/README.md` 改为七类数据并写明方向调整；
  `README.md` 的 `datasets/` 小节与结构表同步。
- 下一步（P1）：每部 arXiv 工程挑 3–5 个技术引理，目标 150 条；形式化对（NL↔Lean）先做 20 条能编译的。

## datasets v0.1 — 2026-11-16（P0 试点：把译本变成可训练数据）

v1.5.0 解决了"什么能发"，这一轮解决"发了以后怎么让模型真的学到东西"：只给译文不够，训练缺的是
**原文片段、译法理由、工作过程**。新增与译本并列的第五类资产 `datasets/`，先以 SY05-25（Witten,
arXiv:0802.0999）第 1 节为试点跑通全链路。

- 新增 `datasets/README.md` 与 `datasets/schema/*.schema.json`（6 个 draft-07 schema）：平行片段、
  精读卡、高光、工作流事件、概念图谱、评测题；id 形如 `SY05-25.p0001`。
- 试点 41 条记录：`parallel/` 7 条（原文↔译文↔为什么这样译）、`deepread/` 4 张（含证明骨架与跳步补全）、
  `highlights/` 3 条（C* 作用论证、Im Ω 上同调平凡、形变枢纽）、`bench/` 3 题（带 rubric 与 must_not_include）、
  `kg/` 6 节点 6 边、`traces/` 12 事件（含一次 lint 报错→修复的真实过程）。
- 权利三分：`self` CC BY 4.0 可训练；`arxiv:<id>` 逐篇核许可、未确认只留 ≤300 字引用；`book` 只进
  `datasets/_internal/`（`.gitignore` 已忽略），永不发布、不进公开训练集。
- 新增 `tools/ds_lint.py`（结构、id、行号、字数、权利、敏感路径）与 `tools/ds_publish.py`
  （发布前过滤，生成 `datasets/PUBLISH.json`）；`ds_lint` 41 条 0 错，`ds_publish --check` 6 文件 0 blocked。
- `COMPLIANCE.md` 新增 §11：引用上限（原文 ≤600 字/条、单条 ≤1,400 字；精读卡 ≤6,000 字）、
  不得新增 L4、行号可追溯、发布过滤、trace 脱敏。
- `.githooks/pre-commit` 同时跑 `check_compliance.py` 与 `ds_lint.py`；`README.md`、`00_README.md` 增
  `datasets/` 说明。
- 下一步（P1）：把同一协议推到其余 36 部 arXiv 工程，再做 22 部讲义；图书底本只做 `_internal/`。

## v1.4.3 — 2026-11-15（《纪律》v2.1：社区类来源白名单扩为 nLab / Stacks Project / ProofWiki）

作者决定：**社区类来源不再只认 nLab**。Stacks Project 与 ProofWiki 与 nLab 并列进入 B 级白名单，
可作译注依据（须与 A 级交叉验证，正文一律不缓存）。理由是各专业的实际查证路径不同：
代数几何核定理用 Stacks（带 `Tag` 编号与完整证明），标准定理拆"显然"跳步用 ProofWiki，
概念网络与文献线索用 nLab。

- `04_playbook/01_数学文献翻译纪律.md` 升 **v2.1**：
  - §2.5.2 来源分级 B 级行改为「社区类来源白名单：nLab、Stacks Project、ProofWiki」；
  - §2.5.2 末尾 callout（原「nLab 是社区类来源的底线」）改写为白名单制，并说明白名单之外仍是线索级；
  - §2.5.3 改为「社区类来源三家分工」，新增 **Stacks Project**、**ProofWiki** 两节的强项／局限／引用写法／许可注意；
  - §2.5.3 首选入口表新增 ProofWiki 行，Stacks 行的定位说明改写；
  - §2.5.4 查证六步第 3 步按语义分派（概念→nLab、定理与证明→Stacks 并记 `Tag`、跳步→ProofWiki）；
  - §2.5.9 新增「白名单（可作 B 级依据，只存链接与短引用）」与「线索级（可看、不可引）」两段，
    白名单为**穷举制**，新增一家须 Lead 书面批准；
  - §10 铁律 12／13 同步；版本日志新增 v2.1 行。
- `04_playbook/00_学术翻译总纲.md` §8「来源红线」、`04_playbook/README.md` 动笔小节同步为本白名单口径。
- `README.md` 施工标准的版本号 v2.0 → **v2.1**；93 份 `03_translations_meta/*/投稿信息.md` 的版本引用同步。
- `08_source_code/SY01-17_同调镜像对称性浅入门/工程文件/数学文献翻译纪律.md`（v2.0 旧副本）**整体覆盖为 v2.1**，
  仓库内不再并存两个版本。
- 许可注意：ProofWiki 正文 CC BY-SA、Stacks 正文 GFDL、nLab 无正式许可——三者均只存「条目名 + 链接 + 修订日期 + ≤200 字短引用」，
  正文不落库，避免把 SA／GFDL 的传染性带进 CC BY 4.0 的语料库。

## v1.5.0 — 2026-11-16（合规整改：下架、两层许可、台账与提交门禁）

外部第三方评估发现仓库存在四类合规风险，本轮全部处置。**v1.4.2 的「全库统一 CC BY 4.0」作废**——
译文是第三方作品的演绎作品，仓主无权对全库发 CC BY，更无权许可商业训练。详见 `ASSESSMENT_2026-11-16.md`。

- **下架 8 个文件 / 12.6 MB**：SY02-09 的他人讲义原本（198 页 PDF + README）、6 个随仓成品 PDF
  （SY02-11、SY05-25、SY07-08、SY08-02、SY02-10，及 SY05-25 源码下的 `main.pdf`）。
  文件移入仓外私有归档 `_private/2026-11-16_合规下架/`（含 sha256 清单），Git 索引删除。
- **新增 `COMPLIANCE.md`**：四级发布模型（L1 自产全公开 / L2 译文公开受限 / L3 成品仅外链 / L4 原本与扫描件禁入）、
  9 条红线、内容处置表、撤下流程、历史与镜像说明、grandfather 条款。
- **新增 `RELEASE_REGISTER.csv`（96 行）** 与 `tools/build_release_register.py`：逐部登记底本类型、权利状态、
  成品去向；当前 96/96「合规」，41 部走 Release 外链、52 部成品不公开、3 部暂无外链。
- **新增 `tools/check_compliance.py` 与 `.githooks/pre-commit`**：提交前自动拦截原本/扫描件/成品 PDF、
  原文直链、越权许可措辞、未登记工程；当前 6,763 个文件 0 违规。
- **许可改为两层（`LICENSE` v1.1）**：自产层（元数据、术语、标注、轨迹、方法、脚本、站点）CC BY 4.0；
  译文层（译文、译注、语料正文、译文源码）保留权利、仅非商业学术研读、可撤下，其他用途须底本权利人授权；
  明确「未获任何出版社或作者商业授权，也不声称已获授权」。280 处模板句、101 个站点页脚、6 份总纲/说明同步改写。
- **`_PDF清单.tsv`**：41 条 `raw.gitcode.com` 原文 PDF 直链删除，换成 arXiv 摘要页；成品直链仅保留 Release 附件；
  SY02-11 的本地路径、SY02-09 的原本行清空。
- **隐私清理**：`site/catalog.json` 删除 264 处本机绝对路径字段（`proj`/`pkg`/`pdf`），
  trajectory 与日志共 323 处路径替换为 `<HOME>`；13 个 UTF-16 临时输出与 2 个过期迁移脚本删除。
- **`.gitignore`** 增加合规章节：`原本/`、`07_originals/`、`**/pages/`、成品 PDF、编译产物、`_private/` 等一律不入库。
- 统计口径修正：成品只按「有 Release 外链」计数（41 部 / 50.8 MB）；语料 49,038 段 / 81 个工程有正文。

## v1.4.2 — 2026-11-15（许可统一：全库 CC BY 4.0，欢迎训练与蒸馏）

作者决定：**不再区分语料层与译文层，全库统一 CC BY 4.0，公开声明欢迎训练、蒸馏与商用（署名即可）**。
起因是第三方评审的 P2——「语料 CC BY 4.0 明确允许训练」与「译文 CC BY-NC-SA 4.0（非商业）」自相矛盾，
而 `00_README.md` 还留着「默认不用于任何模型训练」。

- 新增仓库根 **`LICENSE`**：CC BY 4.0 全文口径 + 原文权利声明（不授予原文权利、原文 PDF 不随库发布、48 小时内响应撤下）
  + 「语料卫生是内部纪律，不构成对使用者的限制」+ 历史口径（旧表述作废）。
- `README.md` / `DATASHEET.md` / `00_README.md` / `04_playbook/README.md` 许可段全部改写为单一来源，指向 `LICENSE`。
- `00_README.md` 的「训练数据卫生：默认不用于任何模型训练/微调/蒸馏」删除，改为「我们鼓励用于训练，无需申请许可」。
- **285 个工程模板**（`03_translations_meta/*/投稿信息.md` 等）里的
  「语料 CC BY 4.0 + 译文与工程文档 CC BY-NC-SA 4.0」双轨句，统一改为「全库统一 CC BY 4.0，欢迎训练、蒸馏与商用」；
  另有 5 个写「本项目语料默认不用于训练，须经 Lead 书面批准」的模板同步改正。
- 逐部译本的「译注部分 CC BY-NC-SA / CC BY-NC」表述改为按 `LICENSE` 的 CC BY 4.0；
  底本为 NC/ND 的书仍保留「对外分发受原文许可约束」的说明（原文权利不因本许可转移）。
- `site/audit-2026-11-15.html`、`AUDIT_2026-11-15.md` 的整改验收表：该 P2 行由「未改」改为「已修」。

## v1.4.1 — 2026-11-15（语料整改，第三方评审后）

首次由外部第三方对本库做质量评审（报告：`AUDIT_2026-11-15.md` / `site/audit-2026-11-15.html`，
判定 **B+ 有条件通过**），并按评审结论修掉可修项。**语料口径因此全部更新**，旧数字（44,522 段 / 71 包 / 3,668,359 汉字）作废。

### 修了什么

- **补包**：此前有译文却没进语料的 10 个工程入库（新增 `01_corpus_zh/_append_pkg_generic.py`）——
  SY01-20、SY01-21、SY01-22、SY02-10、SY05-23、SY05-24、SY05-25、SY07-08、SY08-01、SY08-02，
  **+4,516 段 / +367,525 汉字**（原语料 +10.0%）。语料现为 **49,038 段 / 81 个工程 / 4,035,712 汉字**。
  每行新增 `seg="blank"`（切分口径）与 `tier="B"`（未经人工评级）。`SY02-11` 无可用 `.tex`，仍缺。
- **路径误伤**（`tools/scrub_publish.py`）：脱敏正则曾把 TeX 换行 `\\` 当成 UNC 路径吞掉/替换成 `<本地路径>`；
  改为保 TeX 元字符、只认真盘符/UNC 路径，并回填 **36 个 `.tex` 的 99 处**与语料 22 行（重算 `para_id`）。
- **数学语义**（`01_corpus_zh/_tex_clean.py`）：`UNWRAP` 不再吞 `\mathrm` / `\operatorname` / `\hbox`。
- **宏展开**（`01_corpus_zh/_append_pkg.py`）：`unwrap_all()` 改用配平展开器，不再用裸正则（会把 `\mathrm{e}^{2\pi i}` 剥成 `e}^{2\pi i}`）。
- **可移植**：`_append_pkg.py` / `_build_corpus_v3.py` 里硬编码的绝对路径改为基于 `__file__`。
- **缺陷可见**（新增 `_repair_2026-11-15.py`，只加 `flags` 不改正文）：`empty_ref` 481、`layout_residue` 90、
  `orphan_number` 2,621、`meta_block` 10、`overlong` 12、`junk_trimmed` 214、`placeholder_in_math` 4、`unbalanced_math` 7。
- **统计口径**：`make_stats.py` 新增「语料覆盖」行；README / DATASHEET / QA_REPORT / `00_README.md` / 欠账台账全部回填实测值。

### 没修（已写进诚实缺陷表）

工程自定义宏未展开（7,816 段 / 21,923 处，需重跑抽取器并喂 `\newcommand` 表）；历史清洗吞掉的
`\mathbb/\mathcal` 参数无法还原；近重复未对新增 10 包重算（1,418 仍是下界）；EN↔ZH 对齐仍缺。

## v1.4.0 — 2026-11-15

新增 Elliott 2016 年西北大学博士论文《几何朗兰兹对应的规范场论面向》（228 页）的**全本重译注本**，
并**撤下 2026-11-12 的初版（v1）**，以 v2 覆盖同名路径。

### 为什么撤下 v1

v1 的框架（章节、定理体例、页锚、术语表）可用，但逐句对照底本后，问题在句层而不是个别笔误：

- **数学内容译反**：p.16 把 BPS 界的「下界」写成「上界」，与紧邻的不等式 $E\ge\alpha|m|$ 自相矛盾；
  p.95 费曼积分漏负号；p.82 两因子次序对调；p.180「the second supercharge」误作「第二个直和项」；
  p.202 主从颠倒。
- **术语不一**：root datum 作「根系数据」（与 root system 混）、holonomy 作「完整」、
  divergence 作「全导数」、vanishing/nearby cycles 作「消没闭链／邻近闭链」。
- **公式图表错位**：表 1.2 以「版面」为由删去 $SL(mn;\mathbb{C})/C_m$、$Spin(8n)$、$Spin(8n+4)$ 数行；
  p.94、p.135 交换图错位；p.159 图漏一条竖箭头。
- **页锚错乱**：第 1 章缺 p.10/p.11/p.25/p.26/p.47 五处；附录自 p.216 起整体滞后一页。
- **漏译**：**定理 B.8（p.228）整条未译**、致谢全节未译、p.37–38 与 p.163 各缺一整句。

读 v1 有可能读到与原文相反的数学陈述，因此整包撤下，不做「打补丁式」维护。

### v2 交付（`08_source_code/SY02-11_Elliott2016几何朗兰兹对应的规范场论面向/`、`03_translations_meta/SY02-11/`）

- **113 页**译注本（1,236,270 B）：正文汉字 71,675 → 73,927（+3%），前置件 575 → 1,215（补译摘要与致谢）。
- **206 个页锚**（第 1 章 46 / 第 1 部分 49 / 第 2 部分 84 / 第 3 部分 13 / 附录 14），逐页连续、无缺无重。
- **补全漏译**：定理 B.8、致谢全节、p.37–38 奇异支撑句、p.163 截面配对句。
- **参考文献 137 条重建**（136 个唯一 key；原书自身两条同用 `[BD04]`，照录），修折行碎条、连字、分解音标 30 余处。
- **四幅 Feynman 图矢量化**：按底本 PDF 的矢量路径逐条转写为 TikZ（宽图 9.5 pt 虚线、小图 1.8 pt 点线），
  PDF 内无位图；同时输出 600 dpi PNG 供 Markdown 阅读。
- **nLab 校定**：15 个词条、16 条对照译注（geometric Langlands correspondence、singular support、
  factorization algebra、BV formalism、twistor space、L∞-algebra 等）。
- **术语统一 16 组**：root datum→根数据、超 Yang–Mills、全纯–拓扑扭转、proper→真（proper）、
  on-shell→在壳（on-shell）等，并入 `00_术语表.md`。
- 原文疑似笔误 10 条一律**照录另加译注**，不擅改正文；清单见 `08_校订说明.md` 第八节。

## v1.3.0 — 2026-11-15

新增 Witten《镜像对称、Hitchin 方程与朗兰兹对偶》（arXiv:0802.0999v1，15 页）的**译注本**。
这是本库第一次把「nLab 词条级批注」与「篇末框架梳理」同时作为一级交付物：正文一字未增，
全部补充移入 46 条【译注】与一篇《译者后记》。

### 新工程（`08_source_code/SY05-25_镜像对称、Hitchin 方程与朗兰兹对偶/`、`03_translations_meta/SY05-25/`）
- **41 页**译注本（ctexart + xelatex）：正文六节语义级忠实翻译，节号、公式号（(2.1)–(5.1)）、
  脚注位置与 22 条参考文献一律保留原位；作者原注 5 条以【原注】标记，与【译注 x.y】混排、全文连续编号。
- **译注 46 条**（§1 6、§2 8、§3 8、§4 7、§5 7、§6 10）：来源分三级 A（原文/经典原始文献）、
  B（nLab，60 余个候选 slug 先探 HTTP 200 再取 `Last revised`，与 A 级交叉核对，标访问日）、
  I（纯由原文推得，标「译者按」）。404 词条（`SYZ conjecture`、`hyperkähler quotient` 等）一律不引。
- **《译者后记》**（5 节 + 图 2）：一句话论点、六节依赖链、三条主线、文献导读、读法建议；
  图 2 用 TikZ 画出 §1→§5 的推导依赖与 §6 对 §1 的「模空间应读作叠」反向修正。
- **两张图均以 TikZ 重排**：图 1 是原文第 4 页以文字排出的 Hitchin 纤维化示意图（caption 注明「内容未变」），
  图 2 为译者新增依赖图（caption 注明「为译者所加」）。
- **附录 A** 术语表 38 条 + 记号表 18 条；**附录 B** 46 条译注汇编——两者与正文脚注同源，
  由 `工程文件/tools/gen_tables.py` 从 `notes_data.py`（译注单一真源）一次生成。
- `工程文件/`：README（可复现工作流）、SPEC（体例与判据）、精选片段 10 条、校核记录（编译 7 处修复、
  逐页目视、46=46=46 数据一致性）、`译注清单.tsv`、tools 三脚本（`notes_data.py`、`gen_tables.py`、
  `build.ps1` 一键重建）。
- 排印处理：前置页 roman ii–iv 与正文 arabic 1–37 分离、目录点线统一；日志只剩 Underfull，
  **无 Overfull / 无缺字 / 无 undefined / 无 TeX 错误**；PDF 元数据（标题、作者、主题、关键词）已写入。
- `_PDF清单.tsv` 增一行（成品 41 页 / 489,675 B；原本 15 页 / 216,398 B，直链待 Release 上传后回填）。

## v1.2.0 — 2026-11-14

新增一部**课程讲义**（Yao YUAN 2020 年春季课程《Langlands Program: an introduction》，23 讲、原稿 198 页）的
中文**译注本**工程。与前几部不同，本工程的主交付不是「重译」，而是按 v2.0 施工标准对既有译本做**逐页复核校订**，
并把「学生向译注」做成可追溯的独立附录——这是本库第一次把「译注」当作一级交付物来管理。

### 新工程（`08_source_code/SY02-09_Langlands纲领导论/`、`03_translations_meta/SY02-09/`）
- **162 页**译注本（ElegantBook 重排），覆盖原稿 198/198 页、23 讲 87 节、299 个原书编号对象。
- 23 讲**逐页对照**原稿校订（正文可信、公式一律回页面图像逐符号核对）：A 类数学错误改正文、B 类漏译补回、
  C 类语言病灶清理；原稿笔误不改正文而留痕。
- **译注 144 条**（126 条 `\znote` 带来源 + 18 条 `\znoteplain` 仅上下文推断），**原稿笔误登记 147 条**；
  正文脚注 + 附录 A《译注来源总表》+ 附录 B《原书笔误与存疑登记》，两份附录由脚本从 `notes/notes_*.tsv` 全量重生成。
- 来源分级按 v2.0 §2.5：A 级本讲参考文献教材/原始论文、B 级 nLab / Stacks / MathWorld / DLMF、I 级本库译注；
  无依据者只能写「译者按（上下文推断，无外部依据）」。nLab 覆盖不到的概念建 `nlab/alt/` 来源库（37 份），
  并对两批共 110 条译注做了 URL/修订日期/内容真实性抽查（PASS 98 / WARN 11 / FAIL 1，全部整改）。
- 08 带完整可编译源码（26 个 tex + 62 幅原书矢量图 + 224 项术语表 + 前两轮的 `audit/` 记录）。
- `工程文件/`：通读笔记（v2.0 §1.0）、疑点清单 TSV（8 列 9 条全结案）、施工细则、分章报告 23 份、
  译注登记 TSV 23 份、来源库与抽查记录、15 个流水线脚本（nLab 抓取/索引、单章编译自检、附录生成、审计）。
- 另附**读书笔记**（`成品/Langlands纲领导论_读书笔记.pdf`，7 页）：三句话主旨、四层地图、三条主线、
  核心概念对照表、十个最容易读错的地方、阅读路线——由 `work/build_note.py` 从 md 经 pandoc + ctexart 排版。
- **原本随仓**：`08_source_code/SY02-09_Langlands纲领导论/原本/`（讲义合并本，23 讲 / 198 页 / 4,936,559 B，
  附 SHA256 与「原稿页 = 印刷页」的页映射说明）。这是本库唯一随仓保存的原文——作者公开授课、未正式出版，
  经仓主指定发布，供逐页对照与读者核对；`_PDF清单.tsv` 增一行指向该文件（成品列仍留空，本库不发布书籍/讲义类成品）。

### 术语与参考资源入库（新增 `07_refs_nlab/`、`01_corpus_zh/terms_frozen_SY02-09.tsv`）
- **术语定案表** `01_corpus_zh/terms_frozen_SY02-09.tsv`（223 条）：英文 / 中文 / 等级 A·B·I / 依据 / 首次出现讲次 /
  本轮校订备注。这是第一份**冻结**术语表——23 讲逐页校订后的统一口径（含「分圆域」替换「圆分域」、
  「射有限」替换「投有限」、「零调消解」「忠实平坦有限表现」「阿基米德素位」「范映射」等定名），
  以后翻几何 Langlands 的文献先查它，避免同词异译。
- **术语基升级**：`termbase.jsonl` 中 `pkg=SY02-09` 的 215 行由 `candidate` 升为 `confirmed`，
  并补 `level`（A/B/I）/`source`（依据，nLab URL 或教材版次章节）/`lecture`（首次出现讲次）三字段。
- **nLab 参考资料库** `07_refs_nlab/`：`pages/` 120 条 nLab 条目摘要（抓 Instiki 源码，保留 `last_revised`，
  可直接写进译注来源行）；`alt/` 37 份替代来源卡（nLab 只有存根/404 的经典数论与表示论概念改引 A 级教材、
  MathWorld、Stacks）+ 书目底账 `_BIB.tsv` + 110 条来源真实性抽查记录；`tools/` 抓取与索引脚本 + 示例清单，
  并附 `README.md` 说明「先查缓存 → 补抓 → 降级到 A 级教材 → 才写译者按」的取源顺序与红线。
### 语料（`01_corpus_zh/`）
- 新增入库脚本 `_append_pkg_sy0209.py` + 预清洗器 `_tex_clean_sy0209.py`：本工程用 `\sourcepage{原书页}`
  做页锚点（无段落 id），故按页锚点切段；`\znote/\znoteplain/\idx/\lref/\refitem` 等自有宏在清洗阶段剥除。
- **+384 段**（含公式 366；带页锚点 381），全库 → **44,522 段 / 唯一 42,955 / 含公式 38,393（86.23%）/ 汉字 3,668,359**；
  `with_page_orig` 3,642 → **4,023**。验收 `leftover_macro = 0`、精确重复 0。
- 术语基 1,412 → **1,627**（+215，`status=candidate`，去重键 `(foreign, zh)`）。
- 本轮两个术语裁决记录在案：**cyclotomic field → 分圆域**（旧译「圆分域」11 处，库内无先例，按学界惯例定案）；
  **profinite → 射有限**（旧译「投有限」12 处，库内有先例，直接沿用）。

### 过程层（`02_trajectories/`）
- `02_trajectories/SY02-09_精选片段.md`：10 条判定链，含四条「改正文 vs 只加注」的分界判例
  （算得清的错误改正文、缺假设不可替作者判的只加注）、t-结构左右正合的「定义无对错」裁决、
  nLab 张冠李戴（polarization）、书目不许加版次，以及跨章符号 grep 一致性。

## v1.1.0 — 2026-11-14

新增一部**正式出版专著**的完整工程（Clay 数学研究所《Dirichlet Branes and Mirror Symmetry》中文校订版），
首次用「原书页锚点」做语料增量入库，并把整书对照校订的流水线沉淀成 playbook 与一条精选轨迹。
本版基于 v1.0.1 的**瘦身后**仓库（03 不再重复存源码、会话分片与成品 PDF 在 Release 附件）。

### 新工程（`08_source_code/SY01-23_Dirichlet 膜与镜像对称（Clay 专著）/`、`03_translations_meta/SY01-23/`）
- 530 页译本，逐段对照 Clay 官方 PDF（697 页，底本与成品 SHA256 均已钉死）校订：**正文 201 处 + 术语/记号 90 处 + 文献 18 条**。
- 08 带完整可编译源码（250 文件：main.tex / book-adapt.sty / elegantbook.cls / 15 个章节 tex / 222 张矢量图 / references.bib 476 条 / index-zh.tex）。
- `工程文件/`：BRIEF、README、编译说明、build.ps1、校对标准、14 个流水线脚本、`reports/`（11 份分章日志 + 术语审计 + 落地回查 201/201 + 完整性审计）、`deliverable/`（校订报告 + 术语对照表）。
- 按「正式出版书籍底本不发布成品 PDF」的约定，本工程**不含成品 PDF**；03 只留 `投稿信息.md`（瘦身后规矩）。

### 语料（`01_corpus_zh/`）
- 新增入库脚本 `_append_pkg.py` + 宏展开器 `_tex_clean.py`：按 `\SourceParagraph{id}{PDF页}` 锚点切段，**一段一个 `page_orig`**。
- **+2,952 段**（含公式 2,559；带页锚点 2,950），全库 → **44,138 段 / 唯一 42,570 / 含公式 38,027（86.15%）/ 汉字 3,625,154**；`with_page_orig` 692 → **3,642**。
- 验收 `leftover_macro = 0`（`\BookCite/\BookEqRef/\BookSectionRef/\BookChapterRef/\BookRef/\footnote` 全部转纯文本）、孤立花括号 0、精确重复 0。
- 术语基 657 → **1,412**（+755，`status=candidate`，去重键 `(foreign, zh)`）。
- `DEDUP_REPORT.md` / `QA_REPORT.md` 更新为增量后实测值；SY01-23 未跑 MinHash，近重复 1,418 记为下界。

### 过程层（`04_playbook/`、`02_trajectories/`）
- 新增 `04_playbook/07_整书对照校订流水线.md`（11 节：锚点对齐 → 分块 → 判据 → 断言式批改 → 落地回查 → 完整性审计 → 合并重建 → 交付装配，附七个坑），必读顺序表加第 6、7 行。
- `04_playbook/tools/review_pipeline/` 收录本次 14 个脚本；`02_trajectories/SY01-23_精选片段.md` 记录 11 条判定链。
- 轨迹 401 → **402 条**（新增 score 9.90）；`traj_stats.json` 同步（扫描 1007 / 候选 952 / 入选 402 / 均分 7.32）。

### 统计
- `make_stats.py --write` 刷新 README：**91 部（77 部带完整源码）/ 5,819 文件 294.1 MB / 1,505 tex + 2,115 图 / 41 部成品 PDF 50.8 MB（Release）/ 语料 44,138 段 / 术语 1,412 / 轨迹 402**。

## v1.0.1 — 2026-11-13

语料质检版：v1.0.0 的语料虽然保住了公式，但仍混有大量**排版残渣**（目录条目、环境名表、
`figures/*.png` 图注、`0pt 3.2pt` 尺寸残渣）和**近似重复段**。本版逐段清洗并标注。

### 语料（`01_corpus_zh/`）
- **残渣清理**：440 段在第一个目录/图注标记处**截断保留正文前缀**（不再整段丢弃），
  230 段清洗后确认为空壳而删除。旧版被误杀的真内容（如 SY01-02 的译校说明）已回补。
- **新增 `near_dup_of`**：MinHash-LSH（4 band × 2 row，Jaccard ≥ 0.8）标注 **1,421 段**近重复，保留不删。
- **新增 `zh_chars`** 字段；全库汉字 **3,354,874** 字。
- **公式内占位符修复** 4 段（`<本地路径>` → `\text{[略]}`）、**定界符修复** 5 段（孤立 `$`）。
- 最终：**41,186 段 / 唯一 39,619 / 含公式 35,468（86.1%）**；新增 `QA_REPORT.md` 质检报告。
- 重建脚本升级为 `_build_corpus_v3.py`（v2 已删）。

### 仓库瘦身（2026-11-14）
- **消除 03/08 重复**：删除 `03_translations_meta/<编号>/源码/` 与 `工程文件/`（1511 + 518 个文件，约 45 MB）——
  与 `08_source_code/` 逐字节相同；源码与工程文档统一以 08 为唯一来源。两份 03 独有小文件（`smoke/o.txt`、`_tmp_rules.txt`）
  已转存到 08 对应目录并加 `-from-03meta` 后缀。
- **大体积资产外置**：`06_sessions_raw/` 的 4 个 `.zst` 分片（145 MB）与 41 部成品 PDF（50.8 MB）移到
  Release `v1.0.1` 附件；仓库内保留 `06_sessions_raw/_分片说明.md`、`_attachments.json` 与
  `03_translations_meta/_PDF清单.tsv`（含附件直链）。
- **历史重写**：被移出的文件已从全部历史清除并 force push；检出体积 524 MB → 约 280 MB，clone 不再下载这些二进制。
- **文档同步**：README、`00_README.md`、`DATASHEET.md`、`_PDF清单.tsv`、`MANIFEST.json` 全部重算。

### 说明
- 本版**历史已压缩为单提交**：v1.0.0 中带残渣的语料不再能从本仓库历 clone 到，避免下游误用。

## v1.0.0 — 2026-11-13

首个语义化版本。基于外部评审（19 条建议）逐条核实后的修复版。

### 语料（`01_corpus_zh/`）
- **公式保真重建**：旧版把 `\Sigma`、`\mathcal{N}`、`\oplus` 等剥成 ASCII 骨架（41,202 段中 **0 段**含公式），
  现改为保留 `$...$` / `\[...\]` / 数学环境原样：**41,416 段，其中 35,562 段（85.9%）含公式**。
- 新增 `para_id`（内容哈希，全库唯一）、`page_orig`（694 段有原书页码）、`env`（定理/定义/证明/正文）、
  `tier`（工程评级）、`dup_of`/`dup_pkg`（重复指向首个出现）。
- 术语基升级为 `termbase.jsonl`（657 条，含 `lang` 标注：en 104 / ja 325 / other 228；冲突 0），
  取代旧的 `terms.tsv`（`source_kind` 列语义错位、混入日文词条）。
- 新增 `DEDUP_REPORT.md`：重复 1,594 段（3.85%），保留并标注而非静默删除。

### 工程源码（`08_source_code/`）
- 新增该目录：86 个工程、`工程文件/` + `源码/`（LaTeX + figures），**不含任何 PDF**。
- **补回 342 张插图**（`figures/` 下的 PDF 型图此前被「跳过所有 PDF」的规则误伤），
  现仅 2 张在库中缺失（`SY01-08/fig1-1.png`、`SY05-08/fig_p012_a.png`，源目录亦无）。
- 04 与 08 的 1337 对同名 `.tex` 在 blob 级 100% 一致（已验），约定「08 为源、03 为派生」。

### 卫生
- 删除 25 个空文件（`chunks/_src/*_pages.txt`、`work/dbg_style.txt` 等中间产物）。
- 脱敏改为 **JSON 感知**（`tools/scrub_publish.py`）：先解析再清洗字符串值。
  此次 **13 个文件 / 65,701 处** 替换。顺带修复了上一版脱敏**写坏 JSON** 的问题
  （`zh_paragraphs.jsonl` 446 行、`traj_selected.jsonl` 全部行解析失败），两文件已从源数据重建。
- 不发布原文：删除 `originals` 分支（原文 PDF 不再出现在任何分支）。

### 校验
- 新增 `.gitattributes`（`* text=auto eol=lf`，二进制例外）。
- `MANIFEST.json` 改为按 **提交后的 blob 重算**（`build_manifest.py`），
  并在仓库内提供 `tools/check_manifest.py` 单进程复算（6818 文件 10 秒，0 不一致）。
- `_build_summary.json` 由脚本生成，不再手写（旧值声明 6256 文件，实际 6818）。

### 文档
- `README.md` 规模表改为 `make_stats.py` 自动生成（统计块 `<!-- STATS:BEGIN/END -->`），
  修掉「86 部译注本 / 20 部只有成品 PDF」等漂移表述（实际 86 个工程、14 部无源码）。
- **许可表述调整**：语料、轨迹、会话为 CC BY 4.0，并明确写明**欢迎用于模型预训练 / 微调 / 蒸馏**；
  译文与工程文档为 CC BY-NC-SA 4.0。去掉了旧版「默认不用于任何模型训练」的表述。
- 新增本文件与 `DATASHEET.md`。
- `06_sessions_raw/_分片说明.md` 重写为 UTF-8（旧文件是乱码），补**整包 sha256**、双平台拼接命令、解压与读取说明。

### 计数（v1.0.0）
- 仓库：6,819 文件 / 479.7 MB（按 blob 计，不含 `MANIFEST.json` 自身）
- 工程 86 部（72 部有完整源码）· `.tex` 1,338 · 插图 1,845 · 成品 PDF 41 部 50.8 MB
- 语料 41,416 段 · 术语 657 条 · 轨迹 400 条 · 会话分片 4 片 144.6 MB

## v0.x — 2026-11 之前

非版本化的迭代期：83 部译注本（10,303 页）陆续完成，工程源码、元数据、术语表、轨迹与会话逐步入库；
无 tag、无 CHANGELOG，`MANIFEST` 与 README 数字存在漂移（本版已修）。

### 同批 · SY02-45 审校整改（独立审校 2 严重 + 4 一般已清零）

- 严重 ①：`\Ql` 宏漏上划线，32 处系数域误作 $\mathbb{Q}_\ell$ → 改 `源码/preamble.tex:134` 为
  `\overline{\mathbb{Q}}_\ell`，逐处核对 32 个上下文均为 ℓ-进系数域，改后与 `s01` 既有 9 处写法统一。
- 严重 ②：§1 p3→p4 同段被拆成两段 → 删 `s01-intro.tex` 的空行并把 `\srcpage{4}` 并入上一行，已用
  `pdftotext` 复查编译稿第 3 页确认合段。
- 一般 4 条（「局部常」漏「值」、quasitorsor 硬译、上同调/上同调层、6 处超 70 汉字长句）与建议 6 条
  （`\e` 改斜体、定理 1.7 出处移入标题、语序、「深度（depth）的考量」、「既开又闭的子叠」、
  「它对 $G$ 是非挠的素数」）全部采纳；`工程文件/reports/审校.md` §7 逐条记录整改与复查结果。
