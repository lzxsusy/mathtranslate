# SY02-226《半经典框架 BPS 态》独立语义审校报告：ch48–ch51

- 审校对象：`工程文件/work/excerpts/ch48.tex`–`ch51.tex`（源）与 `源码/chunks/ch48.tex`–`ch51.tex`（译），并参核 `BRIEF.md`、`术语冻结.md`、`glossary.tsv` 及四份 handoff。
- 审校方式：逐段、逐句对照自然语言与逻辑关系；独立抽取并归一化比对显示公式、行内数学、文本宏说明、标签/引用/脚注；仅写本报告，未改动任何译文或共享文件。

## 一、总览

| 级别 | 定义 | 数量 |
|---|---|---:|
| S | 数学/内容错误或漏译 | 0 |
| G | 影响理解的误译/术语冲突 | 0 |
| A | 非阻断的行文、术语统一建议 | 8 |

结论：ch48–ch51 未发现 S 级或 G 级问题。四块均做到了自然语言全译、公式照录、限定与逻辑关系保留；下列 A 项只是可读性与统一性建议，均不影响数学正确性或理解，可由 Lead 酌改。

## 二、A 级非阻断建议（逐条）

### A1（ch49:4）「指定」搭配欠自然

- 原文证据（excerpts/ch49.tex:4）："In the framed case the BPS walls are fully specified by a halo charge $\gamma_{\mathrm{h}}$."
- 译文证据（chunks/ch49.tex:4）：「在带框的情形下，BPS 墙完全由 halo 荷 $\gamma_{\mathrm{h}}$ 指定。」
- 问题类型：中文搭配（A）。
- 建议改法：改为「完全由 halo 荷 $\gamma_{\mathrm{h}}$ 确定」或「完全由……刻画」。语义无误，仅「指定」用于公式化刻画略显生硬。

### A2（ch49:4）「可能的最简单此类表示」语序拗口

- 原文证据（excerpts/ch49.tex:4）："Here we will focus on the case where the halo particle sits in the simplest such representation possible, the so-called half hypermultiplet."
- 译文证据（chunks/ch49.tex:4）：「这里我们将关注 halo 粒子处于可能的最简单此类表示的情形，即所谓的半超多重态。」
- 问题类型：明显拗口/语序（A）。
- 建议改法：改为「……关注 halo 粒子处于此类表示中最简单的一种的情形，即所谓的半超多重态。」或「处于尽可能简单的此类表示」。

### A3（ch49:106 与 ch51:86）「核心荷」/「核心电荷」不统一

- 原文证据：excerpts/ch49.tex:106 "the BPS Fock space associated with core charge $\gamma$"；excerpts/ch51.tex:86 "$\gamma_{\rm c}$ … core charge"。
- 译文证据：chunks/ch49.tex:106「与核心荷 $\gamma$ 相关联的 BPS Fock 空间」；chunks/ch49.tex:100「核心的电磁荷 $\gamma=\gamma_{\rm c}$」；chunks/ch51.tex:86「核心电荷」。
- 问题类型：术语一致性（A）。同一符号 $\gamma_{\rm c}$ 在同一批译文中出现「核心荷」「核心电荷」两种写法；书本 ch49 自身用「halo 荷」，「核心荷」也更贴近原句法。
- 建议改法：将 ch51:86 的「核心电荷」统一为「核心荷」（同理核对全书「core charge」用法）。

### A4（ch50:27）「房间的认同」翻译腔

- 原文证据（excerpts/ch50.tex:27）："Then, using the identification of the chambers \eqref{chamberid}, the wall crossing formula we wish to check is"
- 译文证据（chunks/ch50.tex:27）：「然后，利用房间的认同 \eqref{chamberid}，我们要检验的穿墙公式是」
- 问题类型：生硬直译（A）。此处 identification 指由 \eqref{chamberid} 给出的各房间与 $F^\pm$ 的对应/识别，中文「认同」易读成「赞同」。
- 建议改法：改为「利用 \eqref{chamberid} 对各房间的识别」或「利用 \eqref{chamberid} 给出的房间对应关系」。

### A5（ch50:74）「直接类比」宜作「直接对应式」

- 原文证据（excerpts/ch50.tex:74）："Using these, one first establishes the direct analog of \eqref{fnrel}:"
- 译文证据（chunks/ch50.tex:74）：「利用这些结果，我们首先建立起 \eqref{fnrel} 的直接类比：」
- 问题类型：数学用语可读性（A）。analog 在这里指同一等式的对应形式，并非修辞上的「类比」。
- 建议改法：改为「首先得到 \eqref{fnrel} 的直接对应式：」或「直接类比式（analog）」按 Lead 习惯统一。

### A6（ch51:74、78）「单紧李代数/单紧李群」宜按全书惯用词序

- 原文证据：excerpts/ch51.tex:74 "simple compact Lie algebra"；excerpts/ch51.tex:78 "simple compact Lie group"。
- 译文证据：chunks/ch51.tex:74「单紧李代数」；chunks/ch51.tex:78「单紧李群」。
- 问题类型：学科术语词序/内部一致性（A）。ch07.tex:100 已按「紧单李代数」处理同一英文短语，通行中文亦为「紧单」。
- 建议改法：统一改为「紧单李代数」「紧单李群」。

### A7（ch51:250）「负的中心荷的相位」可消歧

- 原文证据（excerpts/ch51.tex:250）："phase of minus the central charge"。
- 译文证据（chunks/ch51.tex:250）：「负的中心荷的相位」。
- 问题类型：修饰歧义（A）。原意是「取负后的中心荷（$-Z$）的相位」，现译也可被读成「一个名为负的中心荷」。
- 建议改法：改为「中心荷取负后的相位」或「$-$中心荷的相位」。

### A8（ch48 多处）Taub-NUT 连字符未按术语表统一为 en dash

- 原文证据：excerpts/ch48.tex:4、11、63、170、182 作 "Taub-NUT"（半角连字符）；excerpts/ch48.tex:1、11、212 作 "Taub--NUT"（en dash），源文本身混用。
- 译文证据：chunks/ch48.tex:4、11、63、170、182 随源作「Taub-NUT」；chunks/ch48.tex:1、11、212 作「Taub--NUT」。
- 问题类型：记法排版统一（A，非误译）。`术语冻结.md` / glossary 注明正文统一用 en dash「Taub–NUT」。
- 建议改法：若以术语表统一为先，可将 ch48 的半角连字符出现处改为「Taub–NUT」；若 Lead 以存源优先，现状不影响语义与检索。

## 三、通过项简记

1. **完整性与范围**：ch48（Taub–NUT 几何、$\rG$-扭曲 Dirac 算子零模、零模谱物理解释、附录 H 引言）、ch49（H.1、H.2、H.2.1）、ch50（H.2.2）、ch51（附录 I 两张符号表及表头说明）逐段核对，无漏段、漏句、截断或增译。节/小节标题、`\paragraph` 小标题、脚注（ch48 2 个、ch49 4 个、ch50/51 各 0 个）与两张 longtable 的表头、全部说明列均已中译；无英文句子残留。
2. **公式与文本宏**：独立脚本抽取显示环境，源/译各为 30/42/16/0，逐条按空白归一化后一致；ch49 的差异仅为 `\mbox{when}` 按规则展开为「当……时」等说明词（详见下条）。行内数学源/译各 116/127/34/320 条，逐一归一化后作为多重集完全相同，未发现符号、上下标、负号、大小写、括号层级或作者宏（`\ed \pd \half \sx \sy \rG \Lsq \NN` 等）被改动。`\label`、`\ref`、`\eqref`、`\pageref`、`\dpageref`、`\cite`、`\footnote`、`\includegraphics` 计数均与源一致。
3. **文本宏内说明**：仅按自然语言规则翻译：ch48:7 `\textrm{where}`→「其中」、ch48:224–225 `\mbox{when}`/`\mbox{otherwise}`→「当……时」/「其他情形」；ch49:57–59、67–69、147–148 的 `\mbox{when}`→「当……时」，ch49:121 `\textrm{where}`→「其中」；其余纯数学/符号内容原样。ch48 的 `\ie` 化入「即」，未在中文行文残留英文宏。
4. **核心数学与逻辑保真（抽样细读）**：
   - ch48：Weyl 分解后 $\tilde\psi_\pm$ 方程、$\psi_+$ 重标度与自旋联络项的关系、可归一性条件 $|C|\le|\nu|$、$\nu\in\frac{k}{2}\mathbb Z$、零模数公式 (\ref{gradeddim})–(\ref{BPSdimension})、穿墙时增益/损失的「递增/递减 respectively」配对均与原文一致。
   - ch49：量子双对数 $\Phi/\Phi^{-1}$ 与 $\Psi_a$ 的定义及乘积形式、穿墙从 $+$ 到 $-$ 侧「获得/失去」halo 的稳定侧判据、半超多重态荷的标记、房间 $c_n$ 与 $F^\pm=F_{n-1/n}$ 的对应、Chebyshev 形式与幂级数形式两条递推验证链、指标重标与求和延拓的论证方向均未走样；否定、全称量词、条件与「反之/同时」等关系无反转。
   - ch50：任意 $y$ 的 Chebyshev 形式递推、$X_{\gamma_n}=y^{2n}X_1X_2^n$、$\tilde f_{n-1}=f_n$、$X_1^aX_2^{na}$ 恒等式、幂级数形式的 $q$-二项式推广与「完全类似」的证明说明均准确。
   - ch51：符号表符号列、范围列、$\dpageref$ 交叉引用原样；说明列的中文与源英文逐项对应（含原味作用量、带框保护自旋特征标、三全纯 Killing 向量场、万有覆叠、覆叠变换、原味单极子模空间等冻结术语），未发现错行、串行或符号错配。
5. **术语**：正文的带框 BPS 态、带框穿墙、带框穿墙恒等式、带框保护自旋特征标、保护自旋特征标、原味谱、原味作用量、半超多重态、超多重态墙、弱耦合区域、房间、halo 荷、BPS Fock 空间、量子双对数、$q$-二项式系数、基本磁权、三全纯 Killing 向量场、凯勒形式、万有覆叠、覆叠变换、$\mathrm{TN}(m,\ell)$、Dirac 磁单极子等均符合 `术语冻结.md`/`glossary.tsv` 或全书既有译法（ch03/ch07/ch21/ch39 等已核）。

## 四、源文疑似笔误（译文照录，不计译误，供 Lead 知悉）

- ch48:220 源称下取整函数为 "left-continuous floor function"；下取整函数通常为右连续。译文照作「左连续的下取整函数」。
- ch48:11 源正文 $x_4$ 与 $x^4$ 混用；译文随源保留。
- ch49:140 源式中 $\left.I_n\right|_{\widehat W_{n+1}}=-\left.\langle\alpha,\sx\rangle\right|_{\widehat W_{n-1}}<0$，右端限制到 $\widehat W_{n-1}$ 疑为 $\widehat W_{n+1}$ 之误；译文逐 token 照录。
- ch49:289 源式第二行以 $\tilde n_{\rm m}$ 起始而范数为 $\lVert\vec r\rVert_{\rm e}$，疑左端应为 $\tilde n_{\rm e}$；译文照录。
- ch51:269–270 源 `$1,\ldots r=\rnk\mathfrak{g}$` 脱逗号，且 `\rnk` 与邻行 `\mathrm{rnk}` 不一致；译文随源保留。
- ch51:267–268 源两个连续行均标 "Weyl indices"（第二行指标带点）；译文两处均作「Weyl 指标」，未擅改。

以上源文疑点均已在相应 handoff 中记录或可据原式复核；本次审校未要求改动任何公式。
