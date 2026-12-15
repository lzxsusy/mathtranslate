## §7 从本征膜到 Hecke 特征层

本节回答一个具体问题：前面几章从四维 $\mathcal N=4$ 超杨–米尔斯（SYM）理论经 $S$-对偶和紧化，得到了 $\mathcal M_H(G,C)$ 上的磁本征膜（$F$ 型膜），而几何 Langlands 的标准右边是 $\operatorname{Bun}_G$ 上的 $D$-模；这两类对象之间究竟靠什么接起来？结论先行：缺的一环是 $\mathcal M_H(G,C)$ 上的**典范余各向同性膜**（c.c. 膜）；它与任意 $A$-膜的开弦给出该 $A$-膜对应的（扭化）$D$-模，与自身的开弦给出微分算子层。这条「膜到 $D$-模」的翻译在物理上是自然的，但它在 2006 年只是一条物理推导；Frenkel 在 2009 年的综述中明确说它尚未在数学上严格化，并指出 Nadler–Zaslow 有另一条严格路线〔F09 §5.3 p.19〕。2024 年几何 Langlands 的数学证明走的是不同的代数几何路线〔SCHOLZE1252 §2 p.18〕；按本文编者的判断，它既不是这条翻译的严格化，也不以本章的任何物理计算为前提。

路线如下。首先说明为什么已有的磁本征膜不够用（§7.1）；然后定义 c.c. 膜并交代其 $(A,B,A)$ 型别（§7.2）；接着计算 c.c. 膜的开弦代数，说明它如何给出 $D$-模（§7.3）；再陈述范畴化几何 Langlands 的精确形式以及 Hecke 特征层在其中的位置（§7.4）；随后用 Frenkel 的三角把三条边分开（§7.5）；最后说明这条物理路线与 2024 年数学证明的逻辑关系（§7.6）。图 7-1 至图 7-4 分别对应范畴化陈述、c.c. 膜、开弦代数以及整个对应在 Hitchin 侧与自守侧的图像。

约定如下。$C$ 是紧 Riemann 面，除非特别说明，本章只讨论**非分歧**情形，即 $C$ 上没有刺穿点或标记点；分歧、野分歧和曲面算子留到 §11。$G$ 是紧连通约化群，${}^L G$ 是其 Langlands/GNO 对偶群（文献中也写 $\hat G$）。$\operatorname{Bun}_G$ 是 $C$ 上全体全纯 $G$-丛的模叠，$\mathcal M(G,C)$ 是半稳定 $G$-丛的模空间；$\mathcal M_H(G,C)$ 是稳定 Higgs 丛的 Hitchin 模空间。$\mathcal M_H$ 带有超凯勒结构，记三个复结构为 $I,J,K$，相应的 Kähler 形式为 $\omega_I,\omega_J,\omega_K$。规范耦合取 $\tau=\frac{\theta}{2\pi}+\frac{4\pi i}{e^2}$；$t$ 是 GL 扭化参数；典范参数 $\Psi$ 与 $\tau$、$t$ 是三件不同的东西，其约定在 §7.2 说明。以下用 $\mathcal B_{\mathrm{c.c.}}$ 记 c.c. 膜，用 $\mathcal B_F$ 记 $F$ 型膜。

### 7.1 缺的一环：磁本征膜与 $D$-模住在不同的空间

本节回答：既然 $S$-对偶已经给出了磁本征膜，为什么还要 c.c. 膜？结论先行：磁本征膜解决的是「哪些膜对 't Hooft 算符本征」，而几何 Langlands 的标准陈述要求的是 $\operatorname{Bun}_G$ 上的 $D$-模；这两件事发生在不同的空间，需要一个把 $A$-膜范畴送到 $D$-模范畴的翻译器。

回顾前面得到的图像。$G$ 一侧的 't Hooft 线算符对应 $^L G$ 一侧的 Wilson 线算符；在 $\mathcal M_H({}^L G,C)$ 上，电本征膜是支撑在点的零维膜，而在 $S$-对偶下它变成 $\mathcal M_H(G,C)$ 上的磁本征膜。KW06 把后者识别为支撑在 Hitchin 纤维化一条纤维上、带平坦 Chan–Paton 丛的秩一膜，即 $F$ 型膜〔KW06 §9 p.125〕。Witten 2015 又把这件事向「不使用 $S$-对偶」的方向推进了一步：他直接证明，在非分歧、光滑纤维和minuscule 权等最简条件下，$F$ 型膜对 't Hooft 算符本征〔W15 §1 p.2；W15 §5.4 p.59〕。这些是 §8 的内容。

但几何 Langlands 的数学陈述不是「$\mathcal M_H(G,C)$ 上有一些对 't Hooft 算符本征的膜」。它说的是 $C$ 上 $G$-丛的模叠 $\operatorname{Bun}_G$ 上的 $D$-模范畴，与 $C$ 上 ${}^L G$-局部系统（平坦 ${}^L G$-丛）的谱范畴之间存在对应〔F09 §2 pp.7–8；F09 §5.2 p.17〕。一边是有限维超凯勒流形上的二维拓扑膜，另一边是无穷维叠上的微分算子模；仅仅写出「磁本征膜」不足以完成翻译。KW06 的 §11 开头正是这样提出任务的：磁本征膜是 $\mathcal M_H(G,C)$ 上的 $(A,B,A)$ 型膜，而通常的几何 Langlands 右边是 $G$-丛模空间上的 $D$-模，本章要补上这缺失的一环〔KW06 §11 p.184〕；注意 p.184 同页自身把磁本征膜写成 $(A,B,A)$，与该文 §9 p.125 的 $(B,A,A)$ 冲突，见 §7.2 的源间冲突登记。

这里还有一个必须说清的空间区别。几何 Langlands 的 $D$-模不是定义在半稳定丛的模空间 $\mathcal M(G,C)$ 上，而是定义在所有 $G$-丛的模叠 $\operatorname{Bun}_G(C)$ 上；理由是 Hecke 算子会作用到不稳定丛，只停在 $\mathcal M(G,C)$ 会看不到 Hecke 作用〔W08 §6.1 p.12〕。在规范理论一侧，$\operatorname{Bun}_G(C)$ 的类比物是所有联络构成的空间，这正是为什么「$D$-模定义在 $\operatorname{Bun}_G$ 上」在物理上对应「所关心的膜应当在底层四维规范理论中定义，而不只是在靶空间为 $\mathcal M_H$ 的二维 $\sigma$-模型中定义」〔KW06 §11 p.186；W15 §2 p.4〕。而 $\mathcal M_H(G,C)$ 只有开集 $T^*\mathcal M^{st}(G,C)$ 是稳定 Higgs 丛的余切丛，并且 $\mathcal M_H$ 有奇点、是非紧的；把它直接当成光滑流形来写 $\sigma$-模型本身只是一种近似〔W08 §3 p.5；W08 §6 p.11〕。这一点在后面的「易错点」中还会重述。

还有一点逻辑上的区分需要先说清。即使完全接受四维 $\mathcal N=4$ 理论的 $S$-对偶，$S$-对偶直接交换的也是两个 Hitchin 模空间上的 $A$-膜范畴（或 $A$-模型与 $B$-模型），它并没有自动给出一个从 $A$-膜范畴到 $\operatorname{Bun}_G$ 上 $D$-模范畴的函子。Frenkel 在描述三角时特别指出，KW06 第 11 节给出的竖直箭头「与镜像对称或几何 Langlands 都没有关系」，它应当是一条一般的范畴陈述，把流形 $M$ 上的 $D$-模与其余切丛 $T^*M$ 上的 $A$-膜联系起来（这里 $\mathcal M_H(G,C)$ 近似等于 $T^*\operatorname{Bun}_G$）〔F09 §5.3 p.18〕。换句话说，c.c. 膜不是「又一条对偶」的产物，而是把 $A$-膜翻译成 $D$-模的通用机器；镜像对称负责把 $G$ 侧与 ${}^L G$ 侧接起来，c.c. 膜负责把 ${}^L G$ 侧的局部系统变成自守侧的 $D$-模。两者缺一不可。

#### 7.1.1 为什么是叠：$\operatorname{Bun}_G$ 与奇点

本节回答：为什么几何 Langlands 必须用 $\operatorname{Bun}_G$ 这个叠，而不能停在半稳定丛模空间 $\mathcal M(G,C)$？结论先行：Hecke 算子必须作用到不稳定丛；不稳定丛带来 $\mathcal M(G,C)$ 的非轨形奇点；而叠的无穷维商模型正好对应回四维规范理论。

W08 对这一点给出了清楚的解释。数学上几何 Langlands 的右边通常写成 $C$ 上全纯 $G_\mathbb C$-丛模空间上的 $D$-模；但人们实际考虑的不是半稳定丛的模空间 $\mathcal M(G,C)$，而是所有 $G_\mathbb C$-丛的叠 $\operatorname{Bun}_G(C)$，因为要定义 Hecke 算子的作用，必须允许不稳定丛；不稳定丛与 $\mathcal M(G,C)$ 的非轨形奇点有关〔W08 §6.1 p.12〕。粗略地说，叠是一个处处可局部描述为商的空间；如果试图把 $\operatorname{Bun}_G(C)$ 整体实现为有限维 $(Y,W_\mathbb C)$ 的商，使丛的同构类对应轨道、自同构群对应稳定化子，则做不到：$G_\mathbb C$-丛可以任意不稳定，其自同构群维数没有上界，有限维的 $W_\mathbb C$ 不可能包含所有这些自同构群〔W08 §6.1 pp.12–13〕。

但无穷维商是存在的：取 $Y$ 为 $C$ 上所有联络构成的空间（为包含 Higgs 场，取相应的余切空间 $T^*\mathcal Y$），$W_\mathbb C$ 为复化规范变换群 $\operatorname{Maps}(C,G_\mathbb C)$；这就是 Hitchin 超凯勒商给出的模型〔W08 §6.1 p.14；W15 §2 p.4〕。于是「以 $\operatorname{Bun}_G(C)$ 为靶空间的二维 $\sigma$-模型」在物理上就是 $M=\Sigma\times C$ 上的四维 $\mathcal N=4$ 规范理论：靶叠的规范群 $\operatorname{Maps}(C,G)$ 的映射群 $\operatorname{Maps}(\Sigma,\operatorname{Maps}(C,G))$ 正是 $\operatorname{Maps}(\Sigma\times C,G)$〔W08 §6.1 pp.13–14〕。

这解释了为什么几何 Langlands 的精确右边是叠上的 $D$-模，也解释了为什么 KW06 要费力气把膜提升回四维规范理论：二维 $\sigma$-模型只是四维理论的近似，遇到 $\mathcal M_H$ 的奇点时近似失效〔W08 §6 p.11〕。

这里还顺带说明了为什么 $\mathcal M_H$ 本身不能作为完整的靶空间。KW06 在 §11.1 中定义 c.c. 膜时只在 $\mathcal M_H$ 的光滑部分工作，并说 c.c. 膜可以由底层规范理论中的边界条件来定义（见 §12），这在量子场论上等价于说该构造在整个 $G$-丛的叠上成立〔KW06 §11.1 p.186〕。W08 更直白地指出：$\mathcal M_H(G,C)$ 有奇点（而且这些奇点比轨形奇点更糟），因此「以 $\mathcal M_H(G,C)$ 为靶空间的 $\sigma$-模型」其实没有良好定义；远离奇点时只用较小的场集就够了，但任何涉及奇点的问题都应在底层四维规范理论中处理，因为四维理论中规范场空间是仿射空间、其余场取值于线性空间，没有类似的奇点问题〔W08 §6 p.11〕。所以本章反复强调「$\operatorname{Bun}_G$ 是叠」「$\mathcal M_H$ 有奇点、非紧」「$T^*\operatorname{Bun}_G$ 只是开集/近似」，不是数学上的吹毛求疵，而是物理上 2024 年定理与 c.c. 膜构造能够相互比较的必要条件。

#### 7.1.2 为什么需要 c.c. 膜：一个「泛对象」的类比

本节回答：为什么偏偏要引入一个支撑在整个空间上的余各向同性膜，而不是随便某个 $A$-膜？结论先行：c.c. 膜扮演的是 $A$-膜范畴中「泛对象/正则表示」的角色；它的自同态代数足够大，能成为微分算子环，而它与任意 $A$-膜的开弦则给出这个环上的模。普通的 Lagrange 膜自同态代数只是向量空间（在通常意义下缺少微分算子那样的非交换结构），无法承载 $\operatorname{Bun}_G$ 上的 $D$-模信息。

可以借用开弦代数的语言：给定一个 $A$-膜 $\mathcal B_{\mathrm{c.c.}}$，任意膜 $\mathcal B$ 的弦空间 $\operatorname{Hom}(\mathcal B_{\mathrm{c.c.}},\mathcal B)$ 自动是自同态代数 $\operatorname{Hom}(\mathcal B_{\mathrm{c.c.}},\mathcal B_{\mathrm{c.c.}})$ 的模；这是开闭拓扑场论的一般公理〔KW06 §11.2 p.196〕。因此问题归结为找一个其自同态代数已知且足够大的膜。c.c. 膜的支撑是整个辛流形，其 Chan–Paton 曲率非退化（$F=(\operatorname{Im}\tau)\omega_J$），开弦局部化后得到函数层在 Poisson 括号下的非交换形变；在部分层化后，这个代数恰好是微分算子层 $\mathcal D_{K_{\mathcal M}^{1/2}}$（一般 $\Psi$ 下再扭 $\mathfrak L^\Psi$）〔KW06 §11.1 pp.187–194〕。若换成一条 Lagrange 子流形上的膜，支撑维数只有中维，边界条件把法向自由度固定，开弦代数通常没有足够的「导数」方向；它不能给出整个 $D$-模范畴。物理上，c.c. 膜之所以是「泛」的，是因为它填满整个靶空间、保留尽可能多的边界场自由度；这正是它能成为 $D$-模翻译器的原因。

这个类比也提醒我们不要把 c.c. 膜与「点膜」「零维膜」混为一谈：零维膜的对偶是磁本征膜，扮演的是「谱侧点」的角色；c.c. 膜则是一个固定的、空间填充的「转换器」。前者依赖于点在 $\mathcal M_H$ 中的位置，后者与具体的点无关（只依赖 $\mathcal M_H$ 的超凯勒结构与 $\Psi$）。两者的功能完全不同。

### 7.2 典范余各向同性膜：定义、型别与 $\Psi$ 依赖

本节回答：c.c. 膜是什么？结论先行：它是 $\mathcal M_H(G,C)$ 上支撑在整个空间、秩一的 $A$-膜，其 Chan–Paton 线丛带一个特定联络，曲率满足 $(\omega^{-1}F)^2=-1$；在 $\omega=(\operatorname{Im}\tau)\omega_K$ 的设定下，其曲率为 $F=(\operatorname{Im}\tau)\omega_J$，并且它是 $(A,B,A)$ 型膜，不是 Lagrange 膜。若 $G$ 单连通，它唯一；否则唯一到张量一个平坦线丛。它的开弦代数在扭化参数取值 $\Psi$ 时是 $D_{K_{\mathcal M}^{1/2}\otimes\mathfrak L^\Psi}$；当 $\Psi=h$（$h$ 为对偶 Coxeter 数）时扭化消失，得到普通的 $D$-模。

先回忆余各向同性子流形。辛流形 $(X,\omega)$ 的子流形 $Y$ 称为余各向同性的，如果它局部由若干 Poisson 对易函数的零点集定义；这样的函数最多有 $\dim X/2$ 个，因此 $\dim Y\ge \dim X/2$。当等号成立时 $Y$ 是 Lagrange 子流形，支撑在其上的 $A$-膜是通常的 Lagrange $A$-膜；支撑在更高维余各向同性子流形上的 $A$-膜确实可能存在，但条件较特殊〔KW06 §11.1 p.185〕。c.c. 膜用到的是极端情形 $Y=X$ 且膜秩为一：此时 Chan–Paton 丛是 $X$ 上的 $U(1)$ 线丛 $\mathcal L$，曲率 $F=dA$；要成为 $A$-膜，需满足

$$
(\omega^{-1}F)^2=-1 .
$$

这个条件说明 $\hat N=\omega^{-1}F$ 是一个近复结构，而且由 $F$ 与 $\omega$ 闭可推出 $\hat N$ 可积；$\omega$ 与 $F$ 关于 $\hat N$ 都是 $(2,0)\oplus(0,2)$ 型，复形式 $\omega-iF$ 是全纯辛形式。因此这类余各向同性膜只在 $\omega$ 是某个全纯辛形式的实部时才可能存在〔KW06 §11.1 p.185〕。

在 $\mathcal M_H(G,C)$ 上取辛形式 $\omega=(\operatorname{Im}\tau)\omega_K$。上述条件有一个显然解：

$$
F=(\operatorname{Im}\tau)\,\omega_J,\qquad
\hat N=\omega_K^{-1}\omega_J=I .
$$

（另一个解把 $F$ 与 $\hat N$ 同时反号。）此时 $\omega-iF=-i(\operatorname{Im}\tau)\Omega_I$，其中 $\Omega_I$ 是复结构 $I$ 下的全纯辛形式；$(\operatorname{Im}\tau)\omega_J$ 是恰当的，所以它确实是某个联络的曲率〔KW06 §11.1 p.185〕。KW06 把满足这一条件的膜称为**典范余各向同性膜**，简称 c.c. 膜，记作 $\mathcal B_{\mathrm{c.c.}}$。若 $G$ 单连通，则 $\mathcal M_H(G,C)$ 单连通，c.c. 膜唯一；否则唯一到把 Chan–Paton 丛张量一个平坦线丛〔KW06 §11.1 p.186〕。

为看出它不是常联络，可以写出其 Chan–Paton 联络。在 (11.3) 中，KW06 给出

$$
\alpha=\frac{\operatorname{Im}\tau}{2\pi}\int_C |d^2z|\,\operatorname{Tr}\left(\phi_z\delta A_{\bar z}+\phi_{\bar z}\delta A_z\right),
$$

其曲率正是 $F=(\operatorname{Im}\tau)\omega_J$〔KW06 §11.1 p.185〕。这条联络不是平坦的；正是它的非零曲率使「支撑在整个空间的 $A$-膜」不同于普通 Lagrange 膜，也给开弦代数带来非交换结构。把 $F$ 与 $\hat N$ 同时反号的第二个解对应相反取向的膜（Chan–Paton 线丛取逆）〔KW06 §11.1 p.185〕。

从物理作用看，Lagrange 膜上的开弦只给出一个向量空间，缺少空间方向的依赖；余各向同性的 c.c. 膜填满靶空间，世界面边界上的规范场自由度保留下来，开弦在靶空间局部化后得到函数层的非交换形变，因而能产生微分算子。这也是为什么几何 Langlands 需要的是余各向同性膜而不是通常的 Lagrange 膜：$D$-模的「微分」方向必须由 c.c. 膜的曲率来提供〔KW06 §11.1 pp.185–190〕。

它的型别是 $(A,B,A)$：在复结构 $I$ 与 $K$ 中是 $A$-膜，在复结构 $J$ 中是 $B$-膜。验证要点是：在 $K$ 中 $\hat N=I$ 满足条件；在 $I$ 中 $(\omega_I^{-1}\omega_J)^2=-1$；在 $J$ 中 $F=(\operatorname{Im}\tau)\omega_J$ 是 $(1,1)$ 型，故规范场满足 $B$-膜条件〔KW06 §11.1 p.186〕。特别要强调：**c.c. 膜的支撑是整个 $\mathcal M_H$，不是 Lagrange 子流形**；它的「余各向同性」正是超凯勒结构允许的、支撑维数最高的一类 $A$-膜。KW06 §12 p.207 先指出 $\mathcal M_H({}^L G,C)$ 上的零维膜是 $(B,B,B)$ 型，其镜像是 Hitchin 纤维，关于 $I$ 全纯、关于 $J,K$ Lagrangian，因此是 $(B,A,A)$ 型；同页紧接着又写 c.c. 膜是 $(A,B,A)$ 型，「and so is its mirror」（其镜像也是 $(A,B,A)$ 型）。这后一句与 Table 2 的 S-对偶变换表的关系存在源内冲突，列入下文登记。

还有一个技术边界需要交代：上述公式只在 $\mathcal M_H$ 的光滑部分定义了 c.c. 膜；KW06 说，c.c. 膜可以由底层规范理论中的边界条件来定义（见 §12），这在量子场论上等价于说该构造在整个 $G$-丛的叠上成立〔KW06 §11.1 p.186；KW06 §12 p.207〕。因此，c.c. 膜不是一个只在有限维靶空间上随意给定的对象；它的「全局版本」依赖四维定义。这一点也是 §7.3 中 $D$-模能够落在 $\operatorname{Bun}_G$ 而非仅 $\mathcal M(G,C)$ 上的原因。

这里必须插一条源间冲突的说明。本章采用「c.c. 膜为 $(A,B,A)$、$F$ 型/磁本征膜为 $(B,A,A)$」的约定，主要依据是 KW06 §9 p.125（原文 §5.6 p.77 的「same type」与其所引 Table 2 的关系另属一条冲突）与 §12 p.207 关于零维膜之镜子的部分；W15 §5.1 p.55 也把 $F$ 型膜写成 $(B,A,A)$（W15 自身的侧别冲突见 §8.2）。KW06 的源内冲突登记如下。第一，§11 p.184 说 $F$ 型膜是磁本征膜，同页又说磁本征膜是 $(A,B,A)$ 型，这使 p.184 自身把 $F$ 型膜推成 $(A,B,A)$，与 §9 p.125 的 $(B,A,A)$ 冲突；因此 p.184 不能单独用来支持 $(B,A,A)$。

第二，§11.2 p.198 直接说 $F$ 型膜是 $(A,B,A)$ 型，与 §9 p.125 冲突。第三，§5.6 p.77 的正文说 $S$ 把 $(A,B,A)$ 型送到「同型」，而按审校采用的读法，Table 2 的模型交换表对应到膜型别时给出 $(A,B,A)\mapsto(A,A,B)$；这一冲突与 p.77 同列。第四，§12 p.207 先指出零维膜的镜子 Hitchin 纤维是 $(B,A,A)$，随后又说 c.c. 膜是 $(A,B,A)$ 型且「and so is its mirror」，与上述 Table 2 读法（以及同页纤维型别）冲突；本条与 p.77 的「same type」一并列入登记。这些不一致贯穿 arXiv v1–v3，并非本章的排版问题；本文按 §9 p.125、Table 2 的读法与 §12 p.207 的零维膜-纤维部分，统一把磁本征膜/$F$ 型膜记为 $(B,A,A)$，并在易错点中再次提醒。读者引用时务必写明采用哪一处，不要把 §11 的 $(A,B,A)$ 误当成所有磁本征膜的型别〔KW06 §5.6 p.77；KW06 §9 p.125；KW06 §11 p.184；KW06 §11.2 p.198；KW06 §12 p.207〕。

现在说明 c.c. 膜与典范参数 $\Psi$ 的关系。在 GL 扭化中，拓扑场论只依赖一个参数 $\Psi$（在 $t=\pm1$ 时 $\Psi=\operatorname{Re}\tau$；一般 $\Psi$ 还依赖 $t$，见 §3.4）；$S$-对偶把 $(G,\Psi)$ 送到 $({}^L G,-1/(n_g\Psi))$，其中 $n_g$ 由 $G$ 的根长（lacing）决定：$G$ 单边（simply-laced）时 $n_g=1$，非单边时 $n_g=2$ 或 $3$（例如 $B_n,C_n,F_4,G_2$）；平移 $T$ 把 $\Psi$ 送到 $\Psi+1$。固定 $t=1$ 并让 $\theta$ 变动，就得到实数值的 $\Psi=\theta/2\pi=\operatorname{Re}\tau$〔KW06 §11.3 p.201〕。对一般的 $\Psi$，KW06 构造了 c.c. 膜的类比物 $\mathcal B_{\mathrm{c.c.}}^\Psi$：其开弦代数是

$$
\mathcal D_{K_{\mathcal M}^{1/2}\otimes\mathfrak L^\Psi},
$$

其中 $\mathfrak L$ 是 $\mathcal M(G,C)$ 上的行列式线丛；任意 $A$-膜 $\mathcal B'$ 与 $\mathcal B_{\mathrm{c.c.}}^\Psi$ 的开弦是这个代数的一个模〔KW06 §11.3 p.201〕。这个结论的精确化过程值得注意：对整数 $\Psi=n$，作者可以先精确算出代数层为 $\mathcal D_{K_{\mathcal M}^{1/2}\otimes\mathfrak L^n}$；对一般 $\Psi$，再用微扰论证明指数函数 $f(\Psi)$ 是线性的，结合整数点的值得到 $f(\Psi)=\Psi$〔KW06 §11.3 pp.202–206〕。这里有一个关键恒等式：$\mathcal M(G,C)$ 的典范丛同构于 $\mathfrak L^{-2h}$，其中 $h$ 是 $G$ 的对偶 Coxeter 数〔KW06 §11.3 p.206〕。于是 $K_{\mathcal M}^{1/2}\otimes\mathfrak L^\Psi\cong\mathfrak L^{\Psi-h}$；当 $\Psi=h$ 时指数为零，c.c. 弦的代数就是作用在函数上的普通微分算子层，即普通的 $D$-模。把 $S$-对偶与平移 $T^h$ 组合起来，就能把 $\mathcal M_H({}^L G,C)$ 上的零维膜送到 $\mathcal M(G,C)$ 上普通的（未扭化的）$D$-模；这才是几何 Langlands 对偶的通常表述〔KW06 §11.3 p.206〕。由此也可看出：不要把 $\Psi=0$ 时的 $D_{K_{\mathcal M}^{1/2}}$ 直接说成普通 $D$-模；普通的 $D$-模要在 $\Psi=h$ 时才出现。

更具体地，当 $\Psi\neq0$ 时，$B$-场 $B=-\omega_I\operatorname{Re}\tau$ 在 Hitchin 纤维上不是平坦的；$\theta$ 不是 $2\pi$ 的整数倍时，单独的 Hitchin 纤维不再是有效 $A$-膜，因此不能把 $\Psi=0$ 时的 $F$ 型膜直接搬到一般 $\Psi$ 上。KW06 因此先构造 $\mathcal B_{\mathrm{c.c.}}^\Psi$，再证明其开弦代数随 $\Psi$ 的变化是线性的；整数点的精确结果与一般点的线性形式合在一起，才给出 $K^{1/2}\otimes\mathfrak L^\Psi$〔KW06 §11.3 pp.202–206〕。这也说明 $\Psi$ 扮演的是「扭化量」的角色：在 $\Psi=0$ 时它给出 $K^{1/2}$ 的扭化，在 $\Psi=h$ 时与 $K^{1/2}\simeq\mathfrak L^{-h}$ 抵消，在别的值处给出中间扭化。

值得区分三种情形。$\Psi=0$（以及由 $S$ 变换得到的 $\Psi=\infty$）是通常几何 Langlands 的两个特殊点；此时 Hitchin 纤维是有效 $A$-膜，$F$ 型膜有清楚含义〔KW06 §11.3 p.201〕。对一般实 $\Psi$，Hitchin 纤维本身不再是有效 $A$-膜，因为 $B$-场在纤维上非平坦，条件 $F+B|_Y=0$ 无法满足；对有理 $\Psi$，仍可在纤维上找到有限秩 $A$-膜，但不再是简单的秩一膜；$S$-对偶仍然把 $A$-膜映为 $A$-膜〔KW06 §11.3 pp.201–202〕。在整数 $\Psi=n$ 时，KW06 可以取支撑在 $\phi=0$ 的膜 $\mathcal B_n$，Chan–Paton 丛为 $\mathfrak L^n$，并算出 $(\mathcal B_{\mathrm{c.c.}}^n,\mathcal B_n)$ 的开弦模是 $\mathcal D_{K_{\mathcal M}^{1/2}\otimes\mathfrak L^n}$ 上的模；这给出 $f(n)=n$ 的精确数据〔KW06 §11.3 pp.202–203〕。理解这些情形有助于避免把「$\Psi=0$ 的几何 Langlands」与「一般 $\Psi$ 的扭化理论」混为一谈。

![图 7-2　典范余各向同性膜（原讲义第 34 页）](../assets/glp-34.jpg)

图 7-2 把 c.c. 膜的定义压缩在一页里。最上面写的是开弦的一般代数事实：$\operatorname{Hom}(\mathcal B,\tilde{\mathcal B})$ 是 $\operatorname{Hom}(\tilde{\mathcal B},\tilde{\mathcal B})$ 的模，右侧的弦图画出了左端落在 $\mathcal B$、右端落在 $\tilde{\mathcal B}$ 的开弦如何把三个膜串起来；这正是 §7.3 要用的模结构。中间三行是 c.c. 膜的定义：支撑 $Y=X$，$U(1)$ 丛的曲率 $F$ 满足 $(\omega^{-1}F)^2=-1$，从而 $\omega-iF$ 是全纯辛形式。

再往下，讲义把 $\mathcal M_H$ 的辛形式写成 $\omega_K$，并写出 $\omega_K-i\omega_J=\Omega_I=\int_C\delta A\wedge\delta\phi$，旁边标注「想想 $dq\wedge dp$」；最后写「取商并限制到 $T^*\operatorname{Bun}_G^{\mathrm{stable}}$；问 $\operatorname{Hom}(\mathcal B_{\mathrm{c.c.}},\mathcal B_{\mathrm{c.c.}})$ 是什么？」这里需要说明两点。第一，讲义省略了 $(\operatorname{Im}\tau)$ 因子，相当于取 $\tau=i$ 的简化；在一般 $\tau$ 下辛形式是 $(\operatorname{Im}\tau)\omega_K$，而 $F$ 是 $(\operatorname{Im}\tau)\omega_J$，比例因子在 $\omega^{-1}F$ 中抵消，所以条件是尺度无关的。

第二，讲义把 $\mathcal M_H$ 写成「商掉规范变换并限制到 $T^*\operatorname{Bun}_G^{\mathrm{stable}}$」，这只是拓扑场的有限维简化；KW06 正文中的 c.c. 膜是在整个 $\mathcal M_H$ 上定义的，而且为了得到 $\operatorname{Bun}_G$ 上的 $D$-模，膜的物理定义要回到四维规范理论，不能只停留在稳定丛的余切丛上〔KW06 §11.1 p.186；W08 §3 p.5〕。图中的 $\operatorname{Hom}$ 是导出范畴/弦空间意义下的符号，不表示一个可以不加条件就得到的普通向量空间。

### 7.3 开弦代数：从 c.c. 膜到微分算子

本节回答：为什么「c.c. 膜取开弦」会给出 $D$-模？结论先行：c.c. 膜与自身的开弦构成 $\mathcal M(G,C)$ 上的微分算子层 $\mathcal D_{K_{\mathcal M}^{1/2}}$（在一般 $\Psi$ 下带 $\mathfrak L^\Psi$ 扭化）；c.c. 膜与任意在复结构 $K$ 中为 $A$-型的膜的开弦给出这个代数层上的一个模层，从而给出 $D$-模。这个结论的推导只在部分开集 $T^*\mathcal V$ 上成立，且需要「膜能在底层规范理论中定义」这一条件；它不是对任意抽象 $A$-膜都自动成立的定理。

推导从世界面瞬子的消失开始。对填满整个靶空间的余各向同性膜，边界条件把弦端点的法向导数与切向导数联系起来：

$$
G_{IJ}\partial_1\Phi^J=-iF_{IJ}\partial_0\Phi^J .
$$

再加上复结构 $K$ 中的瞬子方程（即映射 $\Phi$ 在复结构 $K$ 中全纯），便得到 $(\omega-iF)\partial_0\Phi=0$。因为 $\omega-iF=-i\Omega_I\operatorname{Im}\tau$ 非退化，瞬子必须为常数。于是纯经典的开弦可观测量就是复结构 $I=\hat N$ 下 $\mathcal M_H$ 上的全纯函数层；量子层面，世界面微扰在 $1/\operatorname{Im}\tau$ 的阶数上按 Poisson 括号形变这个交换代数〔KW06 §11.1 pp.186–189〕。这里的关键技术困难是：若想把开弦代数对 $\mathcal M_H$ 的每个开集都做成层，就会遇到 Moyal–Wigner 乘积的无穷级数不收敛问题；KW06 因此只做**部分层化**：只考虑形如 $T^*\mathcal V\subset\mathcal M_H$、$\mathcal V\subset\mathcal M^{st}(G,C)$ 的开集，并只取沿纤维多项式增长的函数。这样代数由次数不超过 $1$ 的元素生成，所有高阶修正都被二阶数据决定，微扰论自动截断〔KW06 §11.1 pp.189–190〕。读者若只记住一句话：c.c. 弦的代数是一个**层**，但这个层只在 $T^*\mathcal V$ 型开集上有良好定义，而不是在整个 $\mathcal M_H$ 上任意开集都有定义；这正是 F09 后来强调「论证未严格化」的技术核心之一〔F09 §5.3 p.19〕。

在这个部分层化的框架里，$\hat p_\alpha$ 与函数 $f$ 的乘积由 Poisson 括号给出，二阶修正给出转移函数；相容性给出三重闭链，若取值为 $2\pi\mathbb Z$，可定义线丛 $\mathcal L$，开弦代数就是作用在 $\mathcal L$ 截面上的微分算子层 $\mathcal D_{\mathcal L}$〔KW06 §11.1 pp.191–192〕。要确定线丛究竟是哪一个，KW06 使用时间反演对称性 $\mathcal T$：$\mathcal T$ 反转世界面边界的定向，从而把开弦代数的乘法顺序反过来；微分算子层的相反代数满足

$$
\mathcal D_{\mathcal L}^{\mathrm{op}}\cong\mathcal D_{\mathcal L^{-1}\otimes K_X},
$$

所以要求代数与自己的相反代数同构给出 $\mathcal L^2\cong K_X$，自然的选取是 $\mathcal L=K_X^{1/2}$〔KW06 §11.1 pp.193–194〕。$\mathcal M$ 是自旋流形，$K_{\mathcal M}^{1/2}$ 存在；自旋结构不唯一，但扭一个平坦线丛不改变微分算子层，所以代数层不依赖该选取。于是得到 $\operatorname{Hom}(\mathcal B_{\mathrm{c.c.}},\mathcal B_{\mathrm{c.c.}})\simeq\mathcal D_{K_{\mathcal M}^{1/2}}$〔KW06 §11.1 p.194〕。这就是 c.c. 膜自开弦的**环层**；它上面的模层才是 $D$-模。

从整体截面看，c.c. 膜的经典可观测量是 $\mathcal M_H$ 上的整体全纯函数；量子化后要成为 $\mathcal M(G,C)$ 上相互对易的微分算子，即量子可积系统。KW06 强调，$\mathcal M_H$ 上的对易 Hamiltonians 可以量子化为 $K_{\mathcal M}^{1/2}$ 上的微分算子：这一点最初由 Hitchin 对二次函数证明，后由 Beilinson–Drinfeld 对任意次数证明，其二维共形场论来源是群 $G$ 在临界水平 $k=-h$ 的流代数〔KW06 §11.1 pp.194–195〕。这说明开弦代数不是任意的形式构造，它与 Hitchin 系统的量子化深刻相关；也正因如此，c.c. 膜给出的代数才适合作为几何 Langlands 的 $D$-模代数。

一般膜的情形是开闭拓扑场论的标准公理：若 $\mathcal B,\mathcal B'$ 是任意两个膜，则 $(\mathcal B,\mathcal B')$ 弦构成 $(\mathcal B,\mathcal B)$ 弦代数的模；在层化可行之处，这是模层〔KW06 §11.2 p.196〕。取 $\mathcal B=\mathcal B_{\mathrm{c.c.}}$，对任意在复结构 $K$ 中为 $A$-型的膜 $\mathcal B'$，$(\mathcal B_{\mathrm{c.c.}},\mathcal B')$ 弦没有瞬子修正，理由是边界上瞬子为常数、由解析性处处为常数；于是它给出 $\mathcal D_{K_{\mathcal M}^{1/2}}$ 的一个模层，即一个（扭化）$D$-模〔KW06 §11.2 p.196〕。

KW06 举了三个例子：其一，支撑在 $\varphi=0$ 的 $\mathcal M(G,C)$ 上的膜是 $(B,A,A)$ 型，其开弦给出 $K_{\mathcal M}^{1/2}$ 的截面，因而直接看出自开弦代数为什么是 $\mathcal D_{K_{\mathcal M}^{1/2}}$〔KW06 §11.2 pp.196–198〕；其二，支撑在 Hitchin 纤维上的 $F$ 型膜是 $(A,B,A)$ 型（原文此处如此，按本章约定应为 $(B,A,A)$，见 §7.2 的冲突说明），因此也给出 $\mathcal D_{K_{\mathcal M}^{1/2}}$ 的模，这就是几何 Langlands 的基本主张：$F$ 型膜既是磁本征膜，又给出 $\operatorname{Bun}_G$ 上的 $D$-模〔KW06 §11.2 p.198〕；其三，交换情形 $G=U(1)$ 可以显式计算，留到 §8.1〔KW06 §11.2 pp.198–200〕。

对 $B'=\mathcal M$ 的例子还可算得更具体：费米零模空间是 $T\mathcal M$，量子化得到 $\mathcal M$ 上的旋量丛 $K_{\mathcal M}^{1/2}\otimes\bigoplus_j\Omega^{0,j}(\mathcal M)$；BRST 算子化为复结构 $I$ 中的 $\bar\partial$，上同调就是 $K_{\mathcal M}^{1/2}$ 的全纯截面，所以开弦层是 $K_{\mathcal M}^{1/2}$ 的截面层，确实是 $\mathcal D_{K_{\mathcal M}^{1/2}}$ 的模〔KW06 §11.2 pp.196–198〕。这个例子还说明为什么 $B'$ 的支撑必须关于 $\hat N=I$ 是全纯子流形：否则 BRST 算子不会化为 $\bar\partial$。

#### 7.3.1 部分层化与转移函数：为什么得到的是 $\mathcal D_{K_{\mathcal M}^{1/2}}$

本节回答：局部开弦代数为什么会被唯一确定，并且为什么它给出的是微分算子层而不是别的结合代数？结论先行：$\mathcal M_H$ 上的 $\mathbb C^*$ 标度对称性给出一个次数分次；在限制到 $T^*\mathcal V$ 并只取沿纤维多项式增长的函数后，代理由次数 $0$ 与次数 $1$ 的元素生成，所有高阶修正都由二阶数据决定；局部代数因此可以化为作用在某个线丛上的微分算子代数。整体上唯一可能的变化是转移函数的 cocycle，它由三重闭链的常数给出；时间反演进一步把这个线丛固定为 $K_{\mathcal M}^{1/2}$〔KW06 §11.1 pp.188–194〕。

具体地说，KW06 用 $\mathbb C^*$ 群 $\mathcal U$ 作用 $\phi_z\mapsto\lambda\phi_z$ 来分级；典范一形式 $\varpi$ 的次数为 $1$，于是把 $\hbar^{-1}=\operatorname{Im}\tau$（或把 $\hbar$ 本身）赋次数 $1$ 后，$\mathcal U$ 可以提升为量子理论的对称性。若对 $\mathcal M_H$ 的任意开集都要求有代数层，Moyal–Wigner 乘积的无穷级数会导致收敛问题；但限制到 $T^*\mathcal V$（$\mathcal V\subset\mathcal M$）并只取沿纤维多项式增长的函数后，代数由沿纤维次数不超过 $1$ 的函数生成：次数 $0$ 的元素是 $\mathcal V$ 上的全纯函数，它们的乘法不能形变（因为没有负次数可观测量可供补偿）；次数 $1$ 的元素是纤维上的线性函数 $p_\alpha$，对应 $\mathcal V$ 上的全纯向量场。次数 $0$ 与次数 $1$ 的乘积的一阶形变由 Poisson 括号给出：

$$
[\kappa,f]=-i(\operatorname{Im}\tau)^{-1}\kappa(f),
$$

因此可以用

$$
\hat p_\alpha=-\frac{i}{\operatorname{Im}\tau}\frac{\partial}{\partial q^\alpha}
$$

来实现动量算子〔KW06 §11.1 pp.188–192〕。两个次数 $1$ 的元素的乘积还可能有二阶形变，但 $p_\alpha$ 与 $p_\beta$ 的 Poisson 括号为零，它们的对易子在一致性下给出闭二形式，在小开集上可以通过重定义 $\hat p_\alpha\to\hat p_\alpha+\hat A_\alpha$ 消去〔KW06 §11.1 p.191〕。剩下的整体数据是不同开集上 $\hat p_\alpha^{(i)}$ 与 $\hat p_\alpha^{(j)}$ 的差：

$$
\hat p_\alpha^{(i)}=\hat p_\alpha^{(j)}
+\frac{1}{\operatorname{Im}\tau}\frac{\partial s^{(ij)}}{\partial q^\alpha},
$$

以及三重交叠常数的上闭链 $c^{(ijk)}=s^{(ij)}+s^{(jk)}+s^{(ki)}$；当这些常数取 $2\pi\mathbb Z$ 值时，$e^{-is^{(ij)}}$ 是某个线丛 $\mathcal L$ 的转移函数，代数层就是 $\mathcal D_{\mathcal L}$；若取复数值，则可能得到线丛复幂的代数层 $\mathcal D_{\mathcal L^\gamma}$〔KW06 §11.1 pp.191–192〕。最后，时间反演把代数变为相反代数并给出 $\mathcal D_{\mathcal L}^{\mathrm{op}}\simeq\mathcal D_{\mathcal L^{-1}\otimes K}$，这迫使 $\mathcal L\simeq K^{1/2}$〔KW06 §11.1 pp.193–194〕。这就是「部分层化」的精确含义：不是在 $\mathcal M_H$ 的任意开集上都有层，而是在 $T^*\mathcal V$ 型开集上有层；也正因为这个限制，原本可能出现的无穷级数问题被二阶数据截断，得到的是一个真正的层。把这一构造推广到一般 $\Psi$ 时，$\operatorname{Im}\tau$ 与 $\operatorname{Re}\tau$ 的展开给出线性的 $f(\Psi)$，最终得到 $K^{1/2}\otimes\mathfrak L^\Psi$ 上的微分算子层〔KW06 §11.3 pp.203–206〕。

这里要把「模层」与「全局 $D$-模」之间的距离说透。KW06 的构造最初只对 $\mathcal M(G,C)$（稳定丛）给出 $D$-模；但几何 Langlands 需要 $\operatorname{Bun}_G(C)$（所有丛）上的 $D$-模。KW06 的处理方式是：一个 $A$-膜 $(\mathcal B_{\mathrm{c.c.}},\mathcal B')$ 的弦空间之所以能延拓到整个 $\operatorname{Bun}_G$，是因为 $\mathcal B_{\mathrm{c.c.}}$ 与 $\mathcal B'$ 可以**在底层四维规范理论中**由边界条件定义，而不只是在靶空间为 $\mathcal M_H(G,C)$ 的 $\sigma$-模型中定义；KW06 说，对重要的膜证明这一点正是 §12 的目标〔KW06 §11.1 p.186；KW06 §12 p.207〕。所以「取开弦就得到 $D$-模」这句话至少包含三层条件：第一，$\mathcal B'$ 必须是复结构 $K$ 中的 $A$-型膜；第二，开弦必须理解为部分层化后的代数层上的模，而不是把所有弦态当成一个向量空间；第三，若要得到 $\operatorname{Bun}_G$ 上的全局 $D$-模，膜必须来自四维规范理论。忽略这些条件，把 $\operatorname{Hom}(\mathcal B_{\mathrm{c.c.}},\mathcal B)$ 直接称为一个 $D$-模，是本章最容易犯的错误之一〔KW06 §11.1 pp.186–196；F09 §5.3 p.19〕。

![图 7-3　$\operatorname{Hom}(\mathcal B_{\mathrm{c.c.}},\mathcal B_{\mathrm{c.c.}})$ 的开弦代数与 $\operatorname{Hom}(\mathcal B,\mathcal B_{\mathrm{c.c.}})$ 的 $D$-模（原讲义第 35 页）](../assets/glp-35.jpg)

图 7-3 是这一推导的讲义版。顶部写的是 $A$-模型作用量：$S=\frac1\hbar\int_\Sigma f^*(\omega-iF)+\{Q,\cdot\}\simeq\frac1\hbar\int_{f_*\Sigma}dq\wedge dp$，下一行指出这正是「$T^*\operatorname{Bun}_G^{\mathrm{stable}}$ 上粒子的经典作用量」，而 $dq\wedge dp=d(q\,dp)$ 是 Liouville 一形式；路径积分因此给出 $T^*\operatorname{Bun}_G^{\mathrm{stable}}$ 的形变量子化，进而得到 $\mathcal O_X$ 的非交换形变。

图中标出 $q\mapsto q$、$p\mapsto i\hbar\partial/\partial q$：全纯函数变成乘法算子，一阶微分变成动量算子；再「层化」，$\operatorname{Hom}(\mathcal B_{\mathrm{c.c.}},\mathcal B_{\mathrm{c.c.}})$ 成为 $K_X^{1/2}$ 上的微分算子层（图中注明「量子化层上的非平凡 cocycle」的右箭头），于是 $\operatorname{Hom}(\mathcal B_{\mathrm{c.c.}},\mathcal B)$ 是 $D$-模。底部写「电本征膜 $\mathcal B$（本征值 $\epsilon$）$\Longleftrightarrow$ Hecke 特征层 $\operatorname{Hom}(\mathcal B,\mathcal B_{\mathrm{c.c.}})$（本征值 $\epsilon$）」。

这张图的几个简化要看清：它把 $\mathcal M_H$ 局部写成 $T^*\operatorname{Bun}_G^{\mathrm{stable}}$，省略了奇点、非紧方向、$\mathcal M_H$ 含有非稳定 Higgs 丛的部分以及 $\Psi$ 依赖；它把作用量写成 $dq\wedge dp$，省略了世界面 $Q$-恰当项与 $1/\operatorname{Im}\tau$ 的精确归一化；它把 $\operatorname{Hom}$ 写成 $\operatorname{Hom}(\mathcal B,\mathcal B_{\mathrm{c.c.}})$，与 KW06 的 $(\mathcal B_{\mathrm{c.c.}},\mathcal B)$ 次序相反；在导出范畴约定下这涉及左/右模的差别，但物理图像相同：自开弦给出环层，另一膜给出模层，不能把两者方向说反。图中 $K^{1/2}$ 扭化来自时间反演，不是任意选择；这在讲义上没有展开，但 KW06 §11.1 pp.193–194 有明确推导。

### 7.4 范畴化几何 Langlands 与 Hecke 特征层

本节回答：精确的数学陈述是什么，Hecke 特征层在其中占什么位置？结论先行：非分歧情形下，几何 Langlands 猜想有一个范畴化的精确形式，粗略地（在 de Rham 版本、略去导出与 holonomic 等技术限定后）写作

$$
\operatorname{DMod}(\operatorname{Bun}_G)
\;\simeq\;
\operatorname{IndCoh}_{\mathrm{Nilp}}\bigl(\operatorname{LocSys}_{{}^L G}\bigr).
$$

其中 $\operatorname{LocSys}_{{}^L G}$ 是 $C$ 上 ${}^L G$-局部系统（平坦 ${}^L G$-丛）的导出叠；$\operatorname{IndCoh}_{\mathrm{Nilp}}$ 表示具有幂零奇异支撑的归纳凝聚层。这个等价在特征零、处处非分歧、全局情形下已由 2024 年五部曲（GLC1–GLC5）证明，并且在 de Rham、Betti、étale 三种设定中都成立〔SCHOLZE1252 §2 p.18；BENZVI26 §2.5 p.22〕。**这是数学定理，而不是本章前面物理讨论的推论（这一「推论」判断是本文编者的判断）；其范围按 SCHOLZE1252 为：特征零、处处非分歧、全局；全局分歧未证，正特征只有部分结果〔SCHOLZE1252 §2 pp.18–19〕；数域情形不由此策略覆盖〔SCHOLZE1252 §1 Remark 1.9 p.10〕。**

先解释左边。$\operatorname{Bun}_G$ 是 $C$ 上全体全纯 $G$-丛的模叠，不是只含稳定丛的粗糙模空间；$\operatorname{DMod}(\operatorname{Bun}_G)$ 是它上面的 $D$-模（严格说明可用导出范畴；self-consistent 的版本还要限制奇异支撑，见下段）。Hecke 算子由点 $x\in C$ 处的 Hecke 对应给出：粗略地说，它把一个 $G$-丛改为在该点作一次修改的另一个丛；对每个 ${}^L G$ 的表示 $V$，有 Hecke 函子

$$
H_V:\operatorname{DMod}(\operatorname{Bun}_G)\to\operatorname{DMod}(C\times\operatorname{Bun}_G)
$$

（或推到 $\operatorname{Bun}_G$ 上的版本），并由 $C$ 中点的移动生成无穷维 Hecke 代数〔F09 §2 p.8；F09 §3 p.10〕。物理上，这正是前面章节中 't Hooft 线算符在自守侧的影子。更精确地，在谱侧，对表示 $V$ 的 Hecke 函子对应「取 $E$ 的 $V$ 纤维」或「张量 $V_E$」；范畴等价与这些函子的作用相容，即 $C\circ H_V\simeq\operatorname{ev}_V\circ C$（Frenkel 文中的 (3.3)）〔F09 §3 p.11〕。这一点很重要：它给出检验等价的函子性条件，也解释了为什么 Hecke 特征层的「本征值」不是一个数，而是一个向量空间。

Hecke 函子在两边为什么能匹配？数学上的机制是几何 Satake 等价：球面 Hecke 范畴（仿射 Grassmannian 上等变层的卷积范畴）等价于 ${}^L G$ 的表示范畴，于是每个表示 $V$ 自动给出一个 Hecke 函子；这些函子在 $C$ 的每一点同时作用，彼此可交换，从而给出谱作用〔BENZVI26 §3.3 p.16；BENZVI26 §3.5 p.17〕。物理上，这正是 't Hooft 线算符按 ${}^L G$ 的表示分类、并在自守侧通过 Hecke 修正作用的范畴化版本；Frenkel 用 Wilson 函子与 Hecke 函子的相容性来陈述同一件事〔F09 §3 pp.10–11〕。因此，Hecke 特征层不是一个孤立构造，而是整套可交换 Hecke 算子共同本征的谱分解；范畴化等价的强度在于它同时给出所有对象和所有表示标签的函数关系。

右边是谱侧：$\operatorname{LocSys}_{{}^L G}$ 是局部系统的模叠；$\operatorname{IndCoh}_{\mathrm{Nilp}}$ 的下标不能省。为什么需要它？因为 $\operatorname{LocSys}_{{}^L G}$ 有奇点，简单的 $\operatorname{QCoh}$（或 $\operatorname{QCoh}(\operatorname{LocSys})$）在奇点上不够用；需要扩大为 $\operatorname{IndCoh}$，并限制奇异支撑落在幂零锥内。幂零条件大致排除来自环面方向的奇异性，对应 $G$ 的 Langlands 对偶侧「$GL_1$ 部分之外」的几何；在自守侧，这对应要求 $D$-模的奇异支撑落在 $\operatorname{Bun}_G$ 的余切丛中的幂零锥内（在 Hitchin 模空间中即 Hitchin 纤维化的零纤维）〔BENZVI26 §5.1 pp.21–22；SCHOLZE1252 §2 p.12〕。

因此，精确的陈述不是「$\operatorname{DMod}(\operatorname{Bun}_G)\simeq\operatorname{QCoh}(\operatorname{LocSys})$」，也不是把 $\operatorname{IndCoh}_{\mathrm{Nilp}}$ 当作可有可无的技术装饰；Ben-Zvi 在 2026 年的综述中特别提醒，若无这个修正，陈述并不正确〔BENZVI26 §2.5 p.22〕。另一方面，据 SCHOLZE1252 §2 pp.18–19，这条数学定理的证明使用 Kac–Moody 局部化、Whittaker 层、Eisenstein 系列与归纳凝聚层等代数几何工具；本文编者据此判断它与 c.c. 膜的物理推导逻辑独立。BENZVI26 §6.2 p.29 把物理作为下游联系讨论。

从几何上看，$\operatorname{Nilp}$ 正是 $\mathcal M_H$ 的 Hitchin 纤维化零纤维，即由幂零 Higgs 场组成的整体幂零锥；自守侧 $D$-模的奇异支撑落在其中，对应谱侧层沿 Hitchin 纤维的「幂零方向」局部化。幂零条件之所以不是可省的技术细节，是因为 $\operatorname{LocSys}$ 的奇点与 Hitchin 纤维化在环面方向上的退化都由它控制；把 $\operatorname{QCoh}$ 换成 $\operatorname{IndCoh}$ 再把支撑限制到幂零锥，才得到一个与自守侧匹配的稳定范畴〔BENZVI26 §4.2 p.20；BENZVI26 §5.1 pp.21–22〕。

Hecke 特征层是什么？给定一个 ${}^L G$-局部系统 $E$，其 Hecke 特征层是 $\operatorname{DMod}(\operatorname{Bun}_G)$ 中一个满足

$$
H_V(\mathcal F_E)\simeq V_E\otimes\mathcal F_E
$$

的对象，其中 $V_E$ 是 $E$ 的 $V$ 纤维（或相应的局部系统）〔F09 §2 p.8〕。在范畴化对应下，$\mathcal F_E$ 就是谱侧支撑在点 $E$ 上的摩天层 $\mathcal O_E$ 在等价下的像〔F09 §3 pp.10–11；F09 §5.3 p.20〕。因此，Hecke 特征层是「最简单的一类对象」（点层的像），而不是整个对应的全部内容：范畴等价还包含支撑在正维子簇上的对象、非点层、以及所有 Hecke 函子的相容性；只说「给每个局部系统造一个 Hecke 特征层」是把范畴化问题降格成了存在性问题。KW06 的物理图像与此对应得很漂亮：$\operatorname{LocSys}_{{}^L G}$ 上的点层对应 ${}^L G$-平坦丛，镜像到 $\mathcal M_H(G,C)$ 上就是支撑在 Hitchin 纤维上的 $F$ 型膜；再与 c.c. 膜取开弦，就得到 $\operatorname{Bun}_G$ 上的 Hecke 特征层〔F09 §5.3 p.20；W15 §5.4 p.59〕。

这里「本征值」不是数，而是一个向量空间：在物理上把线算符 $L$ 作用在膜 $\mathcal B$ 上写成 $L\mathcal B=\mathcal B\otimes V$，$V$ 就是相应的向量空间；在自守侧这个向量空间是 $V_E$，在 $U(1)$ 情形它是一条线丛的纤维，在 $U(N)$ 情形是若干谱纤维的直和〔W15 §4.1 p.37；W15 §7.2.1 p.74〕。Frenkel 还特别指出，非阿贝尔情形下这些 Hecke 特征层（作为 $D$-模）结构非常复杂；从镜像对称得到的 $A$-膜 $(F_b,\nabla_E)$ 却非常简单。KW06 的 $A$-膜语言因此提供了研究这些复杂 $D$-模的可计算代理〔F09 §5.3 p.20〕。这也解释了为什么物理路线在 2006 年之后仍有生命力：它给出的是另一套更容易操作的范畴。

还要分清 de Rham、Betti 与 étale 三种版本。上面写的是 de Rham 版本，左边是 $D$-模；Betti 版本左边是可构造层（带幂零奇异支撑），右边是 Betti 局部系统叠上的 $\operatorname{IndCoh}_{\mathrm{Nilp}}$；étale 版本是二者的共同核心，且只在由代数闭域上的有限型曲线时可定义〔SCHOLZE1252 §2 p.12；SCHOLZE1252 §2 pp.17–18〕。2024 年的五部曲在特征零同时证明这三个版本；它们通过 Riemann–Hilbert 对应相互等价，但**不要把 $D$-模、Betti 层、étale 层混写成一个范畴**。Frenkel 的三角把其中一个版本画成 $B$-膜范畴与 $D$-模范畴的等价，这在物理直观上很自然，但在数学上必须换成上述精确的谱侧范畴。

为什么物理的 $A$-膜图像更接近 Betti 版本？在 Betti 情形，自守侧是带幂零奇异支撑的可构造层，而 $A$-膜/可构造层的微局部对应（Nadler–Zaslow 等的工作，以及后来 Ben-Zvi–Nadler 对正确自守范畴的分离）正是物理上最自然的；从 de Rham 版本到 Betti 版本则要经过 Riemann–Hilbert 对应〔SCHOLZE1252 §2 p.17；F09 §5.3 p.19〕。Frenkel 的三角形把 $B(Y({}^L G))$ 与 $D$-模放在同一行，但 2024 年证明的三个版本各有自己的技术条件；写综述时应说明，本章的物理推导产生的是 $D$-模（de Rham 侧）的图像，而 Betti 侧的可构造层解释是另一条独立的数学路线。两者在对象和函子层面应当相互对应，但不能把「$D$-模」和「可构造层」当作同一个范畴来回替换。

![图 7-1　范畴化几何 Langlands（原讲义第 19 页）](../assets/glp-19.jpg)

图 7-1 是这个范畴化陈述的讲义版。左侧「Arithmetic」写：平坦 ${}^L G$-丛 $E\in\operatorname{Loc}_{{}^L G}$，先取摩天层 $\mathcal O_E$，再取 $\operatorname{Loc}_{{}^L G}$ 上 $\mathcal O$-模的（导出）范畴；右侧「Automorphic」写：$\operatorname{Bun}_G$ 上的 Hecke 特征层，先看作 $D$-模，再取 $\operatorname{Bun}_G$ 上 $D$-模的（导出）范畴；中间写「Daydream」，一条双向箭头表示等价；底部写「把 $\operatorname{Bun}_G$ 上的 $D$-模谱分解为 Hecke 特征层 $\mathcal F_E$」。

这张图准确画出了「谱分解」的思想：点 $E$ 给出 Hecke 特征层 $\mathcal F_E$，一般 $D$-模期待能分解为这些 Hecke 特征层的组合。需要标注的简化有：它把左边写成 $\operatorname{Loc}_{{}^L G}$ 上 $\mathcal O$-模的导出范畴，而精确的谱侧是带幂零奇异支撑的归纳凝聚层 $\operatorname{IndCoh}_{\mathrm{Nilp}}(\operatorname{LocSys}_{{}^L G})$〔BENZVI26 §2.5 p.22；SCHOLZE1252 §2 p.18〕；它省略了 de Rham/Betti/étale 的版本区分；它把「Daydream」写成一个简单的等价，而在数学上这是 2024 年五部曲的主要定理，且只覆盖特征零非分歧情形〔SCHOLZE1252 §2 p.18〕。图中的「$D$-module」正是我们 §7.3 从 c.c. 膜开弦得到的对象所居住的范畴；但要注意，c.c. 膜只给出其中由 $A$-膜产生的对象，并不自动给出全部 $D$-模，更不构成 2024 年证明的逻辑输入。

#### 7.4.1 谱侧为何是局部系统：'t Hooft 算符与本征值条件

本节回答：为什么几何 Langlands 的谱侧对象是 ${}^L G$ 的局部系统（平坦丛），而不是别的数据？结论先行：在规范理论中，'t Hooft 线算符在自守侧对应 Hecke 算子，而在电侧对应 Wilson 算子；Wilson 算子在电本征膜上的作用由该平坦 ${}^L G$-丛的表示纤维给出。因此 Hecke 算子的联合本征值自然由 ${}^L G$-局部系统参数化；几何 Langlands 的谱侧就是这些联合本征值的模空间。

经典 Langlands 中，非分歧自守表示的特征是它在所有 Hecke 算子下的本征值，而这些本征值由一个 ${}^L G$ 的共轭类/半单参数（一个 Frobenius 共轭类）刻画。几何版本把「自守表示」提升为 $\operatorname{Bun}_G$ 上的 $D$-模（或层），把「Hecke 本征值」提升为 Hecke 函子的同构 $H_V(\mathcal F_E)\simeq V_E\otimes\mathcal F_E$；这里的参数 $E$ 就是一个 ${}^L G$-局部系统，即一个平坦 ${}^L G$-丛〔F09 §2 p.8〕。物理上，$E$ 是电侧的平坦 ${}^L G$-丛；电本征膜是支撑在相应点的零维膜，Wilson 线算符 $W_V$ 在它上面的作用就是张量该点的表示纤维 $V_E$〔W15 §4.2 pp.38–39〕。$S$-对偶把 Wilson 线算符变成 't Hooft 线算符，把电本征膜变成磁本征膜；在自守侧，'t Hooft 算符就是 Hecke 算符。因此，把磁本征膜与 c.c. 膜取开弦得到的 $D$-模，自动继承了电侧的本征值 $E$，即是一个 Hecke 特征层。这个论证解释了谱侧为什么是局部系统，也解释了「Hecke 本征值是向量空间」的来源：$V_E$ 是表示 $V$ 在 $E$ 上的纤维〔F09 §2 p.8；W15 §4.1 p.37〕。

当然，这一物理推导没有给出全部范畴等价的证明；它只解释了「谱侧参数是什么」和「最简单的对象为什么对应到 Hecke 特征层」。要得到整个范畴的等价，还需要证明所有 $D$-模（不仅是来自 $A$-膜的）都能按 Hecke 本征值分解，以及 Hecke 函子的作用与谱侧的张量作用完全一致；这正是几何 Langlands 数学定理的内容，也是 2024 年证明所完成的任务〔SCHOLZE1252 §2 pp.17–19〕。

### 7.5 Frenkel 三角：三条边的不同地位

本节回答：Frenkel 综述中的三角究竟在说什么，哪些边是精确等价、哪些是物理启发？结论先行：三角的三个顶点分别是 $\mathcal M_H(G,C)$ 上的 $A$-膜、$Y({}^L G)$ 上的 $B$-膜、$\operatorname{Bun}_G$ 上的 $D$-模；三条边分别是（i）同调镜像对称/物理 $S$-对偶，（ii）范畴化几何 Langlands，（iii）c.c. 膜翻译。这三条边的逻辑地位不同：第一条与第三条是物理推导，第二条是数学定理（在特征零非分歧范围内）；三角本身不是「由两条边推出第三条」的数学证明。

把三条边写成三行：

$$
\begin{aligned}
&\text{$A$-膜}\bigl(\mathcal M_H(G,C)\bigr)
\;\xleftrightarrow[\text{镜像对称}]{\ (5.2)\ }\;
\text{$B$-膜}\bigl(Y({}^L G)\bigr),\\
&\text{$A$-膜}\bigl(\mathcal M_H(G,C)\bigr)
\;\xrightarrow[\text{c.c. 膜}]{\ (5.4)\ }\;
\operatorname{DMod}(\operatorname{Bun}_G),\\
&\text{$B$-膜}\bigl(Y({}^L G)\bigr)
\;\xrightarrow[\text{范畴化 GL}]{\ (3.1)\ }\;
\operatorname{DMod}(\operatorname{Bun}_G).
\end{aligned}
$$

这里 $Y({}^L G)$ 是 $C$ 上半稳定平坦 ${}^L G$-丛的模空间，而 $\operatorname{LocSys}_{{}^L G}$ 是包含不稳定局部系统的模叠；Frenkel 明确指出二者密切相关但有区别：$\operatorname{LocSys}$ 是叠，$Y$ 是半稳定者的模空间，且物理上更自然的是 $Y$ 关于复解析结构的凝聚层，而几何 Langlands 的精确陈述用的是 $\operatorname{LocSys}$ 上的代数层〔F09 §5.2 pp.17–18〕。因此三角把 $B(Y({}^L G))$ 写在谱侧只是一种纲领性简化；精确的谱侧范畴是上一小节的 $\operatorname{IndCoh}_{\mathrm{Nilp}}(\operatorname{LocSys}_{{}^L G})$，而不是 $Y$ 上凝聚层的导出范畴。这也解释了为什么 2024 年定理的表述需要 $\operatorname{IndCoh}_{\mathrm{Nilp}}$：它处理的是 $\operatorname{LocSys}$ 的奇点，而 $Y$ 的光滑部分看不到这些奇点。

Frenkel 对竖直箭头（5.4）的定位尤其值得留意：他称其为「另一个等价」，并说它与镜像对称或几何 Langlands 都没有关系；它应当是一个一般性陈述，把 $M$ 上 $D$-模的导出范畴与其余切丛 $T^*M$ 上 $A$-膜的导出范畴联系起来（回忆 $\mathcal M_H(G)$ 近似等于 $T^*\operatorname{Bun}_G$）〔F09 §5.3 p.19〕。这正支持本章的读法：c.c. 膜函子是一条一般的 $A$-膜/$D$-模字典，而三角的另外两条边才分别包含 $S$-对偶与几何 Langlands 的内容。KW06 还提出，三条边应兼容 Wilson 函子与 Hecke 函子的作用；Frenkel 把这一点列为三角的「更多结构」〔F09 §5.3 p.19〕。

第一条边（上方，镜像对称）是物理推导：从四维规范理论看，$S$-对偶交换 $G$ 与 ${}^L G$，并在二维约化中交换 $A$-模型与 $B$-模型；在 Hitchin 模空间上，这一镜像对称具体表现为 Hitchin 纤维的对偶环面上的 $T$-对偶。它在物理上非常自然，在数学上是同调镜像对称的一个例子，本章不把它当作已证定理；Frenkel 把它列为期望/物理来源〔F09 §5.2 p.18；KW06 §5 p.56 以下〕（这里的页码以 F09 为准；KW06 的细节由前几章展开）。第二条边（下方，范畴化几何 Langlands）是数学命题：原来是一个猜想，2024 年起在特征零非分歧情形下已成为定理，证明与物理无关〔SCHOLZE1252 §2 p.18〕。第三条边（斜边，c.c. 膜）是 2006 年物理文章提出的翻译：对每个 $A$-膜 $\mathcal A$，定义为 $\mathcal A\mapsto\operatorname{Hom}(\mathcal A_{\mathrm{c.c.}},\mathcal A)$；它被期望是一个 $D$-模，并期望与镜像对称、几何 Langlands 的函子作用相容〔F09 §5.3 p.19〕。Frenkel 在同一页明确说这个论证在当时尚未在数学上严格化，并提到 Nadler–Zaslow 提出了另一条严格的途径〔F09 §5.3 p.19〕。因此，三角的三条边并不互相「证明」：「因为 2024 年证明了下面那条边，所以 c.c. 膜的物理推导也严格了」与「因为物理上三角成立，所以 2024 年定理不必要」都不成立。它们在对象和结构上相互印证，但逻辑上各有来源〔BENZVI26 §6.2 p.29〕。

若要把 c.c. 膜这一边变成定理，至少需要做这些工作：把含余各向同性对象的 $A$-膜范畴组织成一个有层结构的导出范畴；证明函子 $\mathcal A\mapsto\operatorname{Hom}(\mathcal A_{\mathrm{c.c.}},\mathcal A)$ 是正合的并落在 $\operatorname{Bun}_G$ 上的 $D$-模范畴；再证明它与 Hecke 函子相容。Frenkel 说，把不同途径（包括 Nadler–Zaslow 的严格途径）提炼并调和还有许多工作要做〔F09 §5.3 p.19〕。2024 年的证明没有走这条路，所以这些问题并没有由该证明自动解决。

#### 7.5.1 三角上的函子相容性

本节回答：三角除了「三个范畴等价」之外还要求什么？结论先行：三条边上的等价必须与 Wilson/Hecke 函子的作用相容；这是比「存在一个等价」更强的结构，也是物理上判断对应是否正确的重要检验。Frenkel 在 §5.3 的末尾专门指出，三角中其实还有更多结构：三个范畴上都有某些函子的作用，所有等价都应当与这些函子交换〔F09 §5.3 p.19〕。

在 $A$-膜一侧，函子由 't Hooft 圈算符的二维影子给出：它通过修改 $G$-丛来作用，但只限于保持 Higgs 场的修改；在 $B$-膜一侧，是 Wilson 函子；在 $D$-模一侧，是 Hecke 函子。$S$-对偶交换 't Hooft 算子与 Wilson 算子，这解释了为什么镜像对称（上方边）与 Hecke 函子的作用相容；而 $c.c.$ 膜翻译（竖直边）也必须把 $A$-膜上的 't Hooft 作用送到 $D$-模上的 Hecke 作用〔F09 §5.3 p.19〕。W15 的直接证明正是检验了磁本征膜对 't Hooft 算符的本征性，也就是检验了 $c.c.$ 膜翻译与 Hecke 函子相容性在具体例子中的物理实现〔W15 §5.4 p.59〕。因此，三角不仅是三个范畴之间的等价，还是一个「带函子作用的等价」；只在对象层面比较两个范畴的大小，而不检查 Wilson/Hecke 算符的作用是否匹配，是不足以判断物理对应是否正确的。

三角的「非分歧」限制也必须说清。这里的 $C$ 无标记点，没有抛物线结构，没有表面算符；所有 Hecke 修改只发生在普通点。Frenkel 在 §5.4 才讨论带刺穿点的分歧情形，并说明驯顺/野分歧需要更复杂的边界条件与 $D$-模块〔F09 §5.4 pp.20–21〕；W15 整篇也明确只讨论非分歧情形〔W15 §1 p.2〕。本章的 §7 与 §8 都在这一限制下；§11 才处理分歧、Nahm 极点与曲面算子。把本章的三角当成「所有几何 Langlands 情形」的完整陈述，是另一个常见错误。

![图 7-4　平坦 ${}^L G$ 丛、电本征膜、磁本征膜与 Hecke 特征层（原讲义第 36 页）](../assets/glp-36.jpg)

图 7-4 把三角放回 Hitchin 模空间的几何里。左上画曲线 $C$ 上的平坦 ${}^L G$ 丛；左侧「Electric e.brane」是 $\mathcal M_H({}^L G,C)$ 上的电本征膜（点），中间标注「S-duality」的箭头把它送到右侧「Magnetic e.brane」，即 $\mathcal M_H(G,C)$ 上的磁本征膜（$F$ 型膜）；下方写「B-model」与「A-model」由「SYZ」相连，这是纤维 $T$-对偶的镜像对称图像；右侧从磁本征膜有一条弯箭头指向 $\operatorname{Bun}_G$，标注「$\operatorname{Hom}(\bullet,\mathcal B_{\mathrm{c.c.}})$」，指向「Hecke eigensheaf / $D$-module」。这里「$\mathcal M_H^{\mathrm{Flat}}$」与「$\mathcal M_H^{\mathrm{Higgs}}$」是同一超凯勒模空间在复结构 $J$（平坦丛描述）与 $I$（Higgs 丛描述）下的两种读法，不是两个不同的模空间；「SYZ」箭头对应 §5 的镜像对称；弯箭头对应 §7.3 的 c.c. 膜开弦。图没有画出中间的 $B(Y({}^L G))$ 顶点，也没有画出 $\operatorname{IndCoh}_{\mathrm{Nilp}}$ 与奇点修正，因此它是一张物理直觉图，而不是 2024 年定理的逐字陈述。图中「平坦 ${}^L G$ 丛」在数学上对应 $\operatorname{LocSys}_{{}^L G}$ 的点，但图省略了 $\operatorname{LocSys}$ 的叠结构与奇点；这些正是 §7.4 强调的技术点。

### 7.6 为什么它不是定理，以及 2024 年证明的位置

本节回答：c.c. 膜的推导到底算不算证明？结论先行：不算。Frenkel 在 2009 年就明确说，由 c.c. 膜给出的 $(5.4)$ 翻译「尚未在数学上严格化」；2024 年的数学证明是另一条代数几何路线；按本文编者的判断，它与 c.c. 膜论证逻辑独立。把这条物理推导说成已证定理，或说 2024 年证明「严格化了」 c.c. 膜论证，都是错误的。

Frenkel 的原话大意是：尽管这一论证尚未在数学上严格化，它却使人能够描述与 $A$-膜相伴的 $D$-模的重要特征，例如其可约性、它在 $\mathcal M$ 上由局部系统表示的开子集、该局部系统的秩，甚至其单值性〔F09 §5.3 p.19〕。同页他还说，D. Nadler 与 E. Zaslow 提出了另一种（在数学上严格的）途径来建立 $A$-膜范畴与 $D$-模范畴之间的等价；要把这些联系提炼出来并调和不同途径，还有许多工作要做〔F09 §5.3 p.19〕。这说明 c.c. 膜的图像在 2009 年是一种有成果的物理启发，而不是一个已完成的数学定理。

Frenkel 还列举了它能给出的具体预测：与 $A$-膜相伴的 $D$-模的可约性、使其由局部系统表示的开子集、局部系统的秩，以及其单值性；这些预测后来被用来分析几何内窥等具体情形〔F09 §5.3 p.19；F09 §6 p.22〕。由此可见，c.c. 膜论证虽然没有被写成定理，却提供了可操作的结构信息；这也是物理路线的价值所在。c.c. 膜路线的另一价值是它给出了一个统一的几何图像：同一个 $A$-膜在不同复结构中的 $(A,B,A)$、$(B,A,A)$ 型别、镜像到 Hitchin 纤维的对偶、以及 $S$-对偶下 Hecke 算符与 Wilson 算符的交换，都在三角中被组织起来。这种结构性理解即使在没有严格证明的情况下也能指导计算（如 W15 的磁本征膜计算、W09N 的主 $\mathrm{SL}_2$ 解释），并启发了后来的解析形式与量子 Langlands。

但「有启发」不等于「已证明」；在写作中应把这种启发价值与定理地位分开。这一物理路线后来还被用于讨论几何内窥、带分歧的膜与更一般的边界条件：Frenkel 的综述在 §6 用「更一般的膜」来讨论这些推广〔F09 §6 p.22〕；KW06 的 §12 则把膜提升回四维规范理论，讨论 $(B,B,B)$、$(B,A,A)$、$(A,B,A)$ 三类膜的边界条件〔KW06 §12 pp.207–222〕。这些发展说明，c.c. 膜不只是一个「未严格化的技术步骤」，它是一整套物理图像的核心；但也正因为它承载了这么多后续内容，我们更需要在综述中把它标为物理推导，而不是笼统地称为定理。

需要说明的是，Nadler–Zaslow 的严格路线是在 Betti 层与微局部/可构造层的框架下建立 $A$-膜范畴与（带幂零奇异支撑的）层范畴之间的对应；它与 KW06 的 c.c. 膜开弦构造不是同一个范畴陈述，也不自动把 c.c. 膜的开弦代数严格化。Frenkel 说，「要把这一联系提炼出来并调和不同途径，还有许多工作要做」〔F09 §5.3 p.19〕；Betti 情形下正确的自守范畴由 Ben-Zvi–Nadler 分离出来，则是后来数学工作的结果〔SCHOLZE1252 §2 p.17〕。

KW06 自身的措辞也与此一致。KW06 在 §11 中说，$A$-膜范畴与「某类全纯辛流形的非交换形变上的 $B$-膜范畴」的等价此前已有「论证（argued）」〔KW06 §11 p.184；该页膜型别表述与 §9 p.125 冲突，见 §7.2〕；全篇多处用「粗略地说」「部分层化」「在层化可行的范围内」这类限定〔KW06 §11.1 pp.186–190；KW06 §11.2 p.196〕。更重要的是，KW06 的 c.c. 膜是在 $\mathcal M_H$ 的光滑部分上定义的，而它要给出的是 $\operatorname{Bun}_G$ 上的 $D$-模；跨越这一步依靠的是把膜提升回四维规范理论（§12），而且 KW06 明说这对重要的膜「实际上正是 §12 的目标」，并非已经一劳永逸地解决〔KW06 §11.1 p.186〕。因此，即便忽略技术细节，c.c. 膜论证的逻辑结构也是：从四维规范理论选取边界条件 → 得到二维膜 → 与 c.c. 膜开弦 → 得到（部分层化的）$D$-模候选 → 期望它是 $\operatorname{Bun}_G$ 上的 $D$-模；每一步都是物理推导，不是代数几何证明。

2024 年五部曲（GLC1–GLC5）的证明完全是另一条路线。它的主定理是：特征零时，几何 Langlands 猜想在 de Rham、Betti、étale 三种情形中成立；证明先在 de Rham 情形对 $G$ 的秩作归纳，用到 Eisenstein、Whittaker、Kac–Moody 局部化等工具，再通过 Riemann–Hilbert 对应得到其他版本〔SCHOLZE1252 §2 pp.17–19〕。就 SCHOLZE1252 §2 pp.17–19 的证明概览而言，其证明使用的是 Eisenstein、Whittaker、Kac–Moody 局部化等代数几何工具；本文编者据此判断，它没有使用 c.c. 膜、$S$-对偶或本章的镜像对称，因此与本章的物理推导逻辑独立。这里的「独立」是编者的判断，而不是所引文献的原文声明。反过来，KW06 的物理图像也不构成该定理的证明；两者是在对象层面相互吻合：几何 Langlands 的谱侧是 ${}^L G$-局部系统，物理的谱侧是平坦 ${}^L G$-丛与 $B$-膜；自守侧的 $D$-模在物理上由 $A$-膜与 c.c. 膜的开弦给出。Ben-Zvi 在 2026 年综述中把规范理论/膜物理放在「与几何 Langlands 的关系」一节，作为下游联系来讨论，而不是作为证明的出发点〔BENZVI26 §6.2 p.29〕。写作时应采用这样的表述：「2024 年的数学证明与 KW06 的物理预言在对象和结构上对应，但逻辑上独立（这一独立判断是本文编者的判断）」；不要写成「物理证明了 GLC」或「五部曲验证了 KW06 的物理推导」。

还要注意，2024 年证明的范围不应被夸大。它证明的是特征零、处处非分歧、全局的范畴化几何 Langlands；全局分歧情形没有证明，正特征只有部分结果（$p$ 充分大、某个开闭子集 $\operatorname{LocSys}'$；对 $SL_n$ 已知 $\operatorname{LocSys}'=\operatorname{LocSys}$），数域全局情形不由此策略覆盖〔SCHOLZE1252 §1 Remark 1.9 p.10〕。本节只需记住与 §7 相关的结论：按本文编者的判断，2024 年定理与 c.c. 膜路线逻辑独立；c.c. 膜路线仍是一个有价值的物理纲领，它给出了 Hecke 特征层、扭化 $D$-模、谱曲线与可积系统的丰富图像，但不是该定理的证明。

## §8 可计算检验：U(1)、SU(2)/SU(N) 与 Witten 2009/2015

本节回答：上一章的物理图像能不能算出可核对的东西？结论先行：能，但可计算的程度随情形递减。交换群 $G=U(1)$ 的情形就是几何类域论，$c.c.$ 膜的开弦计算给出 Jacobian 上平坦 $\mathbb C^*$ 局部系统的对应，而这一对应在数学上早已由 Fourier–Mukai 变换（Laumon–Rothstein）证明，是框架在可解情形的一次真正检验〔F09 §3 p.10〕。非阿贝尔情形下，Witten 2015 在不假设 $S$-对偶的前提下直接证明：在非分歧、光滑 Hitchin 纤维、minuscule 权等最简条件下，$F$ 型膜是磁本征膜，并用行列式线丛的配对算出了 $U(1)$ 与 $U(N)$ minuscule 权表示下的 Hecke 本征值〔W15 §1 p.2；W15 §5.4 p.59；W15 §7.1–7.2 pp.68–75〕。Witten 2009 则用三维 Bogomolny 方程、Nahm 方程与正则 Nahm 极点解释了主 $\mathrm{SL}_2$ 为何出现〔W09N §1 p.1；W09N §1.3–1.4 pp.4–5〕。这三类结果都是物理推导或一致性检验，不是几何 Langlands 的数学证明；按本文编者的判断，2024 年的证明与它们逻辑独立。

本节只讨论非分歧情形，并且只做到「最简单」的群与表示：$U(1)$、$U(N)$ 或 $SU(N)$ 的minuscule 权表示，以及光滑的一般 Hitchin 纤维。非minuscule 权需要更复杂的单极子冒泡与 Hecke 修正，奇异纤维与分歧点则涉及额外的边界条件和表面算符；这些留在 §11 处理。把 W15 的结论推广到所有约化群、所有表示、所有纤维，不是本文（也不是 W15）声称已经完成的事。

### 8.1 $U(1)$：Jacobian、几何类域论与电荷–磁荷交换

本节回答：在交换情形，$c.c.$ 膜到底给出了什么，为什么它是「几何类域论」的原型？结论先行：$\operatorname{Bun}_{U(1)}$ 是 $C$ 上全纯线丛的模叠 $\operatorname{Pic}(C)$，其零次连通分支是 Jacobian $\operatorname{Jac}(C)$；$c.c.$ 膜与 Hitchin 纤维上的 $F$ 型膜的开弦在 $\operatorname{Jac}(C)$ 上给出一个 $D$-模，它等价于一个平坦 $\mathbb C^*$ 联络；$S$-对偶把这个平坦联络对应到 $C$ 上的平坦 $\mathbb C^*$ 局部系统。这种对应就是几何类域论的 Fourier–Mukai 形式：$C$ 上的平坦 $\mathbb C^*$ 局部系统与 $\operatorname{Jac}(C)$ 上的平坦 $\mathbb C^*$ 局部系统一一对应，其最深刻的原因是 Poincaré 对偶 $H_1(C,\mathbb Z)\simeq H^1(C,\mathbb Z)$。

先把空间说清楚。$C$ 上全纯线丛的模叠 $\operatorname{Bun}_{U(1)}=\operatorname{Pic}(C)$ 不是单个环面：按第一陈类（次数）它分解为可数多个连通分支 $\operatorname{Pic}^d(C)$，每个分支都由 $d$ 标记；零次分支 $\operatorname{Pic}^0(C)$ 就是 Jacobian $\operatorname{Jac}(C)$，它是一个复环面，复维数等于 $g$（$C$ 的亏格），实维数等于 $2g$〔KW06 §11.2 p.198〕。每个线丛还有 $\mathbb C^*$ 自同构（乘以常数），所以 $\operatorname{Bun}_{U(1)}$ 是一个有非平凡稳定化子的叠，而不是 Jacobian 这个复环面本身。几何 Langlands 的右边是叠 $\operatorname{Bun}_{U(1)}$ 上的 $D$-模；但在讨论 $c.c.$ 膜与 $F$ 型膜的对应时，最自然的计算发生在零次分支 $\operatorname{Jac}(C)$ 上，非零次分支则由 Hecke 算符在不同分支之间移动。这一点在下面讨论 $d\neq0$ 时还会出现。

这里要避免一个维数混淆：$\operatorname{Jac}(C)$ 作为复环面，复维数为 $g$、实维数为 $2g$；而 $C$ 上平坦 $\mathbb C^*$ 局部系统的模空间是 $(\mathbb C^*)^{2g}$，复维数为 $2g$。两者角色不同：$\operatorname{Jac}(C)$ 是自守侧的模空间，$(\mathbb C^*)^{2g}$ 是谱侧参数的模空间；它们通过 Poincaré 线丛/Fourier–Mukai 对应，而不是同一个空间。类似地，$\operatorname{Jac}(C)$ 上平坦 $\mathbb C^*$ 局部系统的模空间也是 $(\mathbb C^*)^{2g}$，这与 $c.c.$ 开弦给出的 $D$-模位于 $\operatorname{Jac}(C)$ 上并不矛盾：$D$-模作为层的对象与它的「平坦 $\mathbb C^*$ 联络参数」是两个层次的概念。KW06 在验证对应时用的是 $H_1(C)\simeq H_1(\operatorname{Jac}(C))$，这一步正是把两个 $2g$ 维的参数空间等同起来的关键〔KW06 §11.2 p.200〕。

现在看 $c.c.$ 膜的计算。在复结构 $I$ 下，$U(1)$ 的 Higgs 模空间可以写成

$$
\mathcal M_H(U(1),C)\simeq \operatorname{Jac}(C)\times H^0(C,K),
$$

其中 $\operatorname{Jac}(C)$ 是拓扑平凡的全纯线丛（零次线丛）的模空间，$H^0(C,K)$ 是 Higgs 场的取值空间；Hitchin 纤维化就是到第二因子的投影，其纤维是 $\operatorname{Jac}(C)$〔KW06 §11.2 p.198〕。取一条纤维 $F_p\simeq\operatorname{Jac}(C)$，$F$ 型膜 $\mathcal B_{F_p}$ 支撑在它上面，带一条秩一、拓扑平凡但允许任意酉平坦联络的 Chan–Paton 线丛 $\mathcal L$。$c.c.$ 膜的 Chan–Paton 线丛 $\mathcal N$ 限制到 $F_p$ 上一般是全纯非平凡的；由于 $F_p$ 是环面，其典范丛平凡，因此鬼数为零的 BRST 不变开弦态是 $T_p=\mathcal L\otimes\mathcal N^{-1}|_{F_p}$ 的全纯截面〔KW06 §11.2 p.199〕。更具体地，KW06 把 $A$-模型作用量在左右边界上的贡献加起来，得到作用在 $A_{\bar z}$ 与 $A_z$ 上的正则动量；量子化后它们给出 $\operatorname{Jac}(C)$ 上的协变 $\partial$ 与 $\bar\partial$ 算子，二者合起来定义 $\operatorname{Jac}(C)$ 上的一个平坦联络〔KW06 §11.2 pp.199–200〕。当 $\upsilon=0$ 时这个联络是酉的；一般情况下它是一个复平坦联络。于是 $(c.c.\text{ 膜},F\text{ 型膜})$ 的开弦给出 $\operatorname{Jac}(C)$ 上平凡线丛的一个复平坦联络，等价于一个 $D$-模〔KW06 §11.2 p.200〕。

接着用 $S$-对偶。$S$-对偶把这一族 $A$-膜等同于 $\mathcal M_H(U(1),C)$ 上的全体零维膜；而在复结构 $J$ 下，$\mathcal M_H(U(1),C)$ 就是 $C$ 上平坦 $\mathbb C^*$-丛的模空间〔KW06 §11.2 p.200〕。因此，在交换情形，$S$-对偶在「$C$ 上平坦 $\mathbb C^*$ 联络的规范等价类」与「$\operatorname{Jac}(C)$ 上平坦 $\mathbb C^*$ 联络的规范等价类」之间建立了自然对应〔KW06 §11.2 p.200〕。这个对应可以直接验证：流形 $M$ 上的平坦 $\mathbb C^*$ 联络等同于群同态 $H_1(M,\mathbb Z)\to\mathbb C^*$；于是只需证明 $H_1(C,\mathbb Z)\simeq H_1(\operatorname{Jac}(C),\mathbb Z)$。

由于 $\operatorname{Jac}(C)\simeq H^1(C,\mathbb R)/H^1(C,\mathbb Z)$，这又归结为 $H_1(C,\mathbb Z)\simeq H^1(C,\mathbb Z)$，即 Poincaré 对偶〔KW06 §11.2 p.200〕。这就是几何类域论的核心：它把曲线上的秩一局部系统翻译成其 Jacobian 上的秩一局部系统（等价地，其 Picard 叠上的 Hecke 特征层）。在数学上，这正是 $GL_1$ 的范畴化几何 Langlands 对应，由 Laumon 与 Rothstein 证明为 Fourier–Mukai 变换的一个版本〔F09 §3 p.10〕。所以 $U(1)$ 例子的价值不只是「算出了一个例子」，而是物理推导在可解情形精确重现了已知数学定理，为一般情形提供了可信的原型。

从数学结构看，这个结果就是「几何类域论」的 Fourier–Mukai 形式。取 $C\times\operatorname{Jac}(C)$ 上的 Poincaré 线丛 $\mathcal P$，它给出 $\operatorname{Jac}(C)$ 上的层与 $C$ 上局部系统之间的 Fourier–Mukai 变换；在代数曲线的情形，Laumon 与 Rothstein 证明这正给出 $GL_1$ 的范畴化几何 Langlands 对应〔F09 §3 p.10〕。粗略地说，Fourier–Mukai 变换把谱侧的摩天层（点）变成带平坦联络的线丛；在 $c.c.$ 膜的图像里，这就表现为电侧的零维膜通过 $S$-对偶与 $c.c.$ 开弦变成一个 $D$-模（平坦 $\mathbb C^*$ 联络）〔KW06 §11.2 pp.198–200〕。因为 $\operatorname{Jac}(C)$ 的自对偶性由 Poincaré 线丛实现，$H_1(C)$ 与 $H^1(C)$ 的对偶使「$C$ 上的平坦 $\mathbb C^*$ 局部系统」与「$\operatorname{Jac}(C)$ 上的平坦 $\mathbb C^*$ 局部系统」成为同一份数据的两种呈现；这正是 $U(1)$ 情形为什么如此干净的原因。对一般非阿贝尔群，局部系统不再是一维，Hitchin 纤维也不再自对偶，而需要引入对偶 Hitchin 纤维与 Hecke 特征层；但 Fourier–Mukai 的「把点变成平坦丛」的机制在 $c.c.$ 膜开弦中仍然保留。

从 Hitchin 纤维化的角度看，$U(1)$ 情形也是「纤维 $T$-对偶」的最简例子。$\mathcal M_H(U(1),C)$ 在复结构 $I$ 下是 $\operatorname{Jac}(C)\times H^0(C,K)$，Hitchin 纤维是 $\operatorname{Jac}(C)$，每个纤维都是自对偶环面；$S$-对偶在这些纤维上实现为 $T$-对偶，即把纤维上平坦 $U(1)$ 联络的模空间与对偶纤维上的点互换。因为 $\operatorname{Jac}(C)$ 自对偶，$T$-对偶把 $C$ 上平坦 $\mathbb C^*$ 局部系统的参数空间与 $\operatorname{Jac}(C)$ 上平坦 $\mathbb C^*$ 局部系统的参数空间等同起来。物理上，这可以理解为：'t Hooft 算符在 $\operatorname{Jac}(C)$ 的「磁通量方向」上平移，而 Wilson 算符在「电通量方向」上平移；Fourier–Mukai 变换把动量平移变成坐标平移，于是两者的本征谱相同〔KW06 §11.2 pp.198–200；W15 §7.1.1 p.71〕。这个图像在 $U(1)$ 情形非常直观，而在非阿贝尔情形，Hitchin 纤维与其对偶不再相同，需要用谱覆盖和线丛配对来推广；这正是 W15 的非阿贝尔计算所做的。

再来看电荷与磁荷。W15 把电本征膜取为支撑在点 $x\in\mathcal M_H(U(1),C)$ 的零维膜，其中 $x$ 对应 Higgs 对 $(\mathcal L,\varphi)$。Wilson 线算符 $W^{(d_i)}$ 乘积作用在它上面，得到

$$
\prod_{i=1}^n W^{(d_i)}(y_i,p_i)\,\mathcal B
=\mathcal B\otimes\left(\bigotimes_{i=1}^n\mathcal L|_{p_i}^{d_i}\right),
$$

这里 $d_i$ 是电（Wilson）荷〔W15 §7.1.1 pp.68–71〕。对偶的 $F$ 型磁本征膜 $\hat{\mathcal B}$ 支撑在 Hitchin 纤维上；根据 §6 的线丛对偶，其 Chan–Paton 线丛在点 $M$ 处的纤维为 $\langle\mathcal L,\mathcal M\rangle$（固定电侧的 $\mathcal L$，让 $\mathcal M$ 遍历对偶纤维的参数）。't Hooft 算符 $T^{(d)}$ 作用对应 Hecke 变换 $\mathcal M\mapsto\mathcal M\otimes\mathcal O(p)^d$；把 Chan–Paton 丛拉回，利用配对的双线性可得

$$
\langle\mathcal L,\mathcal M\otimes\mathcal O(p)^d\rangle
=\langle\mathcal L,\mathcal M\rangle\otimes\langle\mathcal L,\mathcal O(p)^d\rangle
=\langle\mathcal L,\mathcal M\rangle\otimes\mathcal L|_p^d .
$$

于是 $\hat{\mathcal B}$ 是磁本征膜，且

$$
\prod_{i=1}^n T^{(d_i)}(y_i,p_i)\,\hat{\mathcal B}
=\hat{\mathcal B}\otimes\left(\bigotimes_{i=1}^n\mathcal L|_{p_i}^{d_i}\right),
$$

其本征值与电侧完全相同〔W15 §7.1.1 pp.70–71〕。这里 $d_i$ 在电侧是 Wilson 的电荷（$n$ 或 $d$），在磁侧是 't Hooft 的磁荷（$m$ 或 $d$）；$S$-对偶交换 Wilson 线算符与 't Hooft 线算符，因此也交换电、磁荷，$m\leftrightarrow n$〔W15 §7.1.1 p.71；KW06 §11.2 p.200〕。在 $U(1)$ 情形 $S$-对偶把 $U(1)$ 送到自身（GNO 对偶在根/余根层面仍为 $U(1)$），所以这一交换在同一规范群上表现为电、磁两种荷的对换。

但这里有一个不能忽略的限定：**当总电荷 $d=\sum_i d_i\neq0$ 时，'t Hooft 算符乘积把线丛的次数平移 $d$，从而把 Higgs 对映出 $\mathcal M_H(U(1),C)$**，因为 $\mathcal M_H(U(1),C)$ 只参数化零次线丛的 Higgs 对〔W15 §7.1.1 pp.69–70〕。这时「膜」携带磁通量，不能只在靶空间为 $\mathcal M_H(U(1),C)$ 的 $\sigma$-模型中描述；完整描述需要在低能理论中加入未被破缺的 $U(1)$ 向量多重态，并考虑扩展 Bogomolny 方程的解：$C$ 上次数为 $d$ 的线丛取曲率 $F=2\pi d\,\omega$（$\int_C\omega=1$），Higgs 场的时间分量取 $\phi_0=2\pi y\,d$〔W15 §7.1.2 pp.71–72〕。这也解释了为什么在 $d\neq0$ 时「本征值」依赖于万有线丛的选择，并不是一个规范不变的数，而是一个受扭曲的线；$d=0$ 时这些麻烦才消失。再往上一层，在完整的 $U(1)$ 规范理论中，非零净电荷的膜带有扭曲线丛，而 $d=0$ 的中性膜才是普通线丛；要恰当地处理带电磁荷的膜，必须保留 $U(1)$ 向量多重态〔W15 §7.1.2 p.72〕。这一点同时也预示了非阿贝尔情形中 $U(1)$ 中心带来的同类问题，下面会再次出现。

### 8.2 非阿贝尔：Hitchin 纤维、't Hooft 本征值与 W15 的直接证明

本节回答：非阿贝尔情形下 $F$ 型膜确实是磁本征膜吗？它的本征值如何计算？结论先行：Witten 2015 在不假设电磁对偶的前提下，对非分歧、光滑 Hitchin 纤维和minuscule 权表示证明了 $F$ 型膜（秩一、支撑在纤维上、带平坦 Chan–Paton 线丛的 $A$-膜）对 't Hooft 线算符本征；利用 Deligne 的行列式线丛配对，可以算出 $U(1)$ 情形的本征值 $\bigotimes_i\mathcal L|_{p_i}^{d_i}$，以及 $U(N)$ minuscule 权表示情形的本征值 $\bigoplus_i\mathcal M|_{q_i}$，二者分别与电侧 Wilson 算符的结果逐项吻合〔W15 §5.4 p.59；W15 §7.1–7.2 pp.68–75〕。这不是数学证明，但它是独立于 $S$-对偶的物理检验，因而比单纯引用对偶预言更有说服力。

先回顾 W15 的目标。W15 开头说，本文的主要目标是具体说明（**不假设电磁对偶性**）为什么 $\mathcal M_H$ 上某些简单的 $A$-膜，正如对偶所预言的那样，是磁本征膜；它只考虑非分歧情形，因此不引入表面算符〔W15 §1 p.2〕。它所讨论的膜正是秩一、支撑在 Hitchin 纤维化的一条纤维上、与零维膜对偶的膜，即 $F$ 型膜。注意这里的「不假设 $S$-对偶」只意味着不再把「$F$ 型膜是磁本征膜」建立在对偶上；它仍然使用四维 $\mathcal N=4$ 理论的扭化、't Hooft 线算符与 Hecke 修正的对应（这一对应本身是 KW06 的物理内容），也仍然使用 Hitchin 模空间的几何。因此它是物理推导，不是纯数学证明。

这里必须登记一处 W15 自身的侧别冲突。§4.2 p.37 明确说几何 Langlands 对偶来自 ${}^L G$ 的 Wilson 算符与 $G$ 的 't Hooft 算符的对偶，因而对偶把 ${}^L G$ 侧的电本征膜送到 $G$ 侧的磁本征膜；§1 p.2 的总体设定也按这一方向陈述。然而 §5.1 pp.54–55 在讨论磁本征膜时却说该对应关心的是 $\mathcal M_H(G,C)$ 上的 $B$-膜与 $\mathcal M_H({}^L G,C)$ 上的 $A$-膜，并把 Wilson 算符写在 $\mathcal M_H(G,C)$、't Hooft 算符写在 $\mathcal M_H({}^L G,C)$，把 $\mathcal M_H(G,C)$ 上的零维膜称为电本征膜、其在 $\mathcal M_H({}^L G,C)$ 上的对偶称为磁本征膜；§5.2 p.56 也继续在 $\mathcal M_H({}^L G,C)$ 上讨论 $F$ 型膜。这与 §4.2 p.37（及 KW06 的原始约定）方向相反。本章采用 **电在 $\mathcal M_H({}^L G,C)$、磁在 $\mathcal M_H(G,C)$** 的约定（与 §4.2 p.37 的侧别方向一致）；阅读 W15 §5.1–5.2 时应把其中的 $G$ 与 ${}^L G$ 角色对换。W15 §7.1–7.2 的具体计算中 $G={}^L G=U(1)$ 或 $U(N)$（或改用 ${}^L G=SU(N)$、$G=SU(N)/\mathbb Z_N$），群标签的混淆不影响计算本身，但综述转述时必须明确采用的是哪一套侧别约定〔W15 §1 p.2；W15 §4.2 p.37；W15 §5.1 pp.54–55；W15 §5.2 p.56〕。

Hitchin 纤维化与纤维的几何是基础。Hitchin 映射 $\pi:\mathcal M_H(G,C)\to\mathcal B$ 把 Higgs 丛送到 Higgs 场的特征多项式；一般纤维是复阿贝尔簇（更精确地说，是阿贝尔簇的 torsor）〔W08 §3 p.4〕。在 $U(N)$ 情形，用谱覆盖 $\psi:D\to C$（次数为 $N$ 的有限覆盖）可以把 Higgs 丛 $(E,\varphi)$ 对应到 $D$ 上一个零次线丛 $\mathcal M$；Hitchin 纤维就是 $\operatorname{Pic}^0(D)=\operatorname{Jac}(D)$，因而确实是自对偶的阿贝尔簇〔W15 §2.6.2 p.13；W15 §2.6.5 p.17〕。$SU(N)$ 的纤维更微妙：它连通的复 torus 在 $N$ 为奇数时典范地是阿贝尔簇，在 $N$ 为偶数时需要选择 $C$ 上的自旋结构 $K^{1/2}$ 才能成为阿贝尔簇；它对应谱覆盖上的满足迹条件 $\operatorname{Nm}(\mathcal L)=\mathcal O$ 的线丛，或更一般地 $\operatorname{Nm}(\mathcal L)=\mathcal L_0$ 的线丛，纤维是 Prym 型阿贝尔簇；商掉中心后与 $PSU(N)$ 的情形联系起来〔W15 §2.6.4–§2.6.6 pp.16–18〕。本章不对谱曲线写具体方程，只需用到如下事实：一般 Hitchin 纤维是复环面/阿贝尔簇的 torsor，$F$ 型膜可以支撑在其上；具体计算通过谱覆盖上的线丛进行。

把谱覆盖的构造说得稍具体些。对 $U(N)$，在 Higgs 场 $\varphi$（作为 $N\times N$ 矩阵值全纯一形式）于一般点正则半单的情形，特征多项式 $\det(y-\varphi)=0$ 在 $C$ 上定义一条 $N$ 重谱曲线 $\psi:D\to C$。给定 $D$ 上的一个线丛 $\mathcal M$（对 $U(N)$ 没有额外的迹条件，对 $SU(N)$ 则要求 $\operatorname{Nm}(\mathcal M)$ 为指定线丛，例如对零次情形要求为 $\mathcal O$），取直像 $E=\psi_*\mathcal M$，并用 $y$ 的乘法作用定义 $\varphi=\psi_*(y)$，就得到 $C$ 上的 Higgs 丛 $(E,\varphi)$；反过来，一般的 Higgs 丛（至少在谱曲线光滑、分歧性良好的开集上）都可以这样得到〔W15 §2.6.1–§2.6.3 pp.10–14〕。这就是阿贝尔化：把非阿贝尔的 $G$-Higgs 丛换成谱曲线上的线丛。它的代价是工作曲线从 $C$ 变成 $D$，而收益是 't Hooft/Hecke 修正变成谱曲线上线丛的张量或平移，因而可以用 §8.2 中的线丛配对直接计算本征值。对 $SU(N)$ 还要注意迹为零/行列式条件；对 $PSU(N)$ 则要处理离散磁通量 $\xi$ 标记的不同分支〔W15 §2.6.5 p.17；W15 §2.6.6 p.18〕。这些细节正是为什么 W15 只讨论最简单情形的理由之一。

为什么 $F$ 型膜会是磁本征膜？关键在于 't Hooft 算符作用在 Higgs 丛上对应 $\varphi$-不变的 Hecke 修正，而 Hecke 修正**保持 Higgs 场的特征多项式**，因此保持 Hitchin 映射的值，把一条 Hitchin 纤维映到自身〔W15 §5.2 p.56〕。于是可以逐纤维地研究 't Hooft 算符如何作用在支撑在纤维上的膜的 Chan–Paton 线丛上。W15 先对minuscule 权表示说明：若 ${}^L G=U(N)$，自然表示的最高权为 ${}^L w=(1,0,\dots,0)$；在谱覆盖上，点 $p\in C$ 上方有 $N$ 个点 $q_1,\dots,q_N\in D$，'t Hooft 算符对应 $N$ 种可能的 $\varphi$-不变微小 Hecke 修正，它们把谱覆盖上的线丛 $\mathcal L$ 分别变为 $\mathcal L(q_i)$（差一个归一化约定）〔W15 §5.2 pp.56–57；W15 §4.5 pp.49–54〕。对一般minuscule 权 ${}^L w(k;r)=(r+1,\dots,r+1,r,\dots,r)$，对应的 Hecke 修正按 ${}^L w(k;r)$ 的权把 $\mathcal L$ 变为 $\mathcal L(\sum_i m_i q_i)$，其中 $m_i$ 取 $0$ 或 $1$ 并按子集 $\alpha$ 选择，再加上 $\det$ 的幂次 $r$〔W15 §7.2.1 p.74〕。

现在取支撑在光滑纤维 $F$ 上、带秩一平坦 Chan–Paton 线丛 $\mathcal U$ 的 $F$ 型膜。$F$ 是复环面，$\mathcal U$ 的一阶陈类为零；在复结构 $I$ 下 $\mathcal U$ 是全纯线丛并带相容的平坦联络，在复结构 $J,K$ 下是 $A$-膜。W15 明确把这种膜记为 $(B,A,A)$ 型〔W15 §5.1 p.55；W15 §5.2 p.56〕。对一个平移 $e\in F$，平坦线丛的平移拉回满足

$$
t_e^*\mathcal U\simeq\mathcal U\otimes\mathcal N_e,
$$

其中 $\mathcal N_e$ 是某个一维向量空间（本征线）〔W15 §5.3 p.58〕。这个公式对全纯且 $c_1=0$ 的线丛同样成立：它总有相容的平坦联络，而平坦线丛由沿一维闭链的和乐决定，平移显然保持这些和乐。于是把 't Hooft 算符对应的所有 $\varphi$-不变 Hecke 修正 $\Phi_i$ 用上，它在 Chan–Paton 丛上的作用就是 $\sum_i\Phi_i^*$，从而

$$
T({}^L w;p)\,\mathcal B
=\mathcal B\otimes\left(\bigoplus_i\mathcal N_i\right)
$$

对某个一维向量空间 $\bigoplus_i\mathcal N_i$ 成立，即 $\mathcal B$ 是磁本征膜〔W15 §5.4 p.59〕。这个论证没有用到 $S$-对偶，只用了 't Hooft 算符的 Hecke 修正定义、平凡陈类的平坦线丛在平移下的本征性以及 Hitchin 纤维化的几何。若 Chan–Paton 丛的秩大于一，它只是固定向量空间与一个秩一本征膜的直和，不会给出新的秩一本征膜〔W15 §5.4 p.59〕。这里还要注意任意性：只有 $c_1(\mathcal U)=0$ 的线丛才带平坦联络，才能成为 $A$-膜；若 $c_1\neq0$，Hecke 作用不一定使它保持为平坦线丛〔W15 §5.4 p.59〕。

接下来计算本征值 $\bigoplus_i\mathcal N_i$ 到底是什么。W15 的 §6 发展了行列式线丛配对。对 $D$ 上两条线丛 $\mathcal L,\mathcal M$，定义

$$
\langle\mathcal L,\mathcal M\rangle
=\frac{\det H^*(D,\mathcal L)\otimes\det H^*(D,\mathcal M)}
{\det H^*(D,\mathcal L\otimes\mathcal M)\otimes\det H^*(D,\mathcal O)},
$$

其中按 W15 的约定 $\det H^*(D,\mathcal L)=\det H^0(D,\mathcal L)^{-1}\otimes\det H^1(D,\mathcal L)$（不同文献可能取相反的约定，引用公式时要注意）〔W15 §6 p.59；W15 §6.1 p.60〕。这个配对对两个变量都是双线性的；当 $\mathcal M=\mathcal O(\sum_i n_i q_i)$ 时，利用短正合列可得

$$
\langle\mathcal L,\mathcal M\rangle
\simeq\bigotimes_i \mathcal L|_{q_i}^{n_i}
$$

〔W15 §6.1 pp.60–62〕。现在把这套配对用在 $U(1)$ 与 $U(N)$ 的本征值计算上。

$U(1)$ 的计算已在上一小节说明：固定电侧的线丛 $\mathcal L$，磁侧 $F$ 型膜的 Chan–Paton 丛是 $\langle\mathcal L,\mathcal M\rangle$，'t Hooft 算符对应 $\mathcal M\mapsto\mathcal M\otimes\mathcal O(p)^d$，于是本征线为 $\langle\mathcal L,\mathcal O(p)^d\rangle=\mathcal L|_p^d$，与电侧 Wilson 算符的结果一致〔W15 §7.1.1 pp.70–71〕。

$U(N)$ 的计算是同样的逐本征空间计算。取 ${}^L G=G=U(N)$，令磁本征膜的表示标签为自然表示的minuscule 权 ${}^L w=(1,0,\dots,0)$。电侧取支撑在点 $x$ 的零维膜 $\mathcal B$，对应的 Higgs 丛为 $(E,\varphi)$；取点 $p$ 使 $\varphi(p)$ 正则半单，则在本征值方程中 $p$ 上方有 $N$ 个点 $q_1,\dots,q_N\in D$，$\mathcal E_{H,V}|_{p\times x}$ 分解为各本征空间 $\oplus_i\mathcal M|_{q_i}$（这里 Higgs 丛由零次线丛 $\mathcal M\to D$ 决定）〔W15 §7.2.1 p.73〕。Wilson 算符 $W({}^L w;p)$ 作用在 $\mathcal B$ 上给出

$$
W({}^L w;p)\,\mathcal B
=\mathcal B\otimes\left(\bigoplus_{i=1}^N\mathcal M|_{q_i}\right)
$$

〔W15 §7.2.1 p.73〕。磁侧的对偶膜 $\hat{\mathcal B}$ 支撑在包含 $x$ 的 Hitchin 纤维 $F$ 上，其 Chan–Paton 丛 $\mathcal U$ 在对应于零次线丛 $\mathcal L\to D$ 的点处的纤维为 $\langle\mathcal L,\mathcal M\rangle$。't Hooft 算符 $T({}^L w;p)$ 通过 $N$ 种可能的 $\varphi$-不变 Hecke 修正 $\Phi_i$ 作用，$\Phi_i$ 把 $\mathcal L$ 送到 $\mathcal L(q_i)$；由配对的双线性，

$$
\langle\mathcal L(q_i),\mathcal M\rangle
=\langle\mathcal L,\mathcal M\rangle\otimes\mathcal M|_{q_i}.
$$

对所有 $\Phi_i$ 求和，得到

$$
T({}^L w;p)\,\hat{\mathcal B}
=\hat{\mathcal B}\otimes\left(\bigoplus_{i=1}^N\mathcal M|_{q_i}\right),
$$

与电侧完全一致〔W15 §7.2.1 p.74〕。本征值是一个 $N$ 维向量空间，由谱覆盖上各纤维 $\mathcal M|_{q_i}$ 的直和给出；这正是前面说过的「Hecke 本征值是向量空间而不是数」的具体体现。对其他minuscule 权 ${}^L w(k;r)$，电侧给出 $\bigoplus_\alpha\mathcal M|_\alpha\otimes(\bigotimes_i\mathcal M|_{q_i})^r$，磁侧通过 $\Phi_\alpha:\mathcal L\mapsto\mathcal L\otimes(\bigotimes_{i\in\alpha}\mathcal O(q_i))\otimes(\bigotimes_i\mathcal O(q_i))^r$ 得到相同结果〔W15 §7.2.1 p.74〕。

这个计算与 $S$-对偶的预言是什么关系？$S$-对偶预言说，电侧的零维膜（作用于 Wilson 算符）与磁侧的 $F$ 型膜（作用于 't Hooft 算符）应当给出相同的本征值；W15 的计算则在不假设对偶的前提下，分别算出电侧与磁侧的本征值并发现它们逐项相等。这正是「对偶预言在最小情形下得到独立检验」的精确含义。它没有证明 $S$-对偶本身，但说明：只要接受 't Hooft 算符对应 $\varphi$-不变 Hecke 修正这一 KW06 的物理字典，那么磁本征膜的 Hecke 本征值就自动与电侧一致；换句话说，$F$ 型膜的磁本征性质并不是 $S$-对偶的额外输入，而是 Hitchin 纤维的几何与谱覆盖上线丛配对的必然结果。这个结论之所以有意义，是因为它把对偶的预言与独立计算的几何量联系了起来。

这里有一个重要的限度与修正。对一般的minuscule 权，权重之和为 $\Delta=k+rN$；一组 't Hooft 算符的乘积把 $c_1(E)$ 平移 $\Delta$。但作为 $\sigma$-模型靶空间的 $\mathcal M_H$ 只参数化 $c_1(E)=0$ 的 Higgs 丛；当 $\Delta\neq0$ 时，我们再次遇到 $U(1)$ 情形中的问题：需要保留低能 $U(1)$ 规范理论（$U(N)$ 的中心是 $U(1)$），用扭曲的 Chan–Paton 丛描述带磁通量的膜，本征值依赖于万有线丛的选择，不再是一个普通线丛〔W15 §7.2.2 pp.74–75〕。W15 指出，避免这一问题的一个办法是改取 ${}^L G=SU(N)$，此时对应的规范群是 $G=SU(N)/\mathbb Z_N$；在 $PSU(N)$ 的描述中 $c_1$ 本来就只在模 $N$ 的意义下有定义，权之和 $\Delta$ 只能是 $N$ 的倍数，不再产生额外的连续 $U(1)$ 多重态，因而可以用与 $U(N)$ 完全相同的方式分析 SU(N) 的微小表示〔W15 §7.2.2 p.75；W15 §2.6.6 p.18〕。所以要特别小心：W15 §7.2 的具体计算是在 ${}^L G=G=U(N)$ 下写出的，SU(N) 的结果是同一论证的对应版本，并附有 $G=SU(N)/\mathbb Z_N$ 的说明；$SU(2)$ 是 $N=2$ 的特例，其非阿贝尔的对应关系是 $SU(2)$ 与 $PSU(2)=SO(3)$，W15 §4.5.4 p.52 对 $SO(3)$ 与 $SU(2)$ 的微小表示作了类比说明。不要把这些情形误写成同一种中心结构。

为什么 W15 在 §7.2 结尾要从 $U(N)$ 切换到 $SU(N)$？这与规范群的中心有关。GNO/Langlands 对偶交换电荷格与磁荷格；$U(N)$ 的中心是连续的 $U(1)$，因此它的 't Hooft 算符可以连续地平移 $c_1$，这正是 $d\neq0$ 或 $\Delta\neq0$ 时出现额外 $U(1)$ 向量多重态的原因。$SU(N)$ 的中心是有限的 $\mathbb Z_N$，相应的 't Hooft 磁通量在 $C$ 上是离散的（$H^2(C,\mathbb Z_N)\cong\mathbb Z_N$），可以被平坦丛或 Hitchin 方程的解携带，而 $\mathcal M_H(SU(N),C)$ 也可以有由离散 $\xi$ 标记的连通分支。W15 选择 ${}^L G=SU(N)$ 时，$G$ 是 $SU(N)/\mathbb Z_N$，在 $PSU(N)$ 丛的描述中 $c_1$ 只到模 $N$ 有意义，因此权之和 $\Delta$ 的变化不产生连续自由度，计算可以保持干净〔W15 §7.2.2 p.75；W15 §2.6.6 p.18〕。这也说明为什么「$SU(N)$ 情形」在物理与数学文献中常需要同时说明是 $SU(N)$ 还是 $PSU(N)$：它们的局部李代数相同，但中心/整体拓扑不同，因而电荷格、磁通量分支和 Hecke 修正的允许类型都不同。

最后，把本征值当作普通线丛还需要一个限定：W15 §6.2–6.3 说明，当固定线丛 $\mathcal L$ 或 $\mathcal M$ 的次数不为零时，配对 $\langle\mathcal L,\mathcal M\rangle$ 给出的是由万有线丛选择扭曲的线丛，而不是 $\operatorname{Pic}^c(D)$ 上的普通线丛；它与一个 gerbe 的幂有关。只有在次数为零（或先选定平凡化）时，本征值才是典范的线丛；这也与前面 $U(1)$ 的 $d\neq0$ 以及 $U(N)$ 的 $\Delta\neq0$ 问题相呼应：总电荷非零时，膜的陈–帕顿丛是扭曲线丛，本征值不是规范不变的数〔W15 §6.2 pp.61–62；W15 §6.3 pp.63–65〕。

### 8.3 Witten 2009：主 $\mathrm{SL}_2$ 与 Nahm–Bogomolny 方程

本节回答：几何 Langlands 中为何会出现对偶群的主 $\mathrm{SL}_2$ 子群？结论先行：Witten 2009 用四维规范理论的三维约化解释了这一点。在 $G$ 侧的 $\widehat A$-模型中，'t Hooft 算符奇点与混合边界条件把物理态空间实现为 Hecke 修正模空间 $\mathcal N(\rho)$ 的上同调；在对偶的 $\widehat B$-模型中，正则 Nahm 极点给出了主 $\mathrm{SL}_2$ 嵌入，Nahm 方程的唯一解把物理 Hilbert 空间固定为对偶群的表示 $R^\vee$，而 A-侧的上同调次数分次对应于主 $\mathrm{SL}_2$ 的 Cartan 生成元 $t_3$ 的作用。这是物理推导，不是几何 Langlands 的数学证明；它解释了数学中主 $\mathrm{SL}_2$（以及其后的 oper）现象的规范理论来源。

先把数学侧的事实说清。几何 Langlands 对偶把对偶群 ${}^L G$ 的一个不可约表示 $R^\vee$（更准确地说，是其最高权对应的同态）与 $C$ 上某个模空间 $\mathcal N(\rho)$ 的上同调联系起来。$\mathcal N(\rho)$ 是 $\mathbb P^1$ 上平凡 $G_\mathbb C$-丛在点 $p$ 处、型为 $\rho$ 的 Hecke 修正的模空间；它有自然紧化 $\overline{\mathcal N}(\rho)$，在三维 Bogomolny 方程的表述中，紧化由单极子冒泡实现，类似于四维瞬子冒泡〔W09N §1.2–1.3 pp.3–4〕。$\mathcal N(\rho)$ 是仿射 Grassmannian 中的一个 Schubert 胞腔，$\overline{\mathcal N}(\rho)$ 是其 Schubert 闭链；当 $R^\vee$ 是微小表示时，Hecke 修正都是 $\rho$ 型的，紧化只允许最高权更小的表示对应的修正〔W09N §1.3 p.3〕。

最简单的例子是 ${}^L G_\mathbb C=\mathrm{SL}(N,\mathbb C)$、$R^\vee$ 为自然的 $N$ 维表示。此时 $R^\vee$ 是微小表示，$\mathcal N(\rho)=\mathbb P^{N-1}$；其上同调由类 $1,x,x^2,\dots,x^{N-1}$ 张成，各生成元的次数为 $0,2,\dots,2N-2$，上同调的总维数 $N$ 正好等于 $R^\vee$ 的维数〔W09N §1.3 pp.3–4〕。

把最简例子写具体些。取 ${}^L G=SU(N)$，相应地 $G=PSU(N)$；在 $\mathbb P^1$ 上取平凡 $N$ 维向量丛，在点 $p$ 附近取局部坐标 $z$，任取一维子空间 $S\subset\mathbb C^N$。定义 Hecke 修正 $V$ 的全纯截面为在 $p$ 外与平凡丛截面相同、而在 $p$ 附近形如 $v=a+s/z$ 的截面，其中 $a,s$ 在 $z=0$ 处全纯且 $s(0)\in S$〔W09N §1.2 p.2〕。这样的 $V$ 依赖 $S$，因此这些 Hecke 修正的模空间正是 $\mathbb P^{N-1}$；这就是 $R^\vee$ 为自然表示时 $N(\rho)$ 的全部微小 Hecke 修正〔W09N §1.2 p.2〕。$H^*(\mathbb P^{N-1})$ 的生成元与次数立即给出 $N$ 个本征值 $0,2,\dots,2N-2$（平移后为 $h$ 的对角元），而二维类 $x$ 对应升算子 $f$。这个具体构造与 W15 的谱覆盖计算是同一件事在 $\mathbb P^1$ 上的简化版本：前者用几何不变量/上同调看主 $\mathrm{SL}_2$，后者用 Hitchin 纤维上的线丛配对计算 Hecke 本征值；它们分别从「拓扑/表示论」和「谱曲线/线丛」两条路径体现了同一物理结构。把次数平移 $-(N-1)$ 后，次数分次算子写成对角矩阵

$$
h=\operatorname{diag}\bigl(N-1,N-3,\dots,-(N-1)\bigr).
$$

W09N 指出，这个 $h$ 正是 ${}^L G_\mathbb C$ 的 Lie 代数中一个主 $\mathrm{SL}_2$ 子群的极大环面生成元。更进一步，上同调的二维类 $x$ 在对偶下对应主 $\mathrm{SL}_2$ 的幂零升算子

$$
f=\begin{pmatrix}
0&1&0&\cdots&0\\
0&0&1&\cdots&0\\
&&&\ddots&\\
0&0&0&\cdots&0
\end{pmatrix}
$$

（$f$ 的次对角线之上紧邻位置全为 $1$）；不变多项式 $P_i$（次数 $d_i$）给出的上同调类 $x_i$ 对应 $f^i$，它们与 $h$ 的对易关系 $[h,f_i]=(2d_i-2)f_i$ 正好描述主 $\mathrm{SL}_2$ 的权〔W09N §1.3–1.4 pp.4–5〕。一般地，在 $R^\vee$ 与 $\mathcal N(\rho)$ 上同调的对应中，上同调按次数的分次对应于主 $\mathrm{SL}_2$ 的极大环面生成元在 $R^\vee$ 上的作用；主 $\mathrm{SL}_2$ 的升算子与不变多项式给出的类相对应。W09N 的摘要因此说：主 $\mathrm{SL}_2$ 会在几何 Langlands 中出人意料地出现，而用 Nahm 方程与 Bogomolny 方程可以从规范理论解释它为什么出现〔W09N 摘要 p.1〕。

接下来是规范理论的解释。考虑四维 $\mathcal N=4$ 超规范理论在 $W\times\mathbb R$ 上，其中 $W=S^2\times I$ 是三维流形；在 $W$ 上插入一个由 ${}^L G$ 的表示 $R^\vee$ 标记的 't Hooft 线算符（沿时间方向延伸），并在 $W$ 的两端取合适的混合 Dirichlet/Neumann 边界条件〔W09N §2.2–2.4 pp.7–10〕。在 $\widehat A$-模型中，包含 't Hooft 奇点的三维 Bogomolny 方程的解模空间正是 $\mathcal N(\rho)$；其自然紧化 $\overline{\mathcal N}(\rho)$ 允许单极子冒泡，而物理态空间是 $H^*(\overline{\mathcal N}(\rho))$〔W09N §2.4–2.5 pp.9–11〕。在 $W=S^2\times I$ 上，带 't Hooft 奇点的 Bogomolny 方程的模空间就是 $\rho$ 型 Hecke 修正的模空间；从 $\mathcal N(\rho)$ 的紧化到单极子冒泡，这是三维规范理论中的标准图像〔W09N §2.5 p.11〕。

在另一侧，即 $\widehat B$-模型中，超对称方程经过一个 $M=W\times\mathbb R$ 上逐点分解可约化为 Nahm 方程；Nahm 方程带有由同态 $\vartheta:\mathfrak{su}(2)\to{}^L\mathfrak g$ 给出的奇异正则解 $\vec X=\vec t/y$，其中 $\vec t=(t_1,t_2,t_3)$ 满足 $\mathfrak{su}(2)$ 对易关系〔W09N §2.6 p.12；W09N §2.7 p.12〕。这里的关键点是：$\vartheta$ 取主嵌入时，这个奇异解就是所谓正则 Nahm 极点；电磁对偶把 $\widehat A$-模型中的 Neumann 边界条件（以及带 't Hooft 奇点的部分）与 $\widehat B$-模型中经正则 Nahm 极点修改的 Dirichlet 边界条件对偶起来〔W09N §2.7 pp.12–13〕。

在 $\widehat B$-模型一侧，取正则 Nahm 极点作为 $y=0$ 的边界条件，并在 $y=L$ 取适当边界条件，Nahm 方程的解是唯一的，就是 $\vec X=\vec t/y$；物理 Hilbert 空间因此就是表示 $R^\vee$（在标记点处带外荷）本身〔W09N §2.7 pp.12–13；W09N §2.8 p.14〕。最后，A-侧上同调的次数分次（鬼数）在底层四维理论中对应一个 $R$-对称性，在 $\widehat B$-模型一侧它对应于主 $\mathrm{SL}_2$ 的极大环面生成元 $t_3$ 在 $R^\vee$ 上的作用；A-侧上同调的类 $x_i$ 则对应 $R^\vee$ 中的元素 $f_i$〔W09N §2.8 p.14〕。于是主 $\mathrm{SL}_2$ 的来源被解释为对偶边界条件中正则 Nahm 极点的嵌入。

为什么选取 $W=S^2\times I$？W09N 解释说，换成 $S^3$ 或别的三维流形会引入不必要的模空间信息；混合 Dirichlet/Neumann 边界条件使 Bogomolny 方程的平凡解孤立且不可约，从而两侧都简化。在 A-模型一侧，物理态空间是带 't Hooft 奇点的 Bogomolny 方程解模空间的上同调；'t Hooft 奇点使全纯型在跨过奇点时发生跳变，这正是 Hecke 修正。在 B-模型一侧，经正则 Nahm 极点修改的 Dirichlet 边界条件使 Nahm 方程的解唯一，物理 Hilbert 空间就是表示 $R^\vee$；两侧由 $S$-对偶/边界条件对偶联系起来〔W09N §2.4–2.7 pp.9–13〕。这个构造的优点是：它不把主 $\mathrm{SL}_2$ 当成一个额外假设，而是把它实现为一个边界条件（正则 Nahm 极点）；主 $\mathrm{SL}_2$ 的 Cartan 生成元 $t_3$ 则对应于 A-侧上同调的次数分次。

这一推导的地位要说清。它使用了四维 $\mathcal N=4$ 规范理论的 $S$-对偶/边界条件对偶（这些物理对偶来自 Gaiotto–Witten 等的工作），因此不是纯数学证明；它也没有构造出几何 Langlands 的全部对应，而是解释了其中「主 $\mathrm{SL}_2$ 为什么会出现在表示一侧」这一现象。它的价值在于把几个看似无关的对象（'t Hooft 算符、Hecke 修正、Bogomolny 方程、Nahm 方程、正则 Nahm 极点、主 $\mathrm{SL}_2$）放进同一个规范理论框架，并给 §11 的 Nahm 极点、驯顺/野分歧与曲面算子提供了物理入口。把 W09N 的结论说成「证明了主 $\mathrm{SL}_2$ 在几何 Langlands 中出现」是不准确的；准确说法是：它在物理上解释了主 $\mathrm{SL}_2$ 的来源，而数学中的主 $\mathrm{SL}_2$ 现象有其自身的代数证明与谱解释。

主 $\mathrm{SL}_2$ 为什么重要？在几何 Langlands 中，主 $\mathrm{SL}_2$ 的极小幂零轨道与「oper」结构、以及带正则奇点的平坦联络密切相关；在物理上，W09N 的正则 Nahm 极点以及 §11 将讨论的 Nahm 方程奇异解正是对应这些结构。正则 Nahm 极点并非一个技术细节：它把一个「奇异的边界条件」转化为一个可解的唯一解 $\vec X=\vec t/y$，从而把连续的模空间化为一个表示 $R^\vee$；这一机制在后续的驯顺/野分歧、曲面算子与 Slodowy 切片理论中反复出现。因此，W09N 虽然不提供几何 Langlands 的证明，却提供了一条理解其主 $\mathrm{SL}_2$/oper 结构的物理线索，这也是它放在 §8 而不是 §11 的原因：它是「可计算检验」的一部分，也是通往 §11 的入口。

### 8.4 哪些被证实，哪些仍是物理启发：逻辑地位的核对

本节回答：把 $U(1)$、W15、W09N 与 2024 年数学证明放在一起，究竟哪些结论是定理、哪些是物理推导？结论先行：$U(1)$ 的几何类域论是数学定理；W15 的直接证明与 W09N 的 Nahm–Bogomolny 解释是物理推导；2024 年几何 Langlands 是数学定理；按本文编者的判断，其证明与这些物理工作逻辑独立。三者性质不同，不能互相替代。

先列已经确定的数学事实。第一，$GL_1$（或环面）情形的范畴化几何 Langlands 等价就是几何类域论的 Fourier–Mukai 变换，由 Laumon 与 Rothstein 证明〔F09 §3 p.10〕。$c.c.$ 膜的物理计算在这个情形给出相同的平坦 $\mathbb C^*$ 局部系统对应〔KW06 §11.2 pp.198–200〕，因此 $U(1)$ 例子是对物理框架的一次真实检验，但结论本身已有严格数学证明。第二，特征零、处处非分歧、全局的范畴化几何 Langlands 猜想已由 GLC1–GLC5 证明；定理同时覆盖 de Rham、Betti、étale 三个版本，谱侧必须用 $\operatorname{IndCoh}_{\mathrm{Nilp}}$，不能写成 $\operatorname{QCoh}$〔SCHOLZE1252 §2 p.18；BENZVI26 §2.5 p.22〕。据 SCHOLZE1252 §2 pp.18–19 的证明概览，证明使用的是代数几何与表示论的工具；本文编者据此判断，它不依赖本章的 $c.c.$ 膜构造，也不依赖 W15 或 W09N 的物理推导。第三，定理的范围是有限的：全局分歧未证，正特征只有部分结果〔SCHOLZE1252 §2 pp.18–19〕；数域全局情形不被该策略覆盖〔SCHOLZE1252 §1 Remark 1.9 p.10〕；本章只讨论非分歧情形，正好落在已证范围内，但这不意味着本章的物理推导被证明。

再列物理推导及其检验。W15 的直接证明是在四维 $\mathcal N=4$ 扭化理论的框架内，对非分歧、光滑 Hitchin 纤维、秩一 $F$ 型膜、minuscule 权表示证明了 't Hooft 本征性，并算出了本征值；它不假设 $S$-对偶，但假设了 't Hooft 算符与 $\varphi$-不变 Hecke 修正的对应以及 Hitchin 几何〔W15 §1 p.2；W15 §5.4 p.59；W15 §7.2 pp.73–75〕。这是一个具体而可核对的物理推导，但它没有被写成公理化的量子场论定理；它依赖的框架（扭化 $\mathcal N=4$ 理论的拓扑性质、$\sigma$-模型的适用性等）本身仍是物理假设。因此准确说法是：「W15 在最简情形下直接验证了物理预言」，而不是「W15 证明了磁本征膜定理」。同样，W09N 对主 $\mathrm{SL}_2$ 的解释是物理推导，使用了 $S$-对偶与边界条件对偶；它解释了数学现象的来源，但不是该现象的数学证明〔W09N §1 p.1；W09N §2.7 pp.12–13〕。

还要说明「W15 不假设 $S$-对偶」的确切含义：W15 仍然使用了 't Hooft 算符与 $\varphi$-不变 Hecke 修正的对应（这是 KW06 第 9–10 节的物理结果）以及 Hitchin 模空间的几何；它只是不再把「$F$ 型膜是磁本征膜」这一结论建立在对偶上，而是直接证明之。因此，W15 的检验独立于 $S$-对偶，但并不独立于整个 KW06 物理框架；它验证的是 $S$-对偶预言中最简单的一类对象，而不是代替对整个框架的证明。类似地，W09N 使用了边界条件的 $S$-对偶，所以它是主 $\mathrm{SL}_2$ 现象的一种物理解释，而不是无对偶假定的证明。

那么 2024 年定理与这些物理工作是什么关系？精确地说：它们在**对象和结构**上高度对应——几何 Langlands 的谱侧是 ${}^L G$-局部系统，物理侧是 ${}^L G$ 的平坦丛（电本征膜所在）；自守侧是 $\operatorname{Bun}_G$ 上的 $D$-模，物理侧是 $A$-膜与 $c.c.$ 膜开弦给出的 $D$-模；Hecke 算子、Hecke 特征层、幂零奇异支撑等结构也在两边对应。不过，关于二者「逻辑独立」的判断需要说明归属：这是本文编者的判断，而不是 SCHOLZE1252 或 BENZVI26 的原文声明。我们的理由是：据 SCHOLZE1252 的证明概览，2024 年证明使用的是代数几何与表示论工具，不是从 $S$-对偶或 $c.c.$ 膜推导出来的；就本章所据的文献概览而言，W15/W09N 也没有被列为该证明的引理。Ben-Zvi 在 2026 年综述中把规范理论/膜物理作为与几何 Langlands 相关的下游联系来讨论，而不是作为定理的证明前提〔BENZVI26 §6.2 p.29〕。因此，「2024 年证明了 KW06 的物理推导」和「物理证明了 2024 年定理」、以及把两者说成互相验证的证明关系，都不成立；准确的说法是对象层面的一致性，以及（本文编者判断的）逻辑独立。

最后，要区分「几何 Langlands 定理」与「物理对偶」本身。2024 年的数学定理证明的是两个由数学定义的范畴之间的等价；它既不证明四维 $\mathcal N=4$ 理论的 $S$-对偶，也不证明 Hitchin 模空间的同调镜像对称，更不证明 W15 中正则 Nahm 极点所依赖的边界条件对偶。这些物理对偶在各自领域中仍是物理假设/强检验，而不是 2024 年定理的副产品。反过来，物理上的各种检验也不能代替数学证明。按本文编者的判断，二者是两条独立的证据链；它们在对象/结构层面相互吻合，这是本章反复强调的诚实边界。

为什么 $U(1)$ 的数学定理不能直接推广到非阿贝尔群？$U(1)$ 情形之所以干净，是因为 $\operatorname{Jac}(C)$ 是自对偶阿贝尔簇，Hecke 特征层可以用 Fourier–Mukai 变换显式构造；非阿贝尔情形下，Hitchin 纤维不再自对偶，谱侧局部系统的模空间 $\operatorname{LocSys}_{{}^L G}$ 有奇点，Hecke 特征层也不是简单的线丛。因此，非阿贝尔情形需要一套全新的数学工具（2024 年证明中的 Kac–Moody 局部化、Whittaker、归纳凝聚层等），也需要像 W15/W09N 这样的物理工作来提供直观与可计算的检验。$U(1)$ 定理证明的是框架的可解原型，不能当作非阿贝尔情形的证明；按本文编者的判断，非阿贝尔情形下 2024 年定理的证明与 W15/W09N 的物理推导逻辑独立，这也是本章把三者分开陈述的原因。

既然按本文编者的判断 2024 年证明与物理推导逻辑独立，为什么还要研究 W15/W09N？原因有二。第一，物理框架回答的是「为什么」的问题：它说明 Hecke 算子、时间反演、Nahm 极点、幂零锥等结构为什么会出现，以及它们与四维规范理论的哪些部分对应；数学定理回答的是「是什么」的精确陈述与证明，二者互补。第二，物理框架能提出数学证明没有直接给出的问题与推广，例如量子 Langlands、分歧/野分歧、曲面算子、六维起源以及解析形式；这些问题中很多尚未成为定理，但物理给出了可计算的预测和检验方案。2024 年定理不是物理研究的终点；它反而为许多物理预测提供了已知的数学背景，但并未将其全部证明。与此同时，物理推导的局限也要承认：它依赖 $S$-对偶、拓扑扭化、边界条件对偶等未被数学证明的物理假设，不能作为数学定理使用；这也是本章为什么反复标注物理推导与数学定理的原因。

最后，2021 年的解析形式（GW21）处在什么位置？它把 Hitchin Hamiltonians 与 Hecke 算符看作某个 Hilbert 空间上的具体算符，并研究相关的量子化与 WKB 条件；它是 $c.c.$ 膜/Hitchin 系统物理图像的解析延续，也是 §9–§10 的主题。它既不是 2024 年数学证明的替代，也不是几何 Langlands 的证明；本章只把它当作接口，引用其开头的框架说明〔GW21 §1 p.4；GW21 §2.1 p.6〕。§9 将讨论量子 Langlands、六维 $(2,0)$ 起源与边界条件；§10 将讨论 2021 analytic form、2024 证明与物理的地位、开放问题；§11 将回到分歧、Nahm 极点、曲面算子与纽结；因此本节不再展开这些内容。

### 8.5 与下一章的接口

本章的 $c.c.$ 膜与开弦代数给出的是「平坦 Hitchin 侧 $\to$ $\operatorname{Bun}_G$ 上 $D$-模」的物理字典；下一章 §9 会换一个角度，从量子化、六维 $(2,0)$ 理论与半 BPS 边界条件出发，讨论量子 Langlands 与 $S$-对偶的边界条件路线。W15 中使用的行列式线丛配对与 $U(1)$ 向量多重态问题会在 §11 的分歧与 Nahm 极点讨论中以更一般的形式再现；W09N 的正则 Nahm 极点正是 §11 中驯顺/野分歧与 Slodowy 切片的起点；而 GW21 的解析形式则把本章 §7.3 的开弦代数与 Hitchin Hamiltonians 的量子化提升为 Hilbert 空间上的谱问题。读者应带着本章的两条界线进入下一章：第一，物理上有启发的对应不等于数学证明；第二，2024 年的数学定理证明的是非分歧、特征零的范畴化几何 Langlands，它既没有证明 $S$-对偶，也没有证明 $c.c.$ 膜开弦的严格性，但它在对象层面为本章的物理图像提供了另一种数学对应。

## 本章小结与易错点

本章的物理主线可以压缩成一句话：$S$-对偶把 ${}^L G$ 侧的电本征膜送到 $G$ 侧的 $F$ 型磁本征膜，但要得到几何 Langlands 的右边，还需要用 $\mathcal M_H(G,C)$ 上的 $c.c.$ 膜把这个 $A$-膜翻译成 $\operatorname{Bun}_G$ 上的（扭化）$D$-模；这个翻译由开弦代数 $\mathcal D_{K_{\mathcal M}^{1/2}\otimes\mathfrak L^\Psi}$ 提供，并在 $\Psi=h$ 时化为普通 $D$-模。下面九条是本章最需要记住、也最容易写错的地方。

1. **c.c. 膜不是 Lagrange 膜。** 它的支撑是整个 $\mathcal M_H(G,C)$，秩一，Chan–Paton 线丛带非零曲率 $F=(\operatorname{Im}\tau)\omega_J$，满足 $(\omega^{-1}F)^2=-1$，是 $(A,B,A)$ 型膜；它由余各向同性条件而非 Lagrangian 条件定义，在 $I$ 与 $K$ 中是 $A$-膜、在 $J$ 中是 $B$-膜〔KW06 §11.1 pp.185–186；KW06 §12 p.207〕。把 c.c. 膜写成点膜、零维膜或 Lagrange 膜，都会使后面「开弦给出微分算子」的逻辑断裂。若 $G$ 单连通它唯一，否则差一个平坦线丛〔KW06 §11.1 p.186〕。

2. **$\operatorname{Hom}(\mathcal B_{\mathrm{c.c.}},\mathcal B)$ 不是无条件的一个 $D$-模。** 首先 $\mathcal B$ 必须是复结构 $K$ 中的 $A$-型膜；其次开弦必须理解为部分层化（在 $T^*\mathcal V$ 型开集上、沿纤维多项式增长）之后的代数层上的模；再次若要得到 $\operatorname{Bun}_G$ 上的全局 $D$-模，膜必须能在底层四维规范理论中定义，而不只是在 $\mathcal M_H$ 的二维 $\sigma$-模型中定义〔KW06 §11.1 pp.186–196〕。Frenkel 明确说这一论证在数学上尚未严格化，Nadler–Zaslow 的严格路线属于另一个（Betti/微局部）框架〔F09 §5.3 p.19〕。把开弦空间直接写成 $D$-模而不提这些条件，是本章最大的偷换。

3. **不要把 $T^*\operatorname{Bun}_G$ 或 $T^*\mathcal M^{st}$ 等同于 $\mathcal M_H(G,C)$。** $\mathcal M_H$ 含有 $T^*\mathcal M^{st}$ 作为 Zariski 开集（去掉不稳定 Higgs 丛的高余维子集后才与它同构），但它还有奇点、非紧方向以及底层丛不稳定的 Higgs 丛〔W08 §3 p.5；W15 §2.3 p.7〕。$\mathcal M(G,C)$ 是半稳定丛的模空间，$\operatorname{Bun}_G$ 是所有丛的模叠；Hecke 算子必须作用到不稳定丛，所以 $D$-模严格定义在叠上〔W08 §6.1 p.12〕。用 $T^*\operatorname{Bun}_G$ 代替 $\mathcal M_H$、或只在 $\mathcal M(G,C)$ 上工作，都会漏掉关键的几何。

4. **$\Psi$、$\tau$、$t$ 是三个不同的量，$\Psi=h$ 才是普通 $D$-模。** $\tau=\frac{\theta}{2\pi}+\frac{4\pi i}{e^2}$ 是复耦合；$t$ 是 GL 扭化参数；典范参数 $\Psi$ 在 $t=1$ 时等于 $\operatorname{Re}\tau=\theta/2\pi$，并作为 $c.c.$ 膜开弦代数的扭化量出现。$\Psi=0$ 给出的是 $\mathcal D_{K_{\mathcal M}^{1/2}}$，不是普通 $D$-模；$\Psi=h$（$h$ 为对偶 Coxeter 数）时 $K_{\mathcal M}^{1/2}\otimes\mathfrak L^h\simeq\mathcal O$，才得到作用在函数上的普通微分算子层；把 $S$-对偶与平移 $T^h$ 组合起来才得到通常的几何 Langlands 表述〔KW06 §11.3 pp.201–206〕。另外，$\Psi$ 为一般实数值时 Hitchin 纤维本身不再是有效 $A$-膜，不能把 $\Psi=0$ 的 $F$ 型膜直接搬到 $\Psi\neq0$〔KW06 §11.3 p.202〕。

5. **KW06 的膜型别存在源内冲突，必须注明采用哪一处。** 本文采用 $c.c.$ 膜为 $(A,B,A)$、$F$ 型膜/磁本征膜为 $(B,A,A)$ 的约定，依据是 KW06 §9 p.125 与 §12 p.207 关于零维膜之镜子的部分，以及 W15 §5.1 p.55（W15 自身的侧别冲突见 §8.2）；但 KW06 有多处不一致：§11 p.184 先称 $F$ 型膜为磁本征膜、又把磁本征膜写成 $(A,B,A)$，使 p.184 自身与 §9 p.125 冲突；§11.2 p.198 把 $F$ 型膜写成 $(A,B,A)$；§5.6 p.77 说 $S$ 把 $(A,B,A)$ 送到「同型」，与按审校读法解读 Table 2 得到的 $(A,B,A)\mapsto(A,A,B)$ 冲突；§12 p.207 先说零维膜之镜（Hitchin 纤维）是 $(B,A,A)$，随后又说 c.c. 膜且「and so is its mirror」都是 $(A,B,A)$，与 Table 2 的读法冲突。这些不一致贯穿 arXiv v1–v3。引用时必须写明采用哪一处，不可把 §11 的 $(A,B,A)$ 推广到所有磁本征膜，也不可用 p.184 单独支持 $(B,A,A)$〔KW06 §5.6 p.77；KW06 §9 p.125；KW06 §11 p.184；KW06 §11.2 p.198；KW06 §12 p.207〕。

6. **不要把几何 Langlands 降格成「给每个局部系统造一个 Hecke 特征层」。** Hecke 特征层只是谱侧摩天层 $\mathcal O_E$ 在范畴等价下的像，是最简单的一类对象；完整的范畴化陈述还包含所有带幂零奇异支撑的对象、Hecke 函子的相容性、以及由 Hecke 算子生成的谱分解〔F09 §3 pp.10–11；F09 §5.3 p.20〕。也不要把 Hecke 特征层的「本征值」说成数：它是向量空间（在 $U(1)$ 是一条线，在 $U(N)$ 是谱纤维的直和）〔W15 §4.1 p.37；W15 §7.2.1 p.74〕。规范地截取一个数需要额外的平凡化。

7. **de Rham、Betti、étale 三种版本不能混写，$\operatorname{IndCoh}_{\mathrm{Nilp}}$ 不能换成 $\operatorname{QCoh}$。** 本章写出的 $\operatorname{DMod}(\operatorname{Bun}_G)\simeq\operatorname{IndCoh}_{\mathrm{Nilp}}(\operatorname{LocSys}_{{}^L G})$ 是 de Rham 版本；Betti 版本的左边是带幂零奇异支撑的可构造层，étale 版本是二者的共同核心；2024 年定理在特征零同时覆盖三者，但它们是不同的范畴〔SCHOLZE1252 §2 pp.12, 17–18〕。$\operatorname{IndCoh}_{\mathrm{Nilp}}$ 的下标表示奇异支撑落在幂零锥内，不能把定理写成 $\operatorname{DMod}(\operatorname{Bun}_G)\simeq\operatorname{QCoh}(\operatorname{LocSys})$；Ben-Zvi 明确指出后者作为陈述并不正确〔BENZVI26 §2.5 p.22；BENZVI26 §5.1 pp.21–22〕。

8. **2024 年数学证明不是 c.c. 膜论证的严格化，也不是 W15/W09N 的「验证」。** 据 SCHOLZE1252 的证明概览，2024 年五部曲走的是代数几何路线（Kac–Moody 局部化、Whittaker、Eisenstein、归纳凝聚层）；本文编者判断它与 $S$-对偶、镜像对称、$c.c.$ 膜开弦在逻辑上独立。它在特征零、处处非分歧范围内证明了范畴化几何 Langlands，但没有证明全局分歧或正特征全范围〔SCHOLZE1252 §2 pp.18–19〕；数域情形不由此策略覆盖〔SCHOLZE1252 §1 Remark 1.9 p.10〕。物理工作（W15 的直接证明、W09N 的主 $\mathrm{SL}_2$ 解释）是独立的物理推导，它们在对象/结构层面与定理对应，但不能用来「证明」定理，定理也不能倒过来当作这些物理推导的证明。最后，$U(1)$ 情形中 $d=\sum d_i\neq0$ 时 't Hooft 算符把膜移出零次 $\mathcal M_H$，需要保留 $U(1)$ 向量多重态和扭曲线丛；把此时的「本征值」当成普通数、或忽略 $W15$ 对 $U(N)$ 与 $SU(N)/\mathbb Z_N$ 的区分，都是常见错误〔W15 §7.1.2 pp.71–72；W15 §7.2.2 pp.74–75〕。

9. **手绘讲义的图是示意，不能当定理或精确约定。** 图 7-2、图 7-3 省略了 $(\operatorname{Im}\tau)$ 因子、奇点、非紧方向与 $\Psi$ 依赖，并把 $T^*\operatorname{Bun}_G^{\mathrm{stable}}$ 当作整个靶空间；图 7-3 中 $\operatorname{Hom}(\mathcal B,\mathcal B_{\mathrm{c.c.}})$ 的次序与 KW06 的 $(\mathcal B_{\mathrm{c.c.}},\mathcal B)$ 相反；图 7-4 把 $\mathcal M_H^{\mathrm{Flat}}$ 与 $\mathcal M_H^{\mathrm{Higgs}}$ 画成两个斑块，其实是同一超凯勒模空间的不同复结构读法。图的用途是组织逻辑链，不是给出精确公式或定理陈述；正文已逐图说明这些简化之处，图注只标明「原讲义第 N 页」，不表示原文公式或约定〔KW06 §11.1 p.186；W15 §5.2 p.56〕。

## 本章关键断言核对表

| 断言 | 来源简称/节/页 | 类型 |
|---|---|---|
| $c.c.$ 膜是 $\mathcal M_H$ 上支撑整个空间、秩一的 $A$-膜，$(\omega^{-1}F)^2=-1$，$F=(\operatorname{Im}\tau)\omega_J$，为 $(A,B,A)$ 型而非 Lagrange 膜 | KW06 §11.1 pp.185–186；KW06 §12 p.207 | 物理推导 |
| $G$ 单连通时 $c.c.$ 膜唯一，否则唯一到张量平坦线丛 | KW06 §11.1 p.186 | 数学定理（拓扑） |
| $c.c.$ 膜自开弦代数在 $\Psi=0$ 为 $\mathcal D_{K_{\mathcal M}^{1/2}}$；一般 $\Psi$ 为 $\mathcal D_{K_{\mathcal M}^{1/2}\otimes\mathfrak L^\Psi}$；$\Psi=h$ 时为普通 $D$-模 | KW06 §11.1 pp.193–194；KW06 §11.3 pp.201–206 | 物理推导 |
| 任意复结构 $K$ 中的 $A$-膜 $\mathcal B$ 给出 $\mathcal D_{K_{\mathcal M}^{1/2}}$ 的模层；全局 $D$-模需膜来自四维规范理论（$\operatorname{Bun}_G$ 叠） | KW06 §11.1 p.186；KW06 §11.2 p.196；KW06 §12 p.207 | 物理推导 |
| Frenkel 明确说 $A\mapsto\operatorname{Hom}(\mathcal A_{\mathrm{c.c.}},\mathcal A)$ 尚未在数学上严格化；Nadler–Zaslow 有另一条严格路线 | F09 §5.3 p.19 | 物理推导（历史地位） |
| $F$ 型膜/磁本征膜按本文约定为 $(B,A,A)$；KW06 在 pp.184, 198 写作 $(A,B,A)$，p.77 与 Table 2 不一致，p.207 的「and so is its mirror」亦与 Table 2 冲突 | KW06 §5.6 p.77；KW06 §9 p.125；KW06 §12 p.207；冲突处 KW06 pp.184, 198；W15 §5.1 p.55 | 源间冲突 |
| $\operatorname{Bun}_G$ 是全体 $G$-丛的叠；$\mathcal M_H$ 含 $T^*\mathcal M^{st}$ 为开集且有奇点/非紧；二维 $\sigma$-模型在奇点处不完整 | W08 §3 p.5；W08 §6 p.11；W08 §6.1 p.12；W15 §2 p.4 | 数学定理/物理推导 |
| 范畴化几何 Langlands：$\operatorname{DMod}(\operatorname{Bun}_G)\simeq\operatorname{IndCoh}_{\mathrm{Nilp}}(\operatorname{LocSys}_{{}^L G})$（de Rham）；特征零非分歧已证 | SCHOLZE1252 §2 p.18；BENZVI26 §2.5 p.22 | 数学定理 |
| 幂零奇异支撑条件不可省；须用 $\operatorname{IndCoh}$ 而非 $\operatorname{QCoh}$；Betti/étale 为不同版本 | BENZVI26 §4.2 p.20；BENZVI26 §5.1 pp.21–22；SCHOLZE1252 §2 p.12 | 数学定理 |
| Hecke 特征层是谱侧点层/摩天层的像，满足 $H_V(\mathcal F_E)\simeq V_E\otimes\mathcal F_E$；本征值为向量空间 | F09 §2 p.8；F09 §3 pp.10–11；W15 §4.1 p.37 | 数学定理/物理推导 |
| Frenkel 三角：上方镜像对称（物理）、下方程范畴化 GL（数学）、竖直 $c.c.$ 膜翻译（物理启发）；$Y({}^L G)$ 与 $\operatorname{LocSys}$ 有区别 | F09 §5.2 pp.17–18；F09 §5.3 pp.18–19 | 数学定理/物理推导（逐边区分） |
| $U(1)$：$\operatorname{Jac}(C)$ 复维 $g$、实维 $2g$；$c.c.$ 开弦给平坦 $\mathbb C^*$ 局部系统；$S$-对偶交换 Wilson/'t Hooft 与电/磁荷；$H_1(C)\simeq H^1(C)$ | KW06 §11.2 pp.198–200；W15 §7.1.1 pp.69–71 | 数学定理/物理推导 |
| $U(1)$ 非零总电荷 $d$ 把 Higgs 对移出零次 $\mathcal M_H$，需 $U(1)$ 向量多重态与扭曲线丛；$D$-模/本征值不是普通数 | W15 §7.1.1 pp.69–70；W15 §7.1.2 pp.71–72 | 物理推导 |
| W15 不假设 $S$-对偶，直接证明 $F$ 型膜为磁本征膜（秩一、非分歧、光滑纤维、minuscule 权）；主 $\mathrm{SL}_2$ 极点来自 Nahm 方程 | W15 §1 p.2；W15 §5.4 p.59；W15 §7.2.1 p.74；W09N §2.7 pp.12–13 | 物理推导 |
| W09N 用 $\mathcal N(\rho)=\mathbb P^{N-1}$、$h$ 与 $f$ 解释主 $\mathrm{SL}_2$；这是规范理论解释，不是 GLC 证明 | W09N §1.3–1.4 pp.4–5；W09N §2.8 p.14 | 物理推导 |
| 2024 年 GLC 证明（GLC1–GLC5）与 $c.c.$ 膜、W15、W09N 的逻辑独立为本文编者判断；定理范围：特征零、处处非分歧、全局，de Rham/Betti/étale | SCHOLZE1252 §2 pp.18–19（定理与工具）；BENZVI26 §6.2 p.29（下游关系）；独立性为编者判断 | 数学定理 |

