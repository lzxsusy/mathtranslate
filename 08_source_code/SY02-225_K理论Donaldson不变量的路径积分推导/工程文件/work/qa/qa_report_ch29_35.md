# SY02-225 语义审校报告：ch29–ch35（§9 尾、§10 展望、附录 A–C）

- 审校对象：`源码/chunks/ch29.tex`–`ch35.tex`（中文）逐段对照 `工程文件/work/excerpts/ch29.tex`–`ch35.tex`（英文摘录）。
- 作者源范围：`K-DW.tex` 第 5212–6370 行。**范围说明**：该区间实际覆盖 §9 尾三小节（从环面局域化到 U-平面积分／谜题／CP^2 的等变局域化与展开）、§10 展望，以及附录 A（旋量约定）、B（模形式）、C（四维 N=2 SU(2) SYM 的 Seiberg–Witten 解）；附录 D「序参量 U 的精确结果」从作者源第 6371 行起，为 **ch36**，不在 ch29–ch35 内，本报告未审。请 Lead 如需一并安排 ch36。
- 方法：逐行读取七块摘录与译文；自然语言（标题、正文、列表、脚注、图表标题）逐句对照，逐处核对连接词、否定、条件、限定、量词、时态情态、指代、专名与术语；公式仅抽查语义对应与符号指向。七块行数全部逐行对齐；除 `{\footnotesize…}`、`{\small…}`、`{\scriptsize…}` 等排版字号包裹及全半角标点外，凡未含汉字的行与摘录逐字符一致，未发现公式 token 被改动（机械对账由脚本负责，本报告不重复报告 token）。
- 位置约定：`chNN:Lx` 均指**译文块** `源码/chunks/chNN.tex` 的 1-based 行号；因七块与摘录逐行同号，摘录行号相同，必要时另行标出。
- 已查阅：`术语冻结.md`、`glossary.tsv`（grep）、各块 `handoff/chNN.md`（术语与疑点部分）。

| 块 | 译文行数 | 摘录行数 | 主题 | S | G（按主定位） | A | 条目 |
|---|---:|---:|---|---:|---:|---:|---|
| ch29 | 199 | 199 | §9：从环面局域化到 $U$-平面积分 | 0 | 1 | 1 | G-01、A-01 |
| ch30 | 69 | 69 | §9.6：谜题 | 0 | 0 | 1 | A-02 |
| ch31 | 243 | 243 | §9.7：$\mathbb{CP}^2$ 的等变局域化与展开 | 0 | 1 | 1 | G-02、A-03 |
| ch32 | 66 | 66 | §10：展望（并转入附录） | 0 | 1 | 0 | G-03；副 G-02 |
| ch33 | 318 | 318 | 附录 A：旋量约定 | 0 | 0 | 1 | A-04 |
| ch34 | 192 | 192 | 附录 B：模形式（Jacobi theta 与 Appell–Lerch 和） | 0 | 2 | 0 | G-05、G-06 |
| ch35 | 72 | 72 | 附录 C：四维 Seiberg–Witten 解 | 0 | 1 | 1 | G-04、A-05；副 G-03 |
| **合计** | **1159** | **1159** | | **0** | **6** | **5** | G-01～G-06；A-01～A-05 |

（G-02 并涉 ch31:L136、ch32:L57；G-03 并涉 ch32:L48、ch35:L3。块表按主定位计，故各块 G 之和 6 与条目总数 6 一致。）

## 总评

七块译文整体忠实度很高：**未发现 S 级问题。** 没有整段遗漏、无依据增译、否定或条件被反转、量词/时态情态被改、公式或编号被改、术语张冠李戴、句子不可理解的情形。尤其重点核对的 §9.6「谜题」（ch30）与 §10「展望」（ch32），作者明言的未确定、不一致、待论证、留待未来、猜想、提议与研究挑战都按原样保留，没有任何一处被译成已解决或已证明（逐条证据见下）。

需要 Lead 处理的主要是 6 条 G：strange duality 跨块两译、SW 曲线/几何缩写与冻结表冲突、ch35 两处沿用源文小写 `$u$-平面`、两处明显翻译腔，以及 ch29 一句的句法歧义；另有 5 条 A 级措辞建议。G-03、G-04 牵涉源文写法或全书既有习惯，条目中已注明裁决口径。

---

## S — 严重（0 条）

未发现。七块中没有结论被改动、限定被删、整句遗漏或增译。

### 重点复核：§9.6 谜题与 §10 展望的未决语气（均忠实保留）

**ch30（谜题）**

| 行 | 原文要点 | 现译要点 | 判定 |
|---|---|---|---|
| L7 | `remain undetermined`；`we can formulate a few natural conjectures` | 「仍未确定」；「仍可……提出若干自然的猜想」 | 未定与猜想均保留 |
| L16 | `must be projective`；`never coincide`；`cannot be correct` | 「必须是射影的」；「从不重合」；「不可能正确」 | 强否定、必要条件完整 |
| L36 | `do not agree` | 「并不一致」 | 保留 |
| L55–L56 | `arbitrary negative powers`；`must be carefully revisited` | 「含有任意负幂」；「必须仔细重新审视」 | 保留 |
| L60 | `may lead to different BPS equations` | 「可能导致不同的 BPS 方程」 | 情态保留 |
| L61 | `remains to be clarified in our case` | 「在我们的情形中仍有待阐明」 | 保留 |
| L62 | `We have assumed`；`needs justification` | 「我们假设」；「仍需论证」 | 假设未升格为结论 |
| L63 | `was not derived from the BPS equations`；`It is conceivable that` | 「并未从 BPS 方程导出」；「可以设想」 | 否定与推测均保留 |
| L66 | `We leave a complete path integral derivation … for future work` | 「我们将……的完整路径积分推导留待未来的工作」 | 明确未完成 |

**ch32（展望）**

| 行 | 原文要点 | 现译要点 | 判定 |
|---|---|---|---|
| L6 | `might prove fruitful` | 「并可能证明是富有成果的」 | 情态保留 |
| L14 | `remains an open problem for future investigation`；`could in principle be extended`；`may lead to` | 「仍然是……开放问题」；「原则上……可以推广到」；「可能使人们进一步洞察」 | 未决与研究提议保留 |
| L18 | `It would also be desirable to extend`；`provided they admit` | 「……也将是可取的」；「前提是它们容许」 | 提议与条件保留 |
| L19、L24 | `It is natural to conjecture`；`we expect`；`it would be valuable to compare` | 「自然可以猜想」；「我们预期」；「进行比较将是有价值的」 | 保留 |
| L26 | `conceptually feasible but might present significant technical challenges` | 「概念上可行，但可能带来相当大的技术挑战」 | 保留 |
| L30、L34、L36 | `one could study`；`should give`；`We expect` | 「人们可以研究」；「应当给出」；「我们预期」 | 保留 |
| L38、L48–L49 | `would be`；`should also be computable`；`should be spelled out` | 「将是」；「也应当可以……计算得到」；「应当阐明」 | 保留 |
| L51–L52 | `should then indicate`；`we hope`；`we would anticipate`；`will uncover … issues` | 「应当进而表明」；「我们希望」；「我们预期」；「将会揭示……问题」 | 保留 |
| L57 | `is work in progress and conjectured` | 「仍在研究之中，并……作为猜想提出」 | 保留为在研猜想 |
| L62 | `It would be interesting to establish` | 「……建立这些等价关系，将会是很有意思的」 | 保留为提议 |

结论：两块的开放问题、猜想、假设与未来工作均未被弱化或改成已解决；未发现需改写的 S 级语气问题。

---

## G — 一般（6 条）

### G-01　ch29:L48（摘录 L48）— 「用预势表示式 …」连读造成句法歧义

- 原文：`From Eqs. \eqref{prepotential} and \eqref{prepotential2}, we can express the second line in Eq. \eqref{integrand in a} in terms of the prepotential,`
- 现译：`由式 \eqref{prepotential} 与 \eqref{prepotential2}，我们可以用预势表示式 \eqref{integrand in a} 中的第二行，`
- 问题：原句结构是 `express [the second line in Eq. (integrand in a)] in terms of the prepotential`。译文「用预势表示式 \eqref{integrand in a} 中的第二行」中，「预势表示式」可被连读成「预势表示式（的）」，也可被读成「用预势［来］表示［式 … 中的第二行］」；「in terms of the prepotential」这个状语和它修饰的动词之间没有停顿或虚词，初读容易把 \eqref{integrand in a} 误认为「预势表示式」的编号。后文公式可帮助回读，结论未变，但属明显翻译腔/句法障碍，列 G。
- 建议改为：
  > 由式 \eqref{prepotential} 与 \eqref{prepotential2}，我们可以用预势来表示式 \eqref{integrand in a} 中的第二行，

  （仅加「来」断开「用预势／表示」；或作「用预势将式 \eqref{integrand in a} 中的第二行表示出来」。原引用与标签不动。）

### G-02　ch31:L136 与 ch32:L57 — `strange duality` 跨块两译： 「奇异对偶」／「Strange 对偶」

- 原文（ch31:L136）：`The explicit expressions also suggest an equivariant version of ``strange duality'', which is roughly a relation among K-theoretic invariants under exchange of $n_I$ and the Chern character of the gauge bundle.`
- 原文（ch32:L57）：`\item Strange duality: Roughly speaking, this duality exchanges the K-theory class of the gauge bundle with the K-theory class determining the determinant line bundle \cite{Gottsche2015, Gottsche:2016}.`
- 现译（ch31:L136）：`这些显式表达式还暗示了“奇异对偶”（strange duality）的等变版本；它大致是 K 理论不变量在交换 $n_I$ 与规范丛的 Chern 特征标时的一种关系。`
- 现译（ch32:L57）：`Strange 对偶：粗略地说，这一对偶将规范丛的 K 理论类与决定行列式线丛的 K 理论类互换……`
- 问题：同一术语在相邻两块出现两种写法；ch32 还把英文形容词「Strange」夹进中文句法（「Strange 对偶：」），读者会以为是另一个概念。`glossary.tsv` 目前未收此条，两个译手的 handoff 都已标「待 Lead 裁决」，QA 建议现在统一。
- 建议：以 ch31 的中文定名为准统一，首现括注大写英文：
  - ch31:L136：`“奇异对偶”（Strange duality）`；
  - ch32:L57：`奇异对偶（Strange duality）：粗略地说，……`；
  - 并回写 glossary：`strange duality → 奇异对偶（首现括注 Strange duality）`。

### G-03　ch32:L48、ch35:L3 — 「SW 曲线／SW 几何」与冻结表 `Seiberg–Witten 曲线／几何` 不一致（全书既有用法的统一问题）

- 原文（ch32:L48）：`… the series \eqref{eq:EllGenGenSer} should also be computable from the LEET on $X$, derivable via SW curves. Indeed, for $X_6=X \times E$, the SW geometry of the effective 4d theory obtained by compactification along $E$ has been discussed in \cite{Ganor:1996pc,Braden:2003gv,Closset:2023pmc}.`
- 原文（ch35:L3）：`We review some aspects of $\CN=2$ $\mathrm{SU}(2)$ SYM in four dimensions. There are multiple conventions for the SW curve and related observables \cite{Seiberg:1994aj, Seiberg:1994rs, Klemm:1994qs, Argyres:1994xh}.`
- 现译（ch32:L48）：`……而该 LEET 可通过 SW 曲线导出。事实上，对于 $X_6=X \times E$，沿 $E$ 紧化得到的有效四维理论的 SW 几何已在 \cite{Ganor:1996pc,Braden:2003gv,Closset:2023pmc} 中讨论。`
- 现译（ch35:L3）：`我们回顾四维 $\CN=2$ $\mathrm{SU}(2)$ SYM 的一些方面。SW 曲线及相关可观测量有多种约定 \cite{Seiberg:1994aj, Seiberg:1994rs, Klemm:1994qs, Argyres:1994xh}。`
- 问题：`术语冻结.md` 第 29 行硬约束为 `Seiberg–Witten curve / differential / invariant / contribution → Seiberg–Witten 曲线 / 微分 / 不变量 / 贡献`，并明注「不写 SW 曲线混排（定义处可括注 SW）」；`glossary.tsv` 亦有 `Seiberg–Witten geometry → Seiberg–Witten 几何`。ch29–35 内这两块沿用了「SW 曲线／SW 几何」。需要注意：**全书前块（如 ch05:L132、ch06:L200 等）已大量使用「SW 曲线／SW 几何」**，并非这两块独有；若严格执行冻结表，须由 Lead 决定是否全局回改，或在术语表明确接受「SW=Seiberg–Witten」的既有简写并撤销本条。又：ch35:L42 图注「四维 SW 理论」按 glossary「Seiberg–Witten theory … 可按原文简称 SW 理论」的备注可保留，不在此条要求内。
- 建议（若按冻结表回改）：
  - ch32:L48：`SW 曲线` → `Seiberg–Witten 曲线`；`SW 几何` → `Seiberg–Witten 几何`；
  - ch35:L3：`SW 曲线` → `Seiberg–Witten 曲线`；
  - 若决定保留缩写作全书口径，请把本条撤销并在 `glossary.tsv` 统一注明简写规则，避免各块各自为政。

### G-04　ch35:L27、L54 — 沿用源文小写 `$u$-平面／$u$-平面积分`，与冻结表大写 `U-平面／U-平面积分` 不一致

- 原文（ch35:L27）：`This is the default duality frame in the following and in the main text. We summarize a few special points of the $u$-plane:`
- 原文（ch35:L54）：`which is one of the ingredients for the topological couplings in the $u$-plane integral.`
- 现译（ch35:L27）：`这是下文以及正文中默认的对偶标架。我们总结 $u$-平面的几个特殊点：`
- 现译（ch35:L54）：`这是 $u$-平面积分中拓扑耦合的要素之一。`
- 问题：`术语冻结.md` 第 13 行硬约束 `U-plane / U-plane integral → U-平面 / U-平面积分`，并注「本篇大写 U，不沿用旧小写；数学符号照原」。ch29、ch32 及全书均作 `$U$-平面`、`U-平面积分`，唯本块两处沿用源文的小写 `$u$`。译手 handoff 已自报此点，属源文写法与冻结口径的冲突，故只列 G 待 Lead 裁决，不直接判为误译。
- 建议：
  - 若以术语表为准：ch35:L27 `$u$-平面` → `$U$-平面`；L54 `$u$-平面积分` → `$U$-平面积分`（两处 `$u$`→`$U$`）。
  - 若坚持「数学符号照原」：请在 handoff／疑点清单登记「ch35:L27、L54 源文小写 `$u$` 照录」的例外，并说明与全书大写的差异，不再作译文缺陷计。

### G-05　ch34:L37 — 「这发生在 $j=1$ 时；它也是……这发生在 $j=2,3,4$ 时」明显翻译腔且易误读为奇偶同体

- 原文（ch34:L37）：`$\vartheta_j(\tau,z)$ is an odd function of $z$ for $j=1$, and an even function of $z$ for $j=2,3,4$.`
- 现译（ch34:L37）：`$\vartheta_j(\tau,z)$ 是 $z$ 的奇函数，这发生在 $j=1$ 时；它也是 $z$ 的偶函数，这发生在 $j=2,3,4$ 时。`
- 问题：两处「这发生在……时」是把英文 `for j=…` 的尾挂条件硬译成中文后置分句，中文不这样说；且「它是……奇函数；它也是……偶函数」连用两个「是」字句，前一分句没有明示条件范围，初读会把同一函数读成既奇又偶。后置条件能纠正，最终语义无误，但属明显翻译腔与瞬时指代不清，列 G。
- 建议改为：
  > 当 $j=1$ 时，$\vartheta_j(\tau,z)$ 是 $z$ 的奇函数；当 $j=2,3,4$ 时，它是 $z$ 的偶函数。

### G-06　ch34:L48 — 「该记号用于 [文献]」后置，与先行词隔开，语序/指代别扭

- 原文（ch34:L48）：`They are related to the notation $\theta_{ij}$ used in \cite{Nakajima:2003uh, Gottsche:2006bm} by`
- 现译（ch34:L48）：`它们与记号 $\theta_{ij}$ 通过下式相联系，该记号用于 \cite{Nakajima:2003uh, Gottsche:2006bm}`
- 问题：原句的中心结构是 `the notation θ_ij used in [cite]`（「[文献]中所用的记号 θ_ij」）。译文把「该记号用于 [文献]」这个定语从句挪到「通过下式相联系」之后，和先行词「记号 θ_ij」被谓语隔开，初读会不清楚「该记号」是指 θ_ij 还是指「下式」，也削弱了「要与哪篇文献的记号对照」这一关键信息。属明显翻译腔/指代不明，G。
- 建议改为：
  > 它们与 \cite{Nakajima:2003uh, Gottsche:2006bm} 中所用的记号 $\theta_{ij}$ 有如下关系：

  （下接原式，引用与公式 token 不动。）

---

## A — 建议（5 条）

### A-01　ch29:L68 — 「这些系数是……系数为有理数」同一句两次「系数」

- 原文：`… these coefficients are formal power series in $\mathfrak{a}$ with rational coefficients.`
- 现译：`……这些系数是关于 $\mathfrak{a}$ 的、系数为有理数的形式幂级数。`
- 问题：主句「系数」与从句「系数为有理数」重复，两个定语又用顿号并列，读来累赘；不影响理解。
- 建议：`……这些系数是 $\mathfrak{a}$ 的形式幂级数，其系数为有理数。`

### A-02　ch30:L11 — 长句拆成「该作用量……而这些零模……」两个分句，修饰关系松散

- 原文：`This parameter can be extracted from the $h$-linear term of the 5d action evaluated on the zero modes $V_0$ in the asymptotic regions of the $a$-cylinder.`
- 现译：`该参数可以从五维作用量的 $h$-线性项中提取；该作用量在零模 $V_0$ 上求值，而这些零模位于 $a$-柱面的渐近区域中。`
- 问题：原句是一个名词短语（「五维作用量在 $a$-柱面渐近区域的零模 $V_0$ 上求值所得的 $h$-线性项」）。译文拆成两个独立断言，用分号连接，并把「在渐近区域」的修饰从作用量挪到零模上；物理内容仍对，但读起来像额外陈述，且「提取」的处所（从哪一项的哪个部分）不够紧凑。
- 建议：`该参数可以从五维作用量在 $a$-柱面渐近区域的零模 $V_0$ 上求值所得的 $h$-线性项中提取。`（若保留分句，至少改为「该作用量是在位于 $a$-柱面渐近区域的零模 $V_0$ 上求值的」。）

### A-03　ch31:L6 — 「典范坐标片」可改为更通行的「标准坐标片」

- 原文：`The toric surface $\mathbb{CP}^2$ has three canonical patches, which we label by $\ell=1,2,3$.`
- 现译：`环面曲面 $\mathbb{CP}^2$ 有三个典范坐标片，我们以 $\ell=1,2,3$ 标记。`
- 问题：「典范坐标片」可以懂，但中文环面几何通常称「标准坐标片／标准仿射坐标片」；「典范」多用于 canonical isomorphism、canonical bundle 等固定搭配。纯为可读性建议，不阻断。
- 建议：`环面曲面 $\mathbb{CP}^2$ 有三个标准坐标片，……`（若 Lead 认为需严格保留 canonical→典范 的既有对应，可不改。）

### A-04　ch33:L163 — 「拓扑扭曲认同 $E_R \cong S_+$」中「认同」作及物动词不自然

- 原文：`Roughly speaking, the topological twist identifies $E_R \cong S_+$.`
- 现译：`粗略地说，拓扑扭曲认同 $E_R \cong S_+$。`
- 问题：「认同」在中文里多作「同意、认可」或「认同……为同一」，直接带同构式作宾语不符合习惯，初读有歧义。
- 建议：`粗略地说，在拓扑扭曲下，$E_R$ 与 $S_+$ 等同。` 或 `粗略地说，拓扑扭曲将 $E_R$ 与 $S_+$ 等同起来。`

### A-05　ch35:L21 — 「按下文式 … 之后的方式作变量代换」层层套叠

- 原文：`We therefore make the change of variable $\tilde \tau=-2/\tau$ as below Eq. \eqref{hellipticcurve}.`
- 现译：`因此，我们按下文式 \eqref{hellipticcurve} 之后的方式作变量代换 $\tilde \tau=-2/\tau$。`
- 问题：「按下文式 X 之后的方式」介词短语套叠，「式之后的方式」也不是自然的汉语说法；原意是「如下文式 X 之后所说明的那样」。
- 建议：`因此，我们如下文式 \eqref{hellipticcurve} 之后所说明的那样，作变量代换 $\tilde \tau=-2/\tau$。`（或「按照下文式 \eqref{hellipticcurve} 之后的说明，作变量代换 $\tilde \tau=-2/\tau$。」）

---

## 逐块结论

| 块 | 行数 | 结论 | 需处理项（按主定位） |
|---|---:|---|---|
| ch29 | 199 | 内容忠实。核心推导的每一步（弱耦合符号函数、两个留数、按引理重排二重级数、$q$ 变量代换、三组全阶恒等式、最终穿墙公式再现）与原文逐句对应；未发现否定/条件/限定被改。1 条句法歧义 G、1 条措辞 A。 | G-01、A-01 |
| ch30 | 69 | 内容忠实。§9.6「谜题」的未决与猜想语气完整保留（见上表）；「体围道／边界围道／腔室／支集／不稳定通量」等术语与相邻块一致。无 S/G；仅 1 条长句可读性 A。 | A-02 |
| ch31 | 243 | 内容忠实。等变参数表、稳定性权重 $\Theta_\mu$、Nekrasov 微扰乘积、瞬子极点与零点论证、两张大表的标题与数值范围、反射性质与 strange duality 的“猜想/未来工作”语气均与原文一致。1 条跨块术语不统一 G、1 条措辞 A。 | G-02、A-03 |
| ch32 | 66 | 内容忠实。§10 展望的所有研究提议与未决问题都保持为提议/未决（见上表）；术语按冻结表执行。1 条术语与冻结表冲突 G（全书统一问题）；并为 G-02 的副定位块。 | G-03；副 G-02 |
| ch33 | 318 | 内容忠实。旋量约定、五个部分：σ 矩阵、Γ 矩阵、Dirac 旋量与超荷、部分拓扑扭曲与扭曲变量、四维约定转换、Kähler 曲面旋量丛分解；所有「注意，它们是良定义的截面，只要……」等条件句完整。无 S/G；仅 1 条措辞 A。 | A-04 |
| ch34 | 192 | 内容忠实。Dedekind η、四个 Jacobi theta、模变换与乘子系统、Appell–Lerch 和与非全纯完备化、五条性质均逐句对应；「We emphasize that E is not a specialization…」等强调与否定完整。2 条明显翻译腔 G。 | G-05、G-06 |
| ch35 | 72 | 内容忠实。SW 曲线与判别式、模 $j$-不变量与 Hauptmodul、基本域图注、Matone 关系及 $a_4$ 展开均与原文一致；源文疑似笔误（见附记）照原词面译出，不影响判定。2 条术语口径 G（其中 1 条为 G-03 副定位）、1 条措辞 A。 | G-04、A-05；副 G-03 |

## 合计

- **S：0 条**
- **G：6 条**（G-01～G-06；其中 G-02、G-03 各跨两块）
- **A：5 条**（A-01～A-05）
- 七块全部读完并逐行对照；**无任何块为「未发现需处理项」**（各块至少含一条 G 或 A）。

## 建议 Lead 优先回改的 Top 5

1. **ch31:L136 与 ch32:L57** — `strange duality` 两块两译（「奇异对偶（strange duality）」vs「Strange 对偶」）；统一为「奇异对偶（Strange duality）」，并回写 glossary。
2. **ch32:L48、ch35:L3** — 「SW 曲线／SW 几何」与冻结表 `Seiberg–Witten 曲线／几何` 冲突（全书前块亦如此，需全局统一口径）；若回改则改全称，ch35:L42「SW 理论」按 glossary 可保留。
3. **ch35:L27、L54** — 源文小写 `$u$-平面／$u$-平面积分` 与冻结表大写 `U-平面／U-平面积分`（ch29、ch32 及全书均大写）不一致；请裁决改大写或登记源文照录例外。
4. **ch34:L37** — 「……是奇函数，这发生在 $j=1$ 时；它也是……偶函数，这发生在 $j=2,3,4$ 时」改为「当 $j=1$ 时，……是奇函数；当 $j=2,3,4$ 时，它是偶函数。」
5. **ch29:L48** — 「用预势表示式 \eqref{integrand in a} 中的第二行」初读把「预势表示式」连读；加「来」断开为「用预势来表示式 \eqref{integrand in a} 中的第二行」。

（若不占 Top 5 名额，ch34:L48「该记号用于 [文献]」后置的语序问题也建议顺手回改，见 G-06。）

---

## 审校附记（不构成译错）

- **原文自身小疵，译文照录或按语义译出，均未按译错计**：ch29:L41 `simplies`、L44 `\exp\left( ... B(\bfmu,\bfn+K_X\right)` 圆括号不平衡、L50–L55 等处普通 `a` 与 `\mathfrak{a}` 混写；ch30:L47–L48 引导语重复（`yields` 后又起 `we get`，译文相应出现「给出／我们得到」，属源文重复，不宜判译错）；ch35:L21 把 $u$ 称作 `The coupling $u$`（上文 $u$ 是 vev）、L31 `massles`、L54 `The quantities satisfies`、L66 同一行 `\vartheta_2,\vartheta_3` 与 `\theta_2,\theta_3` 宏混用、L26/L42 的 $\Gamma^0(4)$ 与 $\Gamma_0(4)$ 上下标混用。以上均属作者源疑似笔误或写法不统一，译文忠实，未擅改。
- **公式内英文逻辑标签**：ch31:L39、L41–L43 的 `\text{and}`、`\text{otherwise}` 等位于 `cases` 数学式内部，按「只译自然语言、公式照录」的通行做法保留；不属于自然语言漏译，未列条目。若 Lead 另有「公式内说明文字一律中文化」的口径，可另行批量处理，本报告不视为语义问题。
- **未发现**：整段/整句遗漏、无依据增译、否定或条件反转、量词或情态被改、公式 token 改动、公式编号或引用指向错误、术语张冠李戴、句子不可理解；七块中所有含数学/物理结论的陈述与原文一一对应。
