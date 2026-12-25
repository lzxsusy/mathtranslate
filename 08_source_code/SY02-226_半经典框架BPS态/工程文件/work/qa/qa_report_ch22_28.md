# SY02-226 ch22–ch28 独立语义审校报告

审校范围：`工程文件/work/excerpts/ch22.tex`–`ch28.tex`（源）与 `源码/chunks/ch22.tex`–`ch28.tex`（译），并已读 `工程文件/BRIEF.md`、`工程文件/work/术语冻结.md`、`glossary.tsv` 的相关条目及各块交接。只做只读取证与语义审校；唯一写入为本报告，未改译文、共享表，未运行 git 或联网。

## 总览

| 等级 | 数量 | 说明 |
|---|---:|---|
| S（数学/内容错误或漏译） | 0 | 未发现漏译、截断、增译改变命题，未发现公式、上下标、系数、符号或交叉引用错位。 |
| G（影响理解的误译/术语冲突） | 2 | `ch25:8` 将特指的 Weyl 室内部误作保留给 BPS 谱房间的“房间”；`ch27:38` 将未界定的 `simple W-boson` 坐实为“单根 W 玻色子”。见 G-01、G-02。 |
| A（非阻断建议） | 6 | 一处轻微加强语气，以及若干措辞、指代和译名一致性建议，均不改变数学结论。见 A-01–A-06。 |

**结论**：七块整体忠实，公式与数学宏保真度高，无 S 级问题。需要优先复核的是 G-01（术语冲突，局部但可直接修正）及 G-02（物理指称可能被过窄限定，宜先定源词含义）。

### 分块统计

| 块 | S | G | A | 对应条目 |
|---|---:|---:|---:|---|
| ch22 | 0 | 0 | 0 | 无 |
| ch23 | 0 | 0 | 1 | A-01 |
| ch24 | 0 | 0 | 1 | A-02 |
| ch25 | 0 | 1 | 0 | G-01 |
| ch26 | 0 | 0 | 2 | A-03、A-04 |
| ch27 | 0 | 1 | 1 | G-02、A-05 |
| ch28 | 0 | 0 | 1 | A-06 |
| **合计** | **0** | **2** | **6** | |

## 问题逐条

### G-01　`ch25:8`：`inside the chamber` 的 `chamber` 是 Weyl 室，不是 BPS 谱“房间”

- **位置**：`源码/chunks/ch25.tex:8`。
- **原文证据**：源 `excerpts/ch25.tex:8`：先定义对偶标架使 `$\Im(\zeta_{\rm van}^{-1} a(u))$ is in the closure of the fundamental Weyl chamber`，紧接 `This choice is unique for a given charge provided we are inside the chamber: $\langle \alpha, \Im(\zeta_{\rm van}^{-1} a(u)) \rangle > 0, \forall \alpha \in \Delta^+$.`
- **译文证据**：译 `chunks/ch25.tex:8`：“是使 $\Im(\zeta_{\rm van}^{-1} a(u))$ 落在基本 Weyl 室的闭包中的标架。只要我们位于房间内部，对于给定的电荷，这一选择就是唯一的：$\langle \alpha, \Im(\zeta_{\rm van}^{-1} a(u)) \rangle > 0, \forall \alpha \in \Delta^+$。”
- **问题类型**：G，术语冲突兼指代误导。这里的 `the chamber` 回指前句的 fundamental Weyl chamber，后面的严格不等式正是说明在 Weyl 室内部；但冻结表及 `glossary.tsv` 将 `chamber`／`weak coupling chamber` 定为“房间／弱耦合房间”，本项目又以“房间”专指 BPS 谱常值的库仑分支区域（本报告 ch24:38、44 即如此使用）。译成“房间内部”会让读者把 Weyl 室的边界条件误联系到 BPS 房间的墙。
- **建议改法**：改为“只要我们位于该基本 Weyl 室的内部，对于给定的电荷，这一选择就是唯一的：……”。不必改公式或任何引用。

### G-02　`ch27:38`：`a simple W-boson` 被限定为“单根 W 玻色子”，原文无此技术限定

- **位置**：`源码/chunks/ch27.tex:38`。
- **原文证据**：源 `excerpts/ch27.tex:38`：`taking the halo particle to be a simple $W$-boson.` 紧邻上文源 `ch27.tex:30` 明确区分 `W bosons ... for each positive root $\alpha$` 与 `a dyon cohort for each simple root $\alpha_I$`；全篇 `simple` 也常作普通／基本的意思（如后文 `a simple half-hypermultiplet`）。此处未定义 `simple W-boson` 为与单根对应的专门术语，更自然的读法是“一个简单的（普通的、单个的）W 玻色子”，与一般的 dyon 或复合 halo 相对。
- **译文证据**：译 `chunks/ch27.tex:38`：“其中可取 halo 粒子为一个单根 $W$ 玻色子。”
- **问题类型**：G，疑似误译／术语过度限定。原文若只是普通的 W 玻色子，则这类玻色子按正根标记、涵盖各正根；译文却只允许与单根相联系的那些，改变了这一论题中的 halo 范围。即使作者本意是后者，现有源文也未给出足以把 `simple` 定名为“单根”的依据，中文读者会把它当作新的专门限制。
- **建议改法**：先按普通形容词处理，改作“其中可取 halo 粒子为一个简单的（或普通的）$W$ 玻色子”；若作者确认 `simple` 在此确指单根，宜写“与单根相联系的 $W$ 玻色子（simple-root-associated）”并请 Lead 记入术语候选。此点只影响该例示的物理范围，不牵动本节公式或证明，故不是 S。

### A-01　`ch23:64`：“充分的动机”较原文略加强

- **位置**：`源码/chunks/ch23.tex:64`。
- **原文证据**：源 `excerpts/ch23.tex:64`：`We hope, however, that we have already motivated the following definition of a quartet of semiclassical, geometric supercharge operators.`
- **译文证据**：译 `chunks/ch23.tex:64`：“不过，希望我们至此已经为如下定义四个半经典几何超荷算符提供了充分的动机。”
- **问题类型**：A，轻微增译／语气加强。原文只说已经给出动机，并以 `We hope` 限定；“充分的”是额外的强度判断，虽已由“希望”缓和，仍可更贴原句。
- **建议改法**：删“充分的”，作“希望我们至此已经为如下定义……提供了动机”；其余不动。

### A-02　`ch24:84`：参数计数的“仅由……所暗示”语序使修饰范围含混

- **位置**：`源码/chunks/ch24.tex:84`。
- **原文证据**：源 `excerpts/ch24.tex:85`：`only depends on $2d$ real parameters, where $d = \rnk{\mathfrak{g}^{\rm ef}}$, rather than the $2r$ that are naively implied by the dependence on $\{X_\infty, \YY_\infty\}$.`
- **译文证据**：译 `chunks/ch24.tex:84`：“仅依赖于 $2d$ 个实参数，其中 $d = \rnk{\mathfrak{g}^{\rm ef}}$，而不是朴素预期的 $2r$ 个；这一数目仅由对 $\{X_\infty, \YY_\infty\}$ 的依赖关系所暗示。”
- **问题类型**：A，修饰范围／措辞不顺，非阻断。原意是：粗看 $X_\infty$ 与 $\YY_\infty$ 共给出 $2r$ 个实分量，故朴素预期 $2r$；实际只依赖 $2d$。译文把“仅”放在“由……所暗示”前，易读成 $2r$ 只是由该依赖关系暗示，甚至暗示这是唯一依据；数学命题（$2d$ 而非 $2r$）仍可还原。
- **建议改法**：改作“而不是仅由对 $\{X_\infty,\YY_\infty\}$ 的依赖关系朴素预期的 $2r$ 个。”或“而非仅按 $X_\infty,\YY_\infty$ 共 $2r$ 个实分量所作的朴素估计。”

### A-03　`ch26:36`：“整个核（即其电荷本征空间）”的括号关系可更精确

- **位置**：`源码/chunks/ch26.tex:36`。
- **原文证据**：源 `excerpts/ch26.tex:36`：`Of course if $L=1$ then then $(\HH_{0}^{\rm BPS})_{u,\gamma}$ corresponds to the full (electric charge eigenspace of the) kernel.`
- **译文证据**：译 `chunks/ch26.tex:36`：“当然，若 $L=1$，则 $(\HH_{0}^{\rm BPS})_{u,\gamma}$ 就对应于整个核（即其电荷本征空间）。”
- **问题类型**：A，指代／限定范围可更精确。原文括注可回插为 `the full electric charge eigenspace of the kernel`，即“核的完整电荷本征空间”（固定电荷下）；译文括注“即其电荷本征空间”容易被读成“整个核＝它的一个电荷本征空间”。上文已限定 $\gamma_{\rm e}$，故不致误解主结论，也不改公式。
- **建议改法**：改为“则 $(\HH_{0}^{\rm BPS})_{u,\gamma}$ 就对应于核中该电荷的完整本征空间”或“对应于完整的（核的）电荷本征空间”。

### A-04　`ch26:61`：“消没定理”与本项目既有译名不一致

- **位置**：`源码/chunks/ch26.tex:61`。
- **原文证据**：源 `excerpts/ch26.tex:61`：`we will use this observation, together with a vanishing theorem, to determine the complete spectrum of such states`。
- **译文证据**：译 `chunks/ch26.tex:61`：“我们将结合这一观察与一个消没定理，确定 $\widehat{\BB}_{\rm wc}$ 上此类态的完整谱。”`工程文件/work/handoff/ch26.md` 将“消没定理”列为新术语候选。
- **问题类型**：A，术语一致性建议，非语义错误。“消没定理”在数学上可通，但 `glossary.tsv:220` 已以“消失”译 `vanishing locus`（消失轨迹）；既有译文 `源码/chunks/ch11.tex:67`（`a vanishing theorem for the adjoint operator`）与 `源码/chunks/ch33.tex:19`（同一 `vanishing theorem`）均作“消失定理”。本块另造“消没定理”，同一论证的命名在全书不统一，也不利于索引。
- **建议改法**：统一作“消失定理”，并建议 Lead 在术语总表补录 `vanishing theorem → 消失定理`；不改任何公式或论证。

### A-05　`ch27:23`：`tower` 此处译“一列”，与同节的“塔”不统一

- **位置**：`源码/chunks/ch27.tex:23`。
- **原文证据**：源 `excerpts/ch27.tex:23`：`This leads to the tower of charge conjugate states $(\gm,\gamma_{\rm e}) = (-H_{I_1}, n_{\rm e} \alpha_{I_1})$, for $n_{\rm e} \in \mathbb{Z}$`。同节源 :61 的 `towers of Julia--Zee dyons`、:73 的 `Julia--Zee tower` 均用同一个 `tower`。
- **译文证据**：译 `chunks/ch27.tex:23`：“由此得到一列电荷共轭态 $(\gm,\gamma_{\rm e}) = (-H_{I_1}, n_{\rm e} \alpha_{I_1})$，其中 $n_{\rm e} \in \mathbb{Z}$”；而同块 :61、:73 均作“塔”。
- **问题类型**：A，译名一致性／可读性。“一列”不算错译，电荷取值 $n_{\rm e}\in\mathbb{Z}$ 未变；但它弱化了此处与后文 Julia–Zee 塔及“双荷子群组”定义之间的术语联系。
- **建议改法**：统一为“由此得到电荷共轭态的一塔（tower）”或“一族（一塔）电荷共轭态”，并在本块保持“塔”的用法。

### A-06　`ch28:119`：“Levi–Civita 联络的不变分布”易生歧义

- **位置**：`源码/chunks/ch28.tex:119`。
- **原文证据**：源 `excerpts/ch28.tex:119–120`：`it decomposes into a direct sum of subbundles that are invariant distributions for the Levi--Civita connection: ... In other words the covariant derivative maps sections of $\SS_{n,m}$ to sections of $\SS_{n,m}$.`
- **译文证据**：译 `chunks/ch28.tex:119–125`：“它分解为若干子丛的直和，这些子丛是 Levi--Civita 联络的不变分布：……换言之，协变导数把 $\SS_{n,m}$ 的截面映到 $\SS_{n,m}$ 的截面。”
- **问题类型**：A，术语歧义／直译，非阻断。此处对象是旋量丛的 $\SS_{n,m}$ 子丛，“分布”在微分几何中常指切丛的子丛，在分析中也指广义函数，读者可能误以为旋量丛本身成了分布。下一句“协变导数把截面映到截面”已正确给出不变性含义，公式及结论无误。
- **建议改法**：改为“这些子丛在 Levi–Civita 联络下不变（即协变导数把各 $\SS_{n,m}$ 的截面映回自身）”或“是 Levi–Civita 联络的平行子丛”。保留 `bundledecomp` 及后续维数、手性结论不动。

## 源文自身存疑（译文照录，不计入 S/G/A）

下列问题在作者摘录中已存在，译文按“公式保真、疑点回报”的规则保留；不能据此把译手计为 S，也不建议直接改数学。

| 源位置 → 译位置 | 现象 | 审校意见 |
|---|---|---|
| 源 `ch24.tex:11`、`:57` → 译 `ch24.tex:11`、`:57` | 同一半经典电荷算符一处写 $\Lie_{K_A}$，另一处写 $\Lie_{K^A}$。 | 疑似指标上下标笔误；两处照录，未擅改。若回改，应先统一记号约定，而非只改一处。 |
| 源 `ch24.tex:84` → 译 `ch24.tex:84` | 相对磁荷第二等式写作 $\tilde\gamma_{\rm m}=\cdots=\sum_{A=1}^{d}\tilde n_{\rm m}^{I_A}$，右端未见 $H_{I_A}$。 | 可能为省略基向量的简写，也可能脱漏；译文与源一致。该条主要是数学记号疑点，不影响文字全译。 |
| 源 `ch25.tex:94` → 译 `ch25.tex:94` | 核的主记号用 $\slashed{\DD}_{0}^{\rG_0}$，此句写 $\slashed{\DD}_{0}^{\rG}$；相邻个别行内算子指标写法亦略异。 | 按源照录；疑为统一记号时的笔误，不是漏译或改式。 |
| 源/译 `ch26.tex:59` | 首次写 $\lvert\Lambda\rvert/\lvert\langle\alpha,a\rangle$，分母的绝对值竖线未闭合；同句后文又写闭合的 $\lvert\Lambda\rvert/\lvert\langle\alpha,a\rangle\rvert$。 | 翻译逐 token 保留；前一处疑脱一个绝对值竖线。 |
| 源/译 `ch26.tex:61` | 先说叶由 `<...>`、`<...>` 及 $\sx,\sy$ 的总体标度**标记**，随后又说参数化时保持这些值而改变总体标度。 | 底本表面自相矛盾；译文未私改。建议 Lead/作者确认是“总体标度不固定”还是“总体标度是标签”，再决定是否加注。 |
| 源 `ch28.tex:78` → 译 `ch28.tex:77` | `I3Ihat3` 第二行出现 $\sum_\alpha\gamma_{a\alpha}\gamma_{b\beta}$，求和指标 $\alpha$ 与第二个因子的 $\beta$ 不匹配。 | 疑 $\beta$ 应为 $\alpha$；译文公式逐 token 保留。属底本笔误，非译手错误。 |

另：ch22 源 `subgalgebra` 拼写笔误已按“子代数”正确译出；ch26 的 `rescling`、`then then`、`of of`、`by and integer amount` 等英文笔误按义处理；ch28 的 `In follows`、`R_n an a` 亦按正常中文语法处理。这些均未改数学或限定。

## 通过项简记

**公式与引用独立核验**：对七对源／译文件另行抽取行内数学及全部 `equation`、`align`、`array` 环境。行内公式多重集逐块一致；展示公式除允许翻译的 `\textrm{...}` 说明文字外逐 token 一致（ch25 三处 `and→且`、一处 `where→其中`；ch26 `for T-type susy→适用于 T-型超对称`），未见变量、指标、上下标、系数、符号或标点错位。`\label`、`\ref`、`\eqref`、`\cite` 的键、顺序及显示公式标签均对得上，无编号或引用错位。下面各块列核验要点，不复述交接的机械计数。

| 块 | 语义核验要点与结论 |
|---|---|
| ch22 | 正则量子化的 $\pm$ 括号、Clifford 表示、$L^2$ 内积及 $e^{1/2}$ 扭曲协变导数均准确；超荷、等距 Noether 荷的对称化与 Christoffel 项相消，$\hat H$、中心荷项及 $O(g_0^2)$ 压低关系保留；“先截断、后量子化”、排序歧义、超荷代数与对角 $\mathfrak{su}(2)$、核按电荷分解等论述完整。抽查 `canonicalccs`、`chigamma`、`spincovD`、`Qhatcc`、`Nhatcc`、`Jhat`、`QHam`、`JQcom`。未发现 S/G/A。 |
| ch23 | 两个极限及各自有效范围、Manton 近似与弱势能近似、中心荷实虚部的角色（含原味用 $\lvert\hat Z\rvert$ 定质量、中心荷相位差定墙）均无颠倒；由间接半经典结果到微扰／非微扰猜想的推理、$\hat Q_{\rm(sc)}^a$ 的限定“领头时间导数阶、至多整体系数重整化”、核的维数及电荷／$\hat{\II}_3$ 本征分解的预期，以及“尚非证明”的情态均保留。抽查 `aDoneloop`、`weakpotcor`、`YYexact`、`Qsc`。仅 A-01。 |
| ch24 | 带框 BPS 界与饱和条件、类 Dirac 算子在 $L^2$ 核上的电荷分解、数学／物理数据映射、$a_{\mathrm D}^{\textrm{1-lp}}$、Weyl 室与弱耦合区域定义、识别 `mainres`、壁两侧核的等价／穿墙及 $S$ 型与 $T$ 型对偶的论证均与源一致。`mathgmap`、`mathxy`、`mainres` 及图注完整（源被读取器折行的长句末引也逐字核过）。仅 A-02；底本记号疑点另列。 |
| ch25 | 原味标架随 $\gamma$ 定、$\zeta_{\rm van}$ 的定义、$\Im(\zeta_{\rm van}^{-1}Z_\gamma)=0$ 导出的约束、质心／强中心度量的块分解、$(\Gamma^a,\gamma_0^{\tm})$ 的 Clifford 分解关系及手性算符约定、质心电荷部分与相对电荷算符的分离、$\hat\gamma_{\rm e}$ 本征方程、$\mathbb D_\gi$ 提升与相位相消、$\mathbb Z_L$ 分次的 $k$ 选择均准确。抽查 `productmetric2`、`Diracdecomp`、`echargeeigen`、`Dhkinvariance`、`liftedphith`、`ZLgrading2`。仅 G-01。 |
| ch26 | 用总波函数不变固定 $k$、$q_{\rm cm}=c+k/L$、$k_{\gamma_{\rm e}}$ 定义及 $c+k/L$ 在 $h_\gi$ 平移下模整数的不变性均准确；质心四分量旋量分解为两标量加自旋 $1/2$ 与半超多重态匹配，$L=1$ 时对整个核本征空间的界定亦已译出（措辞见 A-03），$d=1$ 全不变、Julia–Zee 平移及 $L^{-1}\gm^\ast$ 位移未必给新态、$\mathbb Z_L$ 只依赖 $k$ 与相对电荷、$R$／$T$ 翻转下的符号与电荷共轭均正确。抽查 `qcmpieces`、`mainres2`、`YinftyfromY0`、`geZequiv`、`gerecon`、`Tvanxymap`。仅 A-03、A-04；底本两处疑点另列。 |
| ch27 | 零维 $\fmMM$ 的“唯一真空”、缺陷存在时微扰真空的类比、$W$ 玻色子按正根与双荷子群组按单根的区分、相对磁荷为非负单余根组合的锥及锥外无态、特殊轨迹 $\ker\rG=\{0\}$ 的消去论证、Lichnerowicz 恒等式与非紧性导致无 $L^2$ 核、纯 $\mathfrak{su}(2)$ 谱结论均准确；无奇异态定理的陈述与 Dirac 表示式未走样。抽查 `dyonwf`、`dyoncohort`、`vanishing`、`su2RDirac`。仅 G-02、A-05。 |
| ch28 | 切空间四元数结构及右乘符号、自对偶／反自对偶 't Hooft 矩阵、$\mathfrak{su}(2)_R\oplus\mathfrak{usp}(2N)$ Cartan 像、到 $Spin(4N)$ 的提升及中心元映射、Dirac 表示中 $\hat I^3$ 的归一化与符号、正／负手性对应整数／半整数自旋、特征标分解 `dimRn`、子丛的手性及核只落在 $\SS_{1,0}$ 等关键论断均保持。已逐 token 核对 `rhothomo`、`centermap`、`I3Ihat3`、`dimRn`、`bundledecomp`。仅 A-06；底本 $\beta$ 疑点不计。 |

**总体意见**：本轮未发现需要作 S 级回改的公式、引用或命题逻辑。建议回改仅处理 G-01 的“房间”与经确认后的 G-02；A-04 的定理名称宜与 ch11、ch33 一并统一。其余 A 均为可选润色；底本存疑请另作作者／总编裁定，不应通过擅改译文数学来消除。
