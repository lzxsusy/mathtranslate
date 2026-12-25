# SY02-226 ch29–ch35 独立语义审校报告

审校范围：`工程文件/work/excerpts/ch29.tex`–`ch35.tex`（源）与 `源码/chunks/ch29.tex`–`ch35.tex`（译），并已读 `BRIEF.md`、`术语冻结.md`、各块 `handoff/chNN.md`。逐段对照自然语言，重点核验逻辑关系、否定与情态、术语、公式内说明文字及编号引用；公式另作关键式抽样逐 token 复核。本报告只记录审校结论，未改动任何译文或共享文件。

## 总览

| 等级 | 数量 | 说明 |
|---|---:|---|
| S（数学/内容错误或漏译） | 0 | 未发现漏译、截断、增译改变命题，亦未发现公式、上下标、系数、不等号或正文交叉引用错位。 |
| G（影响理解的误译/术语冲突） | 1 | `ch32` 两处误将已约定保留拉丁的 `motivic` 译成“（动机的）”，见 G-01。 |
| A（非阻断建议） | 4 | 主要为语序、指代及个别词语的歧义，见 A-01–A-04。 |

结论：七块译文整体语义忠实、数学保真度高；无 S 级问题。最严重且需统一修改的是 G-01（`源码/chunks/ch32.tex:91`、`:148`）。

## 问题逐条

### G-01　`motivic` 被译作“（动机的）”，与既有术语约定冲突

- **位置**：`源码/chunks/ch32.tex:91`、`源码/chunks/ch32.tex:148`。
- **原文证据**：
  - 源 `ch32.tex:91`：`the (motivic) Kontsevich--Soibelman wall crossing formulae for $\Omega(u,\gamma;y)$`
  - 源 `ch32.tex:148`：`the (motivic) framed wall crossing formulae \cite{Gaiotto:2010be}`
- **译文证据**：
  - 译 `ch32.tex:91`：`$\Omega(u,\gamma;y)$ 的（动机的）Kontsevich–Soibelman 穿墙公式`
  - 译 `ch32.tex:148`：`（动机的）带框穿墙公式 \cite{Gaiotto:2010be}`
- **问题类型**：G，术语冲突兼语义误导。此处 `motivic` 是修饰穿墙公式的专门限定词，不是日常意义的“动机的”；“动机的公式”容易被读成“出于某种动机的公式”。同卷 `源码/chunks/ch01.tex:13` 保留为 `“motivic” Kontsevich–Soibelman 穿墙公式`，`源码/chunks/ch31.tex:4` 也保留为 `motivic 穿墙公式`；`handoff/ch31.md` 并明确记有“motivic 保留拉丁（从 ch01）”。本块单独意译造成跨块术语冲突。
- **建议改法**：两处统一保留拉丁。可分别改为“$\Omega(u,\gamma;y)$ 的 motivic Kontsevich–Soibelman 穿墙公式”和“motivic 带框穿墙公式”。若总表决定首次给出中文释义，可写作“motivic（动机的）”并保持前后一致，但不宜只用“动机的”。

### A-01　“$-N$ 的平移出现在作用中”表述含混

- **位置**：`源码/chunks/ch29.tex:81`。
- **原文证据**：`The shift by $-N$ from the naive eigenvalue of $q$ for the action of $2\hat{I}^3$ is related to the twist by the square root of the canonical bundle in going from forms to spinors.`
- **译文证据**：`$-N$ 的平移——相对于朴素的 $q$ 本征值而言——出现在 $2\hat{I}^3$ 的作用中，并与从形式过渡到旋量时用典范丛的平方根所作的扭曲有关。`
- **问题类型**：A，表达不顺（非阻断）。读者可借同页 \eqref{Lefschetz} 还原原意，但“平移出现在作用中”不是自然说法，也没有直接说明被移动的是 $2\hat I^3$ 的本征值。
- **建议改法**：改为“算子 $2\hat{I}^3$ 的本征值相对于朴素的 $q$ 本征值平移了 $-N$；这一平移与从形式过渡到旋量时用典范丛的平方根所作的扭曲有关。”

### A-02　条件从句后置且“非本原子空间”存在切分歧义

- **位置**：`源码/chunks/ch29.tex:83`。
- **原文证据**：`they cannot be $m=0$ states in a $j>0$ representation`；`the subspace of non-primitives in $\Lambda^{(0,N)}$`
- **译文证据**：`它们不能是 $m = 0$ 的态，如果该态处在 $j > 0$ 的表示中。`；`$\Lambda^{(0,N)}$ 中的非本原子空间`
- **问题类型**：A，语序、指代及可读性（非阻断）。前句把条件附注放在句末，且“它们”与“该态”单复数指代不顺；后句“非本原／子空间”连写，易被读成“非本原／原子空间”。数学内容仍可还原。
- **建议改法**：前句改为“在 $j>0$ 的表示中，它们不可能是 $m=0$ 的态。”后句改为“$\Lambda^{(0,N)}$ 中由非本原态构成的子空间”或“$\Lambda^{(0,N)}$ 中的非本原子空间”。

### A-03　“共轭 $\pdbar$ 算子”易与伴随算子混淆

- **位置**：`源码/chunks/ch30.tex:1`、`:4`。
- **原文证据**：标题 `$\QQ$ as a conjugated $\pdbar$ operator`；正文 `can be written as conjugations of the $\pdbar$ operator`。
- **译文证据**：标题 `作为共轭 $\pdbar$ 算子的 $\QQ$`；正文 `可以写成共轭 $\pdbar$ 算子的形式`。
- **问题类型**：A，术语歧义（非阻断）。此处指乘法算子共轭 $e^{-\upmu}\pdbar e^{\upmu}$，而“共轭算子”在泛函分析中常指伴随算子；公式立即消除了误解，故不影响正确理解。
- **建议改法**：标题可作“$\QQ$：经共轭变换得到的 $\pdbar$ 算子”或“作为共轭化 $\pdbar$ 算子的 $\QQ$”，正文相应写“可以写成 $\pdbar$ 算子经函数共轭后的形式”。

### A-04　`simple half-hypermultiplet` 译作“单纯半超多重态”可能误导

- **位置**：`源码/chunks/ch32.tex:103`。
- **原文证据**：`every member of the dyon cohort \eqref{dyoncohort} is a simple half-hypermultiplet with $\Omega = 1$`
- **译文证据**：`双荷子群组 \eqref{dyoncohort} 的每个成员都是 $\Omega = 1$ 的单纯半超多重态。`
- **问题类型**：A，新术语可读性（非阻断）。此处语境是每个群组成员为单个、基本的半超多重态，故指标为 $\Omega=1$；“单纯”在中文数学语境中易与“单李代数”“单表示”的“单”或“纯粹”混淆。译法已作为新术语候选记入 `handoff/ch32.md`，建议趁回改时定名。
- **建议改法**：改为“每个成员都是单个半超多重态，$\Omega=1$”；若作者用 `simple` 特指不可约，则定为“不可约半超多重态”并回写术语候选，避免径用“单纯”。

## 通过项简记

| 块 | 行数（译） | 核验要点与结论 |
|---|---:|---|
| ch29 | 110 | `(0,*)`-形式描述、Kähler 形式、外代数量子化、$L^2$ 上同调、$SU(2)_R$ Lefschetz 作用与中间次数集中结论均完整；抽样核对 `holsymform`、`forminner`、`Lefschetz`、本原子丛秩公式及 `nocoho`，符号一致。原式 `\Zbar^{\bfnbar}, =` 的多余逗号按源保留，不计译文问题。仅 A-01、A-02。 |
| ch30 | 40 | 共轭表示 $\QQ=e^{-\upmu}\pdbar e^{\upmu}$、$\QQ_0$、单参数族 $s\in[0,\infty)$、紧流形局域化与 Morse 指标、非紧情形 $e^{s\upmu}$ 不可逆的限定、Taub–NUT 例证均译出；未把“不直接适用”改成否定公式本身。仅 A-03。 |
| ch31 | 82 | 五元组/四元组、磁荷与电荷格、Weyl 室、第 1–8 项指标特征标构造、$\mathfrak{g}^{\rm ef}$、覆叠变换、$\mathbb Z_L$ 分次、缺陷数与 $SO(3)$ 关系、物理侧库仑分支均完整；抽样核对指标迹定义两式及核的 $\mathbb Z_L$ 分次式。未发现 S/G/A。源文上下标小疵按源保留。 |
| ch32 | 154 | 原味/带框墙、边缘稳定两实条件、原味约束、两条引理、两条猜想及其适用域、$t\to\infty$ 极限、不可见墙等逻辑关系与情态均保留；抽样核对 `vanImcondition`、`vanmathwalls`、`inverseMPmapf` 等。未发现 S；仅 G-01、A-04。 |
| ch33 | 160 | $|\gamma_{\rm m}|=2$ 的三种情形、Atiyah–Hitchin 二重覆叠与无 BPS 态、LWY 度量、坐标与生成元、覆叠变换、一般 $H$ 分解、电荷分解说明均准确；抽样核对 metricLWY、chipsixi、G0Y、电荷分解两式。未发现 S/G/A；`\sp=\sp^2` 等源文疑似笔误按源保留。 |
| ch34 | 200 | 质心半超多重态、强中心模空间、Taub–NUT 零模参数、$C$ 穿越整数/半整数时的谱跃变、径向波函数与概率密度、两图说明、Seiberg–Witten 对照、本原穿墙和 Denef 半径均完整；抽样核对 TNparams、指标特征标分段式、$\Psi_0$ 显式式、壁条件链及 $r_{\rm Denef}$ 式，未发现语义偏离；无 S/G/A。 |
| ch35 | 127 | 三种线缺陷格、原味格与相对磁荷、生成泛函、halo 墙与不可见墙、房间定义、$y=1$ 的 Chebyshev 生成函数及 $X_2\to0$、$X_1\to0$ 的推论均完整；抽样核对 `generalF`、`mfgenfun`、`relationwalls`、`Fx2zero`、`Fx1zero`。未发现 S/G/A。 |

**公式抽样说明**：展示式及关键行内式的变量、指标、上下标、符号、系数与等号/不等号方向均与源一致；仅见 `\textrm` 内说明词（如 `where`、`with`、`and`、`or`、`otherwise`）按中文改写，未改变其逻辑含义。源文自身可疑写法（如 ch32:88 两处仍用 $[\gamma_{1,\rm e}]_{\rm JZ}$、ch33:49 的 $\sp=\sp^2$）是底本问题，译文照录，未计为缺陷。
