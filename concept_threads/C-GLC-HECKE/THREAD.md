# C-GLC-HECKE · 几何 Langlands 对应（Hecke 特征层）
> 状态：`candidate`（B2 终评 30/30；PDF 页码、KaTeX、人工复读尚未完成）
> 来源：8 条证据，4 个工程包；依赖 `C-GEO-SATAKE`。

## 0. 一句话

设 \(C\) 是光滑射影曲线，\(G\) 是约化群，\(G^\vee\) 是 Langlands 对偶群。几何 Langlands 纲领有逐点版本与整体版本，二者不是等价命题。逐点版本：对每个 \(G^\vee\)-局部系统 \(E\)，存在 \(\Bun_G(C)\) 上的层 \(\mathcal F_E\)，使每个 Hecke 算子 \(T_{V,x}\) 作用等于沿 \(E\) 张量 \(V_E\)（这样的层称为 Hecke 特征层）。E1 是逐点版本；E6 的精确定理在所述条件下给出这样的层，因此不应再把 E1 单独称为开放猜想。整体版本有简化与精确两种写法：简化表述（E2）是 \(\QCoh(\Loc_{G^\vee}(C))\simeq D\text{-}\mathrm{Mod}_{\Bun_G(C)}\)，并保持 Hecke/Wilson 算子结构，但不是最终形式；精确版本（E6）把 \(\QCoh\) 修正为 \(\IndCoh_{\Nilp}\)，且只给抽象匹配。

## 1. 为什么这条 thread 值得存在

几何 Langlands 对应是“Hecke 算子同时对角化”的精确化。它把六个层次混在一起：

1. **逐点**：对每个 \(G^\vee\)-局部系统 \(E\)，找一个 Hecke 特征层 \(\mathcal F_E\)（E1）。
2. **整体（简化）**：\(\QCoh(\Loc_{G^\vee}(C))\simeq D\text{-}\mathrm{Mod}_{\Bun_G(C)}\)，保持算子结构（E2）；这是较早的简化写法，不是最终精确形式。
3. **整体（精确）**：\(\Shv(\Bun_G)\simeq\IndCoh_{\Nilp}(\Loc_{G^\vee})\)；原文先写 QCoh，随即修正（E6）。
4. **半经典路线**：取象征、Dolbeault GLC、形变到 Loc（E3）；中间 Dolbeault 等价只在一般点处成立（E8）。
5. **局部/内窥类比**：局部 Hecke 代数（E4）、内窥分数 Hecke 方程（E5）。
6. **机制**：Hecke 算子为什么交换，来自 Satake 的对称幺半结构（E7）。

这些层次经常被中文二手材料压成一句“GLC 就是 Loc 和 Bun 的等价”，本 thread 的任务就是把它们拆开。

## 2. 证据

### E1 · SY02-49 · `08_source_code/SY02-49_几何Satake讨论班讲义/源码/sections/s13-physics.tex:24-25`

- 关系：`definition` — 定义性陈述：Hecke 特征层的逐点版本；在 E6 的精确定理条件下，这样的层存在。
- 主张：对每个 \(G^\vee\)-局部系统 \(E\)，Hecke 特征层是 \(\Bun_G(C)\) 上的层 \(\mathcal F_E\)，使每个 Hecke 算子 \(T_{V,x}\) 的作用等于沿 \(E\) 张量 \(V_E\)。这是逐点版本；E6 的精确定理在所述条件下给出这样的层，因此 E1 不应再被单独称为开放猜想。
- 原文：

> 互相交换的对称性理应可以同时对角化。几何 Langlands 纲领要做的正是这件事。
> \yizhuw{在几何设定下，「同时对角化」的意思是：对每个 $G^\vee$-局部系统 $E$，去找 $\Bun_G C$ 上的一个层 $\mathcal F_E$，使得每个 Hecke 算子作用在 $\mathcal F_E$ 上都等于「张量 $V_E$」，其中 $V_E$ 是 $V$ 沿 $E$ 的扭转。这样的层称为 Hecke 特征层；几何 Langlands 猜想断言它对每个 $E$ 都存在。}

### E2 · SY02-49 · `08_source_code/SY02-49_几何Satake讨论班讲义/源码/sections/s13-physics.tex:48-48`

- 关系：`stronger` — 整体范畴版本：比逐点版本更强；但这是简化表述，精确定理见 E6，且需把 QCoh 换成 IndCoh_Nilp。
- 主张：几何 Langlands 猜想可（简化地）表述为 \(\QCoh(\Loc_{G^\vee}(C))\) 与 \(D\text{-}\mathrm{Mod}_{\Bun_G(C)}\) 的等价，并保持 Hecke/Wilson 算子给出的额外结构；该表述不是最终精确形式。
- 原文：

> 几何 Langlands 纲领说的是：$\QCoh(\Loc_{G^\vee}C)$ 与 $D\text{-}\mathrm{Mod}_{\Bun_G C}$ 之间存在一个等价，并且保持这些算子给出的额外结构。类似地，原来的 Satake 定理也与 Langlands 纲领密切相关，只不过那里用的是函数而不是层，并且处在更算术的设定中。

### E3 · SY02-10 · `08_source_code/SY02-10_几何朗兰兹对偶是什么？/源码/chunks/ch4.tex:51-55`

- 关系：`route` — 独立半经典/渐近路线：给出 GLC 的“形式渐近片段”；三个箭头中只有中间 Dolbeault GLC 是等价，且原 [DP12] 结果只在一般点处成立（详见 E8）。
- 主张：对微分算子取半经典象征，把 \(\Dmod(\Bun_G)\) 送到 \(\QCoh(\Higgs_G)\)，再经 Dolbeault GLC 到 \(\QCoh(\Higgs_{G^\vee})\)，最后形变到 \(\QCoh(\Loc_{G^\vee})\)；第一个和第三个箭头不是等价，中间的 Dolbeault GLC 是等价，但原 [DP12] 结果只在一般点处成立（E8）。适用范围后来有扩展，完整 Hitchin 图景仍未知；整条链是渐近片段，不是完整 GLC 的证明。
- 原文：

> \item \textbf{渐近展开}：第一，微分算子有半经典极限，此时它们退化为其象征（symbol），即相空间上的函数。这提示了下述由 Arinkin~[Ari05] 发展的想法：
> \begin{equation}\label{eq:asymp}
> \Dmod(\Bun_{G})\ \rightsquigarrow\ \QCoh(\Higgs_{G})\ \longleftrightarrow\ \QCoh(\Higgs_{\Gd})\ \rightsquigarrow\ \QCoh(\Loc_{\Gd}).
> \end{equation}
> 过渡到象征把 $\Bun_{G}$ 上的 D-模退化为 $\Higgs_{G}$ 上的拟凝聚层。然后我们用 Dolbeault GLC \eqref{eq:dolbeault} 从 $\Higgs_{G}$ 过渡到 $\Higgs_{\Gd}$，最后从 $\Higgs_{\Gd}$ 形变到 $\Loc_{\Gd}$。这给出了 GLC 的一个“一般的、形式渐近的”片段。

### E4 · SY02-15 · `08_source_code/SY02-15_相对朗兰兹对偶/源码/chunks/ch08.tex:73-76`

- 关系：`analogue` — 局部类比：\(X=H\)、\(G=H\times H\) 时 Schwartz 空间就是 Hecke 代数；它说明局部 Hecke 结构，不是 E2 的特例。
- 主张：在 \(X=H\)、\(G=H\times H\) 的局部设定，球 Schwartz 空间 \(\mathcal S(X)^{G(O)}\) 同构于 Hecke 代数 \(H_H\)。这是局部模型/类比，不是整体 \(\Bun_G(C)\) 上 GLC 的特例。
- 原文：

>   设 $X=H$，$G=H\times H$，其中 $H$ 是分裂约化群。双模结构为 $(h_1,h_2)\in G:x\in X\mapsto h_1^{-1}xh_2$。Schwartz 空间恰好就是 $H$ 的 Hecke 代数：
>   \[
>     \mathcal S(X)^{G(O)}\cong H_H.
>   \]

### E5 · SY01-07 · `08_source_code/SY01-07_几何内窥与镜像对称/源码/sections/s09-other.tex:154-167`

- 关系：`analogue` — 内窥/阿贝尔 \(\Gamma\) 的 ℓ-进类比：源文用的是“我们预期/应当有”的探索语气；分数 Hecke 特征值方程是类比边界，不是 E2 的应用。注意 \(\mathcal F_\chi\) 是 D-模、\(f_\chi\) 是自守函数。
- 主张：对内窥同态 \(\sigma:W_F\to{}^LG\)（\({}^{L}G\) 伴随型半单）且 \(\Gamma\) 阿贝尔，源文预期每个特征标 \(\chi\) 对应 D-模 \(\mathcal F_\chi\)，并与自守函数 \(f_\chi\) 相联系；后者应满足分数 Hecke 特征值方程 \(T_{V,x}f_\chi=\sum_\mu a_{V,\mu,x}f_{\chi\cdot\mu}\)，其中 \(V=\bigoplus_\mu V(\mu)\)、\(a_{V,\mu,x}=\Tr(\sigma(\mathrm{Fr}_x),V(\mu))\)。这是探索性类比，不是已证定理。
- 原文：

> 设我们有一个内窥同态 $\sigma: W_F\to{}^{L}G$。这意味着其像的中心化子 $\Gamma$ 是非平凡的有限群（我们仍假定 ${}^{L}G$ 是伴随型半单群）。让我们从 $\Gamma$ 阿贝尔的情形开始。回忆在 $\mathbb{C}$ 上的类似情形中，我们预期不可约 D-模由 $\Gamma$ 的一维表示（特征标）标记（或许略非典范地）。于是，对每个 $\chi\in\widehat{\Gamma}=\mathrm{Irrep}(\Gamma)$，我们有一个 D-模 $\mathcal{F}_\chi$。它们必须满足分数 Hecke 性质 (9.9)。过渡到有限域上的曲线后，我们应当有 $\Bun_G$ 上满足同一性质的相应反常层，并与自守函数 $f_\chi$ 相联系。层的分数 Hecke 性质翻译为这些函数上的下述方程：
> \begin{equation}\tag{9.10}
> T_{V,x}\cdot f_\chi = \sum_{\mu\in\widehat{\Gamma}}a_{V,\mu,x}f_{\chi\cdot\mu},
> \qquad \chi\in\widehat{\Gamma}.
> \end{equation}
> 这里 $V$ 是 ${}^{L}G$ 的表示，它在 $\Gamma$ 的作用下如下分解
> \begin{equation}\tag{9.11}
> V = \bigoplus_{\mu\in\widehat{\Gamma}}V(\mu),
> \end{equation}
> 并且
> \begin{equation}\tag{9.12}
> a_{V,\mu,x} = \Tr(\sigma(\mathrm{Fr}_x),V(\mu)),
> \end{equation}
> 其中 $\sigma: W_F\to{}^{L}G$ 是代替局部系统 $\mathcal{E}$ 的对象（由于按我们的假设 $\sigma$ 落在 $\Gamma$ 的中心化子中，右端是良定义的）。$T_{V,x}$ 是对应于闭点 $x\in C$ 的经典 Hecke 算子（见 §7.1）。

### E6 · SY02-10 · `08_source_code/SY02-10_几何朗兰兹对偶是什么？/源码/chunks/ch2.tex:162-176`

- 关系：`refinement` — 精确定理：E2 是未修正的简化陈述；E6 先重复 \(\Shv(\Bun_G)\simeq\QCoh(\Loc_{G^\vee})\)，随即因 \(\Loc\) 的奇异性把 QCoh 修正为 \(\IndCoh_{\Nilp}\)。定理本身只给抽象匹配；源文随后说，下一步必须对角化某个东西（这是纲领待办，不是定理已证内容）。
- 主张：GLC 的精确版本是定理（[GR24a, ABC+24b, CCF+24, ABC+24a, GR24b]）：原文先写 \(\Shv(\Bun_G)\simeq\QCoh(\Loc_{G^\vee})\)，随即指出按字面的 \(\QCoh\) 并不完全正确；精确式应以 \(\IndCoh_{\Nilp}\) 为主（\(\Shv(\Bun_G)\simeq\IndCoh_{\Nilp}(\Loc_{G^\vee})\)）。该定理只给抽象匹配，尚未刻画本征值；源文把“必须对角化某个东西”列为下一个话题，而不是定理已证内容。
- 原文：

> \begin{theorem*}[GLC，[GR24a, ABC+24b, CCF+24, ABC+24a, GR24b]]\label{thm:glc}
> 存在范畴等价
> \[
> \Shv(\Bun_{G})\;\simeq\;\QCoh(\Loc_{\Gd}),
> \]
> de Rham 与 Betti 两种背景均成立，分别是~[BD, AG15] 与~[BZN18] 中的猜想。
> \end{theorem*}
> 
> 换言之，$\Bun_{G}$ 上的自守层——微分方程系统或其拓扑单值性数据——具有谱分解，可分解为 $C$ 的相应形式 $\Gd$-特征簇上的向量空间代数族。等价地，$\Bun_{G}$ 上有一族特殊的层，即单色对象或特征层，由 $\Loc_{\Gd}$ 的点参数化；而所有层都可以唯一地写成诸特征层的叠加。
> 
> 几点简注：第一，如上陈述的定理并不完全正确——由于空间 $\Loc_{\Gd}$ 的奇异性，我们需要修改“代数族”的概念，把 $\QCoh$ 扩大为更奇异的变体 $\IndCoh_{\Nilp}$，见 \S\ref{sec:5.1}。\zhnote{$\IndCoh$（归纳凝聚层）与 $\QCoh$ 的差别在于：$\QCoh$ 只记录“函子性”中的拉回，而 $\IndCoh$ 同时记录推前与反常推前，因而能容纳奇异簇上的“错维”层。nLab 词条 \emph{ind-coherent sheaves} 给出其定义（$\IndCoh(X)$ 由有界凝聚层的归纳极限、再对拟凝聚层作某种完备化得到）以及与 $\QCoh$ 的比较：\href{https://ncatlab.org/nlab/show/ind-coherent+sheaves}{\texttt{https:/\allowbreak{}/\allowbreak{}ncatlab.\allowbreak{}org/\allowbreak{}nlab/\allowbreak{}show/\allowbreak{}ind-coherent+\allowbreak{}sheaves}}（最后修订 2015-10-05）。原文下标 $\Nilp$ 指“幂零奇异支撑”，见 \S\ref{sec:4.2}。}
> 
> 第二，出于“泛函分析”的目的，我们处处都必须在导出范畴中工作——尽管这个等价惊人地接近于保持更熟悉的阿贝尔层范畴（特别是，特征层本身确实是层，而非层的复形~[FrR25]）。
> 
> 第三，如上陈述的定理类似于把谱定理表述为两侧之间的抽象匹配，却完全没有刻画它（不像我们在阿贝尔情形中借助 Abel–Jacobi 相容性所作的那样），也没有指明它与实际本征值的联系——换言之，我们仍然遗漏了整个事业的要旨：这个等价必须对角化某个东西。这是我们下一个话题。

### E7 · SY02-49 · `08_source_code/SY02-49_几何Satake讨论班讲义/源码/sections/s13-physics.tex:19-21`

- 关系：`mechanism` — 机制证据：Hecke 对应给出 \(\Sat_G\to\End(\Shv(\Bun_G))\)；几何 Satake \(\Sat_G\simeq\Rep_{G^\vee}\)，且 Satake 范畴对称幺半，故不同点的对称性交换。它解释“为什么可同时对角化”的机制，不证明 E1 的存在性。
- 主张：Hecke 对应把 \(\Sat_G\) 作用在 \(\Shv(\Bun_G)\) 上；几何 Satake 定理给出 \(\Sat_G\simeq\Rep_{G^\vee}\)。当 \(x\neq x'\) 时，两处对称性彼此交换，因为 Satake 范畴是对称幺半范畴。源文只陈述不同点；同点情形需另行论证，不能由这句话直接推出。
- 原文：

> 其中 $\Hck_x$ 是 $C$ 上的一对对主 $G$-丛、连同它们在 $C\setminus x$ 上的一个同构所构成的空间。换句话说，$\Hck_x$ 里的一个点就是两族丛：「在 $x$ 处可以不一样，一离开 $x$ 就完全一样」。Hecke 对应是一个 $\Gr_G$-丛，结构群为 $L^+G$；因此给定 $V\in\Sat_G$，就得到 $\Hck_x$ 上的一个层 $\cK_V$。\yizhuw{底本到这里才第一次用到 $\Gr_G$ 与 $\Sat_G$，却都没有定义，这里补一句：$\Gr_G=LG/L^+G$ 是仿射 Grassmann 形，其中 $LG=G(\C((t)))$、$L^+G=G(\C[[t]])$；$\Sat_G=\Perv_{L^+G}(\Gr_G)$ 是 $\Gr_G$ 上 $L^+G$-等变的反常层构成的范畴，卷积使它成为对称幺半范畴。本节后面出现的 $\Sat_G$ 都指这个范畴。}
> 
> 于是对任意 $x\in C$，我们有一个函子 $\Sat_G\to\End(\mathrm{Shv}(\Bun_G C))$——这里说的「层」其实指 $\mathcal D$-模。具体做法是标准的：把 $\Bun_G C$ 上的层沿 $\Hck_x\to\Bun_G C$ 拉回、与 $\cK_V$ 作张量、再沿另一个投影推回，就得到 $\Bun_G C$ 上层的自同态。而几何 Satake 定理告诉我们 $\Sat_G\simeq\Rep_{G^\vee}$，于是我们就知道这些对称性究竟是什么了——它们就是 $G^\vee$ 的表示。当 $x\neq x'$ 时，这两处的对称性彼此交换，因为 Satake 范畴是对称幺半的。所以几何 Satake 定理告诉我们：$\Bun_G C$ 上有大量互相交换的对称性。

### E8 · SY02-10 · `08_source_code/SY02-10_几何朗兰兹对偶是什么？/源码/chunks/ch4.tex:27-31`

- 关系：`route` — Dolbeault GLC 的精确出处：在 Hitchin 基的一般点处，\(\QCoh(\Higgs_G)\leftrightarrow\QCoh(\Higgs_{G^\vee})\) 是等价（[DP12]），但只限一般点/一般纤维，不是整个 Hitchin 系统的完整图景。
- 主张：在 Hitchin 基的一般点处，存在等价 \(\QCoh(\Higgs_G)\leftrightarrow\QCoh(\Higgs_{G^\vee})\)，由对偶阿贝尔簇上凝聚层的 Fourier–Mukai 变换给出；这就是 Dolbeault GLC。它只给一般点处的等价，适用范围后来虽有扩展，但完整 Hitchin 系统图景仍未知。
- 原文：

> 更引人注目的是，GLC 的谱侧与自守侧现在开始看起来非常相似：毕竟，向量丛上的联络是取值于自同态的一形式的扭曲版本。具体说，模空间 $\Loc^{\dR}_{\Gd}$ 在一个单参数族中退化到 $\Gd$-Higgs 丛的空间 $\Higgs_{\Gd}=T^{*}\Bun_{\Gd}$。Hausel–Thaddeus~[HT03] 与 Donagi–Pantev~[DP12] 的发现是：Langlands 对偶群的 Hitchin 系统一般地构成同一向量空间上互为对偶的阿贝尔簇族——用物理的语言说，它们互为 SYZ 镜像（见近期的综述~[Hau23]）。确实，[DP12] 证明：在 Hitchin 基上的一般点处，有一个等价，即 Dolbeault GLC
> \begin{equation}\label{eq:dolbeault}
> \QCoh(\Higgs_{G})\ \longleftrightarrow\ \QCoh(\Higgs_{\Gd}),
> \end{equation}
> 它在纤维上由对偶阿贝尔簇上凝聚层的傅里叶–Mukai 变换~[Muk81] 的变体给出。（这个等价的适用范围随后在~[Ari13, MRV19a, MRV19b] 中被扩展，尽管关于整个 Hitchin 系统的完整图景仍未可得。）这提示 GLC 应当物理地表现为（同调）镜像对称的一种形式，而这确实在~[KW07] 中得到确认。

## 3. 关系与差异

### E1 → E2 · `stronger`

- 差异：E1 只要求每个 \(E\) 各自有一个特征层；E2 要求两侧范畴整体等价并保持 Hecke/Wilson 算子。E2 在适当条件下蕴含 E1，反向不自动成立；但 E2 的 QCoh 写法是简化版，精确版见 E6。
- 读者陷阱：把 E1 的逐点存在性说成“已经证明整体等价”，或把 E2 的简化 QCoh 写法当成最终定理。

### E2 → E6 · `refinement`

- 差异：E2 是较早的简化表述（QCoh ≃ D-Mod）；E6 是精确定理（原文先写 \(\Shv(\Bun_G)\simeq\QCoh(\Loc_{G^\vee})\)，随即把 QCoh 修正为 \(\IndCoh_{\Nilp}\)）。E6 不是 E2 的逻辑弱化，而是同一猜想的精确化。
- 读者陷阱：把 E2 的 QCoh 写法当成无需修正的定理；或反过来把 E6 的 IndCoh 修正误读成“GLC 不成立”。

### E2 → E3 · `route`

- 差异：E3 是独立的半经典/渐近路线，不是 E2 的弱化。三个箭头中：取象征是 \(\rightsquigarrow\)（非等价），Dolbeault GLC 是 \(\leftrightarrow\)（一般点处等价），Higgs→Loc 是形变 \(\rightsquigarrow\)（非等价）。
- 读者陷阱：把 E3 的整条箭头链当成 GLC 的证明，或把三个箭头都说成“不是等价”。

### E2 → E4 · `analogue`

- 差异：E4 是 \(X=H\)、\(G=H\times H\) 的局部 Hecke 代数模型，与 E2 的整体 \(\Bun_G(C)\) 范畴不同层级；它是类比，不是 E2 的特例。
- 读者陷阱：用 E4 的 \(\mathcal S(X)^{G(O)}\cong H_H\) 直接替代整体 GLC。

### E2 → E5 · `analogue`

- 差异：E5 是内窥、\(\Gamma\) 阿贝尔的 ℓ-进类比；\(\mathcal F_\chi\) 是 D-模，\(f_\chi\) 是自守函数，右端是 \(\sum_\mu a_{V,\mu,x}f_{\chi\cdot\mu}\)，不是单个 \(V_E\)。
- 读者陷阱：把内窥分数 Hecke 方程当成普通 Hecke 特征层的定义，或把 \(\mathcal F_\chi\) 与 \(f_\chi\) 混为一谈。

### E7 → E1 · `mechanism`

- 差异：E7 不陈述 GLC，而解释 E1 中 Hecke 算子为什么交换：Hecke 作用来自 \(\Sat_G\)，几何 Satake 把它识别为 \(\Rep_{G^\vee}\)，对称幺半给出不同点的交换性。
- 读者陷阱：把 Satake 的交换性当成 GLC 的证明；交换性只是“可以对角化”的必要机制，不是存在 Hecke 特征层的充分条件。

## 4. 记号冲突

| 冲突 | 本 thread 的用法 | 常见误写/混用 |
|---|---|---|
| 对偶群 | \(G^\vee\) | \(G\)、\({}^LG\)、\(\check G\) 混用（后二者是不同语境记号，不是“错写”） |
| 左侧 | \(\Loc_{G^\vee}(C)\) | \(\Loc_G(C)\) |
| 右侧 | \(D\text{-}\mathrm{Mod}_{\Bun_G(C)}\) | \(\Bun_G(C)\) 本身 |
| 精化 | \(\IndCoh_{\Nilp}\) | 把精确定理写成 \(\QCoh\) |
| Hecke 作用 | \(T_{V,x}\) 作用等于 \(V_E\) 的扭转 | 说成“Hecke 算子等于张量”，或漏掉 \(x\) |
| 内窥 | \(\mathcal F_\chi\)（D-模）与 \(f_\chi\)（自守函数） | 把二者混写，或把内窥方程当普通特征层定义 |

## 5. 任务

### T01 · `state_theorem`

**问题**：用一句话陈述 Hecke 特征层的定义，并写出 Hecke 算子的作用。

**证据**：E1, E7

**期望点**：
- 对每个 \(G^\vee\)-局部系统 \(E\)，在 \(\Bun_G(C)\) 上存在层 \(\mathcal F_E\)
- 每个 Hecke 算子 \(T_{V,x}\) 作用等于沿 \(E\) 张量 \(V_E\)；Hecke 作用由拉回-张量-推回构造（E7）
- E6 的精确定理在所述条件下保证这样的层存在；E1 不应再被单独称为开放猜想

### T02 · `compare_statements`

**问题**：E1、E2、E6 三者是什么关系？E2 的 QCoh 表述是否就是最终定理？

**证据**：E1, E2, E6

**期望点**：
- E1 是逐点存在性，E2 是整体范畴的未修正简化陈述，E6 是精确化定理
- E2 的 \(\QCoh\simeq D\text{-}\mathrm{Mod}\) 是简化写法；E6 要把 \(\QCoh\) 换成 \(\IndCoh_{\Nilp}\)
- E6 是 E2 的修正，不是 E2 的推论；E6 也不直接推出 E2 的简化 QCoh 陈述
- 在 E6 定理所述的条件下（\(C\) 光滑射影、\(G\) 约化、de Rham/Betti），E6 给出 E1 所需的特征层；E1 本身不自动推出 E2 或 E6
- 不能把 E1、E2 说成“等价地”，也不能把 E2 的简化写法当成无需修正的定理

### T03 · `explain_mechanism`

**问题**：为什么 Hecke 算子可以同时对角化？这个机制依赖哪条定理？

**证据**：E1, E7

**期望点**：
- 不同点 \(x\neq x'\) 的 Hecke 算子交换，因为 Satake 范畴对称幺半；源文没有直接陈述同点情形
- 几何 Satake 给出 \(\Sat_G\simeq\Rep_{G^\vee}\)，故对称性是 \(G^\vee\) 的表示
- 同时对角化的对象就是 Hecke 特征层；同点情形不能只靠 E7 这句话推出
- 依赖 C-GEO-SATAKE；交换性只是机制，不是 E1 存在性或 GLC 的证明

### T04 · `evaluate_argument`

**问题**：E3 的箭头链是否证明了 GLC？逐项说明每个箭头的含义与缺口。

**证据**：E3, E8

**期望点**：
- 第一步取半经典象征：\(\Dmod(\Bun_G)\rightsquigarrow\QCoh(\Higgs_G)\)，不是等价
- 第二步是 Dolbeault GLC：\(\QCoh(\Higgs_G)\leftrightarrow\QCoh(\Higgs_{G^\vee})\)；原 [DP12] 结果只在一般点处是等价（E8），后有扩展但完整图景仍未知
- 第三步从 Higgs 形变到 Loc：\(\rightsquigarrow\)，得到渐近片段
- 整条链不是 GLC 的证明；不能把三个箭头都读成“不是等价”

### T05 · `compare_statements`

**问题**：E4 为什么只是局部类比？它不能替代 E2 的哪一部分？

**证据**：E2, E4

**期望点**：
- E4 取 \(X=H\)、\(G=H\times H\)，是局部 Hecke 代数/Schwartz 空间
- E2 是整体 \(\Bun_G(C)\) 上的 D-Mod 与 Loc 的范畴等价
- E4 没有整体曲线 C 上的 Hecke 特征层
- 局部类比/同构不能推出整体 GLC；E4 不是 E2 的特例

### T06 · `boundary`

**问题**：E5 的内窥情形与普通 Hecke 特征层有什么边界差异？为什么右端是求和？

**证据**：E1, E5

**期望点**：
- E5 要求内窥同态 \(\sigma:W_F\to{}^LG\)，\(\Gamma\) 阿贝尔，且 \({}^{L}G\) 是伴随型半单群；特征标标记可能略非典范
- \(\mathcal F_\chi\) 是 D-模，\(f_\chi\) 是自守函数，二者不能混写
- 分数 Hecke 方程右端是 \(\sum_\mu a_{V,\mu,x}f_{\chi\cdot\mu}\)，因为 \(V=\bigoplus_\mu V(\mu)\)
- 源文用“我们预期/应当有”的探索语气；这是内窥/ℓ-进类比，不是 E2 的应用，也不是已证的全 GLC 定理

### T07 · `notation_repair`

**问题**：下面这句话有三处范畴/记号错误，并附一条 ^LG/\check G 记号说明，请改正：『GLC 是 \(\Loc_G(C)\) 与 \(\Bun_G(C)\) 的等价。』

**证据**：E2, E6

**期望点**：
- 左侧应是 \(\Loc_{G^\vee}(C)\)，不是 \(\Loc_G(C)\)
- 右侧应是 \(D\text{-}\mathrm{Mod}_{\Bun_G(C)}\)，不是 \(\Bun_G(C)\) 本身
- 精确版本还要把 QCoh 换成 \(\IndCoh_{\Nilp}\)，并说明保持 Hecke/Wilson 结构
- \({}^LG\) 与 \(\check G\) 是不同语境的记号，不是 \(G^\vee\) 的“误写”；同一 thread 内必须声明用法

### T08 · `error_detection`

**问题**：判断并改正：『E3 已证明 GLC；因此 E1 自动推出 E2。』

**证据**：E1, E2, E3, E6

**期望点**：
- E3 只是渐近/半经典路线，不是 GLC 的证明
- E6 才是精确化定理；E2 是它的简化表述
- E1 是逐点存在性，E2 是整体范畴版本；E1 不自动推出 E2
- 两处都是把弱陈述/局部机制误读成强陈述

## 6. 机器验收

已运行 `verify_thread.py`（v2：ok，8 条证据，0 hard failure）；warning 仅 PDF 页码、KaTeX、人工复读未完成。B0（只给 E1）=7/30；B2 首评 28/30 → 加 E8 后 30/30，剩余 hard 问题为 0；仍有 PDF/KaTeX/人工复读三项未完成。

## 7. 未完成

- PDF 页码：仅 E1=55、E2=56 已核；E3-E8 未核，不得猜。
- KaTeX：8 条公式未渲染。
- B0/B2：B2 已 30/30（无 hard）；B0 仍 7/30，作为“只给最小证据”的下界保留。
- Owner 终签：未做。

## 8. 源文件

| 证据 | 文件 | 行 |
|---|---|---|
| E1 | `08_source_code/SY02-49_几何Satake讨论班讲义/源码/sections/s13-physics.tex` | 24-25 |
| E2 | `08_source_code/SY02-49_几何Satake讨论班讲义/源码/sections/s13-physics.tex` | 48-48 |
| E3 | `08_source_code/SY02-10_几何朗兰兹对偶是什么？/源码/chunks/ch4.tex` | 51-55 |
| E4 | `08_source_code/SY02-15_相对朗兰兹对偶/源码/chunks/ch08.tex` | 73-76 |
| E5 | `08_source_code/SY01-07_几何内窥与镜像对称/源码/sections/s09-other.tex` | 154-167 |
| E6 | `08_source_code/SY02-10_几何朗兰兹对偶是什么？/源码/chunks/ch2.tex` | 162-176 |
| E7 | `08_source_code/SY02-49_几何Satake讨论班讲义/源码/sections/s13-physics.tex` | 19-21 |
| E8 | `08_source_code/SY02-10_几何朗兰兹对偶是什么？/源码/chunks/ch4.tex` | 27-31 |
