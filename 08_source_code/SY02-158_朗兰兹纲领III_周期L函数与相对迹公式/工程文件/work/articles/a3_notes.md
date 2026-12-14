# a3 分篇笔记 — Dipendra Prasad, *Homological aspects of branching laws*

- 作者：Dipendra Prasad
- 底本：*The Langlands Program III: Periods, L-Functions, and the Relative Trace Formula*, PSPM 112.3 (2025)
- 印刷页：201–233；PDF 页：214–246（偏移 +13）
- 内容定位：p-adic 群分支律的同调面向（Ext、Euler–Poincaré 特征、投射限制），以 GGP 对为主，附 Bessel 子群、经典群 EP、Kazhdan/Waldspurger 积分与 GL2 三重积算例。

> 原文无编号小节，只有 §1–§14；下面的“结构图”到节级，句内标出节内主要板块。页码均为印刷页。

## 一、结构图

| 节 | 印刷页 | 一句话内容 |
|---|---|---|
| §1 Introduction | 202–205 | 分支律从 Hom 到 Ext/EP：$EP_H[\pi_1,\pi_2]$ 的定义与有限性；局部有限生成（Definition 1.1）与 Aizenbud–Sayag 定理（Theorem 1.2、Corollary 1.3）；GGP 背景、Bessel 模型动机、Weil 表示/Howe 对应的展望。 |
| §2 Branching laws from $GL_{n+1}(F)$ to $GL_n(F)$ | 205–207 | generic 情形的 Hom≅C（Theorem 2.1）；EP=dim Wh·dim Wh（Theorem 2.2），Bernstein–Zelevinsky 过滤与 Lemma 2.4；高次 Ext 消失（Theorem 2.5）与非 generic 例子（Remark 2.6）。 |
| §3 An erratum to Kunneth Theorem from [Pr3] | 207–210 | 原 Kunneth 定理在旧普遍性下不成立；Frobenius 互反（Lemma 3.1）、诱导投射（Cor. 3.2）、张量投射（Lemma 3.3）；修正版 Theorem 3.5 与 EP 乘积（Cor. 3.6）。 |
| §4 Bessel subgroup | 210–211 | Bessel 子群/模型与 Gelfand–Graev–Bessel 表示的定义；局部有限生成与投射性（Proposition 4.1、Corollary 4.2）。 |
| §5 What does the restriction really looks like! | 212–215 | 按 Bernstein 块考察限制：$GL_{n+1}\to GL_n$ 的块分量（Prop. 5.1）与经典群类比（Prop. 5.2）；Chan–Savin 的块投射刻画（Thm. 5.4）与 Chan 的全局分类（Thm. 5.6）。 |
| §6 A theorem of Roche and some consequences | 215–216 | Roche 条件、不可约性/范畴等价（Theorem 6.1、Remark 6.2）；generic L-packet 限制的 universal principal series 块（Proposition 6.3、Lemma 6.4、Remark 6.5）。 |
| §7 Euler–Poincaré characteristic for classical groups | 217–219 | Bessel Ext 化为 GGP 对（Proposition 7.1）；$EP_{SO(V')}$ 的 Whittaker×Bessel 分解（Theorem 7.2，证明用 Moeglin–Waldspurger 过滤）；未分歧扭转族中的局部常值（Corollary 7.3）。 |
| §8 Local constancy of the Euler–Poincaré characteristic | 219–221 | 不依赖 Bernstein–Zelevinski 过滤的直接证明（Proposition 8.1）。 |
| §9 EP characteristic for the group case: Kazhdan orthogonality | 221 | 群情形 $H=G$ 的 Kazhdan 正交性积分公式（Theorem 9.1）。 |
| §10 An integral formula of Waldspurger | 222 | Bessel 情形 $V=X+D+W+Y$ 的 Waldspurger 字符积分（Theorem 10.1）。 |
| §11 Conjectured EP formula | 222–225 | 标准模与 $EP_{\operatorname{Bes}}$ 猜想（Conjecture 11.1）；标准模 Hom 比较（Theorem 11.3）、Ext 不等式（Cor. 11.5）与条件性积分公式（Theorem 11.6）。 |
| §12 The Schneider–Stuhler duality theorem | 225 | Ext 对偶定理（Theorem 12.1）：$Ext^i_G[\pi,\pi']$ 与 $Ext^j_G[\pi',D(\pi)]$ 配对。 |
| §13 An example: triple products for $GL_2(F)$ | 225–230 | 由 $SO_4\to SO_3$ 化为 $PGL_2$ 的 $Ext^i[\pi_1\otimes\pi_2,\pi_3]$：EP（Prop. 13.1）、高次消失（Cor. 13.2）、投射性（Prop. 13.4）、Bessel 模型投射（Cor. 13.5）、子模分类（Prop. 13.8）与一批备注。 |
| §14 Template from algebraic geometry | 230 | 六条代数几何类比：有限性/消失、半连续性、Riemann–Roch、Kodaira 消失、Serre 对偶、$P^d$ 的特殊地位。 |

致谢 p.231；References p.231–233。

## 二、编号条目清单

页码为印刷页；证明跨页时只在陈述页后括注。

| 编号 | 页 | 一句话 |
|---|---|---|
| Definition 1.1 | 204 | 局部有限生成表示的三个等价条件（Hecke 模有限生成、含于有限生成 G-模、每个 Bernstein 分量有限生成）。 |
| Theorem 1.2 (Aizenbud–Sayag) | 204 | 球对且有限重数已知时，不可约容许表示限制到 H 局部有限。 |
| Corollary 1.3 | 205 | $Ext^i_H[\pi_1,\pi_2]$ 有限维，且超过 H 的分裂秩后为零。 |
| Theorem 2.1 | 205 | 两个 generic 不可约表示之间 $Hom_{GL_n}[\pi_1,\pi_2]\cong\mathbb C$。 |
| Theorem 2.2 | 205 | 有限长 $\pi_1,\pi_2$：$EP_{GL_n}[\pi_1,\pi_2]=\dim Wh(\pi_1)\dim Wh(\pi_2)$。 |
| Corollary 2.3 | 206 | 不可约情形 EP 只取 0,1（非负）。 |
| Lemma 2.4 | 206 | $GL_d$ 有限长 $V,W$ 在 $d>0$ 时 $EP[V,W]=0$；$d=0$ 时为 $\dim V\dim W$。 |
| Theorem 2.5 | 206 | 两个 generic 不可约表示的高次 Ext 全消失（Chan–Savin）。 |
| Remark 2.6 | 206–207 | 有 Hom≠0 而 EP=0 的对，故必有正次数 Ext 非零。 |
| Lemma 3.1 | 207 | 最基本的 Frobenius 互反 $Hom_G[ind_K^G E,F]\cong Hom_K[E,F]$。 |
| Corollary 3.2 | 207 | 紧开 $K$ 时 $ind_K^G E$ 为投射模。 |
| Lemma 3.3 | 207 | $P_1,P_2$ 光滑投射则 $P_1\boxtimes P_2$ 对 $G_1\times G_2$ 投射。 |
| Remark 3.4 | 208 | 与 [APS] Lemma 5.14 的论证类似。 |
| Theorem 3.5 | 208 | **修正版 Kunneth 定理**：两种有限长/约化条件下 Ext 的 Kunneth 分解。 |
| Corollary 3.6 | 210 | 两 EP 有定义时乘积 EP 有定义且等于乘积。 |
| Proposition 4.1 | 210–211 | Gelfand–Graev–Bessel 表示局部有限生成；$\rho$ 尖点且 $SO(W)$ 非分裂 $SO_2$ 时投射。 |
| Corollary 4.2 | 211 | 余维1的 $ind_{SO(W)}^{SO(V)}(\rho)$ 局部有限生成及投射情形。 |
| Proposition 5.1 | 212 | 不交尖点支撑的 $GL_n$ 块上，限制分量等于 Gelfand–Graev 表示的块分量（故投射）。 |
| Proposition 5.2 | 213 | 经典群类比：Gelfand–Graev–Bessel 表示的块分量。 |
| Remark 5.3 | 213 | Prop. 5.1 中 generic 假设不可去；Prop. 5.2 不需要 generic。 |
| Theorem 5.4 | 213 | Chan–Savin：块内投射 $\Leftrightarrow$ $\pi$ generic 且块内所有不可约商 generic；块内唯一性；Iwahori 块重数≤1 的投射模仅两种。 |
| Remark 5.5 | 213–214 | 待解决的问题：非投射块分类、投射维数。 |
| Theorem 5.6 | 214 | Chan：全局投射 $\Leftrightarrow$ 本质平方可积，或 $n+1=2d$ 且 $\pi=\pi_1\times\pi_2$（$\pi_i$ 尖点）。 |
| Remark 5.7 | 214 | 用非 tempered GGP 与 [Chan2]、Saad 的结果讨论 Theorem 5.6。 |
| Remark 5.8 | 214–215 | 离散序列限制投射，并引 Chen 的预印本。 |
| Theorem 6.1 (Alan Roche) | 215 | Roche 条件下 $Ind_P^G(\rho)$ 不可约，抛物诱导给出 Bernstein 分量等价。 |
| Remark 6.2 | 215 | 用几何引理把 Roche 条件改写为 Jacquet 模中含 $\rho$ 重数1且无其他未分歧扭转。 |
| Proposition 6.3 | 215–216 | generic L-packet 表示限制的块分量为 universal principal series，投射且与 $\pi_1$ 无关。 |
| Lemma 6.4 | 216 | 有限生成交换代数上每点纤维秩1 $\Rightarrow$ 秩1投射模。 |
| Remark 6.5 | 216 | Prop. 6.3 适用于含 $GL_n$ 尖点表示的块。 |
| Proposition 7.1 | 217 | Bessel Ext 与 $SO(V)$ 上的 Ext 相互转化（取合适的 $\tau$）。 |
| Theorem 7.2 | 217（证明至 219） | $EP_{SO(V')}[\sigma,\sigma']=\dim Wh(\pi_0)\dim Wh(\pi_0')\dim EP_{\operatorname{Bes}}[\sigma_0,\sigma_0']$。 |
| Corollary 7.3 | 219 | 未分歧扭转族中的 EP 局部常值。 |
| Proposition 8.1 | 219（证明至 221） | 局部有限生成假设下，主系列族参数的 EP 不变性（直接证明）。 |
| Theorem 9.1 | 221 | Kazhdan 正交性：$EP_G[\pi,\pi']$ 等于椭圆共轭类上字符乘积的积分。 |
| Theorem 10.1 | 222 | Waldspurger 字符积分 $c(\sigma,\sigma')$ 为有限个绝对收敛积分之和；超尖点/ tempered 情形等于 Bessel Hom 维数。 |
| Conjecture 11.1 | 223 | (1) tempered Bessel 高次 Ext 消失；(2) 有限长 $EP_{\operatorname{Bes}}$ 等于 Waldspurger 型积分。 |
| Remark 11.2 | 223 | 相关进展（Beuzart-Plessis、Prop. 7.1 的基本情形、Wan 的一般公式、Chen 的预印本）。 |
| Theorem 11.3 | 223 | 标准模的 Hom 空间三种维数相等（Moeglin–Waldspurger / Gan–Ichino / Chan）。 |
| Remark 11.4 | 223 | 推广 AGRS 多重性1到标准模；但仅标准模成立，一般主系列不成立。 |
| Corollary 11.5 | 224 | 标准模的 Ext 维数不等式，导出高次消失。 |
| Theorem 11.6 | 224（证明至 225） | 在 tempered 高次 Ext 消失假设下，所有有限长表示的 EP 积分公式成立。 |
| Theorem 12.1 | 225 | Schneider–Stuhler 对偶：$Ext^{d(\pi)}_G[\pi,D(\pi)]\cong\mathbb C$ 且配对非退化。 |
| Proposition 13.1 | 226 | $EP_{PGL_2}[\pi_1\otimes\pi_2,\pi_3]=1$，全离散序列且 JL 三重积 Hom 非零时为例外。 |
| Corollary 13.2 | 226 | 不可约无限维情形 $Ext^i_{PGL_2}[\pi_1\otimes\pi_2,\pi_3]=0$（$i>0$）。 |
| Remark 13.3 | 226–227 | Cai–Fan 的推广：$Ext^i_{GL_2}[\Pi,\mathbb C]=0$（$i\ge1$）。 |
| Proposition 13.4 | 227 | $\pi_1\otimes\pi_2$ 何时为 $PGL_2$ 投射模（例外为 $\pi_1\cong\chi\pi_2^\vee$）。 |
| Corollary 13.5 | 228 | $ind_T^{PGL_2}(\chi)$ 投射 $\Leftrightarrow$ $\chi^2\neq1$。 |
| Remark 13.6 | 228 | Cor. 13.5 补上 Cor. 4.2 排除的分裂 $SO_2$ 情形；除 Iwahori 块外均投射。 |
| Remark 13.7 | 228 | Cor. 13.5 与 Conj. 11.1(1) 的差别：投射要求全部不可约 $\pi'$，猜想只对特定 $\pi'$。 |
| Proposition 13.8 | 229 | $\pi_1\otimes\pi_2$ 的不可约子模分类：超尖点（作为商）与 Steinberg（特定条件）。 |
| Remark 13.9 | 229 | 与 $GL_{n+1}\to GL_n$ 对比：Chan 证明那里 Hom$[\pi_2,\pi_1]\neq0$ 迫使两者一维。 |
| Remark 13.10 | 229 | 对角 $PGL_2$ 限制的块依赖 $\pi$；Iwahori 块有 4 个不同投射模。 |
| Remark 13.11 | 230 | 重数≤1 的投射模分类问题；$GL_n$ 有两个，$PGL_2$ 有四个；一般约化群情形开放。 |
| §14 (1)–(6) | 230 | 未编号的六条代数几何模板。 |

## 三、本篇卡片清单

| slug | 类型 | 标题 | 印刷页 | 一句话 |
|---|---|---|---|---|
| `a3-homological-branching` | concept | 分支律的同调面向与几何模板 | 203–205、230 | Ext/EP 框架、局部有限生成与 Aizenbud–Sayag，以及 §14 六条几何类比。 |
| `a3-gl-branching` | concept | GL(n+1) 到 GL(n) 的分支 | 205–206、213–214 | generic Hom≅C、EP=Wh 乘积、BZ 过滤与 Chan–Savin/Chan 投射分类。 |
| `a3-kunneth-erratum` | concept | Kunneth 定理勘误 | 207–210 | Savin 指出的旧版错误、修正版 Thm. 3.5 的条件与 Ext/EP 乘积。 |
| `a3-kunneth-proof` | derivation | Kunneth 修正版的证明 | 208–209 | 用有限生成投射分解、张量积复形与抽象 Kunneth 定理重构 Thm. 3.5 证明。 |
| `a3-bessel-subgroup` | concept | Bessel 子群与 Bessel 模型 | 210–211 | Bessel 子群/模型、Gelfand–Graev–Bessel 表示的局部有限生成与投射性。 |
| `a3-roche-theorem` | concept | Roche 定理与通用主系列 | 215–216 | Roche 条件、范畴等价、generic L-packet 限制的 universal principal series 块。 |
| `a3-classical-ep` | concept | 经典群的 EP 与局部常值性 | 217–221 | Prop. 7.1 的 Bessel 化归、Thm. 7.2 的 EP 分解、Cor. 7.3/Prop. 8.1 的局部常值。 |
| `a3-integral-formulas` | concept | Kazhdan 与 Waldspurger 公式 | 221–222 | 群情形 Kazhdan 正交性积分与 Bessel 情形的 Waldspurger 字符积分。 |
| `a3-ep-conjecture` | concept | EP 公式猜想 | 222–225 | Conj. 11.1，以及标准模比较 Thm. 11.3/Cor. 11.5 与条件性 Thm. 11.6。 |
| `a3-duality` | concept | Schneider–Stuhler 对偶定理 | 225 | Ext 对偶与 $d(\pi)$、Aubert–Zelevinsky 对偶；配对非退化。 |
| `a3-triple-product` | concept | GL2 三重积与 PGL2 分支 | 226–229 | Prop. 13.1/13.4/13.8、Cor. 13.2/13.5 与 4 个 Iwahori 投射模。 |

## 四、术语对照

| 英文 | 中文（正式/暂译） |
|---|---|
| branching law | 分支律（正式） |
| locally finitely generated representation | 局部有限生成表示（正式；原文亦称 locally finite） |
| Euler–Poincaré characteristic / pairing | Euler–Poincaré 特征 / 配对（正式；可译欧拉–庞加莱特征） |
| Whittaker model / Whittaker dimension | Whittaker 模型 / Whittaker 维数（通用音译） |
| Bernstein component / block | Bernstein 分量 / Bernstein 块（通用） |
| cuspidal datum | 尖点数据（正式） |
| cuspidal / supercuspidal | 尖点 / 超尖点（正式） |
| tempered | tempered（通用；可译缓增） |
| generic | generic（通用；可译泛型） |
| mirabolic subgroup | mirabolic 子群（原文术语，暂译） |
| Gelfand–Graev representation | Gelfand–Graev 表示（通用） |
| Bessel subgroup / Bessel model | Bessel 子群 / Bessel 模型（通用） |
| Gelfand–Graev–Bessel representation | Gelfand–Graev–Bessel 表示（通用） |
| universal principal series | 通用主系列（暂译） |
| Kunneth theorem | Kunneth 定理（原文拼写；亦作 Künneth 定理） |
| Aubert–Zelevinsky dual | Aubert–Zelevinsky 对偶（通用） |
| standard module | 标准模（正式） |
| germ expansion | 芽展开 / germ 展开（暂译） |
| strongly regular elliptic conjugacy class | 强正则椭圆共轭类（暂译） |
| local constancy | 局部常值性（正式） |
| Azumaya algebra | Azumaya 代数（通用） |
| essentially square integrable | 本质平方可积（暂译） |
| L-packet | L-包（通用） |
| Jacquet module | Jacquet 模（通用） |
| Grothendieck group | Grothendieck 群（通用） |

## 五、存疑、勘误与未覆盖

### 1. Kunneth 定理的 erratum（重点记录）

- 原文 §3 开头明确：**G. Savin 指出 [Pr3] 中断言的 Kunneth 定理在原文的普遍性下不成立**（p.207）。原书因此“state and prove a corrected version here”，并说明证明只是 [Pr3] 证明的小变体、补充了更多细节。
- 修正版 **Theorem 3.5** 的假设是：(1) $E_1,F_1$ 有限长且 $G_1$ reductive p-adic；或 (2) $E_1,E_2$ 有限长且 $G_1,G_2$ 均 reductive p-adic。结论为 $Ext^i_{G_1\times G_2}[E_1\boxtimes E_2,F_1\boxtimes F_2]\cong\bigoplus_{i=j+k}Ext^j_{G_1}[E_1,F_1]\otimes Ext^k_{G_2}[E_2,F_2]$。
- 原书**没有给出原版命题的反例**，也没有说明原版究竟在哪些表示上失败；只把 Savin 的指正作为勘误依据。因此本集把“原版不成立”记作原文声明（卡片 `a3-kunneth-erratum` 的 Erratum statement），未补反例。
- 证明的微妙点是 Lemma 3.3：$Hom_{G_2}(P_2,\tau)$ 未必是光滑 $G_1$-模，取光滑向量不正合；原文用 $K_1$-不变向量与交换图补足。证明中约化性只用于 $G_1$ 上光滑表示范畴的诺特性（[BZ1] Theorem 4.19），作者在括号中自问是否必要（p.209）。
- Corollary 3.6 的 EP 乘积公式依赖 Theorem 3.5，且需先假设两个单群 EP 有定义。

### 2. 底本疑似排印/文本层问题

- p.204（PDF 217）Theorem 1.2 中 “H has **on** open orbit” 疑为 “an open orbit”。未改底本，卡片按原意改写。
- p.216（PDF 229）Proposition 6.3 的证明出现 “by **Theorem 5.1** in the case of $GL_{n+1}(F)$”；全篇无编号 Theorem 5.1，按上下文疑指 Theorem 2.1 或早前某个结果。存疑，未在卡中把它当作独立编号。
- p.208–209（PDF 221–222）文本层把直和符号提取成 U+000B（`\u000b`）；这是 PDF 文本层问题，不是原文数学错误。卡片公式按语义写作 $\bigoplus$。
- p.230（PDF 243）§14 第 (5) 条 Serre 对偶公式中 $\omega_x$ 疑为 $\omega_X$ 的排印问题（小写 x）。
- p.219（PDF 232）/p.226（PDF 239）等处 §11 开头与 §13 引言的 “tempered 高次 Ext 应消失 / Hom 通常为 0” 是作者明确称为预期并随后修正的说法，不是已证定理；卡片均按原文区分。
- p.223（PDF 236）Conjecture 11.1 的编号与状态：原文仍编号为猜想，但 Remark 11.2 与 Theorem 11.6 前文称 Chen 的预印本 [Chen] 已证明所有经典群的高次 Ext 消失，使 Theorem 11.6 “unconditional”。卡片保留猜想编号与假设表述，同时在 key_points/pitfalls 中记录这一进展，避免把猜想直接改称定理。

### 3. 未单独出卡的内容

- §1 末尾关于 Weil 表示、Howe 对应与一般球簇/几何情形的展望（p.205）未单独出卡；其 Hom/Ext/EP 框架已收入 `a3-homological-branching`。
- §5 中 Proposition 5.1/5.2、Remark 5.3/5.5/5.7/5.8 的证明细节未单独出卡，仅在 `a3-gl-branching` 的 key_points 概述，并在本清单列出全部编号。
- §6 的 Remark 6.2/6.5 未单独出卡（已作 `a3-roche-theorem` 的 key_points）。
- §13 的 Remark 13.3、13.6、13.9–13.11 与部分证明细节未单独出卡（13.6/13.7/13.10/13.11 的关键事实已收入 `a3-triple-product` 的 key_points/pitfalls）。
- 各定理的完整证明步骤：卡片按 `complete/sketch/cited/none` 忠实标注，sketch 均带 `gap_note`；完整证明需回原文或所引文献。
- §14 未单独出卡，六条模板作为 `a3-homological-branching` 的 key_point 与 summary 的一部分。

### 4. 其他待核

- p.212–213 §5 的 Proposition 5.2 叙述中“$W_0\subset W$ 且 $W_0^\perp$ 为奇维双曲空间”与 Proposition 4.1 的 $SO(W)$ 非分裂 $SO_2$ 假设之间的对应，文本只说“no condition on $\rho_0$”，具体技术条件见 [Mo-Wa]；本卡按原文转录，未补。
- 卡片引用文献缩写（[Pr3]、[Pr2]、[CS1]–[CS3]、[Chan]、[Chan2]、[Mo-Wa]、[Wa]、[Wa1]、[GGP]、[GGP2]、[AS]、[NP]、[Sch-Stu]、[CF]、[CF2]、[BS]、[Chen] 等）均按底本 References 原样，未核对原始文献。

## 六、复核记录

- 2026-12-15 | sy02-158/concept/a3-bessel-subgroup | Proposition 4.1 原文 p.210–211 有完整证明，status sketch→complete（并去除含控制字符的 gap_note）。
- 2026-12-15 | sy02-158/concept/a3-classical-ep | Theorem 7.2（p.217–219）与 Proposition 8.1（p.219–221）原文均有完整证明，status sketch→complete。
- 2026-12-15 | sy02-158/concept/a3-ep-conjecture | Theorem 11.6（p.224–225）原文完整证明，status sketch→complete。
- 2026-12-15 | sy02-158/concept/a3-kunneth-erratum | Lemma 3.3（p.207–208）与 Theorem 3.5（p.208–209）原文均有完整证明，status sketch→complete；删除含控制字符（\t/\r）的 gap_note。
- 2026-12-15 | sy02-158/concept/a3-roche-theorem | Proposition 6.3（p.215–216）原文完整证明，sketch→complete；Theorem 6.1 为 Roche 定理且原书只陈述，none→cited。
- 2026-12-15 | sy02-158/concept/a3-triple-product | Proposition 13.4（p.227）与 Corollary 13.5（p.228）原文完整证明，sketch→complete；修复 gap/provenance 中 \v/\n 控制字符（$\vee$、$\nu^2$、$\neq$）。
- 2026-12-15 | a3 全部卡（术语统一） | 依 TERMS.tsv：未分歧→非分歧、tempered→缓增；未改 slug/引文。
