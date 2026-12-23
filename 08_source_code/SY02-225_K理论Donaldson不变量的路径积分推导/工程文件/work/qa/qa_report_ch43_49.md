# SY02-225 ch43–ch49 独立语义审校报告

- 审校对象：`源码/chunks/ch43.tex`–`ch49.tex`（合计 1706 行），逐块对照 `工程文件/work/excerpts/ch43.tex`–`ch49.tex`（作者源 `K-DW.tex` 第 7611–9316 行：附录 J、K、L、M 及文末）。
- 审校方式：只审不译。七块全部读完；自然语言逐句核对，公式之间及句内的逻辑连接、否定、条件、量词、情态、范围逐项核对，纯公式段抽看。未改动任何译文、共享表或其他文件，未做 git；仅写入本报告。
- 分级：**S** 严重（错译致结论错误、否定/条件/量词/时态情态被改、整段遗漏、无依据增译、术语张冠李戴、不可理解）；**G** 一般（语义偏差但结论大体不变、明显病句/翻译腔、指代不明、修饰范围错、术语与冻结表不一致）；**A** 建议（措辞更准确通顺、标点小疵，不阻断）。
- 行号：`chNN:Lx` 均指 `源码/chunks/chNN.tex` 的 1-based 行号；括注的“摘录 Lx”指 `工程文件/work/excerpts/chNN.tex` 同一行号。原文摘句只截取相关片段，公式 token 以原文件为准。

## 总览

| 块 | 主题 | 原文/译文行数 | S | G | A | 结论 |
|---|---|---:|---:|---:|---:|---|
| ch43 | 附录 J 环面局域化与 K 理论瞬子配分函数 | 191/191 | 0 | 0 | 1 | 语义忠实；仅一处跨块术语统一建议 |
| ch44 | 附录 K.1 极点与零点 | 247/247 | 0 | 0 | 1 | 语义忠实；一处情态词可更准确 |
| ch45 | 深奥对偶与留数约化（开头） | 513/513 | 0 | 1 | 4 | 一处条件句语法破损；四处措辞建议 |
| ch46 | 留数约化：对所有/半数极点求和 | 311/311 | 0 | 3 | 2 | 一处量词辖域、两处指代/修饰问题；两处措辞 |
| ch47 | 插入 Heaviside 阶跃函数 | 215/215 | 0 | 0 | 2 | 语义忠实；两处措辞建议 |
| ch48 | Ω-背景下的超对称量子力学 | 194/194 | 0 | 1 | 3 | 一处修饰范围错位；三处措辞/句法建议 |
| ch49 | Donaldson μ-映射 | 35/35 | 0 | 0 | 1 | 语义忠实；一处译名搭配建议 |
| **合计** | | **1706/1706** | **0** | **5** | **14** | **共 19 项；无 S 级问题** |

---

## ch43（191 行）— S 0 / G 0 / A 1

### A-01（ch43:L39；摘录 L39）
- **原文摘句**：`Let $\CI_a$ be the universal sheaf over $X \times X^{[q_1]}\times X^{[q_2]} $ such that $I_a = \pi_a^* (Z_a)$ for a universal subscheme $Z_a$.`
- **现译**：`设 $\CI_a$ 是 $X \times X^{[q_1]}\times X^{[q_2]} $ 上的泛层，使得对于一个泛子概形 $Z_a$ 有 $I_a = \pi_a^* (Z_a)$。`
- **问题说明**：此处 universal sheaf/subscheme 作“泛层/泛子概形”，而本范围 ch49:L3 的 universal bundle 作“万有丛”，工程前文亦多用“万有”；`glossary.tsv` 与冻结表未收 universal。两套词根跨块不统一，属体例问题，不影响数学。另 L39 的 $\CI_a$ 与 $I_a$ 混用系作者源疑似笔误（见末节），不在此计。
- **建议改法**：`设 $\CI_a$ 是 $X \times X^{[q_1]}\times X^{[q_2]} $ 上的万有层，使得对于一个万有子概形 $Z_a$ 有 $I_a = \pi_a^* (Z_a)$。` 若 Lead 决定保留“泛层”，则请把 ch49 的“万有丛”一并改为“泛丛”并在词表登记。

**ch43 块结论**：逐段核对环面作用下的秩二分裂、Hilbert 概形、AHS 复形、对称/外代数与三处脚注、等变前推、Chern 特征标与不动点公式、三个因子合并为 $g_{\mathfrak p,\mathfrak p^{(I)}}$ 的推导。自然语言完整，否定（noncanonically、not …）、条件（At a fixed zero-mode background、with $h=0$）、范围（over the fixed loci、sum over all）均保留；K 理论、环面局域化、Hilbert 概形、瞬子、Nekrasov 配分函数等术语合乎冻结表。无 S/G，仅 A-01 术语统一建议。

---

## ch44（247 行）— S 0 / G 0 / A 1

### A-02（ch44:L121；摘录 L121）
- **原文摘句**：`Since for any compact toric manifold $X$, there are two and only two patches with $\epsilon_1^{(\ell)}\epsilon_2^{(\ell)} > 0$, the order of poles in $g_{\mathfrak{p}, \mathfrak{p}^{(I)}}^{\epsilon_1, \epsilon_2}(a)$ should be at most $\chi - 2$ \cite{Bonelli:2020xps}.`
- **现译**：`由于对任意紧致环面流形 $X$，满足 $\epsilon_1^{(\ell)}\epsilon_2^{(\ell)} > 0$ 的坐标片恰有两个，因此 $g_{\mathfrak{p}, \mathfrak{p}^{(I)}}^{\epsilon_1, \epsilon_2}(a)$ 中极点的阶数至多为 $\chi - 2$ \cite{Bonelli:2020xps}。`
- **问题说明**：原文 `should be at most` 的“应当/预期”语气被略去，译成确定断言“至多为”。数学结论未必因此改变，但情态宜保留，属精确性措辞问题（A）。
- **建议改法**：`由于对任意紧致环面流形 $X$，满足 $\epsilon_1^{(\ell)}\epsilon_2^{(\ell)} > 0$ 的坐标片恰有两个，因此 $g_{\mathfrak{p}, \mathfrak{p}^{(I)}}^{\epsilon_1, \epsilon_2}(a)$ 中极点的阶数应当至多为 $\chi - 2$ \cite{Bonelli:2020xps}。`

**ch44 块结论**：四种 $\text{Re}(\epsilon_1),\text{Re}(\epsilon_2)$ 符号情形、零点/极点位置与阶数、五维瞬子配分函数极点、完整配分函数两条结论、$\mathbb{CP}^2$ 微扰部分无极点证明及末段“simple pole 当且仅当 $\mathfrak p_\ell\neq0$”全部与原文一致；“two and only two patches”译“恰有两个”准确，“all simple”译“全是一阶极点”与冻结术语一致。无 S/G；仅 A-02 情态措辞。未见英文整句残留。

---

## ch45（513 行）— S 0 / G 1 / A 4

### G-01（ch45:L452–453；摘录 L452–453）
- **原文摘句**：`If we introduce the operator $\mathcal{P}_{\ell}$ that flips the sign of the $\ell$-th component in $\mathfrak{p}$, and due to the fact that $\text{Re}(\epsilon_1^{(\ell)}) \text{Re}(\epsilon_2^{(\ell+1)}) <0$ and the pole at $a=0$ is simple, we have that`
- **现译**：`如果我们引入算子 $\mathcal{P}_{\ell}$，它翻转第 $\ell$ 个分量的符号，而该分量位于 $\mathfrak{p}$ 中，并且由于 $\text{Re}(\epsilon_1^{(\ell)}) \text{Re}(\epsilon_2^{(\ell+1)}) <0$ 且 $a=0$ 处为一阶极点，可得`
- **问题说明**：原文骨架是“若引入算子……，则由……可知……”。译文先把 `in $\mathfrak p$` 拆成“而该分量位于 $\mathfrak p$ 中”，又以“如果……，并且由于……，可得……”把条件小句和原因状语并列，致使“如果”没有主句、整句读不通，属明显病句/结构破损（G）；结论式 \eqref{eq:Pl-ga} 本身未受影响。
- **建议改法**：`若引入算子 $\mathcal{P}_{\ell}$，它翻转 $\mathfrak{p}$ 的第 $\ell$ 个分量的符号，则由 $\text{Re}(\epsilon_1^{(\ell)}) \text{Re}(\epsilon_2^{(\ell+1)}) <0$ 且 $a=0$ 处的极点为一阶极点可知，`

### A-03（ch45:L30；摘录 L30）
- **原文摘句**：`However, we must stress that this does \emph{not} explain Eq. \eqref{eq:duality-nekrasov-e1} since we do not flip the sign of $\epsilon_2$ in the third argument.`
- **现译**：`然而，我们必须强调，这\emph{并不}能解释式 \eqref{eq:duality-nekrasov-e1}，因为我们在第三个自变量中并没有翻转 $\epsilon_2$ 的符号。`
- **问题说明**：“在第三个自变量中”易读成第三个自变量内部还有别的对象；此处第三个自变量就是 $\epsilon_2$ 本身，宜直接点明“第三个自变量 $\epsilon_2$ 的符号没有翻转”。否定（并不、没有）保留正确。
- **建议改法**：`然而，我们必须强调，这\emph{并不}能解释式 \eqref{eq:duality-nekrasov-e1}，因为第三个自变量 $\epsilon_2$ 的符号并没有翻转。`

### A-04（ch45:L451；摘录 L451）
- **原文摘句**：`We can apply the abstruse duality \eqref{eq:duality-nekrasov-e1} and \eqref{eq:duality-nekrasov-e2} to the $g$ function \eqref{ga} when $X = \mathbb{CP}^2$.`
- **现译**：`我们可以将深奥对偶 \eqref{eq:duality-nekrasov-e1} 与 \eqref{eq:duality-nekrasov-e2} 应用于 $g$ 函数 \eqref{ga}，这在 $X = \mathbb{CP}^2$ 时是可行的。`
- **问题说明**：原文 `when $X=\mathbb{CP}^2$` 是适用条件；译文改成事后评价“这在……时是可行的”，凭空加了一层“可行性”判断，稍显增饰（A，不致误导）。
- **建议改法**：`当 $X = \mathbb{CP}^2$ 时，我们可以将深奥对偶 \eqref{eq:duality-nekrasov-e1} 与 \eqref{eq:duality-nekrasov-e2} 应用于 $g$ 函数 \eqref{ga}。`

### A-05（ch45:L458–459；摘录 L458–459）
- **原文摘句**：`We can extend the result to the poles at $a = s \pi i /R$ with $s\in \mathbb{Z}$`
- **现译**：`我们可以将该结果推广到如下极点：` / `位于 $a = s \pi i /R$，其中 $s\in \mathbb{Z}$。`
- **问题说明**：冒号后的“位于……”只是介词短语，不是完整分句，句读生硬；可合为一句，读来更顺。
- **建议改法**：`我们可以将该结果推广到位于 $a = s \pi i /R$（$s\in \mathbb{Z}$）处的极点。`

### A-06（ch45:L510–511；摘录 L510–511）
- **原文摘句**：`The right-hand side on the second line is independent of the choice of the representative in $\{\mathfrak{p}\}$.`
- **现译**：`第二行右端不依赖于代表元的选取，` / `而代表元取自 $\{\mathfrak{p}\}$。`
- **问题说明**：原文 `representative in {p}` 只是限定代表元所属；“而”表转折，把限定关系译成了对比关系，逻辑连接不贴切。“第二行右端”也不如“第二行的右端”顺。
- **建议改法**：`第二行的右端不依赖于 $\{\mathfrak{p}\}$ 中代表元的选取。`

**ch45 块结论**：“深奥对偶（Abstruse Duality）”在标题首现括注，符合冻结表；四维/五维、单圈部分与瞬子部分、留数、留数约化、极点/奇点、等价类、代表元等术语一致。比值 $\mathcal R^{-4mn}(t_1t_2)^{mn}$、四个情形的分母 $1-x^{\pm2}$、$T_{m,n}$ 与 $T_{-m,-n}$、$\Lambda\to\Lambda e^{-n_I/4}$ 的移参论述、留数只依赖等价类的断言与证明均核对无误；否定（will not change、does not explain、not）与条件均未改。G-01 是唯一的成句问题，其余为措辞建议。无英文整句残留。

---

## ch46（311 行）— S 0 / G 3 / A 2

### G-02（ch46:L62–63；摘录 L62–63）
- **原文摘句**：`for a given triple $(\ell,m,n)$, there exists a unique triple $(\ell', m', n')$ for all $\ell'=1,\cdots,\chi$, such that`
- **现译**：`对于给定的三元组 $(\ell,m,n)$，存在唯一的三元组 $(\ell', m', n')$（其中 $\ell'=1,\cdots,\chi$），` / `使得下式成立：`
- **问题说明**：原文 `for all $\ell'=1,\cdots,\chi$` 是全称量词；现译把范围塞进紧跟“唯一三元组”的括号（“其中 $\ell'=1,\cdots,\chi$”），字面读成“唯一一个三元组同时取遍所有 $\ell'$”，与下文 $\Delta^{[(\ell,m,n)]}=\chi$ 所依赖的“对每个 $\ell'$ 有唯一三元组”相抵触。源句本身也较拗口（handoff 疑点已记），故不升 S；但这是证明计数 $\Delta=\chi$ 的关键量词，应补明。结论 $\Delta=\chi$ 不变。
- **建议改法**：`然而，由于 $A^{\ell,\ell'}\in \mathrm{SL}(2,\mathbb{Z})$，由 \eqref{eq: equiv-rela-overlap} 可知，对于给定的三元组 $(\ell,m,n)$ 以及每个 $\ell'=1,\cdots,\chi$，都存在唯一的三元组 $(\ell', m', n')$，使得下式成立：`

### G-03（ch46:L13–14；摘录 L13–14）
- **原文摘句**：`Thus, we can pick a representative $\{\mathfrak{p}\}$ from each equivalence class $[\{\mathfrak{p}\}]$ in the $g$ function;`
- **现译**：`因此，我们可以从每个等价类中选取一个代表元 $\{\mathfrak{p}\}$，` / `其中 $[\{\mathfrak{p}\}]$ 是 $g$ 函数中的等价类；`
- **问题说明**：`in the $g$ function` 本修饰 `each equivalence class`；译文把它拆成“其中 $[\{\mathfrak{p}\}]$ 是 $g$ 函数中的等价类”，紧接在“代表元 $\{\mathfrak{p}\}$”之后，易读成“代表元是等价类”，指代/修饰范围不合原意，亦嫌累赘（G）。选代表元及右端求和的实质内容仍可读出。
- **建议改法**：`因此，我们可以从 $g$ 函数中的每个等价类 $[\{\mathfrak{p}\}]$ 中选取一个代表元 $\{\mathfrak{p}\}$；`

### G-04（ch46:L109–112；摘录 L109–112）
- **原文摘句**：`$\{\bar{\mathfrak{p}}^{[\ell]}\}$ lies in the same equivalence class as the original $\{\mathfrak{p}\}$, thus is a representative of $\boldsymbol{k}$`
- **现译**：`$\{\bar{\mathfrak{p}}^{[\ell]}\}$ 与下面这个量处在同一个等价类中，而这个量就是原来的 $\{\mathfrak{p}\}$，因此它是 $\boldsymbol{k}$ 的一个代表元`
- **问题说明**：“下面这个量”没有下方先行词（所谓“这个量”就在同句后半，并不在“下面”），随后又用“而这个量就是……”绕回，代词链冗赘、指代不明。直接说“与原来的 $\{\mathfrak p\}$ 处在同一个等价类”即可。属翻译腔/指代不明（G），断言内容仍可懂。
- **建议改法**（将 L109–L112 合并为一段）：`$\{\bar{\mathfrak{p}}^{[\ell]}\}$ 与原来的 $\{\mathfrak{p}\}$ 处在同一个等价类中，因此它是 $\boldsymbol{k}$ 的一个代表元`

### A-07（ch46:L195；摘录 L195）
- **原文摘句**：`each representative in $\boldsymbol{k}$ can be fixed by two integers $(\bar{\mathfrak{p}}^{[\ell]}_\ell, bar{\mathfrak{p}}^{[\ell]}_{\ell+1})$.`
- **现译**：`$\boldsymbol{k}$ 的每个代表元可由两个整数 $(\bar{\mathfrak{p}}^{[\ell]}_\ell, bar{\mathfrak{p}}^{[\ell]}_{\ell+1})$ 固定。`
- **问题说明**：此处 `fixed by` 是“由……确定/唯一确定”；“由两个整数固定”搭配生硬，像把对象钉住（A）。括号内 `bar` 缺反斜杠是作者源笔误，照录，不计。
- **建议改法**：`由 \eqref{eq: pk-summation} 附近的类似讨论，$\boldsymbol{k}$ 的每个代表元可由两个整数 $(\bar{\mathfrak{p}}^{[\ell]}_\ell, bar{\mathfrak{p}}^{[\ell]}_{\ell+1})$ 确定。`

### A-08（ch46:L267；摘录 L267）
- **原文摘句**：`$(m,n)$,$(m',n')$ are related with $\bar{\mathfrak{p}}^{[\ell]}$ and $\bar{\mathfrak{p}}^{[\ell']}$ respectively via \eqref{eq:pl-m-n}`
- **现译**：`$(m,n)$、$(m',n')$ 分别与 $\bar{\mathfrak{p}}^{[\ell]}$ 和 $\bar{\mathfrak{p}}^{[\ell']}$ 通过 \eqref{eq:pl-m-n} 相联系`
- **问题说明**：全句末尾缺句号（原文亦无句号，但中文句子应补全），属标点小疵（A）。
- **建议改法**：在 L267 末尾“相联系”后加 `。`

**ch46 块结论**：全块以公式和证明为主，逐句核对“对所有极点求和”“对半数极点求和”两部分的论证：$\bar S\setminus S$ 全为正则点、等价关系与 $\Delta=\chi$、有效平移自洽性、$S^{\pm}$ 与 $S^{[\ell]}_{\boldsymbol\mu}$ 的定义、简并条件与分母相消等均保持原逻辑；未发现符号、条件、否定走样。问题集中在三处长句的可读性/量词（G-02～G-04）和两处措辞（A-07、A-08）；无 S，无英文整句。作者源 L195/L184/L191/L298 的疑似笔误见末节，照录不计。

---

## ch47（215 行）— S 0 / G 0 / A 2

### A-09（ch47:L2；摘录 L2）
- **原文摘句**：`$\{\mathfrak{p}\}$ with vanishing component will not contribute to the residue on the right-hand side of \eqref{eq:reduce-pole-sum-half}.`
- **现译**：`具有消失分量的 $\{\mathfrak{p}\}$ 不会对式 \eqref{eq:reduce-pole-sum-half} 右端的留数有贡献。`
- **问题说明**：“消失分量”是 `vanishing component` 的字面直译；中文数学常说“零分量/含有为零的分量”。“具有”也稍文。属可改进措辞（A），否定“不会……有贡献”正确。
- **建议改法**：`由第 \ref{poles-and-zeros} 节末尾的讨论，含有零分量的 $\{\mathfrak{p}\}$ 不会对式 \eqref{eq:reduce-pole-sum-half} 右端的留数有贡献。`

### A-10（ch47:L181–182；摘录 L181–182）
- **原文摘句**：`Flipping $\mathfrak{p}_{\ell}$ from negative to positive using \eqref{eq:Pl-ga}, we have`
- **现译**：`把 $\mathfrak{p}_{\ell}$ 由负翻转为正，利用` / `\eqref{eq:Pl-ga}，我们有`
- **问题说明**：两个状语按“把……，利用……，我们有”串接，把手段状语放到目的动作之后，读来较生硬；汉语宜“利用……把……，可得……”。属语序建议（A）。
- **建议改法**：`利用 \eqref{eq:Pl-ga} 把 $\mathfrak{p}_{\ell}$ 由负翻转为正，可得`

**ch47 块结论**：Heaviside 阶跃函数、稳定/半稳定/不稳定通量、$\tilde S^{\pm}$ 拆分、两条留数恒等式及最终合并式均已逐句核对；$H(\pm r)$、$H(\mp r)$、$\operatorname{sgn}(r)$ 与各集合的符号对应未动，否定（will not contribute）正确。无 S/G；仅 A-09、A-10 两处措辞。作者源 L29 重复的 `$S_\text{semi-stable}$`、L146 的 `$S^+$`、L121 的 `$\tilde S^+_l$` 等均照录，不按翻译错误计（见末节）。未见英文整句。

---

## ch48（194 行）— S 0 / G 1 / A 3

### G-05（ch48:L11；摘录 L11）
- **原文摘句**：`where $\CL^{\text{twisted}, \Omega}_\text{SYM}$ is given by $\bar{\mathcal{Q}} \mathcal{V}$ in (\ref{eq:Stwisted-nI=0}) in the $\Omega$-background`
- **现译**：`其中 $\CL^{\text{twisted}, \Omega}_\text{SYM}$ 由 $\bar{\mathcal{Q}} \mathcal{V}$ 在 (\ref{eq:Stwisted-nI=0}) 的 $\Omega$-背景下给出`
- **问题说明**：原文两个 `in` 分别管“(\ref{...}) 中的 $\bar{\mathcal{Q}}\mathcal{V}$”与“在 $\Omega$-背景下”；译文把 `(\ref{...})` 与 `的 $\Omega$-背景` 连成一个定语，成了“式 (…) 的 $\Omega$-背景”，修饰范围错位，读来像该方程自带一个 $\Omega$-背景（G）。读者仍可由符号猜出本意，故不升 S。
- **建议改法**：`其中 $\CL^{\text{twisted}, \Omega}_\text{SYM}$ 在 $\Omega$-背景下由 (\ref{eq:Stwisted-nI=0}) 中的 $\bar{\mathcal{Q}} \mathcal{V}$ 给出`

### A-11（ch48:L115–116；摘录 L115–116）
- **原文摘句**：`The Killing vector $V(Z)$ is holomorphic with respect to the complex structure given by`
- **现译**：`Killing 向量 $V(Z)$ 关于给定的复结构是全纯的，该复结构` / `由下式给出：`
- **问题说明**：原文 `the complex structure given by [公式]` 是“由下式给出的复结构”；译文先称“给定的复结构”，再另起一句“该复结构由下式给出”，语义重复、重心后移，读来稍绕（A）。
- **建议改法**：`Killing 向量 $V(Z)$ 关于由下式给出的复结构是全纯的：`

### A-12（ch48:L144；摘录 L144）
- **原文摘句**：`Moreover, by introducing the momentum operator with spin connection $\omega_\mu$`
- **现译**：`此外，通过引入带自旋联络 $\omega_\mu$ 的动量算符`
- **问题说明**：此句只有介词短语，没有主句谓语；原文是省略句，中文若照搬则句子不完整，宜补“我们引入……”（A）。
- **建议改法**：`此外，我们引入带自旋联络 $\omega_\mu$ 的动量算符`

### A-13（ch48:L184；摘录 L184）
- **原文摘句**：`where $\mathcal{H}_{k,\boldsymbol{\mu}}$ is the space of $L^2$ integrable sections of the spinor bundle on $M_{\boldsymbol{\mu},k}$, and`
- **现译**：`其中 $\mathcal{H}_{k,\boldsymbol{\mu}}$ 是 $L^2$ 可积的截面组成的空间，这些截面属于 $M_{\boldsymbol{\mu},k}$ 上的旋量丛，并且`
- **问题说明**：“是 $L^2$ 可积的截面组成的空间”中两个“的”层次绕，且“这些截面属于……”重复说明；可压缩为“旋量丛的 $L^2$ 可积截面所构成的空间”（A，句意不变）。
- **建议改法**：`其中 $\mathcal{H}_{k,\boldsymbol{\mu}}$ 是 $M_{\boldsymbol{\mu},k}$ 上的旋量丛的 $L^2$ 可积截面所构成的空间，并且`

**ch48 块结论**：$\Omega$-背景作用量、反自对偶（ASD）瞬子解、集体坐标、诱导 Killing 向量、第一/第二费米子项、作用量缩放、超荷变换（含作者自注“需要仔细重新核对符号”）、正则动量与 Gamma 矩阵、Noether 荷密度、哈密顿密度及特征标值 Dirac 指标等均核对。超对称量子力学（SQM）、$\Omega$-背景、反自对偶、集体坐标、单极子、模空间、Killing 向量、旋量丛等术语合规；否定（does not …、cannot be …）、作者脚注与括号保留。无 S；仅 G-05 与三处句法/措辞建议。无英文整句。

---

## ch49（35 行）— S 0 / G 0 / A 1

### A-14（ch49:L3、L7；摘录 L3、L7）
- **原文摘句**：`Let $\mathbb{E}\to X\times M_{\bfmu,k}$ be the universal bundle` [footnote] `associated to the adjoint representation of $\mathrm{SO}(3)$, with natural maps $p:X\times M_{\bfmu,k}\to M_{\bfmu,k}$ and $q:X\times M_{\bfmu,k}\to X$.`
- **现译**：`设 $\mathbb{E}\to X\times M_{\bfmu,k}$ 为万有丛` [脚注] `它与 $\mathrm{SO}(3)$ 的伴随表示相伴，带有自然映射 $p:X\times M_{\bfmu,k}\to M_{\bfmu,k}$ 与 $q:X\times M_{\bfmu,k}\to X$。`
- **问题说明**：`associated to` 译为“与……相伴”是英文语序的字面直译，又把本可作“万有丛”定语的成分拆到脚注之后另起“它……”一句，翻译腔明显；且 `glossary.tsv` 定 associated bundle=伴丛、adjoint representation=伴随表示，宜写成“与……伴随表示相伴（或相应）的万有丛”。数学内容未变，列 A。
- **建议改法**：`设 $\mathbb{E}\to X\times M_{\bfmu,k}$ 为与 $\mathrm{SO}(3)$ 的伴随表示相伴的万有丛`（原脚注仍紧跟“万有丛”之后），随后接 `带有自然映射 $p:X\times M_{\bfmu,k}\to M_{\bfmu,k}$ 与 $q:X\times M_{\bfmu,k}\to X$。`（即删去 L7 句首“它”）。

**ch49 块结论**：Donaldson μ-映射、斜积、万有丛、伴随表示、基本表示、Pontryagin 类、Chern 类、齐性/整同调类、Riemann–Roch 定理均核对；两处作者自注（`\text{tr}` 的“其中”、L27 的疑笔误）照译，未擅改公式；文末 `%References` 与空行保留。术语严格照冻结表（Pontrjagin→Pontryagin 为工程既有拼写规范，非误译）。无 S/G；仅 A-14 一处译名搭配建议。

---

## 合计

- **S = 0，G = 5，A = 14；合计 19 项。**
- 七块（1706 行）全部逐段读完；未发现整句/整段遗漏、英文整句残留、公式或交叉引用被改、否定/条件被改、无依据增译导致结论改变，也未发现与 `术语冻结.md`/`glossary.tsv` 硬约束冲突的术语错误。K 理论、Hilbert 概形、Nekrasov 配分函数、极点/零点/留数、深奥对偶（Abstruse Duality，首现括注）、Heaviside 阶跃函数、超对称量子力学（SQM）、$\Omega$-背景、Donaldson μ-映射、Pontryagin/Chern 类等均一致。
- 问题集中在公式密集段落里的长句组织：ch46 两处指代/修饰错位和一处全称量词不清，ch45 一处条件句语法破损，ch48 一处介词短语修饰范围错位；其余为可读性/精确性建议。整体属“忠实但个别长句需顺句”的水平。
- 新见术语仅 `plethystic 指数`（ch44:L18，保留拉丁形容词，未与冻结表冲突）、`消失分量`（ch47:L2，见 A-09）等，handoff 已登记；其中 universal sheaf 与 universal bundle 的“泛/万有”并存是本范围唯一值得统一词根的体例项（A-01）。

## 最需 Lead 回改的 Top 5

1. **ch46:L62–63**：补明全称量词，改为“对于给定的三元组 $(\ell,m,n)$ 以及每个 $\ell'=1,\cdots,\chi$，都存在唯一的三元组……”，避免“唯一三元组同时取遍所有 $\ell'$”的误读（G-02；证明 $\Delta=\chi$ 的关键）。
2. **ch46:L13–14**：把“$g$ 函数中的”移回修饰“每个等价类”，改为“从 $g$ 函数中的每个等价类 $[\{\mathfrak p\}]$ 中选取一个代表元 $\{\mathfrak p\}$”，删去错位的“其中……是……”（G-03）。
3. **ch46:L109–112**：删去“下面这个量……而这个量就是……”，直接写“$\{\bar{\mathfrak p}^{[\ell]}\}$ 与原来的 $\{\mathfrak p\}$ 处在同一个等价类中，因此它是 $\boldsymbol k$ 的一个代表元”（G-04）。
4. **ch45:L452–453**：重写为“若引入算子 $\mathcal P_\ell$，它翻转 $\mathfrak p$ 的第 $\ell$ 个分量的符号，则由……可知，”，补起“如果”的主句并把“in p”归位（G-01）。
5. **ch48:L11**：改为“其中 $\mathcal L^{\text{twisted},\Omega}_{\text{SYM}}$ 在 $\Omega$-背景下由 (\ref{eq:Stwisted-nI=0}) 中的 $\bar{\mathcal Q}\mathcal V$ 给出”，把“的 $\Omega$-背景”从引用式上移开（G-05）。

> 次优先：A-02（ch44:L121 “应当至多为”）、A-03（ch45:L30 “第三个自变量 $\epsilon_2$ 的符号”）、A-04（ch45:L451 条件状语前置）、A-14（ch49:L3/L7 “与……伴随表示相伴的万有丛”）。

## 未计入的作者源自身问题（均已照录/照译，不按翻译缺陷计）

- **ch43**：L39 $\CI_a$ 与 $I_a$ 混用；L163、L178–L179 出现不带坐标片上标的 $\e_1,\e_2$；L123 `a sums` 英文语法笔误（译文已按“求和”正常处理）。
- **ch44**：L146 分母第二个因子仍作 `t_1^{(\ell)}-1`（疑为 $t_2$）；L170 $\chi^-$ 内层上限 `k-j` 中 $k$ 未定义（疑为 $r-j$）。
- **ch45**：L62–63 断行处出现两个 `\times`；L478 `\ell\in\{1,\ldots\chi\}` 缺逗号；L481 普通 `a` 未入数学模式。
- **ch46**：L195 `bar{\mathfrak{p}}` 缺反斜杠；L184/L191 下标 `_l` 与 `_\ell` 混用；L298 `$A$-matrice` 英文拼写笔误（译文作“$A$-矩阵满足”）。
- **ch47**：L29 第二个 `$S_\text{semi-stable}$` 疑应为 `$S_\text{unstable}$`（译文照录，未擅改）；L121 `\tilde{S}^+_l` 下标字形不一；L146 证明以“$S^+$ 中的留数”起句而式用 $H(-r)$，$S^+$ 疑应为 $S^-$；L182 引 `eq:Pl-ga` 与 L117 引 `eq:Pl-ga2` 是否为两式待核。
- **ch48**：L83 `\zeta^{(\ell)}` 疑应为 `\zeta^L`；L91 缺 `\delta_J A_\mu` 的下标 $\mu$ 且 `\right.` 隐式收束；L120 两处 `eq:SQM_Omega` 自指疑应为 `eq:SQM_susy_tran_Omega`；L127 的 $\dot Z^I-V^I$ 与作用量/超荷中 $+V$、$-V_I$ 的符号一致性、L175 的 $V_I V^J$、$D_I D_J$ 均疑为笔误（作者自注需复核符号）。
- **ch49**：L27 值在 $H^2$ 中却称“integral homology class”（疑应为 cohomology）；同句 $c_1(\mathbb{E})$ 或应为 $c_1(\mathcal E)$；L17“where tr…”在本附录无先行公式，为悬空说明。
