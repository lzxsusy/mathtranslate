# SY02-226《半经典框架 BPS 态》ch01–ch07 独立语义审校报告

- 审校范围：`源码/chunks/ch01.tex`–`ch07.tex`，逐段对照 `工程文件/work/excerpts/ch01.tex`–`ch07.tex`，并核对 `工程文件/BRIEF.md`、`工程文件/work/术语冻结.md` 及 ch01–ch07 交接记录。
- 审校方式：只读。以段落/句群对齐为主，重点检查漏译、增译、截断、否定与限定、逻辑关系、术语一致性、文本宏内说明及关键公式。另参考已有机械对账结果，仅作定位辅助，不重复罗列计数。
- 写入边界：本次只新建本报告；未修改任何译文、handoff、共享表或成品，未使用 git，未联网。

## 一、总览

| 等级 | 含义 | 数量 |
|---|---|---:|
| S | 数学/内容错误或漏译，阻断交付 | 0 |
| G | 影响理解的误译或术语冲突，应回改 | 1 |
| A | 非阻断的术语统一、表达消歧或编辑建议 | 6 |
| 合计 | 译文问题 | 7 |

另有 **源内数学疑点 1 项**（R-01），译文为忠实照录，不计入上表，也不作为译手缺陷。

**总体判断：** ch01–ch07 自然语言译述完整，未发现整句、整段、脚注或尾句漏译，未发现增译作者没有的数学断言；主要数学公式、否定、存在量词、范围限定与物理逻辑均保持。唯一应实质回改的是 ch06 把 Abelian/non-Abelian 写成“Abel/非 Abel”，与全稿“阿贝尔/非阿贝尔”冲突。其余均为非阻断建议。公式抽查与逐块通过项见后文。

---

## 二、问题清单

### G-01　ch06 仍以拉丁文“Abel/非 Abel”翻译 Abelian/non-Abelian，形成全稿术语冲突

- **位置：** `源码/chunks/ch06.tex:5,65,67,71`（共 6 处）。
- **原文证据：**
  - 摘录 `ch06.tex:6`：`where $F^I$ are the Abelian fieldstrengths appearing in the component expansion of \eqref{lel}.`
  - 摘录 `ch06.tex:88`：`the Abelian fieldstrengths $F^I$ are identified with the Cartan components of the non-Abelian fieldstrength $F$ ...`
  - 摘录 `ch06.tex:90`：`we can construct a set of ``Abelian'' charges`；`can be related by (non-Abelian) gauge transformations.`
  - 摘录 `ch06.tex:94`：`the massive non-Abelian fields that smooth out the monopole configuration at short distances have been integrated out.`
- **译文证据：**
  - `ch06.tex:5`：“……分量展开中的 **Abel 场强**。”
  - `ch06.tex:65`：“于是，**Abel 场强** $F^I$ 等同于**非 Abel 场强** $F$ 沿单余根的 Cartan 分量……”
  - `ch06.tex:67`：“……构造一组“**Abel**”荷……”；“……可以通过（**非 Abel**）规范变换相互联系。”
  - `ch06.tex:71`：“……在短距离上抹平单极子构型的有质量**非 Abel 场**已被积掉。”
- **问题类型：** G，术语冲突／局部未译。`Abelian` 是形容词，不是人名署名式保留；同一项目前文一律作“阿贝尔/非阿贝尔”：`ch01.tex:7`“阿贝尔规范理论”、`ch01.tex:19`“非阿贝尔场”、`ch03.tex:3,111`“非阿贝尔”“阿贝尔李代数”、`ch05.tex:57`“阿贝尔磁场与电场”。ch06 突然改用英文 Abel，既破坏项目既定译法的跨块一致性，也使不熟悉这一英文写法的读者误以为是另一个术语。
- **建议改法：** 仅改自然语言，不动公式、宏或标签。六处依次改为：`:5`“阿贝尔场强”；`:65`“阿贝尔场强”“非阿贝尔场强”；`:67`“‘阿贝尔’荷”“（非阿贝尔）规范变换”（引号按中文规范酌定）；`:71`“有质量非阿贝尔场”。建议制作术语表时补记 `Abelian / non-Abelian → 阿贝尔 / 非阿贝尔`。

### A-01　ch03 公式内 `\textrm{fermi}` 未像 ch05 一样汉化

- **位置：** `源码/chunks/ch03.tex:12`。
- **原文证据：** 摘录 `ch03.tex:17`：`&~ + \textrm{fermi}~,`。
- **译文证据：** `ch03.tex:12` 原样保留 `\textrm{fermi}`。同一工程 `ch05.tex:30` 已将同源 `\textrm{fermi}` 译为 `\textrm{费米项}`。
- **问题类型：** A，文本宏内可译说明残留／跨块不一致；不涉及数学符号或公式意义，属非阻断编辑项。
- **建议改法：** 改为 `\textrm{费米项}`，与 ch05 一致；不要改动周围的加号、环境或标签。

### A-02　ch05:8“电荷–磁荷格”与本块后文“电磁电荷格”不一致，且易被误读为两类“电荷”

- **位置：** `源码/chunks/ch05.tex:8`。
- **原文证据：** 摘录 `ch05.tex:8`：`there is a lattice $\Gamma_{u} \cong \mathbb{Z}^{2r}$ of electric and magnetic charges`。
- **译文证据：** `ch05.tex:8`：“都有一个**电荷–磁荷格** $\Gamma_{u}\cong\mathbb{Z}^{2r}$”；而 `ch05.tex:24` 对同一 $\Gamma_u$ 作“电磁电荷格”。`ch05.tex:57` 另用“阿贝尔磁场与电场”。
- **问题类型：** A，非阻断术语一致性问题；读者可由公式对象辨认，不构成数学错误。
- **建议改法：** 改为“由电荷与磁荷生成的格”或统一作“电磁电荷格”；避免“电荷–磁荷”把总称“电荷”误当其中一支。

### A-03　ch03 与 ch05 对同一个 `transition function` 分别译作“过渡函数”“转移函数”

- **位置：** `源码/chunks/ch03.tex:68`、`源码/chunks/ch05.tex:69`。
- **原文证据：** 摘录 `ch03.tex:94`：`single-valuedness of the transition function, $\exp(P_n\upphi_n)$`；摘录 `ch05.tex:70`：`Single-valuedness of the transition function for the $U(1)^r$-bundle`。
- **译文证据：** `ch03.tex:68`：“于是**过渡函数** $\exp(P_n\upphi_n)$……的单值性……”；`ch05.tex:69`：“……其**转移函数**的单值性意味着……”。
- **问题类型：** A，非阻断译名不统一；两种中文说法均通行，不影响此处推导。
- **建议改法：** 全稿择一统一（如统一为“转移函数”或统一为“过渡函数”）；本项只涉及自然语言，不涉及 $\exp(P_n\upphi_n)$ 或丛的数学内容。

### A-04　ch07 的“辛 Majorana--Weyl 旋量”与 ch04 已定候选译名“辛–Majorana–Weyl 旋量”写法不一

- **位置：** `源码/chunks/ch07.tex:52,58,70`；对照 `源码/chunks/ch04.tex:30`。
- **原文证据：** 摘录 `ch04.tex:30`：`\emph{symplectic-Majorana--Weyl spinor}`；摘录 `ch07.tex:52`：`an arbitrary symplectic Majorana--Weyl spinor`（源文此处本即少一个连字符）。
- **译文证据：** `ch04.tex:30`：“\emph{辛–Majorana–Weyl 旋量}”；`ch07.tex:52`：“任意**辛 Majorana--Weyl** 旋量”，`:58`“**辛 Majorana--Weyl** 条件”，`:70` 同。
- **问题类型：** A，非阻断的术语书写统一；源文拼法有差异，译文跟随源文，数学含义无变化。
- **建议改法：** 中文正文统一用 ch04 的候选定名“辛–Majorana–Weyl 旋量”；是否保留源文连字符差异可由 Lead 在术语表统一裁定。

### A-05　“two-derivative action/form”译作“两阶导数作用量/形式”，易与真正的二阶导数混淆

- **位置：** `源码/chunks/ch05.tex:26`（两处）、`ch05.tex:100`、`源码/chunks/ch06.tex:71`。
- **原文证据：** 摘录 `ch05.tex:27`：`the leading two derivative form of the low energy effective action`、`The two derivative action for the chiral multiplets`；摘录 `ch05.tex:101`：`the quantum-exact two derivative effective action`；摘录 `ch06.tex:94`：`the two derivative effective action \eqref{lel} is valid`。
- **译文证据：** `ch05.tex:26`：“低能有效作用量的领头**两阶导数**形式”“手征多重态的**两阶导数**作用量”；`ch05.tex:100`：“量子精确**两阶导数**有效作用量”；`ch06.tex:71`：“使得**两阶导数**有效作用量 \eqref{lel} 有效”。同一段 `ch05.tex:26` 另有“用 $\FF$ 的**二阶导数**确定……动能项”，原意是普通的二阶偏导，二者容易混读。
- **问题类型：** A，非阻断术语精确性/可读性建议；公式及物理含义未译错。
- **建议改法：** 对 derivative counting 的 `two-derivative` 用“两导数（阶）作用量/形式”或“含至多二阶导数的有效作用量”；保留真正指 $\partial^2\FF$ 的“二阶导数”。

### A-06　ch06:73“红外缺陷的这种简并”可能被读成能量简并，原语境是同一 UV 缺陷对应多个 IR 描述

- **位置：** `源码/chunks/ch06.tex:73`。
- **原文证据：** 摘录 `ch06.tex:92`：`a single UV defect can correspond to a number of different IR defects`；摘录 `ch06.tex:96`：`one might expect that the proliferation of IR defects is related to the existence of framed BPS states`；`Does the possibility of these states binding ... likewise encode this degeneracy of IR defects?`
- **译文证据：** `ch06.tex:69` 已准确译出“单个紫外缺陷可以对应于若干不同的红外缺陷”；`:73` 句末作“是否也同样编码了红外缺陷的这种**简并**？”
- **问题类型：** A，非阻断的词义消歧。这里 `degeneracy` 回指前述“一个 UV 缺陷的多种 IR 缺陷实现”的多重性，并非同能级简并；上下文足以部分消歧，但“简并”在量子物理中容易触发能量简并的联想。
- **建议改法：** 改为“红外缺陷的这种多重性（实现不唯一）”或“一个紫外缺陷对应多个红外缺陷的这种多重描述”，不改变句子的反问语气。

---

## 三、源内数学疑点（不计译文缺陷）

### R-01　时间动能项在 HSW、HSWd1、HSWd2 之间的复共轭横线不一致

- **位置：** `源码/chunks/ch05.tex:74`、`源码/chunks/ch06.tex:41,50`；对应摘录 `ch05.tex:75`、`ch06.tex:55,68`。ch06 交接记录已标出 HSWd2；此处补充同串的 HSW 亦有相同现象。
- **原文证据：**
  - 摘录 `ch05.tex:75`（`HSW`）：`\left\{ \pd_0 a^I \pd_0 a^J + \pd_i a^I \pd^i \bar{a}^J + \cdots \right\}`；
  - 摘录 `ch06.tex:55`（`HSWd1`）：`\left\{ \pd_0 a^I \pd_0 \bar{a}^J + \pd_i a^I \pd^i \bar{a}^J + \cdots \right\}`；
  - 摘录 `ch06.tex:68`（`HSWd2`）：`\left\{ \pd_0 a^I \pd_0 a^J + \pd_i a^I \pd^i \bar{a}^J + \cdots \right\}`。
- **译文证据：** `ch05.tex:74`、`ch06.tex:41`、`ch06.tex:50` 分别原样保留以上三种写法；`ch06.tex:55` 的 `HIR` 又用 `||\pd_0 a||^2`，而 `ch05.tex:84` 定义 `||x||^2 \equiv \Im(\tau_{IJ}) x^I x^J` 未含复共轭。已核对作者工作底本 `MRVframedP3v2.tex` 第 764、854、867 行，原文即是如此，并非摘录、译文或宏处理引入。
- **问题类型：** 源内公式一致性疑点，**不是译手错误，不计 S/G/A**。在无缺陷的 `HSWd1` 中时间动能写成混合的 $a^I$ 与 $\bar a^J$，而相邻的 `HSW`、加入缺陷后的 `HSWd2` 丢掉第二因子的横线；`HIR` 的平方范数记号也受同一约定影响。是否应把后两处第二因子理解为 $\bar a^J$（并统一实部/反全纯约定），需作者原意或勘误确认。
- **建议：** 维持译文对底本的忠实照录；由 Lead 决定是作源文勘误（若确认，则统一为 `\pd_0 a^I \pd_0 \bar{a}^J` 并同步核对 `HIR` 的范数约定），还是保留原式并加最小限度的校勘说明。本报告不把此源内问题推给译手，也不据此改任何公式。

---

## 四、数学保真抽查与通过项

### 4.1 关键公式抽样（逐 token 核对）

以下均核对源/译的符号、上下标、正负号、共轭、因子与指标次序；结论为一致：

- ch03 `Trdef`、`rootdecomp`、`cochar`：$\Tr(T^1T^2):=-\frac{1}{2h^\vee}\tr(\ad(T^1)\ad(T^2))$、根分解的直和项与 $\mathbb{Z}$ 格定义均照录。
- ch04 `QRT`、`RTalgzeta`、`findex` 前的代数及两条 BPS 界：$Q_{\alpha}^{A}$ 与 $\Qbar^{\dot\alpha A}$ 的系数 $\tfrac12\zeta^{\mp\half}$、$\RR$/$\TT$ 反对易子中 $M\pm\Re(\zeta^{-1}Z)$ 的符号均保留；有/无缺陷时保留的生成元及 $\zeta_{\rm van}=-Z/|Z|$ 的判断与译文一致。
- ch05 `ZSW`、`HSW`、`IRsusy`：$Z_\gamma=\gamma_{\rm m}^I a_{\mathrm D,I}+\gamma_{{\rm e},I}a^I$、$G_I=-(\Im\tau_{IJ}\star F^J+\Re\tau_{IJ}F^J)$、一阶方程中 $E_i+iB_i-\partial_i(\zeta^{-1}a)$ 的符号与共轭均未改。
- ch06 `SIRbndry`、`HSWd1`、`HSWd2`、`EIRdyon`：边界作用量的 $1/(2\pi)$、$\Re[\zeta^{-1}(F^I a_{\mathrm D,I}+G_Ia^I)]$ 与 $-\half q_I A_0^I$、边界哈密顿量的整体负号、能量 $-\Re[\zeta^{-1}Z_{\gamma_{\rm def}}]$ 均一致；R-01 所列横线差异来自源文。
- ch07 `fPSC`、`Fgenfun`、`PSC`、BPS 指标式：$(-1)^{2J^3}(-y)^{2(J^3+I^3)}$、$y^{2J^3}(-y)^{2I^3}$、$X_\gamma X_{\gamma'}=y^{\llangle\gamma,\gamma'\rrangle}X_{\gamma+\gamma'}$、$(y-y^{-1})\Omega$ 及 $(2J^3)^2$ 的系数均一致；正文对 $y=-1$ 约化为指标的陈述正确。

### 4.2 通过项简记

| 块 | 核对结论 |
|---|---|
| ch01 | 引言全译；带框/「原味」/穿墙/核心–halo/保护自旋等冻结译名落实；长表示上 PSC 为零、无奇异态猜想的证明范围、“已证明/已推广/最近论证”的层次保留；两条脚注完整；无 S/G/A。 |
| ch02 | §1.1–§1.2 全译；半经典构造、单圈修正必要性、Dirac/超荷算符修正猜想、$X_\infty,\YY_\infty$、$\gamma\in\Gamma$、平移副本与 $\mathbb{Z}_L$ 等段逻辑无倒置；末尾“两个光滑单极子在奇点存在时”的尾句已译出；无 S/G/A。 |
| ch03 | §2–§2.1 全译；作用量、根与余根、$\zeta$ 型缺陷、边界条件、变分相容性、Witten 效应、$\theta_0$ 周期性与单值变换的限定均保留；两条脚注完整；仅 A-01。 |
| ch04 | §2.2 全译；短/长表示、有/无缺陷的 $\RR/\TT$ 代数、原味界与带框界、粒子/反粒子对应、束缚能与大半径近似的适用范围均准确；仅 A-04 的书写统一。 |
| ch05 | §2.3 全译；$Z_\gamma$ 线性与运动学禁戒、边缘稳定墙三个条件、对偶标架与特殊坐标、磁通量／Noether 荷与 Dirac 量子化、Bogomolny 平方与红外奇点局限均准确；仅 A-02、A-03、A-05，另有 R-01 源疑点。 |
| ch06 | §2.4 全译；红外缺陷荷与局域性、自对偶约束、边界项变分的不对称处理、Legendre 变换边界项、Bogomolny 相消、UV 缺陷对应多个 IR 描述等论证完整；有 G-01、A-05、A-06，另有 R-01 源疑点。 |
| ch07 | §2.5 全译；主齐性空间、带框指标与 PSC、生成函数乘法、扭对角子群与 $R_\kappa$、vanilla 的两个半超多重态因子、$y=\pm1$ 的特殊化、无奇异态猜想的经验动机与适用理论类均准确；两条脚注及四元数说明完整；仅 A-04 的书写统一。 |

### 4.3 其余复核说明

- 作者英文笔误（如 `Bolgolomny`、`it is has`、`As similar`、`nondegenarate`、`the $\sigma^r$ the Pauli matrices`）均属非数学拼写/语法笔误，译文按显然语义处理并在相应 handoff 留痕，没有借此改写数学内容；不计漏译或擅改。
- 除 R-01 外，未发现因翻译造成的符号、上下标、共轭、因子、指标或引用键偏移；未发现公式内说明被改成语义不同的物理量。G-01 与各项 A 均可在不改动任何公式环境、标签和交叉引用的前提下回改。
