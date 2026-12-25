# SY02-226《半经典框架 BPS 态》ch15–ch21 独立语义审校报告

- 审校范围：`工程文件/work/excerpts/ch15.tex`–`ch21.tex`（作者源摘录）逐块对照 `源码/chunks/ch15.tex`–`ch21.tex`（译文），共 7 块，§3.4–§4.3.5。
- 审校方式：只读。逐段对照自然语言（含标题、脚注、`\emph`、`\textrm`/`\mbox` 内说明文字）；并对每块的 `$...$` 与显示数学环境作只读抽取，在仅归一化 `\textrm`/`\mbox` 内说明文字与空白后比较源/译的数学 token 多重集；同时核对 `\label`/`\ref`/`\eqref`/`\cite` 键、环境、脚注与强调命令。未改动任何译文、handoff 或共享文件；未做 git；未联网。
- 行号约定：`chNN:行号` 一般指译文 chunk 行号，源证据另标 `摘录 chNN:行号`；个别问题同时列出译/源行号。
- 总览：**S = 0，G = 0，A = 5**（S = 数学/内容错误或漏译；G = 影响理解的误译/术语冲突；A = 非阻断建议）。

**结论**：ch15–ch21 语义忠实、数学保真度高。7 块的数学 token 多重集全部源/译一致，标签、交叉引用、文献引用键、环境、脚注数量全部一致；未发现数学/内容错误或漏译，也未发现影响理解的误译或与冻结术语冲突的硬伤。下列 5 条均为 A 级文字打磨或译名统一建议，不阻断交付。

---

## 一、问题逐条

### A-01　ch17:9（摘录 ch17:12）——脚注缺中心语，句子不完整

- 位置：`源码/chunks/ch17.tex:9`（脚注内）；`工程文件/work/excerpts/ch17.tex:12`。
- 原文证据：`However this definition must be supplemented with the information that $\hat{a}$ is not a completely generic ... function on spacetime.`
- 译文证据：`然而，这一必须补充如下信息：$\hat{a}$ 并非时空中一个完全任意的取值于 $\mathbb{R}^4 \otimes \mathfrak{g}$ 的函数。`
- 问题类型：**A**／病句（缺中心语，“这一”无着落；语义仍可推知，非误译）。
- 建议改法：`然而，这一[定义]还必须补充如下信息：……` 或 `然而还必须补充一点：……`（补出“定义”或改成“补充一点”即可；其余不动）。

### A-02　ch17:25（摘录 ch17:32）——介词多余，搭配不顺

- 位置：`源码/chunks/ch17.tex:25`；`工程文件/work/excerpts/ch17.tex:32`。
- 原文证据：`... then this term reduces to a sum over the zero-point energies of the modes, resulting in the one-loop correction to the vacuum energy, $M_{\gamma}$.`
- 译文证据：`……那么这一项就约化为对各模零点能之和，从而给出真空能量 $M_{\gamma}$ 的单圈修正。`
- 问题类型：**A**／病句（“约化为对……之和”介词悬空，语义清楚）。
- 建议改法：`那么这一项就约化为各模零点能之和`，或 `那么这一项就约化为对各模零点能的求和`。

### A-03　ch18:64（摘录 ch18:64）——语序翻译腔，指代略显含混

- 位置：`源码/chunks/ch18.tex:64`；`工程文件/work/excerpts/ch18.tex:64`。
- 原文证据：`which agrees with \eqref{Qmonomass} and predicts the form of the corrections in $\langle \alpha, Y_\infty \rangle^2/ \langle \alpha, X_\infty \rangle^2$.`
- 译文证据：`它与 \eqref{Qmonomass} 一致，并预言了在 $\langle \alpha, Y_\infty \rangle^2/ \langle \alpha, X_\infty \rangle^2$ 中修正的形式。`
- 问题类型：**A**／非阻断（原意是“修正按该小量比值展开的形式”，现译“在……中修正的形式”略拗口；数学内容未变）。
- 建议改法：`它与 \eqref{Qmonomass} 一致，并预言了修正按小比值 $\langle \alpha, Y_\infty \rangle^2/ \langle \alpha, X_\infty \rangle^2$ 展开的形式。`（或“并以该比值展开到相应阶的形式”。）

### A-04　ch20:76、ch20:128（摘录 ch20:77、ch20:133）——“metric”译名在块间不统一：度规 / 度量

- 位置：
  - `源码/chunks/ch20.tex:76`（脚注，一处出现“度规”两次）；`工程文件/work/excerpts/ch20.tex:77`。
  - `源码/chunks/ch20.tex:128`；`工程文件/work/excerpts/ch20.tex:133`。
- 原文证据：摘录 ch20:77 `We remind that the metric here is related to the conventional one via $g_{mn} = \frac{g_0^2}{4\pi}(g_{\rm phys})_{mn}$ ...`；摘录 ch20:133 `Due to the $z$-dependence of the metric, it is inconsistent to assume ...`
- 译文证据：`这里的度规与常规度规的关系为……`；`由于度规对 $z$ 的依赖，……`。
- 对照证据：同批 ch15:4/51/70、ch16:11/13/15、ch17:25、ch18:5 等均作“度量”；`工程文件/work/glossary.tsv` 的既有词条亦作 `hyperkähler metric = 超凯勒度量`、`Taub–NUT metric = Taub–NUT 度量`。
- 问题类型：**A**／跨块译名统一建议（“度规”本身是通行说法且易理解，不构成数学误译；若 Lead 将既有 glossary 的“度量”视为对裸词 metric 的硬约束，可上调为 G）。
- 建议改法：建议统一为 **度量**：ch20:76 的“度规”两处、ch20:128 的“度规”一处改为“度量”，并在总装后全文一致。其余译文无需改动。

### A-05　ch15:70（摘录 ch15:70）——“只有一个 A 型电荷”可更精确

- 位置：`源码/chunks/ch15.tex:70`；`工程文件/work/excerpts/ch15.tex:70`。
- 原文证据：`... and when there is only one $A$-type electric charge it corresponds to a full level set.`
- 译文证据：`……因此 $\fSigma$ 是 $\MM$ 上函数 $|| \rG(\YY_{\infty}^{\rm cl})||_{g}^2$ 的一个等值集的子空间；当只有一个 $A$ 型电荷时，它对应整个等值集。`
- 问题类型：**A**／非阻断（上下文是约束方程只剩一个分量时，$\fSigma$ 为完整等值集；“一个 A 型电荷”可能被误读为“一种/一个电荷”，但不影响对公式的信任）。
- 建议改法：`当 $A$ 型电荷只有一个分量时，它对应整个等值集`（或“当只有一个 $A$ 型电荷分量时”）。

---

## 二、通过项简记

### 2.1 数学、标签与结构的机械核对（只读脚本，源=译）

| 块 | 摘录行数 / 译文行数 | 数学片段数（源=译） | `\begin` 环境（源=译） | label | ref | eqref | cite | footnote | emph |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ch15 | 189 / 189 | 206 | 24 | 19 | 3 | 27 | 5 | 0 | 4 |
| ch16 | 30 / 25 | 102 | 0 | 3 | 0 | 9 | 4 | 1 | 1 |
| ch17 | 52 / 36 | 64 | 4 | 4 | 1 | 13 | 7 | 4 | 8 |
| ch18 | 68 / 66 | 52 | 7 | 6 | 1 | 24 | 13 | 1 | 2 |
| ch19 | 122 / 87 | 109 | 11 | 16 | 6 | 21 | 5 | 3 | 1 |
| ch20 | 205 / 198 | 167 | 25 | 19 | 3 | 44 | 5 | 3 | 4 |
| ch21 | 230 / 219 | 169 | 31 | 16 | 2 | 47 | 2 | 1 | 0 |

- **公式保真**：7 块的数学片段（行内 `$...$` 与 equation/align/eqnarray 等显示环境）去空白、并将 `\textrm`/`\mbox` 内说明归一后，源/译 token 多重集**逐块完全相同**；没有发现漏式、增式、上下标、指数、指标或括号改动。ch17 的 `enumerate` 为列表环境，7 个 `\item` 均保留且不参与公式比对。
- **文本命令**：源/译 `\textrm`/`\mbox` 唯一差别均为允许的说明文字中译，未触及数学符号：
  - ch15:184 `\textrm{with}` → `\textrm{其中}`（摘录 ch15:184）；
  - ch19:74 `\mbox{for }` → `\mbox{对 }`（摘录 ch19:101）；
  - ch20:81 `\textrm{(vanilla case)}` → `\textrm{（原味情形）}`（摘录 ch20:82）；
  - ch21:140 `\textrm{and}` → `\textrm{且}`（摘录 ch21:145）。
  - ch18 的 `\textrm{1-lp}` 三处源译一致，均未改动。
- **标签/引用**：`\label`、`\ref`、`\eqref`、`\cite` 的键多重集逐块一致；未发现编号/引用键错位或指向改变。`\emph` 的 4/1/8/2/1/4/0 处源译意义对应。脚注 0/1/4/1/3/3/1 处均在译文中保留并全译（含长脚注）。
- **术语**：正文“带框 / 原味 / 穿墙 / 边缘稳定墙 / 强中心模空间”等冻结译名使用正确；“框架 BPS”等禁用写法在 ch15–ch21 未出现。主要术语（如 Killing 向量场、三全纯、零模、指标丛、指标密度、弱耦合房间、Noether 荷等）前后一致；唯一的块间词形分歧见 A-04。

### 2.2 分块语义通过要点

- **ch15**：小节标题与正文完整；电荷对偶 $\gamma_{\rm e}^{\ast}\in i_{\ast}(\mathfrak{t}^{\rm ef})$、Gauss 型约束、`balance` 关系与 $\gamma_{\rm e}$ 的两种展开均忠实；`might not have solutions`、`suggests`、`We do not have such a simple argument ... we expect`（ch15:70、175）等或然/否定语气保留；`level set`、`Julia–Zee component`、相对电荷与相对磁荷、$\MM_0$ 切片及 $\mathbb{R}_{X_\infty}\times\Sigma_0$ 的离散商表述均与源一致。公式 `gtoKilling`、`gecl`、`econstraints`、`geequiv`、`gebetaexp`、`gecmrel`、`M0slice1/2`、`vGdecomp`、`BPSfc` 等与源逐字相同。作者源疑点（摘录 ch15:85 的 `1,\ldots. d-1` 多余句点；摘录 ch15:144 的求和指标 $\beta_B$ 与 $K_0^A$ 不匹配）译文照录未擅改，处理正确。
- **ch16**：经典束缚态半径图像、$|\tilde\gamma_{\rm m}|=\sum_A \tilde n_{\rm m}^{I_A}$、‘t Hooft–Polyakov 单极子种类、相对距离约束均完整；ch16:17 对经典墙与量子边缘稳定墙类比的限度（“并不精确”、必要前提、不阐明简并度、非充分条件）逐项保留；`that that`、`depend the components` 等源英文笔误按文意正确处理，不涉数学。
- **ch17**：ch17:3 首段与 \tHooft 缺陷脚注、ch17:13/17 的 Manton 近似来源、ch17:25 单圈修正不可忽略的结论、ch17:29–35 的七步论证（含“同阶”“不自洽”“不成立”）均全译且逻辑关系准确；`is expected to reduce`（ch17:19）等或然表述保留；4 条脚注完整。仅 A-01、A-02 两条 A 级。
- **ch18**：两点不足（费米子零模、超曲面/模空间势）以及指标丛、谱不对称、弱势能近似等交代完整；ch18:31 假设必要性、ch18:39 ABJ 反常“似乎被忽视”的推测语气、ch18:51 脚注“微观（UV）理论中计算”与“另一回事”限定均保留；`QMcorrection`、`Qmonomass`、`Zgm1loop` 等公式与源一致。仅 A-03 一条 A 级。
- **ch19**：费米子零模的四元数结构、$\mathfrak{c}$ 实结构、$L,L^\dag$ 伴随与 $L^\dag$ 无零模、$\ker L$ 实维数两倍关系、$T_\kappa$ 左右逆、$\det\kappa\le0$ 脚注、长脚注中“与因 \eqref{scassumption} 而忽略的其他项同阶”等均完整；`iff`、`only`、`does not` 等逻辑词无丢失；3 条脚注全译。未发现 S/G/A 问题。
- **ch20**：调和部分 $A_0^{\rm h}$ 与 $Y^{\rm h}$ 的边界条件论证、$\theta_0$ 项及原味情形下为全时间导数的讨论、圈图阶数、集体坐标超对称变换与超荷嵌入、相空间第二类约束/Dirac 括号、超协变动量、Legendre 变换与 $H_{\rm c.c.}$ 两种写法、通往量子化的两步均完整；长公式 `actionrealform`、`constrainedeoms`、`constrainteoms2`、`A0Ysolve`、`Lcc`、`Lcctheta0`、`ccsusy`、`Qcc`、`susyembedding`、`Hcc`、`Hcc2` 等与源逐 token 一致；3 条脚注全译。仅 A-04 一条 A 级（“度规/度量”统一）。摘录 ch20:45 的 `$O(g_0^3/2)$`（疑为 $O(g_0^{3/2})$）已照录，未擅改。
- **ch21**：$SU(2)_R$ 荷与 Noether 荷、靶空间等距与角动量、电荷通量的检验、广义时间规范到 $A_0\to0$ 规范的联系、双荷子解对应、角动量算符须作 $\mathfrak{su}(2)_R$ 移位的推导（主动/被动变换与拉回）全部完整；`\textrm{and}` 改成 `\textrm{且}` 以外数学未动；脚注“低能核心–halo 方法中的类似现象”保留；作者源疑点照录未改。
- **原英文笔误的处理**（非数学、不扣分）：ch16:14 `that that`、ch16:16 `depend the components`、ch17:39 `In order apply`、ch19:12 `supersymmetires`、ch19:66 `the the` 均按文意自然译出，未把笔误带入中文，也未改动数学。

### 2.3 作者源疑点（译文照录，不计入问题数）

| 位置（译文 / 摘录） | 源疑点 | 处理 |
|---|---|---|
| ch15:85 / ch15:85 | `A = 1,\ldots. d-1` 多一句点 | 照录，未改 |
| ch15:144 / ch15:144 | 求和指标 `\beta_B` 与 `K_0^A` 不匹配，疑应为 `\beta_A`/`K_0^B` 之一 | 照录，未擅改 |
| ch20:44 / ch20:45 | `O(g_{0}^3/2)` 疑为 `O(g_{0}^{3/2})`（后文 ch20:61 即作 `3/2`） | 照录，未擅改 |
| ch21:143 / ch21:148 | `\eqref{ccechargecheck}` 疑应为 `\eqref{ccechargecheck2}` | 照录，未擅改 |
| ch21:176 / ch21:182 | `(\mathbb{J}^ss)_{m}^{\phantom{m}n}` 疑多一个 `s` | 照录，未擅改 |
| ch21:182 / ch21:188 | 第一项 `\Lie_{K_r}` 下标为下标 $r$，疑应为 $K^r$ | 照录，未擅改 |

以上均为作者源排印/指标层面的可疑处，译文忠实保留原式；建议由 Lead 在总装时统一决定是否加译注，不属译文语义缺陷。除上述与 A-01–A-05 外，未发现其他漏译、增译、截断、误译、公式/文本宏误改或编号/引用错位。

---

*本报告仅写入 `工程文件/work/qa/qa_report_ch15_21.md`；未修改任何译文或其他文件。*
