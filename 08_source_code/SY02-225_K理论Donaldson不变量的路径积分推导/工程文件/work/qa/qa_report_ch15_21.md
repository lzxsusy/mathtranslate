# SY02-225 语义审校报告：ch15–ch21（§5 被积函数、单值性、两种定义、穿墙；§6 $\mathbb{CP}^2$ 与 $b_2^->0$；§7 $b_2^+>1$ 的 SW 贡献）

- 审校对象：`源码/chunks/ch15.tex`–`ch21.tex`（中文），逐块对照 `工程文件/work/excerpts/ch15.tex`–`ch21.tex`（原文摘录）。
- 作者源范围：`K-DW.tex` 第 2551–3825 行（共 1275 行）。已核对：七块摘录首尾相接，与作者源该区间**逐行相同**（1275 行对 1275 行，逐行 Trim 比较无差异）；七块译文合计恰为 1275 行，与摘录**逐行同号、一一对应**（块内 `chNN:Lx` 即摘录同号，也就是作者源第 `2550+x` 行；各块起止见下表）。没有漏段、截断、拆行错位或整行缺失。
- 方法：逐段通读原文与译文；散文（正文、小节标题、`\paragraph` 标题、`itemize`/`enumerate` 列表文字、图注、作者脚注、公式间连接词）逐句对照；重点核对否定、条件、限定、量词、时态情态、指代与修饰范围；纯公式块（测度、变换列表、$\Psi$/$\Theta$/$\Phi$ 定义、留数式、配分函数）逐式抽看前后语义与符号指向。`工程文件/work/qa/mech_report.md` 对七块的机械对账均为 OK；本报告不重复机械 token 项。
- 位置约定：`chNN:Lx` 一律指**译文块** `源码/chunks/chNN.tex` 的 1-based 行号（七块与摘录同号，摘录行号同）。
- 说明：本报告只写这一份文件；未改任何译文、共享表或其他文件，未做 git。

| 块 | 译文行数 | 摘录行数 | 作者源行 | 正文汉字数（机械报告） | 主题 |
|---|---:|---:|---|---:|---|
| ch15 | 258 | 258 | 2551–2808 | 1910 | §5.2 被积函数；§5.3 单值性（情形 I、II） |
| ch16 | 197 | 197 | 2809–3005 | 1968 | 情形 III；一形式对称性导致积分消失；两种定义的引论与定义正文 |
| ch17 | 194 | 194 | 3006–3199 | 1515 | 哪种定义正确；$\bar\CR$ 独立性；形式求值；弱耦合穿墙 |
| ch18 | 175 | 175 | 3200–3374 | 1327 | 穿墙注记；强耦合尖点的穿墙；$\mathbb{CP}^1\times\mathbb{CP}^1$ 例子 |
| ch19 | 162 | 162 | 3375–3536 | 1648 | §6 $\mathbb{CP}^2$ 的 $U$-平面积分求值；与 GNY 比较 |
| ch20 | 82 | 82 | 3537–3618 | 386 | $b_2^->0$ 的流形 |
| ch21 | 207 | 207 | 3619–3825 | 1211 | §7 $b_2^+>1$ 的 Seiberg–Witten 贡献；与 GKW 比较 |
| **合计** | **1275** | **1275** | **2551–3825** | **9965** | — |

## 总评

七块译文整体忠实度很高。**未发现 S 级问题**：没有整句/整段漏译，没有无依据增译，没有否定、条件、量词或时态情态被反转/削弱，也没有术语张冠李戴或不可理解的句子。需要 Lead 过目的只有 3 条术语/写法层面的 G（chamber 译作孤字「腔」；`compact domain` 跨块两译；`$L^2$` 指标的冻结算式少了连字符）与 9 条不阻断的措辞 A。

审校重点核过的位置（均与原文一一对应、未计为问题）：

- **ch15**：L190「假设了 $2\bfn_I\in L$，这比实际的物理区域 $\bfn_I\in L$ 更弱」、L195 两个条件对所有 $\bfmu\in L/2,\bfn_I\in L$ 成立、L208「$U$ 在 $\tau\to\tau-4$ 下不变号」、L214 由 $M_1$ 与 $M_{12}$ 推 $M_2$、L225 条件强于上式、L228 由其余奇点的单值变换生成、L257 结论；L4–L6 的「首先/其次」两项额外贡献与 L9 作者脚注（$\chi$ 同时指 Euler 示性数与费米子零模的记号冲突）均完整；L71 小写 $u$-平面积分是源文对 4d 对象的刻意区分（见附记）。
- **ch16**：L29「括注中的形式性质在下文的仔细定义下仍然有效」、L46「恰好当整体反常抵消条件不成立时积分消失」及其因果、L52「若 $\bfn_K\notin2L$ 则 ${\bf T}$ 的作用不是对称性」「至多相差一个符号」「为使路径积分不消失……符号应等于 $+1$」、L154「$q$ 的指数在固定 $\CR$ 幂次时有下界而小 $\CR$ 展开无下界」、L160「两个副本的贡献依覆叠变换下的符号相加或相减」、L166「$s>0$」与 L176 的「\emph{定义}」强调。
- **ch17**：L6–L19 选定义 1 的论证与「取 $\CR\to0$ 再积分」的次序、L19 定义 2 产生含负幂的 Laurent 级数与不符；L45「没有常数项……因为乘以 $y^{-s}$ 且 $s\ge1/2$」；L53 截断 $l_2=0$ 且 $n\ge0$；L74「分歧点移到截断之外，积分区域成为两个相邻副本」；L102「先对全纯部分作 $\CR$ 展开、再取 $q^0$ 项」与 L112 系数 4 的来源；L117「局部常值但跨边缘稳定墙不连续」；L162「\emph{差}」的强调。
- **ch18**：L12「正幂展开、每阶取 $q^0$」与「取 $\CR\to0$ 保持 $\tau$ 固定」；L15–L19 脚注「先展开被积函数、误差函数导数连续、只需保留第一项」；L31「显然与式 (\ref{muWalls}) 中的墙不同」；L36–L37 强耦合穿墙被 SW 贡献抵消、单连通 $b_2^+>1$ 的猜想；L105「SW 不变量与强耦合贡献恒等于零」；L123「$n_1+n_2$ 奇时配分函数为零」；L166 非整性、非 spin 与 $\hat A$ 亏格类比；L173「与非负幂幂级数预期相矛盾」。
- **ch19**：L4 起 $\mathbb{CP}^2$ 与 $(1,0)$ 情形；L13「$J$ 唯一、无穿墙效应，故省略上标」；L28「单连通所以模形式的平移不改变结果」；L45「$G_{1/2,0}$ 非零而 $\Phi_{1/2,0}=0$，因为两副本相消」；L58「误差函数取 $y\to\infty$ 的值，即其自变量的符号」；L84「再现 Donaldson 不变量」与对称性一致；L87「反常条件不施加 $n\in\mathbb Z$ 限制」；L100「另一表达式在椭圆变量为零时有极点，故较不利」；L124「尽管非物理，仍可代入偶数」；L134–L135「奇 $n$ 时首项半整数、模叠、最低瞬子荷处额外自同构群、首项符号与高阶项相反」；L154「不含常数项，因为 $\mathbb H/\mathrm{SL}(2,\mathbb Z)$ 上没有一维上同调」；L158「尚未排除高次幂贡献，但数值证据只支持线性项」；L160「撇开微小差异，剩下去匹配整体符号」。
- **ch20**：L4「$b_2^-$ 充分大时得到强耦合奇点贡献，其穿墙跃变由 SW 贡献抵消」；L6–L16 奇/偶格的两种典范形式、$Q$ 与 Cartan 矩阵；L18「这里只讨论奇格」；L47–L57 来自三个尖点的贡献；L66–L79 $\ttu_1,\ttu_2$ 定义与对偶测度位置。
- **ch21**：L4 SW 穿墙与 $U$-平面穿墙相消的方法及 Göttsche–Kool–Williams 结果；L19 $c$ 为 $\mathrm{Spin}^c$ 特征类、$n(c)$ 为实维数之半；L35–L43 抵消条件与边缘稳定墙；L64 K3 归一化（${\rm SW}(0)=1$、Hilbert 概形上同调、$\chi_y$ 亏格与全纯 Euler 示性数）；L94「SW 简单型只有 $n(c)=0$ 的类有贡献」；L113 $\kappa_1=2$ 的匹配；L142 $\kappa_2=2$；L159 所有 $\kappa_j=2$；L162「$b_2^+>1$ 时 $U$-平面积分贡献消失」；L172「非负整数幂、对四个尖点求和作投影、模 4 幂次」；L204「文献未区分两种情形」；L205「按 Dirac 算子的 $L^2$ 指标解释、对殆复四维流形的推广」。五处作者脚注（ch15:L9、L139；ch18:L15–L19；ch19:L6；ch21:L178）与两条图注（ch16:L93；ch17:L24）均已译出。

---

## S — 严重（0 条）

未发现。七块中带结论的句子（如 ch15 的「更弱/更强」条件与单值性结论，ch16 的「恰好当条件失效时积分消失」「不是对称性」，ch17 的「定义 1 才物理正确」「与固定 $\CR$ 不符」，ch18 的「差异凸显极限次序敏感性」，ch19 的「$\mu=0$ 时反常条件不限制 $n$」「线性项受 $\vartheta^+$ 影响而高次项一致」，ch20 的「$b_2^-$ 充分大」，ch21 的「$b_2^+>1$ 时 $U$-平面积分贡献消失」「两种情形」）在原文中均有对应，未发现被改动或漏掉限定。

---

## G — 一般（3 条）

### G-01　ch18:L168 — chamber 译作孤字「腔」，与全书他处的「腔室」不统一，且「在腔……中」不合中文搭配

- 原文（excerpt ch18:L168）：…consider $\Delta\Phi^{JJ'}_{\bfmu,\bfn}(\CR)$ in the chamber $0< \epsilon < \frac{1}{5}$ with $\bfn=(4,-2)$.
- 现译（ch18:L168）：……考虑 $\bfn=(4,-2)$ 时在腔 $0< \epsilon < \frac{1}{5}$ 中的 $\Delta\Phi^{JJ'}_{\bfmu,\bfn}(\CR)$。
- 问题：`chamber` 在穿墙/BPS 语境通行作「腔室」或「区域」。单字「腔」作处所名词时不完整，读者容易读成「腔（cavity）」而非「参数区域」；这是明显的翻译腔。`glossary.tsv` 未收 `chamber`；ch18 handoff 已登记此译法是沿用 ch07:L26。但在本次范围内同一术语的处置已不统一：ch26:L87「给定腔室中的路径积分」、ch30:L3「固定腔室中的完整配分函数」、ch30:L60 亦作「腔室」，ch07:L26、ch18:L168 作「腔」。属术语不统一/翻译腔，结论不受影响。
- 建议改为：
  > ……考虑 $\bfn=(4,-2)$ 时在腔室 $0< \epsilon < \frac{1}{5}$ 中的 $\Delta\Phi^{JJ'}_{\bfmu,\bfn}(\CR)$。
- 并建议 Lead 回写 `chamber（穿墙/BPS 参数区）→ 腔室`，同时把范围外的 ch07:L26「在适当的腔中」一并改为「在适当的腔室中」，以全书统一。

### G-02　ch16:L81（并 L95、L99；ch17:L74） — `compact/noncompact domain` 相邻两块分别译作「紧区域」与「紧致区域」

- 原文：ch16:L81 “An example of a **compact domain** is $\CF^Y$ with $Y\in [1,\infty)$ …”；ch16:L95 “We furthermore define the **noncompact domain**”；ch16:L99 “If the domain $\CD$ … is **noncompact** …”；ch17:L74 “we consider the **compact domain** obtained by introducing a cutoff $Y$ …”。
- 现译：ch16:L81「一个**紧区域**的例子是……」；ch16:L95「我们进一步定义**非紧区域**」；ch16:L99「若……区域 $\CD$ **非紧**，则……」；ch17:L74「……而得到的**紧致区域**」。
- 问题：同一个 `compact domain` 在紧邻的两块中一作「紧区域」、一作「紧致区域」（`noncompact` 同作「非紧/非紧致」），读者会以为是两种不同区域。`glossary.tsv` 未收 `compact domain`（只有 `compact deformation = 由紧算子给出的形变`，语境不同，不适用）。中文数学文献更通行「紧致区域/非紧致区域」，且本报告范围内 ch18:L166 已用「紧致非 spin 流形」。属术语跨块不统一、非语义错误。
- 建议改为（统一取「紧致」）：
  - ch16:L81：`一个紧致区域的例子是 $Y\in [1,\infty)$ 的 $\CF^Y$，……`
  - ch16:L95：`我们进一步定义非紧致区域`
  - ch16:L99：`若 (\ref{defL}) 中的区域 $\CD$ 非紧致，则积分 $L_{m,n,s}(\CD)$ 可能没有良好定义。`
  - ch17:L74 保持「紧致区域」不动。并建议回写 `compact domain / noncompact domain → 紧致区域 / 非紧致区域`。

### G-03　ch21:L205 — 「$L^2$ 指标」与冻结写法「$L^2$-指标」不一致

- 原文（excerpt ch21:L205）：The derivation from the $U$-plane integral predicts that the result (interpreted in terms of the **$L^2$ index** of the Dirac operator) holds more broadly for almost-complex four-manifolds.
- 现译（ch21:L205）：从 $U$-平面积分出发的推导预言，这一结果（按 Dirac 算子的 **$L^2$ 指标**来解释）在更广泛的范围内对殆复四维流形成立。
- 问题：`术语冻结.md` 第 26 行与 `glossary.tsv` 的硬约束为 `L²-index → $L^2$-指标`（「公式与原文照录；中文『L²-指标』只在非公式叙述」）。这里位于正文括注的叙述文字，现译省去连字符，作「$L^2$ 指标」；而 ch13:L24、L37、L95 作「$L^2$-指标」。语义不受影响，但硬约束表的术语写法未执行，且与前文写法不一致（属排字层面的 G；若 Lead 视作标点小疵，可降为 A）。
- 建议改为：
  > ……这一结果（按 Dirac 算子的 $L^2$-指标来解释）在更广泛的范围内对殆复四维流形成立。

---

## A — 建议（9 条）

### A-01　ch15:L5 — 「作为带有……的理论的无限质量极限导出的」三个「的」叠用、搭配生硬

- 原文：…and is derived in 4d SYM theory as the infinite-mass limit of the theory with an adjoint hypermultiplet in \cite{Manschot:2021qqe}.
- 现译：而在 \cite{Manschot:2021qqe} 中，它是在四维 SYM 理论中作为带有伴随超多重态的理论的无限质量极限导出的。
- 问题：「作为……的理论的……极限导出的」连用三个「的」，「作为极限导出」也不顺；意思无误。
- 建议改为：
  > 而在 \cite{Manschot:2021qqe} 中，它是通过取带伴随超多重态的理论的无限质量极限，在四维 SYM 理论中导出的。

### A-02　ch15:L45 — `the argument of the square root` 译作「平方根的自变量」易生歧义

- 原文：On the other hand for $\CR\to 0$, the argument of the square root in Eq. (\ref{nuR}) is dominated by $4$, …
- 现译：另一方面，当 $\CR\to 0$ 时，式 (\ref{nuR}) 中平方根的自变量由 $4$ 主导，……
- 问题：这里 `argument` 是「根号内的表达式（被开方数）」，不是函数的「自变量」；译作「自变量」会让读者去找某个变量。语义仍可由紧接的 $4$ 推出。
- 建议改为：
  > 另一方面，当 $\CR\to 0$ 时，式 (\ref{nuR}) 中根号内的表达式由 $4$ 主导，……

### A-03　ch15:L225 — 「条件……比上面的式 (\ref{Uinfconst}) 更强」把条件与「式」相比

- 原文：The condition $\bfn_I\in L$ is stronger than Eq. (\ref{Uinfconst}) above.
- 现译：条件 $\bfn_I\in L$ 比上面的式 (\ref{Uinfconst}) 更强。
- 问题：作者以式号代指式中的条件，直译「条件比式更强」主谓搭配略生硬；改「比上面的条件」更顺，且不丢式号。
- 建议改为：
  > 条件 $\bfn_I\in L$ 比上面的条件 (\ref{Uinfconst}) 更强。

### A-04　ch17:L72 — 段末「关于在存在背景通量时对 $u$-平面积分作积分、针对……的类似讨论」长句拗口

- 原文：See \cite[Sec.  6]{Manschot:2021qqe} for a similar discussion on the integration of the $u$-plane integral for $\CN=2^*$ supersymmetric gauge theory in the presence of a background flux.
- 现译：参见 \cite[Sec.  6]{Manschot:2021qqe} 中关于在存在背景通量时对 $u$-平面积分作积分、针对 $\CN=2^*$ 超对称规范理论的类似讨论。
- 问题：「关于在……时对……作积分、针对……的类似讨论」介词结构叠套，「对 $u$-平面积分作积分」也重复拗口；建议把修饰对象提到前面。
- 建议改为：
  > 关于存在背景通量时 $\CN=2^*$ 超对称规范理论的 $u$-平面积分的类似讨论，参见 \cite[Sec.  6]{Manschot:2021qqe}。

### A-05　ch19:L4 — 「四维流形的 $U$-平面路径积分，其中 $b_2^+=1$」条件归属不够直接

- 原文：In this section, we evaluate the $U$-plane path integral for four-manifolds with $b_2^+=1$.
- 现译：在本节中，我们计算四维流形的 $U$-平面路径积分，其中 $b_2^+=1$。
- 问题：句末「其中」按中文语序更像修饰「计算」这一动作，而原意是修饰「四维流形」的条件；虽可读懂，宜前置为定语。
- 建议改为：
  > 在本节中，我们计算满足 $b_2^+=1$ 的四维流形的 $U$-平面路径积分。

### A-06　ch19:L28 — `shift Ĝ by a holomorphic modular form` 译作「平移一个全纯模形式」易误解为平移变量

- 原文：Moreover, the ambiguity to shift $\widehat G$ by a holomorphic modular form does not change the result, …
- 现译：此外，把 $\widehat G$ 平移一个全纯模形式所带来的不确定性不会改变结果，……
- 问题：数学上 `shift X by Y` 是「给 $X$ 加上 $Y$」；「平移一个全纯模形式」在中文里更像「把某物平移一个单位」或「平移其自变量」，指代不清。
- 建议改为：
  > 此外，给 $\widehat G$ 加上一个全纯模形式所带来的不确定性不会改变结果，因为 $\CF^{\infty}$ 是单连通的。

### A-07　ch19:L84 — 「$\CR$-展开系数的整性」宜作「整数性」

- 原文：Moreover, the integrality of the $\CR$-expansion coefficients is highly nontrivial from the $q$-series expression \eqref{eq:Phi-half-zero-CP2n}.
- 现译：此外，$\CR$-展开系数的整性从 $q$-级数表达式 \eqref{eq:Phi-half-zero-CP2n} 来看是高度非平凡的。
- 问题：「整性」在中文数学中虽偶见，但易与整函数、整环等「整」的别的含义相混；此处即 `integrality`（系数为整数），作「整数性」更明确通顺。不阻断理解。
- 建议改为：
  > 此外，$\CR$-展开系数的整数性从 $q$-级数表达式 \eqref{eq:Phi-half-zero-CP2n} 来看是高度非平凡的。

### A-08　ch19:L71–72（主；并 ch15:L193；ch16:L113–115；ch17:L34；ch18:L7、L22、L29） — 公式 `\text{}`/`\rm` 内的英文说明语未译

- 原文与现译（均为原样英文）：
  - ch19:L71–72：`n\text{ is odd}`、`n\text{ is even}`（分段条件「$n$ 为奇数/偶数」）。
  - ch16:L113–115：`\text{ for }` 三处（广义指数积分 $E_l(z)$ 的分段条件）。
  - ch17:L34：`_{\tau,\bar \tau \text{ fixed}}`（求导时固定 $\tau,\bar\tau$）。
  - ch18:L7、L22、L29：`\text{and}`、`\text{or vice versa}`（两个不等式同号/异号的择一条件）。
  - ch15:L193：`{\rm and}`（联立条件中的「且」）。
- 问题：这些是公式 `\text{}`/`\rm` 内的**自然语言说明**而非数学符号；严格按「只译自然语言」，中读时在条件分支和联立处仍会读到英文。它们都是功能词，读者多能理解，不造成语义偏差；且全书多块同法保留（如 ch05:L49、L109，ch06:L66），故仅作建议，供 Lead 按公式保真纪律统一裁定。若决定公式内说明语一律不动，请在 QA 记录中把这一类明确列为例外。
- 建议改法（只动 `\text{}` 内文字与 `{\rm and}`，其余公式 token 原样）：
  - ch19:L71：`n\text{ is odd}` → `n\text{ 为奇数}`；ch19:L72：`n\text{ is even}` → `n\text{ 为偶数}`。
  - ch16:L113–115：`\text{ for }` → `\text{当 }`（三处同改）。
  - ch17:L34：`\text{ fixed}` → `\text{固定}`。
  - ch18:L7、L22、L29：`\text{and}` → `\text{且}`；`\text{or vice versa}` → `\text{或反之}`。
  - ch15:L193：`\quad {\rm and} \quad` → `\quad \text{且} \quad`。

### A-09　ch21:L172 — 「投影到这样的级数：其中只包含……」冒号后缺主谓衔接，且「$\CR$ 的幂为 $-(3\chi_h+4\bfmu^2)\bmod4$」易读成等式

- 原文：The sum over the four cusps projects onto the series that contains only terms whose power of $\CR$ is $-\left( 3\chi_h + 4\bfmu^2 \right) \mod 4$, consistent with the definition of the partition function as a $\CR$-series given in Eqs. \eqref{eq:Zee-QM-1} and \eqref{eq:ModSpaceDim}.
- 现译：对四个尖点求和，投影到这样的级数：其中只包含 $\CR$ 的幂为 $-\left( 3\chi_h + 4\bfmu^2 \right) \mod 4$ 的项，这与式 \eqref{eq:Zee-QM-1} 和 \eqref{eq:ModSpaceDim} 中给出的把配分函数作为 $\CR$ 级数的定义一致。
- 问题：冒号后的「其中只包含……的项」没有谓语中心语，读起来像未写完的残句；「$\CR$ 的幂为 $-(3\chi_h+4\bfmu^2)\bmod4$」把「幂次模 4 同余于某值」写成了「幂等于某模 4 值」。原意仍可推知。
- 建议改为：
  > 对四个尖点求和，相当于投影到只含如下项的级数：这些项的 $\CR$ 幂次 $\equiv -\left( 3\chi_h + 4\bfmu^2 \right) \pmod 4$；这与式 \eqref{eq:Zee-QM-1} 和 \eqref{eq:ModSpaceDim} 中给出的把配分函数作为 $\CR$ 级数的定义一致。

---

## 逐块结论

| 块 | 行数 | 结论 | 需处理项 |
|---|---:|---|---|
| ch15 | 258 | 忠实。标题、两条脚注、被积函数的各项因子、情形 I/II 的单值性变换（含条件强弱、不变号、生成元）全部与原文逐句对应；未发现结论性偏差。 | A-01、A-02、A-03；副 A-08（L193） |
| ch16 | 197 | 忠实。情形 III、一形式对称性致零的形式性质、两种定义（形式 $\CR$-展开 vs 固定 $\CR$）的正文、广义指数积分分段、图注及极限收敛条件均无遗漏；仅 `compact domain` 译名待统一。 | G-02（主，L81/L95/L99）；副 A-08（L113–115） |
| ch17 | 194 | 忠实。「哪种定义正确」的论证链、极限次序、$\bar\CR$ 独立性、形式求值的长式说明与弱耦合穿墙全部保留；无实质偏差。 | A-04；副 G-02（L74）；副 A-08（L34） |
| ch18 | 175 | 忠实。弱/强耦合穿墙、注记中「先展开误差函数」「墙的位置由 $\CR\to0$ 定」「极限次序敏感性」、强耦合穿墙的抵消与猜想、$\mathbb{CP}^1\times\mathbb{CP}^1$ 例子及两条注记（非整性、固定 $\CR$ 的负幂结果）均对应；唯 `chamber` 译名待统一。 | G-01（L168）；副 A-08（L7/L22/L29） |
| ch19 | 162 | 忠实。$\mathbb{CP}^2$ 求值的各分支条件（$n$ 奇偶、$\mu=0,\tfrac12$）、正幂/极点、半整数首项、模叠与自同构群、与 GNY 结果的符号匹配及 $\vartheta^+$ 造成的线性项差异论证均与原文一致；无实质偏差。 | A-05、A-06、A-07、A-08（主，L71–72） |
| ch20 | 82 | **未发现需处理项**。奇/偶格的典范形式、周期点选取、通量求和、对偶 theta 级数与对偶测度的位置条件均与原文逐句对应；仅公式块，抽看无异常。 | 无 |
| ch21 | 207 | 忠实。SW 模空间与留数表示、穿墙抵消、K3 归一化、$\kappa_j=2$、四个尖点求和投影到模 4 幂次级数、与 GKW 猜想的对应关系及 $L^2$ 解释对殆复四维流形的推广均保留；无结论性偏差。 | G-03（L205）、A-09（L172） |

（逐块计数按问题的主定位块计；G-02、A-08 的副定位行见条目内所列。）

## 合计

- **S：0 条**
- **G：3 条**（G-01 ~ G-03）
- **A：9 条**（A-01 ~ A-09）

## 建议 Lead 优先回改的 Top 5

1. **ch18:L168（G-01）** — 「在腔 $0<\epsilon<\frac15$ 中」→「在腔室 $0<\epsilon<\frac15$ 中」，并回写 `chamber → 腔室`，同时把范围外的 ch07:L26「适当的腔」改为「适当的腔室」，消除与 ch26:L87、ch30:L3/L60 的不统一。
2. **ch16:L81、L95、L99（并 ch17:L74）（G-02）** — `compact/noncompact domain` 统一为「紧致区域/非紧致区域」，改 ch16 三处，ch17:L74 保持，并回写 glossary。
3. **ch21:L205（G-03）** — 「$L^2$ 指标」→「$L^2$-指标」，对齐冻结表与 ch13:L24/L37/L95 的写法。
4. **ch19:L71–72（并 ch15:L193、ch16:L113–115、ch17:L34、ch18:L7/L22/L29）（A-08）** — 公式 `\text{}` 内 `is odd/is even/for/fixed/and/or vice versa` 与 ch15:L193 的 `{\rm and}` 是自然语言；建议一并译入 `\text{}`（`为奇数/为偶数/当/固定/且/或反之`）；若坚持公式内说明语一律不动，请把此类列为例外备案。
5. **ch19:L84（A-07）** — 「整性」→「整数性」，更符合中文数学习惯且不阻断。

（其余 A-01~A-06、A-09 可随文顺手修；都不是结论性问题。）

---

### 审校附记（不构成问题，供 Lead 备案）

- **小写 `$u$-平面积分` 是原文刻意的 4d/5d 对照，不是违反大写 U 的冻结**：ch15:L71 同句先用小写 `u-plane integral` 指四维理论的对象（[Korpas:2019cwg] 归一化为 1 的对象），再以大写 `$U$-平面积分` 对举（4d 极限下给出双重覆盖）；ch19:L13「四维 $u$-平面积分」同理。译文按源词面保留小写数学符号，忠实；不建议统一改大写。
- **`universal couplings` →「普遍耦合」不属「万有」类的误译**：ch21:L71、L76、L125 的 `universal form/couplings` 指各流形通用/普适的 SW 耦合系数 $\CA_j,\dots,\CF_j$，与 ch11/ch12/ch13 的「万有丛/万有联络」（universal bundle/connection）不是同一术语，不存在「万有」与「普遍」的跨块冲突。ch21:L71「普遍形式」可保留。
- **`spin` 按冻结保留拉丁**：ch18:L166「瞬子模空间不是 spin」「紧致非 spin 流形」、ch21:L19「Spin$^c$ 结构」均合 glossary（`spin structure / spin manifold → spin 结构 / spin 流形`；`Spin^c structure → Spin$^c$ 结构`）；未把 spin 误作「旋量丛」。
- **`moduli stack` →「模叠」**（ch19:L135、ch21 未用）与 glossary 一致；「模空间」与「模叠」未混。`mock modular forms` →「mock 模形式」（ch17:L55、ch19:L13/L34/L157）与 `quasi-modular=拟模` 未混。`Hilbert schemes of points` →「点的 Hilbert 概形」合表。`anti-derivative` →「原函数」合表。`error function` →「误差函数」合表。`indefinite theta function` →「不定 theta 函数」合表。`keyhole-shaped fundamental domain` →「钥匙孔形基本域」合表。`period point` →「周期点」、`wall of marginal stability` →「边缘稳定墙」、`Seiberg–Witten` 连字符 en dash、`Witten`/`Göttsche`/`Appell–Lerch` 人名均合表。
- **作者源疑似笔误/排印问题（照录，不计为译文问题）**：ch15:L245 `single-valuednes` 少一个 s（译文按语义译出）；ch19:L154 `only only` 重复（译文只作一个「仅」）；ch18:L74、L86 与 ch21:L47、L56 的 `\sgn(B(\bfk,J)-\sgn(B(\bfk,J'))` 缺右括号，均照录；ch21:L176 $\chi(M(2\bfmu,k),\CO(\mu_D(L))$ 的 $\chi$ 外层括号未闭合，照录；ch21:L204 `first line` 指 cases 首行情形还是第一种情形有歧义，译文照字面保留「第一行」。按规则不把这些作者源问题计为译错。
- **公式内 `\text{ for }` 等功能词的保留**已在 A-08 合并列出；不作为 S/G 计入严重度合计。
