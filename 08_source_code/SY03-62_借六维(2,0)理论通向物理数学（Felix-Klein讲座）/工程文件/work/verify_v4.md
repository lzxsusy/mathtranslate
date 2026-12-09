# 审校报告：SY03-62《借六维 (2,0) 理论通向物理数学》chunk_25–chunk_32

审校员：fk-v4（独立审校，只读，未修改任何 tex/png/pdf）

## 范围与做法

- **对象**：`源码/sections/chunk_25.tex` … `chunk_32.tex`（8 块，含附录 A/B、致谢与文献表）。
- **页范围**：以各块头部第 1–2 行为准，即 PDF p158–p210（原文印刷页 p.157–p.209）。
- **对照源**：`GregoryMoore_谱网络/2012-FelixKlein-6d20ToPhysicalMathematics.pdf` 的文本层（`fitz` 逐页抽取，p155–p210 共 2962 行），公式一律回渲染图核对字形/上下标（p168、p170、p172、p188、p191 等页按 150 dpi 渲染后目视比对）。
- **规范**：`工程文件/BRIEF.md` 第 8 节术语音译表、第 5 节公式规范（`\tag` 复现原文编号、作者/译者批注分注、边注转脚注、文献条目保留英文原样）。
- **做法**：8 块全覆盖逐段比对；公式逐条核对符号、上下标、编号；重点段（(17.27)、(17.36)–(17.37)、p.172 相图、(18.62)–(18.64)）另作数值/结构核验；文献表用脚本核对编号连续性与卷期/arXiv 号。
- **程序性检查**：chunk_31+32 文献编号 `nums == range(1,179)` 为 True（178 条，无缺号/重号）；(17.27) 取 √2−1、√2+1 等值代入，$\frac12\sum(1\pm\sqrt{r})$ 与 $\sqrt{r}+\frac1{\sqrt r}$ 数值相等，译文无误。

## 逐块结论

| 块号 | 页范围（PDF） | 覆盖内容 | 结论 | 硬伤数 |
|---|---|---|---|---|
| 25 | 158–163 | §16.3.2–§17.1 开头，(16.15)–(16.44) | 可入库 | 0 |
| 26 | 164–172 | §17.1.2–§17.4.1，(16.45)–(16.50)、(17.1)–(17.37) | **需返工**（记号与批注） | 1（+1 重要） |
| 27 | 173–182 | §17.4.2–§17.8，(17.38)–(17.64) | 可入库（需随 26 一起改记号） | 0 |
| 28 | 183–188 | §18.1–§18.7 前，(18.1)–(18.30) | **需返工**（漏译一段） | 1 |
| 29 | 189–194 | §18.4.1 末–§18.7 中，(18.31)–(18.72) | 可入库 | 0 |
| 30 | 195–199 | §18.7 末–§19.3.1，(18.73)–(19.19) | 可入库 | 0 |
| 31 | 200–204 | §19.4–§20.2、附录、致谢、文献 [1]–[62] | 可入库 | 0 |
| 32 | 205–210 | 文献 [63]–[178] | 可入库（1 处轻微改词） | 0 |

汇总：8 块中 6 块零硬伤；2 处硬伤集中在 chunk_26（记号 + 批注失实）与 chunk_28（整段漏译），另有 1 处重要边注漏译（chunk_26）。公式层面（(16.15)–(19.19) 共约 200 个编号式）未发现符号、上下标或编号错误。

## 硬伤清单

| # | 严重度 | 位置 | 原文页 | 原文摘句 | 译错在哪 | 建议改法 |
|---|---|---|---|---|---|---|
| 1 | 硬伤 | `chunk_26.tex:460,471,476,481`，相关批注 `chunk_26.tex:485`；`chunk_27.tex:11–17,48` 沿用 | PDF p172（印刷 p.171） | `det(λ1_{2×2}−φ)=0` → `λ²+φ₂=0`；`φ ∼ ( (√−φ₂,0),(0,−√−φ₂) )`；`(λ²+(K−1)²φ₂)(λ²+(K−3)²φ₂)⋯=0`。页面上的 φ₂ 与 Higgs 场 φ 是**同一个 varphi 字形**（渲染图 p172.png 可证）。 | 译文把二次微分写成直立的 `\phi_2`，而 Higgs 场用 `\varphi`，读者会误以为原文刻意区分两个字母；更严重的是 `chunk_26.tex:485` 的批注断言“**p.172 整页用的都是 $\phi_2$（直立的 phi，不是 $\varphi$）……两个字母在原文中是有意区分的**”——这句与页面字形直接矛盾，属批注失实（比记号本身更严重）。 | 将 `chunk_26.tex:460/471/476/481`、`chunk_26.tex:485` 批注内、`chunk_27.tex:11–17/48` 的 `\phi_2` 统一改为 `\varphi_2`；删除或改写 485 行“p.172 整页都是直立 phi”那半句（保留“$\varphi_k$ 为 $k$ 次微分”的常规定义说明即可）。 |
| 2 | 硬伤（整段漏译） | `chunk_28.tex:284–286`（(18.27) 结束的 `\end{equation}` 之后、287 行“现在，由 (18.25) 算出……”之前） | PDF p188（印刷 p.187）首段 | “This is a closed system of equations for the Yγ(ζ). Note that the BPS rays have the property that Ysf_γ1(ζ1) is exponentially small when ζ1 ∈ ℓγ1: Along the BPS rays Zγ1/ζ1 < 0 and hence Ysf_γ1(ζ1) decays exponentially for ζ1 → 0, ∞ or for R → ∞. One may therefore hope to produce explicit solutions by iterating the equation, at least for sufficiently large R. We discuss this in §18.7 below.” | 整段未译。译文从 (18.27) 直接跳到“现在，由 (18.25) 算出 $\Yy_\gamma(\zeta)$……”，读者失去“为什么可以迭代”“为何 §18.7 能给出收敛判据”的衔接；本块 keypoints（`chunk_28.tex:15`）虽在提要里概述了“大 R 下迭代”，正文仍缺。 | 在 `chunk_28.tex:285` 前补译该段（建议：“这是关于 $Y_\gamma(\zeta)$ 的一个封闭方程组。注意 BPS 射线具有如下性质：当 $\zeta_1\in\ell_{\gamma_1}$ 时，$\Yy^{\rm sf}_{\gamma_1}(\zeta_1)$ 指数小——沿 BPS 射线 $Z_{\gamma_1}/\zeta_1<0$，故 $\zeta_1\to0,\infty$ 或 $R\to\infty$ 时它指数衰减。因此人们可以期望，至少对足够大的 $R$，用迭代该方程的办法得到显式解。这一点我们在 §18.7 中讨论。”） |
| 3 | 重要 | `chunk_26.tex`（p172 右栏边注整体缺失） | PDF p172 | “There are some nice things to say about this being the moduli space of 5 points on a sphere which are not colinear.” | 边注漏译（BRIEF §9 要求作者边注转脚注）。同页的另两条边注（“Write out the whole 5 term orbit”“Explain that ϑ→ϑ+π leads to a pop transformation…”）已正确转为脚注，只漏这一条。 | 补为脚注：“关于这是球面上 5 个不共线点的模空间，还有一些很好的事情可说。” |
| 4 | 轻微（可接受） | `chunk_25.tex:326` | PDF p163 | “If we compare coordinates from two different WKB spectral networks W+ and W− at ϑ± across a critical WKB phase ϑ0…” | 译作“在临界 WKB 相 $\vartheta_0$ 两侧比较来自两个不同 WKB 谱网络 $\Ww_+$ 与 $\Ww_-$ 的坐标”，未显式写出 $\vartheta_\pm$（$\vartheta_\pm$ 即“两侧”，信息未失真）。 | 可不改；若求严，补“在 $\vartheta_\pm$ 处”。 |
| 5 | 轻微 | `chunk_27.tex:40` | PDF p173 | 图 55 题注内嵌作者边注 “♣Suggest modifying this figure to show ‘cables’ and ‘clusters’” | 边注以“（作者边注：…）”形式嵌在图注内，未按 BRIEF §9 独立为脚注。（另注：p172 的 “Write out the whole 5 term orbit” 已在 `chunk_26.tex:425` 正确转成脚注。） | 图注内边注移出、改为脚注。 |
| 6 | 轻微 | `chunk_27.tex:344,347,352` | PDF p181 | $\check M^{BA\to BC}(\check r^{\mathfrak v})$（原文文本层 p181 第 1312–1316 行呈 “ˇ MBA→BC(ˇrv)”，即 caron 在 $M$ 与 $r$ 上） | 写成 `\tilde M`、`\tilde r`（tilde），符号家族改变；本文 caron 与 tilde 都出现，易混。 | 恢复为 `\check M`、`\check r`。 |
| 7 | 轻微 | `chunk_32.tex:20` | PDF p205 | “[71] …‘Dual Teichmuller and laminations spaces’” | 被静默改成 “lamination spaces”。BRIEF 要求文献条目保留英文原样（原文的 “laminations” 是作者笔误，应照录或加注）。 | 恢复原文 “laminations spaces”，或保留改动但在文献说明中注明。 |
| 8 | 轻微 | `chunk_25.tex`（p158 顶部） | PDF p158 | 原文印作 Ω（应为 $\overline\Omega$ 或 $\bar\Omega$ 的排印缺陷） | 译文写成 $\overline{\underline{\Omega}}$；已加批注说明，属“照录 + 注明”的可接受处理。 | 维持现状即可（批注已说明）。 |

## 重跑对照

做法：先只读 PDF 文本层（p193–p194、p197），用自己的话重译；再打开对应 chunk 译文逐句比对。以下每段按“原文 / 自译 / 现译 / 判定”四栏给出。

### 块 A：chunk_29，PDF p193–p194（树展开与收敛假设，(18.64)–(18.72)）

**A-1　(18.64) 的权重与两条说明**

- 原文：“The weight associated to a decorated ordered planted tree is: ∏_v ∫_{ℓ_{γ_v}} dζ_v/ζ_v ∏_v (1/k_v! c(γ_v) Ysf_{γ_v}(ζ_v)) ∏_e K(ζ_s,γ_s:ζ_t,γ_t) (18.64). where: 1. v runs over the vertices of the tree, except for the special one ⊙ labeled by ζ,γ. 2. e runs over the edges of the tree and for an edge we use the notation s for the source vertex and t for the target vertex. Note that there is a special edge, beginning at the special vertex ⊙.”
- 自译：“赋予一棵带标号的有序种植树的权重是：$\prod_v\int_{\ell_{\gamma_v}}\frac{d\zeta_v}{\zeta_v}\prod_v\left(\frac1{k_v!}c(\gamma_v)\Yy^{\rm sf}_{\gamma_v}(\zeta_v)\right)\prod_e K(\zeta_s,\gamma_s:\zeta_t,\gamma_t)$。其中：1. $v$ 取遍树的顶点，但标号为 $\zeta,\gamma$ 的特殊顶点 $\odot$ 除外；2. $e$ 取遍树的边，对一条边记 $s$ 为源顶点、$t$ 为目标顶点；注意有一条特殊的边，它从特殊顶点 $\odot$ 出发。”
- 现译（`chunk_29.tex:284–293`）："带标号的有序种植树所对应的权重是：…（同式）… 其中：1. $v$ 取遍树的顶点，但标号为 $\zeta,\gamma$ 的那个特殊顶点 $\odot$ 除外。2. $e$ 取遍树的边；对一条边，我们记 $s$ 为源顶点、$t$ 为目标顶点。注意还有一条特殊的边，它从特殊顶点 $\odot$ 出发。"
- 判定：**措辞不同但等价**（“那个特殊顶点”“还有一条”属汉语行文润色，无信息增减；公式逐项一致）。

**A-2　(18.65)–(18.69) 展开与树函数**

- 原文：“Now, it is useful to separate out the dependence on the angle and base coordinates in the Seiberg-Witten fibration. We write the expansion as a sum log Yγ(ζ) = log Ysf_γ + Σ_{T∈DT} e^{iθ_T} F_{T,γ}(u,ζ) (18.65) where DT is the set of decorated ordered trees and for such a tree we define: e^{iθ_T} := ∏_v e^{iθ_{γ_v}} (18.66) while F_{T,γ}(u,ζ) = ∏_v (c(γ_v)/k_v!) ∏_e ⟨γ_s,γ_t⟩ G_T(u,ζ) (18.67) and G_T(u,ζ) is obtained from a special function - the tree functions H_T(x,y) - associated to an (undecorated) tree: H_T(x,y) := ∫_{−∞}^{+∞} ∏_v dρ_v ∏_v e^{−x_v cosh ρ_v} ∏_e (y_t e^{ρ_t}+y_s e^{ρ_s})/(y_t e^{ρ_t}−y_s e^{ρ_s}) (18.68) To get G_T(u,ζ) we identify x_v = 2πR|Z_{γ_v}|, y_v = e^{iα_{γ_v}} (18.69) and we also must give y⊙ for the special vertex ⊙ which is a source of the special edge. This is given by y⊙ e^{ρ⊙} = −ζ. To arrive at this expression one makes the change of variables ζ_v = −e^{iα_{γ_v}+ρ_v} with −∞<ρ_v<∞ in the integrals over the BPS rays.”
- 自译：“现在，把 Seiberg–Witten 纤维化中角度与基点坐标的依赖分离出来是有用的。我们把展开写成求和：$\log\Yy_\gamma(\zeta)=\log\Yy^{\rm sf}_\gamma+\sum_{T\in\mathcal{DT}}e^{i\theta_T}F_{T,\gamma}(u,\zeta)$（18.65），其中 $\mathcal{DT}$ 是带标号有序树的集合；对这样一棵树定义 $e^{i\theta_T}:=\prod_v e^{i\theta_{\gamma_v}}$（18.66），而 $F_{T,\gamma}(u,\zeta)=\prod_v\frac{c(\gamma_v)}{k_v!}\prod_e\langle\gamma_s,\gamma_t\rangle G_T(u,\zeta)$（18.67）；$G_T(u,\zeta)$ 由联系到（无标号）树的特殊函数——树函数 $H_T(x,y)$——给出：$H_T=\int\prod_v d\rho_v\prod_v e^{-x_v\cosh\rho_v}\prod_e\frac{y_te^{\rho_t}+y_se^{\rho_s}}{y_te^{\rho_t}-y_se^{\rho_s}}$（18.68）。为得到 $G_T(u,\zeta)$，规定 $x_v=2\pi R|Z_{\gamma_v}|$、$y_v=e^{i\alpha_{\gamma_v}}$（18.69）；还必须给出特殊顶点 $\odot$（特殊边的源点）的 $y_\odot$：$y_\odot e^{\rho_\odot}=-\zeta$。为此需在沿 BPS 射线的积分中作变量代换 $\zeta_v=-e^{i\alpha_{\gamma_v}+\rho_v}$，$-\infty<\rho_v<\infty$。”
- 现译（`chunk_29.tex:296–322`）：与自译逐句对应；"分离出来是很有用的""由与（无标号的）树相联系的、一个特殊函数——树函数 $H_T(x,y)$——给出""它带有的标号是…"等句序略有调整；$F$、$G$ 用 `\mathcal{F}`、`\mathcal{G}`（原文为普通斜体 F、G，属排版选择）。
- 判定：**措辞不同但等价**；唯一可讨论处是 $F_{T,\gamma}\to\mathcal{F}_{T,\gamma}$、$G_T\to\mathcal{G}_T$ 的花体化（不改含义，但与原文斜体不同，属风格问题，非硬伤）。

**A-3　假设 1、2（(18.70)–(18.72)）**

- 原文：“Now we want to establish a criterion for absolute convergence of the sum over decorated ordered trees. We will need to make some assumptions on the spectrum. Assumption 1: Let B be the set of pairs (γ1,γ2) with ⟨γ1,γ2⟩c(γ1)c(γ2) ≠ 0. Then: Max_B {1 + 2|cos α12|/(1 − cos α12)} = B1 < ∞ (18.70) N.B. This assumption is violated on the walls of marginal stability. Next we introduce a constant B2 so that the K-Bessel functions has a bound ∫_{−∞}^{∞} dρ e^{−x cosh ρ} ≤ B2 √(2π/x) e^{−x} (18.71) Assumption 2: There exists a Euclidean norm on Γ so that: Max_B {|⟨γ1,γ2⟩|/(‖γ1‖·‖γ2‖)} ≤ B3 < ∞ (18.72)”
- 自译：“现在我们要为带标号有序树之和的绝对收敛性建立判据，这需要对谱作一些假设。假设 1：设 $\mathcal B$ 是满足 $\langle\gamma_1,\gamma_2\rangle c(\gamma_1)c(\gamma_2)\ne0$ 的配对 $(\gamma_1,\gamma_2)$ 的集合，则 $\mathrm{Max}_{\mathcal B}\{1+\frac{2|\cos\alpha_{12}|}{1-\cos\alpha_{12}}\}=B_1<\infty$（18.70）。注意：该假设在边缘稳定墙上被破坏。下面引入常数 $B_2$，使 K-Bessel 函数有界：$\int_{-\infty}^{\infty}d\rho\,e^{-x\cosh\rho}\le B_2\sqrt{2\pi/x}\,e^{-x}$（18.71）。假设 2：$\Gamma$ 上存在一个欧氏范数，使得 $\mathrm{Max}_{\mathcal B}\{|\langle\gamma_1,\gamma_2\rangle|/(\|\gamma_1\|\|\gamma_2\|)\}\le B_3<\infty$（18.72）。”
- 现译（`chunk_29.tex:324–345`）：逐句对应，仅“N.B.”译作“注意：”、“Euclidean norm”译作“欧几里得范数”、“has a bound”译作“有界”，公式完全一致。
- 判定：**一致**（仅连接词与“N.B.”的处理不同）。

块 A 小结：三段均为“措辞不同但等价”，无实质差异；顺带确认 (18.64)–(18.72) 的每一个上下标、$\ell_{\gamma_v}$ 积分测度、$y_\odot e^{\rho_\odot}=-\zeta$ 的符号均与原文一致。

### 块 B：chunk_30，PDF p197（§19.2 超凯勒度规的构造，(19.10)–(19.12)）

- 原文：“Finally, let us indicate how the hyperkähler metric on M can be constructed. We saw that the holomorphic functions Yγ on the moduli space of flat connections are Darboux functions with simple Poisson brackets. This means that in fact the holomorphic symplectic form ωζ is proportional to ωζ = Cst dYγ̄s/Yγ̄s ∧ dYγ̄t/Yγ̄t (19.10) This is properly holomorphic symplectic, and moreover, it is continuous across walls of marginal stability, because the KS transformations are symplectic. By the same kind of argument we used for solving for the Hitchin system, it follows that ϖζ has a 3-term Laurent expansion as a function of ζ: (equation (19.9)) ωζ = −i/2ζ ω+ + ω3 − i/2 ζ ω− (19.11) and therefore we can extract the hyperkähler metric on M from the Kähler form ω3. One should worry that the metric will be terribly discontinuous across the walls of marginal stability, that is across the image under the Hitchin fibration π : M → B of MS(γ1,γ2). However, this is not the case, precisely because of the 4d KSWCF. Indeed, the original physical argument for the KSWCF was that - from physical considerations - the metric has to be continuous and that continuity implies the 4d KSWCF [91]. Let us now tie this together with the interpretation of Yγ as cluster-like coordinates. As we have remarked, the Yγ satisfy the twisted group algebra YγYγ′ = (−1)^{⟨γ,γ′⟩} Yγ+γ′ (19.12) They therefore generate an algebra isomorphic to the (twisted) holomorphic functions on the algebraic torus Tc = Γ*⊗C*.”
- 自译：“最后，让我们指出 $\Mm$ 上的超凯勒度规可以怎样构造。我们已经看到，平坦联络模空间上的全纯函数 $\Yy_\gamma$ 是具有简单 Poisson 括号的 Darboux 函数。这意味着，全纯辛形式 $\omega_\zeta$ 实际上正比于 $\omega_\zeta=C^{st}\frac{d\Yy_{\bar\gamma_s}}{\Yy_{\bar\gamma_s}}\wedge\frac{d\Yy_{\bar\gamma_t}}{\Yy_{\bar\gamma_t}}$（19.10）。它是恰当的全纯辛形式；而且由于 KS 变换是辛变换，它跨边缘稳定墙连续。用与求解 Hitchin 系统同类的论证可知，$\varpi_\zeta$ 作为 $\zeta$ 的函数有三项 Laurent 展开（即式 (19.9)）：$\omega_\zeta=-\frac{i}{2\zeta}\omega_++\omega_3-\frac{i}{2}\zeta\omega_-$（19.11），于是我们可以从凯勒形式 $\omega_3$ 提取出 $\Mm$ 上的超凯勒度规。人们或许担心，该度规跨边缘稳定墙时会极其不连续，也就是在 Hitchin 纤维化 $\pi:\Mm\to\mathcal B$ 下 $MS(\gamma_1,\gamma_2)$ 的像上不连续；然而事实并非如此，原因正是 4d KSWCF。的确，KSWCF 最初的物理论证正是：从物理考虑度规必须连续，而这一连续性蕴含 4d KSWCF [91]。现在把这一点与把 $\Yy_\gamma$ 解释为类 cluster 坐标联系起来。正如已提到的，$\Yy_\gamma$ 满足扭群代数 $\Yy_\gamma\Yy_{\gamma'}=(-1)^{\langle\gamma,\gamma'\rangle}\Yy_{\gamma+\gamma'}$（19.12），因此它们生成的代数同构于代数环面 $T_c=\Gamma^*\otimes\mathbb C^*$ 上的（扭）全纯函数代数。”
- 现译（`chunk_30.tex:129–153`）：与自译几乎逐字对应；"is proportional to" 译“正比于”、“properly holomorphic symplectic”译“真正全纯辛的”、“One should worry...”译“人们或许会担心”，(19.10)/(19.11)/(19.12) 公式与编号一致。
- 判定：**一致**（仅“properly”的语气、“terribly”的强度词处理略有出入，不构成信息差）。

块 B 小结：现译在公式、编号、术语（扭群代数、类 cluster 坐标、边缘稳定墙、Hitchin 纤维化）上全部正确；重跑未发现任何实质差异。

## 范围判定

**判定：`需返工`（返工量很小，属“定点修补”级别，不是重译）。**

按严重度排序的返工清单：

1. **（硬伤）chunk_26 记号与批注失实**：`chunk_26.tex:460/471/476/481/485`、`chunk_27.tex:11–17/48` 的 `\phi_2` → `\varphi_2`；删除/改写 `chunk_26.tex:485` 中“p.172 整页都是直立 phi、原文有意区分两个字母”的失实断言。
2. **（硬伤）chunk_28 整段漏译**：在 `chunk_28.tex:285` 前补译 p188 首段（封闭方程组 / BPS 射线上指数小 / 迭代法 / §18.7 预告）。
3. **（重要）chunk_26 边注漏译**：补译 p172 “5 个不共线点的模空间”一条为脚注。
4. **（轻微）** `chunk_25.tex:326` 可补 “在 $\vartheta_\pm$ 处”（现译“两侧”已不失真）；`chunk_27.tex:40` 图注内边注转脚注；`chunk_27.tex:344/347/352` 恢复 `\check M/\check r`；`chunk_32.tex:20` 恢复文献 [71] 原文拼写。

其余 6 块（chunk_25、29、30、31、32 及 chunk_27 的公式部分）经逐式核对可直接入库：(16.15)–(19.19) 的全部编号式、178 条文献、附录与致谢均与原文一致；作者边注、占位符（“Section ***”“FIGURE OF THE TREE”）、原文笔误（“mapp”“tehories”“his D. Gaiotto”“ω3 is the Kähler metric”）都按 BRIEF 作了“照录 + 批注”的正确处理。

**结论（一段话）**：这 8 块译文整体质量足以作为成品入库——公式层几乎无懈可击（约 200 个编号式逐一核对无一处符号/上下标/编号错误），术语、批注体例、文献表都严格遵守 BRIEF；但**目前还不能直接签收**：chunk_26 把二次微分 $\varphi_2$ 改成了 $\phi_2$ 并配了一条与原文页面对不上的“批注”，chunk_28 又整段漏译了 p188 关于“为什么可以迭代求解”的关键衔接段，这两处（外加一条漏译的边注）会让读者在 §17.4 与 §18.7 两处读到错误或断裂的内容。按上述清单定点修补（约 4 处 tex 改动，不涉及公式重排与全书重译）后即可入库；不建议以当前状态直接发布。
