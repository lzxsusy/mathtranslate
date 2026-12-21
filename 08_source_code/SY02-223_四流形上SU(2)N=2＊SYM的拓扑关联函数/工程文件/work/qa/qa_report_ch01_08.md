# SY02-223 独立审校报告：ch01–ch08

- 审校角色：qa223a（只审不译）
- 审校范围：ch01–ch08，即 §1 引言、§2 $\mathcal N=2^*$ 理论、§3.1–§3.6；作者源全文行 **255–2262**（共 2008 行）。
- 对读输入：`源码/chunks/ch01.tex`–`ch08.tex` 与 `工程文件/work/excerpts/ch01.tex`–`ch08.tex` 逐块逐段对读；`工程文件/work/术语冻结.md`、`glossary.tsv` 为术语裁决；`handoff/ch01.md`–`ch08.md` 仅作译手声明核对；并参考 `mech_report.md`（只用于确认公式/宏/编号已机械对账，不代替语义审校）。
- 行号约定：问题条目中的“译文行”是 `源码/chunks/chNN.tex` 的局部行；“源局部行”是 `excerpts/chNN.tex` 的局部行；括号内“全文行”按各块起始行换算（ch01 +254、ch02 +420、ch03 +570、ch04 +945、ch05 +1261、ch06 +1487、ch07 +1774、ch08 +1914）。
- 范围限制：本次只写本报告，未改动任何译文、source chunk、共享术语表或其他工程文件。

## 一、总评

**S（严重）= 0；G（需处理）= 1；A（建议）= 3。** 另列源文疑点 16 条（不计入 S/G/A）：其中 14 条为译手 handoff 登记项，全部核实为确实可疑；2 条为本次审读新增。

**总体结论：** 八个块的翻译完整、忠实，未发现 S 级错误。没有整句/整段漏译、增译，没有发现否定、量词、条件、比较方向或数学指称被改变；未发现公式内自然语言 `\text{}` 被改坏或译文与显示式矛盾。**冻结术语全部符合**：`almost complex` 一律“殆复（结构/流形）”、`vector multiplet/vectormultiplet` 一律“矢量多重态”、`hypermultiplet` 一律“超多重态”、`mock` 全部保留拉丁、`Euler class` 为“Euler 类”、`Euler characteristic` 为“Euler 示性数”、`monodromy` 为“单值变换”、`single-valuedness` 为“单值性”、`wall-crossing` 为“穿墙”、`S-duality` 为“S-对偶”、`prepotential` 为“预势”等；未发现黑名单异译。

唯一需处理项是 ch01 将 `suggest` 的情态弱化为断言“表明”（G-01）。三项 A 均不改变可恢复的数学含义，分别是“伴随/相伴”的术语精度（A-01）、非冻结新术语 `fixed point locus` 的跨块不统一（A-02）、以及“二次上循环”的可读性歧义（A-03），供 Lead 决定是否回改。

各块段落数与源一一对应（ch01 16/16、ch02 13/13、ch03 22/22、ch04 15/15、ch05 15/15、ch06 17/17、ch07 7/7、ch08 22/22）；无空段、无整段缺失，无残留英文散文。各块标题、环境、标签、引用、脚注、强调与 caption 均完整；唯一的 `\text{Tr}`（ch03 译文 113 行 / 源 159 行）与源一致。

## 二、逐条问题

### 问题索引

| 编号 | 级别 | 块 | 译文行 | 源局部行（全文行） | 摘要 |
|---|---|---|---|---|---|
| G-01 | G 需处理 | ch01 | 77 | 77（331） | `suggest` 被译为断言“表明”，丢失一层情态 |
| A-01 | A 建议 | ch01 | 100 | 100（354） | `associated` 译“伴随的”，与全稿 `adjoint`=“伴随”相混 |
| A-02 | A 建议 | ch07 / ch08 | 63 / 120 | 103（1877） / 126（2040） | `fixed point locus` 跨块分别作“不动点轨迹”和“不动点集” |
| A-03 | A 建议 | ch06 | 6 | 8（1495） | `degree two co-cycles` 译“二次上循环”，易误读为“二次/次级上循环” |

---

### G-01（G，需处理）ch01：`suggest` 的情态被抬升为“表明”

- **位置：** ch01 译文第 77 行；源 `excerpts/ch01.tex` 第 77 行（全文源行 331）。
- **原文摘录：**
  > Formal path integral arguments suggest that, while the formulation of the QFT path integral makes use of a choice of Riemannian metric on $X$, nevertheless, the result of the QFT path integral should be independent of this choice of metric.
- **译文现状：**
  > 形式路径积分论证表明：尽管 QFT 路径积分的表述要选用 $X$ 上的一个黎曼度规，QFT 路径积分的结果仍应当与这一度规选择无关。
- **问题说明：** 原文有 `suggest` 与 `should` 两层弱化。译文只保留了 `should` 的“应当”，却把 `suggest` 译成“表明”，把“提示/似乎表明”升格为断言。`suggest` 是《术语冻结》§四.5 明确要求保留的情态词（“不把猜想／预期／提议译为已证事实”）。这一句紧接下文“However, careful analysis reveals that the alleged metric-independence is not quite true”，原文的谨慎语气是论证结构的一部分，不应削平。这是情态层面的语义偏移，不是纯风格差异。
- **建议改法（可直接替换）：** 将第 77 行“形式路径积分论证表明：”改为
  > 形式路径积分论证提示：
  或
  > 形式路径积分论证似乎表明：
  其余文字不动（“仍应当”保留 `should`）。改后为：“形式路径积分论证提示：尽管 QFT 路径积分的表述要选用 $X$ 上的一个黎曼度规，QFT 路径积分的结果仍应当与这一度规选择无关。”

---

### A-01（A，建议）ch01：`associated` 译作“伴随的”，与 `adjoint` 的中文定名相混

- **位置：** ch01 译文第 100 行；源 `excerpts/ch01.tex` 第 100 行（全文源行 354）。
- **原文摘录：**
  > Since $X$ has a ${\rm Spin}^c$ structure $\fs_{\rm uv}$ there is an associated rank 2 bundle $W^+ \to X$ of chiral spinors and we choose a section $M\in \Gamma(W^+ \otimes {\rm ad}P)$.
- **译文现状：**
  > 由于 $X$ 具有 ${\rm Spin}^c$ 结构 $\fs_{\rm uv}$，存在一个伴随的秩 2 手征旋量丛 $W^+ \to X$，我们选取一个截面 $M\in \Gamma(W^+ \otimes {\rm ad}P)$。
- **问题说明：** 本范围及全稿的 `adjoint/adjoint-valued` 一律用“伴随”（伴随表示、伴随值超多重态、伴随丛），而 `associated bundle` 按冻结表为“伴丛”，ch06 第 120 行“associated bundles”译“伴丛”、第 139 行“associated Spin$^c$ structure”译“相伴 Spin$^c$ 结构”，ch08 第 249 行“associated bundle”译“相伴丛”。此处 $W^+$ 是与 $\mathrm{Spin}^c$ 结构相伴（associated）的旋量丛，不是伴随丛；译“伴随的”会造成 `associated` 与 `adjoint` 两个概念在中译里同词。读者凭“手征旋量丛”及上下文仍可恢复原意，故列 A 而非 G。
- **建议改法（可直接替换）：** 将“存在一个伴随的秩 2 手征旋量丛”改为
  > 存在一个相伴的秩 2 手征旋量丛
  其余不动。

---

### A-02（A，建议）ch07 与 ch08：`fixed point locus` 跨块译法不一致

- **位置：** ch07 译文第 63 行 / 源 `excerpts/ch07.tex` 第 103 行（全文源行 1877）；ch08 译文第 120 行 / 源 `excerpts/ch08.tex` 第 126 行（全文源行 2040）。
- **原文摘录（同一术语，两处）：**
  > The fixed point locus of this equation consists of two components …（ch07）
  >
  > For $X$ a K\"ahler manifold, the VW equations are left invariant under the $U(1)_B$ symmetry, and the fixed point locus consists of two components …（ch08）
- **译文现状：**
  > ch07 第 63 行：该方程的**不动点轨迹**由两个分支组成……
  >
  > ch08 第 120 行：……**不动点集**由两个分支组成……
- **问题说明：** `fixed point locus` 不是冻结表条目，两译法单独看都通，但同一英文术语在两块译法不同，属跨块术语不一致。`handoff/ch07.md` 已把“不动点轨迹”登记为新术语，而 ch08 未登记“不动点集”。同一块内 ch07 还把 `Abelian locus` 译“阿贝尔轨迹”，与“轨迹”口径一致；建议全稿统一取“不动点轨迹”。
- **建议改法（可直接替换）：** ch08 第 120 行“不动点集由两个分支组成”改为
  > 不动点轨迹由两个分支组成
  （若 Lead 裁定全稿改用“不动点集”，则反向统一 ch07 第 63 行及相应 `locus` 译法，并补充术语表；两种均可，但应只保留一种。）

---

### A-03（A，建议）ch06：“二次上循环”有“二次/次级”误读空间

- **位置：** ch06 译文第 6 行；源 `excerpts/ch06.tex` 第 8 行（全文源行 1495）。
- **原文摘录：**
  > The intersection form on $H^2(X, \mathbb{Z})$ provides a natural non-degenerate bilinear form $B : (L \otimes \mathbb{R}) \times (L \otimes \mathbb{R}) \to \BR$ that pairs degree two co-cycles,
- **译文现状：**
  > $H^2(X, \mathbb{Z})$ 上的相交形式给出自然的非退化双线性形式 $B : (L \otimes \mathbb{R}) \times (L \otimes \mathbb{R}) \to \BR$，它将二次上循环配对，
- **问题说明：** `degree two` 在这里修饰 `co-cycles`，指“2 次（上）闭链/上循环”，与 $H^2$ 的次数一致；“二次上循环”在中文数学语境中容易被读成“二次（quadratic）上循环”或“次级上循环”，虽然读者可由 $H^2$ 自行校正，但这是一个可避免的歧义。另同块第 118、154 行把 `cocycle condition` 译“余循环条件”，此处 cohomology 意义下用“上循环/上闭链”本可区分，但“二次”的歧义仍建议消除。
- **建议改法（可直接替换）：** 将“它将二次上循环配对”改为
  > 它将 2 次上循环配对
  或更合中文习惯：
  > 它对 2 次上闭链作配对
  其余不动。

---

## 三、已核实无问题的重点

1. **完整性。** 八块均逐段对读，段落数一一对应；未发现整句、整段、列表项、脚注、caption 漏译或增译。标题层级、环境、标签、引用、`\be…\ee`、`$$…$$`、`tikzcd`/`tikzpicture` 结构均与源一致，且与 `mech_report.md` 的机械对账结果相符。未发现残留英文散文（除人名、术语拉丁词与数学外）。
2. **公式内自然语言与数学—叙述一致性。** 本范围唯一 `\text{}` 是 ch03 的 `\text{Tr}[\phi^2]`，译文与源逐字同；未发现 `\text{}` 被翻译或改坏。公式、上下标、宏、引用键均按源保留；叙述中与显示式相关的符号（如 $c_1(\mathfrak s)$、$\Delta_{\rm phys}$、$b_2^\pm$、$e_j$、$\vartheta_j$、$\eta$、$\epsilon_\pm$、$\chi,\sigma$、$h^\lor_G$ 等）与公式相符，未发现语义矛盾。
3. **情态（除 G-01 外）。** 已逐条核对 `expect / expected / conjecture / should / would / might / appears / believe / hope / nice / interesting / important / must` 等：
   - ch01 “we have reasons to believe” → “我们有理由相信”；“should be smooth manifold invariants” → “应当是光滑流形不变量”；
   - ch02 “it appears that no choice … will lead” → “似乎无论如何选择……都不会产生”；“It would be nice” → “将会是很好的”；“must be left for future work” → “必须留待未来的工作”；
   - ch03 “could be derived” → “可以……导出”；ch04 “would have been” → “就会是”；
   - ch05 “one might wonder” → “人们或许会想”；ch06 “one might prefer” → “人们可能更愿意”；
   - ch08 “should remind one” → “应当使人联想到”；“leads one to conjecture” → “这使人猜想”；“Indeed we will confirm” → “事实上，我们将……证实”；“at least formally” → “至少在形式上”。
   以上均保留不确定程度；唯一例外为 G-01。
4. **否定、条件、量词、方向。** 抽查并通读所有 `not/never/no/only/all/any/every/each/unless/without` 等所在句，未发现丢失或反转。例如：ch01 “not quite true” → “并不完全成立”、“does not rely” → “不依赖”；ch02 “unless $\sigma=0\pmod 8$ … multi-valued” → “除非……该因子是多值的”、“no globally valid duality frame” → “不存在全局有效的对偶标架”、“Only when all the factors are combined” → “只有将所有因子合并”；ch05 “$v$ can never assume these values” → “$v$ 绝不能取这些值”；ch08 “only non-vanishing for $b_2^+$ odd” → “仅在 $b_2^+$ 为奇数时非零”。`counter-clockwise/clockwise` 的对应（ch04 第 158 行“逆时针”/“顺时针”）亦正确。
5. **冻结术语。** 已用全文检索逐词复核：
   - `almost complex` / `ACS`：全部“殆复（结构/流形）”“ACS”，无“近复/几乎复”；
   - `vector multiplet` / `vectormultiplet`：全部“矢量多重态”，无“向量多重态”；
   - `hypermultiplet`：全部“超多重态”；`adjoint-valued` → “伴随值”；
   - `mock modular form(s)`：全部“mock 模形式”，无“假模/模拟”；
   - `Euler class`：ch01 第 139 行“$U(1)$-等变 Euler 类”；`Euler characteristic`：ch06 第 71 行“全纯 Euler 示性数”、ch08 第 6 行“Euler 示性数”；本范围无 `Euler number`，未混用；
   - `monodromy`：ch03 开头及 ch04、ch05 全部“单值变换”；`single-valuedness` → “单值性”，`multi-valued` → “多值的”；
   - `topological correlator` → “拓扑关联函数”；`topological twist` → “拓扑扭曲”；`wall-crossing` → “穿墙”；`S-duality` → “S-对偶”；`prepotential` → “预势”；`period point` → “周期点”；`virtual dimension` → “虚拟维数”；`expected dimension` → “期望维数”；`localization` → “局部化”；`instanton` → “瞬子”；`Seiberg–Witten`、`Vafa–Witten`、`Donaldson–Witten` 等人名保留拉丁；`k` 的 `instanton number` → “瞬子数”。
6. **译手 handoff。** 各块“已完成/全量中译”的声明与文本实际一致；handoff 中登记的源文疑点 14 条全部复核为确实可疑（见下表），未发现译手把存疑公式“顺手改掉”的情况；handoff 新术语均与冻结表及上下文相容，除 A-02 的跨块不一致外未发现冲突。

## 四、源文疑点表

> 说明：本表只记录“作者源确实可疑”之处，不要求译手改公式。除 D-12 会使译文相应半句缺谓语、以及 D-08 的 `C` 与 D-13 的 `\BZ` 可能让读者停顿外，其余拼写/语法笔误均已被译文按可成立的语义妥帖处理。14 条来自 handoff（D-01–D-12、D-15、D-16），D-13、D-14 为本次新增。

| 编号 | 块 / 源局部行（全文行） | 原文表述 | 核实意见与处理建议 |
|---|---|---|---|
| D-01 | ch01 / 141（395） | `nonablian monopole equations` | 确为 `nonabelian` 拼写脱字；译文第 141 行作“非阿贝尔”，无需改。 |
| D-02 | ch01 / 113（367） | `For a K\"ahler manifolds` | 单复数搭配笔误（应为 `a Kähler manifold` 或 `Kähler manifolds`）；译文第 113 行“对于 Kähler 流形”正确，无需改。 |
| D-03 | ch02 / 33（453） | `According to standard folkore` | 确为 `folklore` 拼写脱字；译文第 33 行“按照通常的说法”已按义处理，无需改。 |
| D-04 | ch02 / 89–90（509–510） | `where $\Phi^{J}_\nu$ can conveniently be done by integration by parts` | 确可疑：`done` 缺少宾语，应为 `evaluated/computed`；译文第 84 行“可以方便地用分部积分计算”已补足语义，无需改公式。 |
| D-05 | ch03 / 317–318（887–888） | `The derivative of $\Lambda \partial_\Lambda \CF$ is a monomial in $m$, $\Lambda \partial_\Lambda \CF=-\frac{3}{8\pi i}m^2$.` | 高度可疑：若照字面读为“$\Lambda\partial_\Lambda F$ 的导数”，就与紧随的等式（直接给出 $\Lambda\partial_\Lambda F$ 本身）矛盾；疑 `of` 为衍字或原意为 `The derivative $\Lambda\partial_\Lambda F$ is …`。译文第 232 行“导数 $\Lambda\partial_\Lambda F$ 是 $m$ 的单项式”采后者，未改公式。 |
| D-06 | ch04 / 93（1038） | `results in the the literature` | `the the` 重复，确为笔误；译文只出现一次“文献”，无需改。 |
| D-07 | ch04 / 94（1039） | `(upto complex conjugation)` | `upto` 应为 `up to`；译文“（相差复共轭）”正确，无需改。 |
| D-08 | ch05 / 36（1297） | `$C(\tau,\tau_{\rm uv})$ equals $\phi_{2,C}(\tau,v;\tau_{\rm uv})$ with $C$ given by` | 确可疑：紧随的公式定义的是 $\phi_{2,C}$，不是 $C$；疑应为 `with $\phi_{2,C}$ given by`。译文第 36 行照录为“其中 $C$ 由下式给出”，属忠实保留；若 Lead 允许订正源文表述，可改为“其中 $\phi_{2,C}$ 由下式给出”，否则保持并归档，不建议由译手擅改。 |
| D-09 | ch05 / 110（1371） | `Note that the rhs of (\ref{tauvtauUV}) RG flow independent.` | 脱系动词 `is`；译文第 110 行“与 RG 流无关”已补足，无需改。 |
| D-10 | ch05 / 148（1409） | `\varphi_{1,C}(-1/\tau,\dots)=\dots\varphi_{2,C}(\dots)`，而前文（局部 29、40、54 行；全文 1290、1301、1315）均作 `\phi_{1,C},\phi_{2,C},\phi_{3,C}` | 确认字形/宏名不统一（`\varphi` 对 `\phi`），但只是字体变体，不构成数学矛盾；公式照录正确，无需改。 |
| D-11 | ch06 / 3（1490） | `index formula's for the virtual dimensions` | 所有格撇号误用，应为 `formulas/formulae`；译文“指标公式”正确，无需改。 |
| D-12 | ch06 / 64（1551） | `For a simply connected four-manifold $X$, $\pi_1(X)$ and $b_1=0$, and we thus naturally assume that $b_2^+$ odd.` | 高度可疑：应为 $\pi_1(X)=0$ 且 $b_1=0$；`and` 前脱 `=0`。译文第 50 行照录为“$\pi_1(X)$ 与 $b_1=0$”，句子因此缺谓语、可读性受影响，但这是源文脱字；是否允许在中文正文补“$=0$”或改为“$\pi_1(X)=0$ 且 $b_1=0$”应由 Lead 统一裁决，不要求译手擅改公式。另 $\pi_1(X)=0$ 与 $b_1=0$ 在单连通情形下确实同时成立。 |
| D-13 | ch06 / 12（1499） | `We let $H^{2,\pm}(X,\mathbb{R})$ be the positive and negative definite subspace of $H^2(X,\BZ)$` | **本次新增，可疑。** $H^{2,\pm}(X,\mathbb R)$ 的定义域应为 $H^2(X,\mathbb R)$，不可能是整系数上同调 $H^2(X,\mathbb Z)$ 的子空间；疑 `\BZ` 应为 `\BR`。译文第 10 行照录数学，不要求改公式；建议记入源文勘误。 |
| D-14 | ch06 / 98（1585） | `there is a unique positive definite direction in $H^{1,1}(X,\mathbb{R})$ spanned a harmonic two-form.` | **本次新增，轻微。** `spanned` 后脱 `by`；译文第 76 行“由调和 2-形式张成的”已按义补足，无需改。 |
| D-15 | ch08 / 35（1949） | `One the other hand, again using the almost complex structure` | `One` 应为 `On`；译文第 36 行“另一方面”正确，无需改。 |
| D-16 | ch08 / 164（2078） | `Since the Lie algebra's of $SU(2)$ and $SO(3)$ are isomorphic` | `Lie algebra's` 应为 `Lie algebras`（复数所有格误用）；译文第 148 行“Lie 代数同构”正确，无需改。 |

**源文疑点小结：** 16 条中 14 条为 handoff 已登记、本次复核确认；D-13、D-14 为本次新增。所有疑点均未由译手改动数学；译文在相应处或按原样保留（D-08、D-10、D-12、D-13），或按可成立的语义顺译并已在 handoff 报备（其余）。D-12 是唯一可能被读者视为中文病句的位置，但根源在源文，修复须由 Lead 决定是否允许补公式字符。

## 五、给 Lead 的最小回改清单

1. **（G-01，建议回改）** `源码/chunks/ch01.tex` 第 77 行：“形式路径积分论证**表明**：” → “形式路径积分论证**提示**：”（或“似乎表明”）。
2. **（A-01，可选）** `ch01.tex` 第 100 行：“存在一个**伴随的**秩 2 手征旋量丛” → “存在一个**相伴的**秩 2 手征旋量丛”。
3. **（A-02，可选）** `源码/chunks/ch08.tex` 第 120 行：“**不动点集**由两个分支组成” → “**不动点轨迹**由两个分支组成”（与 ch07 第 63 行及 ch07 handoff 登记一致）。
4. **（A-03，可选）** `源码/chunks/ch06.tex` 第 6 行：“它将**二次上循环**配对” → “它将 **2 次上循环**配对”（或“它对 2 次上闭链作配对”）。
5. **源文疑点** 不改译文公式；D-08（`with C given by`）、D-12（`π1(X) and b1=0`）、D-13（`H^2(X,\BZ)`）建议 Lead 归入源文勘误／裁决记录，其余为拼写或语法笔误，译文已妥为处理。

---

*报告完。审校：qa223a，2026-12-21。*

## 六、Lead 回改与裁决（2026-12-21）

- **G-01 已修**：`ch01.tex` 第 77 行「表明」→「提示」，保留 `suggest` 的弱情态；`should` 的「应当」未动。
- **A-01 已修**：`ch01.tex` 第 100 行「伴随的秩 2 手征旋量丛」→「相伴的…」，避免与 adjoint=伴随 相混。
- **A-02 已修**：依 ch07 handoff 与库内「fixed point locus=不动点轨迹」统一定译，`ch08.tex` 第 120 行「不动点集」→「不动点轨迹」；登记入 glossary。
- **A-03 已修**：`ch06.tex` 第 6 行「二次上循环」→「2 次上循环」，消除 quadratic/secondary 歧义。
- 源文疑点 D-01–D-16 全部只登记、不改公式；D-08、D-12、D-13 等收进资料卡 04 的疑似原文笔误表，正文维持作者源写法。
