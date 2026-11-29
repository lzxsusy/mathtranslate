## §2 现代陈述：谱定理、两个模空间与幂零支撑

**本节回答**：几何 Langlands 主定理的精确陈述是什么？它为什么必须是一个范畴等价，而不能是「每个自守表示对应一个局部系统」这样的函数等式？陈述里出现的两座模空间——自守侧的 $\mathrm{Bun}_G$ 与谱侧的 $\mathrm{LocSys}_{\hat G}$——各有什么几何性质？为什么谱侧用的不是拟凝聚层，而是带幂零奇异支撑的 IndCoh？三个层论版本、五个陈述版本之间如何对照？本节按「陈述的形状 → 自守侧 → 谱侧 → 为什么需要 IndCoh$_{\mathrm{Nilp}}$ → 主定理与归一化 → 十二处辨析 → 最小例子 → 小结」的顺序展开，读完应当能独立写出主定理并指出每一处技术条件的作用。

### 2.1 陈述的形状：谱定理，不是函数等式

结论先行：几何 Langlands 主定理是一个 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性的 $(\infty,1)$-范畴等价 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，并且这个等价把结构层送到 Whittaker 层。它不是「自守表示与局部系统一一对应」的函数等式，而是一条谱定理：把自守侧的整个层范畴线性化到谱叠上。

先看数域版本的形状。Langlands 的谱猜想说 $A(M/\Gamma)\cong \Gamma(\mathrm{LocSys}_{\hat G},\omega)$，左边是带 $T$-作用的向量空间，右边是谱叠上的整体截面〔SCH26 猜想 1.5 p.6〕。这是一个向量空间同构：它回答「哪些特征值出现、重数多少」，但不回答「每个特征值处的对象是什么」。几何版本要做两件事：第一，把「向量空间」换成「层范畴」；第二，把「整体截面」换成「沿谱叠的分解」，即把每个自守层写成谱叠上各点纤维的「直积分」。于是陈述从「同构」变成「范畴等价」，从「函数」变成「算子/函子」。

这一步在记号上还要再跨一档：数域情形的 $A(M/\Gamma)$ 是「带 $T$-作用的向量空间」，几何情形的左边是「带 Hecke 作用的层范畴」。$T$ 是交换代数，它的模有特征值；Hecke 是单子范畴/函子，它的「模」只能被描述成谱叠上的拟凝聚层。BZ26 把这一步概括为「用范畴代替 Hilbert 空间、用同调代数代替线性代数」〔BZ26 §2.1 p.8〕。不理解这句话，就会把主定理误读成「一个很大的向量空间被分解」。

为什么必须范畴化？因为第二栏的 Hecke 算子在第三栏变成函子：点 $x$ 处修改丛给出 Hecke 对应，两个投影的拉回–推前复合得到 $\mathrm{Hck}_x^V:D(\mathrm{Bun}_G)\to D(\mathrm{Bun}_G)$。函子没有「特征值」，只有「在谱侧变成张量积」这种结构；要比较两个函子，需要自然变换；要比较所有 Hecke 函子的复合，需要单子范畴。这就是为什么主定理只能写成范畴等价：它是「所有 Hecke 函子同时被对角化」的精确含义。

把「对角化」写成定理的是谱作用（spectral action）。几何 Satake 定理把每个点的球 Hecke 范畴等同于对偶群的表示范畴 $\mathrm{Rep}(\hat G)\simeq \mathrm{Perv}_{Gr_G}$〔SCH26 定理 2.4 p.14〕；沿曲线把这些表示范畴因子化地组织起来，就得到 $\mathrm{LocSys}_{\hat G}$ 上的拟凝聚层，而它在 $D(\mathrm{Bun}_G)$ 上的作用经过 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 分解〔SCH26 定理 2.7 p.16；BZ26 §3.5 p.17〕。主定理中的「线性」正是与这个作用相容：$L_G$ 不仅给出范畴等价，还要求对每个 $\mathcal{F}\in D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 有 $L_G(\mathcal{F}\star A)\cong \mathcal{F}\otimes L_G(A)$。这条相容性把函子钉死到相差一个可逆的 $D_{\mathrm{qc}}$-线性自同构，因此几何陈述比数域情形的向量空间同构刚性得多〔SCH26 注 9.4 p.42〕。

三件套的对照可以排成一张表，把「谱定理—Fourier 变换—非阿贝尔对偶」放在同一行里读〔BZ26 §1.1–1.2 p.3–4；§2.1 p.8〕：

| | 有限维/算子谱定理 | Fourier 变换 | 几何 Langlands |
|---|---|---|---|
| 被分解的对象 | 向量空间 + 自伴算子 | $L^2(\mathbb{R})$ 上的平移 | $D(\mathrm{Bun}_G)$ 上的 Hecke 作用 |
| 分解方式 | 投影值测度、直积分 | 积分核 | 谱作用（$\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})$ 作用） |
| 谱空间 | $\mathbb{R}$（特征值） | $\mathbb{R}$（频率） | $\mathrm{LocSys}_{\hat G}$（局部系统叠） |
| 谱侧对象 | 可测 Hilbert 场 | 函数 | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ |
| 归一化 | 谱测度 | 白光 $\delta_0$ | Whittaker 层 $\leftrightarrow$ 结构层 |

表里最容易被跳过的是最后一行。谱定理要成为「定理」而不只是「等价」，必须指定哪个对象对应哪个对象；在 Fourier 变换里这个选择是白光（$\delta_0$ 的变换是常函数 $1$），在几何 Langlands 里是 Whittaker 层对应结构层〔SCH26 猜想 2.10 p.17–18；BZ26 §5.4 p.23–24〕。没有归一化，等价可以差一个整体自同构，陈述就不完整。

这里还有一个措辞要点：主定理的正式表述不是「存在范畴等价」，而是「存在 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性的 $(\infty,1)$-范畴等价」〔SCH26 猜想 2.10 p.17–18〕。$D_{\mathrm{qc}}$-线性把两侧的作用范畴固定在等价里：自守侧的 Hecke 作用与谱侧的张量积作用必须一一对应；$(\infty,1)$ 则提醒所有构造只到相干同伦为止。这两个修饰词不是技术装饰，去掉之后陈述会弱到无法用于计算。

最后交代几个函子的名字，避免读文献时混淆：$L_G$ 是 Langlands 函子（自守 → 谱），de Rham 情形其定义域是完整的 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$、靶是 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$〔GLC I §0.1.2–0.1.4〕。粗 Langlands 函子 $L_G^{\mathrm{coarse}}$ **不是**「$L_G$ 的右伴随」：它一方面由 $\Psi_{\mathrm{Nilp},\{0\}}\circ L_G\simeq L_G^{\mathrm{coarse}}$ 给出（$\Psi$ 是忘记幂零支撑的粗化函子），另一方面是谱作用温度化函子 $L^L_{G,\mathrm{temp}}:\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})\to D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)_{\mathrm{temp}}$ 的右伴随〔GLC I §1.4.5〕。$L_G$ 自己的右伴随是另一个函子 $L_G^R$，在 ambidexterity（GLC IV）里出现；$\mathrm{CT}$ 与 $\mathrm{Eis}$ 是常数项与 Eisenstein 函子，它们构成第二组伴随 $\mathrm{Eis}\dashv\mathrm{CT}$。主定理的「与 Eisenstein/常数项相容」指的就是这两组伴随在等价下互相对应；写证明地图时把这几组箭头摆清楚，比记住三十个定理编号有用得多〔SCH26 定义 9.2 p.42；定理 10.1 p.47〕。

最后要区分「点」与「面」。点层是 Hecke 特征层：对某个 $\hat G$-局部系统 $\sigma$，$F$ 满足 $\mathrm{Hck}_x^V(F)\cong F\boxtimes V_{\sigma_x}$，这是 §1.6 定义的对象。一般层不是特征层，它可以写成特征层的「直积分」；主定理的强度正在于它同时覆盖点层与一般层：谱侧的 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 里既有对应点层的摩天层，也有对应一般层的「分布」。BZ26 用一句话概括这种关系：$\mathrm{Bun}_G$ 上的层是「$G$ 的表示的 $\mathbb{C}$-类比」——把曲线换成一个点时，$\mathrm{Bun}_G$ 变成带 $G$ 作用的点，层就退化成 $G$ 的线性表示〔BZ26 §2.5 p.14〕。

{{card:glc/concept/categorical-langlands-conjecture}}

### 2.2 自守侧：Bun_G 与 D(Bun_G)

结论先行：自守侧是 $X$ 上 $G$-丛的模叠 $\mathrm{Bun}_G$ 及其层范畴 $D(\mathrm{Bun}_G)$。$\mathrm{Bun}_G$ 是光滑 Artin 叠但不拟紧、按度数有无穷多分支；$D(\mathrm{Bun}_G)$ 是它上面的 D-模（或 Betti/étale 层）导出范畴，按平方根 gerbe 做半密度扭转；它自对偶、紧生成，取 Frobenius 迹可以退回函数空间。

定义要写全。设 $X$ 是 $k$ 上光滑射影连通曲线，$G$ 是 $k$ 上约化群。$\mathrm{Bun}_G$ 是 $S$-点取值为 $X\times_k S$ 上 $G$-丛的群胚的叠；它是光滑 Artin 叠，局部维数为 $(g-1)\dim G$〔SCH26 §2 p.12〕。把六函子形式化从概形沿下降延拓到 Artin 叠，就得到 $(\infty,1)$-范畴 $D(\mathrm{Bun}_G)$；这里的 $D$ 可以是 de Rham（D-模）、Betti（$\mathbb{C}$-系数层）或 étale（$\overline{\mathbb{Q}}_\ell$-进层），三种取法对应 §2.3 的三个版本。

自守侧最重要的额外结构是 Hecke 对应，它是「在一点上修改丛」的几何化。固定 $x\in X$，Hecke 叠 $\mathrm{Hck}_{G,x}$ 的 $S$-点由三元组 $(E,E',\alpha)$ 组成，其中 $E,E'$ 是 $X\times S$ 上的 $G$-丛、$\alpha$ 是它们在挖去 $\{x\}\times S$ 之后的同构；两个投影 $p,h:\mathrm{Hck}_{G,x}\to \mathrm{Bun}_G$ 分别取 $E$ 与 $E'$，Hecke 函子的作用为 $H_x^V(F):=h_!(p^*F\otimes V)$（球 Hecke 情形用 $Gr_G$ 上的核）。§1.6 的 Hecke 特征层就是满足 $H_x^V(F)\cong V\otimes F$ 的对象。Hecke 叠不是有限型，这正是 Hecke 函子不保持紧对象的几何原因，也解释了为什么紧性论证必须绕道谱投影子与 Ind-完备化〔BZ26 §3.1 p.14–15；CL23 定义 1.1.3 p.6〕。

$\mathrm{Bun}_G$ 的几何性质决定了陈述的技术形态，值得逐条记住。（a）它不拟紧：按 $\deg$ 有无穷多分支，且存在逐次线丛扩张构成的「尾巴」，类似模曲线的尖点〔BZ26 §2.2.2 p.9–10〕。（b）它不是簇而是叠：每个点带自同构群（自同构群是 $G$ 的中心化子），这使层范畴必须用导出/叠的语言。

![BZ26 Figure 2：Bun_G 的尖点与分层](../assets/bz26-fig2-bung-cusps.jpg)

*图 2-1（BZ26 Figure 2）：**绘者官方图说**——$\mathrm{Bun}_G$ 的分层：Codim 0 是主分层，Codim 1 出现 Levi 尾巴，Codim 2 继续退化，每一层的边界由上一层构成。它强调 $\mathrm{Bun}_G$ 的「泪滴」整体形状与非拟紧性：最外层并不封闭，尖点方向可以无限逃逸，这正是 (a) 中「尾巴」的视觉对应。示意画，不是精确的几何定理。图源：Ben-Zvi, arXiv:2605.23167v1, Figure 2；绘者 Elliot Kienzle 的官方图说见 <https://chessapig.github.io/art/langlands#slide=3bun-g>；版权归原作者与绘者，按引用与教学用途使用，权利人通知即撤。*

为什么不能只用普通范畴？因为 Hecke 函子只有在同调意义下才有正确的复合与交换性：$\mathrm{Hck}$ 上的卷积只是「相干同伦意义下的」乘法，取同伦不变量之后才得到严格结合的结构。这正是导出范畴与 $(\infty,1)$-范畴进入陈述的原因；六函子形式化必须整体搬运，不是偏好，而是使「修改丛」的复合能够结合。（c）它有按 Levi 子群的分层，最不紧的部分纤维化到 $\mathrm{Bun}_T$，这些分层正是 Eisenstein 级数的几何来源，也是 §3 按 Levi 归纳的对象。

关于亏格的提醒：定理 2.11 与 2.12 的**陈述本身不限亏格**；证明的关键步骤有额外假设——§4 的局部系统几何排除 $\mathbb{P}^1$ 并要求 $g\ge 1$，§9 的 Whittaker 显式化要求 $g\ge2$，§12 的尖点收口至少要求 $g\ge2$ 且排除 $g=2$、$G=A_1$ 的情形〔据 SCH26 §4 p.23、§9 p.41–42、§12 p.52 转述〕。引用定理时若底曲线亏格不满足，应说明是特例或退化情形。（d）它虽然不紧，但光滑：光滑性保证 $D(\mathrm{Bun}_G)$ 自对偶，且与六函子形式化中 $(^!, ^*)$ 的选取无关〔SCH26 注 3.1 p.20〕——这一点与谱侧形成鲜明对比，谱侧的 $\mathrm{LocSys}_{\hat G}$ 并不光滑。

自对偶性值得单独说：$\mathrm{Bun}_G$ 光滑使 Verdier 对偶把 $!$-函子与 $*$-函子互换，于是 $D(\mathrm{Bun}_G)$ 在其对偶范畴中实现为自身；主定理因此在 de Rham、Betti、étale 三个设定中保持同一形状——自守侧的范畴不依赖于形式化的技术选择〔SCH26 注 3.1 p.20〕。

顺便说明 $\mathrm{Bun}_G$ 为什么光滑：曲线上一阶形变由 $H^1(X,\mathrm{ad}\,P)$ 给出，阻碍类落在 $H^2(X,\mathrm{ad}\,P)$；而 $X$ 的几何维数是 $1$、上同调维数也是 $1$，故 $H^2=0$，每个点都光滑（这是几何 Langlands 只能活在曲线上的技术根源之一：底空间必须一维，$H^{2}$ 才自动为零。）。这也是为什么 §1 的三栏里第二栏是函数域、第三栏是代数闭域上的曲线——两者都保证了光滑性。

$D(\mathrm{Bun}_G)$ 的结构也要交代。它紧生成；紧对象由各分层上的紧对象拼出，但不等于「所有相干层」，讨论紧性必须在 $\mathrm{Ind}$-完备化的框架里做。Hecke 函子由 Hecke 叠上的核给出，而这个核在 $\mathrm{Bun}_G\times \mathrm{Bun}_G$ 上并不紧，所以 Hecke 函子并不保持紧对象；这正是需要 Beilinson 谱投影子 $P:D(\mathrm{Bun}_G)\to D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ 的原因之一：$P$ 保持紧对象，但本身不是伴随函子〔SCH26 注 7.1 p.36–37〕。另外，$D(\mathrm{Bun}_G)$ 的自然对象不是普通 D-模，而是按平方根 gerbe 扭曲的 D-模 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$；这个半密度扭转在陈述中通常省略，但它决定了两侧的中心特征如何匹配〔GLC I 定理 1.6.2；SCH26 注 3.1 p.20〕。

具体地说，取 $\Theta$ 为 $X$ 上的 theta 特征，满足 $\Theta^{\otimes 2}\cong \Omega^1_X$；自守侧真正的范畴是按 $\Theta$ 的平方根 gerbe 扭曲的 D-模 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$，而记号 $D(\mathrm{Bun}_G)$ 是它的简写〔GLC I 定理 1.6.2〕。写陈述与归一化时都必须还原这个扭转，否则中心特征会差一个平方根，Whittaker 归一化也会错位。

两个基本例子。$G=\mathrm{GL}_n$ 时 $\mathrm{Bun}_{G}$ 按度数分解为 $\mathbb{Z}$ 个连通分支，每个分支局部有限型但**不**拟紧（存在由逐次扩张形成的无穷「尾巴」，Harder–Narasimhan 分层让丛逃向无穷）〔BZ26 §2.2.2 p.9–10〕；$G=\mathbb{G}_m$ 时 $\mathrm{Bun}_{\mathbb{G}_m}=\mathrm{Pic}(X)\cong \mathbb{Z}\times \mathrm{Jac}(X)$，是最简单也是唯一可以完整算出的情形（§2.7）。为什么必须用完整的 $\mathrm{Bun}_G$ 而不能只取半稳定部分？因为半稳定商是奇异的，而且不被 Hecke 算子保持；完整的 $\mathrm{Bun}_G$ 虽然不紧，但光滑、有分层，恰好让层论可以工作〔BZ26 §2.2.2 p.9–10〕。

「$D(\mathrm{Bun}_G)$ 是自守函数空间的范畴化」这句话有定理支撑：在 étale 设定下，取 Frobenius 迹的自然映射 $\mathrm{tr}(\mathrm{Fr}|D(\mathrm{Bun}_G))\to A_c(\mathrm{Bun}_G(\mathbb{F}_q))$ 是同构，而且定义 $D(\mathrm{Bun}_G)$ 的关键一步正是「只取幂零奇异支撑的层」〔SCH26 定理 2.2 p.12〕。但不要把这句话读反：层范畴比函数空间大得多，取迹只是其中一条退回函数的路，绝大多数层没有经典函数对应〔SCH26 注 2.3 p.13〕。

{{card:glc1/concept/automorphic-category}}

### 2.3 谱侧：LocSys_Ĝ 的三个版本

结论先行：谱侧是 $\hat G$-局部系统的模叠，它有三种互不相同但（特征 0 时）等价的化身：Betti 的 $\mathrm{Map}(X_{\mathrm{top}},B\hat G)$、de Rham 的平坦 $\hat G$-丛、étale 的 $\overline{\mathbb{Q}}_\ell$-局部系统。三种化身都是导出叠、都不光滑（底叠局部完全交），因此谱侧不能用 $\mathrm{QCoh}$，必须用 $\mathrm{IndCoh}$ 加奇异支撑——这是 §2.4 的全部动机。

Betti 版本最直观。$\mathrm{LocSys}^{\mathrm{Betti}}_{\hat G}(X):=\mathrm{Map}(X_{\mathrm{top}},B\hat G)$，即从 $X$ 的拓扑基本群到 $\hat G$ 的表示，模去共轭；刚性化之后它分类同态 $\pi_1(X)\to \hat G$。亏格 $g$ 时它是「$2g$ 个元素 $A_i,B_i$ 满足 $\prod[A_i,B_i]=1$，再模 $\hat G$-共轭」的叠；$G=\mathrm{GL}_1$ 时它就是 $(\mathbb{C}^\times)^{2g}$；亏格 $1$、$G=\mathrm{GL}_n$ 时它是「交换矩阵组」的模叠〔BZ26 §2.3 p.11〕。注意它是叠而不是概形：共轭作用有稳定化子，必须保留这些自同构。

「刚性化」指的是固定一个基点、取真正的同态，而不是「同态模共轭」；不刚性化时每个表示带有共轭自同构群，这正是叠的稳定化子，也是不能把 $\mathrm{LocSys}$ 当成概形的原因。Betti 版本的好处是只依赖拓扑，因此可以在任意系数环上定义，并直接对接 $\pi_1$ 的表示论。

de Rham 版本是代数几何版本：$\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}(X)$ 分类带平坦联络的 $\hat G$-丛。它有一个很有用的结构：它是 $\mathrm{Bun}_{\hat G}$ 的某个拟紧开子集上的仿射丛（具体说是扭化余切丛），因此在 de Rham 设定里可以做代数几何，而不只是拓扑〔BZ26 §2.3 p.11〕。

更精确地说，它是 $\mathrm{Bun}_{\hat G}$ 的拟紧开子集（半稳定部分）上的仿射丛，纤维是一阶形变空间 $\mathrm{Hom}(\cdot,\hat{\mathfrak g})$；这个描述让 Hitchin 纤维化可以在谱侧退化，也是整体幂零锥在谱侧出现的地方〔BZ26 §4.1 p.18–19〕。Riemann–Hilbert 对应把 de Rham 版本的复点与 Betti 版本的点联系起来，但它只识别复点、不识别代数结构：$g=1$、$G=\mathbb{G}_m$ 时 Betti 侧是 $(\mathbb{C}^\times)^2$，de Rham 侧是椭圆曲线上的 $\mathbb{C}$-丛（Serre 的非仿射曲面），两者不能混为一谈〔BZ26 §2.3 p.11；SCH26 注 6.1 p.34–35〕。

étale 版本并不专属正特征：它在特征 0 也是定理 2.11 的一部分，正特征则由定理 2.12 覆盖〔SCH26 定理 2.11 p.18；定理 2.12 p.18〕。它是 $\overline{\mathbb{Q}}_\ell$-进局部系统的叠，底域 $k$ 可以是任意代数闭域，系数域 $e=\overline{\mathbb{Q}}_\ell$ 与 $k$ 不同〔SCH26 注 2.1 p.11〕。在正特征情形，证明只能得到一个开闭子叠 $\mathrm{LocSys}'_{\hat G}\subset \mathrm{LocSys}_{\hat G}$，其补集的出现不是因为猜想本身有问题，而是因为混合特征下 étale 层的奇异支撑理论尚不完整〔SCH26 定理 2.12 p.18；§2 p.18〕。另有一个技术修正「受限变差」（restricted variation），是 étale 情形为处理奇异支撑而定制的局部系统叠（AGKRRV 2020b）；它与正特征的 $\mathrm{LocSys}'$ 不是一回事，见 {{card:glc/concept/restricted-spectral-stack}}。

三版本的关系可以精确表述：在 $\mathbb{C}$ 上，Betti 与 de Rham 共享「有限秩局部系统」这个核心，Riemann–Hilbert 在核心上给出等价；étale 版本的点与形变理论在形式邻域意义下与它们一致（阿贝尔群情形完全相等），但整体上略大〔BZ26 §5.1.1 p.22〕。三设定在特征 0 的等价由谁给出，两处文献的归属不同：SCH26 §2 p.18 把它归给 GR 2025b（用 Riemann–Hilbert）；BZ26 §5.1.1 p.22 则把 Betti 与 de Rham 的等价归给 AGKRRV 2020（经共同 étale 核）。本页并列不裁断；在 GLC I 内部，这一步写成 $L_G$ 及其受限版本、Betti 及其受限版本四者等价〔GLC I 定理 3.5.6〕。AGKRRV 2020b 的其余贡献是 étale 设定下的谱作用与幂零奇异支撑。

关键的技术转折在这里：三个版本的谱叠都不光滑。

顺便解释「谱侧」这个名字：它来自谱定理。$\mathrm{LocSys}_{\hat G}$ 的参数空间类比「特征值的集合」，而 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 的拟凝聚层类比「谱测度」；「谱」不是某个算子的谱，而是整个参数化的对偶空间。BZ26 把 A 侧称为「问题」、B 侧称为「答案」，正是这个意思：自守侧提出 Hecke 特征值的问题，谱侧给出参数化的答案〔BZ26 §1.4.3 p.7–8〕。Betti 版本里 $\prod[A_i,B_i]=1$ 是二次方程，解空间在单位附近局部是完全交；de Rham 版本同样有奇点；étale 版本有更严重的正特征问题〔SCH26 §4 p.23–25〕。一个非光滑叠上的拟凝聚层范畴 $\mathrm{QCoh}$ 无法容纳「整体截面/分布」这类对象，主定理的右端必须换成 $\mathrm{IndCoh}_{\mathrm{Nilp}}$。

谱叠的奇点具体长什么样？以 Betti 版本为例，$\mathrm{LocSys}^{\mathrm{Betti}}_{\hat G}(X)$ 在平凡局部系统附近的切复形是 $H^0(X,\hat{\mathfrak g})\to H^1(X,\hat{\mathfrak g})$（共轭作用与基本关系 $\prod[A_i,B_i]=1$ 的微分），$g\ge 2$ 时它不是准同构，故叠非光滑、只是局部完全交〔SCH26 §4 p.23–25〕。奇点只出现在「带非平凡自同构的局部系统」附近，一般点仍然光滑；这解释了为什么 $\mathrm{IndCoh}$ 与 $\mathrm{QCoh}$ 只在那些层上有差别。这正是下一小节的内容。

对初学者还有一条实用建议：先用 Betti 版本建立直觉。Betti 侧不需要 D-模、不需要 Kac–Moody 局部化，谱作用由 Nadler–Yun 从拓扑构造；de Rham 版本多出来的全部困难（正则奇点、半密度、Kac–Moody）在 Betti 侧都可以先绕开。等 Betti 版本的陈述熟悉之后，再把每个符号换成 de Rham 的对应物，理解成本会低很多〔SCH26 §2 p.17；BZ26 §5.1 p.21〕。

下表把三版本与五个陈述版本先对齐，细节在 §2.5 展开：

| 版本 | 底域 $k$ | 系数/层论 | 谱侧 | 对应定理 |
|---|---|---|---|---|
| de Rham | 特征 0（$\mathbb{C}$） | D-模 | $\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}$ | 定理 2.11 p.18 |
| Betti | 特征 0（$\mathbb{C}$） | $\mathbb{C}$-系数层 | $\mathrm{LocSys}^{\mathrm{Betti}}_{\hat G}$ | 定理 2.11 p.18 |
| étale | 特征 0（定理 2.11）；正特征另有定理 2.12 | $\overline{\mathbb{Q}}_\ell$-进层 | $\mathrm{LocSys}^{\mathrm{ét}}_{\hat G}$（特征 0 用定理 2.11；受限变差修正见 AGKRRV 2020b） | 定理 2.11 p.18 |
| 正特征 | $\mathrm{char}\,k=p\gg 0$ | étale | $\mathrm{LocSys}'_{\hat G}$ | 定理 2.12 p.18 |
| 函数域 | $k=\mathbb{F}_q$ | 函数空间 | $\mathrm{LocSys}'_{\hat G}$ | 定理 1.7 p.8 |

{{card:glc/concept/betti-spectral-stack}}

{{card:glc/concept/derham-betti-elliptic-mismatch}}

### 2.4 为什么是 IndCoh_Nilp：三个范畴与整体幂零锥

结论先行：谱侧的正确范畴不是 $\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})$，而是带幂零奇异支撑的 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$。原因有三层：$\mathrm{LocSys}_{\hat G}$ 非光滑使 $\mathrm{IndCoh}$ 严格大于 $\mathrm{QCoh}$；自守侧的紧支撑缺失要求谱侧允许「分布」；Eisenstein 相容性要求这个范畴由所有 Levi 的谱 Eis 像生成。三层叠加，$\mathrm{IndCoh}_{\mathrm{Nilp}}$ 是唯一正确答案。

先分清三个范畴。$\mathrm{QCoh}(Y)$ 是拟凝聚层；$\mathrm{IndCoh}(Y)$ 是相干层的 Ind-完备化，在 $Y$ 光滑时与 $\mathrm{QCoh}$ 一致，在 $Y$ 奇异时严格更大（它允许「代数广义函数」）；$\mathrm{IndCoh}_{\mathrm{Nilp}}(Y)\subset \mathrm{IndCoh}(Y)$ 是奇异支撑落在某个锥 $\mathrm{Nilp}\subset T^*Y$ 内的子范畴〔CL23 第 10 章 p.53–55；SCH26 注 2.13 p.19〕。小例子最能说明差别：取 $Y=\mathrm{Spec}\,k[\varepsilon]$，$\varepsilon$ 的度数是 $-1$，则 $k\in \mathrm{Coh}(Y)$ 但 $k\notin \mathrm{Perf}(Y)$，因为 $k$ 作为 $k[\varepsilon]$-模没有有限长度的自由分解；于是 $\mathrm{Perf}\subsetneq \mathrm{Coh}$，$\mathrm{IndCoh}(Y)\neq \mathrm{QCoh}(Y)$〔CL23 第 10 章 p.53–55〕。反过来，当奇异支撑限制在零截面时，$\mathrm{Coh}_0\simeq \mathrm{Perf}$、$\mathrm{IndCoh}_0\simeq \mathrm{QCoh}$；这个事实在 $\mathrm{GL}_1$ 情形会用到。

为什么 $k\notin \mathrm{Perf}$？$\mathrm{Perf}(Y)$ 的对象是完美复形，而 $k$ 作为 $k[\varepsilon]$-模需要无穷长的自由分解（$\varepsilon$ 的度数 $-1$ 使相关 Ext 群无限维），所以它相干但不完美；$\mathrm{Coh}_0\simeq \mathrm{Perf}$ 说的正是「奇异支撑落在零截面时，相干与完美重合」〔CL23 第 10 章 p.53–55〕。$\mathrm{IndCoh}(Y)$ 是 $\mathrm{Coh}(Y)$ 的 Ind-完备化，它与 $\mathrm{QCoh}(Y)$ 的差别正好来自这些非完美相干层。

「奇异支撑」是什么，需要给一个可操作的图像。对 $Y$ 上的相干层 $F$，奇异支撑 $\mathrm{SS}(F)\subset T^*Y$ 是微局部意义下「$F$ 在余切方向上的传播方向」的集合；它总是锥，且包含零截面。它和微分方程的特征簇是同一件事：D-模的特征簇、层论中的奇异支撑、以及 Hitchin 纤维化里的整体幂零锥，是同一现象的三种语言〔BZ26 §4.2 p.19–20〕。谱侧要用的锥 $\mathrm{Nilp}\subset T^*\mathrm{LocSys}_{\hat G}$ 是「整体幂零锥」，它的自然栖息地其实是 Higgs 侧：Hitchin 纤维化定义在 $\mathrm{Higgs}_{\hat G}=T^*\mathrm{Bun}_{\hat G}$ 上，$\mathrm{Nilp}=\mathrm{Hitch}^{-1}(0)$ 是其中的整体幂零锥（零截面 $\mathrm{Bun}_{\hat G}$ 是它的一个不可约分量）；$\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}$ 通过 $\mathbb{C}^\times$-退化极限落入 $\mathrm{Higgs}_{\hat G}$，锥沿此退化被搬到 $T^*\mathrm{LocSys}_{\hat G}$〔BZ26 §4.1 p.18–19〕。

![BZ26 Figure 3：Hitchin 纤维化](../assets/bz26-fig3-hitchin-fibration.jpg)

*图 2-2（BZ26 Figure 3）：**绘者官方图说**（The Hitchin fibration and the Whittaker sheaf）——① $\mathrm{Bun}_G$ 出现在 Hitchin 模空间内部；② $\mathrm{Bun}_G$ 住在幂零锥里，但不是整个幂零锥；③ $\mathrm{Bun}_G$「接近」一个环面：Hitchin 纤维化附近的纤维是环面；④ Whittaker 层支撑在 Hitchin 截面上，它不与 $\mathrm{Bun}_G$ 相交，而与幂零锥的另一个不可约分量相交；⑤ Whittaker 层在几何 Langlands 的谱分解中扮演「白色」——所以绘者把它画成一片白色麦田（Whittaker 的字面意是「白色田野」，white field）。这张图解释了为什么 §2.4 说幂零支撑落在谱侧、§3.2 说 Whittaker 层是最「白」（最尖）的层。示意画，不是精确的几何定理。图源：Ben-Zvi, arXiv:2605.23167v1, Figure 3；绘者 Elliot Kienzle 的官方图说见 <https://chessapig.github.io/art/langlands#slide=2hitchin>；版权归原作者与绘者，按引用与教学用途使用，权利人通知即撤。*

还有一处术语陷阱：Betti 自守侧也有一个叫「幂零支撑」的条件（作用在 $\mathrm{Bun}_G$ 的层上），它与谱侧的幂零奇异支撑只是名字相似、内容无关；BZ26 用「remarkably, not closely related」提醒读者不要合并〔BZ26 §5.1 p.22 脚注〕。辨析「幂零」时必须说清是哪一侧。

为什么必须加「幂零」这个限制？可以从三个角度理解。（i）自守侧：$\mathrm{Bun}_G$ 不紧，层的支撑可以「跑到无穷远」，在谱侧对应奇异支撑可以落在环面方向；但 AG15 的精细分析表明，正确的自守范畴只允许幂零方向上的奇异，环面方向上的奇异会让迹不收敛（$\mathrm{GL}_1$ 是最典型的反例）〔BZ26 §5.1 p.21–22〕。（ii）紧支撑：$D(\mathrm{Bun}_G)$ 缺少紧支撑，对偶地谱侧缺少光滑性；$\mathrm{IndCoh}$ 正是「允许分布」的层论，而幂零支撑限制把分布限制在物理上应该出现的波前集内。

整体幂零锥在经典群情形可以写得更具体。$G=\mathrm{GL}_n$ 时，$\mathrm{LocSys}_{\hat G}$ 是秩 $n$ 局部系统的叠，Hitchin 映射把它送到特征多项式系数的空间；零纤维由「特征多项式恒为零」的局部系统组成，其上的幂零锥就是「Higgs 场特征值全为零」的那部分。$G=\mathbb{G}_m$ 时特征多项式只有一个常数项，零纤维退化为零截面，$\mathrm{IndCoh}_{\mathrm{Nilp}}=\mathrm{QCoh}$——这与 §2.7 的计算一致。对单连通单群，$\mathrm{Nilp}$ 的维数恰为 $\dim\mathrm{LocSys}$ 的一半，是真正的「半维」对象；「整体」二字也由此而来：它不是某个纤维里的幂零锥，而是全局嵌在余切丛里。（iii）Eisenstein：主定理要与 Eisenstein 级数相容，而 Eisenstein 函子 $\mathrm{Eis}^P_!$ 保持紧对象、谱侧相应操作不保持紧对象，所以必须用 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 才能在两侧同时说清〔SCH26 注 10.2 p.48〕。

三个条件的等价给出了这个范畴的自守刻画。定理（AGKRRV 2020b 定理 14.4.4）说：对 $A\in D(\mathrm{Bun}_G)$，以下三条等价——（a）$A$ 的奇异支撑在整体幂零锥内；（b）$A$ 是 Hecke-lisse 的；（c）$A$ 属于 $\mathrm{Ind}\,D^{\mathrm{prim}}(\mathrm{Bun}_G)$〔SCH26 定理 3.4 p.21〕。这里「Hecke-lisse」指在 Hecke 作用下生成的子范畴足够小（只有有限多个 Hecke 自同构的模），正是「在谱侧只有一个有限维纤维」的自守对偶。第三条给出 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)=\mathrm{Ind}\,D^{\mathrm{prim}}(\mathrm{Bun}_G)$，这是 §2.6 第六条辨析的出处〔SCH26 注 7.1 p.36–37〕。

Eisenstein 相容性还给出 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 的一条生成描述：它由所有 Levi 子群的谱 Eisenstein 像 $\mathrm{Eis}^{\mathrm{spec}}_P(\mathrm{Perf})$ 生成〔CL23 第 10 章 p.53–55〕。这条描述在证明中比抽象定义更实用，因为它把谱侧对象与自守侧的抛物归纳直接对应，也是 §3 按 Levi 归纳的出发点。

最后必须纠正一个常见写法：「$\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})\simeq D(\mathrm{Bun}_G)$」是错的。更精确的说法是：$D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，而 $\mathrm{QCoh}$ 只是当 $\mathrm{LocSys}$ 光滑、幂零锥退化为零截面时的特例（例如 $\mathrm{GL}_1$）。对一般 $G$，$\mathrm{IndCoh}_{\mathrm{Nilp}}$ 严格大于 $\mathrm{QCoh}$，被多出来的部分正是「非紧支撑的自守层」的谱对应物。忽略这一点会把主定理误读成「$D(\mathrm{Bun}_G)$ 是 $\mathrm{LocSys}_{\hat G}$ 上拟凝聚层的范畴」，从而丢掉整个 §2.4 的技术内容。

{{card:glc1/concept/indcoherent-nilpotent-support}}

{{card:glc/concept/ind-coherent-sheaves}}

{{card:glc/concept/nilpotent-singular-support}}

{{card:glc/concept/global-nilpotent-cone}}

{{card:glc/concept/hecke-lisse-sheaves}}

### 2.5 主定理：五个版本、归一化与假设

结论先行：主定理有五个面孔——de Rham、Betti、étale（特征 0 的三个版本）、正特征（$\mathrm{LocSys}'$）、函数域（取迹的向量空间版本）。它们共享同一句陈述 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，差别只在底域、系数域与正特征的 $\mathrm{LocSys}'$ 修正；归一化统一由「结构层 $\leftrightarrow$ Whittaker 层」给出。

版本一（de Rham，特征 0）。设 $k$ 特征 0，$G$ 约化（SCH26 定理 2.11 对任意特征 0 的 $k$ 成立；下面引 CL23 主定理时取 $k=\mathbb{C}$ 的表述）。Langlands 函子 $L_G:D\mathrm{Mod}(\mathrm{Bun}_G)\to \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}^{\mathrm{dR}}_{\hat G})$ 是 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性的 $(\infty,1)$-范畴等价，并且与导出 Satake、Eisenstein 函子、常数项、Verdier 对偶相容〔CL23 主定理 p.76；SCH26 猜想 2.10 p.17–18〕。它正是 2024 年五部曲证明的定理在 de Rham 情形的样子〔SCH26 定理 2.11 p.18〕。CL23 的主定理还给出了函子的具体构造：先取粗 Langlands 函子 $L_G^0$（其刻画由广义消失定理给出），再经重整化提升 $L_G^0=\Psi\circ L_G$，其中 $\Psi:\mathrm{IndCoh}_{\mathrm{Nilp}}\to \mathrm{QCoh}$ 是「忘记幂零支撑」的函子，最后与 Eisenstein/常数项比对〔CL23 主定理 p.76；定理 9.3.2 p.50〕。

版本二（Betti，特征 0）。同样的陈述，右侧换成 $\mathrm{LocSys}^{\mathrm{Betti}}_{\hat G}$，自守侧取 Betti 层范畴；Betti 设定下定理 2.11 取 $D(\mathrm{Bun}_G)=D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$〔SCH26 §2 p.17〕。Betti 版本的特殊之处在于谱作用几乎是形式化的：它只需要 Hecke 作用的结构，不需要 Kac–Moody 局部化〔SCH26 §2 p.17；BZ26 §5.1 p.21〕。Betti 与 de Rham 的等价通过 Riemann–Hilbert 与「公共核心」实现〔BZ26 §5.1.1 p.22〕；GLC I 定理 3.5.6 把这一步写成 $L_G$（de Rham 版）及其受限版本、Betti 版本及其受限版本四者等价。

Betti 版本的自守侧还有一个额外好处：$D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ 就是 $D(\mathrm{Bun}_G)$ 中幂零的部分，而谱作用定理在 Betti 设定下可以写成「正合幺半函子 $\mathrm{Rep}(\hat G^I)\to \mathrm{End}(C)$」的形式，直接对接 $\pi_1$ 的表示；这使 Betti 侧成为三个版本中最容易被独立验证的一个〔SCH26 定理 5.1 p.26；推论 5.3 p.28〕。

版本三（étale，特征 0）。右侧换成 étale $\overline{\mathbb{Q}}_\ell$-进局部系统的叠；这是定理 2.11 在特征 0 的第三个设定，不需要 $\mathrm{LocSys}'$ 修正〔SCH26 定理 2.11 p.18〕。étale 情形另有一个技术修正「受限变差」（restricted variation），用于处理 étale 层的奇异支撑；开闭子叠 $\mathrm{LocSys}'$ 只出现在正特征的定理 2.12，两者不可混〔SCH26 定理 2.12 p.18；§2 p.18〕。三个版本在特征 0 都已证明；三者的等价是真正的定理，而不是记号约定——其归属见 §2.3 的两处不同说法：SCH26 §2 p.18 归 GR 2025b，BZ26 §5.1.1 p.22 归 AGKRRV 2020（经共同 étale 核），本页并列不裁断。

版本四（正特征）。若 $\mathrm{char}\,k=p$ 大于某个只依赖 $G$ 的常数，并且 $p$ 不是 $G$ 的挠素数，则存在开闭子叠 $\mathrm{LocSys}'_{\hat G}\subset \mathrm{LocSys}_{\hat G}$ 与 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性等价 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}'_{\hat G})$〔SCH26 定理 2.12 p.18〕。证明策略是把 $X$ 提升到 Witt 向量环 $W(k)$ 上的曲线，用特征 0 的一般纤维推出特殊纤维；$\mathrm{LocSys}'$ 的出现是混合特征 étale 奇异支撑的缺陷造成的，人们预期 $\mathrm{LocSys}'=\mathrm{LocSys}$，目前只对 $\mathrm{SL}_n$ 知道〔SCH26 §2 p.18〕。

版本五（函数域）。取定理 2.12 中等价的 Frobenius 迹，得到 $T$-等变同构 $A_c(\mathrm{Bun}_G(\mathbb{F}_q))\cong \Gamma(\mathrm{LocSys}'_{\hat G},\omega)$〔SCH26 定理 1.7 p.8；§2 p.19〕。这个版本最接近数域 Langlands 的形状：左边是函数空间，右边是谱叠上的整体截面。它也说明为什么几何定理能回答函数域问题：几何陈述更强，取迹之后自动得到函数域陈述，但「取迹是满的」本身需要定理 2.2 与 §8 的精细计算〔SCH26 定理 2.2 p.12；§8 p.38–40〕。

与五部曲之前的表述相比，2024 年的工作没有改变猜想的形状，改变的是「等价」这一侧的证明：猜想 2.10 已经写明了 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性、归一化（结构层 $\mapsto$ Whittaker 层）与唯一性；2024 年补上的是函子 $L_G$ 的具体构造、它与 Satake、Eisenstein、常数项、Verdier 对偶的相容性，以及等价性的证明〔SCH26 猜想 2.10 p.17–18；注 9.4 p.42；定理 2.11 p.18；CL23 主定理 p.76〕。所以引用时应写「定理」或「已证明的猜想」，不要写成「猜想」。

五个版本的对照：

| 版本 | 底域 | 自守侧 | 谱侧 | 归一化 |
|---|---|---|---|---|
| de Rham | 特征 0 | $D\mathrm{Mod}(\mathrm{Bun}_G)$ | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}^{\mathrm{dR}}_{\hat G})$ | 结构层 $\mapsto$ Whit |
| Betti | 特征 0 | $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}^{\mathrm{Betti}}_{\hat G})$ | 结构层 $\mapsto$ Whit |
| étale | 特征 0 | étale 层 | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}^{\mathrm{ét}}_{\hat G})$（特征 0 用定理 2.11；受限变差修正见 AGKRRV 2020b） | 结构层 $\mapsto$ Whit |
| 正特征 | $p\gg 0$ | étale 层 | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}'_{\hat G})$ | 结构层 $\mapsto$ Whit |
| 函数域 | $\mathbb{F}_q$ | 函数空间 | $\Gamma(\mathrm{LocSys}'_{\hat G},\omega)$ | Poincaré 级数 $\leftrightarrow$ 典范截面 |

归一化是陈述的一部分。猜想 2.10 明确要求等价把结构层送到 Whittaker 层〔SCH26 猜想 2.10 p.17–18〕；Whittaker 层的定义是 Poincaré 级数的直接类比：取 $\mathrm{Bun}^\Theta_U$ 到 $\mathrm{Bun}_G$ 的对应，从 $\mathbb{A}^1$ 上的指数局部系统（de Rham 情形是指数 D-模，étale 情形是 Artin–Schreier 层）拉回，再取 $!$-推前〔SCH26 猜想 2.10 p.17–18〕。函数域版本有对应的显式归一化：$\omega$ 的典范截面（$\mathrm{LocSys}$ 的余切复形行列式平凡给出）对应 Poincaré 级数，其中 $2\rho(\Theta)$ 扭转保证每个单根的根空间是 $\Omega^1_X$ 而不是 $\mathcal{O}_X$，再用 Serre 对偶 $H^1(X,\Omega^1_X)\cong \mathbb{F}_q$ 与单位根得到 Whittaker 特征〔SCH26 注 1.8 p.9〕。归一化的唯一性由注 9.4 给出：由于函子保余极限，它由生成对象上的值唯一决定〔SCH26 注 9.4 p.42〕。

归一化由 Whittaker 层承担，因为它是白光角色的非阿贝尔版本。Fourier 变换里白光是 $\delta_0$，其变换是常函数 $1$；非阿贝尔对偶里「常函数」的角色由整体截面/总积分扮演，而通向整体截面的正是 Whittaker 周期——物理上对应 Nahm 极边界条件〔BZ26 §5.4 p.23–24〕。归一化把「Whittaker 周期 = 整体截面」翻译成「谱侧结构层 $\mapsto$ 自守侧的 Whittaker 层」：结构层是谱侧最典范的对象，Whittaker 层是自守侧最接近「常函数」的对象〔SCH26 猜想 2.10 p.17–18〕。

GLC I 的贡献正是把「自守到谱」的函子造出来并证明归一化对：构造 Langlands 函子 $L_G$〔GLC I 定理 1.6.2〕，给出其唯一刻画〔GLC I 定理 1.6.5〕，并证明 $L_G$（de Rham 版）及其受限版本、Betti 版本及其受限版本四者等价〔GLC I 定理 3.5.6〕，并证明 Hecke 特征层的结构定理〔GLC I 定理 6.1.3〕。这些结果合起来给出主定理的「函子 + 归一化」部分；剩下的「等价」由后续四篇补齐。

假设表也要写清：

| 条件 | 内容 | 出处 |
|---|---|---|
| 底域 | $k$ 代数闭；定理 2.11：$k$ 特征 0（de Rham/Betti/étale 三设定）；定理 2.12：$\mathrm{char}\,k=p\gg0$ | 定理 2.11 p.18；定理 2.12 p.18 |
| $G$ | $k$ 上约化；$k$ 代数闭故自动分裂 | SCH26 §2 p.11 |
| 群假设 | 函数域版本假设 $G/\mathbb{F}_q$ 分裂、单连通（SCH26 假设 1.1 原文未要求半单）；几何陈述取约化群（据 CL23 的几何陈述） | SCH26 假设 1.1 p.3；CL23 主定理 p.76 |
| 正特征 | $p$ 大于只依赖 $G$ 的常数，且 $p$ 非 $G$ 的挠素数 | 定理 2.12 p.18 脚注 |
| 归一化 | 需要 Theta 特征 $\Theta$（$\Theta^{\otimes 2}=\Omega^1_X$）与单位根选择 | SCH26 注 1.8 p.9 |

最后提醒：主定理的陈述里没有「$L$-函数」，也没有「函数方程」。

定理 2.11 与 2.12 的证明依赖三个要素：Whittaker 系数的保守性（检测所有 tempered 层、尤其尖点层）、Kac–Moody 局部化（从 oper 造自守对象，只在 D-模设定存在，负责 Galois→automorphic 方向）、以及 $\mathrm{LocSys}_{\hat G}$ 的几何（最终论证用 D-模设定下可手算的分析；与数域不同，几何情形的不可约局部系统轨迹连通，可连续插值）〔SCH26 §2 p.19〕。这三要素是证明工具，不属于陈述内容。几何 Langlands 不通过 L-函数表述，而通过周期与截面；这既是它与数域 Langlands 最大的形式差别，也是它能在范畴层面被证明的原因之一〔BZ26 §5.2 p.22〕。

{{card:glc1/conjecture/glc-conjecture}}

### 2.6 十二处微妙辨析

结论先行：主定理的陈述看似一句话，实际上每一处技术条件都对应一个常见误读。下面十二条按「常见误读 → 正确读法」排列，每条都给出处；读完之后应当能把主定理的每个符号都解释清楚。

**（1）半密度扭转不是装饰。** 常见误读：主定理就是 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，两侧都是「普通」层范畴，半密度扭转可以忽略。正确读法：自守侧的自然对象是按平方根 gerbe 扭曲的 D-模 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$，这个扭转把 $\hat G$ 的中心特征与自守侧的中心特征对齐；省略它会让陈述在中心元作用下差一个特征，归一化也随之不成立。陈述里的「$D(\mathrm{Bun}_G)$」是简写，完整写法必须带上扭转〔GLC I 定理 1.6.2；SCH26 注 3.1 p.20〕。

**（2）两套「不可约」约定不同。** 常见误读：「不可约 $\hat G$-局部系统」就是「不可约表示」，所以逐点对应只处理不可约对象。正确读法：谱侧的「不可约」是局部系统作为代数叠对象的不可约性，而自守侧的「不可约」是不可约自守表示/单层；两套约定在尖点处才吻合。更关键的是，主定理覆盖所有对象，不只是不可约对象：可约局部系统仍是 $\mathrm{LocSys}_{\hat G}$ 中的一个参数点，对应的 Hecke 特征层在谱侧是更一般的对象，不必是摩天层；可约性与「尖点/非尖点」的关系需要更细的局部–整体分析，本页不展开。把主定理读成「不可约 ↔ 不可约」会丢掉 Eisenstein 现象〔CL23 猜想 1.3.1 p.8；SCH26 注 12.1 p.53〕。

**（3）$\mathrm{LocSys}'$ 不是临时补丁。** 常见误读：定理 2.12 里的 $\mathrm{LocSys}'$ 只是为了表述方便，真定理当然是 $\mathrm{LocSys}'=\mathrm{LocSys}$。正确读法：$\mathrm{LocSys}'$ 是证明中真实出现的开闭子叠，其补集来自混合特征 étale 奇异支撑理论的缺陷；人们确实预期相等，但目前只对 $\mathrm{SL}_n$ 证明。引用正特征定理时必须写 $\mathrm{LocSys}'$，不能悄悄换成 $\mathrm{LocSys}$〔SCH26 定理 2.12 p.18；§2 p.18〕。

**（4）函子方向是自守 → 谱。** 常见误读：Langlands 函子把局部系统变成自守层，所以 $L_G:\mathrm{LocSys}\to \mathrm{Bun}$。正确读法：$L_G:D(\mathrm{Bun}_G)\to \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ 是从自守侧到谱侧；反向的「构造自守层」由它的右伴随（粗 Langlands 函子）与 Kac–Moody 局部化提供。方向搞反会把「谱作用是作用在自守侧」与「函子从自守侧出发」两件事混在一起，也会误读 GLC I 的结论〔GLC I 定理 1.6.2；SCH26 定义 9.2 p.42〕。

**（5）「处处重数一」与「整体截面重数一」不同。** 常见误读：GLC V 证明了每个不可约局部系统恰好对应一个 Hecke 特征层，所以「处处重数一」。正确读法：de Rham 情形下 $\mathrm{LocSys}_{\hat G}$ 的整体截面极少，正确的表述是把「处处重数一」化为「整体截面上重数一」；不可约局部系统构成的子叠甚至可能连通，不能逐点分离。这是几何情形与数域情形最微妙的差别之一〔SCH26 注 12.1 p.53〕。

**（6）紧对象与 Ind-完备化。** 常见误读：$D(\mathrm{Bun}_G)$ 与 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ 都紧生成，所以随便取 Ind-完备化即可。正确读法：$D_{\mathrm{Nilp}}(\mathrm{Bun}_G)=\mathrm{Ind}\,D^{\mathrm{prim}}(\mathrm{Bun}_G)$，紧对象是 $\mathrm{prim}$ 部分的 Ind-完备化；Beilinson 谱投影子 $P$ 保持紧对象但不是伴随函子；而 Eisenstein 函子保持紧对象、谱侧对应操作不保持，这正是必须用 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 的原因〔SCH26 注 7.1 p.36–37；注 10.2 p.48〕。

**（7）$\mathrm{Bun}_G$ 光滑而 $\mathrm{LocSys}_{\hat G}$ 非光滑。** 常见误读：两侧都是模叠，所以对称地可以用 $\mathrm{QCoh}$。正确读法：$\mathrm{Bun}_G$ 光滑（这正是 $D(\mathrm{Bun}_G)$ 自对偶、与六函子选取无关的原因），$\mathrm{LocSys}_{\hat G}$ 非光滑（局部完全交），所以谱侧必须用 $\mathrm{IndCoh}$ 与奇异支撑。这个不对称是整篇文章的技术核心，也是 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 出现的根本原因〔SCH26 注 3.1 p.20；§4 p.23–25〕。

**（8）特征值不是特征层。** 常见误读：Hecke 算子的「特征值」就是局部系统的特征值，所以主定理是关于特征值的定理。正确读法：数域情形的 Hecke 特征值是复数；几何情形的「特征值」是一个对象（Hecke 特征层），只在每个点 $x$ 才化为一个表示或数。主定理是范畴层面的陈述，把「每个对象都处于某个特征值」精确化为「范畴分解到谱叠上」〔CL23 定义 1.1.3 p.6〕。

**（9）数域情形第一步就失效。** 常见误读：几何 Langlands 是数域 Langlands 的推广，取 $\mathbb{C}$ 代替 $\mathbb{Q}$ 就得到数域情形。正确读法：数域情形缺失的是 $X_{\mathbb{F}_q}$ 这一步——没有曲线、没有 Hecke 对应的几何模型、没有「取 Frobenius 迹」；注 1.9 明确说这条策略在第一步就无法修复。真正能借几何 Langlands 框架处理数域问题的是局部情形：Fargues–Fontaine 曲线上的几何化给出 $p$-进局部 Langlands，twistor-$\mathbb{P}^1$ 给出 archimedean 情形〔SCH26 注 1.9 p.10；注 2.13 p.19〕。

**（10）几何 Langlands 不是函数域 Langlands 的「细化」。** 常见误读：取 Frobenius 迹就回到函数域 Langlands，所以几何版本只是函数域版本的加强。正确读法：定理 2.2 说 $D(\mathrm{Bun}_G)$ 的迹同构于函数空间，但这是一个「取迹」映射，不是等价；几何陈述是范畴的，取迹丢掉大量信息；反过来从几何定理推出函数域定理（定理 1.7）需要额外证明迹的正确性，这是 §8 的内容。二者是不同层次的陈述，不是同一个陈述的两种写法〔SCH26 定理 2.2 p.12；定理 1.7 p.8；例 8.1 p.38〕。

**（11）Whittaker 层不是「函数」。** 常见误读：Whittaker 层就是 Whittaker 函数/级数在层论里的版本，所以它等于那个 Poincaré 级数。正确读法：Whittaker 层是 $\mathrm{Bun}_G$ 上的一个层，构造时用了 $\mathrm{Bun}^\Theta_U$ 上的指数局部系统与 $!$-推前；只有在函数域并取 Frobenius 迹之后，它才化为 Poincaré 级数。层与函数之间隔着「取迹」这一步，不能把两者当成同一对象〔SCH26 注 1.8 p.9；猜想 2.10 p.17–18〕。

**（12）主定理不自动推出函子性。** 常见误读：既然 $D(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ 已经是对偶，Langlands 函子性（内窥、转移）应该自动得到。正确读法：主定理是固定对偶群 $\hat G$ 的情形；函子性要把不同 $G$ 的范畴联系起来，需要额外的「谱侧对应」与「自守侧转移」，那是内窥纲领的内容。把主定理当成函子性的证明会高估它——BZ26 开篇就提醒，这一定理的直接推论很少〔BZ26 摘要 p.1；SCH26 注 2.9 p.17〕。

### 2.7 最小可计算例子：G_m 与尖点

结论先行：$G=\mathbb{G}_m$ 是唯一能把主定理两侧都写出来的情形；此时 $\hat G=\mathbb{G}_m$，幂零锥退化为零截面，$\mathrm{IndCoh}_{\mathrm{Nilp}}=\mathrm{QCoh}$，主定理退化为经典的 Fourier–Mukai 等价。把它算一遍，可以看到「谱参数 = 点 $x$ 处的纤维求值」这句话的精确含义。

底数侧：$\mathrm{Bun}_{\mathbb{G}_m}=\mathrm{Pic}(X)\cong \mathbb{Z}\times \mathrm{Jac}(X)$，$\mathrm{Jac}(X)$ 是 $g$ 维阿贝尔簇〔BZ26 §2.2.1 p.9〕。谱侧（Betti）：$\mathrm{LocSys}_{\mathbb{G}_m}(X)=\mathrm{Hom}(\pi_1(X),\mathbb{C}^\times)\cong (\mathbb{C}^\times)^{2g}$；de Rham 侧则是 $\mathrm{Jac}(X)$ 上的一个 $\mathbb{C}^{g}$-丛（纤维是 $H^{0}(X,\Omega^{1}_{X})$）；$g=1$ 时它就是 BZ26 所说的 Serre 复曲面（$\mathbb{C}$-丛 over 椭圆曲线，复维 $2$）〔BZ26 §2.3 p.11；SCH26 注 6.1 p.34–35〕。

先做维度检查。左侧 $D\mathrm{Mod}(\mathrm{Pic}(X))$ 的「参数数目」是 $2g$：$g$ 个来自 $\mathrm{Jac}(X)$ 的模，$g$ 个来自平坦联络的模（D-模的特征簇方向）。右侧 $\mathrm{LocSys}_{\mathbb{G}_m}$ 的维数是 $2g$（Betti 版本是 $2g$ 维环面）。两边维数吻合，这是 Fourier–Mukai 等价存在的第一层理由；Laumon–Rothstein 把它变成了定理：$D\mathrm{Mod}(\mathrm{Jac}(X))\cong \mathrm{QCoh}(\mathrm{LocSys}^{\mathrm{dR}}_{\mathbb{G}_m}(X))$，即 Mukai 对偶阿贝尔簇上导出 Fourier 变换的增强版〔BZ26 §2.4.1 p.12–13〕。

再做特征层计算。对每个 $\sigma\in \mathrm{Hom}(\pi_1(X),\mathbb{C}^\times)$，几何类域论给出 $\mathrm{Pic}(X)$ 上的秩一局部系统 $\mathrm{Aut}_\sigma$，其单值由 Abel–Jacobi 映射 $\pi_1(\mathrm{Jac}(X))\to \pi_1(X)^{\mathrm{ab}}$ 与 $\sigma$ 复合得到〔CL23 定理 1.1.5 p.7；BZ26 §2.4 p.12〕。Hecke 特征性在这里就是：对每个 $x$，Hecke 函子作用在 $\mathrm{Aut}_\sigma$ 上等于乘以 $\sigma$ 在 $x$ 处的纤维求值。在 Fourier–Mukai 变换下，$\mathrm{Aut}_\sigma$ 对应到 $\mathrm{LocSys}_{\mathbb{G}_m}$ 上 $\sigma$ 处的摩天层；于是「Hecke 对角化」在谱侧就是「摩天层是 $\mathrm{QCoh}$ 的秩一对象」。这就是 §1.5 那个玩具例子的范畴版本，也是主定理在 $g=1$ 时的全部内容。

为什么 $\mathrm{GL}_1$ 情形 $\mathrm{IndCoh}_{\mathrm{Nilp}}=\mathrm{QCoh}$？因为 $\hat G=\mathbb{G}_m$ 的幂零锥只有零元：$\hat{\mathfrak g}=\mathbb{C}$ 上唯一的幂零元是 $0$，所以整体幂零锥是零截面；奇异支撑限制在零截面等价于「局部自由」，其 Ind-完备化就是 $\mathrm{QCoh}$（$\mathrm{Ind}\,\mathrm{Perf}=\mathrm{QCoh}$）〔CL23 第 10 章 p.53–55〕。对一般 $G$，$\mathrm{Nilp}$ 有正维数，$\mathrm{IndCoh}_{\mathrm{Nilp}}$ 才严格大于 $\mathrm{QCoh}$。

再用 $g=1$ 检验计数：$\mathrm{Bun}_{\mathbb{G}_m}=\mathbb{Z}\times X$，$\mathrm{LocSys}_{\mathbb{G}_m}=(\mathbb{C}^\times)^2$，两侧参数数都是 $2$；一般 $g$ 时是 $g+g=2g$。这个计数不是证明，但它解释了为什么 Fourier–Mukai 核只需要在参数之间做线性对偶：等价在维数上必须先「可能」。

再看尖点。主定理的「尖点部分」有一个漂亮的独立陈述：存在 t-正合的等价 $D\mathrm{Mod}_{\mathrm{coh}}(\mathrm{Bun}_G)_{\mathrm{cusp}}\cong \mathrm{Coh}(\mathrm{LocSys}^{\mathrm{irr}}_{\hat G})$，其逆函子把 $\sigma$ 处的摩天层送到 $\mathrm{Aut}_\sigma$〔CL23 猜想 1.3.1 p.8〕。这个陈述是主定理的「点层切片」：它只描述那些「在谱侧只有一个点」的自守对象，即真正的 Hecke 特征层。主定理比它强的地方在于它还描述了非尖点部分（Eisenstein 系列）以及它们如何拼起来；但如果你只想验证「特征层存在」，尖点版本是成本最低的入口。

尖点版本的证明思路也值得知道：它把 $D\mathrm{Mod}_{\mathrm{coh}}(\mathrm{Bun}_G)$ 的尖点子范畴通过「平均函子」投影到谱叠上，再用消失定理证明投影在度数足够大时为零，从而得到 t-正合性。这条路线不依赖五部曲的全部机器，是历史上先被猜出、后被证明的部分；主定理证明的「尖点收尾」一步（§3）用的正是这套技术，只是把 $\mathrm{Coh}$ 换成 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 并处理非尖点贡献〔CL23 猜想 1.3.1 p.8；定理 9.3.2 p.50〕。

最后把 $g=1$ 的数值摆出来：$X$ 为椭圆曲线时，$\mathrm{Jac}(X)\cong X$，$\pi_1(X)=\mathbb{Z}^2$，$\mathrm{LocSys}_{\mathbb{G}_m}(X)=(\mathbb{C}^\times)^2$，$\mathrm{Aut}_\sigma$ 的「特征值」是一对 $(s,t)\in(\mathbb{C}^\times)^2$。三组数——$\mathrm{Pic}$ 的度数、$X$ 上的两个单值、$\mathrm{Jac}$ 的两个周期——在 Abel–Jacobi 与 Fourier–Mukai 下互相转换。

再往下一步：$\mathrm{Rep}(\mathbb{Z}^{2g})$（即 $\mathbb{Z}^{2g}$-分次的向量空间范畴）经 Fourier–Mukai 与 $\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 等价，Fourier–Mukai 把度数方向的平移变成与一个坐标的特征相乘，把联络方向的平移变成与另一个坐标的特征相乘；于是「Hecke 对角化」在谱侧就是「分次结构」。$g=1$ 时两个坐标 $(s,t)$ 分别是绕 $X$ 两个基本圈的单值，$\mathrm{Aut}_{(s,t)}$ 在度数为 $d$ 的分支上的单值通过 Abel–Jacobi 映射由 $(s,t)$ 与 $d$ 决定〔CL23 定理 1.1.5 p.7〕。这是能完全手算的对应，也是检验归一化是否正确的最快方式。

Fourier–Mukai 核在这里可以具体写：$\mathrm{Pic}(X)\times\mathrm{LocSys}_{\mathbb{G}_m}(X)$ 上的核是「普遍局部系统」——在点 $(\mathcal{L},\sigma)$ 处的纤维是 $\sigma$ 沿 $\mathcal{L}$ 的平移。$g=1$ 时这个核就是椭圆曲线上的 Poincaré 线丛配上平坦联络；于是 $D\mathrm{Mod}(X)\to\mathrm{QCoh}((\mathbb{C}^\times)^2)$ 的积分变换就是「沿 $(\mathbb{C}^\times)^2$ 做 Fourier 变换」。这也是为什么 §2.4 的「谱作用 = 张量积」在最简单情形可以完全手算：核的几何就是平移。这是整篇综述里唯一一个不需要任何导出代数几何就能完全写出的例子，也是检验任何陈述是否正确的最快试金石。

{{card:glc/concept/cuspidal-de-rham}}

### 2.8 小结与易错点

三句话总结本节。第一，主定理是 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性的范畴等价 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，归一化把结构层送到 Whittaker 层；它不是逐点对应，而是谱定理。第二，两个模空间不对称：$\mathrm{Bun}_G$ 光滑但不紧，$\mathrm{LocSys}_{\hat G}$ 非光滑，所以自守侧用完整层范畴、谱侧用 IndCoh 加幂零奇异支撑。第三，主定理有五个面孔，差别在底域、系数域与正特征的 $\mathrm{LocSys}'$ 修正；三个层论版本在特征 0 等价，正特征与函数域版本由取迹得到。

把这三句话翻译成技术问题：第一句要求把 $D(\mathrm{Bun}_G)$ 的紧生成与谱侧的 IndCoh 对齐；第二句要求证明谱叠的局部完全交结构足以承载奇异支撑；第三句要求证明三个层论版本之间的转移与取迹交换。§3 的五部曲正是围绕这三个问题组织的，其中第一步（把问题搬到函数域）与最后一步（在尖点处收口）分别对应前两句里最难的部分。

读本节的三条建议。第一，先记形状再记条件：$D(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ 是骨架，$\mathrm{LocSys}'$、半密度扭转、$(\infty,1)$ 是骨架上的关节；先画骨架，再装关节。第二，把每个技术条件与一个具体例子挂钩：$\mathrm{LocSys}'$ 对应正特征，$\mathrm{IndCoh}$ 对应 $k[\varepsilon]$，半密度对应 $\mathbb{G}_m$ 的中心。第三，遇到「处处重数一」这类措辞先问「在哪一侧、在哪个意义下」，因为 §2.6 的十二条辨析几乎都源于这类省略〔SCH26 注 12.1 p.53〕。

最后给一个自检方法：读完本节后，遮住每个定理的编号，只看陈述，问自己「这个符号属于哪一侧、底域是什么、层论是什么、归一化在哪里」；四个问题都能答上来，说明陈述真的读懂了，而不是记住了名字。这也是审校时最可能抽查的四件事。

```mermaid
flowchart LR
    subgraph AUT["自守侧"]
        B["Bun_G\n光滑 Artin 叠，不拟紧"]
        D["D(Bun_G)\nD-模 / Betti / étale"]
        DN["D_Nilp(Bun_G)\n= Ind D^prim"]
        B --- D
        D --- DN
    end
    subgraph SPEC["谱侧"]
        L["LocSys_Ĝ\n非光滑，局部完全交"]
        Q["QCoh(LocSys_Ĝ)\n只够 GL₁"]
        I["IndCoh_Nilp(LocSys_Ĝ)\n一般 G 的正解"]
        L --- Q
        L --- I
    end
    D -- "L_G" --> I
    I -- "L_G^R（右伴随）" --> D
    DN -. "幂零支撑" .- I
    Q -. "光滑时相等" .- I
```

下一节的接口只有一句：陈述已经固定，接下来证明它——五部曲的第一步是把问题搬到函数域，最后一步是在尖点处收口。§3 按 SCH26 的十步论证地图展开，回答五篇论文各证了哪一块，不再重复本节陈述。

> **易错点 / 常见误解**
>
> 1. **主定理不是「每个自守表示对应一个局部系统」。** 它是范畴等价，覆盖所有层（包括非特征层与非紧支撑层）；逐点对应只是它的点层切片，尖点版本的猜想就是这个切片。〔CL23 猜想 1.3.1 p.8；SCH26 猜想 2.10 p.17–18〕
> 2. **右端不是 $\mathrm{QCoh}$。** 一般 $G$ 的谱叠非光滑，必须用 $\mathrm{IndCoh}_{\mathrm{Nilp}}$；写成 $\mathrm{QCoh}$ 只在 $\mathrm{GL}_1$ 等幂零锥退化的情形成立。〔SCH26 定理 3.4 p.21；CL23 第 10 章 p.53–55〕
> 3. **归一化不是可选项。** 「结构层 $\mapsto$ Whittaker 层」是陈述的一部分，它把等价钉死；没有它，等价只定义到相差一个自同构。〔SCH26 猜想 2.10 p.17–18；注 9.4 p.42〕
> 4. **三个层论版本不可互相替代地引用。** de Rham 与 Betti 在 $g=1$、$G=\mathbb{G}_m$ 时几何对象已经不同构；特征 0 的等价是定理，不是定义。〔BZ26 §2.3 p.11；SCH26 定理 2.11 p.18〕
> 5. **正特征定理写的是 $\mathrm{LocSys}'$。** 不能悄悄替换成 $\mathrm{LocSys}$；$\mathrm{LocSys}'=\mathrm{LocSys}$ 目前只对 $\mathrm{SL}_n$ 已知。〔SCH26 定理 2.12 p.18〕
> 6. **半密度扭转与紧对象的技术条件不能略。** 省略半密度扭转会破坏中心特征匹配；忽略 $D_{\mathrm{Nilp}}=\mathrm{Ind}\,D^{\mathrm{prim}}$ 会把紧对象与 Ind-完备化混为一谈。〔GLC I §1；SCH26 注 7.1 p.36–37〕
> 7. **函数域版本是取迹的推论，不是几何陈述的全部。** 迹映射丢信息；从几何定理到函数域定理（定理 1.7）需要证明迹的正确性，这是独立的一步。〔SCH26 定理 2.2 p.12；定理 1.7 p.8〕
