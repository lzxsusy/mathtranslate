# SY02-225 ch01–ch07 独立语义审校报告

- 审校对象：`源码/chunks/ch01.tex`–`ch07.tex`（共 1028 行），逐行对照 `工程文件/work/excerpts/ch01.tex`–`ch07.tex`（作者源 K-DW.tex §1 全部 + §2 前半）。
- 审校方式：只审不译。七块全部逐段读完；自然语言逐句与英文核对（含脚注、列表项、致谢），公式只抽看、不重复机械保真检查；label/ref/cite/公式 token 视为机械保真，不在此报告。未改动译文、共享表或其他任何文件，不做 git。
- 分级：**S** 严重（数学/物理结论错、否定/条件/量词/情态被改、整句遗漏、无依据增译、术语张冠李戴等）；**G** 一般（语义偏差但结论大体不变、显著翻译腔、指代不明、与冻结术语不一致等）；**A** 建议（可更准确/通顺，不阻断）。
- 行号：均指 `源码/chunks/chNN.tex` 的 1-based 行号；另附摘录行号供核。原文摘句只截取相关片段。

## 总览

| 块 | 译文行数 | S | G | A | 结论 |
|---|---:|---:|---:|---:|---|
| ch01 | 53 | 0 | 1 | 3 | 语义忠实；一处显著翻译腔，三处措辞/术语可改进 |
| ch02 | 21 | 0 | 1 | 1 | 语义忠实；一处 "delicate" 误译，一处修饰关系可理顺 |
| ch03 | 45 | 0 | 0 | 1 | 未发现语义问题；一处术语词尾不完整 |
| ch04 | 208 | 0 | 0 | 1 | 未发现语义问题；一处措辞可更准确 |
| ch05 | 232 | 0 | 0 | 3 | 未发现语义问题；三处措辞/术语统一建议 |
| ch06 | 229 | 0 | 1 | 3 | 语义忠实；一处与冻结表 cycle=闭链 不一致，三处措辞建议 |
| ch07 | 240 | 0 | 2 | 2 | 语义忠实；两处与冻结表不一致（cycle、duality frame），两处措辞建议 |
| **合计** | **1028** | **0** | **5** | **14** | **共 19 项；无 S 级问题** |

> 说明：A-09 涉及 ch05 与 ch07 的同一术语，计入 ch05 名下，ch07 行号已在条目中列出。

---

## ch01（53 行）— S 0 / G 1 / A 3

### G-01（ch01:L3；摘录 L3）
- **原文摘句**：`A small sample of papers in this subject is \cite{...}.`
- **现译**：`本领域论文的一个小样本是 \cite{...}。`
- **问题说明**："a small sample of papers" 直译为"论文的一个小样本"，"小样本"是统计学用语，中文里读来像"少数论文样本"，且"论文的一个小样本是[文献]"句式生硬，属显著翻译腔（G）；语义可懂，故不升 S。
- **建议改法（可直接替换）**：`本领域的部分代表性论文见 \cite{...}。`

### A-01（ch01:L12；摘录 L12）
- **原文摘句**：`as a function of a dimensionless measure of the circumference of the circle, denoted $\CR$, and defined in Eq. \eqref{eq:CR=RLambda} below.`
- **现译**：`它是圆周的一个无量纲周长度量的函数，该度量记为 $\CR$，并由下文式 \eqref{eq:CR=RLambda} 定义。`
- **问题说明**："一个无量纲周长度量""该度量"接连出现，"度量"在前句末尾既指周长又指记号，读来叠床架屋；"无量纲周长度量"也容易被读成"周长的长度量"。
- **建议改法**：`我们将着重计算配分函数；它是圆周的无量纲周长度量 $\CR$（定义见下文式 \eqref{eq:CR=RLambda}）的函数。`（保留原 `\CR`、`\eqref`。）

### A-02（ch01:L13；摘录 L13）
- **原文摘句**：`under proper identifications (spelled out in Sec. \ref{sec:ThePartitionFunction})`
- **现译**：`在适当的等同关系（详见第 \ref{sec:ThePartitionFunction} 节）下`
- **问题说明**："identifications" 在此指把物理侧的参数/表达与数学结果对应、识别起来，"等同关系"听起来像两类对象被宣布为等同，语义略偏，属可改进的措辞。
- **建议改法**：`在适当的对应（详见第 \ref{sec:ThePartitionFunction} 节）下` 或 `在把两侧参数适当识别（详见第 \ref{sec:ThePartitionFunction} 节）之后`。

### A-03（ch01:L42；摘录 L42）
- **原文摘句**：`Here $S^+$ is the spin bundle on the moduli space of instantons.`
- **现译**：`这里 $S^+$ 是瞬子模空间上的 spin 丛。`
- **问题说明**：`glossary.tsv` 有 "spinor bundle｜旋量丛……本稿统一旋量丛"；$S^+$ 即正旋量丛，后文 ch12、ch13 等处均作"旋量丛"（本项目 ch11 亦见 "spin 丛" 写法）。ch01 此处与冻结表及后文不一致；因原文用词为 "spin bundle" 且 "spin 结构/流形" 按表保留拉丁，故列 A 供 Lead 定夺。
- **建议改法**：`这里 $S^+$ 是瞬子模空间上的旋量丛（spinor bundle）。` 若 Lead 决定全稿保留"spin 丛"，请在术语表登记并统一 ch11 等处的写法。

**ch01 块结论**：译文语义忠实、句子完整，未见漏译、否定/条件/量词改动或增译；无 S。主要问题是 L3 的翻译腔（G-01）及三处措辞/术语（A-01～A-03）。

---

## ch02（21 行）— S 0 / G 1 / A 1

### G-02（ch02:L19；摘录 L19）
- **原文摘句**：`The resulting expression is extremely delicate. It turns out that localization directly to the BPS locus is too singular.`
- **现译**：`由此得到的表达式极其精细。事实证明，直接局域化到 BPS 轨迹过于奇异。`
- **问题说明**："delicate" 在这里是"脆弱、极易出问题、极其微妙"，紧接下句"过于奇异"的转折正是说明其不可直接使用；译作"精细"变成"精确、细致"之义，语义偏差（G）。结论（不能直接用）仍可从上句上下文读出，故不升 S。
- **建议改法**：`由此得到的表达式极其微妙（极易出问题）。` 或 `由此得到的表达式极其脆弱。`

### A-04（ch02:L18；摘录 L18）
- **原文摘句**：`... and of a lift of the background flux $\bfn_I$ to equivariant cohomology $\mathfrak{p}^{(I)}$. See Eqs. \eqref{eq:Zee-QM-Equiv} and \eqref{eq:nfrakp}.`
- **现译**：`……与背景通量 $\bfn_I$ 到等变上同调 $\mathfrak{p}^{(I)}$ 的提升的函数。见式 \eqref{eq:Zee-QM-Equiv} 和 \eqref{eq:nfrakp}。`
- **问题说明**：原句中 $\mathfrak{p}^{(I)}$ 是"背景通量提升到等变上同调"所得的提升本身的记号（式 \eqref{eq:nfrakp}），并非上同调群。现译语序把 $\mathfrak{p}^{(I)}$ 紧接在"等变上同调"之后，易读成"到等变上同调 $\mathfrak{p}^{(I)}$"，修饰关系错位。
- **建议改法**：`……以及背景通量 $\bfn_I$ 提升到等变上同调所得的 $\mathfrak{p}^{(I)}$ 的函数。见式 \eqref{eq:Zee-QM-Equiv} 和 \eqref{eq:nfrakp}。`

**ch02 块结论**：整体语义忠实，条件、否定（`do not commute`、`is not a ultraviolet complete theory`、`not the same as` 等）均保留正确；无 S。仅 G-02 一处误译、A-04 一处修饰关系建议。

---

## ch03（45 行）— S 0 / G 0 / A 1

### A-05（ch03:L3；摘录 L3）
- **原文摘句**：`including nontrivial identities for the Nekrasov partition, described in App. \ref{app:NekPartProps}`
- **现译**：`其中包括附录 \ref{app:NekPartProps} 所描述的关于 Nekrasov 配分的非平凡恒等式`
- **问题说明**：原文此处省作 "Nekrasov partition"（疑脱 "function"），但中文"配分"单用不成词，且冻结术语为"Nekrasov 配分函数"（`glossary.tsv`）。建议补足词尾，不增原文内容；不按原文笔误另计。
- **建议改法**：`其中包括附录 \ref{app:NekPartProps} 所描述的关于 Nekrasov 配分函数的非平凡恒等式`

**ch03 块结论**：未发现需处理项之外的语义问题（S 0 / G 0）；审慎情态（`cannot be correct`、`very likely to be correct`、`not obviously consistent`）与让步语气均保留正确，列表与致谢完整。仅 A-05 一处术语词尾建议。

---

## ch04（208 行）— S 0 / G 0 / A 1

### A-06（ch04:L100；摘录 L100）
- **原文摘句**：`is independently supersymmetric under the transformations \eqref{eq:5dSUSY-TMNS} for $X_5 = \mathbb{R}^5$.`
- **现译**：`它在变换 \eqref{eq:5dSUSY-TMNS} 下独立地具有超对称性。`（句首另有 "对于 $X_5 = \mathbb{R}^5$，"）
- **问题说明**："independently supersymmetric" 是说这一 Chern–Simons 作用量本身也（分别）超对称，不依赖混合项；"独立地具有超对称性"容易被读成"具有一种独立的超对称性"，语义不清。
- **建议改法**：`对于 $X_5=\mathbb{R}^5$，它在变换 \eqref{eq:5dSUSY-TMNS} 下本身也是超对称的。` 或 `……下分别保持超对称。`

**ch04 块结论**：逐段核对（含 4 个作者脚注、两处作用量公式的语言衔接、四种实在性条件、正向/反向约化措辞），未发现漏译、否定/限定改错或术语张冠李戴；S 0 / G 0。仅 A-06 一处措辞建议。原文 "a 3d Chern–Simons form" 是否应为 "3-form" 属作者源疑点，照译未计。

---

## ch05（232 行）— S 0 / G 0 / A 3

### A-07（ch05:L21；摘录 L21）
- **原文摘句**：`Notice that $\text{Li}_3(e^{-2\fa})$ is single-valued when ${\rm Re}(\fa)>0$ but exhibits monodromy upon analytic continuation.`
- **现译**：`注意，当 ${\rm Re}(\fa)>0$ 时 $\text{Li}_3(e^{-2\fa})$ 是单值的，但在解析延拓下会呈现单值变换。`
- **问题说明**："exhibits monodromy" 是"出现单值性 / 发生单值变化（不再单值）"，与前半句"是单值的"构成转折；"呈现单值变换"字面上像"展示出一个单值变换"，对比不鲜明。
- **建议改法**：`注意，当 ${\rm Re}(\fa)>0$ 时 $\text{Li}_3(e^{-2\fa})$ 是单值的，但在解析延拓下会出现单值性（monodromy，即不再单值）。`（保留原数学 token。）

### A-08（ch05:L97；摘录 L97）
- **原文摘句**：`and in the limit specified below \eqref{eq:4dlimit-two}, we obtain exactly the same 4d instanton prepotential but with $a \to \tilde{a}$.`
- **现译**：`而在 \eqref{eq:4dlimit-two} 下方所指定的极限下，我们得到完全相同的四维瞬子预势，只是 $a \to \tilde{a}$。`
- **问题说明**："below" 修饰 "specified"（下面所指定的）；译文把它放在式号与"所指定"之间，读成"式号的字面下方"，对中文读者造成不必要的停顿。
- **建议改法**：`而在下面由式 \eqref{eq:4dlimit-two} 所指定的极限下，我们得到完全相同的四维瞬子预势，只是 $a \to \tilde{a}$。`

### A-09（ch05:L163；并见 ch07:L12（三见）、ch07:L15（一见））（摘录 ch05:L163、ch07:L12、L15）
- **原文摘句**：`the ring generated by the action of the deck transformation` / `Let $g$ be the deck transformation, and $C[g]$ the ring of deck transformations.`
- **现译**：ch05:L163 `由覆盖变换作用生成的环`；ch07:L12 `设 $g$ 为覆盖变换，$C[g]$ 为覆盖变换环`；而 ch02:L5、ch06:L44、ch06:L150 均作"覆叠变换"。
- **问题说明**：同一术语 deck transformation 在 ch02/ch06 与 ch05/ch07 两套译法并存，属统稿层面的术语不统一（非冻结表条目，故列 A）。
- **建议改法**：全稿统一为"覆叠变换"：ch05:L163、ch07:L12（三处）及 ch07:L15 的"覆盖变换"改为"覆叠变换"，并请在术语表登记。例：ch07:L12 `设 $g$ 为覆叠变换，$C[g]$ 为覆叠变换环。`

**ch05 块结论**：七块中篇幅第二大，逐段核对预势、四维/五维极限、第二四维极限、SW 曲线与微分、四条奇点分支、周期与局部参数、单值变换等；小量展开与极限号、$\pm$、否定（"只含偶次幂"、"并不相同"等）均忠实。S 0 / G 0。仅 A-07、A-08 措辞与 A-09 跨块术语统一建议。

---

## ch06（229 行）— S 0 / G 1 / A 3

### G-03（ch06:L16；并见 ch06:L229；摘录 L16、L229）
- **原文摘句**：`We may choose an ordered basis for $H_1$ of this curve such that the $\tilde A$-cycle encircles 1 and $1/\CK$, and the $\tilde B$-cycle encircles $1/\CK$ and $-1/\CK$.` / `the integration of $\lambda$ around the A-cycle gives a shift ...`
- **现译**：`使得 $\tilde A$-圈环绕 1 和 $1/\CK$，而 $\tilde B$-圈环绕 $1/\CK$ 和 $-1/\CK$。` / `沿 A-圈积分 $\lambda$ 会使 ...`
- **问题说明**：`glossary.tsv` 明定 "cycle=闭链"（"cycle=闭链；不写一维循环"）；同一稿件 ch05:L208、L214 已用"A 闭链 / B 闭链 / 闭链 $C$"，ch06 却作"$\tilde A$-圈 / $\tilde B$-圈 / A-圈"，与冻结表及前后文不一致。"圈"在中文数学语境多指圆周/环路，易与闭路混淆。
- **建议改法**：ch06:L16 改为 `……使得 $\tilde A$-闭链环绕 1 和 $1/\CK$，而 $\tilde B$-闭链环绕 $1/\CK$ 和 $-1/\CK$。`；ch06:L229 改为 `沿 $A$-闭链积分 $\lambda$ 会使 $\mathfrak{a}$ 产生 $\pi i$ 的平移。`

### A-10（ch06:L37；摘录 L37–L38）
- **原文摘句**：`(and a branch point at $\ttu=\infty$ if we try to compactify the $\ttu$ plane)`
- **现译**：`（而若我们试图紧化，则在 $\ttu=\infty$ 处还有一个分歧点，此时紧化的是 $\ttu$ 平面）`
- **问题说明**：原文条件从句"若要紧化 $\ttu$ 平面"被拆成两句并后置补出；"紧化"首次出现时没有对象，第二次才补"紧化的是 $\ttu$ 平面"，行文拖沓。
- **建议改法**：`（而若我们试图紧化 $\ttu$ 平面，则在 $\ttu=\infty$ 处还有一个分歧点）`

### A-11（ch06:L146；摘录 L147）
- **原文摘句**：`Note that one of the Gamma functions suppresses terms where $s+k$ is odd.`
- **现译**：`注意，其中一个 Gamma 函数会消去 $s+k$ 为奇数的项。`
- **问题说明**："suppresses" 是"压制 / 使不贡献"；技术上是 Gamma 函数的极点使这些项为零。"消去"像主动删掉某项，语气过强且略拟人化。结论（这些项为零）不变。
- **建议改法**：`注意，其中一个 Gamma 函数会压制 $s+k$ 为奇数的项（使其为零）。`

### A-12（ch06:L208；摘录 L209）
- **原文摘句**：`However, their series expansions in $R$ near $R=0$ coincide up to $\CO\left(R^2\right)$.`
- **现译**：`然而，它们按 $R$ 的级数展开在 $R=0$ 附近直到 $\CO\left(R^2\right)$ 阶都相同。`
- **问题说明**："up to $O(R^2)$" 意为"相差不超过 $O(R^2)$"（即到 $R^1$ 阶一致）；"直到 $O(R^2)$ 阶都相同"通常会被读成连 $R^2$ 项也相同，量级表述偏强，属精确性措辞问题。
- **建议改法**：`然而，它们按 $R$ 的级数展开在 $R=0$ 附近相差不超过 $\CO\left(R^2\right)$。`

**ch06 块结论**：逐段核对模参数化、分歧点与判别式、$v$ 的展开与 $\tau\to\tau+4$ 变换、四维极限等；否定与限定（"不包含这些分歧点"、"仅在收敛域内"、"没有 $q$ 负幂次"等）和上下界方向均正确，脚注与跨行公式衔接完整。S 0 / G 1（G-03 为冻结术语不一致）。A-10～A-12 为可读性/精确性建议。

---

## ch07（240 行）— S 0 / G 2 / A 2

### G-04（ch07:L15；摘录 L15）
- **原文摘句**：`The different cycles in the cover correspond to different branches of the logarithm needed to define $\fa$. Adding KK charge $q_K$ corresponds to shifting the cycle on the cover by the deck transformation $g^{q_K}$.`
- **现译**：`覆盖中不同的圈对应于定义 $\fa$ 所需的对数的不同分支。加上 KK 电荷 $q_K$ 相当于把覆盖上的圈按覆盖变换 $g^{q_K}$ 平移。`
- **问题说明**：同样违反 `glossary.tsv` 冻结条目 "cycle=闭链"；此处 "cycles in the cover / the cycle on the cover" 是闭链。ch05 已统一作"闭链"。
- **建议改法**：`覆盖中不同的闭链对应于定义 $\fa$ 所需的对数的不同分支。加上 KK 电荷 $q_K$ 相当于把覆盖上的闭链按覆叠变换 $g^{q_K}$ 平移。`（"覆叠变换"见 A-09。）

### G-05（ch07:L50；摘录 L50）
- **原文摘句**：`The charge vectors associated with massless states depend on the duality frame. We will work in the duality frame where ...`
- **现译**：`与无质量态相关的电荷向量依赖于对偶框架。我们将在如下对偶框架中工作：...`
- **问题说明**：`glossary.tsv` 明定 "duality frame=对偶标架"；ch05:L205、ch06:L21 也均作"对偶标架"，此句两见"对偶框架"，与冻结表及前文不一致（G）。
- **建议改法**：`与无质量态相关的电荷向量依赖于对偶标架。我们将在如下对偶标架中工作：...`（同段其余内容不动。）

### A-13（ch07:L19；摘录 L19）
- **原文摘句**：`Among the occupied charges are four independent charge vectors with simple physical interpretations \cite{Seiberg:1996bd}:`
- **现译**：`在被占据的电荷中，有四个具有简单物理解释的独立电荷向量 \cite{Seiberg:1996bd}：`
- **问题说明**："occupied charges" 直译"被占据的电荷"不是中文物理常用说法（实指该理论中出现的电荷类）；读者需回看英文才懂。
- **建议改法**：`在理论中出现的电荷里，有四个具有简单物理解释的独立电荷向量 \cite{Seiberg:1996bd}：` 或 `以下四个独立电荷向量具有简单的物理解释 \cite{Seiberg:1996bd}：`

### A-14（ch07:L26；摘录 L26）
- **原文摘句**：`In a suitable chamber, there are BPS states with only $q_K$ charge.`
- **现译**：`在适当的腔中，存在仅带 $q_K$ 电荷的 BPS 态。`
- **问题说明**：此处的 "chamber" 指参数空间中被墙分开的区域（BPS 守恒律分区），不是物理"空腔/共振腔"；单字"腔"易生歧义。
- **建议改法**：`在适当的分区（chamber）中，存在仅带 $q_K$ 电荷的 BPS 态。` 或 `在适当的 BPS 腔（chamber）中，……`

**ch07 块结论**：逐段核对 BPS 电荷向量、中心荷、周期/对偶可观测量、耦合、单值变换恒等式、$v$ 的展开、$w$ 与 $C$ 的两种展开次序；否定、极限次序、范围（"只含正幂次"、"没有负幂次"等）与 $\CR\leftrightarrow\CR^{-1}$ 反对称等均忠实，无 S。G-04、G-05 为冻结术语不一致；A-13、A-14 为措辞建议。另：A-09 所列"覆盖变换"在本块 L12（三见）、L15（一见）亦应统一为"覆叠变换"。

---

## 合计

- **S = 0，G = 5，A = 14；合计 19 项。**
- 未发现漏译整句/整段、无依据增译、公式或编号被改、否定/条件/量词/时态情态被改、术语张冠李戴导致数学物理结论错误的情形。七块的自然语言与英文原句基本一一对应，译文整体忠实、完整；问题集中在少数措辞、一处词义误译（G-02）和几处与 `glossary.tsv` 冻结条目/前后文不一致的术语（G-03～G-05、A-03、A-09）。

## 最需要 Lead 回改的 Top 5

1. **ch07:L50**：两处"对偶框架"→"对偶标架"（冻结表 `duality frame=对偶标架`；ch05:L205、ch06:L21 已用"标架"）。
2. **ch06:L16、ch06:L229、ch07:L15**：cycle 的译名"圈（$\tilde A$-圈、$\tilde B$-圈、A-圈）"→"闭链"（冻结表 `cycle=闭链`；ch05:L208/L214 已统一）。
3. **ch02:L19**："极其精细"→"极其微妙（极易出问题）"；`delicate` 被误译为"精细"，是本次唯一的实质性词义误译。
4. **ch01:L42**："spin 丛"→"旋量丛（spinor bundle）"（冻结表 `spinor bundle=旋量丛，本稿统一旋量丛`；项目内 ch11 同写法建议一并统一）。
5. **ch01:L3**："本领域论文的一个小样本是……"→"本领域的部分代表性论文见……"（显著翻译腔，最易被读者察觉）。

> 次优先（可与上列一并处理）：ch03:L3 "Nekrasov 配分"补足为"Nekrasov 配分函数"；ch05:L163、ch07:L12/L15 "覆盖变换"统一为"覆叠变换"；ch07:L26 "腔"→"分区（chamber）"。

## 未计入的作者源自身问题（照译，不作翻译缺陷计）

- ch04:L90 原文 `a 3d Chern-Simons form`（是否本意为 3-form）存疑，译文照字面"三维 Chern–Simons 形式"；源疑点，不计。
- ch03:L3 原文 `Nekrasov partition` 疑脱 `function`；仅按 A-05 建议补足中文词尾，不作源笔误计。
- ch07:L239 原文 `the expansions for $v(\tau,\CR)$ in Eqs. \eqref{wq} and \eqref{wR}` 实指 $w$ 的两种展开（\eqref{wq}、\eqref{wR} 均为 $w$ 的级数），系源文自身指代疑误；译文照译，不计。
- ch05:L97 英文 `below \eqref{eq:4dlimit-two}` 的语序本身别扭，译文承其结构；仅按 A-08 给出可读性建议，不计源笔误。
