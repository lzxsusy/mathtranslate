# SY02-220 独立质检报告（ch01–ch08 抽样审校）

- 审校对象：译文 `源码/chunks/ch01.tex`–`ch08.tex`，对照原文 `工程文件/work/excerpts/ch01.tex`–`ch08.tex`；ch04 的底本疑点另回查 `工程文件/work/arxiv_src/WCinSQM_Submission.tex`。
- 审校方式：只读核对。人工逐段对读 + 去注释后的全量公式字符串复核；未运行 git、xelatex，未修改任何译文或其他工程文件，只新建本报告。
- 范围说明：`%` 注释内的英文、公式环境内的 `{\rm ...}` 文本、纯人名/专名与首次出现的英文括注不计漏译。

## 0. 结论速览

- **严重问题 2 项**，均在 **ch03**：一处整句、一处定义分句原样留成英文（漏译）。这是本次质检最严重的问题。
- **一般问题 4 项**：ch03 一个子节标题未译；ch07 五个连接词 `and` 残留未译；ch06 一处「超量子力学」术语不规范；「Fermi 多重态／费米多重态」跨块不统一。
- **建议 3 项**：world volume「世界体积／世界体」不统一；simply laced 暂译「单边」待核；minimal「最小／极小」不统一。均不是数学错误。
- **未发现译文把原文数学改错**：按去注释后的字符串复核，8 块共 **339 个显示公式**全部与底本逐字符一致（仅归一化空白）；**1572 个行内数学段**与底本多重集合完全一致；未发现上下标、正负号、分母、系数或 `\label/\ref/\eqref/\cite` 键被改动。
- **ch04 handoff 所列 erf 正负号、erfc/erf、simple/positive root、`Z_{det}^{(kin)}`、重复句等，经回查原始 arXiv TeX，全部是原文已有，译文原样保留，不是译文新引入。**

## 1. 全量自动复核（机器逐项，不计入人工抽样数）

| 块 | 显示公式（底本/译文） | 行内数学段（底本/译文） | label / ref / eqref / cite / 环境序列 | 结果 |
|---|---:|---:|---|---|
| ch01 | 6 / 6 | 124 / 124 | 全部一致 | 无数学改动 |
| ch02 | 22 / 22 | 312 / 312 | 全部一致 | 无数学改动 |
| ch03 | 47 / 47 | 303 / 303 | 全部一致 | 无数学改动 |
| ch04 | 61 / 61 | 265 / 265 | 全部一致 | 无数学改动 |
| ch05 | 43 / 43 | 127 / 127 | 全部一致 | 无数学改动 |
| ch06 | 48 / 48 | 164 / 164 | 全部一致 | 无数学改动 |
| ch07 | 65 / 65 | 159 / 159 | 全部一致 | 无数学改动 |
| ch08 | 47 / 47 | 118 / 118 | 全部一致 | 无数学改动 |

说明：

- 显示公式按出现顺序逐项比对，空白归一化后 339/339 完全相同；行内数学按多重集合比对 1572/1572 完全相同（中文语序调整会改变出现次序，不改变内容）。
- `label/ref/eqref/cite` 的键序列与 `\begin/\end` 环境名序列，逐块与底本完全相同。
- ch02、ch04、ch05 译文总行数略少于底本（450→441、578→560、480→474），经公式段计数（ch02 30/30、ch04 65/65、ch05 44/44）与逐段对读，差异来自并段/拆行及空行整理，不是漏段。ch02 译文注释行多 1 行亦为拆行所致，不影响正文。
- 对 Lead 提示的 ch03「多一处解释性重复的 ρ^A」：独立复核**未复现额外数学段**。去注释后源代码与译文的 `\rho^A` 均出现 6 次（第 42、44、46、47、51、277 行，各一一对应）；译文第 42 行只是把原文同位语从句 `that is defined by` 展开成「该参数由下式定义」，没有新增或改动任何行内数学段。若按意指「该参数」的文字回指，则属说明性重复，不是公式增删。

---

## 2. 逐块抽查

> 每块列出人工精查的公式（`原行→译行`）与长段落对照。结论「一致」指公式/术语/逻辑与底本相符；自动全量复核已另行覆盖该块其余公式。

### ch01（人工精查公式 12 项、长段落 4 段）

**公式抽查（12）**

| # | 原行→译行 | 抽查的式／记号 | 结果 |
|---:|---|---|---|
| 1 | 16→16 | `\langle L_{[P,0]}\rangle={\rm Tr}_{\CH_P}(-1)^F e^{-\beta H+\epsilon_+J_++m\cdot F+i\Theta\cdot Q}` | 一致 |
| 2 | 33→33 | Fourier 展开 `\langle L_{P,0}\rangle=\sum_{\substack{\vert \vv\vert \leq\vert P\vert \\...}}e^{(\vv,\fb)}Z_{1-loop}Z_{mono}`（`IntroL`） | 一致 |
| 3 | 70→70 | `I_W:={\rm Tr}_{\CH}(-1)^F e^{-\frac{\beta}{2}\{\CQ,\CQ\}+\fa Q_\fa+\epsilon_+Q_++m\cdot F}` | 一致 |
| 4 | 140→140 | `P=n\hat h^1`、`P-\vv=kH_1`、`H_1\in\Lambda_{cr}`、`\hat h^1\in\Lambda_{cochar}` | 一致 |
| 5 | 154→154 | `Z_{mono}(P,\vv)=I_{\CH_0}(\Gamma(P,\vv))=\lim_{\beta\to\infty}I_W(\Gamma(P,\vv))` | 一致 |
| 6 | 173→173 | 提议式 `Z_{mono}=I_{\CH_0}=\lim I_W=I_{\CH_0}^{(Loc)}+I_{asymp}` | 一致 |
| 7 | 14→14（inline） | `$G=\prod_i SU(2)_i$`、`$G=SU(2)$`、`$\IR^3\times S^1$` | 一致 |
| 8 | 36→36（inline） | `$Z_{mono}(\fa,m,\epsilon_+;P,\vv)$`、`$Z_{1-loop}(\fa,m,\epsilon_+;\vv)$`、`$Z_{mono}(p,v)$` 及 `P=ph^1,\vv=vh^1` | 一致 |
| 9 | 143→143（inline） | 脚注 `$\Lambda_{cochar}=\{P\in\ft\mid{\rm exp}\{2\pi P\}=\mathds{1}_G\}$` 与 `\ref{foot:6}` | 一致（绝对值竖线原样） |
| 10 | 149→149（inline） | 无量纲组合 `$\xi/\beta\to0$`、`$\xi$`、`$\beta\to\infty$` | 一致 |
| 11 | 157→157（inline） | `$e^{-\frac{\beta}{2}\{\CQ,\CQ\}}$` 的指数与压制因子（同式见第 149 行讨论的 `$e^{-\frac{\beta}{2}\{\CQ,\CQ\}}$` 型抑制因子） | 一致 |
| 12 | 176→176（inline） | `$I_{\CH_0}^{(Loc)}=I_{Higgs}$`、`($Z^{JK})$` 括号位置 | 一致 |

**长段落对照（4）**

| 段 | 原行→译行 | 原文要点与译文摘录 | 结果 |
|---:|---|---|---|
| 1 | 5→5 | 开篇：'t Hooft 缺陷作为非微扰工具；译文「穿墙（wall crossing）」「S-对偶」「夸克禁闭」；术语符合冻结表 | 无漏译、无误译 |
| 2 | 55–56→55–56 | 场空间非紧方向带来连续谱、有限无穷远势能，局部化漏掉 BPS 态；译文「这一计算的微妙之处将源于……试图把局部化应用于一个态构成连续谱的理论……遗漏了沿这些非紧方向的 BPS 态的贡献」 | 忠实；「show」译「证明」属通行译法，未把猜想改写成定理 |
| 3 | 148–149→148–149 | 可约缺陷、FI 参数作为紫外正则化参数、取 `ξ/β→0` 且 ξ 为固定长度标度；译文「把 ξ 取为我们固定的长度标度……等价于取『β→∞』」 | 无漏译；极限方向无误 |
| 4 | 183→183 | 例子中的 Chern-Simons 相互作用来自积掉四维基本超多重态；译文「SQM 中的 Chern-Simons 相互作用来自积掉四维基本超多重态」「最简单的两个冒泡 SQM」 | 无漏译；并列辖域的原歧义与 handoff 所述一致 |

**本块问题**：未发现严重或一般问题。术语建议见第 3 节（ch01 用「世界体积」「最小 't Hooft 缺陷」）。

---

### ch02（人工精查公式 12 项、长段落 5 段）

**公式抽查（12）**

| # | 原行→译行 | 抽查的式／记号 | 结果 |
|---:|---|---|---|
| 1 | 8→8 | `tHooftBC`：`\vec B=P_n/(2r_n^2)\hat r_n+O(r_n^{-3/2})`，`X=-P_n/(2r_n)+O(r_n^{-1/2})` | 一致 |
| 2 | 12→12 | `\zeta^{-1}\Phi=Y+iX` | 一致 |
| 3 | 19→18 | 可约缺陷乘积 `L_{\vec p,0}=\prod_{I=1}^{N-1}(L_{h^I,0})^{p_I}`，`\vec p=(p_1,\dots,p_{N-1})` | 一致 |
| 4 | 23–24→22–23 | 重合极限 `\vec B=\lim\sum_i h^{I(i)}/(2\vert \vec r_n^{(i)}\vert ^2)\hat r_n^{(i)}+O(\vert r_n\vert ^{-3/2})`，`X` 同式带负号 | 一致 |
| 5 | 31→29 | Bogomolny `\vec B=\vec D X`（`Bogomolny`） | 一致 |
| 6 | 44→42 | `AsymptoticBC`：`\vec B=\gamma_m/(2r^2)\hat r+O(r^{-5/2})`，`X=X_\infty-\gamma_m/(2r)+O(r^{-3/2})` | 一致 |
| 7 | 50→47 | 维数公式 `{\rm dim}_\IR\fMM=4\sum_I\tilde m^I`，`\tilde\gamma_m=\gamma_m-\sum_nP_n^-=\sum_I\tilde m^IH_I`，`\tilde m^I\ge0` | 一致 |
| 8 | 125→123 | `\omega_{I,J}=\begin{cases}0&k_I\le k_J\\1&k_I>k_J\end{cases}`（cases 两分支阈值／输出） | 一致 |
| 9 | 141→139 | `\ell_I=n_I+1-\vert k_{I+1}-k_I\vert \omega_{I,I+1}-\vert k_{I-1}-k_I\vert \omega_{I,I-1}` | 一致（绝对值、下标、双负号） |
| 10 | 329→326 | `P=n\hat h^1`，`P-\vv=kH_1`，`n\in2\IZ_+`，`\hat h^1\in\Lambda_{cochar}` | 一致 |
| 11 | 396→389 | `adef`：Toda 迹 `\left\langle(\prod_fV_{m_f})\CL_{\gamma_i}\right\rangle={\rm Tr}_N e^{\fa_i}` | 一致 |
| 12 | 427→420 | `L10AGT`：`\langle L_{1,0}\rangle=(e^\fb+e^{-\fb})F(\fa)+Z_{mono}` 及其 `F(\fa)`、`Z_{mono}` 两行 | 一致 |

（另：第 407→400 行 `semia`、417→410 行 `semib`、443→436 行 Moyal 乘积 `e^{-\epsilon_+(\partial_b\partial_{a'}-\partial_a\partial_b)}` 亦在通读中逐项核对，均一致。）

**长段落对照（5）**

| 段 | 原行→译行 | 原文要点与译文摘录 | 结果 |
|---:|---|---|---|
| 1 | 6→6 | Dirac 磁单极边界条件、数据 `(x_n,P_n,\zeta)` 与「保持的超荷」；脚注 `\Lambda_{mw}` 交格定义 | 无漏译；「a choice of a preserved supercharges」译「守恒超荷的选择」语义可通 |
| 2 | 52→49 | 非空性为猜想：译文「据猜测，仅当所有 `\tilde m^I\ge0` 时该空间才非空」；「每个带最小荷的光滑单极子贡献 4 个模/零模」 | 猜想语气保留；因果、数量正确 |
| 3 | 72→69 | 冒泡使体模数「减少 4」、磁荷「减少一个简单余根」；译文「体模（bulk moduli）的数目减少 4……磁荷减少一个简单余根」 | 方向与数量正确 |
| 4 | 228→226 | 对偶 Hanany–Witten 标架；`Σ_I` 对应未作变换的 NS5 间 D1，`Γ_{I,I+1}` 对应被拉过 D3_I 的 NS5 上的 D1 | 无漏句、无错配 |
| 5 | 372→368 | 类 S：半单、simply laced、拓扑扭曲使理论不依赖 C 的尺度；译文「其规范群是半单且单边（simply laced）的」 | 意义正确；「单边」为待裁定术语（见第 3 节） |

**本块问题**：未发现严重问题；无数学误改、无误译或漏译。跨块术语：本块用「Fermi 多重态」「世界体」，与 ch04–06 的「费米多重态」不统一；「世界体」与 ch01「世界体积」不统一；「单边」待核（均见第 3 节）。

---

### ch03（人工精查公式 12 项、长段落 6 段）——**本块有严重漏译**

**公式抽查（12）**

| # | 原行→译行 | 抽查的式／记号 | 结果 |
|---:|---|---|---|
| 1 | 16→16 | `L_{vec}`：`\frac{1}{g^2}\int d^3x\text{Tr}(\frac12F^{\mu\nu}F_{\mu\nu}+\vert D_\mu\Phi\vert ^2-\frac14[\Phi,\Phi^\dagger]^2-\cdots)+\frac{\vartheta}{8\pi^2}\int\text{Tr}(F\wedge F)` | 一致（符号、系数） |
| 2 | 19→19 | `L_{hyp}`：`\frac{1}{g^2}\int d^3x(\cdots+\frac12q^A\{\Phi,\Phi^\dagger\}q_A+\frac18(q^{\dagger A}T^a(\tau_s)_A^{~B}q_B)^2)` | 一致（上下标、1/8） |
| 3 | 26–30→26–30 | `eq:SUSY` 的 `\delta_\xi\Psi_A`、`\delta_\xi\Phi`、`\delta_\xi A_\mu`、`\delta_\xi q_A`、`\delta_\xi\lambda`（含 `m^\ast`、`\Xi^\ast`） | 一致 |
| 4 | 36–38→36–38 | `S_{bnd}=-\frac{1}{g^2}\lim_{\epsilon\to0}\int_{S^2_\epsilon(\vec0)}\text{Tr}(\text{Im}[\zeta^{-1}\Phi]F+\text{Re}[\zeta^{-1}\Phi]\ast F)` | 一致（带星号、正负号、系数） |
| 5 | 44→44 | `\xi^A=\zeta^\half(\rho^A+i\pi^A)` | 一致（1/2 次幂、i） |
| 6 | 51→51 | `\CQ=\rho^AQ_A+\bar\rho_A\bar Q^A`（`chargedef`） | 一致 |
| 7 | 57→57 | `\CQ^2=H+\fa Q_\fa+\epsilon_+J_++m\cdot F` | 一致 |
| 8 | 75–77→75–77 | `eq:BPS`：`D_iX=B_i`、`E_i=D_iY`、`D_tY=0`、`D_tX-[Y,X]=0`、`D_iq=0`、`D_0q+(Y+m_I)q+i(X-m_R)q=0` | 一致（i、正负号、m_I/m_R） |
| 9 | 87→87 | `fourierTheta`：`\langle L_{\vec p,0}\rangle_{\theta_m}=\sum_m\langle L_{\vec p,0}\rangle_{\gamma_m}e^{-i(\gamma_m,\theta_m)}` | 一致（指数负号） |
| 10 | 105→105 | `charint`：`Z_{mono}=\int_{\CM(P,\vv)}e^{\omega+\mu_{\tilde T}}\hat A_{\tilde T}(T\CM)\cdot C_{\tilde T}(\CV(\CR))` | 一致 |
| 11 | 128→128 | `WittenInd`：`{\rm Tr}_{\CH_{\Gamma(P,\vv)}}(-1)^F e^{-\frac{\beta}{2}\{\CQ,\CQ\}+\fa Q_\fa+\epsilon_+Q_\epsilon+m\cdot F}` | 一致（指数、各下标） |
| 12 | 318→318 | `Z^{(Loc)}=\int_{\CM_{BPS}}\frac{d^{2r}\varphi}{(2\pi i)^r}Z_{det}=\frac{1}{\vert W\vert }\int_{\widehat\CM}\cdots` | 一致（分母、$1/\vert W\vert$） |

（另通读核对：第 183→183 行 `potential` 的 U 四项、266→266 行 `massdefvac`、324→324 行 `Z_{det}` 的 D 高斯积分、427→427 行 `\vert Z_{int}\vert ` 渐近指数，均一致。）

**长段落对照（6）**

| 段 | 原行→译行 | 原文要点与译文摘录 | 结果 |
|---:|---|---|---|
| 1 | 34→34 | 可约缺陷边界项脚注：p 项之和、每项以 `x^(i)` 为中心、取极限使 `x^(i),\epsilon^(i)\to0` 且 `\vert x^(i)\vert /\epsilon^(i)\to0`；译文「每一项分别以 `x^(i)` 为中心……使得 `\vert x^(i)\vert /\epsilon^(i)\to0`……」 | 无漏译；极限关系正确 |
| 2 | 97→97 | 将局部化积分约化到横截切片 `C(P,v)` 的等变积分；普适系数 `e^{(v,b)}Z_{1-loop}` 与余下 `Z_{mono}` 的识别；译文「将被积函数的普适系数认定为……而将其余依赖于积分的部分认定为……」 | 无漏译、无错配 |
| 3 | 117–118→117–118 | **问题**：117 行译出「……局域在……SQM 的贡献。」后，118 行整句仍是英文 `This leads to the interpretation of the  integral in \eqref{charint} as  the localized path integral of the bubbling SQM.` | **严重：整句漏译**（S1） |
| 4 | 125→125 | SQM 扭曲路径积分形式上等于 Witten 指标；`Z_mono` 表为冒泡 SQM 的 Witten 指标；译文「单极子冒泡的贡献……可以表示为相应的冒泡 SQM 的 Witten 指标」 | 无漏译、无误译 |
| 5 | 130–131→130–131 | **问题**：130 行译出 `Q_\epsilon` 脚注；131 行仍是英文 `} and $F$ is the set of conserved flavor charges.`，`F` 的定义分句未译 | **严重：定义分句漏译**（S2） |
| 6 | 449→449 | 正则化结果依赖 η、ξ 所在 chamber，编码 SQM 的穿墙；译文「这种依赖编码了 SQM 中的穿墙」「限制在同一区域内」 | 无漏译；「穿墙」合冻结表 |

**本块问题**

- **严重 S1（ch03 第 118 行，对应底本第 118 行）**：整句未译。原句：`This leads to the interpretation of the  integral in \eqref{charint} as  the localized path integral of the bubbling SQM.` 译文该行原样照抄英文，前一行虽译出前半句，但本句承载的「(charint) 的积分即冒泡 SQM 的局部化路径积分」这一核心诠释完全缺失。建议译为：「这引出了如下诠释：\eqref{charint} 中的积分就是冒泡 SQM 的局部化路径积分。」
- **严重 S2（ch03 第 131 行，对应底本第 131 行）**：`and $F$ is the set of conserved flavor charges.` 未译。它是第 128 行 Witten 指标迹表达式之后对符号 `F` 的定义，紧接 `Q_\epsilon` 脚注结束后。建议连同脚注右花括号译为：「……详见 \cite{Tong:2014yna}。} 而 $F$ 是守恒味荷的集合。」
- **一般 G1（ch03 第 384 行）**：`\subsubsection{Regularization}` 标题原样英文；同一块第 288 行 `\subsubsection{Localization}` 已译「局部化」。建议改为 `\subsubsection{正则化}`。
- 术语：本块「Fermi 多重态」与 ch04–06 不同（G4）；其余未发现新问题。

---

### ch04（人工精查公式 12 项、长段落 6 段）

**公式抽查（12）**

| # | 原行→译行 | 抽查的式／记号 | 结果 |
|---:|---|---|---|
| 1 | 8→8 | `identity`：`\partial_{\bar\varphi_a}Z_{hyp}^{(kin)}=-iD_bh^{ab}Z_{hyp}` | 一致（负号、上下标） |
| 2 | 12→12 | `Z_{int}=(\prod_a\frac{1}{iD_a}\bar\partial_{\bar\varphi_a})Z_{int}^{(kin)}`，`Z_{int}^{(kin)}=Z_{vec}Z_{Fermi}Z_{hyp}^{(kin)}` | 一致 |
| 3 | 16–19→16–19 | `ILoc` 三行：体积分→全导数→围道的系数 `\frac{d^{2r}\varphi}{(2\pi i)^r}`、`\prod_a\frac{dD_a}{iD_a}`、指数 `-\frac{\pi\beta(D,D)}{e^2}+2\pi i\beta(\xi,D)` | 一致 |
| 4 | 32→32 | 圆盘边界留数 `\oint_{\partial B_\delta}\frac{\bar\varphi d\varphi}{\vert \varphi\vert ^2-r^2}=2\pi i\frac{(r+\delta)^2}{2r\delta+\delta^2}` | 一致（分子分母、平方） |
| 5 | 38→38 | Sokhotski–Plemelj 型 `\lim_{\vert \eta_a\vert \to0}\frac{1}{D_a+i\eta_a}=P(\frac{1}{D_a})-i\pi\,{\rm sign}(\eta_a)\delta(D_a)` | 一致（负号、iπ） |
| 6 | 88→88 | `Z_{bnd}` 的 `\oint_{-\partial(\ft_C/\Lambda_{cr})}\frac{d\varphi}{2\pi i}\int_{\IR+i\eta}\frac{dD}{iD}\cdots e^{-\frac{\pi\beta D^2}{e^2}+2\pi i\beta\xi D}` | 一致 |
| 7 | 92–93→92–93 | `Z_{int}^{(kin)}=2\sinh(2\epsilon_+)\prod_f\sinh(\mu_f(\varphi)-m_f)\prod_{j=1}^4\frac{\sinh(\mu_j(\bar\varphi)+\bar q_j)}{\cosh(2i{\rm Im}[\mu_j(\varphi)+q_j])-\cosh(2\sqrt{{\rm Re}[\mu_j(\varphi)+q_j]^2+i\mu_j(D)})}` | 一致（分母两 cosh 之差、根号内 i） |
| 8 | 100–102→100–102 | `boundary1`：`(\pm Z_{int}^{(kin)})(c(\eta)-{\rm erf}(\sqrt{\pi\beta}e\xi))` 及指数因子 `e^{(\sum_f\vert \mu_f\vert -\sum_j\vert \mu_j\vert )\vert Re[\varphi]\vert }` | 一致（**负号属原文，见第 4 节**） |
| 9 | 106→106 | `{\rm erf}(x)=\frac{2}{\sqrt\pi}\int_0^x du\,e^{-u^2}` | 一致 |
| 10 | 131→131 | `I_W^{(Loc)}=Z^{JK}+Z_{bnd}`（`bulk`） | 一致 |
| 11 | 297→284 | `\lim_{\beta\to\infty}Z_{bnd}` 代入式中的 `c(\eta)+{\rm erf}(\sqrt{\pi\beta}e\xi)` | 一致（**加号属原文，见第 4 节**） |
| 12 | 414→401、464→451 | 例中 `F(\fa,m_f,\epsilon_+)` 的平方根式与 `Z_{mono}(1,0)` 的两个 `-4` 分式加 `+2\cosh(\sum_f m_f\pm2\epsilon_+)` | 一致（分母 `\sinh(2\fa\pm2\epsilon_+)` 等） |

（另：第 308→295 行 `c(\eta)-{\rm erf}` 的分段极限、316→303 行 `GSIBoundary`、456→443 行 `Z_{mono}^{(Loc)}(1,0)`、508→495 行 `eq:L20int`、558→545 行 Moyal 乘积均通读核对，一致。）

**长段落对照（6）**

| 段 | 原行→译行 | 原文要点与译文摘录 | 结果 |
|---:|---|---|---|
| 1 | 34→34 | 正则化需 `\delta\to0`，且 `\sqrt{\vert \mu(\eta)\vert }` 趋零快于 δ；译文「除非让 `\sqrt{\vert \mu(\eta)\vert }\to0` 比 `\delta` 更快地趋于零，否则上述积分是发散的」「令……使得 `\sqrt{\vert \mu(\eta)\vert }/\delta\to0`」 | 方向、比较关系正确 |
| 2 | 52→52 | 留数求和等价于 JK 规定：围道挑出 `\mu(\eta)>0` 的极点元组，等价于 `\eta^\vee` 落于 `\{\mu_p\}` 定义的正锥 | 无错译；正锥／对偶映射正确 |
| 3 | 136→136 | `Z_{bnd}` 显式依赖 β、e、ξ；由连续谱及玻色–费米谱不对称性产生；译文「这种依赖可以来自态的连续谱，它允许玻色态与费米子态之间存在谱不对称性」 | 无漏译、逻辑正确 |
| 4 | 184→184 | 减小 `e^2\vert \xi\vert ^3\to0`：希格斯分支附近势趋于无限陡峭谐振子；库仑／混合分支沿切向变平、横向仍陡峭；译文对应完整 | 无漏译、无方向错误 |
| 5 | 364→351 | AGT 表明 `Z_{mono}` 与 β 无关；原文 `we conjecture`，译文「我们猜想 `Z_{mono}` 应当只计数来自 BPS 态的贡献」 | 猜想语气保留，未说成定理 |
| 6 | 395→382 | 即使取 `Z_{mono}=I_{\CH_0}`，`I_{\CH_0}^{(Loc)}` 通常仍不与 AGT 的 `Z_{mono}` 一致；译文「通常仍与……不一致」 | 忠实 |

**本块问题**：未发现新引入的数学错误、漏译或误译。仅术语「基本费米多重态」（第 433 行）与 ch02/03/07/08 的「Fermi 多重态」不统一（G4，见第 3 节）。ch04 handoff 所列 erf 等疑点回核见第 4 节。

---

### ch05（人工精查公式 14 项、长段落 6 段）

**公式抽查（14）**

| # | 原行→译行 | 抽查的式／记号 | 结果 |
|---:|---|---|---|
| 1 | 9→9 | AGT 展开 `\langle L_{[P,0]}\rangle_{AGT}=\sum_{\vert \vv\vert \le\vert P\vert }e^{(\vv,\fb)}(F(\fa))^{\vert \vv\vert }Z_{mono}(\cdots)` 及 `Z_{mono}=Z_{mono}^{(Loc)}+Z_{mono}^{(extra)}` | 一致 |
| 2 | 37→37 | 玩具模型 `H=\frac{e^2p^2}{2}+\frac{e^2}{2}h^2(x)+\frac{e^2}{2}[\psi^\dagger,\psi]h'(x)` | 一致（e²、1/2、h′） |
| 3 | 51→50 | `Q=\frac{1}{\sqrt2}\psi^\dagger(ip+h)` | 一致 |
| 4 | 75→74 | 对角化 `H=-\frac{e^2}{2}\partial_x^2+\frac{e^2(q^2\pm q)}{2x^2}+\frac{e^2q h_0}{x}+\frac{e^2}{2}h_0^2` | 一致（±q、分母 2x²） |
| 5 | 80→79 | 本征方程 `(-\partial_x^2+\frac{q^2\pm q}{x^2}+\frac{2qh_0}{x}+h_0^2-\frac{2E}{e^2})f_\pm=0` | 一致（2q、2E/e²、f_±） |
| 6 | 99→98 | `f_s(x)=c e^{-\kappa x}x^{j_{s_1}}{}_1F_1(j_{s_1}+\frac{s_2\vert q\vert \vert h_0\vert }{\kappa},2s_1j_{s_1},2\kappa x)`，`s,s_i=\pm1` | 一致（`_1F_1` 三参数、s₂） |
| 7 | 103→102 | `j_{s_1}=\vert q\vert +\frac{1+s_1}{2}` 或 `j_{s_1}=-\vert q\vert +\frac{1+s_1}{2}` | 一致（正负 $\vert q\vert$） |
| 8 | 124→123 | `E_n=(1-\frac{4q^2}{(1+2n+2\vert q\vert +s_1)^2})\frac{e^2h_0^2}{2}` | 一致（分母平方、4q²） |
| 9 | 215→214 | `Z_{toy}` 的 `-1+{\rm erf}(\sqrt{\pi\beta e^2}h_0)`（q>0）／`1+{\rm erf}(\cdots)`（q<0） | 一致（正负号、根号内 `\beta e^2`） |
| 10 | 280→279 | `h(\sigma)=\langle D\rangle(\sigma)=\xi+\frac12\sum_{i=1}^2(\frac{1}{\omega_i}-\frac{1}{\tilde\omega_i})` | 一致 |
| 11 | 299→297 | `BObulk`：`I_{\CH_0}^{(Loc)}(T_{\CM_C})=-\lim_{\beta\to\infty}\sinh(2\epsilon_+)e^{\sum_f m_f}(1-{\rm erf}(\sqrt{\pi\beta}e\xi))-\lim\cdots(1+{\rm erf}(\cdots))` | 一致（前负号、两括号内 ∓ 正负号） |
| 12 | 311→309 | `I_{\CH_0}^{(Loc)}(T_{\CM_C})=-2\sinh(2\epsilon_+)e^{\mp\sum_f m_f}`（`\pm\xi>0`） | 一致（负号、∓ 与条件配对） |
| 13 | 333→331 | `GSI` 第 1 个结果 `2\cosh(\sum_f m_f\pm2\epsilon_+)` 与第 2 个结果 `-2\sinh(2\epsilon_+)e^{\mp\sum_f m_f}` | 一致 |
| 14 | 458→452 | 超荷平方的迹导数 `\partial_\beta{\rm Tr}_\CH(-1)^F e^{-\frac{\beta}{2}\{\CQ,\CQ\}+\cdots}=-{\rm Tr}_\CH(-1)^F\CQ^2e^{-\cdots}={\rm Tr}_\CH\CQ(-1)^F\CQ e^{-\cdots}` | 一致（下标、β/2、负号） |

**长段落对照（6）**

| 段 | 原行→译行 | 原文要点与译文摘录 | 结果 |
|---:|---|---|---|
| 1 | 22→22 | 连续谱时超荷非 Fredholm 算子；指标仍定义良好但不能理解为超荷算子的指标；译文「超荷是非 Fredholm 算子……不能将其理解为某个超荷算子的指标」 | 无漏译、逻辑正确 |
| 2 | 140→139–140 | 库仑分支连续谱、`E_{\rm gap}=\frac{e^2h_0^2}{2}`、离散谱在能隙处聚积；译文「完整的态谱与氢原子的情形类似……在 `E_{\rm gap}` 处聚积……构成连续谱」 | 无错译，聚积方向正确 |
| 3 | 288→287 | 两区间真空费米子数 −1、味荷 +1/−1；与附录 A 有效 SQM 差一个物质波函数归一化；译文「真空态具有费米子数 −1，并且具有味荷 +1（在 I+ 上）与 −1（在 I− 上）」 | 数值、对应关系正确 |
| 4 | 394→392 | 第一种边界条件选择恰好给出 `Z_{mono}^{(extra)}`；限于纯 Neumann/Dirichlet 时选择唯一；译文对应完整 | 无漏译 |
| 5 | 426–427→424 | 提议 `Z_{mono}^{(extra)}(P,v)` 为非紧真空分支 BPS 态贡献；`I_{asymp}=I_{Coulomb}+I_{mixed}` | 提议语气、正负号正确 |
| 6 | 436→432 | Born–Oppenheimer 近似有效性、边界条件、幺正性限制、已知例子中定义独立于 ξ；译文「在所有已知例子中，这一定义都与 ξ 的选择无关……在下面每个例子中，都存在一个（有时是唯一的）边界条件」 | 无漏译、限定语完整 |

**本块问题**：未发现新引入的数学错误、漏译或误译。术语「费米多重态」（第 306 行）与 ch02/03/07/08 不统一（G4）。

---

### ch06（人工精查公式 14 项、长段落 6 段）

**公式抽查（14）**

| # | 原行→译行 | 抽查的式／记号 | 结果 |
|---:|---|---|---|
| 1 | 39→39 | `Z_{mono}^{(extra)}(1,0)` 的两支 `2\cosh(\sum_f m_f\pm2\epsilon_+)` | 一致 |
| 2 | 57→57 | `Z_{mono}^{(extra)}(2,1)=2\cosh(\sum_f m_f\pm6\epsilon_+)+2\cosh(\sum_f m_f\pm2\epsilon_+)` | 一致（±6、±2） |
| 3 | 71→71 | `I_{asymp}=2\cosh(\sum_f m_f\pm6\epsilon_+)+2\cosh(\sum_f m_f\pm2\epsilon_+)`（`\pm\xi_i>0,\forall i`） | 一致 |
| 4 | 100→100 | `P=h^1=2\hat h^1={\rm diag}(1,-1)` | 一致 |
| 5 | 108→108 | `F(\fa,m_f)=(\frac{\prod_\pm\prod_{f=1}^2\sinh(\fa\pm m_f)}{\sinh(2\fa)\prod_\pm\sinh(2\fa\pm2\epsilon_+)})^\half` | 一致（1/2 次幂、分母乘积） |
| 6 | 128→128 | N_f=2 围道积分 `\half\oint_{JK(\xi)}\frac{d\varphi}{2\pi i}\sinh(2\epsilon_+)\frac{\prod_{f=1}^2\sinh(\varphi-m_f)}{\prod_\pm\sinh(\varphi\pm\fa+\epsilon_+)\sinh(-\varphi\pm\fa+\epsilon_+)}` | 一致（1/2、分式、负号 φ） |
| 7 | 133→133 | N_f=2 局部化结果两项分式之和（`\mp2\epsilon_+` 等） | 一致 |
| 8 | 156→156 | SYM `P=2h^1=2\hat h^1=\half{\rm diag}(2,-2)` | 一致 |
| 9 | 167→167 | SYM `F(\fa,m_f)=(\frac{1}{\sinh(2\fa)\prod_\pm\sinh(2\fa\pm2\epsilon_+)})^\half` | 一致 |
| 10 | 188→188 | SYM 积分 `Z_{mono}^{(Loc)}(2,0)=\frac18\oint_{JK(\xi)}\frac{d\varphi}{2\pi i}\sinh(2\epsilon_+)\prod_\pm\frac{1}{\sinh(\varphi\pm\fa+\epsilon_+)\sinh(-\varphi\pm\fa+\epsilon_+)}` | 一致（1/8、1/分母） |
| 11 | 227→227 | `F(\fa)=(\frac{\prod_{s_1,s_2=\pm}\sinh(2\fa+s_1m+s_2\epsilon_+)}{\prod_\pm\sinh^2(2\fa)\sinh(2\fa\pm2\epsilon_+)})^\half` | 一致（s_1,s_2、平方） |
| 12 | 246→246 | `\CN=2^\ast` 被积函数 `\frac{\sinh(2\epsilon_+)}{2\prod_\pm\sinh(m\pm\epsilon_+)}\prod_\pm\frac{\sinh(\pm(\varphi+\fa)+m)\sinh(\pm(\varphi-\fa)+m)}{\sinh(\pm(\varphi+\fa)+\epsilon_+)\sinh(\pm(\varphi-\fa)+\epsilon_+)}` | 一致（分母 2、各 ±、m） |
| 13 | 331→331 | 两节点 `Z_{mono}^{(Loc)}((1,0)\oplus(1,0))` 的 `\sinh^2(2\epsilon_+)`、`\prod_{f=1}^2`、`\frac{1}{4\sinh(\varphi_2-\varphi_1)\sinh(\varphi_1-\varphi_2+2\epsilon_+)}` | 一致 |
| 14 | 414→414 | `q=\half\sum_{f={\rm N}_f+1}^4{\rm sgn}(Re[m_f])` | 一致 |

（另：436→436 行 N_f=3 结果、446→446 行含 `e^{2q\varphi}` 的局部化积分、465→465 行 N_f=2 结果亦在通读中逐项核对，一致。）

**长段落对照（6）**

| 段 | 原行→译行 | 原文要点与译文摘录 | 结果 |
|---:|---|---|---|
| 1 | 7–10→7–10 | 以 `L_{1,0}`、`L_{2,0}` 为例；仅算阿贝尔规范群但无根本障碍；规范逸度 a 可能进入 `I_{asymp}`；译文对应完整 | 无漏译；「阿贝尔」方向正确 |
| 2 | 43–45→43–45 | 原文 `We conjecture...`，译文「我们猜想，这应当恰好由……Witten 指标重现」；下一段「正如我们在附录 A 中所表明的，这确实恰好由……」 | 猜想与已验证结果区分清楚，未说成定理 |
| 3 | 93→93 | 例中冒泡 SQM 有非平凡混合分支，但「我们猜想混合分支上没有局域化的态」；参见附录引理 | 猜想语气保留 |
| 4 | 273→273 | 脚注：因高秩单规范群在 N_f≥4 有额外微妙之处，仅考虑 SU(2)；正文「并不存在根本性障碍」 | 无漏译，限定范围正确 |
| 5 | 288→288 | 解构假设：N→∞、g_YM→∞ 时 4D 理论紫外完备化为 6D A1 N=(0,2)；'t Hooft 缺陷成为与无张力弦相互作用的面缺陷 | 无漏译；「猜想」保留 |
| 6 | 416→416 | 半整数 Chern-Simons 级别 `(2n+1)/2`、n∈Z；必要性表现为 q∈Z 的规范反常；无反常条件 `q\in\IZ+\frac{{\rm N}_f}{2}` | 数值、条件、逻辑均正确 |

**本块问题**

- **一般 G3（ch06 第 69 行）**：原文 `the ground state index of the effective super quantum mechanics on the Coulomb branch`，译文「库仑分支上有效超量子力学的基态指标」。冻结表规定 SQM 为「超对称量子力学（SQM）」，全书他处亦用「冒泡超对称量子力学」「超对称量子力学」；「超量子力学」不是通行译名且与全书不统一。建议改为「库仑分支上有效超对称量子力学（SQM）的基态指标」。属术语不规范，不涉及数学，不改结论。
- 术语「费米多重态」（第 412 行）与 ch02/03/07/08 不统一（G4）。

---

### ch07（人工精查公式 14 项、长段落 6 段）

**公式抽查（14）**

| # | 原行→译行 | 抽查的式／记号 | 结果 |
|---:|---|---|---|
| 1 | 18→18 | `L_{univ}=L_{vec}+L_{hyp}+L_{FI}` | 一致 |
| 2 | 22→22 | `L_{vec}=\frac{1}{e^2}[\half(\partial_t\sigma)^2+i\bar\lambda_A\partial_t\lambda^A+\half D^2+\vert F\vert ^2]` | 一致（1/e²、各 1/2） |
| 3 | 23→23 | `L_{hyp}` 的 `\vert D_t\phi^{A,f}\vert ^2-\vert \sigma\phi^{A,f}\vert ^2-\bar\phi_{A,f}(\sigma^r)^A_{~B}M_r\phi^{B,f}` | 一致（指标 A,B、r、f） |
| 4 | 41→41 | `L_{Fermi}`：`\ihalf(\bar\eta_j(D_t+i\sigma)\eta_j+\eta_j(D_t-i\sigma)\bar\eta_j)+\vert G_j\vert ^2+{\rm m}_j[\bar\eta_j,\eta_j]` | 一致（±iσ、m_j） |
| 5 | 50→50 | 数学内标签 `{\rm Fundamental~ Hypermultiplet}` 与 `\Phi=(\phi^A,\psi_I)_\CR` | 一致；数学内英文标签按冻结纪律原样保留 |
| 6 | 110–113→110–113 | `SQMSUSY1`：`\delta v_t=-\shalf\epsilon^A\bar\lambda_A-\shalf\bar\epsilon_A\lambda^A`、`\delta\sigma=\shalf\epsilon^A\bar\lambda_A+\shalf\bar\epsilon_A\lambda^A`、`\delta\lambda^A=\cdots` | 一致（各项符号、1/2） |
| 7 | 119→119 | `SQMSUSY2`：`\delta\phi^{A,f}=-i(\epsilon^A\psi^f+\bar\epsilon^A\bar\tildepsi^f)` 及 `\delta\psi^f`、`\delta\bar\tildepsi^f` | 一致（i、±、e²） |
| 8 | 126→126 | `Q_A=\psi^f(\pi_{A,f}+\frac{i\sigma}{e^2}\bar\phi_{A,f})+\tilde\psi_f(\bar\pi_A^f-\frac{i\sigma}{e^2}\phi_A^f)-\shalf\bar\lambda_A(-ip_\sigma)+\frac{1}{\sqrt2 e^2}(\sigma^r)_A^{~B}\bar\lambda_BM_r` | 一致（i、负号、1/(√2e²)） |
| 9 | 141–143→141–143 | `m_{\Phi_1}=-{\rm Im}[\fa/\beta]+{\rm Im}[\epsilon_+/\beta]=-2a+2\epsilon`，`m_{\tilde\Phi_1}=-2a-2\epsilon` 等；`m_{\lambda^2}=4{\rm Im}[\epsilon_+/\beta]=4\epsilon` | 一致（正负号、2/4 系数） |
| 10 | 162→162 | 分量 `L_{univ}` 的 `i\bar\lambda_2(\partial_t-4i\epsilon)\lambda^2` 与所有 `(\sigma\mp a\pm\epsilon)^2` 项 | 一致（4iε、各 ±a、±ε 组合） |
| 11 | 198→198 | `H=\frac{e^2}{2}p_\sigma^2-\frac{4\epsilon}{e^2}\bar\lambda_2\lambda^2+U+H_{matter}+H_I+v_tQ_{\rm Gauge}` | 一致（负号、4/e²、v_t） |
| 12 | 252→252 | `Cvaccua`：`\CM_C=\{\sigma\in\IR,\phi_i,\tilde\phi_i=0\}\cong\IR` 及 `\CM_H` 的 `\sigma=\pm a\pm'\epsilon`、`-e^2\xi` | 一致（±、±′、负号） |
| 13 | 270–273→270–273 | 振子 `a_i=\frac{1}{\sqrt2 e}(\sqrt{\omega_i}\phi_i+\frac{ie^2\bar\pi_i}{\sqrt{\omega_i}})`，`\tilde a_i`、`a_\rho`、`\tilde a_\rho` 等 | 一致（i e²、ω 开方、下标） |
| 14 | 442→442 | 基态约束 `(H_{matter}+\epsilon Q_\epsilon+aQ_\fa+\sum_f{\rm m}_fF_f)\vert \Psi\rangle=0`，`Q_{\rm Gauge}\vert \Psi\rangle=0` | 一致 |

（另：第 277→277 行 `omegas`、289→289 行 `H_{matter}`、401→401 行 `Q_\epsilon` 亦通读核对，一致。）

**长段落对照（6）**

| 段 | 原行→译行 | 原文要点与译文摘录 | 结果 |
|---:|---|---|---|
| 1 | 9→9 | U(1) 向量多重态、两个基本超多重态、至多四个 N=(0,2) Fermi 多重态；短/长嵌入；N_f 个短基本 Fermi 多重态；译文对应完整 | 无漏译、数量正确 |
| 2 | 151→151 | 质量破缺至 N=2；Witten 指标全纯依赖质量；取实正 `a>\epsilon` 后解析延拓；脚注 `for the case of mass parameters and when \epsilon>a` 的语义不全照译 | 原歧义保留，未擅补，未改数学 |
| 3 | 257→257 | 希格斯分支为四个点的无交并，由 `(\pm,\pm')` 的 4 种选择给出；译文「由 4 个点的无交并给出……`(\pm,\pm')` 的 4 种不同选择」 | 数量、对应正确 |
| 4 | 326→326 | 快场为物质场、慢场为向量多重态场（N=2* 时慢场含伴随值扭曲超多重态）；最小化 `H_{matter}` 与 U 且满足 `Q_{\rm Gauge}\vert \Psi\rangle=0` | 无漏译、角色未颠倒 |
| 5 | 453→453 | 「只有 N_f=4 的情形以及 N=2* 理论才有解」；零能条件分段式见公式 | 无漏译、量词正确 |
| 6 | 477→477 | 「显然，当 N_f=0,1,2,3 时，这些方程无解」 | 数值范围正确 |

**本块问题**

- **一般 G2（ch07 第 205、212、296、310、376 行，共 5 处）**：连接公式/段落的英文 `and` 原样残留未译。逐行证据：
  - 第 205 行：`and`（在 `U` 与 `H_{matter}` 两式之间；上文为「其中」，应译「以及」）；
  - 第 212 行：`and`（在 `H_{matter}` 与下一式之间，上文第 216 行已译「其中」）；
  - 第 296 行：`and`（在 `H_{matter}` 显示式后，下一段为 `Q_{\rm Gauge}`）；
  - 第 310 行：`and`（在 `H_{theory}` 后、`Q_{theory}` 公式前）；
  - 第 376 行：`and`（在 `E_{theory}` 后、`Q_{theory}` 公式前）。
  建议分别改为「以及」「并且」等中文连接词。仅为连接词漏译，不影响任何公式或数学含义；但属于可见英文残留，应顺手修掉。
- 数学内标签 `{\rm Fundamental~ Hypermultiplet}`（第 50 行）按冻结纪律「原文数学内英文保持原样」保留，不列为问题；若 Lead 另定数学内标签可译，则需单独统一处理。
- 术语「Fermi 多重态」与 ch04–06 不统一（G4）。

---

### ch08（人工精查公式 14 项、长段落 6 段）

**公式抽查（14）**

| # | 原行→译行 | 抽查的式／记号 | 结果 |
|---:|---|---|---|
| 1 | 21→21 | `Q_{\rm eff,A}=-\frac{\langle\psi_{\rm fast}\vert Q_A\vert \psi_{\rm fast}\rangle}{\langle\psi_{\rm fast}\vert \psi_{\rm fast}\rangle}=-\langle Q_A\rangle` | 一致 |
| 2 | 38→38 | `Q_{\rm eff,A}=\frac{e}{\sqrt2}(-i\langle p_\sigma\rangle\delta_A^{~B}-\frac{1}{e^2}\langle D\rangle(\sigma^3)^{~B}_A)\bar\lambda_B` 与 `\bar Q^A_{\rm eff}` 的 `+i` | 一致（正负号、下标） |
| 3 | 43→43 | `\langle p_\sigma\rangle=-i\partial_\sigma+\ihalf\sum_\pm(\frac{1}{\sigma\pm a+\epsilon}+\frac{1}{\sigma\pm a-\epsilon})` | 一致 |
| 4 | 44→44 | `\langle D\rangle=-e^2\xi+\frac{e^2}{2}\sum_i(\frac{1}{\omega_i}-\frac{1}{\tilde\omega_i})` | 一致（−e²ξ） |
| 5 | 48–62→48–62 | `Q_{\rm eff,1}`、`Q_{\rm eff,2}` 的分段式（各 ±a、±ε、±ξ 符号） | 一致 |
| 6 | 69–70→69–70 | `realQ`：`\CQ_1=Q_{\rm eff,1}+\bar Q^1_{\rm eff}`、`\CQ_2=-i(Q_{\rm eff,1}-\bar Q^1_{\rm eff})` 及 `\CQ_3,\CQ_4` | 一致 |
| 7 | 87–91→87–91 | `\bar Q^1_{\rm eff}=\frac{e}{\sqrt2}\lambda^1\begin{cases}\partial_\sigma-\frac{1}{\sigma+a+\epsilon}-\cdots+\xi\end{cases}` | 一致（∂、负号、ξ） |
| 8 | 103→103 | `H_{\rm eff}=\frac{e^2\langle p_\sigma\rangle^2}{2}+\langle D\rangle^2+\partial_\sigma\langle D\rangle[\lambda^1,\bar\lambda_1]` | 一致 |
| 9 | 120–123→120–123 | `Q1BPS` 的 `\vert \psi_{SUSY}\rangle` 四组 `\tilde\omega_1\tilde\omega_2e^{\xi\sigma}`、`\omega_1\omega_2e^{-\xi\sigma}` 及 `\bar\lambda_1\bar\lambda_2` | 一致（交换 ω 与 tilde、指数符号） |
| 10 | 149→149 | `q_\epsilon=n_3-\barn_3-\tilden_3+\bar\tilden_3`，`q_{\rm m}=2m(m_3-\tildem_3)+m(n_3-\barn_3+\tilden_3-\bar\tilden_3)` | 一致（各 ±、系数 2） |
| 11 | 166→166 | `H_{mass}=-4\epsilon\bar\lambda_2\lambda^2\mp e^2\sum_i(\frac{1}{\omega_i^2}-\frac{1}{\tilde\omega_i^2})[\lambda^1,\bar\lambda_1]` | 一致（∓、平方） |
| 12 | 217→217 | `\CQ=\frac{e}{\sqrt2}\begin{pmatrix}0&D_\sigma+A(\sigma)\\-D_\sigma+A(\sigma)&0\end{pmatrix}` | 一致（−Dσ+Aσ） |
| 13 | 221→221 | `A(\sigma)=\frac{1}{\vert \sigma+a+\epsilon\vert }+\frac{1}{\vert \sigma-a+\epsilon\vert }-\frac{1}{\vert \sigma+a-\epsilon\vert }-\frac{1}{\vert \sigma-a-\epsilon\vert }+\xi` | 一致（四个绝对值的正负号） |
| 14 | 341→341 | `I_{asymp}=e^{-\sum_fm_f-2\epsilon}+e^{\sum_fm_f+2\epsilon}=2\cosh(\sum_fm_f+2\epsilon)`（ξ>0）及 ξ<0 支 | 一致（指数符号、双曲函数） |

（另：350→350 行 `L_{Wilson}=-q(v_t+\sigma)`、69→69 行实超荷构造、198→198 行 `H` 中 `-4\epsilon/e^2` 等均核对一致。）

**长段落对照（6）**

| 段 | 原行→译行 | 原文要点与译文摘录 | 结果 |
|---:|---|---|---|
| 1 | 162→162 | 费米真空按费米最低能态定义；`bosonic Fermi vacuum` 为原文特殊表述；译文「玻色型 Fermi 真空应相对于费米子的最低能量态来定义……费米子数只依赖于那些不成对称对出现的向量多重态费米子」 | 照原文语义，未擅改；原表述疑点见 ch08 handoff |
| 2 | 197→197 | 实超荷在半无限区间「实际上并非自伴」，因分部积分有边界项；限制 Hilbert 空间使 CQ₁ Hermitian；译文「实际上并非自伴的……只需施加……为 Hermitian 的条件便已足够」 | 无漏译、逻辑正确 |
| 3 | 237→237 | 对 Hilbert 空间施加超过 10 种限制；在 `σ=a+ε` 与 `σ=-a-ε` 施加相同条件；只选纯 I 型或纯 II 型；译文完整 | 数量、两个端点正确 |
| 4 | 257–258→257–258 | 在对称且纯 I/II 型假设下唯一使 `I_{asymp}=Z_{mono}^{(extra)}`；其他选择则不等；提出「这一方面仍需改进」 | 条件、唯一性、保留语气均正确 |
| 5 | 270→270 | 随 ξ 符号发生穿墙；ξ→0 趋近边缘稳定墙，贡献态按 1/ξ 发散、在 ξ=0 不可归一化；增大 $\vert\xi\vert$ 时另一态从无穷远进入；译文「会随 ξ 的符号发生穿墙」「按 1/ξ 趋于无穷」「从无穷远处进入」 | 方向、发散率 1/ξ 正确；「穿墙」合冻结表 |
| 6 | 389→389 | 费米子数始终为偶数，因为 Fermi 多重态质量项符号由 σ 的符号决定；依赖极限 σ≫m_f；译文对应完整 | 无漏译，因果关系正确 |

**本块问题**：未发现新引入的数学错误、漏译或误译。术语「Fermi 多重态」（第 162、389 行）与 ch04–06 不统一（G4）。标题中 Hermitian 系按该块 handoff 的约定保留拉丁，未列问题。

---

## 3. 跨块术语一致性与待裁定项（一般／建议）

| 编号 | 级别 | 位置与原文 | 译文现状 | 说明与建议 |
|---|---|---|---|---|
| G3 | 一般 | ch06 L69 `effective super quantum mechanics` | 「有效超量子力学」 | 与冻结表 SQM=超对称量子力学及全书他处不一致；建议「有效超对称量子力学（SQM）」。非数学错误。 |
| G4 | 一般 | `Fermi multiplet(s)` / `Fermi-multiplet` 全八块 | ch02 L229/270/284/285/328、ch03 L139/146/157/277/331/343/347/351、ch07 多处、ch08 L162/389 用「Fermi 多重态」；ch04 L433、ch05 L306、ch06 L412 用「费米多重态」 | 同一术语两种写法。冻结纪律主张人名保留拉丁，且多数块用「Fermi 多重态」；建议统一为「Fermi 多重态」，或在 Lead 裁定后全文替换其中一种。属术语统一问题，不误数学。 |
| A1 | 建议 | ch01 L38/64 `world volume` →「世界体积」；ch02 L217/220/223/226/229 →「世界体」 | 两种译法 | 均非错译；「世界体积」更完整通行，建议统一。冻结表未收。 |
| A2 | 建议 | ch02 L368 `simply laced gauge groups` →「单边（simply laced）」 | 仅此一处 | 「单边」非通行中文物理术语（常见「单链」等），ch02 handoff 已提请 Lead 按库内惯例统一；首次括注英文降低了误读风险，未改数学。 |
| A3 | 建议 | ch06 L98/154/158/216/221 `minimal / next to minimal` →「极小／次极小」；ch01 L64/148、ch02、ch04、ch05 他处多作「最小」「带最小荷」 | 「最小」与「极小」并存 | 语义无实质冲突；建议统一（如统一「最小／次最小」或「极小／次极小」）。冻结表未收。 |

---

## 4. ch04 handoff 所列原文疑点的回核（均非译文新引入）

回查 `工程文件/work/arxiv_src/WCinSQM_Submission.tex`（原始 arXiv LaTeX）与摘录 `excerpts/ch04.tex`，并与译文逐处比对：

| 项目 | 原文摘录与原始 arXiv TeX | 译文 | 结论 |
|---|---|---|---|
| erf 项正负号 | 摘录 ch04 L100/L102（`boundary1` 及其展开）用 `c(\eta)-{\rm erf}(\sqrt{\pi\beta}e\xi)`；随后 `\lim_{\beta\to\infty}Z_{bnd}` 的代入式 L297 却用 `c(\eta)+{\rm erf}(\cdots)`；L308 的极限又回到 `c(\eta)-{\rm erf}(\cdots)`。原始 TeX 第 1724/1726、1921、1932 行原文即分别为 `-`、`+`、`-` | 译 L100/L102 为 `-`、L284 为 `+`、L295 为 `-`，公式字符串逐字未改 | **原文已有符号不一致**，译文照录，未新引入、未擅改 |
| erfc/erf 定义 | 摘录 ch04 L104 `and erfc$^+(x)$ is the error function`，紧跟 L106 定义的是 `{\rm erf}(x)`；原始 TeX 第 1728 行同 | 译 L104 保留 `erfc$^+(x)$` 与「误差函数（error function）」，L106 保留 `{\rm erf}(x)` 定义 | **原文已有名称不一致**，译文保留原貌 |
| simple root / positive root | 摘录 L338 `there exists a simple root \alpha\in\Phi^+`，L339、L344 又写 `some positive root \alpha\in\Phi^+`；原始 TeX 第 1962、1963、1965 行同 | 译 L325「单根」、L326/L331「正根」，分别对应原文，未统一 | **原文已有用词不一致**，不是译文误改 |
| `Z_{det}^{(kin)}` | 摘录 L339 底本写 `$Z_{det}^{(kin)}$`，而同段上下式均用 `Z_{int}^{(kin)}`；原始 TeX 第 1963 行确为 `Z_{det}^{(kin)}` | 译 L326 保留 `Z_{det}^{(kin)}` | **原文已有疑似笔误**，译文照录 |
| 重复句 | 摘录 L331–L332 连续两行 `the contour integral is of the form` 重复；原始 TeX 第 1955–1956 行同 | 译 L318–L319 保留两次「围道积分具有如下形式」 | **原文已有重复句**，译文同步保留，非漏/重译事故 |
| 两处语法补足 | 摘录 L165 `the path integral to` 缺谓语；L181 `contributions to the Witten due to` 缺 `index` | 译 L165「路径积分约化为」、L181「对 Witten 指标给出非抵消贡献」按上下文补足；未动任何公式、引用或结论 | 属语法性补足，不是数学改写 |

**小结**：ch04 handoff 的疑点清单经原始 TeX 核实，均为**原文已有**；译文两处 erf 符号公式与原文逐字符一致，没有把不一致「修掉」，也没有新造不一致。ch04 不因此产生任何必须修项；若出版时需要处理，应由 Lead 决定是否以译注说明原文疑点，而非擅改公式。

---

## 5. 排版／编译层面的明显内容问题

- 本次未运行 xelatex、未重编译；不评价 styling、字体、断行或既有 22 个 Overfull hbox 的具体分配。
- 从源译文语法与内容看，**未发现译文新增的明显内容溢出或丢失**：所有 339 个显示公式、1572 个行内数学段、环境与引用完整。
- 唯一会造成「内容丢失／不完整」的是上面列出的漏译：ch03 第 118 行整句、第 131 行定义分句、第 384 行子节标题，以及 ch07 五个 `and`。它们不破坏编译，但属于源译文内容缺失。
- 公式内 `{\rm ...}` 英文标签（如 ch07 L50）与长英文首现括注（如 ch05 L105）仍可正常断行/排版，未发现会挤掉内容的情况；按题意不列为问题。

---

## 6. 必须修的严重问题清单

| 编号 | 块／行 | 问题 | 必须动作 |
|---|---|---|---|
| **S1** | **ch03 第 118 行**（底本 L118；位于上一行物理诠释段之后、Witten 指标段之前） | **整句未译**：`This leads to the interpretation of the  integral in \eqref{charint} as  the localized path integral of the bubbling SQM.` | 译成中文，保留 `\eqref{charint}` 键；建议：「这引出了如下诠释：\eqref{charint} 中的积分就是冒泡 SQM 的局部化路径积分。」 |
| **S2** | **ch03 第 131 行**（底本 L131；承接 L130 脚注后的定义分句） | **定义分句未译**：`} and $F$ is the set of conserved flavor charges.` | 译出并保持脚注闭合与 `$F$` 原样；建议：「……详见 \cite{Tong:2014yna}。} 而 $F$ 是守恒味荷的集合。」 |

**没有其他必须修的严重数学／漏段／术语错误。** 以上两项均为「英文整句/分句残留」，不是公式改动；但属于内容漏译，必须在交付前修复。其余 G1–G4、A1–A3 见第 2、3 节，其中 G1（标题「Regularization」）、G2（五个 `and`）、G3（超量子力学）建议在交付前一并处理，是否定性为「必须修」可由 Lead 按交付口径决定。

---

## 7. 问题计数汇总

| 块 | 人工精查公式 | 人工对照长段落 | 严重 | 一般 | 建议（含跨块） |
|---|---:|---:|---:|---:|---|
| ch01 | 12 | 4 | 0 | 0 | 涉及 A1、A3 |
| ch02 | 12 | 5 | 0 | 0（G4 为跨块统一问题） | A1、A2 |
| ch03 | 12 | 6 | **2**（S1、S2） | 1（G1；另涉及 G4） | — |
| ch04 | 12 | 6 | 0 | 0（另涉及 G4） | — |
| ch05 | 14 | 6 | 0 | 0（另涉及 G4） | — |
| ch06 | 14 | 6 | 0 | 1（G3；另涉及 G4） | A3 |
| ch07 | 14 | 6 | 0 | 1（G2，含 5 处；另涉及 G4） | — |
| ch08 | 14 | 6 | 0 | 0（另涉及 G4） | — |

- **严重 2 项**：S1、S2（均在 ch03，均为漏译）。
- **一般 4 项**：G1（ch03 标题未译）、G2（ch07 五处 `and`）、G3（ch06「超量子力学」）、G4（Fermi／费米多重态不统一，跨多块）。
- **建议 3 项**：A1（世界体积／世界体）、A2（simply laced「单边」）、A3（最小／极小）。
- **译文新引入的数学公式错误：0 项。** ch04 erf 正负号、erfc/erf、simple/positive root、`Z_{det}^{(kin)}`、重复句：全部原文已有，非译文新引入。

（报告完。审校代理：qa220；仅写入本文件。）

---

## 8. 复审后状态（Lead 修复后定点核对）

复审范围：仅核对 Lead 通知的修复位置（ch01–ch08 当前 `源码/chunks/*.tex`）；未修改任何译文，未重跑全量公式脚本，未重新编译。前文 S1–S2、G1–G4、A1–A3 为初次提交时的发现，保留作审校记录；当前状态如下。

| 编号 | 初次发现 | 修复后定点核对（译文当前行号） | 状态 |
|---|---|---|---|
| S1 | ch03 L118 整句未译 | ch03 L118 现为「这将导致把 \eqref{charint} 中的积分诠释为冒泡 SQM 的局部化路径积分。」；原英文整句已消失，`\eqref{charint}` 键保留。全文去注释计数 `This leads to the interpretation` = 0。 | **已关闭** |
| S2 | ch03 L131 定义分句未译 | ch03 L131 现为「}，而 $F$ 是守恒的味荷之集合。」；脚注闭合与 `$F$` 保留，语义完整；原 `conserved flavor charges` 英文残留计数 = 0。 | **已关闭** |
| G1 | ch03 L384 子节标题未译 | ch03 L384 现为 `\subsubsection{正则化}`；去注释 `Regularization` 计数 = 0。 | **已关闭** |
| G2 | ch07 5 处连接词 `and` 未译 | ch07 L205、L212、L296、L310、L376 现均为「以及」；逐行检测 `\band\b` 均为 False。 | **已关闭**（5 处均核） |
| G3 | ch06 L69「有效超量子力学」术语不规范 | ch06 L69 现为「……恰好由库仑分支上有效超对称量子力学的基态指标 ($I_{asymp})$ 重现：」；去注释「超量子力学」计数 = 0（「超对称量子力学」为其子串，已单独核对）。 | **已关闭** |
| G4 | 「Fermi 多重态／费米多重态」跨块不统一 | 去注释「费米多重态」全八块计数 = 0；现统一为「Fermi 多重态」：ch02 L229/270/284/285/328、ch03 L139/146/157/277/331/343/347/351、ch04 L433「基本 Fermi 多重态」、ch05 L306「解耦的Fermi 多重态」、ch06 L412「基本 Fermi 多重态」、ch07 各处、ch08 L162/389 均为「Fermi 多重态」。 | **已关闭**（术语统一；ch05 L306「的Fermi」缺一空格，纯排版小疵，不影响术语核对） |
| A1 | 世界体积／世界体不统一 | 去注释「世界体积」计数 = 0、「世界面」计数 = 0；ch01 L38/L64 与 ch02 L217/220/223/226/229 现统一为「世界体」（ch01 2 次、ch02 6 次）。 | **已关闭** |
| A2 | ch02「单边（simply laced）」待统一 | ch02 L368 现为「……半单且单链（simply laced）的」；去注释「单边」计数 = 0、「单链」= 1。 | **已关闭** |
| A3 | minimal「最小／极小」不统一 | 初次报告所记并存仍存在：「极小」见 ch03（2 次，其中 L34 为 minimal）、ch06（5 次）；「最小」见 ch01、ch02、ch04、ch05、ch07 等。按 Lead 意见保留为术语建议，非数学／内容错误，不阻塞交付。 | **保留为术语建议（开放）** |

**复审结论**：S1、S2、G1、G2（5 处）、G3、G4 全部确认修复；A1、A2 确认已统一；A3 按要求保留为术语建议。初报的两项严重漏译已消除，当前前八块**无必须修的严重问题**，仅余 A3 这一非阻塞术语统一建议。原第 1 节全量复核记录仍然有效；本次为定点人工核对，未重新执行全量字符串比对或 xelatex。

（复审完。审校代理：qa220。）

