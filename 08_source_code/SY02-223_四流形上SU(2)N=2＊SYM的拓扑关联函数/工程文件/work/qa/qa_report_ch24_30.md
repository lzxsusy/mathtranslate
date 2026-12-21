# SY02-223 独立审校报告：ch24–ch30

- 审校角色：qa223d（只审不译）
- 审校范围：ch24–ch30，即 §8 class S 推广（§8.1–§8.6）、§9 进一步开放问题与致谢、附录 A 模形式、附录 B 推导、附录 C 殆复四维流形、附录 D 符号表；作者源全文行 **6806–8351**（共 1546 行）。
- 对读输入：`源码/chunks/ch24.tex`–`ch30.tex` 与 `工程文件/work/excerpts/ch24.tex`–`ch30.tex` 逐块逐段对读；`工程文件/work/术语冻结.md`、`glossary.tsv` 为术语裁决；`handoff/ch24.md`–`ch30.md` 仅作译手声明核对。所有 excerpts 已与 `work/arxiv_src/2starUplane_v21arXiv.tex` 对应行逐行比对，7 块全部 0 差异。
- 行号约定：问题条目中的“译文行”是 `源码/chunks/chNN.tex` 的局部行；“源局部行”是 `excerpts/chNN.tex` 的局部行；括号内“全文行”按各块起始行换算（ch24 +6805、ch25 +6944、ch26 +7171、ch27 +7489、ch28 +7536、ch29 +7919、ch30 +8213）。
- 范围限制：本次只写本报告，未改动任何译文、source chunk、共享术语表或其他工程文件；未编译、未运行会改共享文件的脚本。
- 辅助核对：`qa/mech_report.md` 显示七块机械对账 OK（仅用于确认公式/宏/编号/控制序列未变，不代替语义审校）；`qa/layout_changes.tsv` 所列本范围改动（ch29 第 32–37、122–124、162–174 行的 `{\footnotesize...}` 包裹、ch26 第 14 行一个 `\mbox`、ch30 表宽 12cm→9.6cm）均只动排版，未动字句与数学。

## 一、总评

**S（严重）= 0；G（需处理）= 1；A（建议）= 2。** 另列源文疑点 19 条（不计入 S/G/A）：其中 16 条来自 handoff（含 2 条经核实属“可解的省略/用语”而非错误），3 条为本次审读新增（D-14、D-17、D-19）。

**总体结论：** 七个块的翻译完整、忠实，未发现 S 级错误；没有整句、整段或列表项漏译/增译，没有发现否定、量词、条件、比较方向、因果或情态被改变；未发现公式内自然语言被改坏或译文与显示式矛盾。**§8 的性质把握正确**：作者反复声明本节只是“粗线条、纲领性的”研究提议，译文在全部关键节点保留了 `propose / expect / should / would be interesting / suggested / no proof / folklore / open possibility / not been written down / needs to be understood better` 的情态，没有把 §8 写成已完成的证明。**致谢** 17 位人名、机构名与三个资助编号全部逐一核对无漏无错。

**术语一致性：** 除 G-01 的五膜/5-膜写法外，本范围冻结术语全部符合：`class S` 一律“类 S 理论/类 S”；`tensor multiplet` 一律“张量多重态”；`partition vector` 一律“配分向量”；`Eisenstein series` 一律“Eisenstein 级数”；`Dedekind eta function` 一律“Dedekind eta 函数”；`Appell–Lerch sum` 一律“Appell–Lerch 和”；`bi-modular form` 一律“双模形式”（首现有英文括注）；`quasi-modular form` →“拟模形式”；`quantum modular form` →“量子模形式”；`almost complex structure (ACS)` 一律“殆复结构（ACS）/殆复四维流形”，无“近复/几乎复”；`M5-brane` 的两处直称（ch26 第 75、133 行）作“M5-膜”。全范围 grep 未检出“近复、几乎复、向量多重态、假模、艾森斯坦、超共形场理论、墙穿越、跨壁、边际稳定、全纯异常、米制、扭转、扭化、欧拉类、前势、动量映射、局域化、Coulomb 分支、U 平面、交叉形式”等禁用异译（ch28 第 23 行“拟模形式”为唯一命中“模形式”检索的合法条目）。`mock 模形式` 在本范围无英文 `mock` 出现，不适用核对。

唯一 G 是把同一对象 M5-膜写成“横向五膜 / M-理论五膜 / 5-膜”，属冻结术语口径与跨块统一问题，不改变可恢复的物理所指。两项 A 分别为 ch25 一个限定语漏译（“局部标架群”）与 ch27 “紧变形”的可读性歧义，均不改变可恢复的数学含义，供 Lead 决定是否回改。

七块段落数（以空行分段）与源一一对应：ch24 18/18、ch25 41/41、ch26 72/72、ch27 11/11、ch28 18/18、ch29 15/15、ch30 2/2；无空段、无整段缺失，无残留整句英文散文（人名、术语拉丁词与 LaTeX 注释除外）。ch27 译文第 16 行整段 `%` 注释与源第 16 行同为源文注释（重复草稿），不属漏译。各块标题、环境、标签、引用、脚注、强调与 list 结构完整，与机械对账相符。

## 二、逐条问题

### 问题索引

| 编号 | 级别 | 块 | 译文行 | 源局部行（全文行） | 摘要 |
|---|---|---|---|---|---|
| G-01 | G 需处理 | ch24 / ch26 | 40、50 / 99 | 40、50 / 99（6845、6855 / 7270） | M5-膜被写作“横向五膜”“M-理论五膜”“5-膜”，与冻结表及同块“M5-膜”不一致 |
| A-01 | A 建议 | ch25 | 52–53 | 52–53（6996–6997） | “the spin lift of the local frame group”漏译“局部标架群”，字面成了“Spin(4) 的 spin 提升” |
| A-02 | A 建议 | ch27 | 14 | 14（7503） | “compact deformation”直译“紧变形”，易误读为紧致性形变；实指紧算子给出的形变 |

---

### G-01（G，需处理）ch24 / ch26：M5-膜出现“五膜 / 5-膜 / M5-膜”三种写法

- **位置：**
  - ch24 译文第 40 行；源第 40 行（全文源行 6845）；
  - ch24 译文第 50 行；源第 50 行（全文源行 6855）；
  - ch26 译文第 99 行；源第 99 行（全文源行 7270）。
  - 对照（正确写法）：ch26 译文第 75 行 / 源第 75 行（全文 7246）作“M5-膜”；译文第 133 行 / 源第 133 行（全文 7304）作“M5-膜”。ch25 译文第 201 行“M5 张量多重态”对应源 `M5 tensor multiplet`，不是 brane 直称，不在本条修改范围。
- **原文摘录：**
  > (In some cases, these represent transverse five-branes.)（ch24 第 40 行）
  >
  > The physics of the theory on $X$ can be described by the decoupling limit of a single M-theory fivebrane wrapped on $\Sigma \times X$ \cite{Witten:1997sc}.（ch24 第 50 行）
  >
  > As we have just discussed, when defining the 5-brane partition function a crucial ingredient is the choice of QRIF.（ch26 第 99 行）
- **译文现状：**
  > （在某些情形下，它们表示横向**五膜**。）（ch24 第 40 行）
  >
  > $X$ 上该理论的物理可以用包裹在 $\Sigma \times X$ 上的单个 **M-理论五膜**的退耦极限来描述 \cite{Witten:1997sc}。（ch24 第 50 行）
  >
  > 正如我们刚才所讨论的，定义 **5-膜**配分函数时，一个关键要素是 QRIF 的选择。（ch26 第 99 行）
- **问题说明：** 《术语冻结》§三明确列 `M5-brane / M2-brane / M-theory` → `M5-膜 / M2-膜 / M-理论`，`glossary.tsv` 同。`M-theory fivebrane` 与后文的 `the 5-brane` 所指即 M5-膜（同一篇文章 ch26 的两处 `M5-brane` 已译“M5-膜”）。译文却在同一对象上并用“横向五膜”“M-理论五膜”“5-膜”“M5-膜”四种词形。`handoff/ch24.md` 已登记新术语 `fivebrane=五膜`、`handoff/ch26.md` 未单列“5-膜”，均只是译手声明，不能覆盖冻结表的硬约束；Lead 应统一。由于上下文与 `M5`/`M-theory` 限定语使所指仍可恢复、不存在与别的膜混淆的风险，列 G 而非 S。若 Lead 认为 `fivebrane` 是独立于 `M5-brane` 的新词而保留“五膜”，则应把它明确写进术语表并同时统一 ch26 的“5-膜”，不能三种写法并存。
- **建议改法（可直接替换）：**
  - ch24 第 40 行：“它们表示**横向五膜**” → “它们表示**横向 M5-膜**”；
  - ch24 第 50 行：“单个 **M-理论五膜**的退耦极限” → “单个 **M5-膜**的退耦极限”（若想保留“M-理论”字样，可作“M-理论中的单个 **M5-膜**的退耦极限”）；
  - ch26 第 99 行：“定义 **5-膜**配分函数时” → “定义 **M5-膜**配分函数时”；
  - 术语表补记 `fivebrane / five-brane / 5-brane → M5-膜`（归并入现有 M5-brane 条）。

---

### A-01（A，建议）ch25：`the local frame group` 限定语漏译，Spin(4) 与 spin 提升的语义关系被拧反

- **位置：** ch25 译文第 52–53 行；源 `excerpts/ch25.tex` 第 52–53 行（全文源行 6996–6997）。
- **原文摘录：**
  > Topological twisting identifies, locally, $SU(2)_R$ with a factor $SU(2)_+$ of the spin lift of the local frame group $Spin(4) \cong SU(2)_+ \times SU(2)_-$. On non-spin manifolds we cannot define a spin $SU(2)_+$ principal bundle globally.
- **译文现状：**
  > 拓扑扭曲在局部将 $SU(2)_R$ 与 $Spin(4) \cong SU(2)_+ \times SU(2)_-$ 的 spin 提升的一个因子 $SU(2)_+$ 等同起来。在非 spin 流形上，我们无法整体定义 spin 的 $SU(2)_+$ 主丛。
- **问题说明：** 原文的 `Spin(4) ≅ SU(2)_+×SU(2)_-` 是“局部标架群的 spin 提升”的名称（局部标架群为 SO(4)）；译文删去限定语 `of the local frame group`，并把 `Spin(4)` 直接放在“……的 spin 提升”之前，中文结构变成“Spin(4) 的 spin 提升”，字面上等于对一个已经是 spin 群的群再取一次 spin 提升，数学上多了一层且不准确。读者凭 `Spin(4)` 与后半句“不能整体定义 spin 主丛”仍能恢复原意，故列 A 而非 G。这是限定成分漏译，不是风格问题。
- **建议改法（可直接替换）：** 将第 52–53 行首句改为
  > 拓扑扭曲在局部将 $SU(2)_R$ 与局部标架群的 spin 提升 $Spin(4) \cong SU(2)_+ \times SU(2)_-$ 的一个因子 $SU(2)_+$ 等同起来。
  其余文字不动。若要求逐字对应源序，也可作“与局部标架群 $Spin(4)\cong SU(2)_+\times SU(2)_-$ 的 spin 提升的一个因子 $SU(2)_+$ 等同起来”，但上一句的定语顺序更合中文且数学关系更清楚。

---

### A-02（A，建议）ch27：“紧变形”易被读成紧致性/紧化形变，实际含义是“由紧算子给出的形变”

- **位置：** ch27 译文第 14 行；源 `excerpts/ch27.tex` 第 14 行（全文源行 7503）。
- **原文摘录：**
  > Our discussion of the relation of the VW and adjoint-SW equations shows that they are not the same in general, but rather are related by a compact deformation.
- **译文现状：**
  > 我们对 VW 方程与伴随 SW 方程之间关系的讨论表明，它们在一般情形下并不相同，而是通过**紧变形**相互关联。
- **问题说明：** “紧变形”是 `compact deformation` 的字面直译，中文数学语境没有稳定对应术语，容易被读成“紧（致）的形变”（参数空间紧）或“紧化形变”，与该文实际含义不符。同文 ch08 源第 113–114 行（ch08 译文第 111 行）说明这一关系是：`The VW equations and the deformed VW equations ... differ by a compact operator on the space of fields.`（“VW 方程与形变的 VW 方程……相差场空间上的一个紧算子。”）因此此处 `compact deformation` 指由紧算子给出的形变，而非紧致性。译法本身是逐字直译、没有断言相反命题，故列 A；但这是影响读懂“何以两方程不同而模空间仍可猜测拓扑等价”的关键限定，建议加清晰。`handoff/ch27.md` 已把“compact deformation 暂译紧变形”登记为待裁定项，本条即对该项的处置建议。
- **建议改法（可直接替换）：**
  > 我们对 VW 方程与伴随 SW 方程之间关系的讨论表明，它们在一般情形下并不相同，而是通过**一个由紧算子给出的形变**相互关联。
  或更短：
  > ……而是**由一个紧算子所给出的形变**相互关联。
  其余文字不动。若 Lead 不愿在 §8 以外补入 ch08 的“紧算子”信息，最低限度可改为“而是通过一个**紧形变**（紧算子形变）相互关联”，并在术语表中登记 `compact deformation`；不建议继续保留无说明的“紧变形”。

---

## 三、已核实无问题的重点

1. **完整性与结构。** 七块逐段对读，空行分段数一一对应（18、41、72、11、18、15、2）；未发现整句、整段、列表项、脚注或标题漏译/增译。`\section`/`\subsection`/`\begin{enumerate}`/`\begin{itemize}`/`longtable` 与脚注均与源对应；ch27 第 16 行是源文自带的 `%` 注释段（另一草稿），译文行 16 也是同样的 `%` 注释，不属正文漏译。正文没有残留整句英文散文。`qa/mech_report.md` 对七块机械对账均为 OK，本次抽查标题、`\label`、`\cite`、`\ref`/`\eqref`、脚注标记与显示式均未发现增删改。

2. **§8 是研究提议而非已证定理。** 重点核对 `propose / expect / should / would be interesting / suggest / open / not proven / possible` 等全部情态，未发现升格为断言：
   - ch24 第 19 行 `is \emph{suggested} ... but certainly there is no proof ... is just folklore` → “只是……所**暗示**的，但肯定**没有证明**……只是一种流传于圈内的说法”；
   - ch24 第 26 行 `we expect a generalization of the Witten conjecture to hold` → “我们**预期** Witten 猜想的推广……**成立**”；`If it is not the case, then there is room for something really new` → “如果并非如此，那么就为真正全新的东西留出了空间”；
   - ch24 第 28 行 `remains an open possibility` → “仍是一种**尚未排除的可能性**”；“为一般类 S 理论表述库仑分支积分是一个有趣的、可能重要的**开放问题**”对应 `open problem`；
   - ch24 第 31 行 `broad-brush and programmatic ... we will skate over many subtleties` → “粗线条的、纲领性的……略过许多精微之处和细节……其中一些在最终表述中可能相当重要”；
   - ch25 第 201–203 行 `A central idea we are proposing here ... we expect` → “我们在此**提出**的一个核心想法……我们**预期**”；第 212、216 行 `We expect / should be` → “我们预期／应当是”；
   - ch25 第 191–192 行 `has not been written down` → “**尚未写出**”；`we do expect extra data needs to be specified` → “我们确实**预期**，一般而言**需要**指定额外数据”；`Filling this gap ... presents an interesting challenge` → “填补……空白是一项有趣的**挑战**”；
   - ch26 第 97 行 `needs to be understood better / It is probably best` → “**需要得到更好的理解**／也许最好”；第 77 行 `It would be interesting ... This is perhaps one of the more accessible ... open problems` → “**将会是有意义的**……这**或许是**本节所提示的众多**开放问题**中较易着手的一个”；第 105 行 `strongly suggests ... natural to speculate` → “有力地表明……自然可以**推测**”；第 107 行 `should be retracted` → “**应当收回**”；第 128 行 `we expect` → “我们预期”；第 196 行 `It is possible ... may be deduced / probably the only practical approach` → “**或许**可以……推出／**或许**也是……**唯一**实用途径”；第 198 行 `Probably the first practical exercise` → “**或许**……第一项实际练习”。

3. **否定、条件、量词、范围。** 逐条核对全部 `not / no / never / without / only / all / every / any / must / may / might / could` 等所在句，未发现漏掉或反转。例如：
   - ch24 `without matter hypermultiplets` → “不含物质超多重态”；`do not carry new information` → “并不携带新信息”；`not accessible via the SW invariants` → “无法……触及”；`depend only on the classical four-manifold invariants` → “**只**依赖于……经典不变量”；`using only Seiberg–Witten invariants` → “**仅**用……不变量”；`always happens` → “总是发生在”；`even in these general class S cases` → “即使在这些一般的类 S 情形中”；
   - ch25 `will not suffice` → “并不足够”；`might not be able to define the associated bundle` → “可能无法定义……伴丛”；`but not an honest bundle` → “但无法定义一个真正的丛”；`will not lift to a principal G-bundle` → “不会提升为主 G-丛”；`If R transforms nontrivially ... will not exist` → “若……非平凡地变换，则……将不存在”；`for every irreducible component` → “对 R 的**每个**不可约分量”；`cocycle condition might fail. But it only fails by a phase` → “可能失效。但它**只**差一个相位”；`should vanish` → “应当消失”；`may fail` → “可能失效”；`This means ... is trivializable` → “这意味着……可平凡化”；`all of which are Lagrangian` → “它们**全都**是拉格朗日理论”；`We will not try to give a comprehensive treatment ... although it would be interesting to do so` → “我们**不会**试图对**所有**这类扭曲作全面处理，尽管这样做**将会是有意义的**”；`without having to pass to some cover of CB*` → “**无须**过渡到 CB* 的某个覆盖”；
   - ch26 `we do not need a spin structure on M6, but we do require ...` → “我们**不需要** M6 上的 spin 结构，但**确实需要**……”；`no such factor appears` → “**不出现**这样的因子”；`Rather there is a complex weighting factor` → “**相反**，其中有……”；`related to quantum modular forms rather than modular forms` → “与量子模形式**而非**模形式有关”；`will not lead to new four-manifold invariants` → “**不会**产生新的四维流形不变量”；`that claim should be retracted` → “这一论断**应当收回**”；`no … can be deduced / only practical approach` → “或许可以……推出／唯一实用途径”；
   - ch27 `not the same in general, but rather are related ...` → “在一般情形下**并不相同**，**而是**通过……相互关联”；`they are identical for non-Kähler manifolds as well as Kähler manifolds` → “**无论对非 Kähler 流形还是对 Kähler 流形**，它们都是相同的”；`B need not be zero` → “B **未必**为零”；`only for specific Spin^c structures` → “**仅**针对特定的 Spin^c 结构”；
   - ch28 `non-holomorphic modular form ... does transform as a modular form of weight 2` → “非全纯模形式……**确实**按权 2 的模形式变换”；`anti-periodic / anti-symmetric / non-trivial / unambiguous` → “反周期的／反对称的／非平凡的／确定的”；`one of the standard examples` → “……**之一**”；
   - ch29 `not necessarily closed` → “**未必**闭”；`there are only four terms on the rhs` → “右端**只有**四项”；`d≠∂+∂̄ acting on generic (r,s)-forms` → “d≠∂+∂̄ **在作用于**一般 (r,s)-形式**时**成立”；`only when acting Ω^0(X)` → “**仅在**作用于 Ω^0(X) 时成立”；`if ... separately` → “若模变换**分别**作用于 τ_uv 或 τ”；`To avoid ambiguities` → “为避免……歧义”；`we will assume` → “我们将假设”；`only the first ...` 等无遗漏。

4. **冻结术语全查。**
   - `class S`：ch24 第 1、21、26、28、31、35、40 行（第 28 行作“类 $S$ 理论”，其余作“类 S 理论／类 S”）、ch25 第 157、162、186、191、197、201 行、ch26 第 65、82、105、107、116、128、133 行、ch27 第 27 行一致，无“S 类”“S-理论”等写法。
   - `tensor multiplet`：ch25 第 201–202 行“M5 张量多重态”；ch26 第 3 行“张量多重态理论”、第 13、19、82 行“张量多重态”、第 133 行“张量多重态理论”；无“张量多重场”等异译。
   - `partition vector`：ch25 第 201–202 行、ch26 第 3 行均“配分向量”；`partition function` 译为“配分函数”，二者未混。
   - `mock`：本范围源文无 `mock modular/Jacobi` 出现，不适用。
   - `Eisenstein series`：ch27 第 22 行脚注“半 Eisenstein 函数”（源 `half-Eisenstein function`，不是 series，保留原词性）；ch28 第 7、8、193 行与 ch29 第 14、25–27 行均“Eisenstein 级数”；无“艾森斯坦”。
   - `Dedekind eta function`：ch28 第 37 行标题、第 38 行正文“Dedekind eta 函数”；后文简称“$\eta$ 函数”（第 110、295 行）对应源 `η-function`，可接受；`multiplier system` →“乘子系统”（第 43、110 行），`multiplier` →“乘子”（第 295 行），对应源词形变化，无冲突。
   - `Appell–Lerch sum`：ch28 第 4 行“Appell–Lerch 和与双模形式（bi-modular forms）”、第 259 行小节标题及第 261 行正文均“Appell–Lerch 和”，拼写、连字符、人名未改。
   - `bi-modular form`：ch26 第 128 行已作“双模形式”；ch28 第 4 行“双模形式（bi-modular forms）”给出英文括注，第 334–336 行“双模形式”；ch29 第 141 行“双模形式（bi-modular form）”、第 157、175、189、216 行“双模形式”；ch30 第 21 行 `C` 行“双模形式”。全部符合；ch26 的 `bi-automorphic objects` 译“双自守对象”、`automorphic forms/functions` 译“自守形式/函数”，未与“双模形式”混。
   - `quasi-modular form`：ch28 第 23 行“拟模形式”；`quantum modular form`：ch27 第 18 行“量子模形式”、第 20、22 行脚注“量子模形式”两处；均与 `mock` 无关。
   - `almost complex structure (ACS)`：ch27 第 8 行源为拼写全称 `almost complex structure`，译“殆复结构”，第 13 行源 `ACS` 保留“ACS”；ch29 第 236 行标题“殆复四维流形”、第 238 行“殆复结构（ACS）”、第 239、242、278 行“ACS 流形/ACS”（另有第 281 行源文注释中的“ACS”）；ch30 第 45 行 `\CJ` →“殆复结构”。无“近复/几乎复/近复结构”混入。
   - 其他核过的词：`Donaldson–Witten`、`Seiberg–Witten`、`Vafa–Witten`、`Calabi–Yau`、`Teichmüller`、`Hitchin`、`Higgs`、`Nijenhuis`、`Lee`、`Weierstrass`、`Jacobi`、`Siegel–Narain`、`Wu`、`Cheeger`、`Zwegers`、`Stienstra–Zagier`、`McMahon` 等均保留拉丁；`prepotential`→“预势”（ch30 第 31、33 行）；`Euler numbers`→“Euler 数”（ch27 第 18 行），`Euler characters`→“Euler 示性数”（ch27 第 13 行），`Euler characteristic`→“Euler 示性数”（ch30 第 25、27 行），三者按源词区分未混；`period point`→“周期点”（ch30 第 43 行）；`half-period`→“半周期”；`cusp`→“尖点”；`congruence subgroup`→“同余子群”；`fundamental domain/upper half-plane` 未在本范围出现；`prepotential` 相关 `\CF` 符号未改；`moduli space`→“模空间”，`moduli stack` 未出现。

5. **情态与学术语气。** 除逐条核对第 2 条所列 §8 情态外，`would be interesting / it would be good / should / expect / hope / might / could / probably / perhaps / possible` 等在 ch27–ch29 也逐句核对：ch27 “It would be good to have a rigorous mathematical proof” → “那将会是很好的”；“It would be interesting to have a solution” → “若能……将会是有意义的”；“It would be interesting to the understand...” → “从……视角来理解，将会是有意义的”；“We hope this deformation ... will be useful” → “我们希望……将会有助于”；ch29 “we can determine ... explicitly” → “我们可以显式确定”；“It is probably best to start by...” → “也许最好从……着手”。未发现情态升格或降格、未发现把猜想写成已证。

6. **公式内 `\text{}` 与显示式一致性。** 本范围（ch24–ch30）经检索，原文与译文均**没有** `\text{...}` 数学宏；因此不存在公式内自然语言被改坏的问题。逐块抽查显示式与上下文的关系均未改：ch25 的 `{\rm Spin}^c(4)\to(U(1)\times SU(2)_R)/\mathbb Z_2` 同态公式 (eq:keyhom) 与 `R ≅ ⊕ D...` 分解式、ch26 的 `Z^{TM}_\mu` 与 `Ω(x)`、ch28 的 `E_k`、`\eta`、`\vartheta_j`、`\widehat M`、`M(\tau,u+z,v+z)` 等式、ch29 的 `Z^2`/`\Delta_{\rm phys}`/`da/du`/`d\tilde x/\tilde y`、附录 C 的 Nijenhuis 恒等式均与叙述相应；`\mbox{Eilenberg-Maclane}` 为 ch26 脚注中唯一 `\mbox`，为 Lead 排版包裹，内部人名与源一致。`mech_report.md` 的 `label/ref/cite/环境/控制序列/数学片段一致` 对七块全部 OK，与本次人工抽查一致。未发现译文与显示式矛盾。

7. **附录 D 长符号表（ch30）。** 对读 `longtable`：源/译均为 **50 个符号条目**；其中 `\ell` 条在 `&` 处分行，故含 `&` 的行共 51 行（与机械对账 51/51 相符），逐行核对：
   - 第一列数学符号（含 `$a,a_D$`、`\bfb`、`\CB`、`c_{\rm ir}`、`c_{\uv}`、`\widetilde\CF`、`f_\mu(\ldots)`、`\Phi_\bfmu^J`、`\BH`、`J`、`\CJ`、`K_0`、`\bfk_\pm`、`\bfk_m`、`\kappa`、`\ell`、`L`、`\lambda`、`\Lambda`、`\Lambda_0`、`M`、`\bfmu`、`N_\CJ`、`\nu`、`p`、`\Psi_\bfmu^J`、`q_{\uv}`、`R^X_\bfmu`、`s`、`S`、`\sigma`、`SW(c_{\rm ir})`、`\tau`、`\tau_{\uv}`、`\hat\Theta^{J,J'}`、`u`、`u_1,u_2,u_3`、`v,v(\tau,\tau_{\uv})`、`W^\pm`、`X`、`\xi`、`Z^J_{SW,j,\mu}` 等）与源逐字同序；`\bfmu` 等作者宏未改。
   - 第二列英文说明**全部**译成中文，无一行保留整句英文；语义逐条核对（包括 `c_{\rm ir}` 的“其中一个在 u_j 附近成立的低能有效理论中的特征类”、`\tilde\CF` 的“计及 U(1) 与质量之耦合的修正预势”、`\bfmu` 的“整提升”、`W^\pm` 的“秩二手征旋量丛”、`X` 的“紧致、定向、连通、单连通、b_2^+ 为奇数且为正”、`v` 的“低能动力学 U(1) 场强与背景 Spin^c 联络场强的耦合”等）均完整、无增删限定；表格列宽变化未改变 `&`、`\\`、行序或符号（机械对账 51/51，人工逐条核对 50/50）。
   - `\bfmu` 行源文 `(i.e.` 括号未闭合已照录，属源文疑点 D-18，不要求译手改公式。

8. **致谢与资助信息（ch27 第 39–45 行）。** 对源第 39–45 行逐项核对：
   - 人名 17 位：Johannes Aspman、Emanuel Diaconescu、Simon Donaldson、Elias Furrer、Dan Freed、Davide Gaiotto、Martijn Kool、Georgios Korpas、Peter Kronheimer、Marcos Mariño、Hiraku Nakajima、Nikita Nekrasov、Samson Shatashvili、Yuji Tachikawa、Richard Thomas、Edward Witten、Xinyu Zhang；译文全部保留拉丁拼写、顺序一致，无漏、无增、无错拼（`Mari\~no` 的波浪号重音保留）。
   - JM：爱尔兰研究委员会（Irish Research Council）Laureate Award **15175**，“Modularity in Quantum Field Theory and Gravity” → “量子场论与引力中的模性”，编号与引号内英文均未错；
   - GM：US Department of Energy，grant **DE-SC0010008**；
   - 部分资助：National Science Foundation，Grant No. **NSF PHY-1748958**，through the KITP program “Modularity in Quantum Systems” → “量子系统中的模性”；三个号码逐字符一致（15175、DE-SC0010008、NSF PHY-1748958）。“部分得到……资助”对应 `supported in part`，未改成全部资助。

9. **译手 handoff 声明核对。** 七块 handoff 的“已完成/全量中译/无漏译”声明与文本实际一致；新术语申报与译文实际用词一致；handoff 登记的源文疑点（见下表 D-01–D-13、D-15、D-16、D-18；其中 D-02 属可解释的省略、D-11 属用语而非笔误，已在表中注明）经逐条定位均属实或可解释，未发现译手擅自改公式：ch29 的 `Z^2` 外层括号、`N(u,v)` 下标、ch30 `\bfmu` 行 `(i.e.` 的括号、ch28 `\vartheta^{-1}` 指称、ch25 括号错配等均原样保留在译文中，处理正确。

## 四、源文疑点表

> 说明：本表只记录“作者源确实可疑或译手已登记需裁定”的位置，**不要求改公式或数学**。D-01–D-13、D-15、D-16、D-18 来自各块 handoff（已全部复核），D-14、D-17、D-19 为本次新增。若疑点只涉及拼写/语法，译文已按可成立的语义顺译且不必回改；涉及公式/数学写法（D-04、D-05、D-13、D-14、D-15、D-16、D-18）译文照录，Lead 只决定是否列入勘误。

| 编号 | 块 / 源局部行（全文行） | 原文表述 | 核实意见与处理建议 |
|---|---|---|---|
| D-01 | ch24 / 16（6821） | `both the the cohomology ring` | `the the` 重出，确为笔误；译文第 8 行只译一次“上同调环”，正确，不需改。 |
| D-02 | ch24 / 54（6859） | `the correlators of twisted $\CN=2^*$ are all constructed ...` | `N=2*` 后省 `theory`。同篇其他处作者常以 `twisted $\CN=2^*$` 代指该理论，此处可视为承前省略，非实质笔误；译文第 19 行“扭曲的 $\CN=2^*$ 的关联函数”照省略，语义可恢复；如需顺句可作“扭曲的 $\CN=2^*$ 理论的关联函数”，非必须。 |
| D-03 | ch25 / 99（7043） | `this cocyle is trivializable` | `cocyle` 为 `cocycle` 拼写脱字；译文第 98 行“这个余循环……可平凡化”正确，不需改。 |
| D-04 | ch25 / 128（7072） | `(u_1, u_2) \rightarrow [ \left( \sqrt{\det u_1}, \frac{u_2}{\sqrt{\det u_2}} ) \right) ] ~ .` | 括号确不配对：`\left(` 后有一个多余 `)`，再出现 `\right)`，外层方括号包内层圆括号写成 `[ ( ... ) ) ]`。译文第 127 行照录，正确；不要求译手改公式，建议源文勘误核为 `[ (\sqrt{\det u_1}, u_2/\sqrt{\det u_2}) ]`。 |
| D-05 | ch25 / 21–24（6965–6968） | `All together, $\CR$ is a representation of \be \rho: G \times G^f \times SU(2)_R \ee` | 公式只写 `\rho: G\times G^f\times SU(2)_R`，未写箭头终点/`→ GL(\CR)`，形式不完整；但上下文“representation”可明所指，按原文照录（译文第 23–25 行同）即可，属源文简写；若 Lead 要勘误可补 `→ GL(\CR)`，不要求译手擅补。 |
| D-06 | ch25 / 149（7093） | `We twisting of $\rho_a^f $ could cancel that of $\rho_\alpha$` | `We twisting` 应为 `The twisting`（或 `The twisting of ...`）；译文第 149 行“$\rho_a^f$ 的扭曲可以抵消 $\rho_\alpha$ 的扭曲”已按义处理，不需改。 |
| D-07 | ch26 / 49（7220） | `evaluates ... on an 8-manfiold $W_8$` | `manfiold` 为 `manifold` 拼写脱字；译文第 25 行“八维流形 $W_8$”正确，不需改。 |
| D-08 | ch26 / 85（7256） | `If $x \in \Lambda$ is of the from ...` | `from` 应为 `form`；译文第 47 行“具有形式”正确，不需改。 |
| D-09 | ch27 / 10（7499） | `This raises the questions, whether there is a geometric meaning ...` | `questions, whether` 逗号误置，通常作 `question whether`；译文第 11 行“这提出了如下问题：……是否具有几何意义？”已按义处理，不需改。 |
| D-10 | ch27 / 24（7513） | `It would be interesting to the understand the refinement parameter $y$` | `to the understand` 多 `the`；译文第 24 行“对于精化参数 $y$，……来理解，将会是有意义的”正确，不需改。 |
| D-11 | ch27 / 14（7503） | `related by a compact deformation` | 非拼写错误，但用语略；结合同文 ch08 源第 113–114 行（译文第 111 行）`differ by a compact operator on the space of fields`，应指“紧算子给出的形变”，不是“紧致性形变”。译文第 14 行“紧变形”直译；建议见 A-02。可列入源文用语注记，不改公式。 |
| D-12 | ch28 / 197（7733） | `We list moreover the expression for the expression for $\vartheta^{-1}$` | `the expression for` 重出；译文第 187 行只译一次“$\vartheta^{-1}$ 的表达式”，正确，不需改。 |
| D-13 | ch28 / 198、201（7734、7737） | 引句作 `$\vartheta^{-1}$`，而式 (InvThetaId) 左端是 `\frac{i\eta(\tau)^3}{\vartheta_1(\tau,z)}` | 引句未指明是哪个 theta 的倒数，按式应为 `\vartheta_1^{-1}` 型恒等式；译文第 187、190 行照录 `\vartheta^{-1}` 与式中的 `\vartheta_1`，未擅改，正确；建议源文勘误把引句写作 `\vartheta_1^{-1}` 或 `1/\vartheta_1`，不要求改公式。 |
| D-14 | ch28 / 80（7616） | `$\vartheta_1$ is odd as function of $v$`，而 θ 函数定义式 (Jacobitheta) 的第二变量为 `$z$`（下一句又用 `\partial_v\vartheta_1(\tau,v)|_{v=0}`） | **本次新增（轻微）。** 同一段中椭圆变量在定义式作 `z`、在奇偶性与导数叙述作 `v`，属记号混用；不影响可读性，译文第 77 行照译 `v`，可接受；建议源文统一或加“以 v 记第二变量”一语，不要求译手改公式。 |
| D-15 | ch29 / 134（8053） | `\lim ... Z^2=-\frac{\pi^2}{m^2} (16\pi i (\tau-\tau_{\rm uv})+O((\tau-\tau_{\rm uv})^3).` | 外层左括号 `(`（`m^2` 后）没有配对右括号；内层 `O(...)` 括号自配。译文第 134 行照录，正确；不要求改公式，建议源文勘误补 `)`。 |
| D-16 | ch29 / 263（8182）（译文第 253 行） | `\pi_{0,1}[\pi_{1,0}u,\pi_{1,0}v]=-\frac{1}{4}\pi_{0,1}N(u,v).` | 此处 `N(u,v)` 未带 `\CJ` 下标；同段第 255、259 行及第 282 行均作 `N_\CJ`，应指同一个 Nijenhuis 张量。译文第 253 行照录 `N(u,v)`，正确；不要求改公式，建议源文勘误补下标。 |
| D-17 | ch29 / 288（8207） | `For an ACS manifold, $d=\partial +\bar \partial$ only when acting $\Omega^0(X)$.` | **本次新增（轻微）。** `acting` 后脱介词 `on`（或 `on forms in`）；译文第 278 行“仅在作用于 $\Omega^0(X)$ 时成立”已补足，不需改；可归入源文笔误表。 |
| D-18 | ch30 / 76（8289）（译文第 76 行） | `(i.e. $2\bfmu$ is an integral lift of $w_2(P)$ for a principal $SO(3)$ bundle $P\to X$.` | `(i.e.` 后无配对 `)`，该行结尾直接 `\\`；译文第 76 行照录且同样未闭合，正确；不要求改公式；建议源文勘误在 `X` 后补 `)`。 |
| D-19 | ch29 / 228（8147） | `The equations demonstrate that $a$ has ... It furthermore confirms that ...` | **本次新增（轻微）。** 前句主语 `The equations` 为复数，后句代词用单数 `It`；译文第 227–228 行“这些方程表明……这还进一步确认”用“这”中性化，已按义处理，不需改；可列源文小笔误。 |

**源文疑点小结：** 19 条中 16 条为 handoff 已登记（经复核均属实或属可解省略/用语；见 D-02、D-11 的说明），D-14、D-17、D-19 为本次新增的轻微记号/语法点。所有涉及公式或数学写法者（D-04、D-05、D-13、D-14、D-15、D-16、D-18）译文均原样保留、未擅改，符合“只审不译、作者笔误不擅改”的纪律。D-11 是唯一与问题清单 A-02 直接相关的源文用语，建议 Lead 决定是否在译文中以“紧算子”明示，或在术语表登记 `compact deformation` 的处理口径。

## 五、给 Lead 的最小回改清单

1. **（G-01，建议回改）** `源码/chunks/ch24.tex` 第 40 行“横向**五膜**”→“横向 **M5-膜**”；第 50 行“单个 **M-理论五膜**的退耦极限”→“单个 **M5-膜**的退耦极限”（或“M-理论中的单个 M5-膜的……”）；`源码/chunks/ch26.tex` 第 99 行“定义 **5-膜**配分函数时”→“定义 **M5-膜**配分函数时”。术语表补记 `fivebrane/five-brane/5-brane → M5-膜`，归并进现有 `M5-brane` 条。
2. **（A-01，可选）** `源码/chunks/ch25.tex` 第 52–53 行首句：在“$Spin(4)$”前补限定并调整定语顺序，改为“拓扑扭曲在局部将 $SU(2)_R$ 与**局部标架群的 spin 提升** $Spin(4) \cong SU(2)_+ \times SU(2)_-$ 的一个因子 $SU(2)_+$ 等同起来。”其余不动。
3. **（A-02，可选但建议）** `源码/chunks/ch27.tex` 第 14 行：“而是通过**紧变形**相互关联”→“而是通过**一个由紧算子给出的形变**相互关联”。若采纳，建议在术语表登记 `compact deformation → 由紧算子给出的形变（紧形变）`，并参考 ch08 源第 113–114 行/译文第 111 行的既有译法保持一致。
4. **源文疑点** 不改译文公式；D-04（ch25 括号错配）、D-05（ch25 表示式只写定义域）、D-13（ch28 `\vartheta^{-1}` 与 `\vartheta_1`）、D-14（ch28 `v`/`z` 记号混用）、D-15（ch29 `Z^2` 外层括号未闭合）、D-16（ch29 `N(u,v)` 缺 `\CJ` 下标）、D-18（ch30 `(i.e.` 未闭合）建议收进资料卡/源文勘误表；其余拼写、语法、重复词（D-01、D-03、D-06、D-07、D-08、D-09、D-10、D-12、D-17、D-19）译文已按可成立的语义处理，无需回改。D-02、D-11 只作注记，不必改正文。

---

*报告完。审校：qa223d，2026-12-21。*

## 六、Lead 回改与裁决（2026-12-21）

- **G-01 已修**：ch24 第 40 行「横向五膜」→「横向 M5-膜」；第 50 行「单个 M-理论五膜的退耦极限」→「M-理论中的单个 M5-膜的退耦极限」（保留 M-理论限定并统一 M5-膜）；ch26 第 99 行「5-膜配分函数」→「M5-膜配分函数」。glossary 的 `M5-brane / M2-brane` 行补记 `fivebrane / five-brane / 5-brane` 在本稿的 M5-膜口径（原文未特指时 fivebrane 亦可用五膜，但本文所指均 M5-膜，已实例统一）。
- **A-01 已修**：ch25 第 52 行改为「拓扑扭曲在局部将 $SU(2)_R$ 与局部标架群的 spin 提升 $Spin(4) \cong SU(2)_+ \times SU(2)_-$ 的一个因子 $SU(2)_+$ 等同起来。」补回 local frame group 限定并理清修饰；数学 token 未动，行号未增删。
- **A-02 已修并采纳更强表述**：ch27 第 14 行（及第 16 行同文的 `%` 草稿注释）「通过紧致形变相互关联」→「通过一个由紧算子给出的形变相互关联」，与 ch08 的「相差场空间上的一个紧算子」相合。glossary `compact deformation` 改作「由紧算子给出的形变」，不取「紧变形／紧致形变」，并记 QA223d A-02。
- **源文疑点** D-01–D-19 均只登记，不改公式/编号/引用；D-04、D-05、D-13、D-14、D-15、D-16、D-18 等由 cards223d 收进资料卡 04，供作者复核。
