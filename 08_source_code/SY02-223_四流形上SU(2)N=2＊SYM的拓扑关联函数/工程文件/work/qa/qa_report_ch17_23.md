# SY02-223 ch17–ch23 独立审校报告

- 审校：qa223c（独立审校，只审不译）
- 范围：源行 4724–6805，§6（特殊周期点处求值）至 §7.6（与 Göttsche–Kool–Nakajima–Williams 对照），即 ch17–ch23。
- 对读输入：`源码/chunks/ch17.tex`–`ch23.tex`（中译）与 `工程文件/work/excerpts/ch17.tex`–`ch23.tex`（作者源）逐段对读；裁决依据为 `术语冻结.md`、`glossary.tsv`；译手声明 `handoff/ch17.md`–`ch23.md` 仅作线索；机械对账见 `qa/mech_report.md`。
- 写入限制：本次只新增本报告，未改动任何 `源码/chunks/*.tex`、共享术语表、handoff 或其他译文文件。
- 行号约定：译文行号指 `源码/chunks/chNN.tex` 的物理行；源行同时给全局源行（`fulltext`/原 TeX 行号，已验证与 `chunks.json` 的 `tex_from` 对齐）与 `excerpts/chNN.tex` 行号，格式为“全局（excerpt）”。

## 一、总评

**计数：S=0；G=0；A=5。**

逐段对读 ch17–ch23（7 块，正文汉字共 7734 字，机械对账全部 OK）后，未发现需要阻断交付的 S 级问题，也未发现 G 级的整句/整段漏译、增译、否定或量词反转、情态改变、术语硬违背或公式内自然语言损坏。译文整体忠实、完整，长公式前后的限定条件、比较级与“仅/所有/除……之外/不存在”等逻辑词均照源保留。A 级问题只有 5 条，均为可直接定位、可直接替换的措辞或一致性建议。

术语一致性：与冻结表直接相关的用词全部命中，包括“殆复结构”（本范围 8 处，无“近复/几乎复”）、“mock 模形式／mock Jacobi 形式”（无“假模形式”）、“穿墙／穿墙公式”、“Hirzebruch 曲面”、“Vafa–Witten 理论／配分函数”、“S-对偶”、“接触项”、“点／曲面可观测量”、“u-平面”、“单值变换”等。特别核对了两处易误判的原文区分：ch18/ch19 的 weighted Euler characteristics 均译“加权 Euler 示性数”，ch19 的 Euler numbers for intersection cohomology 译“Euler 数”（不是“示性数”），footnote 的 signed Euler characteristics 译“带符号的 Euler 示性数”，均正确；本范围没有“Euler 类”或“Vafa–Witten 扭曲”的实例，不适用。未冻结词的跨块不统一只有 anti-derivative（ch17“原函数”／ch19“反导数”，A-01）与 unrefined（ch21“未精化”／ch23“非精化”，A-02）两项。另有人名连字符的 ASCII hyphen／en dash 混用（如译文 ch20 的 Seiberg-Witten、ch18 的 Appell-Lerch 随源保留 ASCII 连字符，其余块归一为 en dash）；此属排版，源文亦然，不计为问题、不列入 A。

## 二、逐条问题

以下 A-01–A-05 均为建议级（A），不阻断交付；本范围未发现 S、G 级问题。

### A-01｜A（建议）｜anti-derivative 跨块不统一：“原函数”／“反导数”

- 位置：ch17 译文行 11、102、223；源行 4734、4825、4946（excerpt 行 11、102、223）。
- 原文摘录：行 11 “determine an anti-derivative for $\Psi_\bfmu^J$”；行 102 “a well-defined anti-derivative on the $u$-plane”；行 223 “a suitable anti-derivative can be found”。
- 译文现状：行 11 “确定 $\Psi_\bfmu^J$ 的一个原函数”；行 102 “给出 $u$-平面上的一个定义良好的原函数”；行 223 “可以找到合适的原函数”。
- 问题说明：同一术语在紧邻的 ch19 中 6 处均作“反导数”（译文行 53、116、119、145、146、152），ch17 却 3 处作“原函数”；术语表未冻结 anti-derivative，两词各自都通，但属跨块术语不统一。全稿统计：原函数 ch10(1)+ch17(3)=4，反导数 ch12(2)+ch19(6)+ch27(1)=9，宜从多数。
- 建议改法：将 ch17 三处统一为“反导数”，即行 11 “一个原函数”→“一个反导数”；行 102 “原函数”→“反导数”；行 223 “合适的原函数”→“合适的反导数”。ch10 范围外的一处“原函数”请 Lead 一并裁定。

### A-02｜A（建议）｜unrefined 跨块不统一：“未精化”／“非精化”

- 位置：ch21 译文行 344；源行 6281（excerpt 行 341）。
- 原文摘录：“the unrefined ($y=1$) specialization of \cite[Conjecture 1.3]{Gottsche:2019vbi} …”。
- 译文现状：“简单型代数曲面的未精化 ($y=1$) 特化精确一致。”
- 问题说明：同一词在 ch23 三处（译文行 9、38、115）均作“非精化”，ch04 也作“非精化预势”，只有 ch21 这一处作“未精化”；未冻结，但跨块不一致。多数写法为“非精化”，且只此一处需改。
- 建议改法：ch21 译文行 344 “未精化”→“非精化”（“简单型代数曲面的非精化 ($y=1$) 特化精确一致”）。若 Lead 更偏好“未精化”，则需同时统一 ch23 三处与 ch04 一处，改动更多，不推荐。

### A-03｜A（建议）｜ch20 一处“$u-$平面积分”把连字符排成了数学减号

- 位置：ch20 译文行 49；源行 5874（excerpt 行 70）。
- 原文摘录：“the wall-crossing of the $u-$plane integral”。
- 译文现状：“SW 不变量的穿墙抵消 $u-$平面积分的穿墙，使得完整配分函数的穿墙仅来自 $u=\infty$。”
- 问题说明：源文自身把连字符写进了数学模式（`$u-$plane`），译文照录为 `$u-$平面积分`，渲染成“u−平面积分”（减号），与冻结词“u-平面”及本块其余 4 处（译文行 4、17、22、77 的 `$u$-平面`）不一致。属于冻结词的排版瑕疵，读者仍可辨认，不影响数学内容。
- 建议改法：`$u-$平面积分`→`$u$-平面积分`（仅此一处）。

### A-04｜A（建议）｜“二次类”易被误读为 quadratic/secondary class

- 位置：ch20 译文行 26；源行 5844（excerpt 行 40）。
- 原文摘录：“…which translates into ghost number to be a degree two class.”
- 译文现状：“……并具有正确的 R-荷，换算成鬼数后是一个二次类。”
- 问题说明：“二次类”在中文数学语境中容易被理解为 quadratic class 或 secondary class，而原意是“次数（degree）为 2 的上同调类／2 次类”。此处是说明 $a_j$ 之所以取为第一 Chern 类的理由，用词歧义会削弱论证。结论不受影响，故列 A 而非 G。
- 建议改法：该小句直接替换为“并具有正确的 R-荷，换算成鬼数后是一个 2 次类（次数为 2 的上同调类）。”或“换算成鬼数后，其次数为 2”。

### A-05｜A（建议）｜ch18 “由 $\tau_1$、$du/da$……的行为”误置修饰关系

- 位置：ch18 译文行 183–184；源行 5319–5322（excerpt 行 207–210）。
- 原文摘录：“From the $\tau_1$ behavior of $du/da$, $\Delta_{\rm phys}$ and $C$ near $u_1$, it follows that $\Phi_\bfmu^J$ receives a contribution from $u_1$ for $\sigma\leq -15$ for $k_{m,1}=1/2$ or $\le -7$ for $k_{m,1}=3/2$.”
- 译文现状：“由 $\tau_1$、$du/da$、$\Delta_{\rm phys}$ 和 $C$ 在 $u_1$ 附近的行为可知，$\Phi_\bfmu^J$ 收到来自 $u_1$ 的贡献的条件为 $\sigma\leq -15$（对应 $k_{m,1}=1/2$），或 $\leq -7$（对应 $k_{m,1}=3/2$）。”
- 问题说明：原文是“$du/da$、$\Delta_{\rm phys}$、$C$ 作为 $\tau_1$ 的函数在 $u_1$ 附近的行为”，译文把 $\tau_1$ 并列成了第四个被考察对象，句法上成了“$\tau_1$ 在 $u_1$ 附近的行为”，属修饰关系误置；后面的两个阈值与 $k_{m,1}$ 的对应关系正确，数学结论未变，故列 A。
- 建议改法：将“由 $\tau_1$、$du/da$、$\Delta_{\rm phys}$ 和 $C$ 在 $u_1$ 附近的行为可知”替换为“由 $du/da$、$\Delta_{\rm phys}$ 和 $C$ 作为 $\tau_1$ 的函数在 $u_1$ 附近的行为可知”；后半句保持不动。

## 三、已核实无问题的重点

1. **否定、限定与量词（逐句对照，未发现反转或脱落）**
   - ch17 译文行 157–160：源 “many … can not be assumed by the coupling $v$ … not all poles are contained in the ‘excluded’ set” → “许多……不能由耦合 $v$ 取到……并非所有极点都包含在‘排除’集中”，双重限定完整。
   - ch18 译文行 140：“these cusps only contribute if $\sigma\leq -7$” → “仅在 $\sigma\leq -7$ 时才有贡献”；行 184 的两个阈值（$-15$ 对应 $k_{m,1}=1/2$，$-7$ 对应 $3/2$）未互换。
   - ch19 译文行 303：“are thus not ‘physical’ singularities” → “并非‘物理的’奇点”；行 214 的 Euler 数按原词保留，未误改成示性数。
   - ch20 译文行 96：“only non-vanishing … never of simple type” → “仅当……才非零……从来不是简单型的”。
   - ch22 译文行 361–363：“either vanish or diverge, except for those with $\bfx^2=0$ … there is no smooth $N_f=0$ limit” → “除 $\bfx^2=0$ 的项之外，其余各项要么消失，要么发散……不存在光滑的 $N_f=0$ 极限”，例外项与否定范围均正确。
   - 近似/范围词：ch18 行 28 “up to a factor of $\Lambda^{3\ell}$”、ch22 行 303 “up to a phase”、ch23 行 100 “up to the constant term” 分别译作“除去一个因子……不计”“相差一个相位”“除常数项外”，语义无损。

2. **术语冻结（本范围实际出现的相关词）**

   | 源词 | 译文 | 核查结论 |
   |---|---|---|
   | almost complex structure | 殆复结构 | ch17 行 238、241、298、301；ch19 行 3、115、192；ch20 行 96（共 8 处）一致；无“近复／几乎复”，无应保留而未保留的 ACS 缩写实例 |
   | mock modular form / mock Jacobi form | mock 模形式／mock Jacobi 形式 | ch17 行 11、64；ch19 行 250、308；无“假模形式”“拟模形式”误用 |
   | Euler numbers / Euler characteristics | Euler 数／Euler 示性数 | ch19 行 214 “Euler 数”（intersection cohomology）；ch18 行 36、ch19 行 203“加权 Euler 示性数”；ch19 行 313“带符号的 Euler 示性数”，按原文严格区分；本范围无“Euler 类”实例 |
   | wall-crossing / wall-crossing formula | 穿墙／穿墙公式 | ch20 行 17、25、49、77；ch21 行 3、25、168、250 一致；无“墙穿越／跨壁／壁交叉” |
   | Vafa–Witten theory / partition function | Vafa–Witten 理论／配分函数 | ch17 行 296；ch19 行 200、202、203、266 等（另有多处 VW 简称）；ch21 行 147、229；无音译；本范围无 Vafa–Witten 扭曲实例 |
   | Donaldson–Witten twist | Donaldson–Witten 扭曲 | ch21 行 349，用“扭曲”而非“扭转” |
   | Hirzebruch surface | Hirzebruch 曲面 | ch19 行 233、307、308 一致 |
   | contact term | 接触项 | ch22 行 66、90；ch23 行 83–84、92；表格标题同，未作“接触相互作用” |
   | point / surface observable | 点／曲面可观测量 | ch18 行 1、25；ch22 行 2、51、96；ch23 行 47、49、62、73、74；两处表格题注同 |
   | u-plane, Coulomb branch integral, S-duality, Seiberg–Witten, SW simple type, spin, canonical divisor, mock, Gauss sum | u-平面、库仑分支积分、S-对偶、Seiberg–Witten、SW 简单型、spin、典范除子、mock、Gauss 和 | 一致；仅 u-平面一处排版见 A-03 |

3. **表格（逐格核对）**
   - ch18 四表（TablePointObs0、TablePointObs1、TablePointObs02、TablePointObs12）：题注 “Hol. part of”“with $t=m/\Lambda$”“$t\,q_\uv^{1/4}\to i$”“match with … Table …” 等全部译出，首列 $n=0,\dots,4$ 与各系数、符号、上下标逐项照源；第 4 表源表头本无“Hol. part”，译文同样无，未擅自补入。
   - ch22 Tab:pObsCoupl、Tab:SObsCoupl：$j=1,2,3$ 的 $u$、$u_{\rm D}$、$\tilde u$ 三列及 $S^2$、$B(S,c_{\rm ir})$、$B(S,c_{\rm uv})$ 对数值均完整；题注“首项点可观测量”“与 $S$ 耦合的首项”已译。
   - ch23 TableDict：Geometry、Mass/Scale、Modular parameter、Refinement、UV/IR ${\rm Spin}^c$ structure、Integral lift of 't Hooft flux、0-/2-observable 各行均译；“SW basic class”→SW 基本类、“first Chern class”→第一 Chern 类、“Canonical class”→典范类，未与典范除子混淆。

4. **公式、编号与显示式**
   - 机械对账显示 7 块的 label、ref/eqref、cite、环境、行内与行间数学片段均一致；本次另逐块目检未发现公式内自然语言（本范围无 `\text{}` 散文）被改动。
   - 正文与显示式之间可见的参数/符号张力均来自源文（见第四节 D-02、D-08、D-14），译文照录；译文没有新造矛盾，也未擅自改动任何公式、宏或编号。
   - handoff 中 ch18 的四个表格、ch22 的两表、ch23 的字典表自查声明与本次核对结果相符；无整段遗漏或整句英文残留。

## 四、源文疑点表（只核实可疑性，均不要求改译文公式）

> 说明：D-01 至 D-16 中，D-03、D-09、D-10 为审校补记，其余为译手 handoff 已登记、本次逐条复核。除 D-07、D-15 译文在中文行文中自然消化了英文拼写笔误外，其余译文均照录源文；建议只交 Lead/作者核对原版，不在译文中擅改公式。

| 编号 | 块 | 源行（全局；excerpt） | 原文/位置 | 核实意见 | 译文现状与处理 |
|---|---|---|---|---|---|
| D-01 | ch17 | 5058–5059；335–336 | “$r_3(m)$ is the number of representations of $n$ as the sum of three squares.” | 可疑：定义 $r_3(m)$ 却陈述 $n$ 的表示数，变量不一致；疑应作 $m$。 | 译文行 335–336 照录 $n$，正确保留疑点。 |
| D-02 | ch17 | 5061–5065；338–342 | “coefficients of $f_{2\mu}$ differ from those of $G_\mu$ … More precisely, we have for $k_m=3/2$” 紧接 $g^{(1)}_\mu(\tau;1/2)=\frac13 g_\mu(\tau)-\frac16\Theta_\mu(\tau)^3$。 | 可疑：$g^{(1)}$ 左端记为 $(\tau;1/2)$ 而条件写 $k_m=3/2$，参数直接冲突，左端疑应为 $(\tau;3/2)$；$f_{2\mu}$ 是否也应改记（如 $g^{(1)}_\mu$）仅凭上下文不能确定，需作者核对。 | 译文行 338–342 照录，未改。 |
| D-03 | ch18 | 5290；178 | “$G_\mu(\tau_1,\tilde v_1-\tau/2;k_m)$” | 审校补记，可疑：同一式的其余变量均带下标 $1$，此处 $\tau$ 疑应为 $\tau_1$。 | 译文行 155 照录 `\tau/2`。 |
| D-04 | ch18 | 5406；294 | “$\Theta_{L_-,\bfmu_-}(\tau_2/4,(v_2/2-\tau_1/4)\bfk_{m,-}-\bfmu_-/2)$” | 可疑：$u_2$ 贡献中第二参数出现 $\tau_1/4$，疑为 $\tau_2/4$。 | 译文行 265 照录 $\tau_1/4$。 |
| D-05 | ch19 | 5430–5431；13–14 | “$L=\mathbb{I}^{1,1}\oplus nL_{E_8}$ … and $L$ is minus the $E_8$ root lattice.” | 可疑：全格 $L$ 含双曲部分，不可能是负 $E_8$ 根格；疑应指 $L_{E_8}$。 | 译文行 10 照录“而 $L$ 是负的 $E_8$ 根格”。 |
| D-06 | ch19 | 5447；30 | “$\rho_+=\sqrt2 B(\bfrho,J),\qquad \rho_+=\sqrt2 B(\bfrho,C)$” | 可疑：同一行两次定义 $\rho_+$，第二式用负定方向 $C$，疑应为 $\rho_-$。 | 译文行 25 照录 $\rho_+$。 |
| D-07 | ch19 | 5593；176 | “will substract these by subtracting the $SL(2,\mathbb Z)$ modular form …” | 可疑：`substract` 系 `subtract` 拼写笔误，句法可通。 | 译文行 152 已自然译作“通过减去……来消去这些极点”，无须改。 |
| D-08 | ch19 | 5632–5635；215–218 | 连续两式左端均为 $g_{\mathbb I,(1/2,\pm1/2)}(\tau)$；末式 $=2\sum_{n\ {\rm odd}}q^{n^2/2+n}/(1-q^n)^2$。 | 可疑：上下文（excerpt 192 起）已单独讨论 $(\mu_+,\mu_-)=(1,0)$，末式左端疑应为 $g_{\mathbb I,(1,0)}(\tau)$。 | 译文行 185–188 照录重复下标。 |
| D-09 | ch19 | 5735；318 | “$\widehat h^{SU(2)}_{1/2}=\tfrac12 h_{1/2}$” | 审校补记，可疑：同式前项、项首及下文均用 $\widehat h$，此处 $h_{1/2}$ 疑漏 widehat。 | 译文行 273 照录。 |
| D-10 | ch20 | 5895–5898；91–94 | “Substituting $\chi=4-\sigma$ in (\ref{DSW}) gives” 紧接 `\label{DSW}` 的同一式。 | 审校补记，可疑：\ref{DSW} 在此处自指后文，按上下文几乎应为前式 (\ref{DSW0})。 | 译文行 65 照录 `(\ref{DSW})`。 |
| D-11 | ch20 | 5928；124 | “While manifolds with $b_2^+=1$ exihibit wall-crossing …” | 可疑：`exihibit` 系 `exhibit` 拼写笔误。 | 译文行 96 已译“表现出”，无须改。 |
| D-12 | ch21 | 6050；110 | “Since now $c_1\in -4\bfmu+c_\uv\mod 4L=…$” | 可疑：本段正把 $c_{\rm ir}$ 换为 $-c_{\rm ir}$，此处 $c_1$ 疑应为 $c_{\rm ir}$。 | 译文行 110 照录 $c_1$。 |
| D-13 | ch21 | 6187；247 | “Contribution from $u_3$” 下首句 “For the contribution from $u_2$, we proceed similarly by determining the couplings $\CA_3,\dots$” | 可疑：标题为 $u_3$，且同句已列 $\CA_3,\dots,\CF_{\bfmu,3}$，首句 $u_2$ 显然应为 $u_3$。 | 译文行 247 照录“来自 $u_2$ 的贡献”。 |
| D-14 | ch21 | 6208、6210；268、270 | $\CA_3=2\,\kappa_2^{-1/4}\cdots$、$\CB_3=2^{3/2}\,\kappa_2^{-1/4}\cdots$ | 可疑：$u_3$ 段领头的 $\CA_3,\CB_3$ 两处出现 $\kappa_2^{-1/4}$，与前文“将 2 换成 3”及 ZSW3 中 $\kappa_3$ 不一致，疑应为 $\kappa_3^{-1/4}$。 | 译文行 268、270 照录 $\kappa_2$。 |
| D-15 | ch22 | 6626；316 | “wit $2\bfx_0=c_{\rm ir}-K_0$.” | 可疑：`wit` 系 `with` 笔误。 | 译文行 315 已自然译作“其中”，无须改。 |
| D-16 | ch22 | 6674；364 | “the multiplicative renormalization 4.53 (and a similar one to adjust to $\hat u=u_D$.” | 可疑：括号自 `(and` 起未闭合，且 4.53 疑为式号；源文缺失右括号。 | 译文行 362 照录未闭合括号；若 Lead 允许纯标点补全，可在 $\hat u=u_D$ 后补“）”，不影响公式与编号，否则维持照录。 |

## 五、Lead 回改与裁决（2026-12-21）

- **A-01 已处置**：anti-derivative 统一作「原函数」。查库内既有译文（不计本工程）：原函数 13 处、反导数 0 处；且「原函数」为中文微积分通行名。故不取本工程内多数，而取库内通行：ch12 2 处、ch19 6 处、ch27 1 处「反导数」→「原函数」，与 ch10、ch17 及 glossary 统一；QA 报告原文保留不改，供复核。
- **A-02 已修**：ch21 第 344 行「未精化」→「非精化」，与 ch04、ch23 统一；登记 refined/unrefined=精化/非精化。
- **A-03 已修**：ch20 第 49 行 `$u-$平面积分` → `$u$-平面积分`。这是作者把连字符误放进数学模式的排版小疵，不改数学荷；mech_check 对唯一同形 token `$u-$`→`$u$` 作书面规范化并在注释留痕，其余数学逐一照源。
- **A-04 已修**：ch20 第 26 行「一个二次类」→「一个 2 次类」，避免 quadratic/secondary 误读。
- **A-05 已修**：ch18 第 183 行改为「由 $du/da$、$\Delta_{\rm phys}$ 和 $C$ 作为 $\tau_1$ 的函数在 $u_1$ 附近的行为可知，」，恢复原修饰关系，阈值与参数对应未动。
- **另行统一（Lead sweep）**：ch14「重正化」→「重整化」（库内主用）。ch27 实际正文及注释中「紧变形」先直改「紧致形变」，后由独立 qa223d A-02 裁定原意为紧算子形变，Lead 终裁为「通过一个由紧算子给出的形变相互关联」；终稿以 qa223d 末节与 glossary 为准。D-01–D-16 源文疑点全部只登记，不擅改公式、编号、引用或作者源；收资料卡 04。
