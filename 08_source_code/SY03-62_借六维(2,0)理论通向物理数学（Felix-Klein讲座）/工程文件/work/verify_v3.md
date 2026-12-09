# 独立审校报告 · v3：chunk_17 – chunk_24（八块全覆盖）

审校对象：`08_source_code/SY03-62_借六维(2,0)理论通向物理数学（Felix-Klein讲座）/源码/sections/chunk_17.tex … chunk_24.tex`
原文：`C:/Users/admin/Desktop/数译发布/_refs/GregoryMoore_谱网络/2012-FelixKlein-6d20ToPhysicalMathematics.pdf`（210 页，有文本层）
审校方式：只读抽检 + 重跑对照。**未修改任何 tex / png / pdf 文件。**

---

## 范围与做法

**范围**（页范围以各 chunk 头部第 2 行为准；下表同时给出 PDF 页索引与原印刷页号）

| 块 | PDF 页 | 印刷页 | 内容 |
|---|---|---|---|
| chunk_17 | p100–p107 | 99–106 | §8.6 末 – §11.2 中段 |
| chunk_18 | p108–p115 | 107–114 | §11.2 末 – §11.3.5 |
| chunk_19 | p116–p121 | 115–120 | §11.3.5 末 – §12.3 |
| chunk_20 | p122–p128 | 121–127 | §12.3 末 – §12.5 |
| chunk_21 | p129–p136 | 128–135 | §13 – §13.4 |
| chunk_22 | p137–p144 | 136–143 | §13.5 – §15.2 |
| chunk_23 | p145–p153 | 144–152 | §15.3 – §15.4 |
| chunk_24 | p154–p157 | 153–156 | §15.5 – §16.2 |

**做法**

1. **逐块硬伤审计（8 块全覆盖）**：用 `fitz` 取原文文本层逐页打印，与 `.tex` 逐段逐句对读；公式一律先把文本层的公式行与译文的 `equation` 环境逐项对齐，再对含分式、上下标、多重指标的式子渲染 150 dpi PNG 复核（渲染图与文本缓存放在 `工程文件/work/_v3img/`、`工程文件/work/_fk_text/`，均为审校中间产物）。
2. **编号连续性**：每块内公式编号（11.x / 12.x / 13.x / 14.x / 15.x / 16.x）与图号（图 7–图 47）逐一走查，确认与原文一一对应、无跳号错位。
3. **术语**：对照 `工程文件/BRIEF.md` 第 8 节音译表（谱网络、弦网、S-墙、墙穿越、双向街、千足虫、支点、迸出、非阿贝尔化、框架 BPS 简并度……）与第 5 节公式规范（eqnarray→align、`\tag` 保留原编号、作者页边注改脚注并加【作者边注】）。
4. **对原文自身笔误的处理**：译文对原稿的拼写/引用错误（图 34 题注 γ_jk、"In the WCF"、B^sing={u=±2Λ²}、"Figure ??"、"(??)"、"motivict"、"KIRCHOFF"、"an supersymmetric interface"、"A Higgs bundle is … on E→C"、(K!)s 等）采取"照录 + Tutor Note 说明"的做法，本报告据 BRIEF 判定为**正确处置**，不计为译错。

**一项重要的正向复核（避免误报）**：译文全篇把框架 BPS 简并度写作 `\overline{\underline{\Omega}}`（上下各一横），而 PDF 文本层只给出孤立的 `Ω` 字形，容易被判成"多加了上划线"。本报告用 700 dpi 把该符号与同一页上无横线的普通 `Ω(γ;u)` 并排渲染比对（`工程文件/work/_v3img/cmp2.png`）：普通 `Ω` 无任何横线，框架简并度则**上、下各有一条独立的横线**。故译文写法与原文一致，译者在 chunk_16.tex:199 的 Tutor Note 中的判断成立，**此项不是错误**。

---

## 逐块结论

| 块号 | 页范围（PDF / 印刷） | 结论 | 硬伤数 |
|---|---|---|---|
| chunk_17 | p100–p107 / 99–106 | 基本通过：1 处重要术语误译（:346）、1 处记号与原文不符（:350）、2 处记号体例待统一 | 0 |
| chunk_18 | p108–p115 / 107–114 | 通过：仅 1 处残留英文冠词"定义 A" | 0 |
| chunk_19 | p116–p121 / 115–120 | 通过 | 0 |
| chunk_20 | p122–p128 / 121–127 | 通过 | 0 |
| chunk_21 | p129–p136 / 128–135 | **需修改**：式 (13.14) 多出一个求和号，与原文及本节三个例子矛盾 | **1** |
| chunk_22 | p137–p144 / 136–143 | 通过 | 0 |
| chunk_23 | p145–p153 / 144–152 | 通过（八块中质量最高，逐式无误） | 0 |
| chunk_24 | p154–p157 / 153–156 | 通过：1 处亏格下标待核（:42 与 :67 自相矛盾） | 0 |

补充说明（按块）：

- **chunk_17**：(9.1)–(9.5)、(10.1)–(10.7)、(11.1)–(11.17) 全部与原文一致；(11.3) 的 `\Tr_{\mathcal{H}^{BPS}_{L_{\wp,\vartheta},\gamma}}` 下标、(11.5)–(11.7) 的 $\epsilon_{\pm}$ 与"$\zeta^2/\bar\zeta$ 叉积"层级、(11.10)–(11.17) 的 BPS 态例子均无误。唯一实质问题是 §11 小标题段把 "simple and simply-laced" 译成"单、单连通"。
- **chunk_18**：(11.18)–(11.48) 全部正确，图 7–13 题注齐全；原文的 "Definition: A WKB path…" 被排成 `\textbf{定义 A}`，英文冠词残留。原文 "as shown in Figure 47" 是作者误引（图号远超本讲），译文照录并加注，处置正确。
- **chunk_19**：(12.1)–(12.15)、图 14–17 题注、三条作者页边注（讲稿日期"marginal note"、$|y|<1$ 等）处理正确；"纤维"处的原文残句（"…lifts to a fiber"）译文如实保留并加注，符合"不改写原文"的规范。
- **chunk_20**：(12.16)–(12.24)、图 18–24、§12.4 的三条公理（同伦性、同态性、局部平凡性）与 detour 规则均正确。
- **chunk_21**：除 (13.14) 外，(13.1)–(13.13)、(13.15)–(13.27) 全部正确；§13.3 的 $J_{ij}(a;b)$、$\Ww_\vartheta$ 的构造、§13.4 的 $\mathcal{L}_C\times\mathcal{B}^*\times S^1$ 环与 $M=\prod J(t_c)$ 均逐项吻合。
- **chunk_22**：(13.26)–(13.28)、(14.1)–(14.4)、(15.1)–(15.26) 全部正确；原文 (14.1) 末项确为小写 $\phi_k$（不是 $\phi_K$），译文照排并加注；(15.16)–(15.26) 关于 $SU(4)/\Z_4$、$\Lambda^3{\bf 6}$ 的讨论无误。
- **chunk_23**：(15.27)–(15.62) 全部正确，包括最易错的 (15.29) 两个 puncture 的理论对、(15.30) 纯 $SU(2)$ 曲线的渐近式、(15.38)–(15.40) 的 M-理论对偶、以及 (15.52)–(15.55) 与 (15.56)–(15.59) 的量子二对数推导。图 39–46 题注齐全，作者页边注（"♣Say something about |y|<1♣" 等）译作脚注且位置合理。
- **chunk_24**：(16.1)–(16.14)、D1–D3、C1–C4 全部正确；"Figure ??" 占位符、"A Higgs bundle is a holomorphic vector bundle on E→C"（原文 on 应为 over）、"(K!)s"（原文应为 $(K!)^s$）等笔误均照录并加注。

---

## 硬伤清单

| # | 位置 | 原文页 | 原文摘句 | 译错在哪 | 建议改法 |
|---|---|---|---|---|---|
| **1（硬伤）** | `源码/sections/chunk_21.tex:322` 式 (13.14) | 印刷 p133 | `L(γ) := Ω(γ; u)γ` ，其后另起一列 `γ ∈ Γ₀` 作为对 γ 的**限定条件**（400 dpi 渲染见 `工程文件/work/_v3img/eq1314.png`：`L(γ) := Ω(γ;u)γ    γ ∈ Γ₀    (13.14)`，标号前没有任何 Σ） | 译文把这一列 `γ ∈ Γ₀` 读成了求和下标，写成 `L(\gamma) := \sum_{\gamma\in\Gamma_0}\Omega(\gamma;u)\,\gamma`。加了求和号后，外层变量 γ 与哑标 γ 撞名，式子变成"对 Γ₀ 求和"的错误陈述，与本节三个例子直接矛盾：例 1 得 Ω=+1（(13.15) 后）、例 2 得 L(γ)=−2γ 即 Ω=−2（(13.18)(13.19)），都是单个系数而非求和。旁证：同包 `chunk_22.tex:97` 的译文自己写作"由 $L(\gamma)=\Omega(\gamma;u)\gamma$ 得到 4d BPS 简并度"，未带求和。 | 删去 `\sum_{\gamma\in\Gamma_0}`，改为 `L(\gamma) := \Omega(\gamma;u)\gamma`，并保留限定列（如 `\qquad \gamma\in\Gamma_0`，排在 `\tag` 之前）；同时改写 `chunk_21.tex:332` 的 Tutor Note（该注把此定义解释成"在 Γ₀ 的基 γ 上展开求和"，与原文和三例均不符），改述为"$L(\gamma)$ 是电荷为 $\gamma$ 的闭链，系数即 $\Omega(\gamma;u)$；右侧 $\gamma\in\Gamma_0$ 只是说明此式对电荷格中的 γ 成立"。 |

**重要（非硬伤，但影响读懂，建议一并改）**

| # | 位置 | 原文页 | 原文摘句 | 问题 | 建议改法 |
|---|---|---|---|---|---|
| 2 | `源码/sections/chunk_17.tex:346` | 印刷 p102 | `theories with a simple, simply laced, compact real Lie algebra g` | 译作"单、单连通的紧致实李代数"：`simply-laced`（单链，即 ADE 型）被译成"单连通"。两者在本文语境下不可互换——单连通是整体拓扑性质，单链是根长的性质，正是本段"$S[\fg]$ 按 L 代数标号"的立论依据 | 改为"单的、单链的（simply-laced，即 ADE 型）紧致实李代数"；同类错误的 `chunk_12.tex:114`、`:163` 在本任务外，建议全篇搜一次"单连通 + simply" |
| 3 | `源码/sections/chunk_24.tex:42` 与 `:67` | 印刷 p152 | 底片此处字迹难辨：`(k=1,…,g_? )` 与式 (16.3) 的 `2g_? + s` | `:42` 写 `k=1,\dots,g_C`，而 `:67` 的 Tutor Note 又断言"原文第一行的 $g_C$ 是 $C$ 的亏格，不是 $\bar C$ 的亏格"——两处说法互相矛盾，至少有一处错。若原文（底片）确为 $g_{\bar C}$（紧致化曲线的亏格），则 `:42` 与注释都需改 | 用渲染图核对底片该式下标；以定稿一处写法（建议按底片 $g_{\bar C}$），并重写 `:67` 那条注释，避免注释与正文对不上 |

**轻微（可不改，但建议顺手处理）**

| # | 位置 | 原文页 | 问题 | 建议 |
|---|---|---|---|---|
| 4 | `源码/sections/chunk_17.tex:350` | 印刷 p102 | 原文记作 `S(g, C, D)`（圆括号），译文写作 `S[\fg,C,D]`（方括号） | 二选一：按原文字形改圆括号，或在首次出现处加注说明"本译沿用 §7 的 $S[\fg]$ 方括号记法" |
| 5 | `源码/sections/chunk_17.tex:383`、`:390` | 印刷 p103 | (11.2) 的极点主部与对角元用 `\mathbf{r}_n`、`\mathbf{m}^{(n)}_i`（粗体直立体），而 `chunk_24.tex` 同一物理量（质量）用 `\mathfrak{m}_i^{(n)}` | 跨块统一。原文 (11.2) 为粗正体，建议全篇取粗正体，并在 §16 首次出现处加一句"与 (11.2) 的 $\mathbf m_i^{(n)}$ 同" |
| 6 | `源码/sections/chunk_18.tex:152` | 印刷 p107 | `\textbf{定义 A} 相位为 $\vartheta$ 的\emph{WKB 路径}是…`——原文 "**Definition:** A WKB path is…"，英文冠词 "A" 被当成了定义号 | 改为 `\textbf{定义：}相位为 $\vartheta$ 的\emph{WKB 路径}是…` |

---

## 重跑对照

方法：先只读原文文本层（`工程文件/work/_fk_text/p153.txt`、`p156.txt`，分别对应印刷 p151、p154），**不参考**译文自译一遍；再打开对应 chunk 逐句比对。原文文本层的重音（$\hat X$、$\bar\varphi$、$\Omega$ 的上下横）会丢失，比对时按页面渲染图复原为 LaTeX 记法。

### 块 A：`chunk_23.tex`（式 (15.56)–(15.60)，印刷 p151）

| 原文 | 自译（不看译文） | chunk 译文 | 判定 |
|---|---|---|---|
| "Now we can summarize the framed BPS wall-crossing more elegantly by introducing a 'formal parallel transport' valued in the noncommutative algebra: $F(L_{\wp,\vartheta})=\sum_{\gamma\in\Gamma}\Omega(L_{\wp,\vartheta},\gamma;y)\hat X_\gamma$ (15.56); and the wall-crossing across $W(\gamma_0)$ is summarized by $\hat X_\gamma\to\hat X_\gamma\Phi^n(\hat X_{\gamma_0})$ (15.57), where $n=\langle\gamma,\gamma_0\rangle$." | 现在我们可以在非对易代数中引入取值为该代数元素的"形式平行移动"，从而更优雅地概括框架 BPS 墙穿越：$F(L_{\wp,\vartheta})=\sum_\gamma\Omega(L_{\wp,\vartheta},\gamma;y)\hat X_\gamma$；而跨过 $W(\gamma_0)$ 的墙穿越由 $\hat X_\gamma\to\hat X_\gamma\Phi^n(\hat X_{\gamma_0})$ 概括，其中 $n=\langle\gamma,\gamma_0\rangle$。 | "现在我们通过引入取值于非对易代数的'形式平行移动'，可以更优雅地总结框架 BPS 态的墙穿越：…(15.56)…而越过 $W(\gamma_0)$ 的墙穿越由下式总结：(15.57)…其中 $n=\langle\gamma,\gamma_0\rangle$。" | **措辞不同但等价**（"now we can…by introducing" 的语序、"越过/跨过"之别；公式逐字一致） |
| "This is still not the best formulation because the substitution for $\hat X_\gamma$ depends on $\gamma$ itself. A better way to express this is to introduce the quantum dilogarithm: $\Phi(X):=\prod_{k=1}^\infty(1+y^{2k-1}X)^{-1}$ (15.58), and then we note that the substitution is equivalent to $\hat F\to\Phi(\hat X_{\gamma_0})\hat F\Phi(\hat X_{\gamma_0})^{-1}$ (15.59)." | 这仍不是最好的表述，因为对 $\hat X_\gamma$ 的替换依赖于 $\gamma$ 本身。更好的表述方式是引入*量子二对数*：$\Phi(X):=\prod_{k=1}^\infty(1+y^{2k-1}X)^{-1}$，于是我们注意到，上述替换等价于 $\hat F\to\Phi(\hat X_{\gamma_0})\hat F\Phi(\hat X_{\gamma_0})^{-1}$。 | "这仍不是最好的表述，因为对 $\hat X_\gamma$ 的替换依赖于 $\gamma$ 本身。更好的表述方式是引入\emph{量子二对数}：…(15.58)…于是我们注意到，上述替换等价于 (15.59)。" | **一致**（连"量子二对数"的斜体强调都保留了） |
| 两条页边批注："♣Say something about \|y\|<1 here?♣" 紧贴 (15.59) 右侧；"♣Show a little more of the computation here?♣" 在 (15.59) 下方、正文 "We just derived equation (15.59)…" 之前 | 两条批注都应在 (15.59) 附近：前者问是否该说明 $\lvert y\rvert<1$（无穷乘积的收敛条件），后者要求把推导细节多写一点 | 前者译作 `\footnote{【作者边注】这里是否该讨论一下 $|y|<1$？}`，放在 (15.59) 之后；后者译作 `\footnote{【作者边注】这里是否把计算再写详细一些？}`，放在 "我们刚才是在简化假设 (15.49) 下导出 (15.59) 的…" 一句之后 | **措辞不同但等价**（批注落点从"紧贴公式右侧"变为"公式后/句后作脚注"，是 BRIEF 第 5 节要求的做法，不算错位） |

结论：块 A **无实质差异**。译文对原文 "$\hat X_\gamma$ 有帽、而 (15.56) 的 $F$ 无帽、(15.59) 的 $\hat F$ 有帽"这种原稿内部的不统一，也如实照排（`\hat X`、$F$、`\hat F`），未擅自"修正"，符合规范。

### 块 B：`chunk_24.tex`（式 (16.8)–(16.11) 一段，印刷 p154）

| 原文 | 自译（不看译文） | chunk 译文 | 判定 |
|---|---|---|---|
| "The flat connection $\mathcal A$ is related to the solution $(A,\varphi)$ of the Hitchin system through the relation $\mathcal A=\frac{R}{\zeta}\varphi+A+R\zeta\bar\varphi$ (16.8). One easily checks that if $(A,\varphi)$ solve the Hitchin equations then $d\mathcal A+\mathcal A^2=0$ (16.9), and conversely if $\mathcal A$ is flat for a family of $\zeta$ then $(A,\varphi)$ solve the Hitchin equations." | 平坦联络 $\mathcal A$ 与 Hitchin 系统的解 $(A,\varphi)$ 由下式相联系：$\mathcal A=\frac R\zeta\varphi+A+R\zeta\bar\varphi$。容易验证：若 $(A,\varphi)$ 满足 Hitchin 方程，则 $d\mathcal A+\mathcal A^2=0$；反之，若 $\mathcal A$ 对一族 $\zeta$ 都平坦，则 $(A,\varphi)$ 满足 Hitchin 方程。 | 与自译逐字对应，公式写作 `\mathcal{A} = \frac{R}{\zeta}\varphi + A + R\zeta\bar\varphi`，并另加 Tutor Note 说明原文 (16.8) 用 $\varphi$、紧接的一句用 $\phi$，译文统一取 $\varphi$ | **一致**（"d" 的译法：自译用 $d$，译文用 `\dd`；符号选择依 BRIEF 第 5 节，不算差异） |
| "The boundary conditions in the Hitchin system correspond to prescribing conjugacy classes of monodromy of the local system. In the case of regular singularities the conjugacy class of the monodromies around the singularities $\mathbf s_n$ can be specified by $\mu^{(n)}=\mathrm{Diag}\{\mu^{(n)}_1,\dots,\mu^{(n)}_K\}$ (16.10)." | Hitchin 系统中的边界条件，对应于规定局部系统单值性的共轭类。在正则奇点情形，绕奇点 $\mathbf s_n$ 的单值性的共轭类可由 $\mu^{(n)}=\mathrm{Diag}\{\mu_1^{(n)},\dots,\mu_K^{(n)}\}$ 规定。 | "Hitchin 系统中的边界条件对应于规定局部系统单值性的共轭类。在正则奇点情形下，绕奇点 $\mathbf{s}_n$ 的单值性的共轭类可由下式规定：…(16.10)…" | **一致** |
| "♣Be clear about gauge equivalences here and in the Higgs case. In the later case we fix a gauge near $\mathbf s_n$, but here we only specify the monodromy up to conjugacy.♣ … From (16.8) we see that the relation to the boundary data in the Hitchin system is $\mu_i^{(n)}=\exp[2\pi i(\frac{R m_i^{(n)}}{\zeta}-i\alpha_i^{(n)}-R\zeta\bar m_i^{(n)})]$ (16.11), where $m_i^{(n)}$ and $\alpha_i^{(n)}$ are defined in equation (11.2) et. seq." | 页边批注：这里以及在 Higgs 情形中，请把规范等价说清楚；在后者我们固定 $\mathbf s_n$ 附近的规范，而在这里我们只把单值性规定到共轭为止。由 (16.8) 可见，与 Hitchin 系统边界数据的关系是 $\mu_i^{(n)}=\exp[2\pi i(\frac{Rm_i^{(n)}}{\zeta}-i\alpha_i^{(n)}-R\zeta\bar m_i^{(n)})]$，其中 $m_i^{(n)}$ 与 $\alpha_i^{(n)}$ 在 (11.2) 及其后文中定义。 | 批注译作紧接在 (16.10) 之前的 `\footnote{【作者边注】这里以及在 Higgs 情形中，请把规范等价说清楚…}`；(16.11) 写作 `\mu_i^{(n)}=\exp[2\pi\ii(\frac{R\,\mathfrak{m}_i^{(n)}}{\zeta}-\ii\alpha_i^{(n)}-R\zeta\bar{\mathfrak{m}}_i^{(n)})]`，后接"其中 $\mathfrak{m}_i^{(n)}$ 与 $\alpha_i^{(n)}$ 在 (11.2) 及其后文中定义" | **措辞不同但等价**（批注从公式右侧移到公式前作脚注，属规范处理；$m$ 的字形取 $\mathfrak m$ 而原文 (11.2) 为粗正体，见轻微项 5） |

结论：块 B **无实质差异**，唯一可议处是 $m$ 的字体在 §11 与 §16 之间不统一（已列入轻微项 5）。

### 第三次抽查（对上文硬伤 #1 的独立确认）

同一套"先自译再比对"对式 (13.14) 也做了一次：原文是 `L(γ) := Ω(γ;u)γ`，右侧另列 `γ ∈ Γ₀`；自译即 `$L(\gamma) := \Omega(\gamma;u)\gamma,\ \gamma\in\Gamma_0$`；`chunk_21.tex:322` 的译文多出求和号 → 判定为**实质差异，译文错**（详见硬伤 #1）。

---

## 范围判定

**判定：需返工（小修后可入库）。**

本批八块的整体质量高于一般机翻/重译：每块公式与原文逐一对应、编号连续、图号题注齐全、作者页边注与占位符按统一规范处理，原文自身的笔误也基本都被识别并以 Tutor Note 说明而非擅自改写。chunk_18–chunk_24（除硬伤 #1）未见任何公式层面的错误，chunk_23 尤其扎实。返工量很小，但 #1 属"公式语义被改"的性质，必须改。

**返工清单（按严重度）**

| 级别 | 位置 | 事项 |
|---|---|---|
| P0 必修 | `chunk_21.tex:322` | 删去式 (13.14) 中多余的 `\sum_{\gamma\in\Gamma_0}`，恢复 $L(\gamma):=\Omega(\gamma;u)\gamma$，并把原文右侧的限定列 `\gamma\in\Gamma_0` 另行保留 |
| P0 必修 | `chunk_21.tex:332` | 重写 (13.14) 的 Tutor Note（现注文把定义说成"在基上展开求和"，与修正后的正文自相矛盾） |
| P1 必改 | `chunk_17.tex:346` | "simply-laced" 误译为"单连通"→ 改"单链（ADE 型）" |
| P1 待核 | `chunk_24.tex:42` 与 `:67` | 亏格下标 $g_C$ / $g_{\bar C}$ 二者矛盾，以底片为准统一（同时重写 `:67` 注释） |
| P2 建议 | `chunk_18.tex:152` | "定义 A" → "定义：" |
| P2 建议 | `chunk_17.tex:350` | $S[\fg,C,D]$ 与原文 $S(\fg,C,D)$ 的括号体例 |
| P2 建议 | `chunk_17.tex:383`、`:390` 与 `chunk_24.tex` | $\mathbf r_n/\mathbf m^{(n)}_i$ 与 $\mathfrak m_i^{(n)}$ 的字体统一 |

**成品结论**：这一批（chunk_17–24）**不能原样作为成品收进仓库**——不是因为译得差，而是因为式 (13.14) 那一处把定义改成了求和，会直接误导读者（且与紧随其后的三个例子冲突），属于必须修掉才能上架的错误。除此之外它达到了高品质译注本的水准；按上表把 P0 两处改掉、P1 两处核定后，即可入库，无需整块重译。
