# SY02-222《带框 BPS 态的几何工程》ch01–ch08 独立审校报告

- 审校：qa222a（独立审校，不参与翻译）
- 日期：2026-12-20
- 审校对象：`源码/chunks/ch01.tex`–`ch08.tex`
- 依据：`工程文件/work/术语冻结.md`、`glossary.tsv`、`chunks.json`、`handoff/ch01–ch08.md`、`qa/mech_report.md` 与作者源 `arxiv_src/GeomEnginBPSfinal.tex`
- **结论：无 S 级问题。G 级 3 条（其中 G-01、G-02 同源，均为“消没轮”术语回归，建议改后定稿；G-03 为轻微病句）；A 级 6 条。**
- 本次只写本报告，未改动任何译文、handoff、glossary 或共享文件。

## 一、审查范围与方法

### 1.1 范围

只审 ch01–ch08，覆盖 `chunks.json` 指定的作者源行段：

| 块 | 作者源行段 | 译文行数（审校快照） |
|---|---|---:|
| ch01 | 269–595 | 114 |
| ch02 | 596–1011 | 118 |
| ch03 | 1012–1513 | 454 |
| ch04 | 1514–1891 | 376 |
| ch05 | 1892–2305 | 373 |
| ch06 | 2306–2835 | 517 |
| ch07 | 2836–3360 | 507 |
| ch08 | 3361–3897 | 309 |

### 1.2 实际做法

1. 先通读 `术语冻结.md`、`glossary.tsv`、`chunks.json`、`qa/mech_report.md`，并通读 `handoff/ch01–ch08.md`。
2. 逐块通读全部译文，同时对照作者源对应行段的原文逐段核读；不是只抽读首尾或只依赖机械报告。重点逐句核对：定理/猜想/预期语气，否定与限定条件，量词与范围，指代，并列项与修饰关系，数值、上下标与公式标签，引用键、脚注、图题、致谢与标题结构。
3. 用只读 Python 辅助定位：扫描禁用/易混术语；对照原文统计情态与否定词；统计 `\section`、`\subsection`、`itemize`、`caption`、`footnote`；并独立重做数学片段与控制序列对账（见 §4.4）。脚本均只读，未写入译文目录；本报告外未写入别的文件。
4. 抽读关键公式并对照源式，例如：ch01 势公式、ch02 镜像等价式、ch03 `eq:tordataA`/`eq:potentialA`/`eq:chPQA–B`、ch04 `eq:largeRZ`/`eq:DfourZ`、ch05 `eq:fieldlimitA`/`eq:cartanidA–B`/`eq:gaugeprep`、ch06 `eq:spinchar`/`eq:hodgeDT`/`eq:BPScoh`、ch07 `eq:locmirrorB`/`eq:tD`/`eq:F2`/`eq:periodslimit`、ch08 `eq:ZofF`/`eq:possiblewall`/`eq:interspointA–B`。

### 1.3 审校快照与并行改动说明

审校期间（12:15–12:18）Lead 对部分块做过排版/术语同步：ch05–ch08 增加 `{\footnotesize … }` 包裹超宽公式（只影响字号，不改数学）；ch02 恢复一处数学片段空白；ch01、ch02 在 12:18:03 把“消失循环”改成“消没轮”，并把 ch02 的“M 五膜构型，其世界体积”改为“M5-膜构型，其世界体形”。本报告以**最后稳定快照**为准（12:18:03 之后未再变）：

| 块 | 最后修改 | 字节 | SHA256 前 16 位 |
|---|---|---|---:|
| ch01 | 12:18:03 | 14870 | 1204294D49A7460E |
| ch02 | 12:18:03 | 15826 | 941CBB9AC1C38A7F |
| ch03 | 12:13:57 | 18757 | 2626D02EF5DC3E12 |
| ch04 | 12:13:57 | 13624 | 79D3B80080125845 |
| ch05 | 12:16:52 | 14669 | F9CD56C7135FE2B9 |
| ch06 | 12:16:52 | 21276 | 18534297AD0AF33C |
| ch07 | 12:16:52 | 19225 | 4864EF957BEFB9D9 |
| ch08 | 12:16:52 | 19775 | 7E083D0B0EE55BCD |

`mech_report.md` 在该快照下 ch01–ch08 全为 OK。G-01/G-02 正是在 12:18:03 的同步中出现的；若 Lead 之后回退或改词，请按最终文本复核这两条。

### 1.4 边界（未做什么）

- 审校不是重新翻译：未对每句另写独立译文，也未对原文的数学推导作重新证明；只核验“译文相对原文”的语义、术语、逻辑与结构是否忠实，以及关键公式是否原样。
- 未编译、未渲染、未评估全稿版面；Lead 的 `\footnotesize` 包裹只确认不含数学改动，不评价其排版效果。
- 未审 ch09–ch22。为了提示术语同步，仅对 ch13 的“欺骗性房间”和 ch18 的“消没轮”做过只读检索（见 §4.2、§3.1），不构成对这两块的审校结论。
- 原文自身的笔误、记号称谓不一致，译文照录不算译文问题，未计入统计（见 §4.5）。

## 二、逐块表

| 块（源行；译行） | 抽查的典型段落/式号（译稿行号） | 发现数 S/G/A | 总体评价 |
|---|---|---:|---|
| ch01（269–595；114 行） | 首段与文献抽样 L2–10；带势箭图与势公式 L13–45；`{\it 箭图式}` L50；无墙猜想 L56–58、L91–93；含弱稳定性脚注的带框段 L101；图与图题 L61–87；末段 L113 | 0/1/2 | 语义忠实、行文流畅，冻结术语到位；“无墙/带框/穿墙/例外集/预势”均合表。唯 L108 出现“消没轮”术语回归；另有 2 条 A。 |
| ch02（596–1011；118 行） | `(G.1)` L13、`(G.2)` L24；箭图式 L29；无奇异态与精细 DT L35–40；无墙 L46；Hitchin/谱覆盖 L53–85；`(F.1)` L78–80、`(F.2)` L101–104；致谢 L111–118 | 0/1/1 | 猜想语气、致谢全译、数学公式完整；L33/35/40 有同源“消没轮”问题，另有 1 条 A。 |
| ch03（1012–1513；454 行） | 环面数据 `eq:tordataA` L22–34；图题 L78–80；`eq:SandD` L153–156；全强例外集定义 L204–211；周期箭图 `eq:fractbranesB` L258–295；`eq:potentialA` L298–307；RHom 脚注 L314–318；`eq:chiderivedobj`–`eq:chiRR` L370–385；A∞ 与 $\CW_\rho$ 猜想 L430–444 | 0/0/0 | 完整准确；图码、脚注、公式间自然语言与猜想/证明的界限均处理正确，无发现。 |
| ch04（1514–1891；376 行） | `eq:Yfract`/`eq:Ysuperpot` L23–33；`eq:XYequiv` L75–77；`eq:kahlerclass` L121–123；`eq:largeRZ` 与脚注 L264–275；`eq:GWpotA–B` L286–335；`eq:DfourZ` L368–375 | 0/1/0 | 数学与术语忠实，长脚注完整；仅 L83–84 一处介词悬空的轻微病句。 |
| ch05（1892–2305；373 行） | `eq:fieldlimitA` L3–7；`eq:azero` L17–19；`eq:cartanidA–B` L112–131；`eq:gaugeprep` L199–206；`eq:ZfractbranesB` L239–241；线缺陷与 $\Gamma^m$-torsor 段（`eq:gaugelattice` 之后）；末段箭图截断 L357 起 | 0/0/0 | 长推导链、抵消恒等式、电荷词典与线缺陷段均与原文相符；“预势/竖直/零化子/摩天层”等准确，无发现。 |
| ch06（2306–2835；517 行） | t-结构与核心 L17–59；King 参数 `eq:kingparameters` L81–110；`eq:BPSmap` L144；物理概述 L190–240；`eq:spinchar` L303；正性/无奇异态猜想 L319–357；`eq:hodgeDT` L380；`eq:Special-2` L413；`eq:BPScoh` L427；`eq:PCS-Hodge-1` L440；`eq:chigenusconjB` L484 | 0/0/1 | 高密度论证（指标性、整数自旋、无奇异态、Hodge 特化）均准确，猜想/预期未被强化；仅跨块用词 1 条 A。 |
| ch07（2836–3360；507 行） | `eq:locmirrorB` L20；`eq:algcoordinates` L37；`eq:GKZ` L50；`eq:PFlocalF2` L95；`eq:tD` L118；`eq:F1` L172；`eq:instantonseries` L203；`eq:Kclassdualperiod` L223；`eq:centralcharge` L267；`eq:Bmodellimit` L287；`eq:F2` L361；`eq:periodslimit` L402 | 0/0/0 | 公式密集，但周期展开、镜像逆关系、分支选择与弱耦合极限匹配均忠实；注释行原样保留，无发现。 |
| ch08（3361–3897；309 行） | `eq:ZofF` L15；`eq:twistedstabA–B` L43/47；`eq:chernofF` L83；`eq:dualizing` L143；`eq:twistslope` L151；`eq:SUtwocharges` L180；`eq:trajectory` L235；两图题 L246/253；`eq:phases` L258；`eq:possiblewall` L269；`eq:interspointA–B` L282/288 | 0/0/2 | 长证明、相位论证与“有限性假设”限定均完整准确，图题无误；2 条 A（均为可读性）。 |

> 计数说明：A-03 以 ch06 为主块（与 ch01 基线对照），A-04 以 ch08 为主块（与 ch03 基线对照）；每块行的“发现数”按主块归属。合计 S=0、G=3、A=6。

## 三、问题清单表

| 编号 | 严重度 | 块 | 行号/可定位引文 | 原文 | 现状 | 建议修法 | 是否阻断 |
|---|---|---|---|---|---|---|---|
| G-01 | G | ch01 | L108：“通过证明消没轮层上同调的一个纯性结果” | “by proving a purity result for the cohomology of the sheaf of vanishing cycles.”（源 307–308 行） | “消没轮”不是 vanishing cycle 的通行中文数学译名，读者无法把它对应到“消失循环/消没圈”；属术语误植 | 改为“消没圈层上同调”，或恢复“消失循环层上同调”；与 G-02 一并统一 | 是（仅词面修正；不涉及公式、引用、结构） |
| G-02 | G | ch02 | L33：“势 $W$ 的消没轮层的上同调”；L35：“消没轮上同调”；L40：“借助消没轮上同调的纯性结果” | “the cohomology of the sheaf of vanishing cycles of the potential $W$”；“the vanishing cycle cohomology”（两处） | 同 G-01，3 处“消没轮”非通行译名，与同源英文术语对应的中文不可解 | 统一改“消没圈层／消没圈上同调”，或恢复“消失循环层／消失循环上同调”；建议顺带核对 ch18 的 2 处同词（不在本次范围） | 是（与 G-01 一并修） |
| G-03 | G | ch04 | L83–84：“$\IZ_N$ 作用固定，故对 $(G_1,\rho_i)$、$(G_2,\rho_i)$ 自然是 $D^b_{\IZ_N}(Y_2)$ 中的对象。” | “the pairs $(G_1,\rho_i)$, $(G_2,\rho_i)$ are naturally objects of $D^b_{\IZ_N}(Y_2)$.” | 介词“对”后缺“而言”，主谓结构悬空，属轻微病句；意思仍可理解，不影响数学 | 删去“对”，或改为“故 $(G_1,\rho_i)$、$(G_2,\rho_i)$ 自然是……中的对象”／“故对……而言，自然是……中的对象” | 否（建议修） |
| A-01 | A | ch01 | L52：“Bridgeland 与 Smith 在 … 中，以及 Kontsevich 与 Soibelman 在 … 中作为更一般框架的一部分，分别对 …” | “…by Bridgeland and Smith in […], and, as part of a more general framework, by Kontsevich and Soibelman in […].” | “作为更一般框架的一部分”原文只修饰 Kontsevich–Soibelman，今紧贴第二项但长并列下可能被读成同时修饰两家 | 可改为“……；Kontsevich 与 Soibelman 则在 […] 中，作为更一般框架的一部分，……”以明示归属 | 否 |
| A-02 | A | ch02 | L58：“Hitchin 映射的靶空间 $\CB$ 是一个仿射线性空间” | “The target $\CB$ of the Hitchin map is an affine linear space” | “靶空间”是 target 的生硬直译，中文数学行文少见 | 改“目标空间”或“Hitchin 映射的目标 $\CB$”即可 | 否 |
| A-03 | A | ch06（对照 ch01） | ch06 L452–453：“{\it 非受保护的}自旋特征标”“非受保护的自旋特征标”；L457：“非受保护量”；ch01 L50：“非保护自旋特征标” | “the {\it un-protected} spin character”；“unprotected quantities” | 同一英文词跨块两种译法（非保护／非受保护）；各块内部一致，冻结表未收该词 | 建议全稿统一为一种（如以 ch01 为“非保护自旋特征标/非保护量”），或登记 glossary | 否 |
| A-04 | A | ch08（对照 ch03） | ch08 L91：“其全纯 Euler 示性数由下式给出”；ch03 L368、L375：“全纯 Euler 特征” | “the holomorphic Euler character”（两处均为同词） | 同一术语两块各用“示性数”“特征”；各块内部一致，冻结表未收 | 建议统一为更通行的“全纯 Euler 示性数”或“Euler 特征”，并在 glossary 补条 | 否 |
| A-05 | A | ch01 | 图内 L73–82：`\sf LCS`、`Field theory scaling region`、`Possible marginal stability walls`、`between LCS and field theory region`；图题 L85：“一般 $N\geq 2$ 时复结构模空间的示意图。” | 图 `picture` 中 `${}_{\sf ...}$` 标签及 “Schematic representation of the complex structure moduli space for general $N\geq 2$.” | 图内 4 个 `\sf` 标签保留英文；图题已完整中译 | **建议维持现状，可接受**：标签位于 `\put{${}_{...}$}` 数学模式内、与坐标强耦合，按“数学模式原样保留”的从严口径不改最稳；图题已译，不构成漏译。若全稿另有图内中文化统一体例，再集中处理并实测 CJK 排版 | 否（观察，不建议本稿改） |
| A-06 | A | ch08 | L96：“下面我们用一些技术性结果来结束本小节的剩余部分，内容涉及 …” | “We conclude the remaining part of this subsection with some technical results on …” | 可读，但“用……来结束本小节的剩余部分”翻译腔较重 | 可顺为“本小节余下部分给出关于……的一些技术性结果” | 否 |

### 3.1 两条重点说明

- **G-01/G-02「消没轮」（须改）**：原文对象是 *the sheaf of vanishing cycles*，中文数学文献与术语词典通行“消没圈”（亦见“消没闭链”），原译“消失循环”也语义清楚。“消没轮”未见作为该数学术语的用例，“轮”疑为“圈”字之误，或是从别块的非通行自拟译法同步而来。它出现在“正性结果”“正性猜想最强断言”“无奇异态证明”“Lefschetz 作用”等关键论证的核心对象上，虽不改变公式与断言真值，但会造成术语层面的理解障碍，且全稿中 ch01、ch02、ch18 共 6 处（其中 ch18 2 处不在本次审查范围），建议统一改“消没圈”或“消失循环”。若 Lead 对“消没轮”另有术语依据，请以全稿术语裁决为准，但本报告按通行译名仍判为 G。
- **A-05 图内 `\sf` 标签的裁定建议**：可接受，**不建议本稿为此改动**。理由：① 它属于 `picture` 环境数学模式里的定位标签，不是正文叙述；按“公式/数学模式原样保留”的从严原则处理更安全；② 图题已完整中译，正文也完整交代了 LCS 与场论标度区，信息无缺；③ 若改为中文，需处理 `picture` 内 CJK 字宽与坐标，可能溢出图框，超出审校范围。可留作全稿统一排版的后续事项，不计为漏译或质量问题。

## 四、已核实无问题的关键点

### 4.1 标题、列表、图题、脚注、致谢

- **标题/小节完整**：ch01 `\section{引言}`；ch02 两个 `\subsection`（面向数学家的（简短）综述、BPS 范畴与镜像对称）；ch03 节标题（几何工程、例外集与箭图）与子节（例外集与分数膜）；ch04 两个子节（轨形箭图、场论极限 **A**）；ch06 两个子节（稳定性条件、BPS 简并度与 Donaldson–Thomas 不变量）；ch07 `\section{场论极限 {\bf B}}`；ch08 节标题（大半径稳定性与弱耦合 BPS 谱）与两个子节（大半径稳定性、一个例子：$SU(2)$ 规范理论）。均与原文标题对应，保留 label，未改断言或范围。
- **列表完整**：ch02 共 3 个 `itemize`、6 个 `\item`：猜想对应 $(i)(ii)$、S 类理论的紧 Riemann 面与 Hitchin 系统、$Y_b$ 的两条性质，全部译出且编号/数学保留。其余块无列表。
- **图与图题完整**：ch01 的复结构模空间示意图（含图内标签，见 A-05）、ch03 的 $X_3$ 与 $Y_0/\IZ_3$ 环面多面体图题、ch08 的周期模长图与辐角图题，共 4 个 `caption` 全部译出，均保留 `label`/`includegraphics`/`picture` 代码。ch07 只有 `%` 注释中的旧 figure，未激活、原样保留。
- **脚注完整共 7 个**：ch01 L101 弱稳定性条件含义；ch03 L17–20 关于 $a$ 值与场论子范畴无关的脚注、L314–318 `RHom`/`Ext` 脚注；ch04 L270–275 中心荷中 $\zeta(3)\chi(X_N)$ 项及 D6-膜不参与动力学的脚注；ch06 L252 附近 R-对称群归一化脚注、L282 附近 BPS 态丛分段平坦联络脚注；ch08 L11 一致界不存在的脚注。均逐句译出，公式、引用键保留，无漏译。
- **致谢完整（ch02 L111–118）**：`{\it 致谢。}`、对 Paul Aspinwall 的感谢、14 位致谢人名的完整名单、W.Y.C.（NSC 101-2628-M-002-003-MY4、Kenda Foundation）、D.E.D（NSF PHY-0854757-2009）、J.M.（Hausdorff Research Institute Junior Program）、G.M.（DOE DE-FG02-96ER40959、Simons Foundation $\sharp$ 227381）、对 Max Planck Institute Bonn／Simons Center for Geometry and Physics／National Taiwan University 的致谢、GM 对 IAS 与 Ambrose Monell Foundation 的致谢、Y.S. 的 NSF 资助与对 IHES 的致谢——逐项核对，无漏项，基金号完整。

### 4.2 冻结术语执行（全部通过）

- **穿墙**：源 `wallcrossing`/`wall-crossing`/`wallcrossing formula`/`framed wallcrossing formula` 的各处均译“穿墙／穿墙公式／带框穿墙公式”（译稿共 8 次：ch01 L4 一次、L97 一次、L101 三次，ch02 L37 两次，ch08 L299 一次）；无“墙穿越”“跨壁”“墙穿”。`Kontsevich–Soibelman 穿墙公式` 在 ch08 亦规范。
- **房间**：源 ch01 的 `specific chamber`、`strong coupling chamber`、`deceptive adjacent chamber`、`deceptive chamber`、`weak coupling chamber` 均译“房间”（ch01 L97、L99：某个特定房间／强耦合房间／欺骗性的相邻房间／这个欺骗性的房间／弱耦合房间）；全套无“腔”“腔室”。
- **deceptive 观察**：ch01 L99 用“{\it 欺骗性的}相邻房间”和“这个欺骗性的房间”两种形式，核心词均为“欺骗性(的)+房间”，内部一致。只读检索（非审查）显示 ch13 用“欺骗性房间”，词干一致；正式比对留给 ch13 审校。
- **带框／无框**：`framed BPS states`→带框 BPS 态；`framed quiver representations`→带框箭图表示；`framed quiver models`→带框箭图模型；`framed wallcrossing formula`→带框穿墙公式；`framed stability conditions`→带框稳定性条件；`unframed`→无框。正文无残留拉丁 framed/unframed（除 `\cite{framedBPS}` 键）。`framing` 的“框架”误用未出现；出现的“框架”均为 `framework`（ch01 L52/L101、ch02 L33/L51/L75），正确。
- **箭图**：`quiver`、`BPS quiver`、`quiver with potential`、`quiver gauge theory`、`quiver representations`、`quiver quantum mechanics` 分别作“箭图、BPS 箭图、带势箭图、箭图规范理论、箭图表示、箭图量子力学”；无“箭袋”“颤图”；`mutation` 作“变异”，无“突变”。
- **quivery（重点核对）**：ch01 L50“对于{\it 箭图式} 或{\it 代数}稳定性条件”、ch02 L29“代数（或箭图式）稳定性条件”已统一为“箭图式”。与“algebraic”并列时语义透明、不突兀，虽略带自拟色彩，但可接受，不建议为润色再改；`handoff/ch01.md` 所记“保留拉丁 quivery”是旧记录，以定稿正文为准（见 §4.6）。
- **其余冻结词**：exceptional collection→例外集（含 full strong exceptional collection→全强例外集）；fractional brane→分数膜；orbifold→轨形；resolution→消解（无“解消”）；prepotential→预势（无“前势”）；skyscraper sheaf→摩天层（无“摩天大楼层”）；motivic 全部保留拉丁（分布于 ch01、ch02、ch06，共 11 次）；protected spin character→保护自旋特征标；central charge→中心荷；marginal stability→边缘稳定性；wall of marginal stability→边缘稳定墙；Coulomb branch→库仑分支；marginal 等未误作“边际”；W-boson→W 玻色子；D-brane/D2/D4/D6→D-膜/D2-膜/D4-膜/D6-膜；annihilator→零化子；Fourier–Mukai、Gromov–Witten、Hodge、Kähler、Donaldson–Thomas 等均保留人名；Hodge 数、Hodge 型用法正确。
- **exotics 专用译法**：首现括注：ch01 L101“无奇异态（exotic）猜想”、ch02 L35“无奇异态猜想（no exotics conjecture）”；ch06 形容词用带引号“奇异”（L350、L354、L463、L465 等），`absence of exotics`→“无奇异态”，而“moduli spaces singular”另用不带引号的“奇异”（ch06 L489“模空间奇异”），两者区分正确。
- **absence of walls**：ch01 L56、L58 首现“{\it 无墙猜想}（absence of walls conjecture）”后简称“无墙猜想”；ch02 L46 亦括注；ch07 L4 对原文 `no-walls conjecture` 译“无墙猜想（no-walls conjecture…）”并保留括注；ch08 L300 译“无墙猜想（absence of walls conjecture）”。无“无壁”。

### 4.3 猜想／预期／条件语气

- ch01 全文 `conjecture/conjectural/expect` 对应“猜想/猜想性/预期”逐一核对（如 L47“猜想性范畴描述”、L91“我们猜想”、L108“我们猜想”）；无把“猜想”译成“定理/证明”。
- ch02 `(G.1)(G.2)(F.1)(F.2)` 均以 `{\it ...}` 猜想块保留，`building on`、`lead to the conjecture`、`predicts` 未强化；`should hold`→“应当……成立”（L37、L40），`as conjectured`→“正如……所猜想”。
- ch03 L430–444：`it is conjectured here that the superpotential CW_ρ is identified with the cubic function ...` 译“这里猜想超势……等同于……三次函数”；`This statement was proven ... for local toric Fano surfaces` 译“已在……局部环面 Fano 曲面得到证明”；`it will be assumed ... omitting a rigorous proof` 译“下文将假定……而略去严格证明”；三重语气层次完整，未把假设写成已证。
- ch05 L20–35：`expected to yield the one loop correction` 译“预期……给出……单圈修正”，`This will be confirmed below` 译“下文将……证实”；`has been shown ... but ... were not discussed in detail` 译“已经证明……但并未详细讨论”，事实与预期分界清楚。
- ch06 L319–357：`positivity conjecture`、`no-exotics conjecture`、`it would follow if ...`、`even stronger ... posits` 均保留“猜想/断言/若……则……”；L450 “were alleged”译“曾声称”，L457 “we do not expect”译“并不预期”，L465 “it was also proposed”译“还曾提出”；核心断言（指标性、整数自旋、无奇异态）未被增强。
- ch07 L4 的 `no-walls conjecture` 译“无墙猜想（no-walls conjecture…）”，其余如 L463“所预期的那样”等亦保留预期语气；ch08 L300 的“猜想法”与正文“我们猜想”“预期”一致。

### 4.4 公式、引用键、环境与机械对账

- 独立只读抽取（去 `%` 注释；按 `$...$`、`\[...\]`、`$$...$$`、`\be...\ee`、`eqnarray/equation/align/array` 环境分类，空白归一）得到数学片段数：ch01 70、ch02 177、ch03 239、ch04 183、ch05 163、ch06 215、ch07 186、ch08 267；原文与译文计数相同，双向对称差均为 **0**。
- 控制序列多重集：逐块与源一致；差异仅为 Lead 在 ch05–ch08 加的排版 `\footnotesize`（ch05 2、ch06 1、ch07 3、ch08 3，共 9 个），不进入数学、标签或引用。
- `\label`/`\ref`/`\eqref`/`\cite` 键名与顺序：与 `mech_report.md` 当前快照一致（ch01–ch08 全 OK）；本报告另抽查了引用键中的 `[Prop. 2.9. Ch. V]` 可选参数、`\cite[Lemma 1.3.19]{BBD}`、`\cite{DM-crossing, DG,DGS}` 内部空格、`%` 注释行（含注释掉的公式/图）均原样保留。
- 关键式抽查未见真性差异：ch01 势 $\CW$ 的 $r_i,s_i$ 两族项、ch03 `eq:tordataA` 的 $x_i$ 行与 $y_1,y_2$ 列、`eq:potentialA` 的正负号、`eq:fractbranesA` 的移位 $[1]/[2]$、ch04 `eq:largeRZ` 的指数、`eq:DfourZ` 的 $1/2,1/6$ 系数、ch05 `eq:cartanidA` 的因子 $2$、`eq:gaugeprep` 的 $\tau_0$ 常数项、ch06 `eq:spinchar` 的 $(-y)^{2J_R}$、`eq:PCS-Hodge-1` 的 $y^{2p-m}$、ch07 `eq:tD` 的 $\Pi_1,\Pi_D$ 双重求和、ch08 `eq:phases` 的 $0,\pi/2,\pi/2,\pi$ 与 `eq:possiblewall` 的 $\Upsilon_i$ 分解，均与源一致。未发现公式丢失、符号改动、公式编号被引用错位。
- `mech_report.md` 在审校快照下 ch01–ch08 均 OK；此前旧报告中 ch02 的唯一 DIFF 是源/译数学片段一处首尾空白（`$ \CB \setminus \Delta$`），现已由 Lead 对齐，非语义问题。最初报告中的 ch01/ch04 汉字数差异也随 12:13:57 的早期同步消失。

### 4.5 原文自身疑点：译文照录，不计为译文问题

逐一复核 handoff 所列疑点，译文均保持原公式/原记号，不擅改；下列只列代表性例子（不穷尽）：

- **ch02**：`(G.1)` 源作 “semistable objects of $\CC$”（上下文疑应为 $\CG$），译文照作“$\CC$ 中……”，未擅改；镜像族 $P_\alpha(v,w)=xy$ 而判别式写 $P_\alpha(z,w)=0$、$\bar F$ 写在 $\Sigma$ 上，均照录；`(F.1)` 第二段 “equivalence ... of all categories ... with a fixed ...” 句法含糊，译文按后一种读法直译，未增删。
- **ch03**：图内 “Fig (1.b)” 与图题 (2.a)/(2.b) 不合，译文保留“图 (1.b)”；$D_i=-\sum_{i=1}^{N-1}\mathsf C_{ij}^{-1}S_j$ 的求和指标与自由指标同为 $i$（两处）；`i+2≤x_l≤N`；顶点写 $(u_i,v_i)$ 而后文用 $(p_i,q_i)$；`\xymatrix` 中 $q_{i+1}$ 行右端写 $\bullet p_i$（疑 $p_{i+1}$）；均原样保留。
- **ch04**：第二直和项写 $(G_1,\rho_i)^{\oplus e_i}$（疑 $G_2$）；孤立的 `for j=1,2`；`i=0,\ldots,N-1.` 后句点；$\tilde s_kD_k$ 与求和指标 $i$ 不一致；`$K^0_{cpt}(X_N)$-theory` 的冗词；均保留/按中文句法自然处理，数学未动。
- **ch05**：源 “electric electric charge vector” 重词，译文单作“电荷向量”；磁荷 $(\delta_{ij})_{1\le i\le j}$ 的指标范围可疑但原样保留；`torsor` 按未冻结词保留拉丁（见下）。
- **ch06**：`$\CA^G$`（疑 $\CA^\CG$）、`Lefshetz` 误拼、`$DT(\gamma,z,w;y)$` 与前文二变量/单变量记号不一，均照录；`decompositions ... defines` 语法不顺，译文按语义处理。
- **ch07**：`$(Q^a_j)$，$a\le1\le N$`；`-z_12\theta_1(2\theta_1+1)`；$\Pi(z_1,z_2;r_0,r_1)$ 用 $z_2$；$w_0$ 与 $r_1=r_2=0$；$\int_{S_2}c_2(X_2)$（疑 $S_1$）等，均原样保留。
- **ch08**：$X^N$（疑 $X_N$）、`Gieseker semistable stable sheaf` 叠词、$|u|^2/M_0^2$ 与 $|u|/M_0^2$ 混用、$(z_1,z_0)=(0,0)$ 次序、`approximatively` 拼写等，译文或照录或按自然中文处理，未改断言。
- 非冻结自拟/保留词：`torsor`（ch05）保留拉丁；`dimer model`→二聚体模型；`twisted complexes`→扭曲复形；`intermediate Jacobian`→中间 Jacobian。以上均无冻结表冲突，供 Lead 决定是否补入 glossary。

### 4.6 交接记录与定稿的差异（文档观察，不计译文问题）

- `handoff/ch01.md` 仍写 `quivery` 保留拉丁、`deceptive` 暂译“具迷惑性的”；定稿正文已统一为“箭图式”“欺骗性的（相邻）房间”，且后者与 ch13 词干一致。以定稿正文为准，建议合并前更新 handoff，避免后续误改。
- `handoff/ch04.md` 术语栏仍记“解消／前势／摩天大楼层”；定稿正文已改为冻结表要求的“消解／预势／摩天层”。`handoff/ch07.md` 提到的 ch04 “前势”不一致已不存在。
- `handoff/ch02.md` 记 “M 五膜构型／世界体积”；定稿现为“M5-膜构型／世界体形”，均为可接受的未冻结词变体，无冻结冲突；建议 handoff 与定稿同步即可。

## 五、总评

- **严重 S：0 条。**
- **一般 G：3 条**（G-01、G-02 同源，为 ch01/ch02 共 4 处“消没轮”术语回归，建议改后定稿；G-03 为 ch04 一处轻微病句，不阻断）。
- **建议 A：6 条**（A-01 修饰语位置、A-02“靶空间”、A-03 跨块“非保护/非受保护”、A-04 跨块“Euler 特征/示性数”、A-05 图内 `\sf` 英文标签裁定、A-06 一句翻译腔；均不阻断）。
- **整体评价**：ch01–ch08 译稿质量高：语义完整、行文总体通顺，未见漏译整句/整段、未见公式或引用键增删改动、未见把猜想/预期/假设写成定理，术语冻结执行到位；致谢、脚注、图题、列表、标题均完整。唯一应在定稿前处理的是“消没轮”这一术语回归（改成通行的“消没圈”或原译“消失循环”即可，纯词面改动，不动任何公式与结构）。其余 G/A 均为可读性建议，不阻断。

## 六、Lead 裁决与修复记录（2026-12-20，审校后回填）

- **G-01/G-02（消没轮）不采纳为缺陷，维持「消没轮」**：Lead 复核 `01_corpus_zh/数语规范/TERMS.tsv` 的 T2128/T2129 均原文冻结为「消没轮」（U+8F6E），且近期已交付 SY02-219 glossary 第 222 行明确以 TERMS T2128 为据并写「不用消失圈」。依用户本次指示「术语查 TERMS 与近期 Moore glossary」，并行全稿统一为库内冻结词；审校按通行译法的建议已在资料卡04 与本记录留痕，不另行擅改词库。ch18 两处同词一并维持，与工程内冻结一致。
- **G-03（ch04 介词悬空）已修**：ch04「故对 $(G_1,\rho_i)$、$(G_2,\rho_i)$ 自然是…」改为「故 $(G_1,\rho_i)$、$(G_2,\rho_i)$ 自然是…」，不动公式。
- **A-01 已修**：ch01 将「作为更一般框架的一部分」置于第二家之后的括注，明确只修饰 Kontsevich–Soibelman。
- **A-02 已修**：ch02「靶空间」改「目标空间」。
- **A-03 已修**：ch06 三处「非受保护/非受保护的」统一为「非保护/非保护的」，与 ch01 一致。
- **A-04 已修**：ch03 两处「全纯 Euler 特征」统一为「全纯 Euler 示性数」，与 ch08 一致。
- **A-05 维持原状**：ch01 图内 `\put` 数学模式 `\sf` 标签保留英文、图题全译；审校也建议不动，资料卡04 记已知事项。
- **A-06 已修**：ch08 改为「本小节余下部分给出关于……的一些技术性结果」。
- Lead 复跑：`work/qa/mech_check.py` 22/22 OK；三遍 xelatex 0 error/0 Overfull/0 Underfull/0 Missing，133 页。正文最终汉字数 **44,298**。审校的主体结论 S=0 保持；上表问题计数为审校原报，Lead 处置见本节。
