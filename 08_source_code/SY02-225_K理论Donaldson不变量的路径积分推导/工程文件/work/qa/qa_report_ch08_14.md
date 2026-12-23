# SY02-225 语义审校报告：ch08–ch14（§2 后半 – §5 开头）

- 审校对象：`源码/chunks/ch08.tex`–`ch14.tex`（中文）逐段对照 `工程文件/work/excerpts/ch08.tex`–`ch14.tex`（英文摘录）。
- 作者源范围：`K-DW.tex` 第 1249–2550 行（已逐行核对：七块摘录合起来与作者源该区间逐行一致，仅 2551 行 `\subsection{Integrand}` 属下一块；摘录阶段无漏行，译文块亦无删段）。
- 方法：逐段通读原文与译文；自然语言（正文、图注、小节标题、脚注）逐句对照；逐处核对连接词、否定、条件、限定、量词、时态情态、指代与专名；抽查公式前后的语义对应、符号指向与编号称谓（公式/label/ref/cite 的机械对账已由脚本通过，本报告不重复报告机械 token）。
- 位置约定：`chNN:Lx` 均指**译文块** `源码/chunks/chNN.tex` 的 1-based 行号。ch10、ch12 的译文对原文硬换行做了合并（译文 153/160 行，摘录 156/161 行，内容无缺），故这两块的行号与摘录不完全同号，引用时以译文行号为准。

| 块 | 译文行数 | 摘录行数 | 正文汉字数（机械报告） | 主题 |
|---|---:|---:|---:|---|
| ch08 | 303 | 303 | 1380 | $U$-平面的对称性与单值变换 |
| ch09 | 127 | 127 | 1895 | 电荷与 BPS 箭图；$U$-平面的模参数化 |
| ch10 | 153 | 156 | 1363 | $X\times S^1$ 上的部分拓扑扭曲 |
| ch11 | 283 | 283 | 1954 | 配分函数；首次约化到 SQM；整体反常 |
| ch12 | 160 | 161 | 1426 | 背景通量诱导的“线丛”；反常抵消 |
| ch13 | 171 | 171 | 1647 | 配分函数；其他可观测量 |
| ch14 | 101 | 101 | 647 | $U$-平面积分：扭曲理论的有效作用量 |

## 总评

七块译文整体忠实度很高：未发现漏译整句/整段、无依据增译、否定或条件被反转、量词/时态情态被改、公式或编号被改、术语张冠李戴或句子不可理解的情形。**S 级 0 条。** 需要 Lead 处理的是 5 条术语/一致性层面的 G，以及 7 条不影响理解的措辞 A。G 中有 2 条是共享表已裁决而被译文违反（compact deformation、supersymmetric completion），2 条是同一数学对象跨块两名（universal connection、spin bundle），1 条是同一英文词跨块两译（loop space）。

---

## S — 严重（0 条）

未发现。七块中所有带数学/物理结论的句子（如 ch08 的 $M_\infty=M_{12}M_{34}$ 分解次序“先 ${\bf M}_{34}$ 后 ${\bf M}_{12}$”、$j$ 奇偶对应单极子/双荷子、Lefshetz 位移；ch09 的“不含有向圈”“若非空”“严格的半整数自旋”、两基本域各自的分歧点与割线等同；ch10 的“$X$ 不必有 spin 结构”“独立于 $X$ 是否容许 spin 结构而依赖 $S^1$ 的 spin 结构”；ch11 的“沿 $X$ 拓扑不变而沿 $S^1$ 不是拓扑的”“不纳入无穷小规范变换的平凡解”“当且仅当 $k$ 为奇数时是 spin”；ch12 的“线丛本身可能不存在但平方存在”“反常并非来自规范副本而是来自 $\mathbb Z_2^{(1)}$”；ch13 的“标准 Donaldson 不变量缺少 $\hat A$-亏格因子”“只是微小差异除外”；ch14 的“$\bfn_K=0$ 为简化”“只在左端相差一个符号的意义下”）与原文一一对应，未发现结论被改动或漏掉限定。

---

## G — 一般（5 条）

### G-01　ch11:L280 — “紧形变”违反已冻结术语 `compact deformation = 由紧算子给出的形变`

- 原文（excerpt ch11:L280）：The new terms involving $N$ lead to a **compact deformation** of $\sigma_A$, which induces a smooth deformation of the tangent bundle $TM_{\bfmu,k}$.
- 现译（ch11:L280）：涉及 $N$ 的新项导致 $\sigma_A$ 的一个**紧形变**，它诱导切丛 $TM_{\bfmu,k}$ 的一个光滑形变。
- 问题：`工程文件/work/glossary.tsv` 第 244 行已明确：`compact deformation → 由紧算子给出的形变`，备注“指紧算子给出的形变，不写紧变形/紧致形变；首现可括注英文 compact deformation”。译文“紧形变”既不合冻结表，也容易被读成“紧（致）空间的形变”。ch11 handoff 疑点 5 已登记存疑，但共享表此后已有裁决，应照表改。
- 建议改为：
  > 涉及 $N$ 的新项导致 $\sigma_A$ 的一个由紧算子给出的形变（compact deformation），它诱导切丛 $TM_{\bfmu,k}$ 的一个光滑形变。

### G-02　ch12:L9 — 公式内说明语 `(supersymmetric completion)` 未译，与冻结表“超对称完备化”不一致

- 原文（excerpt ch12:L9）：`S = \frac{i}{8\pi^2}\int F^{(I)}\wedge CS_3(A)+ \text{(supersymmetric completion)},`
- 现译（ch12:L9）：同左，`\text{(supersymmetric completion)}` 原样保留英文。
- 问题：`glossary.tsv` 第 285 行：`supersymmetric completion → 超对称完备化`；ch01:L22、ch04:L84、ch32:L34 均已译作“超对称完备化”。这里是公式 `\text{}` 内的自然语言，不是数学符号，保留英文使同一术语在文内出现两种面貌。因它位于公式内部、机械对账把它当数学片段，是否回改请 Lead 按公式保真纪律裁定；若要改，只需动 `\text{}` 内文字。
- 建议改为：`\text{（超对称完备化）}`（至少 `\text{(超对称完备化)}`）；若决定公式完全不动，请在此处留一条已知例外记录。

### G-03　ch13:L138、L144–145 — `universal connection/bundle` 译作“通用联络／通用主 $G$-丛”，与 ch11、ch12 的“万有联络／万有丛”不统一

- 原文：ch13:L138 “the evaluation at $p$ of the **universal connection** $\mathbb A=A_X+\alpha$”；ch13:L144 “Associated to the **universal principal $G$-bundle** …”；ch13:L145 “with connection inherited from the **universal connection**.”
- 现译：ch13:L138 “……是**通用联络** $\mathbb{A} = A_X + \alpha$ 在 $p$ 处的取值”；ch13:L144 “与**通用主 $G$-丛**（……）相伴的是……”；ch13:L145 “其联络继承自**通用联络**”。
- 问题：ch11:L133 已定义“$M_{\bfmu,k}\times X$ 上万有丛 $\mathbb E$ 上的一个**万有联络**”，ch12:L20、L53 也用“万有联络”；ch13 这里引用的正是 ch11 的 \eqref{universal connection} 与同一个 ${\mathbb A}$，却改用“通用”。同一对象两个名字，读者会以为是不同构造。`glossary.tsv` 暂无 universal connection/bundle 条目，建议回写。
- 建议：ch13:L138“通用联络”→“万有联络”；ch13:L144“通用主 $G$-丛”→“万有主 $G$-丛”；ch13:L145“通用联络”→“万有联络”。并可回写 `universal bundle / connection → 万有丛 / 万有联络`。

### G-04　ch11:L242 与 ch12:L137 — `loop space` 一处“闭路空间”、一处“环路空间”

- 原文：ch11:L242 “…because the fermion determinant cannot be globally defined as a function on the **loop space** of the target.”；ch12:L137 “…is a well-defined function on the **loop space** of the moduli space of instantons.”
- 现译：ch11:L242 “……因为费米子行列式无法整体地定义为**靶空间闭路空间**上的函数。”；ch12:L137 “是**瞬子模空间的环路空间**上的一个良定义函数。”
- 问题：同一术语 `loop space` 在同一语境（费米子行列式/配分函数作为环路空间上的函数）跨块两译，应统一。`glossary.tsv` 无 loop space 条目。另 ch11:L242 “靶空间闭路空间”缺一个“的”，读作名词堆叠。
- 建议：统一取“环路空间”（ch12 已用），把 ch11:L242 改为“……无法整体地定义为靶空间的环路空间上的函数。”；若取“闭路空间”，则改 ch12:L137。另建议回写 `loop space → 环路空间`。

### G-05　ch11:L266 的“spin 丛”与 ch12:L118“手征旋量丛”、ch13:L50“Dirac 旋量丛”不一致

- 原文：ch11:L266（摘录同号 L266）“a **spin bundle** (which fails to exist because of a $\mathbb Z_2$ gerbe)”；ch12:L118 “the chiral **spin bundle** $S$”；ch13:L50 “$S$ is the Dirac **spin bundle**”。
- 现译：ch11:L266 “一个 **spin 丛**（由于 $\IZ_2$ gerbe 而不存在）”；ch12:L118 “**手征旋量丛** $S$”；ch13:L50 “**Dirac 旋量丛**”。
- 问题：三处是同一个（阻碍存在的）spinor 丛 $S$。`glossary.tsv` 第 128–129 行：`chiral spin bundle = 手征旋量丛`、`spinor bundle = 旋量丛`，并注“本稿统一旋量丛”；ch11 保留“spin 丛”是第三种写法，也与全书统一旋量丛的裁决不符。
- 建议：ch11:L266 “一个 spin 丛（由于 $\IZ_2$ gerbe 而不存在）” → “一个旋量丛（由于 $\IZ_2$ gerbe 而不存在）”；ch12:L118、ch13:L50 不动。

---

## A — 建议（7 条）

### A-01　ch10:L83 — “沿到……的投影所作的拉回”搭配不顺

- 原文：Thus, omitting the pullbacks from the projections to the two factors, the fermions are valued in …
- 现译：因此，若略去沿到两个因子的投影所作的拉回，则费米子分别取值于 …
- 问题：“沿到两个因子的投影”介词叠用，读来拗口；原意为“来自到两个因子的投影的拉回”。不阻断理解。
- 建议：`若略去由到两个因子的投影所作的拉回`（或 `若略去来自两个因子投影的拉回`）。

### A-02　ch13:L12 — “迹取遍希尔伯特空间”搭配不当

- 原文：where the trace is over the Hilbert space $\CH$, i.e., …
- 现译：其中迹取遍希尔伯特空间 $\CH$，即 ……
- 问题：“取遍”用于“迹”不自然（迹是在空间上取的，不是遍历空间）。数学含义可由上下文判断。
- 建议：`其中迹是在希尔伯特空间 $\CH$ 上取的，即……`

### A-03　ch12:L143–145 — “满足 $S(TM)\otimes\CL^{(I)}$ 是良定义的”搭配不顺

- 原文：We conjecture that the “line bundle” $\CL^{(I)}$ over moduli space (where only $(\CL^{(I)})^{\otimes 2}$ is well defined) **is such that** $S(TM)\otimes \CL^{(I)}$ is well defined.
- 现译：我们猜测，模空间上的“线丛” $\CL^{(I)}$（其中只有 $(\CL^{(I)})^{\otimes 2}$ 是良定义的）**满足** $S(TM) \otimes \CL^{(I)}$ 是良定义的。
- 问题：`is such that` 译“满足……是良定义的”不成搭配，宜作“使得/具有如下性质”。
- 建议：`……具有如下性质：$S(TM) \otimes \CL^{(I)}$ 是良定义的。`（或 `……使得 $S(TM) \otimes \CL^{(I)}$ 是良定义的。`）

### A-04　ch13:L142–143 — “它被等同于……”多余的被动

- 原文：When we integrate out $\Phi$ it is identified with a quadratic expression in the fermions as in \eqref{eq:Phi-To-Zeta}.
- 现译：当我们积掉 $\Phi$ 时，它被等同于 \eqref{eq:Phi-To-Zeta} 中费米子的二次表达式。
- 问题：中文“被等同于”生硬；“它”指 $\Phi$，可顺手明确。
- 建议：`积掉 $\Phi$ 后，它等同于 \eqref{eq:Phi-To-Zeta} 中费米子的二次表达式。`

### A-05　ch12:L13 — “对应于与……的电耦合”两个“与”叠用

- 原文：…the first term in \eqref{eq:MixedObs} corresponds to the electric coupling with the $\mathrm{U}(1)^{(I)}$ current in \eqref{mixed CS action} after integration by parts.
- 现译：事实上，分部积分后，\eqref{eq:MixedObs} 中的第一项对应于与 \eqref{mixed CS action} 中 $\mathrm{U}(1)^{(I)}$ 流的电耦合。
- 问题：“对应于与……的电耦合”连用两个“与”，结构拗口。
- 建议：`……第一项对应于 \eqref{mixed CS action} 中与 $\mathrm{U}(1)^{(I)}$ 流的电耦合。`

### A-06　ch14:L5 — “对 \cite{…} 加以推广”搭配不自然

- 原文：For $b_2^+=1$, the path integral of the resulting theory can be evaluated by generalizing \cite{Witten:1995gf, Moore:1997pc, LoNeSha}.
- 现译：对于 $b_2^+=1$，所得理论的路径积分可以通过对 \cite{Witten:1995gf, Moore:1997pc, LoNeSha} 加以推广来求值。
- 问题：可推广的是文献中的方法/结果，“对文献加以推广”读来别扭。
- 建议：`……可以通过推广 \cite{Witten:1995gf, Moore:1997pc, LoNeSha} 中的方法来求值。`

### A-07　ch14:L12 — “拉氏量化简”连写产生“量化”歧义

- 原文：The low-energy effective Lagrangian of the $\mathrm{U}(1)^N$ theory restricted to zero modes simplifies to \cite{Marino:1998bm}
- 现译：$\mathrm{U}(1)^N$ 理论限制到零模后的低能有效拉氏量化简为 \cite{Marino:1998bm}
- 问题：“拉氏量”+“化简”连排成“拉氏量化简”，易被误读为“拉氏量化·简”。属排字歧义。
- 建议：`……的低能有效拉氏量可化简为 \cite{Marino:1998bm}`（加“可”断开）。

---

## 逐块结论

| 块 | 行数 | 结论 | 需处理项 |
|---|---:|---|---|
| ch08 | 303 | **未发现需处理项**。标题、小节标题、图注、正文与公式间的连接全部核对；矩阵/变换式前后文字与原文一致。 | 无 |
| ch09 | 127 | **未发现需处理项**。BPS 箭图段、模参数化段（含长图注）与原文逐句对应；“不含有向圈”“若非空”“严格半整数”“两基本域的等同/割线”等限定与否定均保留。 | 无 |
| ch10 | 153 | 忠实；仅 1 处措辞建议。 | A-01 |
| ch11 | 283 | 内容忠实；有 1 条冻结术语违反、2 条跨块术语不统一。 | G-01、G-04（并涉 ch12）、G-05（并涉 ch12/ch13） |
| ch12 | 160 | 内容忠实；1 条术语/未译英文，2 条措辞建议；另为 G-04、G-05 的统一对象。 | G-02、A-03、A-05 |
| ch13 | 171 | 内容忠实；1 条与 ch11/ch12 的术语不统一，2 条措辞建议；另涉 G-05。 | G-03、A-02、A-04 |
| ch14 | 101 | 内容忠实；2 条措辞建议。 | A-06、A-07 |

（逐块计数按问题的主定位块计；G-04、G-05 的副定位行分别见条目内所列 ch12:L137、ch12:L118/ch13:L50。）

## 合计

- **S：0 条**
- **G：5 条**（G-01 ~ G-05）
- **A：7 条**（A-01 ~ A-07）

## 建议 Lead 优先回改的 Top 5

1. **ch11:L280** — “紧形变”违反共享表 `compact deformation = 由紧算子给出的形变`，改“的一个由紧算子给出的形变（compact deformation）”。
2. **ch12:L9** — 公式 `\text{(supersymmetric completion)}` 未译；按共享表应为“超对称完备化”（ch01/ch04/ch32 已用此译名）。
3. **ch13:L138、L144–145** — “通用联络／通用主 $G$-丛”应统一为“万有联络／万有主 $G$-丛”（ch11:L133、ch12:L20/L53 及 ch13 自身所引 \eqref{universal connection} 均指同一构造）。
4. **ch11:L266** — “spin 丛”应统一为“旋量丛”（ch12:L118、ch13:L50 与 glossary 第 128–129 行）。
5. **ch11:L242 与 ch12:L137** — `loop space` 统一为“环路空间”，并补 ch11:L242“靶空间的环路空间”的“的”。

（若要附一条可读性小修：ch14:L12“拉氏量化简”→“拉氏量可化简”，避免“量化”误读。）

---

### 审校附记（不构成问题）

- ch08、ch09 大量出现“奇点”，原文对应 `singularity`；`cusp` 出现在 ch09:L125，译“尖点”，与冻结表一致，未混同。
- ch09 的“二重分歧覆盖／分歧点”与“分支割线”用词是大陆通行与港台/部分教材并存的写法，全文内部一致，不另立条目。
- ch10:L45 将 `commutant` 译“交换子”（算子代数用语，中心化子），在“ζ 的像的交换子 = {±1, ±γ5} 且为 ζ 像自身子群”的语境下可通，且全文仅此一见，不作为术语偏差上报。
- ch11:L90 原文 `(hitherto denoted A_X is forced to be selfdual.` 括号未闭合、且方程是 $F_+=0$（反自对偶）而原文说 selfdual；属作者源问题，译文照录“自对偶”，按规则不报、不擅改。
- ch11:L280 的 `compact deformation` 译文照录为“紧形变”，术语表裁决问题已在 G-01 报告；ch11:L90 原文 `selfdual` 与方程 $F_+=0$ 的疑似不一致不报。
