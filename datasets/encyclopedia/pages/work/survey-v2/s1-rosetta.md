## §1 罗塞塔石碑：三个世界与同一张密码表

**本节回答**：几何 Langlands 究竟在 Langlands 纲领的哪一栏上工作？把「数域」换成「代数闭域上的曲线」时，一共换掉了哪些东西、哪些东西被保留了下来？为什么这不是「数论 Langlands 的复化」，而是一次把域、表示与函数同时重写的整体翻译？读完本节，你应当能用自己的话复述三栏对照表，说明几何化必须同时做三件对象替换外加测度替换，并且在 GL₁ 这个唯一能完整算出的情形里把对应写成可验证的公式。

### 1.1 一块石碑，三种语言

结论先行：几何 Langlands 是 Weil「罗塞塔石碑」第三栏的现代形态。它并不试图把数论结果「搬到 C 上」，而是把 Langlands 对应里的三个位置——底域、Galois 侧对象、自守侧对象——同时替换为代数几何对象，使得「谱分解」变成「范畴分解」。

这块石碑的比喻出自 Weil：Langlands 纲领在不同场景下的 incarnation，其翻译「通常按照 Weil 的罗塞塔石碑进行，它有三栏：一、数域的原始设定；二、有限域 $\mathbb{F}_q$ 上函数域这一相近但更易处理的设定，等价地，$\mathbb{F}_q$ 上的光滑射影曲线 $X$；三、代数闭域上光滑射影曲线的几何设定，例如在 $\mathbb{C}$ 上，它们等价于 Riemann 面」〔SCH26 §1 p.1〕。下表把这三栏并排摆开，每一行是同一个「语法位置」在三种语言里的对应物。

| 位置 | 第一栏：数域 | 第二栏：$\mathbb{F}_q$ 上曲线 | 第三栏：代数闭域上曲线 |
|---|---|---|---|
| 底座 | 整体域 $F$（如 $\mathbb{Q}$） | 函数域 $\mathbb{F}_q(X)$ | 曲线 $X/k$，$k$ 代数闭（$k=\mathbb{C}$ 或 $\overline{\mathbb{F}}_q$） |
| Galois 侧 | $\mathrm{Gal}(\overline{F}/F)$ 的 $\ell$-进表示 | $\mathrm{Gal}(\overline{\mathbb{F}}_q(X))$ 的表示，等价于 $\overline{\mathbb{Q}}_\ell$-局部系统 | 局部系统 $\pi_1(X)\to \hat G$，或带平坦联络的 $\hat G$-丛 |
| 自守侧 | $G(\mathbb{A}_F)$ 的自守表示 | 函数空间 $A(\mathrm{Bun}_G(\mathbb{F}_q))$ 上的 Hecke 作用 | 层范畴 $D(\mathrm{Bun}_G)$ |
| 算子 | 局部 Hecke 算子 $T_p$ | Hecke 代数 $T_x=\mathbb{C}[G(\mathcal{O}_x)\backslash G(F_x)/G(\mathcal{O}_x)]\cong \mathcal{O}(\hat G/\mathrm{ad}\,\hat G)$ | Hecke 函子 $\mathrm{Hck}_x$ |
| 分析/周期 | L-函数的 Euler 积 | 同左（此时已是定理的对象） | L-函数缺席，代之以周期与整体截面 |
| 状态 | 猜想（$\mathrm{GL}_1$ 即类域论） | $\mathrm{GL}_n$ 已是定理 | 未分歧、特征 0 情形已是定理 |

这张表之所以有力量，是因为三栏共享的语法不只是「Hecke 特征值 ↔ Galois 参数」这一句口号，而是一整套局部-整体原则：自守侧有局部 Hecke 算子，Galois 侧有局部 Frobenius 共轭类，两边都装配成整体对象之后再比较。Weil 猜想本身就是石碑的一次成功应用〔F09 p.4〕：它把「ζ 函数 ↔ Frobenius 特征值」这条语法在函数域上兑现，Deligne 的证明顺带给了几何 Langlands 第一套工具。理解这一点，就不会把三栏对照当成修辞练习——它是逐栏可检验的数学命题，只是每栏的检验难度差别巨大。

三栏不是同一个定理的三种写法，每换一栏都要付出代价。第一栏到第二栏丢掉了 archimedean 位与 Hodge 结构；第二栏到第三栏丢掉了 Frobenius 与有限性——第三栏没有「取 Frobenius 迹把层变成函数」这一步，换来的是代数几何与六函子形式化。Weil 本人提醒过这种翻译的脆弱：各栏之间「意义差别极大，没有任何东西让我事先准备好……我只找到了字典的碎片」〔F09 p.4〕。因此「同一张密码表」指的是对应关系的语法相同——都是「Hecke 特征值 ↔ Galois 参数」——而不是数值相同。

顺带一提，Langlands 本人的原表述其实只涉及左边两栏：数域与函数域，函数域版本的 $\mathrm{GL}_n$ 对应是 $n$ 维 Galois 表示〔F09 p.2〕。第三栏是后来者——Beilinson、Drinfeld、Laumon、Gaitsgory 等人——加上去的；加它的动机不是「更一般」，而是「代数几何更丰富、Hecke 算子有更好的几何模型」。这个动机决定了本综述的重点：我们关心第三栏内部的结构，以及它如何反过来解释第二栏。

第二栏值得当作证据，因为它已经兑现。Drinfeld 从 1970 年代起研究 $\mathbb{F}_q$ 上曲线的 Langlands 纲领，并把它推进到 $\overline{\mathbb{F}}_q$〔SCH26 §1 p.2〕；对 $\mathrm{GL}_2$ 由 Drinfeld 完成，对一般 $\mathrm{GL}_n$ 由 V. Lafforgue 于 2002 年完成（编者按：Lafforgue 2002 的 $\mathrm{GL}_n$ 函数域定理是本领域共识，SCH26 该页只述及 Drinfeld 的开端，未列此条目）。2024 年证明的第三栏定理又能反向翻译回第二栏，回答函数域 Langlands 纲领里一些最基本的问题〔SCH26 §1 p.2；SCH26 定理 1.7 p.8〕；Lafforgue 2018 的函数域工作则把几何与算术两条线重新接上〔SCH26 注 2.9 p.17〕。

```mermaid
flowchart LR
    C1["第一栏\n数域 F"] --> C2["第二栏\nF_q 上曲线 X"]
    C2 --> C3["第三栏\n代数闭域上曲线 X"]
    C1 --- G1["Galois 表示"]
    C2 --- G2["Q_ℓ-局部系统"]
    C3 --- G3["π₁(X) → Ĝ 局部系统"]
    C1 --- A1["自守表示"]
    C2 --- A2["A(Bun_G(F_q))"]
    C3 --- A3["层范畴 D(Bun_G)"]
```

这三栏之间只有类比，没有函子：不存在一个从第一栏自动通往第三栏的构造。真正被证明的对应都是具体的、逐栏的定理，这正是下一小节要回顾的「最小 Langlands」。

{{card:bzg/concept/glc-overview}}

{{card:bzg/concept/function-field-langlands}}

### 1.2 Langlands 纲领最小回顾：为几何读者写

结论先行：在数域上，Langlands 纲领要回答的问题是「带 Hecke 作用的向量空间 $A(M/\Gamma)$ 长什么样」；答案的候选形式是一个谱定理——把自守函数写成「谱参数空间上的整体截面」。要让这句话有意义，需要先有对偶群 $\hat G$，而 $\hat G$ 完全由 $G$ 的根数据取对偶得到。

设 $G$ 是 $\mathbb{Q}$ 上的约化群，$\mathbb{A}_F$ 是整体域 $F$ 的 adele 环。一个自守表示可以操作地定义为 $G(\mathbb{A}_F)$ 在 $L^2(G(F)\backslash G(\mathbb{A}_F))$ 中出现的不可约子商；每个这样的表示是局部 Hecke 代数的一族特征值，即一个特征 $\psi: T\to \mathbb{C}$，其中 $T$ 是由所有局部 Hecke 算子生成的交换代数。Langlands 纲领的中心问题正是描述 $A(M/\Gamma)$ 及其上的 $T$-作用〔SCH26 问题 1.2 p.3〕。他的工具是谱分解：连续谱由 Eisenstein 级数给出，离散谱分解为不可约自守表示，其中有一部分「residue of Eisenstein series」，真正新的部分称为尖点表示〔SCH26 §1 p.3–4〕。

对偶群从哪里来？把 $G$ 的根数据 $(X^*(T),X_*(T),\Phi,\Phi^\vee)$ 的「根与余根、特征与余特征」对调，得到的根数据定义了 $\hat G$。这一步完全是代数操作，但它的结果决定了全部算术：$\mathrm{GL}_n$ 与 $\mathrm{SO}_{2n}$ 自对偶，$\mathrm{SL}_n$ 与 $\mathrm{PGL}_n$ 互换，奇数维正交群与辛群互换〔BZ26 §1.4.1 p.7〕。对偶群第一次出现是在 L-函数里：对每个表示 $r:\hat G\to \mathrm{GL}_N$，自守表示 $\pi$ 的 L-函数 $L(s,\pi,r)$ 与 Galois 表示 $\sigma:\mathrm{Gal}(\overline{F}/F)\to \hat G$ 的 L-函数 $L(s,\sigma\circ r)$ 应当相等。函子性可以一句话概括：自守表示沿 L-同态变换。

L-函数是这套对应的度量衡。一个自守 L-函数在收敛域内是 Euler 积 $\prod_p L_p(s,\pi_p)$，每个局部因子由 $\pi_p$ 的 Satake 参数（即 $\hat G$ 中的一个共轭类）决定，猜想要求它解析延拓并满足函数方程。几何侧没有 Euler 积，所以在几何 Langlands 的文献里 L-函数「显著缺席」，取而代之的是周期与整体截面：Eisenstein 周期、Whittaker 周期、Kac–Moody 周期分别对应三种谱侧测量〔BZ26 §5.2 p.22〕。这是第三栏与第一栏最大的不同——对应不通过 L-函数表述，而通过「层与截面」表述。

谱定理还可以分成三个层次来记。第一层是支持：哪些 $\hat G$-局部系统会出现，这由 Hecke 特征值系统到 $\mathrm{Spec}(T)$ 的映射给出。第二层是重数：每个局部系统出现多少次，这由对偶复形 $\omega$ 在谱叠上的纤维决定。第三层是具体对象：在谱叠的每一点上，对应的自守对象到底是什么。对一般 $G$，数域情形连第一层都只有猜想（$\mathrm{GL}_1$ 即类域论，$\mathrm{GL}_2$ 已有大量已证情形）；几何情形第一、二层由谱作用与范畴等价回答，第三层才是「Hecke 特征层」的内容。分层记住可以避免把「存在对应」误读成「已经算出了对应」。

还有一个方向上的区分值得提前建立。Langlands 猜想通常拆成两个方向：Ramanujan 方向说的是自守侧自身的解析性质（特征值的绝对值界），互反方向说的是自守表示必须来自某个 Galois 参数。几何版本同样有这个二分：自守侧的「解析性质」变成层的几何性质（例如奇异支撑落在整体幂零锥内），互反方向变成「谱作用的存在性与完备性」。把它记成一句话：Ramanujan 方向约束自守侧，互反方向连接两侧；几何 Langlands 主定理主要是在证互反方向的范畴版本〔SCH26 注 1.3 p.5；注 1.4 p.5〕。

谱定理的精确形式体现了「同一张密码表」。Langlands 学派最深的猜想（现在通常称为「猜想 1.5」型陈述）说，存在定义在 $\mathbb{C}$ 上、参数化 $\mathrm{Spec}(\mathbb{Z})$ 上 $\hat G$-局部系统的叠 $\mathrm{LocSys}_{\hat G}$，带一个到 $\mathrm{Spec}(T)$ 的映射，并且有 $T$-等变同构 $A(M/\Gamma)\cong \Gamma(\mathrm{LocSys}_{\hat G},\omega)$〔SCH26 猜想 1.5 p.6〕。这个猜想可以拆成两步：先把 $A(M/\Gamma)$ 提升为 $\mathrm{LocSys}_{\hat G}$ 上的拟凝聚层（「自守到 Galois」方向），再验证这个层就是对偶复形（给出重数）。注意它现在还是一个「猜想的模板」，因为连「$\hat G$-局部系统」在 $\mathrm{Spec}(\mathbb{Z})$ 上该取什么定义都不清楚〔SCH26 注 1.6 p.6–7〕。

几何读者熟悉的入口是有限维谱定理的范畴化版本。给一个有限维向量空间 $V$ 与一个自同态 $H$，就等价于给 $\mathbb{C}_t$（即 $\mathbb{A}^1_t$；BZ26 用 $\mathbb{C}_t$ 记 $t$-轴）上的一个代数族，即一个拟凝聚层；这就是代数谱定理给出的范畴等价 $\{V,H\}\leftrightarrow \mathrm{QCoh}(\mathbb{A}^1_t)$〔BZ26 §1.3 p.4〕。再往前走一步：$\mathbb{Z}$ 的表示范畴等价于 $\mathbb{C}^\times_t$ 上的拟凝聚层，这就是 Betti Mellin 变换；在 de Rham 侧是 $\mathbb{C}^\times_z$ 上的 D-模与 $\mathrm{QCoh}(\mathbb{C}_s/\mathbb{Z})$ 的等价〔BZ26 §1.3.2–1.3.3 p.5–6〕。这些玩具模型说明「谱侧」就是「特征值取值的空间」，而 $\hat G$ 在几何侧的登场方式，正是把这个「特征值空间」从 $\mathbb{C}^\times$ 升级为一个局部系统叠。

![BZ26 Figure 1：Mellin 变换的视觉隐喻](../assets/bz26-fig1-mellin.jpg)

*图 1-1（BZ26 Figure 1）：**绘者官方图说**——左边是 $\mathrm{Loc}(\mathbb{C}^\times)$，局部系统画成 $\mathbb{C}^\times$ 上的覆叠；右边是谱侧 $\mathrm{QCoh}(\mathbb{C}^\times)$。层上的 Mellin 变换是两个范畴之间的等价，绘者把它画成字面意义的「谱分解」：每个局部系统被拆成它的各个「光谱」；对应有限覆叠的局部系统在谱映射下被送到单点；摩天层扮演「白光」，它分解到每一种光谱各一份。读图时把「颜色」换成「局部系统的单值/谱参数」，就是 §2 里 Hecke 特征值的几何版本。这是视觉隐喻，不是证明。图源：Ben-Zvi, arXiv:2605.23167v1, Figure 1；绘者 Elliot Kienzle 的官方图说见 <https://chessapig.github.io/art/langlands#slide=1mellin>；版权归原作者与绘者，按引用与教学用途使用，权利人通知即撤。*

在几何设定里，对偶群通过两条定理出现。第一条是几何 Satake：球 Hecke 范畴 $\mathrm{Sph}_G=\mathrm{Shv}(\mathrm{Gr}_G)^{L^+G}$ 作为对称单子范畴等价于 $\mathrm{Rep}(\hat G)$〔SCH26 定理 2.4 p.14；BZ26 §3.3 p.16〕。第二条是谱作用：$\bigotimes_{x\in X}\mathrm{Sph}_x$ 在层范畴上的作用经过 $\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})$ 分解，于是「Hecke 联合特征值」被替换为「$\hat G$-局部系统」〔SCH26 定理 2.7 p.16；BZ26 §3.5 p.17〕。换句话说，$\hat G$ 不是从数论里搬来的装饰，它就是 Hecke 算子族的谱空间；几何 Langlands 的「现代陈述」就是把「$A(M/\Gamma)$ 的谱分解」升级为「$D(\mathrm{Bun}_G)$ 在 $\mathrm{LocSys}_{\hat G}$ 上的分解」。

{{card:bzg/concept/dual-group}}

{{card:bzg/concept/spectral-theorem}}

### 1.3 几何化：同时换掉三样东西

结论先行：几何化不是把底域 $\mathbb{F}_q$ 换成 $\mathbb{C}$，而是同时替换三件东西：域换成曲线、Galois 表示换成局部系统、自守函数换成层；此外还有一件容易被忽略的第四替换——测度与积分换成六函子与半密度扭转。四件替换必须一起做，只做其中任何一件都得不到几何 Langlands。

第一件，底座。把整体域换成代数闭域 $k$ 上的光滑射影曲线 $X$（亏格 $g$ 固定）。此时没有 Frobenius，也就没有「取迹变函数」的捷径；但曲线上的代数几何极其丰富，特别是有模空间。第二件，Galois 侧。把 $\mathrm{Gal}(\overline{F}/F)$ 的表示换成局部系统，即 $\pi_1(X)\to \hat G$ 的表示，或者等价的、在 de Rham 版本里换成带平坦联络的 $\hat G$-丛；后者让 $\hat G$-局部系统成为 $\mathrm{Bun}_{\hat G}$ 上带额外结构的对象，从而可以用代数几何操作〔SCH26 §4 p.23–25；BZ26 §2.3 p.11〕。第三件，自守侧。把函数空间 $A(\mathrm{Bun}_G(\mathbb{F}_q))$ 换成 $\mathrm{Bun}_G$ 上的层范畴 $D(\mathrm{Bun}_G)$：$\mathrm{Bun}_G$ 是 $X$ 上 $G$-丛的模叠，$D(\mathrm{Bun}_G)$ 可以是 D-模、Betti 层或 étale 层，具体取哪种正是下一节要对照的三版本。

自守侧还有一个选择必须交代：能不能只用半稳定丛的模空间？答案是不能。$\mathrm{Bun}_G$ 不是簇而是叠（每个点带自同构群），不拟紧，按度数有无穷多个分支，并有一条条「尾巴」——逐次线丛扩张构成的非紧方向，行为类似模曲线的尖点；取半稳定部分会得到奇异商，而且这个商不被 Hecke 算子保持，所以主定理必须用完整的 $\mathrm{Bun}_G$〔BZ26 §2.2.2 p.9–10〕。这些尾巴不是技术噪音：它们按 Levi 子群分层，最不紧的部分纤维化到 $\mathrm{Bun}_T$，正是 Eisenstein 级数的几何影子，也是 §3 按 Levi 归纳的出发点。判断一个几何 Langlands 陈述是否可靠，一个快速检查就是看它有没有把这条尾巴处理对。

第三件替换为什么必须升级到「范畴」而不是「向量空间」？因为第二栏的 Hecke 算子在第三栏变成了函子：点 $x$ 处修改丛给出 Hecke 对应，两个投影把层拉回再推前，得到一个从 $D(\mathrm{Bun}_G)$ 到自身的函子。函子之间要比较自然变换、要复合、要有结合约束，所以「对角化 Hecke 算子」这句话只能理解为「把一个范畴分解到谱叠上」，而不能理解为「逐项等于某个数」。这正是几何 Langlands 陈述必然是范畴等价的原因。它的极端重要性有定量证据：取 Frobenius 迹确实能回到函数，$D(\mathrm{Bun}_G)$ 的迹同构于 $A_c(\mathrm{Bun}_G(\mathbb{F}_q))$〔SCH26 定理 2.2 p.12〕，但层范畴比函数空间大得多，这个同构远不是恒真的〔SCH26 注 2.3 p.13〕。

第四件替换是测度。数域上的 $L^2$ 内积需要 Haar 测度与积分；曲线上的层范畴没有测度，取而代之的是六函子形式化：拉回、推前、张量、内 Hom、对偶、紧支撑推前。现代写法把六函子打包成一个从对应范畴出发的松对称单子函子 $D:\mathrm{Corr}(\mathrm{Sch}^{\mathrm{ft}}_k)\to \mathrm{PrL}_e$，取值在 $e$-线性可表 $(\infty,1)$-范畴里〔SCH26 §2 p.11；注 3.2 p.20–21〕。此外由于 $\mathrm{Bun}_G$ 不是 1-仿射的，$D(\mathrm{Bun}_G)$ 上的函子要按平方根 gerbe 做半密度扭转才自然，这一扭转在陈述里通常被省略，但在证明中必须一直带着〔GLC I §1；SCH26 注 3.1 p.20〕。作为对照，「积分变推前、乘法变张量积、算子变函子」这张表在 BZ26 §2.1 p.8 给得非常干脆：向量空间换成范畴、Hilbert 空间换导出范畴、函数换层。

这里有一个容易被忽略的技术点：几何 Langlands 同时使用两个域。底域 $k$ 是曲线所在的域，系数域 $e$ 是层或 D-模的系数域；de Rham 情形两者相同（都是 $\mathbb{C}$），函数域情形则是 $k=\mathbb{F}_q$ 而 $e=\overline{\mathbb{Q}}_\ell$，两个域绝不可混〔SCH26 注 2.1 p.11〕。同一个猜想因此有三种写法：de Rham 用 D-模（$k=\mathbb{C}$），Betti 用 $\mathbb{C}$-系数层（$k=\mathbb{C}$），étale 用 $\overline{\mathbb{Q}}_\ell$-进层（任意代数闭 $k$）。三种写法共享一个「公共核心」——点集与形变理论相同，相干层由有限多个摩天层搭成——但不是逐字相同的猜想〔BZ26 §5.1.1 p.22〕。§2.3 会把这张三版本对照表补全。

Galois 侧的「Fourier 变换」也随之升级。经典情形下 Fourier 变换把平移变成乘法；曲线情形下它变成 Fourier–Mukai 核：在 $\mathrm{Pic}$ 上它是 Abel–Jacobi 诱导的 Fourier–Mukai 变换，在一般 $G$ 上是「六函子意义下的积分核」〔BZ26 §2.4.1 p.13〕。这一点是理解主定理的一把钥匙：几何 Langlands 等价本身就是这种核变换的全局版本。

{{card:bzg/concept/categorical-fourier}}

{{card:glc1/concept/automorphic-category}}

### 1.4 历史小传：从 1967 到 2026

结论先行：几何 Langlands 的想法在 1990 年代就已成形，但要等到 2024 年才在特征 0、未分歧情形被证明，原因不在想法，而在基础设施：导出代数几何、六函子形式化、IndCoh 与奇异支撑、Kac–Moody 局部化，这四样齐了之后定理才可能。

（1）1967：Langlands 提出函子性猜想与「自守表示 ↔ Galois 表示」的对应（编者按：1967 年致 Weil 信这一史料底本未载，年代依通行说法），后来发展成「描述 $A(M/\Gamma)$ 及其 $T$-作用」的中心问题与谱猜想模板〔SCH26 问题 1.2 p.3；猜想 1.5 p.6〕。为什么此时可能：Harish-Chandra 的表示论、Selberg 迹公式与 Hecke 理论已经就位；但完全没有 $X_{\mathbb{F}_q}$ 这一层，几何化无从谈起。

（2）1970 年代–1980 年代：Drinfeld 研究 $\mathbb{F}_q$ 上曲线的 Langlands 纲领，1983 年的一步是直接构造 $\mathrm{Bun}_G$ 上的 $\ell$-进层，再用 Grothendieck 的层–函数字典取 Frobenius 迹得到自守函数〔SCH26 §1 p.9–10〕。这一步的意义是：层的模空间第一次被当作自守侧。为什么此时可能：étale 上同调与 Weil 猜想的证明带来了 $\ell$-进层与六函子的第一套完整工具箱；Laumon 1987 还注意到整体幂零锥与奇异支撑必须进入定义〔SCH26 §2 p.12〕。

（3）1990 年代：Beilinson–Drinfeld 提出几何 Langlands 猜想〔BZ26 §2.5 p.13〕，并引入因子化结构、Kac–Moody 局部化作为「从谱侧造自守侧」的机器〔BZ26 §3.2 p.15；SCH26 §2 p.19〕；2002 年 Laumon 的 Bourbaki 报告（n° 906）系统整理了当时的几何 Langlands〔LAU02〕。为什么此时可能：D-模与六函子的语言已经成熟，仿射 Grassmann 的几何开始被理解；但还缺导出代数几何。

（4）2000 年代：Frenkel–Gaitsgory–Vilonen 与 Gaitsgory 对 $\mathrm{GL}_n$ 构造出 Hecke 特征层，几何 Langlands 第一次有了大量具体对象〔BZ26 p.2（前言）〕；Mirković–Vilonen 证明几何 Satake 定理〔SCH26 定理 2.4 p.14〕；物理侧的 Kapustin–Witten 与 Witten 报告、以及 F09 报告把 S-对偶的解释带了进来。为什么此时可能：仿射 Grassmann 的奇点理论与 perverse 层理论成熟，「特征层」可以真正构造出来了。

（5）2010 年代：Arinkin–Gaitsgory 用 IndCoh 与奇异支撑修正了谱侧（2015），Ben-Zvi–Nadler 在 Betti 设定、AGKRRV 在 étale 设定建立谱作用〔BZ26 §5.1 p.21–22；SCH26 §2 p.17〕；Hausel–Thaddeus 与 Donagi–Pantev（DP12，Donagi–Pantev 2012）发现对偶群的 Hitchin 系统一般纤维构成互为对偶的阿贝尔簇族，Dolbeault 版本由此成形〔BZ26 §4.1 p.18–19；DP12〕。为什么此时可能：导出代数几何（Gaitsgory–Rozenblyum 的 ambidexterity）与微局部层论提供了「允许哪些奇异支撑」的判据。

（6）2024–2026：五篇论文证明特征 0 的未分歧几何 Langlands 猜想，并推出正特征与函数域版本〔SCH26 定理 2.11 p.18；定理 2.12 p.18；定理 1.7 p.8〕。五篇均于 2024 年提交（I、II 在 5 月，III–V 在 9 月；据 SCH26 参考文献表，五篇依次引作 2025b/2024/2024/2024/2026）：I 为 arXiv:2405.03599v3（构造函子），II 为 arXiv:2405.03648（Kac–Moody 局部化与基本局部等价 FLE），III 为 arXiv:2409.07051（与抛物归纳相容），IV 为 arXiv:2409.08670（ambidexterity），V 为 arXiv:2409.09856v3（重数一定理）。为什么此时可能：Whittaker 系数的保守性（Færgeman–Raskin 2025）、Kac–Moody 局部化的完整书写（2024）、$\mathrm{LocSys}_{\hat G}$ 几何的细致分析，加上导出 Satake 与 IndCoh，五件基础设施同时到位。

五篇论文的分工也值得先记住，否则读 §3 会失去坐标。GLC I 构造「自守到谱」方向的 Langlands 函子〔GLC I 定理 1.6.2〕，给出其唯一刻画〔GLC I 定理 1.6.5〕，并证明 $L_G$（de Rham 版）及其受限版本、Betti 版本及其受限版本四者等价〔GLC I 定理 3.5.6〕；GLC II 处理临界水平的 Kac–Moody 局部化与基本局部等价（FLE）；GLC III 证明与 Eisenstein 级数、抛物归纳相容；GLC IV 处理 ambidexterity（左右伴随的一致性）；GLC V 收尾，证明不可约局部系统对应的 Hecke 特征层重数为 1（重数一定理）。本节不需要这些细节，只需要记住：定理不是一次证明的，而是按「函数域 → 特征 0 → 正特征、按 Levi 归纳、最后在尖点处收口」的顺序拼起来的。

编者按：把这段历史读成「想法早就有了，只是没证」是不准确的。1990 年代的猜想陈述里，$\mathrm{IndCoh}_{\mathrm{Nilp}}$、奇异支撑、因子化这些词都还没有确定含义；真正卡住的是技术基础设施，而不是数学直觉。这也是为什么本综述花整整一节（§2.4）解释 IndCoh 与幂零支撑：它是陈述的一部分，不是证明的装饰。

{{card:glc/concept/global-langlands-functor}}

### 1.5 GL₁ 与几何类域论

结论先行：$\mathrm{GL}_1$ 是唯一一个「$\mathrm{QCoh}$ 就够、不需要 IndCoh 与幂零支撑」的玩具模型；它的对应就是几何类域论，而且是一条定理。把这条定理写成公式，可以看清几何 Langlands 三个版本之间的差别从何而来。

底数侧先算清楚。对曲线 $X$，$\mathrm{Bun}_{\mathbb{G}_m}=\mathrm{Pic}(X)$，并且 $\mathrm{Pic}(X)\cong \mathbb{Z}\times \mathrm{Jac}(X)$，其中 $\mathrm{Jac}(X)$ 是复维 $g$ 的阿贝尔簇（作为实拓扑群是 $2g$ 维环面 $(S^1)^{2g}$）〔BZ26 §2.2.1 p.9〕。严格说，作为叠 $\mathrm{Bun}_{\mathbb{G}_m}$ 还带有 $\mathbb{G}_m$ 的自同构；$\mathbb{Z}\times\mathrm{Jac}(X)$ 是其忽略自同构后的粗化/刚性化层面，BZ26 指出在 Jacobian 情形忽略这同一个 $\mathbb{C}^\times$ 是无害的〔BZ26 §2.2.2 p.9–10〕。Abel–Jacobi 映射把 $\mathrm{Jac}(X)$ 与 $\pi_1(X)$ 的交换化连起来；这就是「度」与「单值」之间的桥梁。

几何类域论（Deligne）说：每个秩一局部系统 $\sigma$，在 $\mathrm{Pic}_{X/k}$ 上存在本质上唯一的 Hecke 特征层 $\mathrm{Aut}_\sigma$，且 $\mathrm{Aut}_\sigma$ 本身是局部系统〔CL23 定理 1.1.5 p.7〕。用范畴的话说，$\mathrm{Aut}_\sigma$ 是 $D(\mathrm{Pic})$ 中的对象，满足 Hecke 特征性：对每个点 $x$，把 Hecke 对应的拉回作用在 $\mathrm{Aut}_\sigma$ 上，得到 $\sigma_x\boxtimes \mathrm{Aut}_\sigma$，其中 $\sigma_x$ 是 $\sigma$ 在点 $x$ 处的**纤维（求值）**：谱作用把表示 $V$ 送到 $\mathrm{Loc}_{\hat G}$ 上的局部常值族，其在局部系统 $E$ 处的纤维为 $(V)_E|_x$〔BZ26 §3.2 p.15–16 脚注 7；SCH26 定理 2.7 p.16〕。这个「特征性 + 相容性」正是 Hecke 特征层的定义模板〔CL23 定义 1.1.3 p.6〕，后面 $1.6$ 会把 $\sigma_x$ 换成整个 $\hat G$-局部系统。

两个等价形式值得并排记住。其一，$D(\mathrm{Pic})\cong \mathrm{QCoh}(\mathrm{LocSys}_{\mathbb{G}_m})$，这是 $\mathrm{GL}_1$ 的主定理；其二，在这个等价下，$\mathrm{Aut}_\sigma$ 对应到 $\mathrm{LocSys}_{\mathbb{G}_m}$ 上 $\sigma$ 处的摩天层（skyscraper），也就是说「特征层」在谱侧就是「取一个点」〔BZ26 §2.4 p.12〕。Abel–Jacobi 相容性是这条对应最漂亮的部分：$\mathrm{Loc}(\mathrm{Jac}(X))=\mathrm{Rep}(\mathbb{Z}^{2g})$ 与 $\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 的等价把 $\mathrm{Jac}$ 上秩一局部系统送到 $X$ 上对应局部系统处的摩天层〔BZ26 §2.4 p.12〕。

可算片段：取 $X$ 为椭圆曲线（$g=1$）。Betti 侧，$\mathrm{LocSys}_{\mathbb{G}_m}(X)=\mathrm{Hom}(\pi_1(X),\mathbb{C}^\times)\cong (\mathbb{C}^\times)^2$，因为 $\pi_1(X)\cong \mathbb{Z}^2$；de Rham 侧，$\mathrm{LocSys}^{\mathrm{dR}}_{\mathbb{G}_m}(X)$ 是椭圆曲线上的一个 $\mathbb{C}$-丛，即 Serre 讨论过的非仿射曲面〔BZ26 §2.3 p.11〕。两侧拓扑上都是「2 维」，但一侧仿射、一侧非仿射，代数结构不同。Laumon–Rothstein 证明 $D\mathrm{Mod}(\mathrm{Jac}(X))\cong \mathrm{QCoh}(\mathrm{LocSys}^{\mathrm{dR}}_{\mathbb{G}_m}(X))$，它正是 Mukai 对偶阿贝尔簇上导出 Fourier 变换的增强版〔BZ26 §2.4.1 p.12–13〕。这个例子把「Betti 与 de Rham 的几何 Langlands 不是同一个猜想」摆在了明处，也是 §2.3 三版本对照表的动机。

把 $g=1$ 的例子再往前推一步，可以看见「特征值 = 纤维求值」是怎么落地的。$\pi_1(X)$ 的两个生成元 $a,b$ 满足 $aba^{-1}b^{-1}=1$，所以 Betti 侧的一个 $\sigma$ 由一对数 $(s,t)\in(\mathbb{C}^\times)^2$ 给出。Abel–Jacobi 把 $\pi_1(\mathrm{Jac}(X))$ 送到 $\pi_1(X)$ 的交换化，于是 $\mathrm{Aut}_\sigma$ 是 $\mathrm{Jac}(X)$ 上的秩一局部系统，其单值由 $(s,t)$ 决定；在 Fourier–Mukai 变换下，它对应到 $\mathrm{QCoh}((\mathbb{C}^\times)^2)$ 中 $(s,t)$ 处的摩天层。此时 Hecke 函子在谱侧化为一维乘法：乘以 $\sigma$ 在 $x$ 处的纤维求值。一个范畴等价的整个内容，在这个玩具例子里就是「局部系统 ↔ 摩天层，Hecke 作用 ↔ 乘法」这两行字。

为什么 $\mathrm{GL}_1$ 特殊？因为 $\hat G=\mathbb{G}_m$ 的幂零锥是零截面，$\mathrm{LocSys}_{\mathbb{G}_m}$ 是光滑的，「幂零奇异支撑」条件自动退化为「允许全部拟凝聚层」；更精确的说法是 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\mathbb{G}_m})=\mathrm{Ind}\,\mathrm{Perf}=\mathrm{QCoh}$。对一般 $G$，$\mathrm{LocSys}_{\hat G}$ 非光滑，$\mathrm{IndCoh}_{\mathrm{Nilp}}$ 严格大于 $\mathrm{QCoh}$，这才是 §2.4 要处理的核心技术困难。

{{card:bzg/concept/picard-jacobian}}

{{card:bzg/concept/gl1-derham-glc}}

### 1.6 从 GL₁ 到一般 G：Hecke 对应与 Hecke 特征层

结论先行：从 $\mathrm{GL}_1$ 走到一般 $G$，唯一真正改变的是 Hecke 结构——从一族交换的算子变成带因子化结构的非交换范畴；「Hecke 特征层」的定义几乎逐字照抄，但谱参数从「一个数」升级为「一个 $\hat G$-局部系统」，被分解的对象从「函数空间」升级为「整个层范畴」。

先把 Hecke 对应写下来。固定点 $x\in X$，Hecke 叠 $\mathrm{Hck}_{G,x}$ 参数化三元组 $(E,E',\beta)$，其中 $E,E'$ 是 $X$ 上的 $G$-丛，$\beta$ 是它们在 $X\setminus\{x\}$ 上的同构；两个投影 $p_1,p_2:\mathrm{Hck}_{G,x}\to \mathrm{Bun}_G$ 分别取 $E'$ 与 $E$。对一个表示 $V$ 的 $\hat G$，几何 Satake 给它一个仿射 Grassmann 上的 perverse 层，卷积再推前就得到 Hecke 函子 $\mathrm{Hck}_x^V:D(\mathrm{Bun}_G)\to D(\mathrm{Bun}_G)$〔BZ26 §3.1 p.14–15；SCH26 定理 2.4 p.14〕。

Hecke 特征层的定义可以操作地写成：$D(\mathrm{Bun}_G)$ 中的对象 $F$ 称为以 $\hat G$-局部系统 $\sigma$ 为特征值的 Hecke 特征层，如果对每个 $x\in X$ 与每个 $V\in\mathrm{Rep}(\hat G)$ 都有 $\mathrm{Hck}_x^V(F)\cong F\boxtimes V_{\sigma_x}$，并且这些同构在 $x$ 变动时满足相容性（与 Hecke 函子的复合、与因子化结构相容）〔CL23 定义 1.1.3 p.6〕。相容性不是自动的：只逐点要求同构，得到的是「逐点特征层」，它未必来自一个整体的 $\sigma$；相容性条件正是把逐点数据粘成整体局部系统的胶水，也是几何 Langlands 与「逐点版本」的分界线。

把相容性写具体一点：对有限点集 $\{x_1,\dots,x_n\}$，把 $n$ 个 Hecke 对应做纤维积，得到参数化「在这些点同时修改」的 Hecke 叠；Hecke 函子的复合对应这个叠上的卷积。特征层的相容性要求：$F$ 上那些逐点同构在叠的层面拼成一个整体同构，并且与 $n$ 个点的所有顺序、以及点碰撞时的退化相容。这正是 Beilinson–Drinfeld 因子化结构在层范畴上的影子〔BZ26 §3.2 p.15〕。在证明里这一条压力最大，因为它要求 Hecke 函子的复合在谱侧被「同一组」局部系统的张量积表示，而这一点最终由几何 Satake 与谱作用定理保证〔SCH26 定理 2.7 p.16〕。

两个升级因此同时发生。第一，谱参数从数变成局部系统：在数域上 Hecke 特征值是复数，在几何上特征值是 $\hat G$-局部系统这一整个对象，它的「特征值」只有在每个点 $x$ 处才化成一个数（或一个表示）。第二，被分解的对象从函数空间变成层范畴：函数空间只需说明「哪些特征值出现、重数多少」，层范畴还要求说明「每个特征值处的对象是什么、它们如何随 $\sigma$ 变化」，这正是范畴等价多出来的信息。

自然的猜想是逐点版本：每个几何不可约 $\hat G$-局部系统都应当存在本质上唯一的 Hecke 特征层〔CL23 猜想 1.2.3 p.8〕。这个猜想漂亮、直观，但它不是几何 Langlands 主定理；主定理断言的是整个范畴的等价，而逐点存在性只是它的一小部分。二者的差别是 §2.6 第九条辨析的主题。

交换性从哪里来？这是整套机器最反直觉的一步。仿射 Grassmann 满足 $\mathrm{Gr}_G\simeq \Omega^2 BG$，因此它带 $E_2$（双环）结构：在同一点连续修改两次，可以换成在邻近点 $x,y$ 各修改一次再让 $y$ 绕 $x$ 走一圈，于是 $T_1\circ T_2$ 可以形变到 $T_2\circ T_1$〔BZ26 §3.2 p.15〕。这就是 Beilinson–Drinfeld 因子化结构的几何来源，也是球 Hecke 范畴 $\mathrm{Sph}_G$ 成为对称单子范畴的原因。再叠加几何 Satake $\mathrm{Sph}_G\cong \mathrm{Rep}(\hat G)$〔SCH26 定理 2.4 p.14〕，就得到「$\mathrm{LocSys}_{\hat G}$ 是 Hecke 算子族的谱空间」这个结论〔SCH26 定理 2.7 p.16〕，而对偶群 $\hat G$ 也在这一步被「重新发明」：它是球 Hecke 范畴的 Tannaka 对偶，而不是外部输入〔BZ26 §3.4 p.16〕。

一般 $G$ 的困难不在定义，而在证明：要证明的是范畴等价，需要先造出「自守到谱」的函子、再证明它与 Hecke 作用、Eisenstein 级数、常数项、对偶全部相容，最后在尖点处收口。这是 §3 的内容；本节只需记住接口：Hecke 特征层是「点」，范畴等价是「面」，几何 Langlands 要证的是「面」。

{{card:bzg/concept/hecke-operators}}

{{card:glc/concept/hecke-eigensheaf-general}}

{{card:bzg/concept/geometric-satake}}

### 1.7 小结与易错点

三句话总结本节。第一，罗塞塔石碑是同一张密码表的三种语言，几何 Langlands 是第三栏；三栏之间只有类比，没有函子，能证明的是逐栏的具体定理。第二，几何化同时做四件替换：域→曲线、Galois 表示→局部系统、自守函数→层范畴、测度→六函子与半密度；只做其中一件会得到似是而非的「复化版本」。第三，替换之后 Hecke 算子变成函子，对应必须范畴化，而 $\hat G$ 恰好是 Hecke 范畴的谱，于是现代陈述长成了 $\mathrm{LocSys}_{\hat G}$ 上的层范畴等价。

如果只记三件事：其一，三栏是同一张密码表的三种语言，逐栏证明、不可互推；其二，几何化是四件替换一起做，其中「函数 → 层」是核心；其三，Hecke 特征层是「点」，主定理是「面」，几何 Langlands 的强度在于后者。若要把本节压缩成一张检查表：看到任何一个「几何 Langlands 陈述」，先问它用的是哪个底域、哪种层论、谱侧用 $\mathrm{QCoh}$ 还是 $\mathrm{IndCoh}_{\mathrm{Nilp}}$、归一化把哪个对象送到哪个对象——四个问题答完，陈述就还原了。

```mermaid
flowchart TB
    A["Weil 石碑三栏\n数域 / F_q 曲线 / 代数闭域曲线"] --> B1["替换一：底座\n域 → k 上光滑射影曲线 X"]
    A --> B2["替换二：Galois 侧\nGalois 表示 → π₁(X) → Ĝ 局部系统"]
    A --> B3["替换三：自守侧\n函数 / 表示 → 层范畴 D(Bun_G)"]
    A --> B4["替换四：测度\n积分 → 六函子 + 半密度扭转"]
    B1 --> C["算子升级：Hecke 算子 → Hecke 函子"]
    B2 --> C
    B3 --> C
    B4 --> C
    C --> D["现代陈述（§2）\nD(Bun_G) ≃ IndCoh_Nilp(LocSys_Ĝ)"]
```

下一节把这张路线图上的两个演员正式介绍出来：自守侧的 $\mathrm{Bun}_G$ 与 $D(\mathrm{Bun}_G)$，谱侧的 $\mathrm{LocSys}_{\hat G}$ 与 $\mathrm{IndCoh}_{\mathrm{Nilp}}$，并把它们之间的谱定理写成定理。

> **易错点 / 常见误解**
>
> 1. **石碑是类比，不是定理。** 三栏之间不存在一个把第一栏翻译成第三栏的函子；每一栏的对应都要单独陈述、单独证明，第三栏的定理不能自动给出第二栏的定理。〔SCH26 §1 p.1〕
> 2. **几何 Langlands 不是数论 Langlands 的复化。** 它换掉的不只是底域，还有对象类型（表示→层）、算子类型（算子→函子）与整套分析工具（测度→六函子）；数域情形甚至没有 $X_{\mathbb{F}_q}$ 这一步，第一栏到第三栏的直译在第一步就失效。〔SCH26 注 1.9 p.10〕
> 3. **函数域那一栏早已是定理，不是「未来工作」。** 对 $\mathrm{GL}_n$，第二栏由 Drinfeld 与 Lafforgue 完成；第三栏的 2024 定理还能反过来回答第二栏的问题，这才是它值得投入上千页证明的原因。〔SCH26 定理 1.7 p.8〕
> 4. **$\mathrm{GL}_1$ 不需要 IndCoh 或幂零奇异支撑。** $\mathrm{LocSys}_{\mathbb{G}_m}$ 光滑，$\mathrm{IndCoh}_{\mathrm{Nilp}}=\mathrm{QCoh}$；把 $\mathrm{GL}_1$ 讲成需要幂零支撑会掩盖一般 $G$ 的真正困难，也会让人误以为主定理的技术复杂度是人为的。〔SCH26 注 6.1 p.34–35〕
> 5. **「几何」不只是把 $\mathbb{F}_q$ 换成 $\mathbb{C}$。** 若只换底域而不把函数换成层、不把求和换成推前拉回，得到的只是函数域情形的复化，不是几何 Langlands；判断一个陈述是不是几何 Langlands，要看它是否在层范畴上做范畴等价。〔BZ26 §2.1 p.8〕
> 6. **Hecke 特征层不是 Hecke 特征向量。** 前者是层范畴中的一个对象，后者是一个数（或一个表示的特征）；把两者混为一谈会把范畴等价误读成「逐点对应」，从而低估主定理的强度。〔CL23 定义 1.1.3 p.6〕
> 7. **自守层不是自守表示。** $D(\mathrm{Bun}_G)$ 比 $A(\mathrm{Bun}_G(\mathbb{F}_q))$ 大得多，取 Frobenius 迹只是其中一条退回函数的路；主定理不是「每个自守表示对应一个局部系统」。〔SCH26 注 2.3 p.13〕
> 8. **de Rham、Betti、étale 三个版本不是同一个猜想的三种记法。** 它们在特征 0 时被证明等价，但等价本身需要 Riemann–Hilbert 与「公共核心」的论证；逐字搬用会出错，例如 $g=1$、$G=\mathbb{G}_m$ 时 Betti 侧是 $(\mathbb{C}^\times)^2$ 而 de Rham 侧是椭圆曲线上的 $\mathbb{C}$-丛，两者不同构。引用主定理时必须说清用的是哪个版本。〔BZ26 §2.3 p.11；SCH26 定理 2.11 p.18〕
