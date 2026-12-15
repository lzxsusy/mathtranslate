# 《规范场论与几何 Langlands 纲领》文献底座 · SOURCES.md

> 工程：PHYS-GLC-SURVEY｜审计：librarian｜状态：**初版（继续核验）**，2026-12-15
> 本文件只登记文献与源文本，不写综述正文。一切页数、页码与标题均尽量回原 PDF、arXiv 元数据或工程底本核对；未能核实的字段在 `sources.tsv` 写 `?`，并在 §7 说明。

## 0. 审计口径（先读这一节）

1. **页码基准**：正文一律引「原文印刷页」（论文页脚/页眉印出的页码），不引译本 PDF 页，也不在未注明时引 arXiv PDF 页。各源换算规则见 §6 与 `PAGE_RULES.md`。
2. **已下载核对的 arXiv PDF**（只用于核页数/页码，不入仓）：KW06、W08、F09、W09N、W09-6D、K08QGL、GW08B、W15、G16、GW21、G21、K10、KS07、KSV10、W07、GW08SD、GW08J、GW06R、FG20、T11、GW08Q、GW08R、T07 以及 GLC I–V、Ben-Zvi 2026 的 arXiv 元数据。仓库已有的原 PDF（`工程文件/work/底本.pdf`、`source.pdf`）也用 `pdfinfo`/`pdftotext` 核过首末页。
3. **译本**：页数由 `pdfinfo` 实测（个别仓库缺 PDF 的注明）；AI 译注本只作查找入口，不能当权威译文；引用原文以 arXiv 版为准。所有译本都未经独立同行审校（各工程 README/版权页大多自述）。
4. **不采信既有综述页面**：本文件只把 `datasets/` 下卡片与各工程 README 当线索，关键书目、页数、页码偏移已回 PDF/源码/arXiv API 核对；冲突处见 §7。
5. **arXiv API 核对时间**：2026-12-15（`https://export.arxiv.org/api/query?...`）。
6. **全文状态（总览）**：§1–§3 的物理文献在中译本工程中均为**全文翻译**（部分附导读/译注，页数见各条与 `PAGE_RULES.md` §3）；英文全文多数可在各工程 `工程文件/work/` 的 `fulltext.txt` / `底本.pdf` 找到（哪个有、哪个缺，见 §6.2 与 §7.3）。数学侧 GLC I–V 有全文中译（页码偏移未核），Scholze 1252 全译，Ben-Zvi 2026 译本 PDF 缺但 `工程文件/full.txt` 是英文全文抽取，Elliott 2016 只有 Markdown 全译（PDF 缺）。

## 1. 核心物理原始文献（研究论文，GL 主线）

### KW06
- **书目**：Anton Kapustin, Edward Witten, *Electric-Magnetic Duality And The Geometric Langlands Program*, arXiv:hep-th/0604151v3（2006-04；v3 2007-01-16），231 页。
- **页数/页码**：已下载 arXiv v3 核实 **231 PDF 页**；PDF 2 页脚印「1」、PDF 231 页脚印「230」，故 **印刷页 = PDF 页 − 1，印刷 1–230**。arXiv comment 写「225 pp」为旧信息，不能当页数。
- **仓库工程/译本**：`08_source_code/SY02-37_电磁对偶与几何Langlands纲领（Kapustin–Witten）/`；中译注本 176 页（`成品/KW06_电磁对偶与几何Langlands纲领_中译注本_v1.0.pdf`，pdfinfo 176 页），另有思路导读 6 页、译注汇编 28 页、核心词典/罗塞塔词典附册。
- **文本/资料卡**：原英文 LaTeX 只保留 `源码/src_orig/glshortspare.defs`（完整 `glshort.tex` 未入库，BRIEF 称 11886 行）；中译源为 `源码/body.tex`（38 行，仅 `\input` 调度 36 片 `源码/zh/*.tex`，合计 8028 行）；资料卡 `datasets/kw06/`（67 卡=40 概念+27 推导，`index.jsonl` 67 行）。
- **内容要点**（据摘要、`工程文件/SECTION-MAP.md`、README）：
  1. 几何 Langlands 纲领可由四维 $\mathcal N=4$ 超杨–米尔斯理论在 Riemann 面 $C$ 上紧化、并对理论作 GL 扭化后自然描述。
  2. 扭化后得到一族四维拓扑场论；电磁对偶（S-对偶）交换群 $G\leftrightarrow{}^LG$，在二维约化中变成镜像对称（B-模型 ↔ A-模型）。
  3. 紧化到 $C$ 后，Hitchin 模空间是二维 sigma 模型的靶空间；Hitchin 纤维化 / 对偶 Hitchin 纤维化承载镜像对称。
  4. Wilson 线与 't Hooft 线算符在 Hitchin 模空间上定义膜/本征膜；'t Hooft 算符作用对应 Hecke 算子，Hecke 特征层与 D-模从物理中出现。
  5. 原文 12 节 71 小节；结构为 §1 引论、§2 N=4 SYM 与 S-对偶、§3 拓扑场论、§4 紧化与 Hitchin 模空间、§5 二维 TFT、§6 圈/线算子、§7 通量、§8 电本征膜、§9 't Hooft–Hecke、§10 Bogomolny 与 Hecke 修正、§11 A-膜与 D-模、§12 膜从规范理论。
- **用途**：全书主线与章节骨架的第一手来源；§1–§12 的页码可用 `SECTION-MAP` 直接定位。
- **可靠性/限制**：BRIEF 称 348 编号公式、146 条文献，README 称 362 条编号公式并全部保留——**两处数字冲突，未核**；`SECTION-MAP` 的节起始页可作查找，但 §12 末尾标 222 与 dataset 的「正文 2–221、参考文献 222–230」有 1 页出入，引用具体页需回 PDF 页脚。中译本由 AI 生成，未经同行审校。另：`SY02-57` README 把 KW06 误引为 `hep-th/0606241`，这是错误。

### GW08B
- **书目**：Davide Gaiotto, Edward Witten, *Supersymmetric Boundary Conditions in N=4 Super Yang-Mills Theory*, arXiv:0804.2902v2（2008-07-16），89 页；*J. Stat. Phys.* **135** (2009) 789。
- **页数/页码**：PDF 89 页；**PDF = 印刷页 + 1**；印刷 1–88（p1–2 为 arXiv 封面/目录，正文印刷页 3–88）。arXiv comment「88 pp」与印刷页数一致。
- **仓库工程/译本**：`08_source_code/SY02-54_超对称边界条件（Gaiotto–Witten）/`；译本 60 页（`源码/main.pdf`）；资料卡 `datasets/gw08/`（64 卡=51 概念+13 推导）；旧流水线 `datasets/ggl21/`（13 卡）。
- **文本入口**：`源码/chunks/ch-a2-01.tex … ch-a4-09.tex`（9 片，共 2015 行）；`工程文件/work/通读笔记.md`、`疑点清单.tsv`。
- **内容要点**：
  1. 系统研究保持一半超对称的 $\mathcal N=4$ 边界条件：Dirichlet 型可修改为标量场在边界有极点（Nahm pole），Neumann 型可耦合边界局域场，orientifold 型也可推广。
  2. 被修改的边界条件由三元组 $(\rho,H,B)$ 或更一般的 Nahm 数据刻画；边界处出现 Nahm 方程解模空间、Nahm 模空间与 Slodowy 切片。
  3. 讨论非洛伦兹不变但半 BPS 的 Neumann 变形，并给出自对偶三形式等结构。
  4. 为后续 S-对偶作用在边界条件上的研究（GW08SD）作准备；本文对电磁对偶只给初步评论。
  5. 184 个编号公式、12 幅膜构型图、19 条文献，分 §1–§4。
- **用途**：边界条件分类、Nahm 极点、Slodowy 切片、Nahm 模空间的物理来源；§2 的边界条件基本例子与 §3 的 Nahm 模空间是 GW08SD/G16 的前置。
- **可靠性/限制**：与 GW08SD 编号接近，别混（0804.2902 vs 0807.3720）；中译本页数 60 与底本 89 不是一一对应。

### W09N
- **书目**：Edward Witten, *Geometric Langlands And The Equations Of Nahm And Bogomolny*, arXiv:0905.4795v2（2009-11-06），37 页；据 2009 年 4 月 Edinburgh「Geometry and Physics: Atiyah 80」会议报告。
- **页数/页码**：**PDF = 印刷页，1–37**（p1 页码 1）。
- **仓库工程/译本**：`08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/`；译本 38 页（前置 10 + 正文 28）；`datasets/wit09/`（36 卡=27 概念+9 推导）；旧流水线 `datasets/ggl09/`（14 卡）。
- **文本入口**：`源码/chunks/ch-01.tex … ch-07.tex`（871 行）；`工程文件/work/底本.pdf`、`底本_full.txt`；`datasets/wit09/README.md`、`index.jsonl`。
- **内容要点**：
  1. 几何 Langlands 对偶把简单李群 $G^\vee$ 的表示与对偶群 $G$ 相关的某个模空间上同调联系起来；主 $\mathrm{SL}_2$ 子群 $G^\vee$ 意外出现。
  2. 用规范理论中的 Nahm 方程与 Bogomolny 方程解释主 $\mathrm{SL}_2$ 的来源；正则 Nahm 极点对应主 $\mathrm{SL}_2$。
  3. 构造三维一族新理论、研究其 $\theta$ 角下降与 $q^2$ 挠率归一化。
  4. 讨论普遍核与 Dirichlet 边界条件的对偶、Nahm 条件的唯一性；给出度数分次到 $t_3$、$H^*(\bar N(\rho))$ 与 $R^\vee$ 的对应。
  5. 原文 §1 引论、§2 规范理论（2.1–2.12）、§3 三维构造与致谢/参考文献；45 条按节编号公式、6 幅图、10 条原注。
- **用途**：解释「为何出现主 SL₂/oper」以及 Nahm 极点物理；与 W15 的磁本征膜、GW21 的 oper 讨论互补。
- **可靠性/限制**：v1 与 v2 在式 (3.14) 有符号差异（v1 作 +，v2 作 −）；参考文献 [2] 的 arXiv 号原稿误写 `arXiv:0802:0999`，资料卡注明照录不改。

### K08QGL
- **书目**：Anton Kapustin, *A Note on Quantum Geometric Langlands Duality, Gauge Theory, and Quantization of the Moduli Space of Flat Connections*, arXiv:0811.3264v1（2008-11-20），18 页。
- **页数/页码**：**PDF = 印刷页 + 1**；PDF 18 页，印刷页 0–17（封面为印刷页 0）。
- **仓库工程/译本**：`08_source_code/SY02-57_量子几何朗兰兹对偶（Kapustin）/`；译本 20 页；`datasets/kp08/`（30 卡=23 概念+7 推导）；旧 `datasets/ggl19/`（12 卡）。
- **文本入口**：`源码/chunks/ch-a1-01.tex … ch-a4-01.tex`（4 片，401 行）；`工程文件/work/完整/`（含底本全文）；`datasets/kp08/NOTES.md`。
- **内容要点**：
  1. Montonen–Olive 对偶给出 Hitchin 模空间上 A-膜范畴的等价（对 Langlands 对偶群的一对）。
  2. 将该陈述改写为平坦联络模空间「量子化后」B-膜范畴的陈述；量子参数为纯虚数，正比于规范理论普朗克常数之倒数。
  3. 得到「量子参数纯虚」版本的 Quantum Geometric Langlands duality。
  4. 讨论分歧情形；全文 §1–§6.3，公式 (1)–(8) 照原文编号，无编号定理，脚注 5 条原注 +13 条译注。
- **用途**：量子 Langlands 与六维路线之前的「量化」入口；衔接 W09N 与 GW21。
- **可靠性/限制**：工程 README 的「查重结论」把 KW06 的 arXiv 误写成 `hep-th/0606241`，照引会错；原文没有编号定理，勿造「定理 3.1」类引用。

### W15
- **书目**：Edward Witten, *More On Gauge Theory And Geometric Langlands*, arXiv:1506.04293v3（2015-06-13；v3 2017-07-28），79 页。
- **页数/页码**：已下载 arXiv v3 核实 **PDF 79 页**；PDF 1 封面、PDF 2 罗马页码 i、PDF 3 页印「–1–」（目录）、PDF 79 页印「–77–」。故 **印刷页 = PDF 页 − 2，印刷 1–77**。
- **仓库工程/译本**：`08_source_code/SY03-20_规范理论与几何朗兰兹续谈/`；校订译注版 77 页；`datasets/gtgl15/`（40 卡）。
- **文本入口**：`源码/part1_zh.tex`（§1–§2.6.3，p.1–16）、`part2_zh.tex`（§2.6.4–§3，p.16–34）、`part3_zh.tex`（§4–§5，p.34–59）、`part4_zh.tex`（§6–§7，p.59–79）；`工程文件/施工细则_本轮.md` 有原文切片锚格式 `[[PDF p.N | printed p.M]]`。
- **内容要点**：
  1. 目标是不依赖电磁对偶，直接解释为何某一类简单 A-膜是 't Hooft 算符作用下的磁本征膜。
  2. 回顾 Higgs 丛与 Hitchin 纤维化；只讨论非分歧情形，因此不引入面算符。
  3. 用 Hitchin 纤维与 't Hooft 算符做具体计算；§5 磁本征膜、§6 行列式线丛、§7 计算 Hecke 本征值。
  4. 记号沿用 KW06，只作少量修改；对偶群记 ${}^LG$（部分文献记 $G^\vee$）。
  5. 全篇 79 页 A4 预印本（未正式出版）；7 节。
- **用途**：KW06 的续篇；磁本征膜的直接论证与 't Hooft 本征值计算。
- **可靠性/限制**：**`datasets/gtgl15/README.md` 的页码规则写「印刷页 1–78（PDF 页 = 印刷页 + 1）」，与 arXiv v3 实际 PDF错误**（实际 PDF = 印刷 + 2，印刷 1–77）；`工程文件/施工细则` 所举「§2.1 p.2 脚注回原文 PDF p.3」也与实际（该脚注在 PDF 5，印刷页 3）不符。引用 W15 前必须按本文件的 v3 PDF 实测规则复核。

### G16
- **书目**：Davide Gaiotto, *S-duality of boundary conditions and the Geometric Langlands program*, arXiv:1609.09030v2（2016-11-08），57 页；Prepared for submission to JHEP。
- **页数/页码**：**PDF = 印刷页 + 3**；PDF 57 页，印刷 1–54（正文 1–52，参考文献 52–54）。
- **仓库工程/译本**：`08_source_code/SY02-61_S对偶边界条件与几何Langlands（Gaiotto）/`；译本 47 页；`datasets/gaiotto16/`（30 卡）。
- **文本入口**：`源码/chunks/ch01.tex … ch07.tex`（1614 行）；`工程文件/work/pages/p-01.txt, p000.txt, p001.txt …` 按印刷页命名；`datasets/gaiotto16/MAP.md`。
- **内容要点**：
  1. 四维极大超对称规范理论有保持一半超对称的局域边界条件；体理论的 S-对偶自然作用于这些半 BPS 边界条件。
  2. 说明这些边界条件如何在几何 Langlands 中起作用，特别地由 S-对偶的一对半 BPS 边界条件得到一对几何 Langlands 对偶对象。
  3. 具体例子包括 Neumann 型边界条件与物质界面、$U(1)$ 粒子–涡旋对偶、双基本界面与基本界面、$SU(2)^3$ tri-fundamental、正交辛例子与 D-模、局部系统模空间上的层、拉格朗日子流形与生成函数。
  4. §1–§10 + 附录 A–D；无图。
- **用途**：边界条件与几何 Langlands 的综述性论文；G21/GW21 的边界条件–顶点代数路线的直接前身。
- **可靠性/限制**：工程 README 明列 10 条「不要替作者补 arXiv 号/改年份」；工作页 p001 命名与 PDF 页序有 +3 偏移（dataset `gaiotto16` 的 `pdf_pages = pages + 3`），不要混用。

### GW21
- **书目**：Davide Gaiotto, Edward Witten, *Gauge Theory and the Analytic Form of the Geometric Langlands Program*, arXiv:2107.01732v4（2021-07-04；v4 2022-08-22），112 页；期刊版 *Annales Henri Poincaré* **25** (2024) 557–671。
- **页数/页码**：已下载 v4 核实 **PDF 112 页**；PDF 1 封面，PDF 2 页脚印「1」，PDF 112 页脚印「111」，故 **印刷页 = PDF 页 − 1，印刷 1–111**；arXiv comment「111 pp」与印刷页一致。
- **仓库工程/译本**：`08_source_code/SY02-23_规范场论与几何朗兰兹的解析形式/`；中译注本 96 页；无系统资料卡集（只列 `工程文件/work/原文/GLDraft_D.tex` 等）。
- **文本入口**：`源码/chunks/ch01.tex … ch17.tex`（2498 行，17 块）；`工程文件/work/原文/GLDraft_D.tex`（4493 行）+11 个图 PDF；`工程文件/work/` 通读/疑点记录。
- **内容要点**：
  1. 给几何 Langlands 的「解析形式」以规范理论解释：Hitchin Hamiltonians 与 Hecke operators 被看成作用在量子态 Hilbert 空间上的具体算符。
  2. 所需规范理论 ingredients（Wilson 与 't Hooft 线算符的电磁对偶）与通常 GL 表述相同，但被重新组织和使用。
  3. §1 引言、§2 基本设置、§3 Hecke/'t Hooft/Wilson 算符、§4 量子形变 WKB 条件、§5 实丛、§6 BAA 边界条件与角、§7 Hecke 算符与谱流模、§8 辛玻色子的波函数、§9 沿典范余迷向膜的局部算符、§10 B-模型 Hilbert 空间、§11 典范 oper 截面的例子。
  4. 强调量子化、WKB 与实丛/角变量；不是 KW06 的简单重述。
- **用途**：2021 analytic form 主线；衔接 G21 的顶点代数构造与 2024 数学证明的「解析」一侧。
- **可靠性/限制**：工程 README 原计划「预计 120–140 页」，成品 96 页，页数不是一一对应；原 v4 112 页，中文 96 页。期刊版 2024 与 arXiv v4 2022 的差异未逐条比对（本次只核页码/标题）。

### G21
- **书目**：Davide Gaiotto, *Vertex Algebra constructions for (analytic) Geometric Langlands in genus zero*, arXiv:2110.02255v2（2021-10-05；v2 2024-10-25），33 页；期刊 *JHEP* **12** (2024) 139。
- **页数/页码**：**PDF = 印刷页 + 1**；PDF 33 页，印刷 1–32（p1 无页码题名页，p2 页印「–1–」）。arXiv comment 仍写「30 pages」，是未随 v2 更新的旧信息；PDF 实测 33 页。
- **仓库工程/译本**：`08_source_code/SY02-63_亏格零解析几何Langlands的顶点代数构造（Gaiotto）/`；译本 27 页；`datasets/gaiotto21/`（30 卡）。
- **文本入口**：`源码/chunks/ch01.tex … ch06.tex`（851 行）；`工程文件/work/source.pdf`、`fulltext.txt`（73,221 B）、`work/pages/p001–p033.txt`；`datasets/gaiotto21/README.md`。
- **内容要点**：
  1. 用二维手征代数技术解 Analytic Geometric Langlands Program 中的某类微分/积分方程。
  2. 构造「Multiplication Kernels」$K_3(x,x',x'')$， intertwine 三组变量上 Gaudin Hamiltonians 与 $sl_2$ 的作用。
  3. 以辛玻色子、tri-fundamental 辛玻色子、非手征 BRST 约化等基本块构造亏格零顶点代数。
  4. 是 G16 边界条件–接合顶点代数路线在亏格零的显式实现与推广。
- **用途**：2021 顶点代数/解析形式的具体构造；GW21 之后的显式计算入口。
- **可靠性/限制**：v1（2021）30 页与 v2（2024）33 页不同；本审计以 v2 33 页为准。资料卡已注明 v2。

### K10
- **书目**：Anton Kapustin, *Topological Field Theory, Higher Categories, and Their Applications*, arXiv:1004.2307v2（2010-04-22），22 页；ICM 2010 (Hyderabad) Proceedings。
- **页数/页码**：**PDF = 印刷页，1–22**（无封面偏移；PDF 无可见页脚但按工程/资料卡口径）。
- **仓库工程/译本**：`08_source_code/SY02-91_拓扑场论高阶范畴及其应用（Kapustin）/`；译本 23 页；`datasets/kap10/`（34 卡=27 概念+7 推导）；旧 `datasets/ggl20/`（14 卡）。
- **文本入口**：`源码/chunks/ch-01.tex … ch-06.tex`（518 行）；`工程文件/work/底本.pdf`、`底本_full.txt`；`datasets/kap10/README.md`。
- **内容要点**：
  1. 高维 Extended TFT 自然用高阶范畴（weak $n$-categories）表述；物理意义与具体例子近年才被认识。
  2. 例：Rozansky–Witten 模型、与表示论相关的扩展 TFT；亏格/缺陷/边界条件的 $k$-范畴与 $\mathcal D_k$ 表述。
  3. 两个应用：单oidal 形变 derived category of coherent sheaves 的分类；几何 Langlands 对偶。
  4. §3.2 有唯一正式陈述——未编号的 Conjecture；无编号定理。
  5. Kozul 对偶/几何 Langlands 扭化族 $\mathcal F(G,t,C)$ 与 Montonen–Olive ⇒ GL 的关系。
- **用途**：拓扑场论、高阶范畴与 GL 的纲领性综述；§4 四维拓扑规范理论/GL 是 W15、KSV10 的概念背景。
- **可靠性/限制**：原文没有编号定理/引理；引用只能用 § + 页，不能造「定理 4.1」；「印刷页 = PDF 页」需按本审计口径。

### KS07
- **书目**：Anton Kapustin, Natalia Saulina, *The algebra of Wilson-'t Hooft operators*, arXiv:0710.2097v1（2007-10-10），56 页；*Nucl. Phys.* **B814** (2009) 327–365。
- **页数/页码**：**PDF = 印刷页 + 1**；PDF 56 页，印刷 1–55（p1 题名页，p2 页印 1，p56 页印 55）。arXiv comment「55 pages」与印刷页一致。
- **仓库工程/译本**：`08_source_code/SY02-113_Wilson-tHooft算符代数（Kapustin-Saulina）/`；译本 39 页。
- **文本入口**：`源码/chunks/ch01.tex … ch13.tex`（1219 行）；`工程文件/work/底本.pdf`、`fulltext.txt`、`通读笔记.md`。
- **内容要点**：
  1. 研究扭化 $\mathcal N=4$ SYM（规范群 $G$）中 Wilson–'t Hooft 算符的 OPE；Montonen–Olive 对偶给出强约束，$G=SU(2)$ 时完全决定 OPE。
  2. 从数学看，Montonen–Olive 预言仿射 Grassmannian 中 Schubert 胞腔上某些等变向量丛的 $L^2$ Dolbeault 上同调；本文验证部分预言。
  3. 对高维范畴与 TFT 中的缺陷（defects）作一般讨论；按工程记录：13 块、18 处译注、文献 [1]–[15]。
  4. 非 Witten 独著：作者 Kapustin–Saulina；工程被归入「Witten 文献」是仓库分类，不是作者事实。
- **用途**：Hecke 算子/仿射 Grassmannian/OPE 的技术来源；为 KW06 §9–§10 与 KSV10 的曲面算符铺垫。
- **可靠性/限制**：工程 README 自述作者并非 Witten；不要把此条写成 Witten 2007。公式/文献编号与底本一致；无图。

### KSV10
- **书目**：Anton Kapustin, Kevin Setter, Ketan Vyas, *Surface operators in four-dimensional topological gauge theory and Langlands duality*, arXiv:1002.0385v1（2010-02-02），61 页。
- **页数/页码**：已核原 PDF：PDF 1 题名页，PDF 2 页印「1」，PDF 61 页印「60」，故 **PDF = 印刷页 + 1，印刷 1–60**。arXiv comment「60 pages, 8 figures」。
- **仓库工程/译本**：`08_source_code/SY02-115_四维拓扑规范理论中的曲面算子与Langlands对偶/`；译本 55 页。
- **文本入口**：`源码/chunks/c01.tex … c08.tex`（1183 行）；`工程文件/work/底本.pdf`、`fulltext_pages.txt`、`orig/c01–c07.tex`；`资料卡/` 五件套。
- **内容要点**：
  1. 研究 GL-扭化 $\mathcal N=4$ 规范理论中的曲面/线算符，其性质依赖参数 $t$（决定 BRST 算符）。
  2. $t=i$ 时用 module categories 完整描述曲面算符的 2-范畴，并确定线算符的 monoidal 范畴（Wilson 线为特殊对象）。
  3. $t=1,0$ 只讨论阿贝尔情形；应用到局部几何 Langlands 及其量子版本的范围化。
  4. 附录讨论若干 3d/2d 拓扑规范理论，特别是 gauged B-model 中膜范畴与等变导出凝聚层范畴的关系。
- **用途**：$t=i$ 的曲面算子 2-范畴、与几何 Langlands 范畴化的接口。
- **可靠性/限制**：**工程 README 写「PDF 页码与印刷页码一致，第1页即标题页」，与实际不符**：实际 PDF = 印刷 + 1，PDF1 无印刷页码，PDF2 印刷 1。工程工作块 `chunks.json` 的 from/to 用的是 PDF 页还是印刷页需按此换算复核。

### W07
- **书目**：Edward Witten, *Gauge Theory And Wild Ramification*, arXiv:0710.0631v1（2007-10-02），63 页。
- **页数/页码**：**PDF = 印刷页，1–63**（p1 页印 1，p63 为作者地址页）。
- **仓库工程/译本**：`08_source_code/SY02-116_规范理论与野分歧/`；译本 58 页。
- **文本入口**：`源码/chunks/ch01.tex … ch19.tex`（19 块，1820 行）；`工程文件/work/底本.pdf`、`fulltext.txt`、`src_raw/wild.tex`。
- **内容要点**：
  1. 将几何 Langlands 的规范理论方法推广到野分歧；相对驯顺分歧需要不规则奇点微分算符、Stokes 现象、等单值变形。
  2. 物理上需要与高阶奇点相关的新型曲面算符。
  3. §2 Stokes 现象回顾；§3 带野分歧的曲面算符；§4 等单值性的超对称视角；§5 带野分歧的几何 Langlands；§6 放宽主假设；§7 Stokes 矩阵例子。
  4. 与 GW06R（驯顺分歧）配对；Nahm 极点/不规则奇点路线的直接文献。
- **用途**：§11 野分歧、Stokes 现象、曲面算符；与 G21/GW21 的 oper/不规则奇点讨论相连。
- **可靠性/限制**：与原 PDF 63 页一致；文献/公式编号按工程 chunk。译本 58 页。

### GW08SD
- **书目**：Davide Gaiotto, Edward Witten, *S-Duality of Boundary Conditions In N=4 Super Yang-Mills Theory*, arXiv:0807.3720v1（2008-07-23），172 页；*Adv. Theor. Math. Phys.* **13** (2009) n.3。
- **页数/页码**：已下载 v1 核实 **PDF 172 页**；PDF 1 题名/摘要页，PDF 2 页印「1」，PDF 172 页印「171」，故 **PDF = 印刷页 + 1，印刷 1–171**。arXiv comment「170 pp」与印刷差 1（可能未计目录/标题）。
- **仓库工程/译本**：`08_source_code/SY02-130_N4SYM中边界条件的S对偶/`；译本 121 页。
- **文本入口**：`源码/chunks/ch01.tex … ch14.tex`（2143 行）；`工程文件/work/fulltext.txt`、`pages/p001…`、`src.tex`、`src_chunks/`；`资料卡/`。
- **内容要点**：
  1. 通过细致分析 brane 构型并提取一般教训，发展分析 $\mathcal N=4$ SYM 超对称边界条件 S-对偶的方法。
  2. 发现边界条件的 S-对偶与三维规范理论的镜像对称密切相关；分析大量 quiver 规范理论的 IR 行为。
  3. 与 GW08B 的边界条件分类互补：GW08B 造数据，本文研究 S-对偶作用；$U(n)$、正交辛、定向折叠面、轨形、theta 角等例子。
  4. 75 幅图、53 条参考文献；172 PDF 页。
- **用途**：边界条件 S-对偶与几何 Langlands 所需的三维镜像/边界条件技术；G16 的前置。
- **可靠性/限制**：工程 README 的「正文 p5–p169」是 **PDF 页**（不是印刷页）；译注「arXiv:0807.3600」为笔误，正确 0807.3720。工程 `chunks.json` 的 from/to 用 PDF 页，引用必须 −1。

### GW08J
- **书目**：Davide Gaiotto, Edward Witten, *Janus Configurations, Chern-Simons Couplings, And The Theta-Angle In N=4 Super Yang-Mills Theory*, arXiv:0804.2907v1（2008-04-17），67 页；*JHEP* **06** (2010) 097。
- **页数/页码**：**PDF = 印刷页 + 1**；PDF 67 页，印刷 1–66（p1 题名/摘要页，p2 页印 1）。arXiv comment「66 pp」。
- **仓库工程/译本**：`08_source_code/SY02-133_Janus构型Chern-Simons耦合与theta角（Gaiotto-Witten）/`；译本 53 页。
- **文本入口**：`源码/chunks/ch01.tex … ch14.tex`；`工程文件/work/底本.pdf`、`fulltext.txt`、`pages/`；`资料卡/`。
- **内容要点**：
  1. 推广四维 $\mathcal N=4$ SYM 的半 BPS Janus 构型，使 $\theta$ 角与规范耦合随位置变化。
  2. 证明该推广的存在性与若干新型三维 $\mathcal N=4$ Chern–Simons 理论的存在性密切相关。
  3. 另一密切相关问题是存在四维 $\theta$ 角时的 D3–NS5 系统。
  4. 67 页（印刷 66 页）；作者用自己 LaTeX 源，公式/节次/图号照原文；未取得源（工程按底本重排）。
- **用途**：$\theta$ 角、Janus、Chern–Simons 耦合与边界条件；对 G16/GW08SD 的 theta 角讨论是背景。
- **可靠性/限制**：arXiv 页数/印刷页规则与工程一致；工程说「未取得作者 LaTeX 源」，因此公式排版为重新录入，引用公式前回原 PDF 核。

### GW06R
- **书目**：Sergei Gukov, Edward Witten, *Gauge Theory, Ramification, And The Geometric Langlands Program*, arXiv:hep-th/0612073v2（2006-12-08；v2 2007-10-08），160 页。
- **页数/页码**：**PDF = 印刷页 + 1**（工程 SPEC 明确：PDF 页码 = 印刷页 + 1）；PDF 160 页，印刷 1–159。arXiv comment「160 pp」。
- **仓库工程/译本**：`08_source_code/SY02-06_规范理论、分歧与几何朗兰兹纲领/`；译本 133 页（`源码/main.pdf`）；`datasets/gw06/`（75 卡=57 概念+18 勘误）。
- **文本入口**：`源码/main.tex` + `源码/sections/s00-front.tex …`（18 个 .tex）；`工程文件/README.md`、`SPEC.md`、`校对报告.md`；`datasets/gw06/MAP.md`、`section_index.json`。
- **内容要点**：
  1. 规范理论处理几何 Langlands 中的驯顺分歧：用支撑在二维曲面的 surface operators（类 Wilson/'t Hooft 的推广）。
  2. 描述相关曲面算符及其参数，分析 S-对偶对这些参数的作用。
  3. 紧化在 Riemann 面后，曲面算符的 S-对偶假设给出驯顺分歧的几何 Langlands 延拓。
  4. 构造涉及带分歧 Higgs 丛模空间上同调的仿射 Weyl 群作用，以及其上 A-/B-膜上的仿射辫群作用。
  5. 160 页、§1–§6 + 附录 A；工程译本 133 页。
- **用途**：驯顺分歧、曲面算符、仿射 Weyl/braid 群；与 W07 野分歧配对。
- **可靠性/限制**：`datasets/gw06` 的缩写「gw」是 **Gukov–Witten**，不是 Gaiotto–Witten（易与 `gw08` 混）；工程 README 无完整页数对照表，引用需按 PDF=印刷+1；译注新增 156 处。

### T11（工程目录误标为「2024 新增」）
- **书目（按实际底本）**：Meng-Chwan Tan, *Quasi-Topological Gauged Sigma Models, The Geometric Langlands Program, And Knots*, arXiv:1111.0691v3（2011-11-02；v3 2013-08-29），164 页；*Adv. Theor. Math. Phys.* **19** (2015) 277–450。
- **页数/页码**：PDF 164 页；**PDF = 印刷页，1–164**（p1 题名页、p2 目录页印 2、p3 正文页印 3；末页印 164）。
- **仓库工程/译本**：`08_source_code/SY02-129_准拓扑规范sigma模型几何Langlands与纽结/`；译本 114 页。
- **文本入口**：`源码/chunks/ch01.tex … ch18.tex`（2928 行，18 块）；`工程文件/work/src.tex`（原 LaTeX 源）、`fulltext.txt`（首页写 arXiv:1111.0691v3 29 Aug 2013）、`pages/`；`资料卡/` 五件套。
- **内容要点**：
  1. 构造并研究闭的二维准拓扑 (0,2) 规范 sigma 模型，靶空间为光滑 $G$-流形（$G$ 紧致连通）；当靶空间是简单 $G$ 的旗流形且规范群为 Cartan 子群时，微扰模型物理上描述「Twisted Chiral Differential Operators」。
  2. 经由广义 T-对偶，给几何 Langlands 对应一个自然物理诠释：Hecke 特征层与 Hecke 算子由旗流形模型无穷维手征代数的关联函数描述。
  3. 非微扰世界面 twisted instantons 可平凡化手征代数，导致超对称自发破缺，并对 Beilinson–Drinfeld D-模存在性给出精致条件；与 Hohn–Stolz 猜想、Witten genus 相关。
  4. 与 Chern–Simons 理论的联系联系到三维流形结不变量、Khovanov 同调、量子分歧 D-模与 Lagrangian 相交 Floer 同调；声称给 Seidel–Smith 与 Gaitsgory 猜想物理证明。
- **用途**：二维 (0,2) sigma 模型替代路线；纽结/CS/分歧 D-模接口；与 W21 的「Atiyah 暗线」及 T07 相呼应。
- **可靠性/限制**：**这是本仓库最严重的元数据错误**：`README.md`/`工程文件/BRIEF.md` 把底本写成 arXiv:2408.13879（2024，164 页，标题也改写成「A Quasi-Topological Gauged Sigma Model, Its Chiral Algebra And Knot Invariants」），但底本全文首页明写 `arXiv:1111.0691v3 [hep-th] 29 Aug 2013`，原题不同，且 2408.13879 实为 Hemjyoti Nath 的数学数论论文 *Arithmetic of 2-regular partitions with distinct odd parts*（8 页）。**不得作为 2024 年新物理文献引用**。工程译本仍可直接用，但书目必须写 1111.0691v3 / 2011(2013) / ATMP 19 (2015)。

### FG20（综述 + 新结果）
- **书目**：Edward Frenkel, Davide Gaiotto, *Quantum Langlands dualities of boundary conditions, D-modules, and conformal blocks*, arXiv:1805.00203v2（2018-05-01；v2 2020-04-02），87 页；*Commun. Number Theory Phys.* **14** (2020) 199–313。
- **页数/页码**：已下载 v2 核实 **PDF 87 页，PDF = 印刷页，1–87**（p1 页脚印 1）。
- **仓库工程/译本**：`08_source_code/SY02-67_边界条件、D-模与共形块的量子 Langlands 对偶（Frenkel–Gaiotto）/`；译本 86 页；无系统资料卡集。
- **文本入口**：`源码/chunks/ch01.tex … ch27.tex`（3693 行，27 块）；`工程文件/BRIEF.md`（11 节、75 个 equation、3 图、6 表、约 130 文献）；`工程文件/work/`（glossary、TRANSLATE_TASK）。
- **内容要点**：
  1. 综述并延展「顶点代数框架如何链接规范理论构造与几何 Langlands 的量子形变」。
  2. 相关顶点代数由四维规范理论中两个边界条件的接合（junction）给出，可从基本顶点代数经标准程序构造。
  3. 这些顶点代数模的共形块给出 Riemann 面上 $G$-丛模叠的扭 D-模，用于 Langlands 纲领/量子 GL 的核。
  4. 对每个单群 $G$ 构造一族顶点代数，期望给出各种量子 GL 对偶的 D-模核；讨论全对偶群胚、spin/gerbe 结构、$U(1)$ 与 $SU(2)$ 的详细分析。
  5. 含 5 个猜想（如 1.1、1.2、4.1、4.2、10.1），无严格证明，论证为构造+物理+猜想。
- **用途**：量子 Langlands、边界条件接合顶点代数、共形块 $\to$ 扭 D-模；G16/GW21/G21 路线的综述与延伸。
- **可靠性/限制**：综述+新结果，不能把其中物理期待当定理；5 个猜想编号按 BRIEF，引用时核对原文。译本 86 页，页锚/对应表未在仓库文档中明确，引用只用原文印刷页。

## 2. 综述与讲义

### W08
- **书目**：Edward Witten, *Mirror Symmetry, Hitchin's Equations, And Langlands Duality*, arXiv:0802.0999v1（2008-02-07），15 页；后收入 *The Many Faces of the Langlands Program* (Oxford, 2009) 相关卷（DOI 10.1093/acprof:oso/9780199534920.003.0007）。
- **页数/页码**：已下载 v1 核实 **PDF 15 页，PDF = 印刷页，1–15**（p1 页脚印 1）。
- **仓库工程/译本**：**两个平行译本**：
  - `08_source_code/SY05-25_镜像对称、Hitchin 方程与朗兰兹对偶/`；译本 41 页（前置罗马 ii–iv，正文 1–37），46 条译注；源码 6 节 `源码/sections/sec1.tex…sec6.tex`（15–49 行/节）。
  - `08_source_code/SY02-108_镜对称希钦方程与Langlands对偶（Witten）/`；译本 16 页；源码 `源码/chunks/c01–c03.tex`，原英文源 `source/HitchinFinal.tex`（995 行）、分块 `源码/源文/c01–c03.tex`；BRIEF 明确 15 页、24 条参考文献、6 节。
- **内容要点**：
  1. 几何 Langlands 对偶可由对定向二维流形 $C$ 的纯拓扑镜像对称陈述来理解；但不选复结构、不用 Hitchin 方程就极难理解。
  2. 概述「非分歧」（$C$ 无边紧定向）与「分歧」（允许穿孔）两种情形的基本陈述。
  3. 给出若干线索说明为何更精确的描述需要从四维规范场论出发。
  4. 结构：§1 A-模型与 B-模型、§2 镜像对称与 Hitchin 方程、§3 Hitchin 纤维化、§4 分歧、§5 野分歧、§6 四维规范场论与栈。
- **用途**：KW06 的「短版地图」；术语和物理图像的校准；§1–§3 可用于快速给读者直觉。
- **可靠性/限制**：两个译本并存，页码/页数都不同；SY05-25 译本无逐页页锚（正文阿拉伯页码另排），SY02-108 也无页锚，引用用原文印刷页。SY02-108 的 `source/HitchinFinal.tex` 是原英文 LaTeX 源，可作行号入口（995 行）。

### F09
- **书目**：Edward Frenkel, *Gauge Theory and Langlands Duality*, Séminaire Bourbaki, 61e année, 2008–2009, no **1010**, Juin 2009；arXiv:0906.2747v1（2009-06-15），32 页。
- **页数/页码**：**PDF = 印刷页；正文 1–29，参考文献 30–32**（32 页）。
- **仓库工程/译本**：`08_source_code/SY02-51_规范理论与朗兰兹对偶/`；译本 28 页；`datasets/frenkel09/` 只有 2 卡（1 概念+1 推导，status=dev），不是系统卡集。
- **文本入口**：`源码/chunks/ch01.tex … ch08.tex`（717 行）；`工程文件/BRIEF.md` 有 6 节结构、19 条编号公式清单。
- **内容要点**：
  1. Langlands 纲领 1960 年代末启动，目标联系 Galois 表示与自守形式；几何版本发展为代数曲线上平坦丛模空间的层范畴之间的神秘对偶。
  2. Kapustin–Witten 三年前把几何 Langlands 与四维超对称规范理论的 S-对偶联系起来；后续工作带来新洞见，特别涉及 Higgs 丛 Hitchin 模空间的同调镜像对称。
  3. §1 Langlands 纲领、§2 几何 Langlands 对应、§3 范畴化、§4 进入物理、§5 Hitchin 模空间镜像对称（5.1–5.4）、§6 更一般膜（几何内窥、一般边界条件 S-对偶）。
  4. 数学家的反向综述；对物理侧明确标注为期望而非定理。
- **用途**：数学侧的导览与术语校准；与 KW06/W08 对读；§5 的 Hitchin 镜像对称是数学表述的标准入口。
- **可靠性/限制**：Bourbaki 综述，不是研究论文；`datasets/frenkel09` 的 2 张卡不能支撑系统阅读，需回原文。译本 28 页，无独立页锚说明（按工程体例，公式编号照原文）。

### W09-6D
- **书目**：Edward Witten, *Geometric Langlands From Six Dimensions*, arXiv:0905.2720v1（2009-05-17），30 页；据 2008 年 6 月 Montreal Raoul Bott celebration 报告。
- **页数/页码**：**PDF = 印刷页，1–30**（p1 页印 1）。
- **仓库工程/译本**：`08_source_code/SY02-62_从六维看几何Langlands（Witten）/`；译本 29 页；`datasets/witten09/`（30 卡）；旧 `datasets/ggl08/`（14 卡）。
- **文本入口**：`源码/chunks/ch01.tex … ch06.tex`（613 行）；`工程文件/work/source.pdf`、`fulltext.txt`（约 10 万字符）；`datasets/witten09/README.md`。
- **内容要点**：
  1. 几何 Langlands 通常表述为 Riemann 面上的陈述，但可自然理解为四维规范理论电磁对偶的推论。
  2. 该对偶又可理解为六维存在某种奇异超共形场论（(2,0) 理论）的推论。
  3. 同一六维理论也给出理解某些复曲面（complex surfaces）几何 Langlands 类比的最新数学结果的框架。
  4. 结构：§1 引论、§2 各种维数的缺陷、§3 六维中的自对偶 gerbe 理论、§4 非阿贝尔情形、§5 曲面上的几何 Langlands 对偶。
- **用途**：六维 $(2,0)$ 起源；供 §9 六维路线与「why four dimensions」；与 G16 的边界条件路线互补。
- **可靠性/限制**：会议报告，非系统论文；`datasets/witten09` 30 卡为系统卡集；注意 `SY02-54` README 误把它写成 Witten 2016。

### W21
- **书目**：Edward Witten, *Duality, the Langlands Correspondence, and the Influence of Michael Atiyah*, Lecture at the Isaac Newton Institute for Mathematical Sciences, Cambridge, **2021-09-23**，**54 张 beamer 幻灯片**；无 arXiv 号；本库无底本 PDF（有 sha256）。
- **页数/页码**：以幻灯片页号为基准（〔W21 slide N〕）；本库有 54 行「幻灯片 → 章 → 英文首句」对应表 `工程文件/底本对应表.tsv`。
- **仓库工程/译本**：`papers/WIT-2021-ATIYAH-LANG/`；幻灯片版译本 90 页（`deliverables/slides/...v1.0.pdf`，pdfinfo 90），讲稿版 39 页（`deliverables/lecture/...v1.0.pdf`，39 页）；源码 `源码-slides/main.tex` + `parts/p5–p7.tex`，讲稿 `源码/chapters/00…23`（10_ch1…18_ch9 共 900 行正文）。
- **内容要点**：
  1. 从 1977 年 Atiyah 的口头提醒出发，串联「电磁对偶」与「几何 Langlands 对应」两条各自发展四十余年的线索。
  2. 54 张幻灯片按叙事顺序译成九章；含 Atiyah、Witten–Olive、Osborn、Sen、Seiberg–Witten 等文献页摘录与人物小传。
  3. 附录 D 有「从本演讲到 Kapustin–Witten」技术路线图；本库 `工程文件/底本说明.md` 记录底本 sha256、页码对应与校核重点。
  4. 适合作为综述开篇的历史动机与「为什么是 Atiyah」的叙事来源，不是定理来源。
- **用途**：引言/年表/人物与历史线索；〔W21 slide N〕引用。
- **可靠性/限制**：演讲非论文；幻灯片页码与中文讲稿页码不同；本库译本页标「原 p.N」指幻灯片页，不是论文印刷页。底本 PDF 版权原因不入库，需按 sha256 自行取得核对。

（本仓库未发现其他独立的 GL 物理综述工程；见 §7。）

## 3. 相关但边缘（技术背景 / 同期但非 GL 主线）

### GW08Q
- **书目**：Sergei Gukov, Edward Witten, *Branes and Quantization*, arXiv:0809.0305v2（2008-09-01；v2 2008-10-27），72 页；*Adv. Theor. Math. Phys.* **13** (2009) n.5。
- **页数/页码**：**PDF = 印刷页 + 1**；PDF 72 页，印刷 1–71（p1 题名页，p2 页印 1，PDF72 页印 71）。arXiv comment「70 pp, v2 references added」。
- **仓库工程/译本**：`08_source_code/SY02-121_膜与量子化（Gukov-Witten）/`；译本 52 页。
- **文本入口**：`源码/chunks/ch01.tex … ch22.tex`（22 块；1170 行）；`工程文件/work/底本.pdf`、`fulltext.txt`；`资料卡/`。
- **内容要点**：
  1. 辛流形 $(M,\omega)$ 的量子化可表述为复化流形 A-模型中的 A-膜/开弦问题。
  2. 量子化 Hilbert 空间是 $(B_{cc},B')$ 弦空间：$B_{cc}$ 是填空维余迷向 A-膜，$B'$ 是支撑在 $M$ 上的 Lagrange A-膜；$\omega$ 编码在 $B_{cc}$ 的选择中。
  3. 例：$SL(2,\mathbb R)$ 的表示；Chern–Simons 规范理论的量子化。
  4. 与 GW21 的「Hilbert 空间 + Hitchin Hamiltonians + Hecke operators」解析形式直接相关；是本征膜/量子化语言的技术背景。
- **用途**：§7 本征膜与 §10 analytic form 的量子化背景；Gukov–Witten 的 BAA 膜构造来源。
- **可靠性/限制**：不是几何 Langlands 主文；72 页 PDF 含题名页，印刷 1–71。译本 52 页。

### GW08R
- **书目**：Sergei Gukov, Edward Witten, *Rigid Surface Operators*, arXiv:0804.1561v1（2008-04-09），90 页。
- **页数/页码**：**PDF = 印刷页 + 1**；PDF 90 页，印刷 1–89（p1 题名页，p2 页印 1，p90 页印 89）。arXiv comment「90 pp」。
- **仓库工程/译本**：`08_source_code/SY02-122_刚性曲面算子（Gukov-Witten）/`；译本 66 页。
- **文本入口**：`源码/chunks/ch01.tex … ch27.tex`（27 块；2483 行）；`工程文件/work/底本.pdf`、`fulltext.txt`；`资料卡/`（五件套）。
- **内容要点**：
  1. 规范理论中的曲面算子类似 Wilson/'t Hooft 线算子，但支撑在二维曲面；前作构造了一类半 BPS 曲面算子并确定其 S-对偶变换。
  2. 本文考虑「刚性」半 BPS 曲面算子（不依赖任何连续参数），给出简单构造并尝试确定对偶变换；只是部分成功，提示构造不完全。
  3. 用四把尺子（复维数、极多项式、Kazhdan–Lusztig 类、探测中心还是拓扑）逐群配对，$B_3/C_3$ 吻合、$B_4/C_4$ 配不上；最后在带边界的 Hitchin 模空间上量子化得到中心特征猜想。
  4. 部分匹配提示与量子化有关；讨论细化与弦论构造。
- **用途**：曲面算符谱/对偶的细致物理，§11 分歧与刚性算符；与 KSV10、GW06R、W07 组成曲面算子系列。
- **可靠性/限制**：工程 README 已指出原稿 `\lref` 库 232 条而底本只印被引 [1]–[28]，成品文献编号顺序与底本不完全对应，引用文献时按作者/题目核对；90 页 PDF 与 66 页译本的页数差较大。

### T07
- **书目**：Meng-Chwan Tan, *Gauging Spacetime Symmetries on the Worldsheet and the Geometric Langlands Program*, arXiv:0710.5796v5（2007-10-31；v5 2008-03-12），100 页；*JHEP* **0803** (2008) 033。
- **页数/页码**：**PDF = 印刷页，1–100**（p1 题名页，p2 页印 2；p100 页印 100）。
- **仓库工程/译本**：`08_source_code/SY02-126_世界面上的时空对称性规范化与几何Langlands/`；译本 69 页。
- **文本入口**：`源码/chunks/ch01.tex…ch09.tex`（1590 行）；`工程文件/work/底本.pdf`、`fulltext.txt`、`src_raw`/逐页文本。
- **内容要点**：
  1. 研究复旗流形 $G/B$ 上的二维扭化 (0,2) sigma 模型及其与几何 Langlands 的关系。
  2. 发现 $G/B$ 上的玻色弦与其在 $G$ 上 B-规范化的版本之间、在手征代数层面的等价，将蕴含经典 W-代数的同构与一个能级关系；这 underlie $G=SL(N,\mathbb C)$ 的几何 Langlands 对应。
  3. 提供 Kapustin–Witten 四维电磁对偶之外的另一物理诠释；Hecke 算子与 Hecke 特征层由准拓扑 sigma 模型手征代数的局域算符关联函数解释。
  4. 后续论文将研究带 flux 的「量子」版本；本文 80 页+附录。
- **用途**：二维 sigma 模型替代路线；W-代数/共形块/Hecke 的物理；与 T11 前后相继。
- **可靠性/限制**：与 T11 同作者但不同论文，不要混（0710.5796 vs 1111.0691）；工程把 § 编号/公式编号照原文（(2.1)–(2.123) 等），引用需核节号。

### M24（2024 年物理侧新论文，背景）
- **书目**：G. W. Moore, V. Saxena, R. K. Singh, *Topological Twisting of 4d $\mathcal N=2$ Supersymmetric Field Theories*, arXiv:2411.14396v1（2024-11-21），97 页。
- **页数/页码**：工程 README 称 97 页；**印刷页偏移未核（`?`）**。
- **仓库工程/译本**：`08_source_code/SY02-153_四维N=2超对称场论的拓扑扭曲（Moore-Saxena-Singh）/`；译本 92 页（pdfinfo）。
- **文本入口**：`源码/main.tex` + `chunks/ch01–ch16.tex`；`工程文件/work/底本`、`fulltext`、`pages`；`资料卡/`。
- **内容要点**：
  1. 讨论四维 $\mathcal N=2$ 超对称场论在一般四维流形上的拓扑扭曲；追问「是否仍是拓扑理论」。
  2. 与 N=4 的 GL 扭化不同；是 2024 年物理侧与拓扑场论相关的新论文，但不直接讨论几何 Langlands。
- **用途**：如需比较「N=4 GL 扭化 vs N=2 拓扑扭曲」可引；**不作为 GL 主线核心源**。
- **可靠性/限制**：2024 年新文献，未经时间检验；本项目未作全文内容审计，只记录能核实的书目/页数。

### E24（2024 年物理侧新讲义，背景）
- **书目**：Pavel Etingof, *Mathematical Ideas and Notions of Quantum Field Theory*, arXiv:2409.03117v1（2024-09-04），206 页；MIT 数学系研究生课程讲义（2002/2023 讲授）。
- **页数/页码**：工程称 206 页；**印刷页偏移未核（`?`）**。
- **仓库工程/译本**：`08_source_code/SY03-06_量子场论的数学思想与概念/`；工程 README 称成品 175 页（`main.pdf`），但仓库内未检到 PDF；源码 sections 17 个 .tex。
- **用途**：广义 QFT 数学概念的 2024 讲义，非 GL 专题；只作为背景/教学参考。
- **可靠性/限制**：工程 README 本身说明「原始需求曾提及 Witten，核对后实际作者是 Etingof」——再次说明不能凭文件名/任务说法猜作者。成品 PDF 未见，需向 lead 报缺。

## 4. 数学侧对照（只列与物理叙述直接相关者）

### GLC I
- **书目**：Dennis Gaitsgory, Sam Raskin, *Proof of the geometric Langlands conjecture I: construction of the functor*, arXiv:2405.03599v3（2024-05-06；v3 2025-09-30），43 页。
- **页数/页码**：原 43 页；**印刷页偏移未核（`?`）**，原 PDF 不入库；工程按 PDF 页切块。
- **仓库工程/译本**：`08_source_code/SY02-35_几何Langlands猜想I_函子的构造/`；译本 62 页；`datasets/glc1/`（20 卡）。
- **内容要点**（据工程 README）：无条件造出 Langlands 函子的一侧并给唯一性刻画；证明猜想四版本（de Rham/Betti、restricted/non-restricted、tempered/non-tempered）互相等价；假设 GLC 成立时给 Hecke 特征层结构定理。**不证明 GLC 本身**。
- **用途**：2024 证明的起点；引用只用节/定理编号（页码待核）。

### GLC II
- **书目**：D. Arinkin, D. Beraldo, J. Campbell, L. Chen, J. Faergeman, D. Gaitsgory, K. Lin, S. Raskin, N. Rozenblyum, *Proof of the geometric Langlands conjecture II: Kac-Moody localization and the FLE*, arXiv:2405.03648v3，448 页。
- **仓库工程/译本**：`08_source_code/SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE/`；译本 519 页；`datasets/glc2/`（17 卡）。
- **内容要点**：证明临界级 Fundamental Local Equivalence (FLE)；研究 Kac–Moody 局部化与 GLC I 的全局 Langlands 函子的相互作用；附录发展无限型 ind-coherent sheaves 与 factorizable categories 形式。作者名单以 arXiv API 为准（工程 README 列 9 人，与 API 一致）。
- **可靠性/限制**：448 页巨文，未逐段审计；页规则 `?`。不要求综述写手通读，只查 GLC 证明地位。

### GLC III
- **书目**：Justin Campbell, Lin Chen, Joakim Faergeman, Dennis Gaitsgory, Kevin Lin, Sam Raskin, Nick Rozenblyum, *Proof of the geometric Langlands conjecture III: compatibility with parabolic induction*, arXiv:2409.07051，330 页。
- **仓库工程/译本**：`08_source_code/SY02-77_几何Langlands猜想III_抛物诱导相容性/`；译本 375 页；`datasets/glc3/`（104 卡）。
- **内容要点**：证明 Langlands 函子与 Eisenstein 级数常数项相容；推出在 Eisenstein-generated subcategories 上 Langlands 函子给出等价。工程 README 作者少列 3 人，以 arXiv 7 人为准。
- **可靠性/限制**：页规则 `?`；项目 README 的作者列表有误（少 Faergeman/Lin/Rozenblyum）。

### GLC IV
- **书目**：D. Arinkin, D. Beraldo, L. Chen, J. Faergeman, D. Gaitsgory, K. Lin, S. Raskin, N. Rozenblyum, *Proof of the geometric Langlands conjecture IV: ambidexterity*, arXiv:2409.08670，64 页。
- **仓库工程/译本**：`08_source_code/SY02-78_几何Langlands猜想IV_伴随性/`；译本 79 页；`datasets/glc4/`（12 卡）。
- **内容要点**（据项目/卡片）：推出 $G=GL_n$ 的 GLC；证明 GLC I 的 Langlands 函子在 cuspidal 范畴上 ambidextrous；把 GLC 归约到不可约局部系统叠上经典带联络向量丛；证明 GLC 等价于一般 oper 结构空间的 contractibility；用 [BKS] 推出经典群 GLC。
- **可靠性/限制**：页规则 `?`。

### GLC V
- **书目**：Dennis Gaitsgory, Sam Raskin, *Proof of the geometric Langlands conjecture V: the multiplicity one theorem*, arXiv:2409.09856v3（2024-09-15；v3 2026-01-16），62 页。
- **仓库工程/译本**：`08_source_code/SY02-79_几何Langlands猜想V_重数一定理/`；译本 76 页；`datasets/glc5/`（19 卡）。
- **内容要点**：五部曲终篇；证明 GLC：对不可约局部系统存在唯一（up to tensoring by vector space）的 Hecke 特征层；通过分析局部系统叠的几何完成证明；给出重数一定理、非纯内形式 GLC 与算术变体。
- **可靠性/限制**：页规则 `?`。

### SCHOLZE1252
- **书目**：Peter Scholze, *Geometric Langlands [after Gaitsgory, Raskin, …]*, Séminaire Bourbaki, 78e année 2025–2026, n° **1252**, Mars 2026，56 页。
- **页数/页码**：**PDF = 印刷页，1–56**（页眉 `1252–NN`）；工程 README 明确。
- **仓库工程/译本**：`08_source_code/SY02-45_Scholze布尔巴基1252几何Langlands的证明/`；译本 45 页。
- **内容要点**：Scholze 本人撰写的 GLC 五篇证明权威路线图；第 5–12 节依次讲谱作用、Beilinson 谱投影子、Frobenius 迹、Whittaker 系数、Eisenstein 级数、Kac–Moody 局部化、尖点形式、合拢；给出五篇证明的依赖图。
- **可靠性/限制**：Bourbaki 报告（2026），无 arXiv 号（本次未查到）；引用节/条目。它是 2026 年数学侧重要新文献。

### BENZVI26
- **书目**：David Ben-Zvi, *What is the Geometric Langlands Correspondence about?*, arXiv:2605.23167v1（2026-05-22），34 页；AMS Current Events Bulletin；插图 Elliot Kienzle。
- **页数/页码**：34 页（含参考文献），正文约 30 页；**印刷页 = PDF 页**（译本引原文 pp.2–3）。
- **仓库工程/译本**：`08_source_code/SY02-10_几何朗兰兹对偶是什么？/`；译本 README 称 49 页但**成品 PDF 未入库**；`datasets/benzvi_glc/`（42 卡）；`工程文件/full.txt`（2189 行 PDF 抽取全文）。
- **内容要点**：GLC 是一类自守层的代数谱定理：可分解为单色对象，对角化自然对称性（Hecke 算子）的作用，并描述对应的「颜色/频率」（Langlands 参数）；综述非阿贝尔对称研究的蓝图。
- **用途**：2026 年数学侧最佳入门综述；§1–§5 的概念地图。
- **可靠性/限制**：数学侧、非物理；作者自述「intuition over precision」；成品 PDF 缺，需报 lead。

### ELLIOTT16
- **书目**：Chris Elliott, *Gauge Theoretic Aspects of the Geometric Langlands Correspondence*, PhD thesis, Northwestern University, 2016-06，228 页（正文 1–203，参考文献 204–214，附录 A/B 215–228）；导师 David Nadler、Kevin Costello。
- **页数/页码**：**PDF = 印刷页（页脚号 = PDF 页序，偏移 0）**。
- **仓库工程/译本**：`08_source_code/SY02-11_Elliott2016几何朗兰兹对应的规范场论面向/`；README 称译本 113 页（PDF）但仓库内仅见 Markdown（`成品/Elliott2016_..._中文译注本.md` + `源码/01_前置.md` 等），**成品 PDF 未见**。
- **内容要点**：从规范理论（4d 拓扑扭曲、边界条件、因子化代数等）角度系统讲几何 Langlands 对应；4d/2d 对应、Wilson/'t Hooft、Hecke 等的物理数学；与本综述的「规范场论面向」最接近的数学博士论文。
- **可靠性/限制**：博士论文，无 arXiv 号（本次未查到）；工程 v1 曾撤下重译，v2 为 2026-11-15；PDF 缺。

### BENZVI21（辅助，不等于 Ben-Zvi 2026）
- **书目**：David Ben-Zvi (lectures), Arun Debray (notes), *M390C Notes: Geometric Langlands*, UT Austin 2021 spring（2021-01-19 至 2021-06-03），31 讲，89 页。
- **页数/页码**：**PDF = 印刷页，偏移 0**（正文 p.2–89）。
- **仓库工程/译本**：`08_source_code/SY02-48_Ben-Zvi几何Langlands课程讲义/`；译本 107 页。
- **用途**：数学侧系统课程；与 Ben-Zvi 2026 综述不同（2021 讲义 vs 2026 综述），不要混。
- **可靠性/限制**：第 10 讲底本只有日期、无正文；无 arXiv 号。

## 5. 外部验证源

- **arXiv API（本次核对入口）**：`https://export.arxiv.org/api/query?id_list=...`（2026-12-15 访问）。可核标题、作者、v 号、comment 页数、journal ref。
- **核心 arXiv abs 页**（人工可点）：
  - KW06 <https://arxiv.org/abs/hep-th/0604151>
  - W08 <https://arxiv.org/abs/0802.0999>
  - F09 <https://arxiv.org/abs/0906.2747>
  - W09N <https://arxiv.org/abs/0905.4795>
  - W09-6D <https://arxiv.org/abs/0905.2720>
  - K08QGL <https://arxiv.org/abs/0811.3264>
  - GW08B <https://arxiv.org/abs/0804.2902>
  - W15 <https://arxiv.org/abs/1506.04293>
  - G16 <https://arxiv.org/abs/1609.09030>
  - GW21 <https://arxiv.org/abs/2107.01732>
  - G21 <https://arxiv.org/abs/2110.02255>
  - K10 <https://arxiv.org/abs/1004.2307>
  - KS07 <https://arxiv.org/abs/0710.2097>
  - KSV10 <https://arxiv.org/abs/1002.0385>
  - W07 <https://arxiv.org/abs/0710.0631>
  - GW08SD <https://arxiv.org/abs/0807.3720>
  - GW08J <https://arxiv.org/abs/0804.2907>
  - GW06R <https://arxiv.org/abs/hep-th/0612073>
  - FG20 <https://arxiv.org/abs/1805.00203>
  - T11 <https://arxiv.org/abs/1111.0691>
  - GW08Q <https://arxiv.org/abs/0809.0305>
  - GW08R <https://arxiv.org/abs/0804.1561>
  - T07 <https://arxiv.org/abs/0710.5796>
  - GLC I <https://arxiv.org/abs/2405.03599>；II <https://arxiv.org/abs/2405.03648>；III <https://arxiv.org/abs/2409.07051>；IV <https://arxiv.org/abs/2409.08670>；V <https://arxiv.org/abs/2409.09856>
  - Ben-Zvi 2026 <https://arxiv.org/abs/2605.23167>
- **期刊/DOI 核对（可作书目补充）**：
  - GW08B: J. Stat. Phys. 135 (2009) 789, DOI 10.1007/s10955-009-9687-3。
  - GW08SD: Adv. Theor. Math. Phys. 13 (2009) n.3, DOI 10.4310/ATMP.2009.v13.n3.a5。
  - GW08Q: ATMP 13 (2009) n.5, DOI 10.4310/ATMP.2009.v13.n5.a5。
  - KS07: Nucl. Phys. B814 (2009) 327–365, DOI 10.1016/j.nuclphysb.2009.02.004。
  - GW08J: JHEP 1006:097 (2010), DOI 10.1007/JHEP06(2010)097。
  - FG20: CNTP 14 (2020) 199–313。
  - GW21: Ann. Henri Poincaré 25 (2024) 557–671。
  - G21: JHEP 12 (2024) 139。
  - T11: ATMP 19 (2015) 277–450。
  - T07: JHEP 0803:033 (2008), DOI 10.1088/1126-6708/2008/03/033。
- **本次未用**：INSPIRE 页面、出版社正文（避免版权与盗版 PDF）。

## 6. 仓库中可直接读的文本入口（给后续写手，不要读整本 200 页）

### 6.1 中文译本源码入口（按章/分块）

| 文献 | 主入口 | 结构/行数 |
|---|---|---|
| KW06 | `08_source_code/SY02-37_.../源码/body.tex`（38 行） | 调度 36 片 `源码/zh/01-s01.tex … 36-s12.tex`，合计 8028 行；节↔片映射见 `工程文件/SECTION-MAP.md`；§1 178 行、§2 605 行、§3 778 行、§4 603 行、§5 783 行、§6 639 行、§7 392 行、§8 179 行、§9 624 行、§10 1173 行、§11 1288 行、§12 786 行 |
| W08 | SY05-25 `源码/sections/sec1.tex…sec6.tex`（15–49 行/节，631 行含附录） | 另有 SY02-108 `源码/chunks/c01–c03.tex`（117/74/78 行）+ `source/HitchinFinal.tex`（原英文 995 行） |
| F09 | `SY02-51/源码/chunks/ch01–ch08.tex`（717 行） | 8 块，对应 §1–§6 |
| W09N | `SY02-93/源码/chunks/ch-01–ch-07.tex`（871 行） | 7 块；另有 `工程文件/work/底本_full.txt` |
| W09-6D | `SY02-62/源码/chunks/ch01–ch06.tex`（613 行） | 6 块，按 5 页/块 |
| K08QGL | `SY02-57/源码/chunks/ch-a1-01…ch-a4-01.tex`（401 行） | 4 块 |
| GW08B | `SY02-54/源码/chunks/ch-a2-01…ch-a4-09.tex`（2015 行） | 9 块 |
| W15 | `SY03-20/源码/part1_zh.tex … part4_zh.tex` | 338/445/754/339 行 = §1–§7；原文切片锚 `工程文件/校对记录` |
| G16 | `SY02-61/源码/chunks/ch01–ch07.tex`（1614 行）+ `工程文件/work/fulltext.txt` | 页文件 `work/pages/p-01,p000,p001…` 按印刷页命名 |
| GW21 | `SY02-23/源码/chunks/ch01–ch17.tex`（2498 行） | 17 块；原 LaTeX `工程文件/work/原文/GLDraft_D.tex` |
| G21 | `SY02-63/源码/chunks/ch01–ch06.tex`（851 行） | 6 块；原 `工程文件/work/source.pdf`、`fulltext.txt` |
| K10 | `SY02-91/源码/chunks/ch-01–ch-06.tex`（518 行） | 6 块；`work/底本_full.txt` |
| KS07 | `SY02-113/源码/chunks/ch01–ch13.tex`（1219 行） | 13 块 |
| KSV10 | `SY02-115/源码/chunks/c01–c08.tex`（1183 行） | 8 块；`work/fulltext_pages.txt` |
| W07 | `SY02-116/源码/chunks/ch01–ch19.tex`（1820 行） | 19 块 |
| GW08SD | `SY02-130/源码/chunks/ch01–ch14.tex`（2143 行） | 14 块（PDF 页） |
| GW08J | `SY02-133/源码/chunks/ch01–ch14.tex` | 14 块 |
| GW06R | `SY02-06/源码/sections/s00-front…`（18 个 .tex） | `工程文件/REVIEW-NOTES.md` 对应译注编号 |
| FG20 | `SY02-67/源码/chunks/ch01–ch27.tex`（3693 行） | 27 块 |
| T11 | `SY02-129/源码/chunks/ch01–ch18.tex`（2928 行） | 18 块；`work/src.tex` 原 LaTeX |
| GW08Q | `SY02-121/源码/chunks/ch01…`（1170 行） | 22 块 |
| GW08R | `SY02-122/源码/chunks/ch01…`（2483 行） | 27 块 |
| T07 | `SY02-126/源码/chunks/ch01–ch09.tex`（1590 行） | 9 块 |
| W21 | `papers/WIT-2021-ATIYAH-LANG/源码/chapters/10_ch1…18_ch9.tex`（900 行） | 9 章；`源码-slides/main.tex` + `parts/p5–p7.tex` |
| M24 | `SY02-153/源码/chunks/ch01–ch16.tex` | 16 块 |
| GLC I | `SY02-35/源码/main.tex`（项目 README 给分块） | 译文 62 页 |
| GLC II–V | `SY02-76/77/78/79/源码/main.tex` + `orig` | 原文 PDF 不入库，按节 |
| Scholze 1252 | `SY02-45/源码/main.tex` | 13 节全译，45 页 |
| Ben-Zvi 2026 | `SY02-10/工程文件/full.txt`（2189 行） | 译本 PDF 缺；`datasets/benzvi_glc` 42 卡 |
| Elliott 2016 | `SY02-11/源码/01_前置.md` 等 8 个 md | PDF 缺 |
| Ben-Zvi 2021 | `SY02-48/源码/main.tex` | 译本 107 页 |

### 6.2 英文原文/全文入口（仓库内可不用整书读）

- **KW06**：无完整原 LaTeX；但有 `datasets/kw06/md` 67 卡逐卡带印刷页；KW06 版本按 `工程文件/SECTION-MAP.md` 选节；原 PDF 可用 arXiv v3 按页索引。
- **W08**：`SY02-108/source/HitchinFinal.tex`（995 行，原英文 LaTeX，可 grep 节）；`SY05-25/工程文件/精选片段.md`。
- **F09**：`SY02-51/工程文件/work` 如有原全文；否则用 `SY02-51/源码/chunks/*.tex`（中文）与 `datasets/frenkel09/notes.md`。
- **W09N**：`SY02-93/工程文件/work/底本_full.txt`（英文全文）+ `datasets/wit09/index.jsonl`（36 卡带节/页）。
- **W09-6D**：`SY02-62/工程文件/work/fulltext.txt`（约 10 万字符）+ `datasets/witten09/cards`（30 卡）。
- **K08QGL**：`SY02-57/工程文件/work/` 有底本/全文（本审计未列完整名，见目录）；`datasets/kp08` 30 卡。
- **GW08B**：`SY02-54/工程文件/work/通读笔记.md`、`疑点清单.tsv`；原 PDF 未入库；`datasets/gw08` 64 卡。
- **W15**：`datasets/gtgl15` 40 卡 + `SY03-20/工程文件/校对记录` 的原文切片锚；原 PDF 不在库（本审计从 arXiv 下载核对）。
- **G16**：`SY02-61/工程文件/work/fulltext.txt` + `pages/pNNN.txt`（按印刷页）；`datasets/gaiotto16` 30 卡。
- **GW21**：`SY02-23/工程文件/work/原文/GLDraft_D.tex`（4493 行原 LaTeX，可按节 grep）；`SY02-23/工程文件/work/` 疑点/通读。
- **G21**：`SY02-63/工程文件/work/source.pdf`、`fulltext.txt`、`pages/pNNN.txt`；`datasets/gaiotto21` 30 卡。
- **K10**：`SY02-91/工程文件/work/底本_full.txt`；`datasets/kap10` 34 卡。
- **KS07 / KSV10 / W07 / GW08SD / GW08J / GW06R / GW08Q / GW08R / T07 / T11 / FG20**：各自 `工程文件/work/底本.pdf`（或 `fulltext.txt`）与 `datasets/` 卡集；卡集 `index.jsonl` 可先按节/页筛选。
- **T11**：`SY02-129/工程文件/work/src.tex`（原 LaTeX）、`fulltext.txt`（首页可验证 arXiv:1111.0691v3）。
- **T07**：`SY02-126/工程文件/work/fulltext.txt` 与 `src_chunks`。
- **W21**：`工程文件/底本对应表.tsv`（54 行：幻灯片页 → 章 → 英文首句）。
- **M24 / E24**：各自 `工程文件/work/` 的逐页文本；仅作背景，不要求写手细读。
- **GLC I–V**：`datasets/glc1–glc5/index.jsonl` 与 `工程文件/work/pages/`（若保留）；原 PDF 不入库；建议先读 `SY02-45`（Scholze 路线图）再按需查 GLC I/V。
- **Ben-Zvi 2026**：`datasets/benzvi_glc/index.jsonl`（42 卡）+ `SY02-10/工程文件/full.txt`（2189 行）。
- **Elliott 2016**：`SY02-11/源码/` 8 个 md（逐章）；无 PDF。

## 7. 缺口、未核实项与陷阱

### 7.1 已确认的元数据错误（引用时必须避开）
1. **T11 / SY02-129**：工程 README、BRIEF 把底本写成 arXiv:2408.13879（2024，164 页，标题「A Quasi-Topological Gauged Sigma Model, Its Chiral Algebra And Knot Invariants」）。底本全文首页与 arXiv API 都证明实际是 **arXiv:1111.0691v3（2013）**，标题 *Quasi-Topological Gauged Sigma Models, The Geometric Langlands Program, And Knots*，164 页，ATMP 19 (2015) 277–450；2408.13879 是无关数学论文。**不可作为 2024 新文献**。
2. **SY02-57 README**：把 KW06 的 arXiv 误引为 `hep-th/0606241`；正确 `hep-th/0604151`。
3. **SY02-54 README**：把 SY02-62（Witten 2009, 0905.2720）误称为「Witten 2016」。
4. **SY02-61 成品 PDF 元数据**：Title 写「规范场论与朗兰兹对偶」、Author 写「Edward Frenkel」，是模板元数据错误；正文实际是 Gaiotto 2016（arXiv:1609.09030），以正文首面为准。
5. **SY02-130 成品首页**：arXiv 号印成 `0807.3600`，正确 `0807.3720`。
6. **datasets/gw06**：`gw` 指 **Gukov–Witten 2006**（hep-th/0612073），不是 Gaiotto–Witten；不要与 `gw08`（Gaiotto–Witten 2008, 0804.2902）混。
7. **SY02-54 README 把 ggl21 称为同一篇旧卡（0804.2902）**，而非 ggl19；这是对的，但 ggl19 是 K08QGL；注意编号。

### 7.2 页码/页数陷阱（已实测，与仓库文档冲突）
1. **W15 / 1506.04293v3**：实际 **PDF = 印刷 + 2，印刷 1–77**（p2 罗马 i，p3 印刷 1，p79 印刷 77）。`datasets/gtgl15/README` 写「印刷 1–78，PDF = 印刷 + 1」是错的；`SY03-20/工程文件/施工细则` 的「§2.1 p.2 脚注回原文 PDF p.3」也与实际（脚注在 PDF 5）不符。引用 W15 用本文件规则。
2. **KSV10 / 1002.0385**：实际 **PDF = 印刷 + 1，印刷 1–60**；工程 README 写「PDF 页码与印刷页码一致」是错的。
3. **KS07 / 0710.2097**：PDF = 印刷 + 1，印刷 1–55；arXiv comment 55 pp。
4. **GW08SD / 0807.3720**：PDF = 印刷 + 1，印刷 1–171；工程 README 的「正文 p5–p169」是 PDF 页；引用时印刷页需 −1。
5. **GW21 / 2107.01732**：PDF = 印刷 + 1，印刷 1–111；译本 96 页。
6. **G21 / 2110.02255v2**：PDF = 印刷 + 1，印刷 1–32；arXiv comment 30 pages 过时。
7. **KW06 / hep-th/0604151v3**：231 PDF 页，印刷 1–230；arXiv comment 225 pp 过时；BRIEF（348 公式）与 README（362 公式）冲突未解。
8. **0804.2902 / 0807.3720 / 0804.2907 等**：`工程文件/work/chunks.json` 的 from/to 或页面文件命名有时用 PDF 页有时用印刷页；`gaiotto16` 明确 PDF=印刷+3，`SY02-130` README 用 PDF 页；必须按 PAGE_RULES 换算。
9. **SY02-62 / 0905.2720**：p1 页脚 1 → print=PDF；**不要**因有封面而默认 +1。
10. **SY02-93 / 0905.4795**：p1 页脚 1 → print=PDF。
11. **SY02-57 / 0811.3264**：印刷 0–17（封面为印刷 0）；译本的 `\ysrc{0}` 等页锚按此。
12. **W08 / 0802.0999**：15 页，print=PDF；SY05-25 译本正文页码 1–37 与原文 15 页不是一一对应。
13. **T11 / 1111.0691**：PDF=印刷 1–164；虽然 README 误标 2024，底本页码仍按 2013 版。
14. **SY02-115 的 `chunks.json` from/to**：因 README 的页规则错，需按 PDF=印刷+1 复核后使用。

### 7.3 仓库缺口
- **原英文 PDF 多数不入库**（版权）：KW06、W08、F09、GW08B、W15、G16、GW21、G21、K10、KS07、W07、GW08SD、GW08J、GW06R、FG20、T11、GW08Q、GW08R、T07、M24 的原 PDF 未入库或只有工作副本；本审计的页数/页码靠 arXiv 下载或工程底本。引用前以 arXiv 为准。
- **SY02-10（Ben-Zvi 2026 译本）**：README 称成品 49 页，仓库内**未见成品 PDF**；`工程文件/full.txt` 可用。
- **SY02-11（Elliott 2016）**：README 称 113 页 PDF，仓库内**仅见 Markdown**。
- **SY03-06（Etingof 2024）**：工程称 `main.pdf` 175 页，仓库内**未见 PDF**。
- **W08**：两个译本并存，无统一页码对照表；SY05-25 译本无页锚，SY02-108 有原英文源但译本无页锚说明；写作时用原文 15 页印刷页。
- **F09**：`datasets/frenkel09` 仅 2 卡（dev），不足以当系统资料卡；需直接读 SY02-51 的 chunks 或原 PDF。
- **W15**：`datasets/gtgl15` 页码规则错误，其 40 卡中的页码若按 README 规则使用会偏移 1 页；用卡前须核对。
- **KW06**：完整原 LaTeX（glshort.tex）不在库，只有 defs；`SECTION-MAP` 的页码规则写「印刷页 = source/text/p{N+1}.txt」暗示 PDF=印刷+1，与实测一致，但个别页段数字（如 §12 末 vs 参考文献起点）仍需回 PDF 核。
- **GLC I–V、Scholze、Ben-Zvi 2026、Elliott 2016**：原 PDF 均未入库（除工作文本）；GLC I–V 的印刷页偏移未核，暂用节/定理编号。Scholze 无 arXiv 号（本次未查到），Elliott 无 arXiv 号。数学侧页码规则在 `PAGE_RULES.md` 只给已核者。
- **2024–2026 新物理文献**：仓库内核实到的直接相关者只有 **Moore–Saxena–Singh 2024**（N=2 拓扑扭曲，非 GL 主线）与 **Etingof 2024**（QFT 讲义，非 GL）；G21 v2（2024）、GW21 期刊版（2024）是旧预印本的修订/发表；**未发现** 2024–2026 年 Witten 或 Gaiotto 直接以几何 Langlands 为主题的新物理论文（仓库内与 arXiv 检索均未核实到；不排除漏检）。T11 的「2024」是错误元数据。
- **未逐条核对**：GLC I–V 与 FG20/GW21 的正文细节（只核书目、页数/首末页与结构）；SY02-76/77/78/79 的译文质量；所有译本的术语一致性；数学侧卡集（glc1–glc5、benzvi_glc）的逐卡内容。

### 7.4 建议给写手的读法
- 主线：先 `SOURCES.md` + `PAGE_RULES.md`；每章选 2–4 个「可直接读入口」的 chunk，不要通读 200 页原文。
- KW06 用 `SOURCE_MAP` 选节 + `datasets/kw06` 卡；W09N/W09-6D/K10 用 `datasets/*/index.jsonl` 按节页检索；GW21/G21/FG20 用 `工程工作 chunks` + 原文节号；GLC 只引节/定理编号，不用未核页码。
