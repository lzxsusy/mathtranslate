# a8 分篇笔记：Chao Li, *Geometric and arithmetic theta correspondences*

- **作者**：Chao Li
- **篇名**：Geometric and arithmetic theta correspondences
- **底本**：*The Langlands Program III: Periods, L-Functions, and the Relative Trace Formula*, PSPM 112.3 (2025)
- **印刷页**：413–441（PDF 页 426–454；印刷页 = PDF 页 − 13）
- **内容定位**：IHES 2022 暑期学校讲义扩展稿；以酉群为例回顾经典 theta 对应，并介绍几何 theta 对应与算术 theta 对应（Kudla 纲领）的近期定理及应用。

## 1. 结构图（节号 → 印刷页 → 内容）

| 节号 | 印刷页 | 内容 |
|---|---|---|
| §1 Introduction | 413–414 | Kudla 纲领的三个核心猜想（Chow 群/算术 Chow 群中的模性、算术 Siegel–Weil 公式、算术内积公式）；经典/几何/算术 theta 对应“三部曲”(Table 1)；以酉群为主，应用涉及 Hodge、Tate、BSD、Beilinson–Bloch 猜想。 |
| §2 Classical theta correspondence (recap) | 414–420 | 经典 theta 对应的回顾。 |
| §2.1 Weil representation | 414–415 | 二次扩张、酉对偶对、Weil 表示及 S(V^n) 上的薛定谔模型。 |
| §2.2 Theta lifting | 415–416 | 双变量 theta 函数、theta 分布、由 Petersson 内积定义的 theta 提升与全局 theta 提升。 |
| §2.3 Siegel–Weil formula | 416–417 | theta 积分、Weil 收敛条件、Siegel Eisenstein 级数、Theorem 2.3.1。 |
| §2.4 Rallis inner product formula | 417–419 | doubling 方法、局部 doubling zeta 积分、Theorem 2.4.1。 |
| §2.5 Theta dichotomy in the equal rank case | 419–420 | 等秩 m=2n 时 Rallis 公式给出的全局非零判据、局部 theta 二分与 epsilon 二分；由 L(1/2,π)=0 转向中心导数 L′(1/2,π)。 |
| §3 Geometric theta correspondence | 420–426 | 几何 theta 对应（Kudla–Millson 理论）。 |
| §3.1 Unitary Shimura varieties | 420–421 | 标准不定 Hermite 空间、酉 Shimura 簇 X_K、全定非相干空间、几何/算术二分、Remark 3.1.1–3.1.2。 |
| §3.2 Special cycles | 421–422 | 特殊除子、特殊闭链、奇异时的 tautological 线丛修正、加权特殊闭链。 |
| §3.3 Kudla's generating function (arithmetic theta function) | 422–423 | Kudla 生成函数 Z(τ,φ)_K 及其 adelization，作为取值 CH^n(X) 的算术 theta 函数；与经典 theta 函数的两处关键改动。 |
| §3.4 Geometric modularity | 423–424 | 取上同调类得几何 theta 函数；Kudla–Millson Schwartz 形式与 Theorem 3.4.1；Remark 3.4.2。 |
| §3.5 Geometric theta lifting | 424 | Kudla–Millson 几何 theta 提升及其像 Θ^{KM}_V(π)。 |
| §3.6 Geometric Siegel–Weil formula | 424–425 | 归一化几何体积与 Siegel Eisenstein 级数的等同（Theorem 3.6.1）。 |
| §3.7 Geometric inner product formula | 425–426 | 几何内积、几何内积公式（Theorem 3.7.1）、Example 3.7.2 及应用。 |
| §4 Arithmetic theta correspondence | 426–436 | 算术 theta 对应（Kudla 纲领）。 |
| §4.1 Arithmetic modularity conjecture and Arithmetic theta lifting | 426–427 | Conjecture 4.1.1、已知情形（Liu、Xia 等）、算术 theta 分布与算术 theta 提升、等型部分刻画。 |
| §4.2 Special cycles on integral models | 427–428 | 算术 Chow 群中的模性问题、PEL 型辅助 Shimura 簇、正则整模型、算术特殊闭链。 |
| §4.3 Modularity in arithmetic Chow groups | 428–431 | 整模型与算术特殊除子的模性（Theorem 4.3.1，除子情形）；算术 Borcherds 乘积；应用与高余维公开问题（Remarks 4.3.2–4.3.5）。 |
| §4.4 Arithmetic Siegel–Weil formula | 431–434 | 算术次数、不相干 Eisenstein 级数、修正中心导数、Theorem 4.4.1 及其局部化证明；奇异部分与函数域情形（Remarks 4.4.2–4.4.4）。 |
| §4.5 Arithmetic inner product formula | 434–436 | Beilinson–Bloch 高度、Assumption 4.5.1、Theorem 4.5.2、显式公式、Theorem 4.5.4；p-adic 与 GGP 等应用（Remarks 4.5.3–4.5.7）。 |
| §4.6 Summary | 436 | Table 2：经典/几何/算术三部曲总结。 |
| Acknowledgments | 436 | 致谢。 |
| References | 437–441 | 参考文献。 |

## 2. 编号条目清单

> 原文无编号 Definition、Proposition、Lemma、Corollary；§2.5 的 theta 二分与 epsilon 二分以无编号正文陈述出现。

| 编号 | 印刷页 | 一句话 |
|---|---|---|
| Table 1 | 414 | 三部曲总表：经典（自守形式）、几何（上同调类，Kudla–Millson）、算术（代数闭链，Kudla 纲领）。 |
| Theorem 2.3.1 (Siegel–Weil formula) | 417 | 在 Weil 收敛条件下 E(g,s,φ) 在 s0=(m−n)/2 全纯，且 κ I(g,φ)=E(g,s0,φ)，m>n 时 κ=1/2，否则 κ=1。 |
| Theorem 2.4.1 (Rallis inner product formula) | 418–419 | theta 提升的 Petersson 内积等于 L(s0+1/2,π×χ)/b_{2n}(s0) 与归一化局部 doubling zeta 积分之积，对 (V,W^∨) 有 s0=(m−2n)/2。 |
| Remark 3.1.1 | 421 | Langlands 哲学下 X_K 的 étale 上同调对应 motivic L 函数应分解为 H 的自守 L 函数；标准不定情形出现 π 的标准 L 函数。 |
| Remark 3.1.2 | 421 | X_K 为 abelian type（非 PEL/Hodge type），缺模空间描述；其上同调/L 函数将由 Kisin–Shin–Zhu 借助内视分类计算。 |
| Theorem 3.4.1 (Geometric modularity) | 423 | [Z(g,φ)_K] 绝对收敛并定义 A^mp(G(A))⊗H^{2n}(X_K(C),C) 中的元素（Kudla–Millson）。 |
| Remark 3.4.2 | 424 | 闭链交数生成函数模性的发现源于 Hirzebruch–Zagier 的 Hilbert 模曲面工作。 |
| Theorem 3.6.1 (Geometric Siegel–Weil formula) | 425 | V anisotropic、n≤dim X_K=m−1 时 κ vol^∘([Z(g,φ)])=E(g,s0,φ_V)，s0=(m−n)/2、κ=1/2。 |
| Theorem 3.7.1 (Geometric inner product formula) | 425–426 | V anisotropic、2n≤dim X_K 时，几何 theta 提升的几何内积等于 L(s0+1/2,π×χ)/b_{2n}(s0) 与局部 zeta 积分之积，s0=(m−2n)/2。 |
| Example 3.7.2 | 426 | 当 2n=m−1 时提升为中间维闭链上同调类，几何内积联系交数与 L(1,π×χ)。 |
| Conjecture 4.1.1 (Arithmetic modularity) | 426 | Z(g,φ)_K 绝对收敛并定义 A^mp(G(A))⊗CH^n(X_K)_C 中的元素。 |
| Remark 4.1.2 | 426–427 | 正交情形的历史与已知结果（Borcherds、Zhang、Bruinier–Westerholt-Raum、Yuan–Zhang–Zhang 等）；一般情形在 Abel–Jacobi 单射假设下由 Kudla、Maeda 证明。 |
| Theorem 4.3.1 (Modularity in arithmetic Chow groups: the divisor case) | 430 | 除子情形 n=1：\hat Z_tot(τ,φ)_K 是取值于 \widehat{CH}^1(X_K^*) 的权 m、级 |disc F|、特征 η^m 的椭圆模形式（[BHK+20a, Theorem B]）。 |
| Remark 4.3.2 | 430 | 也可用 Kudla 的 Green 函数定义依赖 y=Im τ 的算术除子，生成函数成为非全纯模形式（[BHK+20a, Theorem 7.4.1]）。 |
| Remark 4.3.3 | 430 | Theorem 4.3.1 的证明用算术 Borcherds 乘积，需 F0=Q；F0≠Q 版本见 Qiu [Qiu22]，正交情形见 [HMP20]。 |
| Remark 4.3.4 | 430–431 | 算术除子生成函数的算术应用：算术基本引理、K3 曲面 Picard 秩跳跃、平均 Colmez 猜想等。 |
| Remark 4.3.5 | 431 | 高余维 n>1 的算术 Chow 群模性仍开放；需导出相交与坏约化/边界修正；[HM22]、[Mad22] 处理部分问题。 |
| Theorem 4.4.1 (Arithmetic Siegel–Weil formula: nonsingular terms) | 432–433 | m=n 时非奇异 T 的算术次数等于修正中心导数的 Fourier 系数；φ 在两个分裂位非奇异时整生成函数满足该等式并为非全纯 Hermite 模形式。 |
| Remark 4.4.2 | 433 | 算术 Siegel–Weil 公式奇异部分的精确表述仍是公开问题；常数项预期联系算术体积与 Dirichlet L 函数对数导数。 |
| Remark 4.4.3 | 433 | 为构造正则整模型，Theorem 4.4.1 在所有非分裂位固定 K；分裂位灵活性用于消去奇异项。 |
| Remark 4.4.4 | 434 | 函数域上 Feng–Yun–Zhang 证明酉群更高 Siegel–Weil 公式；数域上 r>1 未知。 |
| Assumption 4.5.1 | 434–435 | 关于 F/F0、π_v 的局部假设（2-adic 分裂、F0≠Q、实位全纯离散级数、有限位 tempered、分歧/惰性位条件）。 |
| Theorem 4.5.2 (Arithmetic inner product formula) | 435 | 在 Assumption 4.5.1、ε(π)=−1 且 Conjecture 4.1.1 下，算术 theta 提升的内积等于 L′(1/2,π)/b_{2n}(0) 与局部 zeta 积分之积；L′(1/2,π)≠0 ⇒ Θ_V(π)≠0，逆需内积非退化。 |
| Remark 4.5.3 | 435 | 显式化局部 doubling zeta 积分得到含 C_n、S_π 的乘积公式；与 GRH、Beilinson Hodge index 猜想相容。 |
| Theorem 4.5.4 (Application to the Beilinson–Bloch conjecture) | 436 | 对满足 Assumption 4.5.1 的 π，若 ord_{s=1/2} L(s,π)=1 且 K 足够小，则 rank CH^n(X)_{m_π}^0 ≥ 1。 |
| Remark 4.5.5 | 436 | Disegni–Liu 证明 p-adic 算术内积公式，联系 p-adic L 函数中心导数与 p-adic 高度配对，推出 Bloch–Kato Selmer 群秩下界。 |
| Remark 4.5.6 | 436 | Xue 用 n=1 算术内积公式与 U(2)×U(2) 的 GGP 猜想证明 U(2)×U(3) 算术 GGP 的内视情形。 |
| Remark 4.5.7 | 436 | W 奇维时 Liu 定义混合算术 theta 提升并猜测相应算术内积公式。 |
| Table 2 | 436 | 经典/几何/算术三部曲的 theta 函数、Siegel–Weil 公式、内积公式汇总。 |

**无编号陈述（§2.5）**：局部 theta 二分（唯一局部 Hermite 空间 V_v=V_v(π_v) 使 Z_v^∘(0)≠0）、有限非分裂位的 epsilon 二分（p.419），以及整体相干/非相干二分与 ε(V_π)=ε(1/2,π)（p.420）。

## 3. 本篇卡片清单

| slug | 类型 | 标题 | 印刷页 | 一句话 |
|---|---|---|---|---|
| a8-weil-representation | concept | Weil 表示与薛定谔模型 | 414–415 | 酉对偶对 (U(W),U(V)) 的 Weil 表示及其在 S(V^n) 上的显式作用。 |
| a8-classical-theta-lift | concept | 经典 theta 提升 | 415–416 | theta 函数/分布、Petersson 内积提升与全局 theta 提升 Θ_V(π)。 |
| a8-siegel-weil-formula | concept | Siegel–Weil 公式 | 416–417 | 收敛条件下 theta 积分与 Siegel Eisenstein 级数特殊值的关系。 |
| a8-rallis-dichotomy | concept | Rallis 内积与 theta 二分 | 418–420 | Rallis 内积公式；等秩时全局非零判据、局部 theta/epsilon 二分。 |
| a8-unitary-shimura-variety | concept | 酉 Shimura 簇 | 420–421 | 标准不定/全定非相干 Hermite 空间给出的 X_K 及几何/算术二分。 |
| a8-special-cycles-generating-function | concept | 特殊闭链与 Kudla 生成函数 | 422–423 | 特殊除子/闭链、tautological 修正、加权闭链与 Kudla 生成函数。 |
| a8-geometric-modularity | concept | 几何模性定理 | 423–424 | 特殊闭链上同调类生成函数的模性（Theorem 3.4.1，Kudla–Millson）。 |
| a8-geometric-theta-lift | concept | 几何 theta 提升与内积公式 | 424–426 | Kudla–Millson 提升、几何 Siegel–Weil 公式与几何内积公式。 |
| a8-arithmetic-modularity-chow | concept | 算术模性与算术 Chow 群 | 426–430 | Conjecture 4.1.1、算术 theta 提升、整模型与除子情形 Theorem 4.3.1。 |
| a8-arithmetic-siegel-weil | concept | 算术 Siegel–Weil 公式 | 431–433 | 算术次数与修正中心导数的等同（Theorem 4.4.1）及局部化证明。 |
| a8-arithmetic-inner-product | concept | 算术内积公式及其应用 | 434–436 | Beilinson–Bloch 高度、Theorem 4.5.2/4.5.4、显式公式与猜想应用。 |
| a8-arithmetic-theta-lift-hom | derivation | 算术 theta 提升的等变刻画 | 426–427 | 在 Conjecture 4.1.1 下将 Θ 识别为 Hom_{H(A_f)}(Θ(π_f), CH^n(X)_C) 的元素。 |

共 12 张：概念卡 11 张、推导卡 1 张；slug 均以 `a8-` 开头，`related` 只链本篇已存在卡。

## 4. 术语对照

| 英文 | 中文 | 说明 |
|---|---|---|
| theta correspondence | theta 对应 | 既定 |
| Weil representation | Weil 表示 | 既定 |
| Schrödinger model | 薛定谔模型 | 既定 |
| metaplectic group | metaplectic 群 | 暂译（常保留英文） |
| theta lift / global theta lift | theta 提升 / 全局 theta 提升 | 既定 |
| theta dichotomy | theta 二分 | 既定 |
| epsilon dichotomy | epsilon 二分 | 既定 |
| Siegel–Weil formula | Siegel–Weil 公式 | 既定 |
| Rallis inner product formula | Rallis 内积公式 | 既定 |
| doubling method / doubling zeta integral | 加倍方法 / doubling zeta 积分 | 前者既定，后者暂译（保留 doubling） |
| coherent / incoherent hermitian space | 相干 / 非相干 Hermite 空间 | 既定 |
| standard indefinite | 标准不定 | 既定 |
| unitary Shimura variety | 酉 Shimura 簇 | 既定 |
| special cycle / special divisor | 特殊闭链 / 特殊除子 | 既定（“闭链”为 cycle 的一种译法） |
| tautological line bundle | tautological 线丛（重言线丛） | 暂译；本卡保留 tautological |
| Kudla generating function | Kudla 生成函数 | 既定 |
| arithmetic theta function | 算术 theta 函数 | 既定 |
| arithmetic Chow group | 算术 Chow 群 | 既定 |
| arithmetic intersection theory | 算术相交理论 | 既定 |
| Green current | Green 流 | 既定 |
| arithmetic special cycle | 算术特殊闭链 | 既定 |
| integral model / regular integral model | 整模型 / 正则整模型 | 既定 |
| toroidal compactification | 环面紧化 | 既定 |
| incoherent Eisenstein series | 不相干 Eisenstein 级数 | 既定 |
| coherent Eisenstein series | 相干 Eisenstein 级数 | 既定 |
| singular terms / nonsingular terms | 奇异项 / 非奇异项 | 既定 |
| arithmetic degree | 算术次数 | 既定 |
| Beilinson–Bloch height pairing | Beilinson–Bloch 高度配对 | 既定 |
| Kudla–Millson Schwartz form | Kudla–Millson Schwartz 形式 | 既定 |
| geometric theta lift / Kudla–Millson lift | 几何 theta 提升 / Kudla–Millson 提升 | 既定 |
| Borcherds product | Borcherds 乘积 | 既定 |
| genus class | 属类 | 既定 |
| hermitian half space | Hermite 上半空间 | 既定 |
| moment matrix | 矩矩阵 | 暂译 |
| splitting character | 分裂特征 | 暂译 |
| Weil constant | Weil 常数 | 既定 |
| Petersson inner product | Petersson 内积 | 既定 |
| Tamagawa measure | Tamagawa 测度 | 既定 |
| arithmetic Gan–Gross–Prasad conjecture | 算术 Gan–Gross–Prasad 猜想 | 既定 |
| endoscopic classification | 内视分类 | 既定 |
| Selmer group | Selmer 群 | 既定 |

## 5. 存疑、底本疑似排印错与未覆盖内容

### 5.1 文本层提取问题（引用与转写时已避开）
- 底本 PDF 文本层把若干数学符号抽出为异常字符：`F{F0`（应为 F/F0）、`pV, Wq`（应为 (V,W)）、`“`（等号）、`´`（负号）、`Z6`（Z^∘）、`pϕ`/`pVnq`（括号或帽子等）；本笔记与卡片的公式按数学含义重排，未逐字复制这些乱码。
- 页码页眉与印刷页一致（PDF 页 = 印刷页 + 13），无页码漂移。

### 5.2 底本疑似排印/用词问题（仅记，不改原文）
- p.415（PDF p.428）：`an skew-hermitian space` 疑应为 `a skew-hermitian space`。
- p.417（PDF p.430）：`If E(g,s,ϕ) is homomorphic at s=s0` 疑应为 `holomorphic`（上下文为全纯性）。
- p.425（PDF p.438）：`the first Cherm form of L_` 疑应为 `Chern form`。
- p.426（PDF p.439）：`motivates Kudla s arithmetic modularity conjecture` 中 `Kudla s` 疑缺失撇号（`Kudla's`）。
- 以上均属拼写/抽取层面；不影响卡片所引数学陈述。卡片 quote 均避开这些句子。

### 5.3 未覆盖内容
- 各主要定理的完整证明：Theorem 2.3.1、2.4.1、3.4.1、3.6.1、4.3.1、4.5.2、4.5.4 的证明细节均引外部文献，本卡只按原文记录证明状态与归因；Theorem 3.7.1、4.4.1 仅给证明路线，未展开局部计算。
- §4.2–§4.3 中整模型的完整构造（PEL 型辅助 Shimura 簇、Kottwitz/Krämer 条件、特殊同态模、边界除子与 Green 函数）仅作概述，未逐项单独成卡。
- §4.4 的局部算术 Siegel–Weil 公式（阿基米德位、Kudla–Rapoport 猜想、Kränner 模型）证明细节未展开。
- 正交群情形（仅在 §1、§3.1、§4.1 等处提及）与函数域类比（Remark 4.4.4）未单独成卡；§4.6 Table 2 已概括进本笔记与推导卡，未单独成卡。
- 参考文献、致谢未成卡。

## 复核记录

- 2026-12-15 | sy02-158/concept/a8-unitary-shimura-variety | 术语统一：“内视分类”改为“内窥分类”（2 处，与 a5/a6 一致） | 依据 p.421 (PDF p.434)
- 2026-12-15 | sy02-158/concept/a8-arithmetic-siegel-weil | 更正拼写“Kränner”为“Krämer”（2 处） | 依据 p.433 (PDF p.446)
- 2026-12-15 | sy02-158/concept/a8-arithmetic-modularity-chow | Theorem 4.3.1 陈述补回本节假设 F/F0 在 2 处非分歧、存在整体自对偶 Hermite 格、标准差取单位示性函数，删去笼统“等情形” | 依据 p.429–430 (PDF p.442–443)
