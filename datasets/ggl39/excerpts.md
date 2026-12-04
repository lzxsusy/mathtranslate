# 39 Ben-Zvi–Nadler 精译选段

> 原文：Ben-Zvi–Nadler, *Loop Spaces and Langlands Parameters*, arXiv:0706.0322v1 (2007)。以下三段按 PDF 页序选，[p.N] 是该段起页；英文为原文（去掉换行），中译为直译，术语从 `terms.tsv`。

---

## 1. 小圈空间的定义与动机 [p.21]

>

设 $X$ 是导出叠，$LX$ 是它的圈空间，并考虑把环路在基点求值所得的典范投影 $LX\to X$。人们也许会天真地希望：圈空间函子对映射到 $X$ 的态射满足某种下降。但和更传统的语境一样，把所有环路用局部环路粘起来是不可能的——单靠局部信息拼不出全部环路；若把「所有环路」限制为「小环路」，就能找到环路的局部版本。精确地说，考虑把一点送到该点常值环路的典范映射 $X\to LX$：定义 4.1 称 $X$ 的霍赫希尔德空间（或小圈空间）为 $HX=\hat{LX}_X$，即圈空间 $LX$ 沿常值环路 $X\to LX$ 的形式完备化。由于常值环路在圈旋转下保持，$LX$ 上的 $S^1$-作用下降到 $HX$。$X$ 为普通仿射概形时 $HX=LX$；$X=BG$ 时 $HBG=\hat G/G$，即形式群 $\hat G$ 在 $G$ 的伴随作用下的商。

术语注：small loop space 译「小圈空间」，与 Hochschild space（霍赫希尔德空间）同义；formal completion 译「形式完备化」，不译「形式补全」。

---

## 2. 周期化的关键：t 与 u 的认同 [p.29]

>

我们把 $R_X$ 看成 $S$-代数，其中 $u\in S$ 通过乘以 $t$ 作用。把分次代数 $R_X$ 中的 $t$ 可逆化，便得到 $D_X$ 的周期版本：$R_X[t^{-1}]\simeq D_X\otimes_k k[t,t^{-1}]$。在模范畴层面把 $t$ 可逆化，得到等价 $\mathrm{Lcoh}(X,R_X)\otimes_{k[t]}k[t,t^{-1}]\simeq\mathrm{Lcoh}(X,D_X)\otimes_k k[t,t^{-1}]$，这一步依赖相干 $D$-模上良滤过的存在性。为收尾，还需把 $u\in H^2(BS^1)$ 在 $S^1$-等变范畴 $\mathrm{Lcoh}(HX)^{S^1}$ 上的作用，与中心元 $t\in R^2_X$ 在 Rees 模上的作用（经推论 5.6 的拟等价）认同。原文说，这一认同是 $\Lambda$ 与 $S$ 的 Koszul 对偶、以及 $\Omega^{-\bullet}_X[d]=O_{HX}[\Lambda]$ 与 $S$-代数 $S\hookrightarrow R_X$ 的 Koszul 对偶之间明显相容性的推论。注 5.8 补充：要得到该推论的 $\mathbb{Z}$-分次版本，应在带额外分次方向的「mixed」设定中工作。

术语注：periodic version 译「周期版本」，指把 $u$（次数 2）可逆化后一切复形 $2$-周期；Rees module 译「Rees 模」，保留 Rees 不译。

---

## 3. Steinberg 空间就是旗空间的圈空间 [p.31]

>
>

就本文的目的而言，全局 Steinberg 空间最根本的观点，来自它作为旗空间圈空间的自然实现。定理 6.1：存在典范等同 $St/G\simeq L((B\times B)/G)\simeq L(B\backslash G/B)$，它是 $(B\times B)/G\simeq B\backslash G/B$ 上的群空间同构。证明如下：按定义，惯性叠 $I((B\times B)/G)$ 是欠导出的映射叠 $\mathrm{Hom}(S^1,(B\times B)/G)$；由定义立即可见 $I((B\times B)/G)$ 恰好就是全局 Steinberg 空间 $St/G$。所以要建立定理，只须说明圈空间 $L((B\times B)/G)$ 与 $I((B\times B)/G)$ 重合，也就是 $L((B\times B)/G)$ 的导出结构平凡——而这由命题 4.2 立得。原文强调 conclusion 的强度：这不是普通的叠同构，而是相对 $(B\times B)/G$ 的群空间同构，因此 $S^1$-作用、辫幺半结构与 string topology 操作都可从圈空间一侧搬过来。

术语注：inertia stack 译「惯性叠」，underived mapping stack 译「欠导出的映射叠」；group space 译「群空间」，指相对基叠的群对象。
