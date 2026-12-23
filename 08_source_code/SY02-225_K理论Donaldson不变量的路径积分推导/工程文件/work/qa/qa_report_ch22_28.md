# SY02-225 语义审校报告：ch22–ch28（§8 $E_1$ 超共形场论 + §9 超对称局域化前半）

- 审校对象：`源码/chunks/ch22.tex`–`ch28.tex`（中文）逐段对照 `工程文件/work/excerpts/ch22.tex`–`ch28.tex`（英文摘录）。
- 作者源范围：`K-DW.tex` 第 3826–5211 行。已用脚本逐行核对：七块摘录按序拼合（共 1386 行）与作者源该区间逐行完全一致，摘录阶段无漏行；译文块逐段核对，无删段、无截断、无增译注。
- 方法：逐段通读原文与译文；自然语言（正文、小节标题、脚注、图注、公式内说明语）逐句对照；逐处核对连接词、否定、条件、限定、量词、时态情态、指代与专名；公式前后语义对应、符号指向与编号称谓逐句核对。另以脚本提取七块的显示公式、行内数学、`\label`/`\ref`/`\eqref`/`\cite`，与摘录作多重集比对：**七块的数学片段、环境与引用键多重集完全相同**（仅因中文语序在句内移位；译文另有少量 `\small`/`\footnotesize`/`\scriptsize`/`\tiny` 排版包裹，不改内容，不作为问题）。
- 位置约定：`chNN:Lx` 均指**译文块** `源码/chunks/chNN.tex` 的 1-based 行号；引用摘录时写明“摘录”。ch25、ch26 译文因合并英文硬换行分别少 1、5 行（译文 185/167 行，摘录 186/172 行），内容完整，行号以译文为准。提及 ch21、ch40、ch48 等只为术语统一取证（跨块），不在本次审校计分范围。

| 块 | 译文行数 | 摘录行数 | 正文汉字数（机械统计） | 主题 |
|---|---:|---:|---:|---|
| ch22 | 168 | 168 | 1131 | $E_1$ 理论的 $U$-平面积分；$X=\mathbb{CP}^2$ 的求值 |
| ch23 | 110 | 110 | 1106 | 穿墙与 Seiberg–Witten 贡献；双单极子方程与不变量猜想 |
| ch24 | 286 | 286 | 1471 | 超对称局域化导言；环面 Kähler 曲面上的拓扑扭曲与超对称变换 |
| ch25 | 185 | 186 | 1124 | BPS 构型；等变通量与局域化设置 |
| ch26 | 167 | 172 | 2097 | 配分函数约化为有限维积分；奇点结构与正则化；微扰贡献 |
| ch27 | 253 | 253 | 1066 | 瞬子贡献；全/完整配分函数；非等变极限；注记 |
| ch28 | 211 | 211 | 937 | 围道与穿墙；误差函数；等变穿墙公式 |

## 总评

七块译文整体忠实度很高：未发现漏译整句/整段、无依据增译、否定或条件被反转、量词/时态情态被改、公式或编号被改、术语张冠李戴或句子不可理解的情形。**S 级 0 条。** 需要 Lead 处理的是 4 条 G：两条是与邻块同词两译（`full partition function`、`universal couplings`），一条是 `perturbed` 与 `perturbative` 的用词混同风险，一条是 `localized at` 被误读成 `localization`；均不改变数学结论。另有 7 条不影响理解的措辞 A。

已逐项核对冻结术语（`术语冻结.md`、`glossary.tsv`）：K 理论、$U$-平面、穿墙、瞬子、超对称局域化、等变局域化、环面局域化、等变参数、不动点轨迹、Kähler、环面 Kähler 曲面、Nekrasov 配分函数、$E_1$ 超共形场论、Seiberg–Witten 贡献、mock 模形式、整体对称性、库仑分支、希格斯分支、预势、序参量、误差函数、多对数、留数、极点/零点、围道、正则化、Heaviside 阶跃函数、旋量丛（“正旋量丛”，ch24:L77）等均按表或用词一致；本区间未出现“万有联络/主丛”语境，`universal` 只以 `universal couplings` 出现（见 G-02）。未发现冻结表硬约束违反。

---

## S — 严重（0 条）

未发现。七块中所有带数学/物理结论的句子均与原文一一对应，例如：

- ch22 的“四个解给出同一结果因被积函数在格平移下不变”“$U$-平面的极限**并不**等同于被积函数极限的积分”“$B(2\bfmu,K_X+\bfn)$ 为奇数时积分为零”“尖点 1、3 对任意奇数 $n$ 无贡献（与 $U^l$ 插入无关），尖点 2 因 $C_2$ 负幂给出非零贡献”；
- ch23 的“$U$-平面积分在 $J,J'$ 两周期点之差”“$n\not\equiv0\bmod 2$ 时这些墙**不**是 SW 理论熟悉的 Spin$^c$ 墙、其穿墙**不能**被标准 SW 不变量抵消”“若 $n$ 不是偶数，这些**不**是与 Spin$^c$ 结构关联的墙”“边缘稳定墙不同于式 \eqref{eq:NewWalls-3}，故局域化公式不能直接套用”以及猜想/存在性条件语气；
- ch24 的“即便 $\epsilon_{1,2}\neq0$ 且计算涉及依赖度规更多数据的构件，配分函数对度规的依赖仍只经周期点 $J$”“理论**不是**五维拓扑场论”“乘积遍历环面作用的**所有**不动点轨迹”；
- ch25 的“一般度规下方程无解”“**放宽**辅助场为纯虚的条件后 $F^{(0,0)}=D^{(0,0)}=0$ 才被替换为 $\mathcal{D}^{(0,0)}=0$”“BPS 轨迹有无穷多连通分支”“在**这一阶段并不**过渡到 SQM 集体坐标”；
- ch26 的“路径积分表达式**仍然只是形式上定义**的”“我们**猜想**存在良定义围道，不尝试进一步分析体围道积分”“非全纯被积函数的奇点周围**不**挖小圆盘”“首项有限且仅通过 $\bfk,\bfn_I$ 依赖 $\mathfrak p,\mathfrak p^{(I)}$”；
- ch27 的“相差一个初等因子，函数本质上是 $K$ 理论 Nekrasov 配分函数”“一阶修正依赖完整的 $\chi$-元组而非仅等价类”“微扰部分有不同的定义……就我们的目的而言重要的是 $H=-i\pi a$”；
- ch28 的“围道可选取为 $h\in\mathbb R-i\eta$”“$g$ 对度规的依赖**不仅仅**通过周期点 $J$”“$\bfn=0$ 为简化，推广到非零 $\bfn$ 是直截了当的”“取 $g^2_{5d}\to0$ 后约化为指数只剩 $-i\nu_2B(\bfk,J)h$ 的表达式”。

这些句子的否定、条件、量词、限定与情态均未被改动；作者源疑似笔误均照录（见文末附记），不计为译错。

---

## G — 一般（4 条）

### G-01　ch22:L17 — “微扰 BPS 方程”与 ch40 同一附件的“扰动 Seiberg–Witten 方程”不统一，且“微扰”在本稿固定对应 `perturbative`

- 原文（excerpt ch22:L17）：The resulting BPS equations are the **perturbed BPS equations** detailed in App. \ref{App:ShiftedWalls}.
- 现译（ch22:L17）：所得的 BPS 方程为附录 \ref{App:ShiftedWalls} 中详述的**微扰 BPS 方程**。
- 问题：`perturbed BPS equations` 指被（$\mathrm{U}(1)^{(I)}$ 通量）扰动后的 BPS 方程，正是附录 `App:ShiftedWalls` 讨论的对象。该附录在 ch40:L3 的标题译作“**扰动** Seiberg–Witten 方程的物理推导”，ch40:L49 也作“\emph{扰动} SW 方程”。另一方面，本区间的 ch26:L135/L137/L161、ch27:L75/L104/L211 等把 `perturbative` 固定译作“微扰”，因此“微扰 BPS 方程”很容易被读成“微扰论的 BPS 方程”，并与 ch40 的同一对象一名两译。该句不涉及结论方向，属术语统一问题。`glossary.tsv` 无 `perturbed` 专条。
- 建议改为：
  > 所得的 BPS 方程为附录 \ref{App:ShiftedWalls} 中详述的扰动 BPS 方程。
- 附注：ch22:L4 的“受相关算子微扰”是动词性表达（与 ch04:L131“受一个相关算子的微扰”一致），可不动；若要全块层面对齐，也可作“受相关算子扰动”，非硬性要求。

### G-02　ch23:L102 — “普适耦合”与 ch21 的“普遍耦合／普遍形式”不一致

- 原文（excerpt ch23:L102）：with $e^{-S_{E,2}}$ given by **universal couplings**,
- 现译（ch23:L102）：其中 $e^{-S_{E,2}}$ 由**普适耦合**给出：
- 问题：同一术语 `universal couplings` 在 ch21:L76、L125 译作“**普遍**耦合”，ch21:L71 的 `Universal Form` 又译作“**普遍**形式”；而 ch23 本处作“普适耦合”，且 ch02:L14 早已把 `universal functions` 译作“普适函数”。同一对象（强耦合尖点处的 $\mathcal A_i,\mathcal B_i,\dots$）跨块两名。`glossary.tsv`／`术语冻结.md` 无此条；按全稿既有用词“普适”更合适。
- 建议：**ch23:L102 不动**；回改 `ch21:L71` “普遍形式”→“普适形式”、`ch21:L76` 与 `ch21:L125` “普遍耦合”→“普适耦合”，并回写 `universal couplings → 普适耦合`、`universal form → 普适形式`。（ch21 不在本次计分范围，仅作跨块统一建议。）

### G-03　ch25:L139 — `localized at`（位于）被译成“局域化取值”，与本节 `localization`（局域化）混同

- 原文（excerpt ch25:L140）：where ${\mathfrak p}_{\ell}^{(I)}$ are the values of the background fluxes **localized at** the $\ell$-th fixed locus, as in the Eq. \eqref{nfrakpIl} for $\bfn_I$ above.
- 现译（ch25:L139）：其中 ${\mathfrak p}_{\ell}^{(I)}$ 是背景通量在第 $\ell$ 个不动点轨迹处的**局域化取值**，如同上面关于 $\bfn_I$ 的式 \eqref{nfrakpIl} 那样。
- 问题：此处 `localized at the ℓ-th fixed locus` 是“**位于／局域在**第 $\ell$ 个不动点轨迹处”，说明 $\mathfrak p_\ell^{(I)},\mathfrak p_{\ell+1}^{(I)}$ 是落在该不动点处相交的两个除子上的通量分量（即下文的等价 $\bfn_I=\sum_s\mathfrak p_s^{(I)}D_s$）；它**不是**“用局域化计算得到的值”。本节 `localization`（局域化）是另一技术词且高频出现，译作“局域化取值”会把 location 读成 localization，构成语义偏差。公式与结论不受影响。
- 建议改为：
  > 其中 ${\mathfrak p}_{\ell}^{(I)}$ 是背景通量在第 $\ell$ 个不动点轨迹处的取值，如同上面关于 $\bfn_I$ 的式 \eqref{nfrakpIl} 那样。

### G-04　ch27:L74、L75、L89 — `full partition function` 一处“全配分函数”一处“完整配分函数”

- 原文：ch27:L74 `\subsubsection{Full Partition Function}`；ch27:L75 “we define the **full partition function** as \cite{…}”；ch27:L89 “Notably, the **full partition function** \eqref{eq:ZnI} can be rewritten…”。对照同一对象：ch26:L159 “the definition of the **full partition function** \eqref{partition ftn zero}”；ch28:L169 “the boundary contribution to the **full partition function**”。
- 现译：ch27:L74 `\subsubsection{全配分函数}`；L75 “我们将**全配分函数**定义为 \cite{Nakajima:2005fg,Gottsche:2006bm}，”；L89 “值得注意的是，**全配分函数** \eqref{eq:ZnI} 可以用 Nekrasov 配分函数改写为”。对照：ch26:L159、ch28:L169 均作“**完整配分函数**”。
- 问题：同一 `full partition function` 在紧邻的 ch26/ch28 与 ch27 两译，且 ch27 的节标题、定义句、后文三处自洽地使用“全”，读者会误以为是两个不同对象。统计全书：`完整配分函数` 见 ch18:L36、ch21:L9/L161/L162、ch26:L159、ch28:L169、ch30:L3、ch44:L110（6 块 8 处）；`全配分函数` 仅 ch27:L74/L75/L89 与 ch48:L193（2 块 4 处）。`glossary.tsv`／冻结表无此条。建议以多数用法“完整配分函数”统一。
- 建议改为（ch27 三处）：
  > `\subsubsection{完整配分函数}`；
  > 结合微扰配分函数 \eqref{Zpert equiv} 与瞬子配分函数 \eqref{5d instanton sector}，我们将完整配分函数定义为 \cite{Nakajima:2005fg,Gottsche:2006bm}，
  > 值得注意的是，完整配分函数 \eqref{eq:ZnI} 可以用 Nekrasov 配分函数改写为
- `ch48:L193` 的“全配分函数”为同一孤例，建议一并回改；并回写 `full partition function → 完整配分函数`。

---

## A — 建议（7 条）

### A-01　ch25:L154、ch28:L52 — “开启……零模”字面直译 `turn on`，动宾搭配生硬

- 原文：excerpt ch25:L155 “it is useful to **turn on** a non-BPS zero mode for the auxiliary field”；excerpt ch28:L52 “**Turning on** the non-BPS modes \eqref{def: non-bps-h} is equivalent to”。
- 现译：ch25:L154 “为了研究穿墙公式，**开启**辅助场的一个非 BPS 零模是有用的，”；ch28:L52 “**开启**非 BPS 模 \eqref{def: non-bps-h} 等价于”。
- 问题：“开启一个（零）模”不是自然的中文物理搭配（“开启”多用于设备/开关），原意为“引入/打开该非 BPS 零模”。两处一致，应一起改。
- 建议：ch25:L154 改“为了研究穿墙公式，**引入**辅助场的一个非 BPS 零模是有用的，”；ch28:L52 改“**引入**非 BPS 模 \eqref{def: non-bps-h} 等价于”。公式与标签不动。

### A-02　ch23:L67（并 ch40:L88）— `gauged` 译“被规范化”，易与“归一化”相混

- 原文（excerpt ch23:L67）：where $\mathrm{U}(1)_+$ is **gauged**, and $\mathrm{U}(1)_-$ is a global symmetry.
- 现译（ch23:L67）：其中 $\mathrm{U}(1)_+$ **被规范化**，$\mathrm{U}(1)_-$ 是整体对称性。
- 问题：“将对称性规范化（gauging）”在中文高能物理中虽可通，但“规范化”同时是 normalization 的常用译名；本句紧邻“整体对称性”，宜把“规范对称性”说满，避免歧义。ch40:L88 的 `is gauged` 也作“被规范化”，两处一致；若要改应一起改。
- 建议：`其中 $\mathrm{U}(1)_+$ 是规范对称性（gauged），$\mathrm{U}(1)_-$ 是整体对称性。`；ch40:L88 可同步作“对角 $\mathrm{U}(1)$……是规范对称性”。

### A-03　ch27:L5 — “对应词典”偏直译

- 原文（excerpt ch27:L5 脚注）：we use the **dictionary** $n_I^{\rm here} = \tau^{\rm GNY}$.
- 现译（ch27:L5）：我们采用**对应词典** $n_I^{\rm here} = \tau^{\rm GNY}$。
- 问题：`dictionary` 此处指两文献记号的对应关系/对照表，“对应词典”读来像一本词典实体，略生硬。
- 建议：`我们采用对应关系 $n_I^{\rm here} = \tau^{\rm GNY}$。`（或“对照表”。）

### A-04　ch23:L79 — “使墙平移 $\eta$ 的上同调类”语序易误读

- 原文（excerpt ch23:L79 脚注）：…which **shifts the walls by the cohomology class of $\eta$**.
- 现译（ch23:L79 脚注）：这会使**墙平移 $\eta$ 的上同调类**。
- 问题：“平移 + 名词宾语”的线性语序容易读成“把 $\eta$ 的上同调类拿去平移”，而原意是“墙按 $\eta$ 的上同调类作平移”。不阻断理解。
- 建议：`这会使墙按 $\eta$ 的上同调类平移。`

### A-05　ch26:L31 — “在……长度标度之外仍然有效”有歧义

- 原文（excerpt ch26:L32）：Here, we are working with the LEET **valid beyond the length scale set by the coupling $g^2_{5d}$**.
- 现译（ch26:L31）：这里，我们处理的是**在耦合 $g^2_{5d}$ 所设定的长度标度之外仍然有效**的低能有效理论（LEET）。
- 问题：“在……之外”可被读成“不在该标度附近/超出其适用区间”，而原意是 IR 方向：在比耦合设定尺度**更长**的距离上仍然有效。不改变论断，但易懂性可改善。
- 建议：`这里，我们处理的是在超出耦合 $g^2_{5d}$ 所设定的长度标度（即更长距离）上仍然有效的低能有效理论（LEET）。`

### A-06　ch22:L154 — “整体系数的幂次”易与“系数”本身的幂混

- 原文（excerpt ch22:L154）：Notably the power of the overall coefficient increases with $n$ but this is cancelled by the negative power of $C_2$…
- 现译（ch22:L154）：值得注意的是，**整体系数的幂次**随 $n$ 增大，但 $C_2$ 的负幂将其抵消，从而使这一尖点给出非零贡献：
- 问题：这里指的是 $G_{D,1/2,n}$ 展开式中整体**前因子** $q_2^{(n^2+4)/8}$ 的 $q_2$ 幂次随 $n$ 增大；“整体系数的幂次”容易读成“对整体系数取幂”。不阻断理解。
- 建议：`值得注意的是，整体前因子的幂次随 $n$ 增大，但 $C_2$ 的负幂将其抵消，从而使这一尖点给出非零贡献：`

### A-07　ch26:L23 — `profile` 译“剖面”略直译

- 原文（excerpt ch26:L24）：…and $A_5^{\mathfrak t} = (A_5)_{\mathrm{U}(1)}\,\sigma_3$ has a **nontrivial profile over $X$** whose value at the fixed points are given by \eqref{eq:A5-fp-value}.
- 现译（ch26:L23）：…而 $A_5^{\mathfrak t} = (A_5)_{\mathrm{U}(1)}\,\sigma_3$ **在 $X$ 上具有非平凡的剖面**，其在不动点处的取值由 \eqref{eq:A5-fp-value} 给出。
- 问题：`profile` 指背景场在流形上的分布/轮廓；“剖面”在中文多指截面图，用于场论语境稍直译，含义仍可判断。
- 建议：`……在 $X$ 上具有非平凡的分布（轮廓），其在不动点处的取值由 \eqref{eq:A5-fp-value} 给出。`

---

## 逐块结论

| 块 | 行数 | 结论 | 需处理项（按主定位块计） |
|---|---:|---|---|
| ch22 | 168 | 忠实。强耦合尖点贡献、极限次序论断与表注全部核对；仅 1 条跨块术语统一 + 1 条措辞建议。 | G-01、A-06 |
| ch23 | 110 | 忠实。$n$ 的奇偶限定、“不能被 SW 抵消”“不必然关联 Spin$^c$”等断言完整；1 条跨块术语统一 + 2 条建议。 | G-02、A-02、A-04 |
| ch24 | 286 | **未发现需处理项**。导言、度规、$\Omega$-背景、Kähler 旋量分解、全部超对称变换公式与前后说明逐一核对；公式、引用与摘录逐字一致。 | 无 |
| ch25 | 185 | 忠实。实性条件、纯虚辅助场的放宽、规范丛分裂、$A_5$/Coulomb 参数平移与剩余超对称完整；1 条语义 G + 1 条措辞 A（后者并涉 ch28）。 | G-03、A-01 |
| ch26 | 167 | 忠实。有限维积分的各个要素、正则化围道、伪 BPS 轨迹、微扰级数与解析延拓全部对应；2 条措辞建议。 | A-05、A-07 |
| ch27 | 253 | 忠实。递推关系、全配分函数定义、非等变极限、$H=-i\pi a$、注记中的反例与脚注全部核对；1 条跨块术语统一 + 1 条措辞建议。 | G-04、A-03 |
| ch28 | 211 | 忠实。有界性假设、围道与误差函数、等变穿墙公式、Heaviside 阶跃函数均对应；无主定位问题（仅 A-01 副定位）。 | 无（副：A-01） |

（逐块计数按问题的主定位块计；G-01 涉 ch40:L3/L49，G-02 涉 ch21:L71/L76/L125，G-04 涉 ch26:L159/ch28:L169 及 ch48:L193，A-01 涉 ch25:L154 与 ch28:L52，A-02 涉 ch40:L88，均见条目内所列。）

## 合计

- **S：0 条**
- **G：4 条**（G-01 ~ G-04）
- **A：7 条**（A-01 ~ A-07）

## 建议 Lead 优先回改的 Top 5

1. **ch27:L74、L75、L89** — “全配分函数”应统一为“完整配分函数”（ch26:L159、ch28:L169 及 ch18/ch21/ch30/ch44 均为“完整”，ch27、ch48 为孤例）。
2. **ch22:L17** — “微扰 BPS 方程”宜改“扰动 BPS 方程”，与 ch40:L3/L49 的“扰动 Seiberg–Witten 方程”一致，避免与 `perturbative`=微扰 混同。
3. **ch25:L139** — “局域化取值”把 `localized at`（位于）误读成 `localization`；改“位于第 $\ell$ 个不动点轨迹处的取值”。
4. **ch23:L102** — “普适耦合”与 ch21:L76/L125“普遍耦合”、L71“普遍形式”不一致；建议统一取“普适”，回改 ch21 并把 `universal couplings → 普适耦合` 回写词表。
5. **ch25:L154、ch28:L52** — “开启……零模”改“引入……零模”。

---

### 审校附记（不构成问题）

- **作者源疑似笔误／表述张力均照录，不作译错**：ch22:L32 的“$U_2$ 与 $U_4$ 合并”与全块 $U_1,U_2,U_3$／$\gamma_2,\gamma_4$ 的编号不一致；ch22:L166 正文“$\mathbb{CP}^2$ 的 SW 不变量不存在”与脚注“$\mathbb{CP}^2$ 的非零 SW 不变量”的措辞张力；ch27:L16 的 $L_Y=\lambda_j'-i$ 缺 $(s)$；ch28:L111 的 $g_{\bfk,\bfmu,\bfn}$ 下标次序与式 \eqref{eq:g-with-nonzero-h} 第一等式的 $1/\CR$ 因子、第二等式的 $h$ 重标度；ch28:L152 的 $\text{sgn}(\eta)$ 与 L158–L159 的误差函数自变量不一致。译文与摘录公式逐字一致，未擅改，留作者／Lead 裁决。
- **公式内英文说明语**：ch22:L10–L13 的 `\text{or}`、ch22:L27–L29 的 `\text{ at }` 与 `\text{width}` 保留英文。查全书：ch05、ch06、ch16、ch18、ch31、ch44 等亦同样保留 `\text{ at/for/or/and/while holding}` 等公式内连接词，属现行统一体例；且位于对齐公式内部，本报告不计为问题。若 Lead 决定统一翻译公式内说明语（如 ch12:L9 先例），应全局一并处理，而非只改本块。
- **“二阶 mock 模形式”（ch22:L110、L154）**：`second order mock modular form` 为 `mock modular form` 的既有词表项的补足成分，译法与 ch22 上下文一致，不计问题；建议回写 `second order mock modular form → 二阶 mock 模形式`。
- **“带平移的多单极子方程”（ch22:L166）**：`shifted` 在 ch40 作“平移”（墙的平移、平移后的墙），ch22 此处作“带平移的”与之相容；`multi-monopole equations` 按词表作“多单极子方程”，不计问题。
- **“未包含”的检查项**：本区间没有出现 `Hilbert scheme` 的正文散文（只在 `\ref{app:Loc Hilbert Schemes}` 标签中）；没有“万有丛/万有联络”的正文表述；这些冻结词在本块无可报。
