## 附录 D 文献地图与仓库导航

### D.1 文献地图总览与使用说明

本附录不是又一篇综述，而是给读者使用的导航层：把本文真正依赖的物理原始文献、综述讲义、量子 Langlands 与六维文献、分歧与曲面算子文献、数学侧对照以及外部补充，按主题放回仓库的真实目录中。主表依据工程文件 `sources.tsv` 的 35 条记录编排；每一条的仓库路径都在 2026-12-15 于仓库根实际核对过，不用「应该有」的路径，也不为凑条目另造 Titles 或页数。题名的中文部分是本文译名，英文部分照底本或 arXiv；作者与年份照 `sources.tsv` 与 `SOURCE_INDEX.json`；「原文页数」先写底本 PDF 总页数，括号内写按 `PAGE_RULES.md` 换算后的印刷页范围。读表时请把「译本页数」与「原文页数」分开：译本页只是查找入口，引文页码一律用原文印刷页。

按本工程的六组口径，D.2–D.6 是仓库内的五组文献，共 35 条；第六组「外部验证」放在 D.7，那里另给不在仓库的外部补充文献表，并列出六条仓内已有、当前不在 `sources.tsv` 35 条主表的补充工程（其中 GR25 按本工程的统一简称使用；W11、W14、MW13 是正文 §11 已引用的纽结与 Nahm 极点文献，并在本附录与 F.5 中作为补充简称登记）。本附录统一采用「35 条主表 + 6 条仓内补充（含 W11、W14、MW13 三个补充简称）+ 3 条外部补充 + 1 条图版底本」的计数口径，F.5 共 45 条参考文献；因此 D.7 不混入 35 条主表。带「背景」「替代路线」字样的行不是几何 Langlands 主线的核心证明来源，保留它们是为了说明仓库中哪些材料容易被误当主线，以及它们与主线在什么位置相接。

本附录不是 `SOURCES.md` 的复制。`SOURCES.md` 是审计底账，逐条记录书目、页数、版本冲突和缺口；本附录只保留读者选书、找目录、核对版本所需的最少信息，并把 35 条按论证角色重新分组。想看某条文献的完整审计证据（例如 KW06 公式总数、某译本页锚、某工程 README 的勘误），应回 `SOURCES.md` 与 `PAGE_RULES.md`；想直接打开工程，则用本附录的路径。两者冲突时以原 PDF 与 arXiv 为准，并在附录 F 登记。

全附录的结构如下：D.1 是本说明，D.2–D.6 是 35 条主表的五组，D.7 是外部验证与补充文献（含 D.7.1 仓内补充、D.7.2 外部补充），D.8 交代仓库 GL 工程的分类口径（81 部文档口径与 83 条 JSON 实录），D.9 给五条按主题与难度的阅读路线，D.10 收束简称对照、选择标准与限制。读者可按需跳读，但引用计数与简称时请回到对应小节核对口径。

### D.2 核心物理原始文献

核心物理原始文献不是「越新越核心」。本组以 KW06 为轴，选入三类直接支撑正文论证的论文：给出半 BPS 边界条件与 Nahm 数据的 GW08B、GW08SD、G16，给出 θ 角与 Janus 背景的 GW08J，以及不依赖 S-对偶直接验证磁本征膜的 W15。KS07 虽然不属于六条主线的总纲，却是 Wilson–'t Hooft 算符代数以及「't Hooft 算符对应 Hecke 算子」这一技术环节的原始文献，因此保留在核心组，而不放入综述组。

| 简称 | 作者/年份与中英题名 | arXiv 与原文页数 | 仓库工程号/路径与译本状态 | 定位 |
|---|---|---|---|---|
| KW06 | Kapustin; Witten / 2006；电磁对偶与几何 Langlands 纲领 / Electric-Magnetic Duality And The Geometric Langlands Program | arXiv:hep-th/0604151v3；231（印刷1–230） | SY02-37：`08_source_code/SY02-37_电磁对偶与几何Langlands纲领（Kapustin–Witten）`；中译176页；`datasets/kw06` 67卡 | 主线第一来源：GL 扭化、紧化、镜像、线算子、本征膜与 c.c. 膜 |
| GW08B | Gaiotto; Witten / 2008；N=4 SYM 中的超对称边界条件 / Supersymmetric Boundary Conditions in N=4 Super Yang-Mills Theory | arXiv:0804.2902v2；89（印刷1–88） | SY02-54：`08_source_code/SY02-54_超对称边界条件（Gaiotto–Witten）`；译本60页；`datasets/gw08` 64卡（旧 `ggl21` 13卡） | 半 BPS 边界条件分类、Nahm 极点与 Nahm 模空间 |
| W15 | Witten / 2015；再谈规范理论与几何 Langlands / More On Gauge Theory And Geometric Langlands | arXiv:1506.04293v3；79（印刷1–77） | SY03-20：`08_source_code/SY03-20_规范理论与几何朗兰兹续谈`；译本77页；`datasets/gtgl15` 40卡 | 不依赖 S-对偶的直接磁本征膜论证与 't Hooft 本征值计算 |
| G16 | Gaiotto / 2016；边界条件的 S-对偶与几何 Langlands 纲领 / S-duality of boundary conditions and the Geometric Langlands program | arXiv:1609.09030v2；57（印刷1–54） | SY02-61：`08_source_code/SY02-61_S对偶边界条件与几何Langlands（Gaiotto）`；译本47页；`datasets/gaiotto16` 30卡 | 由 S-对偶的半 BPS 边界条件得到几何 Langlands 对偶对象 |
| GW08SD | Gaiotto; Witten / 2008；N=4 SYM 中边界条件的 S-对偶 / S-Duality of Boundary Conditions In N=4 Super Yang-Mills Theory | arXiv:0807.3720v1；172（印刷1–171） | SY02-130：`08_source_code/SY02-130_N4SYM中边界条件的S对偶`；译本121页；源码 | 边界条件 S-对偶与三维规范理论镜像对称的系统分析 |
| GW08J | Gaiotto; Witten / 2008；Janus 构型、Chern-Simons 耦合与 N=4 SYM 的 theta 角 / Janus Configurations, Chern-Simons Couplings, And The Theta-Angle In N=4 Super Yang-Mills Theory | arXiv:0804.2907v1；67（印刷1–66） | SY02-133：`08_source_code/SY02-133_Janus构型Chern-Simons耦合与theta角（Gaiotto-Witten）`；译本53页；源码 | θ 角、Janus 构型与三维 Chern-Simons 边界条件的背景 |
| KS07 | Kapustin; Saulina / 2007；Wilson–'t Hooft 算符的代数 / The algebra of Wilson-'t Hooft operators | arXiv:0710.2097v1；56（印刷1–55） | SY02-113：`08_source_code/SY02-113_Wilson-tHooft算符代数（Kapustin-Saulina）`；译本39页；源码 | 扭化理论中 Wilson–'t Hooft 算符的 OPE 与 Hecke 作用的技术准备 |

这七篇论文应按「总纲—边界条件—直接验证—技术准备」的顺序读，而不是按年份平铺。KW06 是总纲；GW08B 把半 BPS 边界条件系统化为 Nahm 数据，是理解 G16 与 GW08SD 的前提；GW08SD 研究边界条件在 S-对偶下如何变成三维镜像与界面；G16 再把这条边界条件路线接回几何 Langlands 的 D-模与局部系统；GW08J 提供 θ 角、Janus 构型与 Chern–Simons 耦合的背景，缺少它仍能读主线，但遇到 θ 角与界面时要回查；W15 是主线中少数不假设 S-对偶、直接构造磁本征膜并计算 't Hooft 本征值的论文，宜放在读完 §6 之后；KS07 不是 Witten 独著，它研究 Wilson–'t Hooft 算符的 OPE 与仿射 Grassmannian 上的等变上同调，是 §6 中 Hecke 作用的技术底座。时间有限的读者可先读 KW06 与 W15，再按需读 G16 与 GW08B，把 KS07、GW08SD、GW08J 当查阅件。

### D.3 综述、讲义与相关背景

这一组里 W08、F09、K10、W21 是真正的综述或讲义；T07、T11、GW08Q 是相关但非主线的物理路线，M24、E24 是 2024 年的背景文献。把它们放在同一组不是抬高其地位，而是提醒读者：W08 的 15 页是 KW06 的「短地图」，不是 KW06 的替代；T11 的准拓扑世界面路线和 GW08Q 的膜量子化是平行线索；M24 与 E24 不能充当 GL 主线的原始证明。

| 简称 | 作者/年份与中英题名 | arXiv 与原文页数 | 仓库工程号/路径与译本状态 | 定位 |
|---|---|---|---|---|
| W08 | Witten / 2008；镜像对称、Hitchin 方程与 Langlands 对偶 / Mirror Symmetry, Hitchin's Equations, And Langlands Duality | arXiv:0802.0999v1；15（印刷1–15） | SY05-25：`08_source_code/SY05-25_镜像对称、Hitchin 方程与朗兰兹对偶`（并行译本 SY02-108：`08_source_code/SY02-108_镜对称希钦方程与Langlands对偶（Witten）`）；两个译本：41页与16页；无系统卡集 | KW06 的短版路线图；Hitchin 方程、Hitchin 纤维化与分歧的物理入门 |
| F09 | Frenkel / 2009；规范理论与 Langlands 对偶 / Gauge Theory and Langlands Duality | arXiv:0906.2747v1；32（正文1–29，参考30–32） | SY02-51：`08_source_code/SY02-51_规范理论与朗兰兹对偶`；译本28页；`datasets/frenkel09` 仅2卡（status=dev） | 数学家的 Bourbaki 综述；校准 Weil 三栏与「物理启发非证明」 |
| K10 | Kapustin / 2010；拓扑场论、高阶范畴及其应用 / Topological Field Theory, Higher Categories, and Their Applications | arXiv:1004.2307v2；22（印刷1–22） | SY02-91：`08_source_code/SY02-91_拓扑场论高阶范畴及其应用（Kapustin）`；译本23页；`datasets/kap10` 34卡（旧 `ggl20` 14卡） | ICM 报告：边界条件范畴、高阶范畴与 GL 扭化族的概念背景 |
| W21 | Witten / 2021；对偶、Langlands 对应与 Michael Atiyah 的影响 / Duality, the Langlands Correspondence, and the Influence of Michael Atiyah | 无 arXiv（54张幻灯片）；54 slides | WIT-2021-ATIYAH-LANG：`papers/WIT-2021-ATIYAH-LANG`；幻灯片版译本90页、讲稿版39页；底本 PDF 不入库 | 1977 年 Atiyah 口头观察与两条历史线索的一手回忆；不是定理来源 |
| T07 | Tan / 2007；世界面上的时空对称性规范化与几何 Langlands 纲领 / Gauging Spacetime Symmetries on the Worldsheet and the Geometric Langlands Program | arXiv:0710.5796v5；100（印刷1–100） | SY02-126：`08_source_code/SY02-126_世界面上的时空对称性规范化与几何Langlands`；译本69页；源码 | 二维 (0,2) sigma 模型与 W-代数的替代物理诠释（背景） |
| T11 | Tan / 2011；准拓扑规范 sigma 模型、几何 Langlands 纲领与纽结 / Quasi-Topological Gauged Sigma Models, The Geometric Langlands Program, And Knots | arXiv:1111.0691v3；164（印刷1–164） | SY02-129：`08_source_code/SY02-129_准拓扑规范sigma模型几何Langlands与纽结`；译本114页；源码 | 世界面准拓扑模型、Hecke 特征层与纽结/CS 的替代路线（背景） |
| GW08Q | Gukov; Witten / 2008；膜与量子化 / Branes and Quantization | arXiv:0809.0305v2；72（印刷1–71） | SY02-121：`08_source_code/SY02-121_膜与量子化（Gukov-Witten）`；译本52页；源码 | 用 A-膜/开弦表述辛流形量子化；本征膜与解析形式的背景 |
| M24 | Moore; Saxena; Singh / 2024；四维 N=2 超对称场论的拓扑扭曲 / Topological Twisting of 4d N=2 Supersymmetric Field Theories | arXiv:2411.14396v1；97 | SY02-153：`08_source_code/SY02-153_四维N=2超对称场论的拓扑扭曲（Moore-Saxena-Singh）`；译本92页；源码 | 2024 年物理侧拓扑扭曲背景，不是 GL 主线 |
| E24 | Etingof / 2024；量子场论的数学思想与概念 / Mathematical Ideas and Notions of Quantum Field Theory | arXiv:2409.03117v1；206 | SY03-06：`08_source_code/SY03-06_量子场论的数学思想与概念`；源码在库；成品 PDF 缺失 | MIT 研究生 QFT 数学讲义，非 GL 专题（背景） |

W08 与 F09 是同一张地图的两个视角：W08 从物理侧给出短版路线，明确说镜像对称的纯拓扑表述若不选复结构、不用 Hitchin 方程就很难理解；F09 从数学侧回顾 Langlands 纲领，并把物理图像定位为「启发与期望」而非定理。两篇都只有十几到三十几页，适合在进入 KW06 长文前先读，但都不能替代 KW06 的细节。K10 与 W21 的用途不同：K10 给高阶范畴与拓扑场论的现代语言，读 §6 遇到边界条件范畴时可查；W21 是历史与人物线索的一手回忆，引用时用幻灯片号，不能拿它核对 KW06 的公式。T07、T11 与 GW08Q 只作为替代路线和背景；M24、E24 是 2024 年的非主线材料，放在这里是为了避免读者把「2024 年物理文献」误当成 GL 的新进展。

### D.4 量子 Langlands、六维与解析形式

| 简称 | 作者/年份与中英题名 | arXiv 与原文页数 | 仓库工程号/路径与译本状态 | 定位 |
|---|---|---|---|---|
| W09-6D | Witten / 2009；从六维看几何 Langlands / Geometric Langlands From Six Dimensions | arXiv:0905.2720v1；30（印刷1–30） | SY02-62：`08_source_code/SY02-62_从六维看几何朗兰兹（Witten）`；译本29页；`datasets/witten09` 30卡（旧 `ggl08` 14卡） | 六维 (2,0) 理论、缺陷与复曲面类比；解释「为何是四维」 |
| K08QGL | Kapustin / 2008；量子几何 Langlands 对偶、规范理论与平坦联络模空间量子化札记 / A Note on Quantum Geometric Langlands Duality, Gauge Theory, and Quantization of the Moduli Space of Flat Connections | arXiv:0811.3264v1；18（印刷0–17） | SY02-57：`08_source_code/SY02-57_量子几何朗兰兹对偶（Kapustin）`；译本20页；`datasets/kp08` 30卡（旧 `ggl19` 12卡） | 纯虚量子参数与平坦联络模空间量子化的量子 GL 入口 |
| GW21 | Gaiotto; Witten / 2021；规范场论与几何 Langlands 纲领的解析形式 / Gauge Theory and the Analytic Form of the Geometric Langlands Program | arXiv:2107.01732v4；112（印刷1–111） | SY02-23：`08_source_code/SY02-23_规范场论与几何朗兰兹的解析形式`；译本96页；源码 | 2021 analytic form：Hitchin Hamiltonians 与 Hecke 算符作为 Hilbert 空间算符 |
| G21 | Gaiotto / 2021；亏格零的（解析）几何 Langlands 顶点代数构造 / Vertex Algebra constructions for (analytic) Geometric Langlands in genus zero | arXiv:2110.02255v2；33（印刷1–32） | SY02-63：`08_source_code/SY02-63_亏格零解析几何Langlands的顶点代数构造（Gaiotto）`；译本27页；`datasets/gaiotto21` 30卡 | 亏格零的乘法核、Gaudin Hamiltonians 与顶点代数显式构造 |
| FG20 | Frenkel; Gaiotto / 2018；边界条件、D-模与共形块的量子 Langlands 对偶 / Quantum Langlands dualities of boundary conditions, D-modules, and conformal blocks | arXiv:1805.00203v2；87（印刷1–87） | SY02-67：`08_source_code/SY02-67_边界条件、D-模与共形块的量子 Langlands 对偶（Frenkel–Gaiotto）`；译本86页；源码 | 边界条件接合、顶点代数、共形块与量子 GL 核；含 5 个猜想 |

这一组的阅读次序建议为 K08QGL → W09-6D → FG20 → GW21 → G21。K08QGL 先给出量子几何 Langlands 的物理表述：量子参数取纯虚数，并与规范理论的普朗克常数倒数相关，使「平坦联络模空间的量子化」成为对偶的语言；W09-6D 换一个维度，把几何 Langlands 放进六维 $(2,0)$ 理论与缺陷的框架，说明为什么四维与二维的对应并非偶然；FG20 把边界条件接合、顶点代数与共形块系统化，是通往解析形式的桥；GW21 与 G21 是 2021 年解析形式的两条主线，前者强调 Hitchin Hamiltonians 与 Hecke 算符在 Hilbert 空间上的作用，后者在亏格零给出顶点代数与乘法核的具体构造。需要反复提醒：这五篇中的大部分内容是物理构造、期待与猜想，不是 2024 年数学证明的组成部分；GW21 的量子化图像也不是定理。

### D.5 分歧、Nahm 极点与曲面算子

| 简称 | 作者/年份与中英题名 | arXiv 与原文页数 | 仓库工程号/路径与译本状态 | 定位 |
|---|---|---|---|---|
| W09N | Witten / 2009；几何 Langlands 与 Nahm、Bogomolny 方程 / Geometric Langlands And The Equations Of Nahm And Bogomolny | arXiv:0905.4795v2；37（印刷1–37） | SY02-93：`08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）`；译本38页；`datasets/wit09` 36卡（旧 `ggl09` 14卡） | 主 SL(2) 的子群、正则 Nahm 极点与 Bogomolny 方程的物理来源 |
| GW06R | Gukov; Witten / 2006；规范理论、分歧与几何 Langlands 纲领 / Gauge Theory, Ramification, And The Geometric Langlands Program | arXiv:hep-th/0612073v2；160（印刷1–159） | SY02-06：`08_source_code/SY02-06_规范理论、分歧与几何朗兰兹纲领`；译本133页；`datasets/gw06` 75卡 | 驯顺分歧的曲面算子、仿射 Weyl 群与辫群作用 |
| W07 | Witten / 2007；规范理论与野分歧 / Gauge Theory And Wild Ramification | arXiv:0710.0631v1；63（印刷1–63） | SY02-116：`08_source_code/SY02-116_规范理论与野分歧`；译本58页；源码 | 高阶极点、Stokes 现象与野分歧的曲面算子 |
| KSV10 | Kapustin; Setter; Vyas / 2010；四维拓扑规范理论中的曲面算子与 Langlands 对偶 / Surface operators in four-dimensional topological gauge theory and Langlands duality | arXiv:1002.0385v1；61（印刷1–60） | SY02-115：`08_source_code/SY02-115_四维拓扑规范理论中的曲面算子与Langlands对偶`；译本55页；源码 | t=i 时曲面算子的范畴与二维拓扑规范理论接口 |
| GW08R | Gukov; Witten / 2008；刚性曲面算子 / Rigid Surface Operators | arXiv:0804.1561v1；90（印刷1–89） | SY02-122：`08_source_code/SY02-122_刚性曲面算子（Gukov-Witten）`；译本66页；源码 | 刚性半 BPS 曲面算子的构造、对偶匹配与量子化线索 |

这五篇是围绕「分歧」形成的一条技术链，但切入点各不相同。GW08R 先处理刚性曲面算子，只保留离散数据，展示对偶匹配的困难与量子化线索；KSV10 在 $t=i$ 的扭化理论中系统研究曲面算子，并用 module categories 描述其二维范畴，适合作为范畴化语言的入口；GW06R 处理驯顺分歧，把曲面算子的 S-对偶转化为分歧几何 Langlands 的预言，并构造仿射 Weyl 群与辫群的作用；W07 进一步走向野分歧，需要高阶极点、不规则奇点、Stokes 现象与等单值变形；W09N 则从 Nahm 方程与 Bogomolny 方程解释主 $\mathrm{SL}_2$ 子群与正则 Nahm 极点的来源，连接 Nahm 极点、't Hooft 算符与几何 Langlands。读这一组时要把「驯顺」与「野」分清：前者的分歧数据较局部、较易用几何语言写成分歧丛，后者涉及非正则联络与 Stokes 数据，物理上对应更复杂的曲面算子，数学上远未达到 2024 年非分歧证明的覆盖范围。

### D.6 数学侧对照

数学侧条目只用于校准术语、证明范围与逻辑独立性。GLC1–GLC5 的原文页数只表示底本 PDF 篇幅；本文只引其节或定理编号，不引页码，也不把译本页当原文页。SCHOLZE1252 与 BENZVI26 是 2026 年两份范围综述，其中 BENZVI26 的译本成品 PDF 在库中缺失，但 `工程文件/full.txt` 有英文全文抽取，资料卡 `datasets/benzvi_glc` 42 张可作查找入口。

| 简称 | 作者/年份与中英题名 | arXiv 与原文页数 | 仓库工程号/路径与译本状态 | 定位 |
|---|---|---|---|---|
| GLC1 | Gaitsgory; Raskin / 2024；几何 Langlands 猜想的证明 I：函子的构造 / Proof of the geometric Langlands conjecture I: construction of the functor | arXiv:2405.03599v3；43（仅引节/定理） | SY02-35：`08_source_code/SY02-35_几何Langlands猜想I_函子的构造`；译本62页；`datasets/glc1` 20卡 | 2024 证明起点：构造 automorphic→spectral 的 Langlands 函子 |
| GLC2 | Arinkin 等（9人）/ 2024；几何 Langlands 猜想的证明 II：Kac–Moody 局部化与 FLE / Proof of the geometric Langlands conjecture II: Kac-Moody localization and the FLE | arXiv:2405.03648v3；448（仅引节/定理） | SY02-76：`08_source_code/SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE`；译本519页；`datasets/glc2` 17卡 | 临界级 Fundamental Local Equivalence 与 Kac–Moody 局部化 |
| GLC3 | Campbell 等（7人）/ 2024；几何 Langlands 猜想的证明 III：与抛物诱导的相容性 / Proof of the geometric Langlands conjecture III: compatibility with parabolic induction | arXiv:2409.07051；330（仅引节/定理） | SY02-77：`08_source_code/SY02-77_几何Langlands猜想III_抛物诱导相容性`；译本375页；`datasets/glc3` 104卡 | 证明 Langlands 函子与 Eisenstein 级数/抛物诱导相容 |
| GLC4 | Arinkin 等（8人）/ 2024；几何 Langlands 猜想的证明 IV：伴随性 / Proof of the geometric Langlands conjecture IV: ambidexterity | arXiv:2409.08670；64（仅引节/定理） | SY02-78：`08_source_code/SY02-78_几何Langlands猜想IV_伴随性`；译本79页；`datasets/glc4` 12卡 | 伴随性、GL_n/经典群推进与 oper 空间的 contractibility |
| GLC5 | Gaitsgory; Raskin / 2024；几何 Langlands 猜想的证明 V：重数一定理 / Proof of the geometric Langlands conjecture V: the multiplicity one theorem | arXiv:2409.09856v3；62（仅引节/定理） | SY02-79：`08_source_code/SY02-79_几何Langlands猜想V_重数一定理`；译本76页；`datasets/glc5` 19卡 | 五部曲终篇：重数一、非纯内形式与算术变体 |
| SCHOLZE1252 | Scholze / 2026；几何 Langlands（综述 Gaitsgory、Raskin 等的工作）/ Geometric Langlands [after Gaitsgory, Raskin, ...] | 无 arXiv（Bourbaki n°1252）；56（印刷1–56） | SY02-45：`08_source_code/SY02-45_Scholze布尔巴基1252几何Langlands的证明`；译本45页；数学侧译本 | 2024 证明的范围、依赖图与限制的权威路线图 |
| BENZVI26 | Ben-Zvi / 2026；几何 Langlands 对应讲的是什么？/ What is the Geometric Langlands Correspondence about? | arXiv:2605.23167v1；34（印刷1–34） | SY02-10：`08_source_code/SY02-10_几何朗兰兹对偶是什么？`；译本 PDF 缺失；`工程文件/full.txt`；`datasets/benzvi_glc` 42卡 | AMS CEB 2026 数学入门综述；IndCoh_N 与 de Rham/Betti 校准 |
| ELLIOTT16 | Elliott / 2016；几何 Langlands 对应的规范场论面向 / Gauge Theoretic Aspects of the Geometric Langlands Correspondence | 无 arXiv（博士论文）；228（印刷=PDF） | SY02-11：`08_source_code/SY02-11_Elliott2016几何朗兰兹对应的规范场论面向`；仅 Markdown 译本；PDF 缺失 | 从拓扑扭曲、边界条件与因子化代数讲 GL 的博士论文 |
| BENZVI21 | Ben-Zvi（讲）; Debray（记）/ 2021；M390C 笔记：几何 Langlands / M390C Notes: Geometric Langlands | 无 arXiv（UT Austin 课程）；89（印刷=PDF） | SY02-48：`08_source_code/SY02-48_Ben-Zvi几何Langlands课程讲义`；译本107页；数学侧译本 | UT Austin 2021 春季 31 讲系统课程；与 BENZVI26 不是同一篇 |

数学侧十篇的分工不是「十本参考书」，而是三层：GLC1–GLC5 是证明本体，按逻辑顺序应看 GLC1 的函子构造、GLC2 的 Kac–Moody 局部化与 FLE、GLC3 的抛物诱导相容性、GLC4 的伴随性与经典群推进，最后看 GLC5 的重数一定理；SCHOLZE1252 是 2026 年 Bourbaki 报告的权威路线图，适合先读它再看五部曲；BENZVI26 与 BENZVI21 是两份不同年代的数学入门材料，前者是 2026 年综述，后者是 2021 年研究生课程，不能混为一篇；ELLIOTT16 是唯一以「规范场论面向」为题的博士论文，适合物理读者看数学侧如何组织拓扑扭曲、边界条件与因子化范畴。GLC 五篇在本文中只引节或定理编号，不引页码，也不把译本页当原文页；五部曲本身是纯数学证明，不是对 KW06 物理推导的逐条验证。

### D.7 外部验证与补充文献

工程的外部核验在 2026-12-15 用 arXiv 摘要页、期刊 DOI 与作者主页完成，证据等级分 A（官方 arXiv/期刊）与 B（作者主页、会议官方页）；本附录只采用已打开核到的条目，不用新闻稿或网页摘要。D.7.1 是仓库内已有、当前不在 35 条 `sources.tsv` 主表的六条补充；D.7.2 是不在仓库的外部文献。GR25 按本工程的统一约定收入 D.7.1，在数学侧写作时统一用 `GR25`，不再使用其他旧称。W11、W14、MW13 在本附录及 F.5 中作为补充简称登记，不计入 35 条主表；本附录与机械检查（`qa.py`）一致采用「35 条主表 + 6 条仓内补充（含 W11、W14、MW13 三个补充简称）+ 3 条外部补充」的简称覆盖口径，并把 D.7.1、D.7.2 的补充简称纳入 `qa.py` 的显式允许集，不要求把补充简称并入 `sources.tsv`；D.7.1 路径与 F.5 文献条目保持不变。

#### D.7.1 仓内补充（当前不在 `sources.tsv` 35 条主表；W11、W14、MW13 为补充简称）

| 简称 | 作者/年份与中英题名 | arXiv 与原文页数 | 仓库工程号/路径与状态 | 定位 |
|---|---|---|---|---|
| GR25 | Gaitsgory; Raskin / 2025；从特征零到正特征的几何 Langlands / Geometric Langlands in positive characteristic from characteristic zero | arXiv:2508.02237v1；77 | SY02-154：`08_source_code/SY02-154_GaitsgoryRaskin_正特征几何Langlands从特征零`；译本84页；资料卡五件套 | 正特征下的部分结果；不在 `sources.tsv`、81 部文档口径表与 83 条 JSON 实录内 |
| GW21b | Gaiotto; Witten / 2021；通过膜探测量子化 / Probing Quantization Via Branes | arXiv:2107.12251v2；101 | SY05-26：`08_source_code/SY05-26_通过膜探测量子化`；源码工程在库 | 膜量子化与几何量子化的比较；不是 GL 主线 |
| Zhu25 | Zhu / 2025；算术与几何 Langlands 纲领 / Arithmetic and Geometric Langlands Program | arXiv:2504.07502v1；26 | SY02-16：`08_source_code/SY02-16_算术与几何朗兰兹纲领`；成品 PDF 在库 | ICM 2022 综述，讲几何 GL 对算术 Langlands 的反哺 |
| W11 | Witten / 2011；Khovanov 同调与规范理论 / Khovanov Homology And Gauge Theory | arXiv:1108.3103v2；18 页 | SY02-102：`08_source_code/SY02-102_Khovanov同调与规范理论（Witten）`；译本15页；资料卡五件套 | 四维/五维椭圆方程解释 Jones/Khovanov；§11 平行方向 |
| W14 | Witten / 2014；Jones 多项式与 Khovanov 同调两讲 / Two Lectures On The Jones Polynomial And Khovanov Homology | arXiv:1401.6996v1；26 页 | SY02-109：`08_source_code/SY02-109_Jones多项式与Khovanov同调两讲（Witten）`；译本23页；资料卡五件套 | 与 W11 重叠但更系统；§11 平行方向 |
| MW13 | Mazzeo; Witten / 2013；Nahm 极点边界条件 / The Nahm Pole Boundary Condition | arXiv:1311.3167v2；61 PDF页（印刷1–60，PDF=印刷+1） | SY02-114：`08_source_code/SY02-114_Nahm极点边界条件（Mazzeo-Witten）`；译本52页；资料卡五件套 | Nahm 极点边值问题的椭圆性、指标与唯一性；不讨论存在性 |

#### D.7.2 不在仓库的外部补充文献

| 简称 | 作者/年份与中英题名 | arXiv 与原文页数 | 正式信息 | 定位与使用限制 |
|---|---|---|---|---|
| GT24 | Gaiotto; Teschner / 2024；量子解析 Langlands 对应 / Quantum Analytic Langlands Correspondence | arXiv:2402.00494；88 | SciPost Phys. 18, 144 (2025) | 解析 GL 的一参数形变；属构造与猜想，不可写成定理 |
| AFO25 | Aganagic; Frenkel; Okounkov / 2025；双参数 Langlands 对应 / Two-parameter Langlands Correspondence | arXiv:2510.20948；13 | ICBS 2025 Proceedings（to appear） | 变形 W-代数、量子仿射代数与六维 little string；含非单边推广猜想 |
| BZN16 | Ben-Zvi; Nadler / 2016；Betti 几何 Langlands / Betti Geometric Langlands | arXiv:1606.08523；32 | Proc. Symp. Pure Math. 97.2 (2018) 3–41 | 数学侧 Betti 形式；摘要明确受 Kapustin–Witten 启发，但不构成物理证明 |

六条补充需要说明来源关系：GR25 是 2025 年正特征部分结果的原始论文，仓库已有完整译本与资料卡，但因成稿时 `sources.tsv` 的 35 条尚未收录它，本附录按本工程统一简称单列，不计入主表；GW21b 与 Zhu25 分别是 2021 年膜量子化后续与 2022 年 ICM 算术应用综述，均在仓库中有工程，作为理解解析形式与算术反哺的补充入口，不是主线必读；W11、W14、MW13 是正文 §11 纽结与 Nahm 极点分析的直接引用，工程号分别为 SY02-102、SY02-109、SY02-114，原页数与译本页数按各自工程说明，MW13 证明的是椭圆性、指标、正则性与唯一性而非存在性；这三条在本附录中统一按补充简称登记，不计入 35 条主表。外部三条（GT24、AFO25、BZN16）都没有仓库译本，引用时直接给 arXiv/期刊信息；其中 BZN16 是数学侧 Betti 形式的综述，不能被引成 KW06 的数学证明。

### D.8 仓库 GL 工程的分类口径：81 部文档口径与 83 条 JSON 实录

仓库对几何 Langlands 相关工程有一套既有分类，主记录在根目录 `GL-INDEX.md`、`04_playbook/34_几何Langlands资料分类_v1.md` 与 `_meta/gl_taxonomy.json`。判据不是「被谁引用」，而是「主要语言与归属」：以数学对象、定理为主、读者需要数学背景的归数学侧；以场论、规范场与物理量为主、读者需要 QFT 背景的归物理侧；明确以物理预言与数学定理双向翻译为目的、两侧分量相当的归跨侧。同一部工程只归一处，不重复计数。按文档口径，全量 81 部为数学侧 56 部（M1–M7）、物理侧 22 部（P1–P4）、跨侧 3 部（X1），共 12 组；这是本文所称的「81 部文档口径」。

边界的三个例子值得先记住：Hitchin/Higgs 四部（SY02-14、34、65、66）虽然直接服务物理侧的 S-对偶，但内容主要是 Hitchin 模空间、Higgs 丛与谱簇，归数学侧 M5；SY02-11（Elliott）、SY02-42（Goresky）、SY03-21（Frenkel CFT）是明确的双向翻译，归跨侧 X1；SY02-63（Gaiotto 顶点代数）与 SY02-67（Frenkel–Gaiotto）虽然对象是顶点代数与 D-模，构造语言却是边界条件与面算子，归物理侧 P4。这三条边界说明分类看主要语言，不看标题里有哪个物理词或数学词；本文讨论时仍按论证本身的性质分级，不按工程标签贴标签。

| 侧 | 组与部数（81 部文档口径） |
|---|---|
| 数学侧 56 | M1 证明与主源（8）；M2 导论、讲义与综述（15）；M3 几何 Satake、Hecke 与量子 Langlands（9）；M4 shtuka、局部 Langlands 与函数域（9）；M5 Hitchin、Higgs 与谱簇（4）；M6 范畴、叠与 D-模工具（9）；M7 顶点代数与手征代数（2） |
| 物理侧 22 | P1 S-对偶与拓扑场论（KW 主线）（12）；P2 镜像对称、Hitchin 与几何内窥（3）；P3 超对称规范理论前史（4）；P4 量子 Langlands 的物理构造（3） |
| 跨侧 3 | X1 物理↔数学的翻译（3） |

需要把一处账目差异说清：截至 2026-12-15，`_meta/gl_taxonomy.json` 实际收录的是 83 条，即数学侧 58 条、物理侧 22 条、跨侧 3 条；多出的两条来自 M4 增加 SY02-131、M6 增加 SY02-124，M7 则把文档中的 SY02-80 换成了 SY02-81。也就是说，文档分类口径为 81 部（数学 56 + 物理 22 + 跨侧 3），当前 JSON 实录为 83 条（数学 58 + 物理 22 + 跨侧 3；下文分别简称「81 部文档口径」与「83 条 JSON 实录」）；差异已逐条登记在 F.3 与附录 D–F 核对表。本文引用分类统计时按来源分别标明「81 部文档口径」或「83 条 JSON 实录」，不据此重排工程；本文不修改分类表，也不重新裁定任何工程归属。

本文主要吃哪一部分？以 `sources.tsv` 的 35 条计，有 21 条的主工程落在 81 部文档口径表内（这 21 条同时都在 83 条 JSON 实录内）：物理侧 P1 九条（KW06、F09、W09-6D、K08QGL、GW08B、W15、G16、GW21、GW06R），P2 一条（W08），P4 两条（G21、FG20）；数学侧 M1 两条（GLC1、SCHOLZE1252），M2 两条（BENZVI26、BENZVI21），M6 四条（GLC2–GLC5）；跨侧 X1 一条（ELLIOTT16）。其余 14 条的主工程不在 81 部文档口径表中，也不在 83 条 JSON 实录中：W09N（SY02-93）、W21（`papers/WIT-2021-ATIYAH-LANG`）、K10（SY02-91）、KS07（SY02-113）、KSV10（SY02-115）、W07（SY02-116）、GW08SD（SY02-130）、GW08J（SY02-133）、T11（SY02-129）、GW08Q（SY02-121）、GW08R（SY02-122）、T07（SY02-126）、M24（SY02-153）、E24（SY03-06）。因此本文以物理侧 P1 为主干，向 P2 与 P4 延伸；数学侧只取 M1、M2、M6 以及跨侧 X1 的 Elliott 作为对照，M3、M4、M5、M7 与物理侧 P3 不进入主线。这个统计也说明：81 部文档口径表与 83 条 JSON 实录都是专题资料分类，不是本文的选文边界或引用边界；上面 21 条 / 14 条的分布是按 `sources.tsv` 35 条与两套口径逐一比对得到的，不随 81/83 的口径差异改变。

### D.9 先读什么：按主题与难度的五条路线

| 目标与难度 | 先读的文献/章节 | 正文接口 | 仓库入口 |
|---|---|---|---|
| 15 分钟知道几何 Langlands 在讲什么（入门） | W08 §1–§3；KW06 §1 pp.4–5 的六条想法 | 前言、§1 | `08_source_code/SY05-25_镜像对称、Hitchin 方程与朗兰兹对偶`；`08_source_code/SY02-37_电磁对偶与几何Langlands纲领（Kapustin–Witten）` |
| 掌握四维物理主线（研究生） | KW06 §2–§6；W15 §2 | §2–§6 | `08_source_code/SY02-37_电磁对偶与几何Langlands纲领（Kapustin–Witten）`；`08_source_code/SY03-20_规范理论与几何朗兰兹续谈` |
| 弄懂 Hitchin 模空间与镜像（中高级） | W08 §2–§3；KW06 §4–§5；GW21 §2 | §4–§5 | `08_source_code/SY05-25_镜像对称、Hitchin 方程与朗兰兹对偶`；`08_source_code/SY02-23_规范场论与几何朗兰兹的解析形式` |
| 核对 2024 年证明的范围（数学读者） | SCHOLZE1252 §1–§2；BENZVI26 §1–§2；GLC1 摘要与引言 | §10 | `08_source_code/SY02-45_Scholze布尔巴基1252几何Langlands的证明`；`08_source_code/SY02-10_几何朗兰兹对偶是什么？`；`08_source_code/SY02-35_几何Langlands猜想I_函子的构造` |
| 进入量子 Langlands、六维与分歧（专题） | K08QGL §1；W09-6D §1–§5；W09N §1–§2；W07 §1–§5 | §9、§11 | `08_source_code/SY02-57_量子几何朗兰兹对偶（Kapustin）`；`08_source_code/SY02-62_从六维看几何朗兰兹（Witten）`；`08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）`；`08_source_code/SY02-116_规范理论与野分歧` |

路线之间有先后依赖：入门路线先给地图，物理主线再补 S-对偶与扭化，Hitchin 模空间与镜像路线才能理解为什么 $\mathcal M_H$ 是对偶靶空间；2024 年证明路线应在读完 §7 与 §10 后使用，否则容易把物理推导与数学定理混在一起；专题路线分岔为量子/六维与分歧两支，建议先选一支，不要并行硬读。每条路线都给了仓库入口，路径已在 2026-12-15 核对存在；读中文译本时用原文印刷页回查，读数学侧教材时用节或定理编号定位。

### D.10 简称对照、选择标准与限制

本文的简称以 `PAGE_RULES.md` 与 `sources.tsv` 为准；外部记录和早期草稿中可能出现另一套写法，读旧稿或外部档案时按下面这张表换算。尤其不要把 W21（Witten 2021 年 INI 演讲）与附录 E 的手绘讲义混为一谈，也不要使用来路不明的 `sch26` 指 Scholze 2026。

| 本文采用 | 旧称或变体 | 说明 |
|---|---|---|
| SCHOLZE1252 | Sch1252、sch26、Bourbaki 1252 | Peter Scholze 2026 年 Bourbaki 报告 |
| BENZVI26 | BZ26、Ben-Zvi 2026 | AMS Current Events Bulletin 2026 |
| GLC1–GLC5 | GLC I–GLC V | 2024 年五部曲 |
| GR25 | GR(2025) | arXiv:2508.02237，正特征部分结果 |
| W09-6D | W09six | Witten 2009 年六维论文 |
| K08QGL | K08 | Kapustin 2008 年量子 GL 札记 |
| GW08B | GW08a | 0804.2902，边界条件 |
| GW08SD | GW08b | 0807.3720，边界条件 S-对偶 |
| W21 | — | Witten 2021 年 INI 演讲；不是 Kienzle 讲义 |

最后给三条使用忠告：第一，看到 `SY02-` 编号先在 81 部文档口径表（或 83 条 JSON 实录、工程目录）中确认它属于哪一侧，不要因为编号相邻就假定主题相同；第二，遇到 `gw06`、`gw08`、`gw21` 这类缩写时，先分 Gukov–Witten 与 Gaiotto–Witten，再看年份与 arXiv；第三，所有译本的页数都只是 PDF 页数，不是原文印刷页，引用前用 `PAGE_RULES.md` 换算并把页码写成原文页。

选择标准与限制有六条。第一，主表只收与物理、规范场论、几何 Langlands 有直接关系且仓库中有工程或资料卡的条目；纯数学远亲、没有正文的条目、无法核实作者/版本的条目一律不收。第二，版本锁定：KW06 用 v3（231 PDF 页，印刷 1–230；arXiv 注释「225 pp」过时），W15 用 v3（PDF=印刷+2），GW21 用 v4，G21 用 v2，GLC I–V 以 `sources.tsv` 的 v 号为准；期刊版只给出处，未逐字比对 arXiv 与期刊正文。第三，页码规则以 `PAGE_RULES.md` 实测为准，不采信个别工程 README 的旧说法，例如 W15 与 KSV10 的工程说明都曾把偏移写错。第四，译本只作查找入口：中译本多为 AI 译注，未经独立同行审校；F09 的 `datasets/frenkel09` 只有 2 张卡且 status=dev，不能当系统卡集。

第五，仓库缺口：BENZVI26、ELLIOTT16 与 E24 的成品 PDF 未见，W21 底本 PDF 因版权不入库；W21 的「54 张幻灯片」只见于工程对应表，未从 INI 公开页独立确认。第六，目录不一致：`sources.tsv` 与 `SOURCE_INDEX.json` 中 W09-6D 的目录写作「几何Langlands」，实际目录名为「几何朗兰兹」，译本文件名则仍用「几何Langlands」；本附录一律按实际存在路径书写，并已在 F.3 登记。另有 T11 被工程 README 误标为 2024 年 arXiv:2408.13879（实为 1111.0691v3）、KS07 作者常被误记为 Witten（实为 Kapustin–Saulina）、`datasets/gw06` 的 gw 指 Gukov–Witten 而非 Gaiotto–Witten，这些陷阱在 F.2 汇总。

## 附录 E 图版索引与说明

本附录登记正文使用的全部手绘讲义图版，说明其来源、权利与简化，并给出一条按原讲义页序推进的学习路线。图版共 **36 张**（glp-01 至 glp-36），原讲义第 1–36 页全部使用：第 1 页用于封面图 0-1，第 2–36 页分别作为各章图版，全部 36 张都登记在 `figure_map.tsv`。图号从图 0-1、图 1-1、图 2-1 一直到图 7-4，正文各章按图号分配图版，附录不重复嵌入图片，只给索引。第 37–39 页是报告者的阅读清单，不做图版；资产目录另有 glp-37 至 glp-39 三个文件，只是留档，不在本索引的 36 张之内。

### E.1 来源、作者署名与权利声明

底本标题为 *Higgs bundles, Mirror symmetry, and Geometric Langlands*，由用户提供，共 39 页，PDF 元数据为 Keynote 导出、创建时间 2021-04-30。公开署名已由作者个人站点确认（访问日期 2026-12-15）：报告人是 **Elliot Kienzle**，场合为 **UMD RIT in Geometry and Physics, Spring 2021**，作者个人站点条目为 <https://chessapig.github.io/talk/kapustin-witten>，同一 PDF 文件为 <https://chessapig.github.io/files/presentations/Geometric_Langlands_S_Duality.pdf>。需要准确地说：PDF 标题页本身没有署名，作者归属来自作者个人站点的演讲条目、同一文件的下载链接以及逐项一致的 PDF 元数据（页数、标题、Keynote 工具、创建时间），属于作者主页证据而非 PDF 内署名。站点副本的 SHA-256 为 `29f8cf23adf80d92d1d7ad5435f1710c01235678e8da18dd5bbf4bd330d0ff25`，39 页，创建日期 2021-04-30；原讲义第 37–39 页是报告者列出的阅读清单，不作为图版使用，也不当作一手文献来源。原始 39 页 PDF 不入库，仓库只保留图版文件、本记录与 hash。

权利归属作者 Elliot Kienzle；本文只在学术引用与教学范围内使用，图注和本附录标明作者、报告场合与来源，不主张对原图的版权。若作者或权利人通知撤下，立即从 Markdown、PDF 与仓库 `assets` 中移除对应图版，并改用文字描述。图版只作为示意与学习导图，不是严格定理，也不能当作定理来源；需要精确陈述时以正文与原始论文为准。当前仓库中的图版副本位于 `papers/PHYS-GLC-SURVEY/assets/`（内有 `glp-01.jpg` 至 `glp-39.jpg`，共 39 个文件）以及 `datasets/encyclopedia/assets/`（同样 39 个文件）；资产目录保留 39 个 JPG 是完整备份，但正文与 `figure_map.tsv` 只使用 glp-01 至 glp-36 共 36 张，glp-37 至 glp-39 对应原讲义第 37–39 页的阅读清单，仅留档、不进入正文，也不在附录 E.2 的 36 张索引中。`figure_map.tsv` 与正文引用的 `../assets/glp-XX.jpg` 按合稿后的百科页面目录解析。

使用上还有一个常被忽略的细节：图版文件是经用户提供的 39 页 PDF 逐页导出的 JPG，文件名 glp-01 至 glp-39 按原讲义页序编号，而不是按章节图号命名。因此正文引用必须通过 `figure_map.tsv` 把「图 X-Y」和「glp-NN.jpg」对上；离开映射直接按图号找文件号会错位，尤其第 19 页的图 7-1 对应 glp-19，而第 20 页的图 6-2 对应 glp-20。图版文件名与图号不一致是正常设计，不是缺失或错配。

### E.2 图版总表（36 张，按原讲义页序）

| 图号 | 原讲义页 | 所在章节 | 文件路径 | 内容说明 |
|---|---:|---|---|---|
| 图 0-1 | 1 | Front | `../assets/glp-01.jpg` | 封面：Higgs bundles、Mirror symmetry、Geometric Langlands 三个关键词的标题页 |
| 图 1-1 | 2 | §1 | `../assets/glp-02.jpg` | 几何 Langlands 的算术/自守/Weil「罗塞塔石碑」与 Hecke 特征层示意 |
| 图 2-1 | 3 | §2 | `../assets/glp-03.jpg` | S-对偶：主 G-丛、$\mathcal N=4$ 场内容、复耦合 $\tau$ 与 $(G,\tau)\leftrightarrow({}^LG,1/\tau)$ 的物理图像（手绘图写 $1/\tau$，仅适用于单边群；一般群为 $-1/(n_g\tau)$） |
| 图 3-1 | 4 | §3 | `../assets/glp-04.jpg` | 紧化 $M=\Sigma\times C$：四维理论降为 $\Sigma$ 上的二维模型 |
| 图 3-2 | 5 | §3 | `../assets/glp-05.jpg` | 紧化平方和作用量与 $S_C=0$ 局域化示意 |
| 图 4-1 | 6 | §4 | `../assets/glp-06.jpg` | Hitchin 方程 $F_A-\phi\wedge\phi=0$、$D\phi=D*\phi=0$ 与 Hitchin 模空间 |
| 图 4-2 | 7 | §4 | `../assets/glp-07.jpg` | 超凯勒结构：三个复结构 $I,J,K$ 与 $\mathbb{CP}^1$ 复结构族 |
| 图 4-3 | 8 | §4 | `../assets/glp-08.jpg` | 辛作用、矩映射与辛商 |
| 图 4-4 | 9 | §4 | `../assets/glp-09.jpg` | 超凯勒商与 $T^*\mathcal A$（$P\to C$）示意 |
| 图 4-5 | 10 | §4 | `../assets/glp-10.jpg` | 非阿贝尔 Hodge 对应：de Rham / Dolbeault 与 $J$、$I$ 复结构 |
| 图 4-6 | 11 | §4 | `../assets/glp-11.jpg` | 稳定性：flat 稳定（不可约和乐）与 Higgs 半稳定/斜率判据 |
| 图 4-7 | 12 | §4 | `../assets/glp-12.jpg` | 谱曲线与谱数据：$\det(\phi-\lambda)=0$ 与覆盖 $\tilde C\to C$ |
| 图 4-8 | 13 | §4 | `../assets/glp-13.jpg` | Hitchin 纤维化：Lagrangian/Abel 纤维、判别式轨迹与可积系统 |
| 图 4-9 | 14 | §4 | `../assets/glp-14.jpg` | Langlands 对偶 Hitchin 模空间与对偶纤维（Chevalley 对偶） |
| 图 5-1 | 15 | §5 | `../assets/glp-15.jpg` | T-对偶与对偶 Abel 簇 |
| 图 5-2 | 16 | §5 | `../assets/glp-16.jpg` | SYZ 镜像对称与特殊 Lagrangian 环面纤维 |
| 图 5-3 | 17 | §5 | `../assets/glp-17.jpg` | S-对偶到镜像对称的路线延续：Hitchin 方程、非阿贝尔 Hodge、T-对偶与范畴 |
| 图 6-1 | 18 | §6 | `../assets/glp-18.jpg` | D-brane 的双关标题页，引入膜语言 |
| 图 7-1 | 19 | §7 | `../assets/glp-19.jpg` | 范畴化几何 Langlands：平坦 ${}^LG$ 丛的层与 $\operatorname{Bun}_G$ 上 D-模的等价 |
| 图 6-2 | 20 | §6 | `../assets/glp-20.jpg` | 拓扑场论与边界条件：TQFT 给边界条件范畴 |
| 图 6-3 | 21 | §6 | `../assets/glp-21.jpg` | D-膜、开弦与 Chan–Paton 自由度 |
| 图 6-4 | 22 | §6 | `../assets/glp-22.jpg` | 开弦与膜范畴：$\operatorname{Hom}(B,B')$ 是开弦 Hilbert 空间 |
| 图 6-5 | 23 | §6 | `../assets/glp-23.jpg` | B-膜与凝聚层/导出范畴 |
| 图 6-6 | 24 | §6 | `../assets/glp-24.jpg` | A-膜与 Fukaya 范畴 |
| 图 5-4 | 25 | §5 | `../assets/glp-25.jpg` | 同调镜像对称：B-膜与 A-膜（SYZ 图像） |
| 图 5-5 | 26 | §5 | `../assets/glp-26.jpg` | 特化到 Hitchin 模空间：A/B-膜、$\operatorname{Bun}_G$ 与几何 Langlands 的三角关系 |
| 图 6-7 | 27 | §6 | `../assets/glp-27.jpg` | Wilson 线算子：平行移动与表示标记 |
| 图 6-8 | 28 | §6 | `../assets/glp-28.jpg` | 't Hooft 线算子：Dirac 单极子/单极世界线与磁荷 |
| 图 6-9 | 29 | §6 | `../assets/glp-29.jpg` | 线算子上的 S-对偶：Wilson 与 't Hooft 互换 |
| 图 6-10 | 30 | §6 | `../assets/glp-30.jpg` | 线算子作为作用于边界条件的函子 |
| 图 6-11 | 31 | §6 | `../assets/glp-31.jpg` | 本征膜定义：$\mathcal L B\simeq B\otimes V$ |
| 图 6-12 | 32 | §6 | `../assets/glp-32.jpg` | 电本征膜与 Wilson 算子的作用 |
| 图 6-13 | 33 | §6 | `../assets/glp-33.jpg` | 磁本征膜与 Hecke 特征层 |
| 图 7-2 | 34 | §7 | `../assets/glp-34.jpg` | 典范余各向同性膜（c.c. 膜） |
| 图 7-3 | 35 | §7 | `../assets/glp-35.jpg` | 开弦代数 $\operatorname{Hom}(B_{cc},B_{cc})$ 与 D-模 |
| 图 7-4 | 36 | §7 | `../assets/glp-36.jpg` | 平坦 ${}^LG$ 丛、电/磁本征膜与 Hecke 特征层 |

按章节统计，36 张图版分布为：Front 1 张（图 0-1），§1 1 张，§2 1 张，§3 2 张，§4 9 张，§5 5 张，§6 13 张，§7 4 张，合计 36 张。§4 与 §6 占去大半不是偶然：Hitchin 模空间（连同超凯勒结构、谱曲线与纤维化）和膜/线算子正是这条物理路线的两个技术重心；§7 的四张图把范畴化、c.c. 膜、开弦代数与 Hecke 特征层压成最短的收束。图 3-1、3-2 虽然只有两张，却承担了从四维到二维的降维说明；图 7-1 虽然页码在第 19 页，却属于 §7 的范畴化讨论，正文把它放在 §7 而不放在 §6。

索引按原讲义页序（第 1–36 页）列出，因此图 7-1 会出现在图 6-1 与图 6-2 之间；这是原讲义的页序，不是正文章节的顺序。正文的图号分配以 `figure_map.tsv` 的 chapter 列为准：第 19 页的图 7-1 在 §7 使用，第 20–24 页的图 6-2 至 6-6 仍在 §6。读者查图时应先看「图号—原讲义页—所在章节」三列，不要按图号数字的大小去猜页序；同样，图 5-4、5-5 排在原讲义第 25、26 页，位于 §6 的图版之后，但在正文章节里属于 §5。

### E.3 图中的简化与使用边界

这些图的价值在于把一条很长的逻辑链压缩成可以一眼记住的图像，代价是每一步都被画成了比实际更平整、更有限维的对象。最典型的简化有五类。第一，图 1-1 把 Weil 均匀化与 $\operatorname{Bun}_G$ 并置，写成近乎 $\Gamma\backslash G/K\leftrightarrow\operatorname{Bun}_G$ 的双向箭头；对非阿贝尔 $G$，$\operatorname{Bun}_G$ 是模叠且有复杂自同构，精确对象是 D-模的范畴，不能把两边字面等同〔F09 §2 p.7；W08 §6 pp.11–12〕。

第二，图 4-1、4-4、4-6 把 Hitchin 模空间画成光滑的有限维空间（图 4-4 的示意对象为 $T^*\mathcal A$，$P\to C$）；$T^*\operatorname{Bun}_G$ 出现在图 4-5、7-2、7-3 的示意中。实际上 $\mathcal M_H(G,C)$ 有奇点且非紧，只在开集上可与 $T^*\operatorname{Bun}_G$ 的光滑部分比较，遇到奇点必须回到四维规范理论〔W08 §6 pp.11–12；W15 §2.1 p.3〕。第三，图 5-2 把 SYZ 镜像对称写成带有「Conjecture」字样的图像；同调镜像对称与 SYZ 是数学纲领和物理推导，不是一条已证定理，正文不会把它当作证明使用〔KW06 §5；W08 §2–§3〕。

第四，图 6-7 至 6-13 对线算子、本征膜与膜类型的标注是示意性的；KW06 自身在膜类型上有源内冲突：p.77 的文字与 Table 2 不一致，p.184、p.198 把磁本征膜/F 型膜标成 $(A,B,A)$，p.207 又说 c.c. 膜及其镜像都是 $(A,B,A)$（同页 $(B,A,A)$ 的 Hitchin 纤维是零维膜的镜像，不是 c.c. 膜的镜像），与 Table 2 冲突；p.125 明确说 F 型是 $(B,A,A)$，是本文约定的一致证据。本文统一采用 c.c. 膜 $(A,B,A)$、磁本征膜/F 型膜 $(B,A,A)$ 的约定，并在易错点中要求读者回原文核对〔KW06 §5.3 p.71 Table 2；KW06 §9 p.125；KW06 §12 p.207〕。

第五，图 7-1 把范畴化几何 Langlands 画成两个范畴的等价；这是 2006–2009 年的物理预言与数学猜想图像，2024 年证明只覆盖特征 0、处处非分歧的全局情形，且 de Rham/Betti/étale 三版本等价，不能把图上的箭头当成对全部情形的定理〔SCHOLZE1252 §2 Theorem 2.11 p.18；SCHOLZE1252 §1 Remark 1.9〕。

此外，图 6-11「本征膜」定义旁边的 $\mathcal L B\simeq B\otimes V$ 中，$V$ 是向量空间或局部系统，不是标量本征值；图 6-12 与 6-13 分别对应电本征膜与磁本征膜，二者住在对偶的两侧，不可交换。图 7-4 把平坦 ${}^LG$ 丛、电本征膜、磁本征膜与 Hecke 特征层画成一个循环，是为了显示物理对象与数学对象的对应关系，不是声称任意一层都有唯一对应。讲解这些图时，正文会先给图号，再说明图中的符号和逻辑链；图注不代替正文。

还有两类容易被忽略的简化。其一是图 4-5 把 de Rham 与 Dolbeault 用 $J$、$I$ 两个复结构并置，说明它们是同一个实流形上的两个复结构；这是数学上的非阿贝尔 Hodge 对应结果，不是把同一个复结构随意改名（Betti 是更拓扑的一层表述，见 §4.4，不在图 4-5 上）。物理侧使用哪一个复结构做 A/B-模型，取决于扭化参数 $\Psi$ 的取值，读图时要把复结构与模型类型分开。其二是图 6-1 至 6-6 把膜范畴画成开弦 Hilbert 空间与凝聚层/Fukaya 范畴的对应，这在数学上需要适当的导出范畴与稳定性条件；讲义只给出直观，具体定义、奇点条件与范畴版本必须回到 W15、K10 或原始文献。

### E.4 如何按图学习：从第 2 页到第 36 页的十步路线

这十步不是十个孤立知识点，而是一条「先看总体地图、再看降维与几何、最后看膜与范畴」的路线。每一步都标出原讲义页和图号，并提示应回读的正文小节；遇到公式或符号不清楚时，回正文对应页核对，而不是在图上猜。

1. **先建立地图（第 2 页，图 1-1）。** 看清 Whittle/Weil 三栏的算术侧、自守侧与几何侧，记住 Hecke 特征层在中间；再对照 §1.2 的精确表述，知道「罗塞塔石碑」是类比而非定理。
2. **找到物理起点（第 3 页，图 2-1）。** 认清 $(G,\tau)\leftrightarrow({}^LG,1/\tau)$ 是 S-对偶猜想（手绘图写 $1/\tau$，仅适用于单边群；一般群为 $-1/(n_g\tau)$），确认 ${}^LG$ 是 Langlands/GNO 对偶群；回顾 §2 的场内容与 $\tau$ 定义。
3. **看维数下降（第 4–5 页，图 3-1、3-2）。** 紧化 $M=\Sigma\times C$ 后，$\Sigma$ 上的二维模型以 $\mathcal M_H(G,C)$ 为靶；注意低能近似与「部分拓扑场论」的限制，对应 §3–§4。
4. **认识 Hitchin 方程与超凯勒结构（第 6–9 页，图 4-1 至 4-4）。** 把 Hitchin 方程、三个复结构与辛商/超凯勒商连起来；不要把 $T^*\operatorname{Bun}$ 的示意当成全局等同，回到 §4。
5. **补上非阿贝尔 Hodge、稳定性与谱曲线（第 10–12 页，图 4-5 至 4-7）。** 记住图 4-5 只画 de Rham（复结构 $J$）与 Dolbeault（复结构 $I$）的并置，Betti 观点不在图上（见 §4.4），第三个复结构 $K=IJ$ 见超凯勒结构（图 4-2、4-4）；图 4-6 是稳定性、图 4-7 是谱曲线，谱曲线是 Hitchin 纤维化的数据；读 §4 时同步看定义。
6. **看对偶 Hitchin 模空间（第 13–14 页，图 4-8、4-9）。** 一般 Hitchin 纤维是对偶 Abel 簇，这是数学事实；而 S-对偶把两套 Hitchin 模空间变成镜像对称，是物理推导，对应 §5。
7. **分清 T-对偶、SYZ 与 S-对偶（第 15–17 页，图 5-1 至 5-3）。** 先掌握对偶 Abel 簇，再看特殊 Lagrangian 环面纤维，最后看 S-对偶如何把 B-模型与 A-模型接上；把 SYZ 标为纲领/猜想。
8. **进入膜与线算子（第 18、20–24 页，图 6-1 至 6-6）。** 由 TQFT 边界条件范畴进入 D-膜，理解开弦代数、B-膜=凝聚层、A-膜=Fukaya 范畴；对应 §6 前半。
9. **把 Wilson、't Hooft 与本征膜串起来（第 27–33 页，图 6-7 至 6-13）。** 看清线算子作用于膜、电/磁本征膜的定义，以及 't Hooft 作用对应 Hecke 作用；注意膜类型约定的原文冲突，对应 §6 后半与 §8。
10. **收束到 c.c. 膜、D-模与几何 Langlands（第 19、34–36 页，图 7-1 至 7-4）。** 先用图 7-1 看范畴化对应的全貌，再用图 7-2 的 c.c. 膜与图 7-3 的开弦代数理解 $\operatorname{Hom}(B_{cc},B)$ 如何成为 D-模，最后用图 7-4 把 Hecke 特征层接到平坦 ${}^LG$ 丛；对应 §7。读完后回到附录 F 的分级表，检查哪些是物理推导、哪些是数学定理。

第 37–39 页的参考文献是报告者的阅读清单，其中有些条目并非论文的正式书目信息；学习路线只使用第 1–36 页图版，正文与原始论文始终优先。按这条路线走完后，读者应能不看讲义复述四件事：Hitchin 方程如何从四维紧化出现，S-对偶为什么变成两个 Hitchin 模空间之间的镜像，Wilson/'t Hooft 线算子如何作用于膜，以及 c.c. 膜的开弦代数为什么给出 $\operatorname{Bun}_G$ 上的 D-模。若其中任一条只能背出图注而说不出假设与出处，说明还停留在示意图层面，应回到对应章节与原始文献核对。

## 附录 F 断言分级、核对记录与易错索引

本附录给全稿一个可核查的底账：哪些结论是数学定理，哪些只是物理推导，哪些仍是猜想；哪些错误已经发现、哪些审校项已由两轮独立审校与复验关闭；以及读者最容易记错的十个地方。断言分级沿用 `STYLE.md` 的四类：数学定理、物理推导、猜想/未决，必要时另有史实与编者按；分类不是为了给作者贴标签，而是提醒读者不要把物理图像误当证明。

### F.1 关键主题断言分级表

| 关键主题 | 本文结论 | 类型 | 主要出处 |
|---|---|---|---|
| GNO 对偶与 ${}^LG$ | 电、磁荷格与根数据互换，Langlands 对偶群是同一群论事实 | 数学事实/定理 | 〔KW06 §1 pp.2–3；F09 §1 p.5〕 |
| Atiyah 1977 口头观察 | 指出 GNO 的磁规范群即 Langlands 对偶群，但未写成论文 | 史实/一手回忆 | 〔W21 slide 6；KW06 §1 p.3〕 |
| Montonen–Olive 与 4d S-对偶 | $(G,\tau)\leftrightarrow({}^LG,-1/(n_g\tau))$ 是物理对偶，有 BPS/弦论支持但非数学定理 | 物理推导/猜想 | 〔KW06 §2.2 pp.11–16；F09 §0 p.2〕 |
| KW06 的 GL 扭化与 $\Psi$ | 扭化族真正依赖典范参数 $\Psi$，关键步骤是物理推导 | 物理推导 | 〔KW06 §3；KW06 §1 pp.4–5〕 |
| 在 $C$ 上紧化 | 得到以 $\mathcal M_H(G,C)$ 为靶的二维模型 | 物理推导 | 〔KW06 §4；W08 §2〕 |
| S-对偶与镜像对称 | $G$ 侧的 B-模型与 ${}^LG$ 侧的 A-模型互为镜像 | 物理推导 | 〔KW06 §5；W08 §2–§3〕 |
| Hitchin 纤维 | 一般纤维是 Abel 簇，对偶纤维为对偶 Abel 簇；Hitchin 系统完全可积 | 数学定理 | 〔W08 §3；F09 §5.1–§5.2〕 |
| KW06 膜型冲突（源内） | p.125 明确 F 型 $(B,A,A)$，与本文约定一致；冲突处为 p.77（与 Table 2 不一致）、p.184 与 p.198（把磁本征膜/F 型标成 $(A,B,A)$）、p.207（说 c.c. 膜及其镜像都是 $(A,B,A)$，与 Table 2 冲突；同页 $(B,A,A)$ 的 Hitchin 纤维是零维膜镜像，不是 c.c. 膜镜像） | 源内冲突 | 〔KW06 §5.3 p.71 Table 2；KW06 §9 p.125；KW06 §12 p.207〕 |
| W15 本征膜侧别冲突（源内） | §1 p.2 与 §4.2 pp.37–39 采用电在 $\mathcal M_H({}^LG)$、磁在 $\mathcal M_H(G)$；§5.1 p.54 却写 electric zero-branes on $\mathcal M_H(G)$、对偶在 $\mathcal M_H({}^LG)$，§5.2 p.56 又把 F 说成 $\mathcal M_H({}^LG)$ 的复 Lagrangian；本文采用 §1/§4.2 | 源内冲突 | 〔W15 §1 p.2；W15 §4.2 pp.37–39；W15 §5.1 p.54；W15 §5.2 p.56〕 |
| 线算子、本征膜与 Hecke | 't Hooft 作用对应 Hecke 作用；c.c. 膜开弦给出 $\operatorname{Bun}_G$ 上 D-模 | 物理推导（竖边未严格化） | 〔KW06 §6、§9、§11；F09 §5.3 p.19〕 |
| 量子 Langlands 与六维 | K08 的量子参数为纯虚数；W09-6D 给出六维 $(2,0)$ 起源图像 | 物理推导/猜想 | 〔K08QGL §1；W09-6D §1–§5〕 |
| 2021 analytic form | Hitchin Hamiltonians 与 Hecke 算符可看作 Hilbert 空间上的算符 | 物理构造/期望 | 〔GW21 §1；G21 §1〕 |
| 2024 年几何 Langlands 证明 | 特征 0、处处非分歧、全局、范畴化 GLC 已证；de Rham/Betti/étale 三种版本等价 | 数学定理（独立于物理） | 〔GLC1–GLC5；SCHOLZE1252 §2 Theorem 2.11 p.18〕 |
| 特征的边界与未决 | 正特征只有部分结果；整体分歧未证；数域不适用此路线 | 数学定理的边界/未决 | 〔GR25；SCHOLZE1252 §2 Theorem 2.12 p.18；SCHOLZE1252 §1 Remark 1.9〕 |
| 替代路线（纽结、世界面） | T07/T11 是物理上的平行/替代诠释，不是 GLC 的数学证明 | 物理构造/猜想 | 〔T07 §1；T11 §1〕 |

这张表应这样用：先看「类型」一列，再看「主要出处」；物理推导可以通过一致性检验与可计算预言获得高度可信，但它不会因为「在物理上成立」就自动成为数学定理。表中最容易误读的是线算子/本征膜一行与 2024 年证明一行：前者是 KW06 与 F09 都承认尚未在数学上严格化的竖边，后者是独立数学路线，两条之间没有逻辑推导关系。另需注意，某些条目（如 Hitchin 纤维）本身是数学定理，但「它与镜像对称或几何 Langlands 的关系」仍是物理推导或猜想；不要因为一半是定理就把整个复合陈述升级为定理。表中也有意保留「物理推导/猜想」与「数学定理的边界/未决」两行，提醒读者 2024 年证明不是终点。

### F.2 十个必须记住的易错点

下面十点按「最常被误写、又最容易在审校时被抓住」排序；每一点给出应采用的准确说法；若正文其他章节出现相反表述，以本附录与原始文献页码为准。

1. **把 KW06 的物理推导当作 GLC 证明。** KW06 是物理推导与预言；2024 年 Gaitsgory–Raskin 等的证明走代数几何/导出代数几何路线，逻辑独立。准确说法是对象与结构对得上，不是「五部曲验证了 KW06 的每一步」。Frenkel 2009 也明确说 A-膜到 D-模的竖边尚未在数学上严格化〔F09 §5.3 p.19〕。
2. **把 S-对偶当成已证数学定理。** Montonen–Olive 与 4d $\mathcal N=4$ 的 S-对偶是物理对偶，有强证据但无数学证明；凡依赖它的结论都只是物理推导〔KW06 §2.2 pp.11–16〕。特别地，对偶式中的 lacing 数 $n_g$ 只在非单边群出现，$SU(N)$ 与 $PSU(N)$ 的整体形式差异不能省略。
3. **把 $\mathcal M_H(G,C)$ 等同于 $T^*\operatorname{Bun}_G$。** 只在开集光滑部分有启发式/辛几何比较；$\mathcal M_H$ 有奇点、非紧，$\operatorname{Bun}_G$ 是叠，奇点处必须回四维理论〔W08 §6 pp.11–12〕。若文章要写严格陈述，须限定在稳定丛的开集并说明奇点与叠结构；W15 §2.1 p.3 的脚注也强调完整描述始终是四维理论。
4. **把典范参数 $\Psi$ 与复耦合 $\tau$ 混同。** $\Psi$ 是 GL 扭化族的真正参数；S-对偶在 $\Psi$ 上作 Möbius 作用，而 $t$ 与 $\tau$ 的变换要在固定规范下计算；不要写 $\Psi=\tau$。检查时先核 $\Psi$ 的定义，再看特殊值：$t=\pm i$ 时 $\Psi=\infty$ 且与 $\tau$ 无关，$t=\pm1$ 时 $\Psi=\operatorname{Re}\tau$（以〔KW06 §3〕的约定为准）。
5. **KW06 的膜类型记法不统一，p.125 不是冲突处。** p.125 明确说磁本征膜/F 型膜为 $(B,A,A)$，与本文约定一致，应作为一致证据引用〔KW06 §9 p.125〕。冲突处在 p.77（文字说 $(A,B,A)$ 送到「同型」，与 Table 2 的 $(A,B,A)\to(A,A,B)$ 不一致）、p.184 与 p.198（把磁本征膜/F 型标成 $(A,B,A)$），以及 p.207（说 c.c. 膜及其镜像都是 $(A,B,A)$，与 Table 2 冲突；同页 $(B,A,A)$ 的 Hitchin 纤维是零维膜的镜像，不是 c.c. 膜的镜像）。本文采用 c.c. 膜 $(A,B,A)$、磁本征膜/F 型膜 $(B,A,A)$，并在用到时注明上述源内冲突〔KW06 §5.3 p.71 Table 2；KW06 §12 p.207〕。引用 F 型膜时写清 $(B,A,A)$ 与出处，不要把 p.184/p.198 的标注当成唯一约定。
6. **电本征膜与磁本征膜住错模空间；W15 自身也有侧别冲突。** 电本征膜对应 $\mathcal M_H({}^LG,C)$ 一侧（零维/平坦 ${}^LG$ 丛），磁本征膜在 $\mathcal M_H(G,C)$ 的 Hitchin 纤维上；$V$ 是向量空间/局部系统，不是标量本征值。两者一旦互换，§7 的 c.c. 膜—D-模论证方向就会整体错位；可用 $G=U(1)$ 的 Picard/Jacobian 情形核对哪一侧是 $\operatorname{Bun}_G$、哪一侧是平坦 ${}^LG$ 丛。W15 自身在侧别上前后不一致：§1 p.2 与 §4.2 pp.37–39 采用「电在 $\mathcal M_H({}^LG,C)$、磁在 $\mathcal M_H(G,C)$」，但 §5.1 p.54 却写 electric zero-branes on $\mathcal M_H(G,C)$、对偶膜在 $\mathcal M_H({}^LG,C)$，§5.2 p.56 又把 $F$ 说成 $\mathcal M_H({}^LG,C)$ 的复 Lagrangian；本文采用 §1/§4.2 的约定，引用 §5 的直接计算时只采用其纤维上的 't Hooft 作用计算，不采用 §5.1–§5.2 的侧别措辞〔W15 §1 p.2；W15 §4.2 pp.37–39；W15 §5.1 p.54；W15 §5.2 p.56〕。
7. **把 2024 年证明说成「全部 Langlands」或只用 de Rham。** 证明只覆盖特征 0、处处非分歧、全局、范畴化情形，且 de Rham/Betti/étale 三版本都成立；正特征只有部分结果，分歧与数域情形未覆盖，严格陈述要用 $\operatorname{IndCoh}_{\mathrm{Nilp}}$ 而非普通 $\operatorname{QCoh}$。证明主体先在 de Rham 设定完成，Betti 与 étale 通过等价得到；经典群与 $GL_n$ 还依赖 GLC IV 的归约与 ambidexterity，不能压缩成一句口号。
8. **把工程 README 的旧页码说明当作换算依据。** 页码换算不要照抄工程 README，而应以实测与 `PAGE_RULES.md` 为准：W15 是 PDF=印刷+2（印刷1–77），KSV10 是 PDF=印刷+1（印刷1–60），G16 是 PDF=印刷+3；KW06 的 arXiv 注释「225 pp」与 W15、G21 的 arXiv 注释页数均过时。引用前先查实测表；arXiv 注释页数也不能直接当印刷页。
9. **元数据张冠李戴。** T11 的工程 README 把它写成 2024 年 arXiv:2408.13879，实际是 1111.0691v3（2011/2013）；KS07 是 Kapustin–Saulina，不是 Witten 独著；`datasets/gw06` 的 gw 是 Gukov–Witten，不是 Gaiotto–Witten；GLC3 的作者是 arXiv 所列 7 人，不是工程 README 的 4 人。作者字段以 arXiv 与 `sources.tsv` 为准，不以工程目录名或历史任务书为准；遇到缩写先确认是哪两位作者。
10. **把 Kienzle 讲义当成 W21 或定理来源。** 图版作者是 Elliot Kienzle，2021 年春 UMD RIT in Geometry and Physics 的手绘讲义（PDF 标题页无署名，据作者个人站点确认），与 Witten 2021 年 INI 演讲 W21 是两套材料；图中方程、模空间和膜类型有示意性简化，不能当定理。引用图版时写图号与原讲义页，不写「W21 第 N 页」；报告场合为 UMD RIT Spring 2021，PDF 创建日期 2021-04-30。

### F.3 审校与核对记录

下表汇总本文截至 2026-12-15 的核对与两轮独立审校结论；逐条问题编号、证据页与处置记录见 `工程文件/REVIEW_ROUND1.md`、`工程文件/REVIEW_ROUND2.md` 与 `工程文件/DELIVERY.md`。

| 日期 | 检查范围 | 结果 | 遗留/说明 |
|---|---|---|---|
| 2026-12-15 | 底账、文献与路径（35 条主表 + 6 条仓内补充 + 3 条外部补充 + 1 条图版底本） | 主表 35 条与 `sources.tsv` 一致，F.5 共 45 条；仓库路径、图版文件（glp-01–glp-36）与 E.2 索引核对通过 | 无 |
| 2026-12-15 | 第一轮独立审校（`REVIEW_ROUND1.md`：R1-001–R1-030） | 29 项关闭；R1-011 经源 PDF 复核为误报关闭（K08QGL 公式 (1) 在印刷 p.2，05 章保持 `§1 (1) p.2`）；R1-015 按「35 主表 + 6 条仓内补充 + 3 条外部补充 + 1 条额外允许（CL23）」的引用允许集口径关闭；R1-024/R1-026 按较弱表述与源内冲突登记关闭；R1-028 由 `FIG_AUDIT.md` 覆盖 | 无 |
| 2026-12-15 | 机械审计与图版审计（`AUDIT_MECHANICAL.md`：B-01–B-10、M-01–M-05、m-01–m-05；`FIG_AUDIT.md`：I-1/I-2、M-1–M-7 与 4 条附带说明） | 上述 B-01–B-10、M-01–M-05、m-01–m-05 全部关闭；I-1/I-2、M-1–M-7 与 4 条附带说明全部关闭；36 张图版与 `figure_map.tsv`、E.2 索引一致 | 无 |
| 2026-12-15 | 第二轮独立复验与修订（`REVIEW_ROUND2.md`：R2-01–R2-06） | 复验未发现新的 blocker；新发现 R2-01（major，归属错误）与 R2-02–R2-06（minor）；R2-01–R2-06 已由修订组关闭 | 无未关闭 blocker/major |
| 2026-12-15 | 源内冲突登记（KW06 膜型、W15 侧别、T11 书目等） | 冲突处、采用约定与登记位置见 F.1、F.2 与各章核对表；正文与附录表述一致 | 无 |
| 2026-12-15 | 引用、编号与源结构 | 未知简称 0、越界印刷页 0；附录 A–F 连续，D.1–D.10、D.7.1/D.7.2 与 06 章末核对表编号正确；源结构检查 0 issue | 无 |
| 2026-12-15 | 仓库 GL 工程分类口径（81/83）与交付存档 | 文档口径 81 部、`_meta/gl_taxonomy.json` 实收 83 条，差异逐条登记（见 D.8）；两轮审校与交付记录存档于 `工程文件/REVIEW_ROUND1.md`、`工程文件/REVIEW_ROUND2.md`、`工程文件/DELIVERY.md` | 差异不据此重排工程；后续版本按 F.4 勘误渠道更新 |


### F.4 版本、范围、版权与勘误声明

本文为 PHYS-GLC-SURVEY 的 **v1.0**，覆盖截至 **2026 年 12 月**可核实的公开文献与仓库译本状态；文献检索和仓库审计日期为 2026-12-15。本文不声称覆盖 2026 年 12 月以后的新进展，也不声称穷尽所有 Langlands 相关文献：2024 年证明五部曲、2025 年正特征部分结果与 2026 年两份范围综述是当前的主要状态，后续版本在 arXiv 上仍可能修订；仓库 `sources.tsv` 的 35 条与 81 部 GL 工程分类（文档口径；`_meta/gl_taxonomy.json` 实收 83 条，见 D.8 与 F.3）也都只是本工程审计时点的快照。正文标题为《规范场论与几何 Langlands 纲领：物理进路综述》，交付文件名与工程口径作「物理综述」，两者指同一文本。

版权与撤下声明分两层。第一，手绘讲义图版（第 1–39 页，本文使用第 1–36 页）版权归作者 Elliot Kienzle 所有；本文按学术引用与教学用途使用，标明作者、报告场合与来源，不主张对原图的版权；作者或权利人通知撤下时，立即从 Markdown、PDF 与仓库 `assets` 中移除对应图版并改用文字描述。第二，仓库中的其他中文译本、资料卡与工程文档的权利与发布状态，以其各自 README、`RELEASE_REGISTER.csv`、仓库 `LICENSE` 与 `COMPLIANCE.md` 为准；本文不代原作者或出版方授权，原文版权归原作者与出版方。文中所有物理推导与数学定理的归属以所引原始文献为准；本文的错误与遗漏由编者负责。

勘误渠道：请在本仓库（<https://gitee.com/supersymmetry-dream-home/shuyi>）的 issue 中提交，或经工程维护者转交编者；提交时请给出页/节、原文与出处、应改为的文字。勘误不静默修改事实；涉及页码、版本、图号或署名的更正应同步更新附录 D–F 与工程文件 `PAGE_RULES.md`、`FIGURE_CREDITS.md`，并在下一版附录 F 的核对记录中留痕。

对二次引用与课程使用的建议：引用本文的物理推导时，请同时给出原始论文的节/页，不要把本附录的分级表当成新的权威来源；复制图版用于教学时，请保留作者姓名、报告场合、站点链接与本文的图号；若发现图注与图像内容不符，优先核对 `figure_map.tsv` 与原讲义页，再检查正文的图号引用。

### F.5 完整参考文献表

下表按第一作者姓氏字母排序，简称加粗；中文题名见附录 D 各表，此处只给英文题名、arXiv/期刊与仓库路径。标「补」者不在 `sources.tsv` 主表，共 6 条：GR25、GW21b、Zhu25、W11、W14、MW13（其中 W11、W14、MW13 为补充简称）；标「外」者不在仓库，共 3 条：GT24、AFO25、BZN16；另有图版底本 Kienzle 1 条。其余 35 条与 `sources.tsv` 一致；全表 45 条 = 35 条主表 + 6 条仓内补充 + 3 条外部补充 + 1 条图版底本。GLC I–V 的作者名单与版本以 arXiv 为准（GLC3 为 7 人，GLC2 为 9 人，GLC4 为 8 人）；Scholze 的 Bourbaki 报告无 arXiv 号，Ben-Zvi 的 AMS CEB 2026 综述有 arXiv:2605.23167。阅读参考文献表时请记住三条：第一，arXiv 版本与期刊版本可能页数不同，本文引用以 `PAGE_RULES.md` 锁定的 arXiv 版本为准；第二，仓库路径只是搬运中文资料的入口，不是原文版本证明；第三，标「外」的条目本仓库没有译本，引用时直接给 arXiv/期刊出处，不要伪造仓库路径。

1. **AFO25** Aganagic, Frenkel, Okounkov (2025). *Two-parameter Langlands Correspondence*. arXiv:2510.20948. ICBS 2025 Proceedings (to appear).（外）
2. **GLC2** Arinkin, Beraldo, Campbell, Chen, Færgeman, Gaitsgory, Lin, Raskin, Rozenblyum (2024). *Proof of the geometric Langlands conjecture II: Kac-Moody localization and the FLE*. arXiv:2405.03648v3. 仓库：`08_source_code/SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE`.
3. **GLC4** Arinkin, Beraldo, Chen, Færgeman, Gaitsgory, Lin, Raskin, Rozenblyum (2024). *Proof of the geometric Langlands conjecture IV: ambidexterity*. arXiv:2409.08670. 仓库：`08_source_code/SY02-78_几何Langlands猜想IV_伴随性`.
4. **BENZVI26** Ben-Zvi (2026). *What is the Geometric Langlands Correspondence about?* arXiv:2605.23167v1; AMS Current Events Bulletin 2026. 仓库：`08_source_code/SY02-10_几何朗兰兹对偶是什么？`.
5. **BENZVI21** Ben-Zvi (lectures), Debray (notes) (2021). *M390C Notes: Geometric Langlands*. UT Austin 2021. 仓库：`08_source_code/SY02-48_Ben-Zvi几何Langlands课程讲义`.
6. **BZN16** Ben-Zvi, Nadler (2016). *Betti Geometric Langlands*. arXiv:1606.08523; Proc. Symp. Pure Math. 97.2 (2018) 3–41.（外）
7. **GLC3** Campbell, Chen, Færgeman, Gaitsgory, Lin, Raskin, Rozenblyum (2024). *Proof of the geometric Langlands conjecture III: compatibility with parabolic induction*. arXiv:2409.07051. 仓库：`08_source_code/SY02-77_几何Langlands猜想III_抛物诱导相容性`.
8. **ELLIOTT16** Elliott (2016). *Gauge Theoretic Aspects of the Geometric Langlands Correspondence*. PhD thesis, Northwestern University. 仓库：`08_source_code/SY02-11_Elliott2016几何朗兰兹对应的规范场论面向`.
9. **E24** Etingof (2024). *Mathematical Ideas and Notions of Quantum Field Theory*. arXiv:2409.03117v1. 仓库：`08_source_code/SY03-06_量子场论的数学思想与概念`.
10. **F09** Frenkel (2009). *Gauge Theory and Langlands Duality*. arXiv:0906.2747v1; Séminaire Bourbaki no 1010, Astérisque 332 (2010) 369–403. 仓库：`08_source_code/SY02-51_规范理论与朗兰兹对偶`.
11. **FG20** Frenkel, Gaiotto (2018). *Quantum Langlands dualities of boundary conditions, D-modules, and conformal blocks*. arXiv:1805.00203v2; Commun. Number Theory Phys. 14 (2020) 199–313. 仓库：`08_source_code/SY02-67_边界条件、D-模与共形块的量子 Langlands 对偶（Frenkel–Gaiotto）`.
12. **G16** Gaiotto (2016). *S-duality of boundary conditions and the Geometric Langlands program*. arXiv:1609.09030v2. 仓库：`08_source_code/SY02-61_S对偶边界条件与几何Langlands（Gaiotto）`.
13. **G21** Gaiotto (2021). *Vertex Algebra constructions for (analytic) Geometric Langlands in genus zero*. arXiv:2110.02255v2; JHEP 12 (2024) 139. 仓库：`08_source_code/SY02-63_亏格零解析几何Langlands的顶点代数构造（Gaiotto）`.
14. **GT24** Gaiotto, Teschner (2024). *Quantum Analytic Langlands Correspondence*. arXiv:2402.00494; SciPost Phys. 18, 144 (2025).（外）
15. **GW08B** Gaiotto, Witten (2008). *Supersymmetric Boundary Conditions in N=4 Super Yang-Mills Theory*. arXiv:0804.2902v2; J. Stat. Phys. 135 (2009) 789. 仓库：`08_source_code/SY02-54_超对称边界条件（Gaiotto–Witten）`.
16. **GW08SD** Gaiotto, Witten (2008). *S-Duality of Boundary Conditions In N=4 Super Yang-Mills Theory*. arXiv:0807.3720v1; Adv. Theor. Math. Phys. 13 (2009) 721–896. 仓库：`08_source_code/SY02-130_N4SYM中边界条件的S对偶`.
17. **GW08J** Gaiotto, Witten (2008). *Janus Configurations, Chern-Simons Couplings, And The Theta-Angle In N=4 Super Yang-Mills Theory*. arXiv:0804.2907v1; JHEP 06 (2010) 097. 仓库：`08_source_code/SY02-133_Janus构型Chern-Simons耦合与theta角（Gaiotto-Witten）`.
18. **GW21** Gaiotto, Witten (2021). *Gauge Theory and the Analytic Form of the Geometric Langlands Program*. arXiv:2107.01732v4; Ann. Henri Poincaré 25 (2024) 557–671. 仓库：`08_source_code/SY02-23_规范场论与几何朗兰兹的解析形式`.
19. **GW21b** Gaiotto, Witten (2021). *Probing Quantization Via Branes*. arXiv:2107.12251v2.（补；仓库：`08_source_code/SY05-26_通过膜探测量子化`）
20. **GLC1** Gaitsgory, Raskin (2024). *Proof of the geometric Langlands conjecture I: construction of the functor*. arXiv:2405.03599v3. 仓库：`08_source_code/SY02-35_几何Langlands猜想I_函子的构造`.
21. **GLC5** Gaitsgory, Raskin (2024). *Proof of the geometric Langlands conjecture V: the multiplicity one theorem*. arXiv:2409.09856v3. 仓库：`08_source_code/SY02-79_几何Langlands猜想V_重数一定理`.
22. **GR25** Gaitsgory, Raskin (2025). *Geometric Langlands in positive characteristic from characteristic zero*. arXiv:2508.02237v1.（补；仓库：`08_source_code/SY02-154_GaitsgoryRaskin_正特征几何Langlands从特征零`）
23. **GW06R** Gukov, Witten (2006). *Gauge Theory, Ramification, And The Geometric Langlands Program*. arXiv:hep-th/0612073v2. 仓库：`08_source_code/SY02-06_规范理论、分歧与几何朗兰兹纲领`.
24. **GW08Q** Gukov, Witten (2008). *Branes and Quantization*. arXiv:0809.0305v2; Adv. Theor. Math. Phys. 13 (2009) n.5. 仓库：`08_source_code/SY02-121_膜与量子化（Gukov-Witten）`.
25. **GW08R** Gukov, Witten (2008). *Rigid Surface Operators*. arXiv:0804.1561v1. 仓库：`08_source_code/SY02-122_刚性曲面算子（Gukov-Witten）`.
26. **K08QGL** Kapustin (2008). *A Note on Quantum Geometric Langlands Duality, Gauge Theory, and Quantization of the Moduli Space of Flat Connections*. arXiv:0811.3264v1. 仓库：`08_source_code/SY02-57_量子几何朗兰兹对偶（Kapustin）`.
27. **K10** Kapustin (2010). *Topological Field Theory, Higher Categories, and Their Applications*. arXiv:1004.2307v2; ICM 2010 Proceedings, 2021–2043. 仓库：`08_source_code/SY02-91_拓扑场论高阶范畴及其应用（Kapustin）`.
28. **KS07** Kapustin, Saulina (2007). *The algebra of Wilson-'t Hooft operators*. arXiv:0710.2097v1; Nucl. Phys. B814 (2009) 327–365. 仓库：`08_source_code/SY02-113_Wilson-tHooft算符代数（Kapustin-Saulina）`.
29. **KSV10** Kapustin, Setter, Vyas (2010). *Surface operators in four-dimensional topological gauge theory and Langlands duality*. arXiv:1002.0385v1. 仓库：`08_source_code/SY02-115_四维拓扑规范理论中的曲面算子与Langlands对偶`.
30. **KW06** Kapustin, Witten (2006). *Electric-Magnetic Duality And The Geometric Langlands Program*. arXiv:hep-th/0604151v3; Commun. Num. Theor. Phys. 1 (2007) 1–236. 仓库：`08_source_code/SY02-37_电磁对偶与几何Langlands纲领（Kapustin–Witten）`.
31. **Kienzle lecture** Kienzle (2021). *Higgs bundles, Mirror symmetry, and Geometric Langlands*. UMD RIT in Geometry and Physics, Spring 2021. 站点：<https://chessapig.github.io/talk/kapustin-witten>；PDF：<https://chessapig.github.io/files/presentations/Geometric_Langlands_S_Duality.pdf>.（图版底本，非论文）
32. **MW13** Mazzeo, Witten (2013). *The Nahm Pole Boundary Condition*. arXiv:1311.3167v2（61 PDF 页，印刷 1–60，PDF=印刷+1）. 仓库：`08_source_code/SY02-114_Nahm极点边界条件（Mazzeo-Witten）`.（补；正文 §11 引用）
33. **M24** Moore, Saxena, Singh (2024). *Topological Twisting of 4d N=2 Supersymmetric Field Theories*. arXiv:2411.14396v1. 仓库：`08_source_code/SY02-153_四维N=2超对称场论的拓扑扭曲（Moore-Saxena-Singh）`.
34. **SCHOLZE1252** Scholze (2026). *Geometric Langlands [after Gaitsgory, Raskin, ...]*. Séminaire Bourbaki n°1252, Mars 2026. 仓库：`08_source_code/SY02-45_Scholze布尔巴基1252几何Langlands的证明`.
35. **T07** Tan (2007). *Gauging Spacetime Symmetries on the Worldsheet and the Geometric Langlands Program*. arXiv:0710.5796v5; JHEP 0803 (2008) 033. 仓库：`08_source_code/SY02-126_世界面上的时空对称性规范化与几何Langlands`.
36. **T11** Tan (2011). *Quasi-Topological Gauged Sigma Models, The Geometric Langlands Program, And Knots*. arXiv:1111.0691v3; Adv. Theor. Math. Phys. 19 (2015) 277–450. 仓库：`08_source_code/SY02-129_准拓扑规范sigma模型几何Langlands与纽结`.
37. **W07** Witten (2007). *Gauge Theory And Wild Ramification*. arXiv:0710.0631v1. 仓库：`08_source_code/SY02-116_规范理论与野分歧`.
38. **W08** Witten (2008). *Mirror Symmetry, Hitchin's Equations, And Langlands Duality*. arXiv:0802.0999v1. 仓库：`08_source_code/SY05-25_镜像对称、Hitchin 方程与朗兰兹对偶`（并行本：`08_source_code/SY02-108_镜对称希钦方程与Langlands对偶（Witten）`）.
39. **W09N** Witten (2009). *Geometric Langlands And The Equations Of Nahm And Bogomolny*. arXiv:0905.4795v2. 仓库：`08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）`.
40. **W09-6D** Witten (2009). *Geometric Langlands From Six Dimensions*. arXiv:0905.2720v1. 仓库：`08_source_code/SY02-62_从六维看几何朗兰兹（Witten）`.
41. **W11** Witten (2011). *Khovanov Homology And Gauge Theory*. arXiv:1108.3103v2（18 页）. 仓库：`08_source_code/SY02-102_Khovanov同调与规范理论（Witten）`.（补；正文 §11 引用）
42. **W14** Witten (2014). *Two Lectures On The Jones Polynomial And Khovanov Homology*. arXiv:1401.6996v1（26 页）. 仓库：`08_source_code/SY02-109_Jones多项式与Khovanov同调两讲（Witten）`.（补；正文 §11 引用）
43. **W15** Witten (2015). *More On Gauge Theory And Geometric Langlands*. arXiv:1506.04293v3; Adv. Math. 327 (2018) 624–707. 仓库：`08_source_code/SY03-20_规范理论与几何朗兰兹续谈`.
44. **W21** Witten (2021). *Duality, the Langlands Correspondence, and the Influence of Michael Atiyah*. INI Cambridge, 2021-09-23. 仓库：`papers/WIT-2021-ATIYAH-LANG`.
45. **Zhu25** Zhu (2025). *Arithmetic and Geometric Langlands Program*. arXiv:2504.07502v1.（补；仓库：`08_source_code/SY02-16_算术与几何朗兰兹纲领`）

## 附录 D–F 小结与易错点

1. 附录 D 是导航，不是第二份文献综述：主表严格对应 `sources.tsv` 的 35 条，另有 6 条仓内补充（GR25、GW21b、Zhu25、W11、W14、MW13；其中 W11、W14、MW13 为补充简称）、3 条外部补充与 1 条图版底本，共 45 条参考文献；不要把补充表混入主表计数。
2. 路径、页码、简称都必须回文件系统与原始版本核对：W09-6D 的目录名、W15 与 KSV10 的页码规则、T11 的 arXiv 号、KS07 的作者、GLC3 的作者名单都是已确认的仓库陷阱。
3. 图版共 36 张（glp-01 至 glp-36，原讲义第 1–36 页全部使用），作者为 Elliot Kienzle；PDF 标题页无署名，署名依据作者个人站点与 PDF 元数据；图是示意，不是定理。
4. 全稿最重要的边界仍是 KW06 的物理推导与 2024 年数学证明的逻辑独立；附录 F 的分级表与易错点应和正文各章结论交叉核对。
5. 仓库 GL 工程分类统一按两套口径分别表述：文档分类口径 81 部（数学 56 + 物理 22 + 跨侧 3），当前 `_meta/gl_taxonomy.json` 实收 83 条（数学 58 + 物理 22 + 跨侧 3；差异为 M4 +SY02-131、M6 +SY02-124、M7 SY02-80→81）。差异已逐条登记；本文引用分类统计时按来源分别标明「81 部文档口径」或「83 条 JSON 实录」，不据此重排工程，也不修改分类表。

## 附录 D–F 关键断言核对表

| 断言 | 出处/依据 | 类型 |
|---|---|---|
| `sources.tsv` 有 35 条数据，主表 35 条与之对应 | 工程文件 `sources.tsv`；`SOURCE_INDEX.json` | 机械核对 |
| 仓库中 glp-01 至 glp-36 图版存在，`figure_map.tsv` 有 36 行 | `papers/PHYS-GLC-SURVEY/assets/`、`datasets/encyclopedia/assets/`、`figure_map.tsv` | 机械核对 |
| 手绘讲义作者为 Elliot Kienzle，UMD RIT Spring 2021，39 页，2021-04-30，SHA-256 `29f8cf23adf80d92d1d7ad5435f1710c01235678e8da18dd5bbf4bd330d0ff25` | `FIGURE_CREDITS.md`；作者站点 <https://chessapig.github.io/talk/kapustin-witten> 与同一 PDF 元数据 | 来源记录（作者主页证据） |
| 2024 年证明覆盖特征 0、处处非分歧、全局、范畴化 GLC，de Rham/Betti/étale 等价；正特征仅部分，分歧与数域未覆盖 | 〔GLC1–GLC5；SCHOLZE1252 §2 Theorem 2.11 p.18；SCHOLZE1252 §1 Remark 1.9〕 | 数学定理/边界 |
| KW06 膜型冲突：p.77 与 Table 2 不一致；p.184、p.198 将磁本征膜/F 型标成 $(A,B,A)$；p.207 说 c.c. 膜及其镜像都是 $(A,B,A)$（与 Table 2 冲突；同页 $(B,A,A)$ 的 Hitchin 纤维是零维膜镜像）；p.125 明确 F 型 $(B,A,A)$，为一致证据 | 〔KW06 §5.3 p.71 Table 2；KW06 §9 p.125；KW06 §12 p.207〕；KW06 原文 p.77、p.184、p.198、p.207 | 源内冲突 |
| W15 侧别冲突：§1 p.2、§4.2 pp.37–39 采用电在 $\mathcal M_H({}^LG)$、磁在 $\mathcal M_H(G)$；§5.1 p.54 写 electric zero-branes on $\mathcal M_H(G)$、对偶膜在 $\mathcal M_H({}^LG)$，§5.2 p.56 把 $F$ 说成 $\mathcal M_H({}^LG)$ 的复 Lagrangian；本文采用 §1/§4.2 | 〔W15 §1 p.2；W15 §4.2 pp.37–39；W15 §5.1 p.54；W15 §5.2 p.56〕 | 源内冲突 |
| 仓库 GL 工程分类两套口径：文档口径 81 部（数学 56、物理 22、跨侧 3）；`_meta/gl_taxonomy.json` 实收 83 条（数学 58、物理 22、跨侧 3；差异 M4 +SY02-131、M6 +SY02-124、M7 SY02-80→81）；差异已逐条登记，不据此重排工程 | `GL-INDEX.md`；`04_playbook/34_几何Langlands资料分类_v1.md`；`_meta/gl_taxonomy.json` | 机械核对 |
