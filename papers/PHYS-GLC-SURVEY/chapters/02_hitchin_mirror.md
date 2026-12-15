## §4 紧化、Hitchin 模空间与可积系统

本章回答两个彼此衔接的问题：四维 GL 扭化的 $\mathcal N=4$ 超杨–米尔斯（SYM）理论在 $\Sigma\times C$ 上紧化后，低能自由度为什么由 $C$ 上的 Hitchin 模空间 $\mathcal M_H(G,C)$ 描述；这个模空间的哪些几何结构是已经证明的数学结果，哪些只是二维有效理论的物理描述。结论先行：把 $C$ 取为亏格 $g\ge 2$ 的紧致 Riemann 面、把 $\Sigma$ 取得远大于 $C$，则低能有效理论是 $\Sigma$ 上的二维 $\mathcal N=(4,4)$ 超对称 sigma 模型，靶空间为 $\mathcal M_H(G,C)$；但这一步只在 $\mathcal M_H$ 的一般点有效，完整理论始终是四维规范理论，$\mathcal M_H$ 的奇点处必须回到四维自由度〔KW06 §4 pp.38–39；W15 §2.1 pp.2–4〕。

本章的第二个结论：$\mathcal M_H$ 是无穷维场空间关于规范群作超凯勒商得到的空间，复维 $(2g-2)\dim G$，在复结构 $I$ 下是稳定 Higgs 丛的模空间，在复结构 $J$ 下是稳定平坦 $G_{\mathbb C}$ 丛的模空间；它带有 Hitchin 纤维化 $\pi:\mathcal M_H\to \mathcal B$，底与一般纤维各占一半维数，一般纤维是复环面，从而给出完全可积系统〔KW06 §4.1–§4.3 pp.40–55；W08 §2–§3 pp.2–4〕。第三个结论：$\mathcal M_H$ 不等于整个 $T^*\mathrm{Bun}_G$，也不紧、不光滑；$T^*\mathrm{Bun}_G$ 只是丢掉高余维坏集之后的开集，而奇点来自可约解与严格半稳定对象〔W15 §2.3 p.7；KW06 §4.2 pp.49–50〕。

本章路线是：先在 §4.1 说明紧化与有效理论；§4.2 写出 Hitchin 方程并区分「Higgs 场是 1-形式」；§4.3 用超凯勒商构造 $\mathcal M_H$ 并解释图 4-2 至图 4-4；§4.4 讲非阿贝尔 Hodge 对应、稳定性与奇点，对应图 4-5、图 4-6；§4.5 讲 Hitchin 纤维化、谱曲线与对偶纤维，对应图 4-7 至图 4-9，并把舞台交给 §5。全书凡涉及 S-对偶的二维推论，均以四维 S-对偶为物理输入，不把它当作已经证明的数学定理。

### 4.1 紧化设置与有效二维理论

本节回答：四维理论在什么几何上紧化，低能理论为什么是靶为 $\mathcal M_H$ 的 sigma 模型，以及这一描述在何处失效。结论先行：取 $M=\Sigma\times C$，$C$ 为紧致定向 Riemann 面，亏格 $g\ge 2$；$\Sigma$ 可以是 $\mathbb R^2$，也可以是另一个紧曲面，但尺寸远大于 $C$。这样，沿 $\Sigma$ 方向的低能激发来自 $C$ 上的零模，而零模只能缓慢变化，于是低能物理由 $\Sigma$ 上的二维非线性 sigma 模型给出，其靶空间是 $C$ 上 $G$-Higgs 丛的 Hitchin 模空间〔KW06 §4 p.38；W15 §2.1 pp.2–3〕。

取 $g\ge 2$ 不是无关紧要的技术条件。$C$ 上 $G$ 的平坦联络在亏格大于一时一般不可约，这保证 $\mathcal M_H$ 的一般点光滑、没有连续稳定子；若 $g=0$ 或 $g=1$ 又没有分歧点，Hitchin 方程的解往往具有阿贝尔结构群，必须采用更细致的表述；允许在 $C$ 上取若干分歧点，也可以在 $g=0,1$ 情形得到有内容的 Hitchin 系统。此外，$G=\mathrm{U}(1)$ 或 $\mathrm{U}(N)$ 时总有未破缺的 $\mathrm{U}(1)$ 子群，因而低能理论会多出一个二维超对称 $\mathrm{U}(1)$ 规范场，不能简单地只写成 $\mathcal M_H$ 上的 sigma 模型〔W15 §2.1 p.3 脚注；KW06 §4 p.39〕。本文的主题是紧半单群、非分歧情形，但上述边界条件在写具体公式时仍需留意。

紧化后的二维理论不是凭空构造的，它来自扭化四维理论沿 $C$ 的约化。扭化后，四维理论的玻色作用量可写成平方和，极小条件给出 $C$ 上的 Hitchin 方程；取 $\Sigma\times C$ 上只依赖 $C$ 的解、并让零模沿 $\Sigma$ 缓变，就得到映射 $\Phi:\Sigma\to\mathcal M_H$，其有效作用量的动能项是 $(1,1)$ 型部分，位势项则强迫映射落到 $\mathcal M_H$ 上〔KW06 §4 p.38；W15 §2.1 p.3〕。二维理论因此具有 $\mathcal N=(4,4)$ 超对称；这一点由四维 $\mathcal N=4$ 的十六个超荷经过扭化与紧化后保留八个得到，且八个超荷分成两个手征的 $(4,4)$ 结构〔KW06 §5 p.56〕。

若要写出二维有效理论的数据，除了靶空间 $\mathcal M_H$ 之外还需度规与 $B$-场。令 $ds^2$ 为超凯勒商从四维场空间继承的自然度规，$\omega_I$ 为复结构 $I$ 对应的 Kähler 形式；四维规范理论的动能项与 $\theta$ 项分别给出
$$
ds_g^2=\frac{4\pi}{e^2}\,ds^2=(\mathrm{Im}\,\tau)\,ds^2,
\qquad
B=-\frac{\theta}{2\pi}\,\omega_I=-(\mathrm{Re}\,\tau)\,\omega_I,
$$
其中 $\tau=\theta/(2\pi)+4\pi i/e^2$ 是四维复耦合〔KW06 §4.1 pp.46–48〕。这组公式说明：二维 sigma 模型的复化 Kähler 类由 $\tau$ 控制，改变 $\theta$ 角相当于移动 $B$-场；后面谈 S-对偶与镜像对称时，不能只看「换一个复结构」，还必须追踪 $B$-场和 Kähler 类的变化。

有效描述的关键限制在「一般点」。Hitchin 方程的解若有连续未破缺规范对称性，即解是可约的，则 $\mathcal M_H$ 出现奇点；在这些点上，四维场论中会出现不能由 $C$ 上解拉回的自由度，二维 sigma 模型必须换成对全部四维规范场作描述的模型〔KW06 §4 pp.38–39〕。W15 进一步把这个更完整的描述说清楚：普遍有效的对象是 $\Sigma\times C$ 上的四维规范理论；若硬要把它写成 $\Sigma$ 上的二维 sigma 模型，则靶空间应是 $C$ 上全部规范场的空间（准确说应包括 Higgs 场而取其余切丛），规范群是 $\mathrm{Maps}(C,G)$，而不是有限维的 $\mathcal M_H$〔W15 §2.1 p.4〕。W08 也指出，由于 $\mathcal M_H$ 有奇点，以它为靶的 sigma 模型本身并不严格良定义；只有远离奇点时才需要用这套有效语言，完整描述必须补上四维场〔W08 §6 pp.11–12〕。

这里有一个诚实边界：这套四维拓扑场论很可能只是「部分拓扑」的。W15 在脚注中说明，配分函数在一般不紧的零模空间上未必良定义；但膜范畴等不依赖场空间非紧部分的观测量是良定义的，而且需要对膜在无穷远处的行为作正确选择才能与数学上的标准表述对齐〔W15 §2.1 p.3 脚注〕。这不是细枝末节：$\mathcal M_H$ 非紧，膜的支撑可以延展到无穷远，后面 §5 与后续章节讨论的膜范畴必须在边界条件上作选择。把 $\mathcal M_H$ 当成紧流形、把 sigma 模型当成精确理论，都会漏掉这一点。

图 4-1 把这一节的主线画成一张示意图：左边是 $\Sigma$，右边是 Hitchin 模空间，下方的 $C$ 画成一条亏格 2 的闭曲线；箭头表示 $\Sigma$ 上的二维场取值于 $\mathcal M_H$，上方的方程是 $F_A-\varphi\wedge\varphi=0$、$D\varphi=D\star\varphi=0$。图上「Hitchin Modulii Space」只是手写拼法；图没有画 $\mathcal M_H$ 的奇点、非紧端和纤维化，也没有画膜与规范群商，因此它是课堂示意而非精确几何图。

![图 4-1　Hitchin 方程与 Hitchin 模空间：$\Sigma$ 上的二维场映到 $C$ 上 Higgs 丛的 Hitchin 模空间（原讲义第 6 页）](../assets/glp-06.jpg)

读完这张图要抓住两件事。第一，$C$ 是「被紧化的小曲面」，$\mathcal M_H$ 是「靶空间」，二者不是同一个层级的对象；$\mathcal M_H$ 中的点是一对 $(E,\varphi)$ 模规范变换，或等价地是一个复平坦联络。第二，图中只写了 $C$ 上的方程，实际上低能描述需要 $\Sigma\gg C$ 才成立；当映射变化很快、或走到 $\mathcal M_H$ 的奇点时，图中这条「二维化」的箭头就要被四维理论取代。

为什么必须从四维理论出发，而不能直接在二维写一个 sigma 模型？W15 在 §2.1 给出了一个概念性的回答：一个 $d$ 维量子场论给 $d$ 维流形赋一个数（配分函数），给 $d-1$ 维流形赋一个 Hilbert 空间，给 $d-2$ 维流形赋一个范畴（例如二维理论给一个点赋「边界条件范畴」）。几何 Langlands 要的是与一个二维曲面 $C$ 相关联的范畴；如果这个范畴要由 $C$ 上的规范场来定义，就需要一个四维理论，这就是 $2+2=4$ 的含义。四维理论中规范群为 $G$、对偶群为 ${}^LG$ 的 S-对偶，正好给出两个范畴之间的对偶；二维 sigma 模型只是在 $C$ 被紧化之后、远离奇点时的低能有效描述〔W15 §2.1 pp.2–3〕。这解释了为什么本章反复强调「完整理论是四维规范理论」：二维有效理论可以帮我们看清 $\mathcal M_H$ 的几何与膜，但它本身不携带四维理论中定义 Wilson/'t Hooft 线算符所需的全部信息。

从尺度的角度看，$\Sigma\gg C$ 的作用是让二维低能理论中的场只在 $\Sigma$ 的大尺度上缓慢变化。若把 $C$ 的尺度取得比 $\Sigma$ 还大，低能描述的对象就会变成相反方向的 Hitchin 系统（把 $C$ 当作「大」方向），而不是本章的 $\Sigma$ 上 sigma 模型；这提醒我们，「紧化 $C$ 得到 $\Sigma$ 上的理论」是一个带尺度假设的物理极限，而不是简单的维数置换〔KW06 §4 p.38〕。当 $\Sigma$ 非紧时，还需要指定场在无穷远处的边界条件；这些边界条件在物理上对应膜在 $\mathcal M_H$ 非紧端的延展方式，在数学上则对应后面 D-模的边界条件〔W15 §2.1 p.3 脚注〕。

### 4.2 Hitchin 方程、复值平坦联络与 Higgs 丛

本节回答：Hitchin 方程究竟在解什么，为什么同一个解既能看成复平坦联络又能看成 Higgs 丛。结论先行：Hitchin 方程是 $C$ 上一对 $(A,\varphi)$ 的椭圆方程，其中 $A$ 是紧群 $G$ 的联络，$\varphi$ 是取值在 $\mathrm{ad}(E)$ 中的复值 1-形式；在复结构 $I$ 下，它等价于「$\bar\partial_A$ 给出全纯 $G_{\mathbb C}$-丛、$\varphi$ 全纯」的 Higgs 对，而在复结构 $J$ 下，复值联络 $\mathcal A=A+i\varphi$ 平坦〔W08 §2 pp.2–3；KW06 §4 pp.38–39, pp.49–51〕。

把 $\varphi$ 的定义域与取值讲清楚是后面所有几何的前提。令 $E\to C$ 是光滑 $G$-丛，$A$ 是其上的联络，则 $\varphi$ 是 $C$ 上取值于伴随丛 $\mathrm{ad}(E)$ 的 1-形式；在 $C$ 的局部复坐标 $z$ 中，$\varphi=\varphi_z\,dz+\varphi_{\bar z}\,d\bar z$。它带一个 $K_C$ 的指标，因此不是四维场论中零维的标量场；在复结构 $I$ 下全纯时，它属于 $H^0(C,K_C\otimes\mathrm{ad}(E))$〔W08 §2 p.3；KW06 §4.2 p.49〕。W08 专门提醒，这个「Higgs 场」与粒子物理的 Higgs 标量场不同：后者是标量场，前者是 1-形式；之所以沿用 Higgs 之名，是因为扭化四维 $\mathcal N=4$ 超杨–米尔斯理论时，部分原本为标量的场被改写成这个 1-形式〔W08 §2 p.4 注〕。因此不能把 $\varphi$ 的真空期望值解释为破缺规范对称性的 Higgs 机制。

用 $D_A=d+[A,\cdot]$ 记伴随联络，用 $\star$ 记 $C$ 上由复结构决定的 Hodge 星算子，Hitchin 方程写成
$$
F_A-\varphi\wedge\varphi=0,\qquad D_A\varphi=0,\qquad D_A\star\varphi=0.
$$
这里 $\varphi\wedge\varphi$ 是「外积再取李括号」的缩写；局部复坐标下，这组方程等价于
$$
F_{z\bar z}-[\varphi_z,\varphi_{\bar z}]=0,\qquad
D_{\bar z}\varphi_z=0,\qquad
D_z\varphi_{\bar z}=0.
$$
第一式是 $(1,1)$ 型曲率方程，后两式合起来就是 $D\varphi=0$ 和 $D\star\varphi=0$ 的全纯形式与共轭形式〔KW06 §4 p.38；W15 §2.2 p.4〕。这些方程是椭圆的（模规范群），这是 $\mathcal M_H$ 可以被有限维地理解、并在一般点光滑的技术基础。

把方程改写为复值联络最有助于看出复结构 $J$。定义
$$
\mathcal A=A+i\varphi,
$$
它是复化丛 $E_{\mathbb C}$ 上的 $G_{\mathbb C}$-联络；其曲率为
$$
\mathcal F=d\mathcal A+\mathcal A\wedge\mathcal A
=F_A+iD_A\varphi-\varphi\wedge\varphi.
$$
Hitchin 方程的第一、二式恰使 $\mathcal F=0$；第三式 $D_A\star\varphi=0$ 是实矩映射条件，用来在复规范变换中选取代表。换言之，Hitchin 解给出一个平坦的 $G_{\mathbb C}$-联络，也就是 $J$ 复结构下的全纯对象；反过来，给定一个平坦 $G_{\mathbb C}$-联络，在适当的稳定条件下可规范变换到满足 $D_A\star\varphi=0$ 的代表〔W08 §2 p.3；KW06 §4.1 pp.45–46；KW06 §4.2 p.50〕。

另一方面，只看 $A$ 的 $(0,1)$ 部分 $\bar\partial_A$。因为 $C$ 是复一维的，$(0,2)$-形式为零，所以 $\bar\partial_A^2=0$ 自动成立；$\bar\partial_A$ 由此给 $E$ 一个全纯结构，使 $E$ 成为 $C$ 上的全纯 $G_{\mathbb C}$-丛。再令 $\varphi=\varphi_z dz+\varphi_{\bar z}d\bar z$，Hitchin 方程中的 $D_{\bar z}\varphi_z=0$ 说明 $\varphi_z$ 是 $K_C\otimes\mathrm{ad}(E)$ 的全纯截面。于是得到 Higgs 对 $(E,\varphi)$，其中 $E$ 是全纯 $G_{\mathbb C}$-丛、$\varphi\in H^0(C,K_C\otimes\mathrm{ad}(E))$〔W08 §2 p.3；KW06 §4.2 p.49〕。在复结构 $I$ 下，$\mathcal M_H$ 正是这些稳定 Higgs 对的模空间；同一个实流形在复结构 $J$ 下，则参数化稳定平坦 $G_{\mathbb C}$-丛。这一「一解两看」不是比喻，而是同一个 Hitchin 方程组的两种复结构解读，其严格陈述是非阿贝尔 Hodge 对应，下一节与 §4.4 会继续使用。

Hitchin 方程并非凭空写出，它来自四维扭曲理论的平方和结构。KW06 在 §3.4 把扭化作用量的玻色部分写成平方和；在 $M=\Sigma\times C$ 上，若取场只沿 $C$ 方向变化、$\Sigma$ 方向的场取零，则极小条件恰好化为 $C$ 上的方程 $F-\varphi\wedge\varphi=0$、$D\varphi=D\star\varphi=0$。这些方程是「$\Sigma$ 方向动能为零时的拓扑方程」，而偏离这个极小条件会在 $\Sigma$ 方向产生正比于映射 $\Phi:\Sigma\to\mathcal M_H$ 的引力的能量；这就是为什么低能有效理论是靶为 $\mathcal M_H$ 的 sigma 模型，而不是 $C$ 上的二维规范理论〔KW06 §4 p.38〕。从场的分量看，四维扭化把一部分标量场变成 $C$ 上的 1-形式 $\varphi$；在 $M=\Sigma\times C$ 的分解中，$A$ 与 $\varphi$ 的 $C$-分量承担了 Hitchin 方程的几何内容，而它们在 $\Sigma$ 方向的分量则被 Higgs 机制（在 $\mathcal M_H$ 的一般点，规范群被完全破缺）吃掉，成为有质量的场，在低能下可以积掉〔KW06 §4.1 p.46〕。这也是「二维 sigma 模型只在 $\mathcal M_H$ 的一般点有效」的另一个说法：在 $\mathcal M_H$ 的奇点处，部分规范对称性恢复，原本有质量的场重新变成无质量自由度，二维描述就必须让位给四维描述。

### 4.3 超凯勒商、三个复结构与图版中的矩映射

本节回答：$\mathcal M_H$ 作为超凯勒商怎样从无穷维场空间构造出来，三个复结构 $I,J,K$ 分别是什么，为什么图 4-2 至图 4-4 把矩映射和商画成那样。结论先行：令 $\mathcal W$ 为 $C$ 上所有对 $(A,\varphi)$ 构成的仿射空间，规范群 $\mathcal G=\mathrm{Maps}(C,G)$ 作用其上；$\mathcal W$ 有自然的平坦超凯勒结构，带三个复结构 $I,J,K$ 与三个实矩映射 $\mu_I,\mu_J,\mu_K$；$\mathcal M_H=\mathcal W/\!/\!/\mathcal G=\vec\mu^{-1}(0)/\mathcal G$，其中 $\vec\mu^{-1}(0)$ 是 Hitchin 方程的解空间〔KW06 §4.1 pp.40–46〕。

先在 $\mathcal W$ 上把三个复结构写出来。$A$ 与 $\varphi$ 的各个 $(1,0)$、$(0,1)$ 分量构成仿射坐标，$I$ 的全纯坐标是 $A_z,\varphi_z$，$J$ 的全纯坐标是 $A_z+i\varphi_z$、$A_{\bar z}+i\varphi_{\bar z}$，$K$ 的全纯坐标是 $A_{\bar z}-\varphi_{\bar z}$、$A_z+\varphi_z$；三者满足四元数关系 $IJ=-JI=K$。更一般地，对 $w\in\mathbb C^\times$，令 $I_w$ 为 $A_{\bar z}-w\varphi_{\bar z}$、$A_z+w^{-1}\varphi_z$ 全纯的复结构，则 $w=-i$ 给 $J$，$w=1$ 给 $K$，$w=0$ 给 $I$，$w=\infty$ 给 $-I$；这些 $I_w$ 构成 $S^2\simeq\mathbb{CP}^1$ 的一族复结构，记为 $\mathbb{CP}^1_h$〔KW06 §4.1 pp.41–43〕。注意 $\mathbb{CP}^1_h$ 是「几何复结构」的参数，和后面四维拓扑场论族的 $\mathbb{CP}^1_g$ 不是同一个 $\mathbb{CP}^1$；二者的关系由紧化给出，是 §5 的核心内容。

三个实辛形式由超凯勒度规与 $I,J,K$ 定义：$\omega_I(\cdot,\cdot)=g(I\cdot,\cdot)$，循环定义 $\omega_J,\omega_K$。它们满足
$$
\Omega_I=\omega_J+i\omega_K,
\qquad
\Omega_J=\omega_K+i\omega_I,
\qquad
\Omega_K=\omega_I+i\omega_J,
$$
其中 $\Omega_I,\Omega_J,\Omega_K$ 分别是相应复结构下的全纯辛形式〔KW06 §4.1 p.43；W08 §2 p.3〕。在 $\mathcal W$ 上，$\omega_J$ 与 $\omega_K$ 是恰当形式，而 $\omega_I$ 的上同调类非平凡；对单连通 $G$，$\omega_I/2\pi$ 给出稳定丛模空间上行列式线丛的第一陈类〔KW06 §4.1 p.44〕。这个非平凡性在几何 Langlands 中很重要：它使 $\omega_I$ 有整数周期，从而使二维瞬子数有定义，也使 A-模型对 Kähler 类的依赖不能被随意缩放掉。

规范群 $\mathcal G$ 保持度规与三个辛形式，因此有三个矩映射。取检验函数 $\epsilon\in\Omega^0(C,\mathrm{ad}(E))$，KW06 的式 (4.11) 给出
$$
\mu_I=-\frac{1}{2\pi}\int_C\mathrm{Tr}\,\epsilon\,(F_A-\varphi\wedge\varphi),
$$
$$
\mu_J=-\frac{1}{2\pi}\int_C|d^2z|\,\mathrm{Tr}\,\epsilon\,(D_z\varphi_{\bar z}+D_{\bar z}\varphi_z),
\qquad
\mu_K=-\frac{i}{2\pi}\int_C|d^2z|\,\mathrm{Tr}\,\epsilon\,(D_z\varphi_{\bar z}-D_{\bar z}\varphi_z).
$$
暂时忽略积分前的归一化，$\mu_I=\mu_J=\mu_K=0$ 恰好给出 Hitchin 方程；KW06 说这是「a short computation」，但没有在文中展开积分细节。超凯勒商定理（HKLR，KW06 引 [61]）保证：若超凯勒流形上的紧群作用保持三个复结构并有三个矩映射，则三个矩映射同时为零再取群商得到超凯勒流形（在作用不自由处是奇异超凯勒空间）〔KW06 §4.1 p.45〕。因此 $\mathcal M_H=\mathcal W/\!/\!/\mathcal G$；这是数学上严格的商构造，而 $\mu_I,\mu_J,\mu_K$ 的具体形式是把 Hitchin 方程翻译成矩映射零点的计算。

物理上为什么靶空间是超凯勒商？二维 $(4,4)$ 超对称规范理论中，超多重态参数化一个超凯勒流形 $X$，规范群为 $H$；若 $H$ 作用满足条件，低能有效理论就是靶为 $X/\!/\!/H$ 的 sigma 模型，这正是超凯勒商最初被发现的物理背景。本文情形中，二维规范群是 $\mathrm{Maps}(C,G)$，超多重态参数化 $\mathcal W$，故低能理论正是靶为 $\mathcal W/\!/\!/\mathcal G$ 的 sigma 模型〔KW06 §4.1 p.45〕。这给出了「先解 Hitchin 方程再模规范」和「取三个矩映射零点再作超凯勒商」两种说法的统一：前者是方程层面，后者是几何商层面，两者描述同一个 $\mathcal M_H$。

图 4-2 画的是 $\mathcal W$ 这一层的超凯勒结构。图上把 $\mathcal W$ 写成 $T^*\mathcal A$，其中 $\mathcal A$ 是 $C$ 上联络的空间，一对 $(A,\varphi)$ 对应 $d_0+A+i\varphi\in\mathcal A_{\mathbb C}$；左侧列出全纯辛形式 $\Omega_I=\int_C\mathrm{Tr}\,\delta A\wedge\delta\varphi$ 与 $\Omega_J=\int_C\mathrm{Tr}\,\delta A\wedge\delta A$，后者标了 Atiyah–Bott，说明它来自底空间 $\mathcal A$ 的辛结构；右侧画出球面上 $I,-I,J,-J,K,-K$ 六个方向和由它们构成的 $\mathbb{CP}^1$，下方写出实辛形式 $\omega_I,\omega_J,\omega_K$ 满足 $\Omega_I=\omega_J+i\omega_K$。这张图把 $\mathcal W$ 当作仿射超凯勒流形是对的，但它没有画规范群商，也没有画 $\mathcal M_H$ 的奇点；图中 $T^*\mathcal A$ 的写法也不能被误读成「$\mathcal M_H=T^*\mathrm{Bun}_G$」。

![图 4-2　超凯勒结构与三个复结构：$T^*\mathcal A$ 上的 I、J、K 与全纯/实辛形式（原讲义第 7 页）](../assets/glp-07.jpg)

图 4-3 画的是单个辛形式下的矩映射与辛商：$\omega$ 闭且非退化，哈密顿量 $H$ 满足 $dH=\omega(X_H,\cdot)$，群作用由哈密顿量生成，矩映射 $\mu:M\to\mathfrak g^*$ 把李代数元素送到对应的哈密顿量；对 $G$-不变哈密顿量，矩映射是守恒量；辛商写成 $M/\!/G=\mu^{-1}(0)/G$。图上还画了余切空间图像与保辛的商流形。对超凯勒商来说，单这一张图不够：一个辛形式只给一个矩映射，必须同时取三个矩映射 $\mu_I,\mu_J,\mu_K$ 的零点，才能保留 $I,J,K$ 三个复结构并得到超凯勒结构。图上的「Momentum Map」是「moment map」（矩映射）的旧称，正文统一用矩映射。

![图 4-3　辛作用、矩映射与辛商：单矩映射的辛商 $\mu^{-1}(0)/G$ 是超凯勒商的一步（原讲义第 8 页）](../assets/glp-08.jpg)

图 4-4 把超凯勒商写成
$$
T^*\mathcal A/\!/\!/\mathcal G
=\mu_I^{-1}(0)\cap\mu_J^{-1}(0)\cap\mu_K^{-1}(0)/\mathcal G,
$$
并把 $\mu_I=F_A-\varphi\wedge\varphi$、$\mu_J=D_A\varphi$、$\mu_K=D_A\star\varphi$ 写在左侧；图中还强调了「分步约化」：在复结构 $J$ 下，$\Omega_J$ 的复矩映射 $\nu_J=\mu_K+i\mu_I$ 的零点等价于 $A_{\mathbb C}$ 平坦，其商是平坦 $G_{\mathbb C}$ 丛的空间；在复结构 $I$ 下，全纯条件 $\bar\partial_A\varphi^{1,0}=0$ 给出 Higgs 丛空间〔KW06 §4.1 p.45；KW06 §4.2 pp.49–50〕。这张图是课堂简写，有两个地方必须回到精确公式：其一，图中的 $\mu_I,\mu_J,\mu_K$ 省略了积分、检验函数与 $1/(2\pi)$ 归一化，严格形式见上面的式 (4.11)；其二，「在 $I$ 下 $\Omega_I=0$ 就推出 $D\varphi=D\star\varphi=0$」并不是一个独立的复方程，精确地说，$I$ 中的全纯方程是复矩映射 $\nu_I=\mu_J+i\mu_K=0$ 与复规范商给出的，$D\star\varphi=0$ 是实矩映射条件的一部分。若把图中的每一行都当作独立的定理，就会在「复矩映射/实矩映射」与「$I$/$J$ 哪个是 Higgs 哪个是平坦」这两处出错。

![图 4-4　超凯勒商：三个矩映射同时为零再模规范群，以及分步约化到平坦丛与 Higgs 丛（原讲义第 9 页）](../assets/glp-09.jpg)

总结这一节：$\mathcal M_H$ 的第一种构造是「解 Hitchin 方程模规范群」，第二种构造是「超凯勒商 $\mathcal W/\!/\!/\mathcal G$」；两者一致。三个复结构不是三个不同的空间，而是同一个实流形上的三套全纯坐标；$\mathbb{CP}^1_h$ 参数化的是这族复结构，而扭化参数 $t$ 参数化的是四维拓扑场论，二者的联系要通过紧化来建立，不能直接等同。

超凯勒商与复商的关系值得再说清楚。$\mathcal W/\!/\!/\mathcal G$ 是先取 $\mu_I=\mu_J=\mu_K=0$ 再除以紧群 $\mathcal G$；而 $\mathcal W/\mathcal G_{\mathbb C}$ 是直接除以复化规范群。这两者一般不同：复商可能含有不稳定轨道、也可能没有有限的维数，而超凯勒商在稳定部分与复商一致；KW06 之所以要引入 $\mathcal G_{\mathbb C}$ 的商，是因为它便于看出 $I$ 下的 Higgs 丛对象（由 $\bar\partial_A$ 与全纯 $\varphi$ 给出），而真正给出超凯勒流形的仍是 $\mathcal G$ 的实矩映射商〔KW06 §4.1 p.45；KW06 §4.2 p.49〕。把这两种商混为一谈，会得到「$\mathcal M_H$ 是 $\mathcal W/\mathcal G_{\mathbb C}$」的错误说法，从而忽略稳定性与奇异性的来源。另一个容易忽略的点是：$\mathcal G=\mathrm{Maps}(C,G)$ 是无穷维群，矩映射的积分与商在无穷维情形并不能直接照搬有限维定理；KW06 把超凯勒商作为形式上的构造，并指出其物理实现是二维 $(4,4)$ 规范理论的低能极限，这是理解其合法性的正确方式〔KW06 §4.1 p.45〕。

还有一点：$\mathcal W$ 上有一个 $U(1)$ 作用，它保持 $A$ 不变、把 $\varphi_z\mapsto\lambda\varphi_z$、$\varphi_{\bar z}\mapsto\lambda^{-1}\varphi_{\bar z}$（$|\lambda|=1$），保持超凯勒度规，并作用在 $\mathbb{CP}^1_h$ 上为 $I_w\mapsto I_{\lambda^{-1}w}$；它固定 $w=0,\infty$ 两点，把 $J$ 与 $K$ 互相旋转。这个 $U(1)$ 的一部分来自四维理论的 $R$-对称性，但旋转 $J,K$ 的许多元素并不来自四维拓扑场论族，而是二维 sigma 模型才有的额外对称性。这正对应前面「$\mathbb{CP}^1_h$ 与 $\mathbb{CP}^1_g$ 不是同一个 $\mathbb{CP}^1$」的提醒：二维模型上看似自然的复结构旋转，未必能在四维理论中找到对应；只有 $\mathbb{CP}^1_g$ 中的 $\Psi$ 才是四维拓扑场论的身份参数〔KW06 §4.1 pp.42–43〕。这一点在 §5.1 讨论 S-对偶与复结构旋转 $I$ 时还会回来：$I:\varphi\mapsto i\varphi$ 在几何上把 $K$ 转回 $J$，但它恰恰移出了四维拓扑场论族，因此不能把「镜像对称需要 $I$」误读为「四维理论内部有一个复结构旋转」。

可以用切空间把复维公式再核一次。取 $\mathcal M_H$ 的一个光滑点；若它对应 $\varphi=0$ 且 $E$ 是稳定 $G$-丛，则 Higgs 对的变形由两部分组成：丛 $E$ 的变形由 $H^1(C,\mathrm{ad}(E))$ 参数化，Higgs 场 $\varphi$ 的变形由 $H^0(C,K_C\otimes\mathrm{ad}(E))$ 参数化；由 Serre 对偶，$\dim H^1(C,\mathrm{ad}(E))=\dim H^0(C,K_C\otimes\mathrm{ad}(E))=(g-1)\dim G$（这里用到 $E$ 稳定，故 $H^0(C,\mathrm{ad}(E))=0$），两者相加正是 $(2g-2)\dim G$。同样的维数在 $\varphi\neq0$ 的稳定点由形变复形的超上同调给出，仍然相等〔KW06 §4.3 p.52；W15 §2.3 p.7〕。这个计算说明：$\mathcal M_H$ 的一半维数来自丛的模空间（$T^*\mathrm{Bun}_G$ 的底），一半来自 Higgs 场（余切方向）；这正是为什么 $\mathcal M_H$ 在 $I$ 下看起来像 $T^*\mathcal M$，而在 $J$ 下看起来像平坦丛模空间。也正因为这两部分的维数相同，Hitchin 纤维化的底与一般纤维才各占一半维数。

### 4.4 非阿贝尔 Hodge 对应、稳定性与奇点

本节回答：$\mathcal M_H$ 作为模空间到底「模」掉了什么，稳定与半稳定如何区分，奇点从哪里来，以及为什么它只是 $T^*\mathrm{Bun}_G$ 的一个开集。结论先行：在复结构 $I$ 下，$\mathcal M_H$ 是稳定（严格半稳定按 GIT 商补充）Higgs 对的模空间；在复结构 $J$ 下，它是稳定平坦 $G_{\mathbb C}$-丛的模空间；两者是同一个实流形上非阿贝尔 Hodge 对应的两个复结构，而不是两个不同的流形。稳定条件删去的是不可约性差的对象，严格半稳定对象的稳定子非平凡，所以模空间出现奇点；$\mathcal M_H$ 非紧，且只在丢掉高余维坏集后才同构于 $T^*\mathrm{Bun}_G$〔W08 §2 p.3；KW06 §4.2 pp.49–51；KW06 §4.3 p.52；W15 §2.3 p.7〕。

非阿贝尔 Hodge 对应可以分三层看。最拓扑的一层（常称 Betti 观点）把平坦 $G_{\mathbb C}$-丛看成群同态 $\pi_1(C)\to G_{\mathbb C}$ 的共轭类；W08 在定义 $\mathcal Y(G,C)$ 时正是这样表述的〔W08 §1 p.1〕。第二层（de Rham 观点）用平坦 $G_{\mathbb C}$-联络 $\mathcal A$ 表示同一个对象，对应复结构 $J$；第三层（Dolbeault 观点）用 Higgs 对 $(E,\varphi)$ 表示同一个实流形上的另一个复结构 $I$，两者通过 Corlette–Donaldson/Simpson 的非阿贝尔 Hodge 定理相联系〔KW06 §4.2 pp.49–51；F09 §5 p.15；W15 §2.2 pp.5–7〕。在这个意义下，$I$ 与 $J$ 是同一个实流形上的两个复结构，$K=IJ$ 是第三个；这正是图 4-5 的标题「Nonabelian Hodge Correspondence」所画的内容：左边 De Rham 是平坦 $G_{\mathbb C}$-联络模空间，右边 Dolbeault 是 Higgs 丛模空间，中间写着「same real structure, different complex structure」。W08 还指出，$J$ 与全纯辛形式 $\Omega_J$ 不依赖 $C$ 的复结构，而 $I$ 依赖；这解释了为什么涉及平坦丛的 B-模型可以独立于对 $C$ 的复结构选择，而涉及 Higgs 丛与 Hitchin 纤维化的讨论必须先固定 $C$ 的复结构〔W08 §2 p.3〕。

![图 4-5　非阿贝尔 Hodge 对应：De Rham 的平坦 $G_{\mathbb C}$-联络（复结构 $J$）与 Dolbeault 的 Higgs 丛（复结构 $I$）是同一实结构的两个复结构（原讲义第 10 页）](../assets/glp-10.jpg)

图 4-5 右侧还写了 $T^*\mathrm{Bun}_G$ 与 Serre 对偶 $H^0(C,K\otimes\mathrm{ad}(P))=H^1(C,\mathrm{ad}(P))^*$。这个等式说明，若只考虑稳定 $G$-丛 $E$、并让 $\varphi$ 任意变化，得到的空间就是稳定丛模空间的余切丛 $T^*\mathcal M^{\mathrm{st}}$；$\varphi=0$ 给出嵌入 $\mathcal M^{\mathrm{st}}\hookrightarrow\mathcal M_H$，而 $\varphi$ 的非零取值沿余切方向离开这个嵌入。这里有一个必须纠正的简化：图把 $\mathcal M_H$ 写成 $T^*\mathrm{Bun}_G$ 并标出「singular manifolds」，但 $\mathcal M_H$ 并不等于整个 $T^*\mathrm{Bun}_G$。W15 的解释是：当 $E$ 稳定时，$(E,\varphi)$ 对任意 $\varphi$ 都稳定，因此 $T^*\mathcal M$ 嵌入 $\mathcal M_H$；但 $(E,\varphi)$ 即使 $E$ 不稳定也可能稳定，这部分稳定 Higgs 对不在 $T^*\mathcal M$ 里。这部分对象的余维很高，丢掉它们后 $\mathcal M_H$ 才同构于 $T^*\mathcal M$，而忘掉 $\varphi$ 的映射也只在这个开集上定义〔W15 §2.3 p.7；KW06 §4.3 p.52〕。同样，图右侧的 $T^*\mathrm{Bun}_G$ 只是「忽略奇点与稳定性后的局部模型」，真正到叠的层面要写成 $T^*\mathrm{Bun}_G$ 的适当版本；这在 §5.3 会再说。

现在谈稳定性。KW06 把模空间分成两个操作：操作 (I) 是取三个矩映射零点再除以 $G$，即超凯勒商；操作 (II) 是直接取 $G_{\mathbb C}$-商，即先不要求矩映射条件，直接对 Hitchin 对作复规范变换。操作 (II) 好理解但会得到不稳定对象，操作 (I) 才是 $\mathcal M_H$。在一般情形下，两者在稳定部分一致；要得到分离的模空间，必须引入稳定性并删去不稳定轨道〔KW06 §4.2 p.49〕。对 $G=\mathrm{SU}(2)$，把 $E$ 看作秩 2 全纯向量丛、$\varphi$ 看作 $E\to E\otimes K_C$ 的映射：若 $\varphi$-不变线子丛 $L\subset E$ 满足 $\varphi(L)\subset L\otimes K_C$，则称 $(E,\varphi)$ 稳定，如果每个这样的 $L$ 都有 $\deg L<0$；称半稳定，如果都有 $\deg L\le 0$。对一般 $G$，把线子丛换成 $G_{\mathbb C}$ 中极大抛物子群 $P$ 的约化，并用该约化给出的第一陈类判据；「稳定」要求对所有这类约化陈类为负，「半稳定」要求非正〔KW06 §4.2 p.49〕。

在复结构 $J$ 下，稳定性的表述变成单值性不可约。仍以 $G=\mathrm{SU}(2)$ 为例，同态 $\vartheta:\pi_1(C)\to G_{\mathbb C}$ 若其单值性不能同时三角化，则称稳定；若能三角化，则称严格半稳定。与 $I$ 不同的是，在 $J$ 中没有「不稳定」这一档：不能三角化的同态都是稳定的，能三角化的归入严格半稳定并在商中按对角单值性等价类处理〔KW06 §4.2 p.50〕。一般 $G$ 时把「三角化」换成「共轭到真抛物子群」。这说明 $I$ 侧的不稳定对象与 $J$ 侧的稳定对象并不是一一对应的：在 $I$ 中不稳定而被删去的 Higgs 对，到了 $J$ 中可能对应一个不可约的单值性。物理上，稳定条件的作用是剔除那些稳定子非平凡（或无穷小稳定子非零）的轨道，使商空间的维数正确；图 4-6 上方写着的维数差 $\dim\mathcal M-\dim G+\dim\mathrm{Stab}$ 正是在说：若轨道有稳定子，商空间在该点的局部维数会比「维数差」多出 $\dim\mathrm{Stab}$，因此在光滑性计数中必须把稳定子考虑进去。

![图 4-6　稳定性：平坦侧稳定等价于不可约单值性，Higgs 侧用 $\varphi$-不变子丛的斜率判据（图上简写为 hol. subbundle，精确的 Higgs 版本要求 $\varphi$-不变）；稳定子被「切掉」后光滑部分微分同胚（原讲义第 11 页）](../assets/glp-11.jpg)

图 4-6 中间写的斜率判据是
$$
\frac{c_1(L)}{\operatorname{rank}(L)}\le\frac{c_1(E)}{\operatorname{rank}(E)},
$$
但手写图把右边分母写成了 $\operatorname{rank}(L)$。在 $\operatorname{rank}(L)<\operatorname{rank}(E)$ 时这是明显的笔误：标准的斜率半稳定条件是 $\mu(L)\le\mu(E)$，即两个斜率分别用自己的秩作分母；稳定则要求严格小于。这个细节不是吹毛求疵：若按图上把分母写成同一个秩，判据会失去在直和分解下的正确性。图下方还画了「Irreducible Flat bundles」与「Semistable Higgs bundles」之间的箭头，标注「smooth manifolds, diffeomorphic」；这是非阿贝尔 Hodge 对应在稳定部分的内容，严格说是稳定/半稳定对象去掉严格半稳定之后的模空间之间的微分同胚，不要把「diffeomorphic」误读成「复同构」。

奇点从哪里来？KW06 说，$\mathcal M_H$ 的奇点对应于 Hitchin 方程的可约解，即具有连续未破缺规范对称性的解〔KW06 §4 p.38〕。在 $I$ 侧，严格半稳定 Higgs 对一般会给出比轨形奇点更坏的奇点；不稳定对象则被排除在模空间之外，不是 $\mathcal M_H$ 中的点〔KW06 §4.2 pp.49–50〕。因此「奇点来自不稳定 Higgs 丛」是一个常见但错误的概括：不稳定对象根本不在商里；进入模空间边缘的是严格半稳定、可约或具有非平凡稳定子的对象。把这一点说清楚，才能理解为什么物理上「远离奇点」等价于「取不可约解」或「取稳定 Higgs 丛」，也才能理解为什么在奇点处二维有效理论失效。

W15 还指出一个术语上的微妙之处：通常所谓「稳定对象的模空间」实际上参数化稳定或半稳定的对象；$I$ 侧的模空间之所以叫「稳定 Higgs 丛的模空间」，是因为一般点稳定，但其中仍包含半稳定对象〔W15 §2.2 p.6〕。这与我们上面的说法一致：$\mathcal M_H$ 在 $I$ 侧的精确描述应理解为稳定对象加上严格半稳定的 GIT 等价类，而不是「只保留稳定对象」的集合。

最后是叠的问题。$\mathcal M_H$ 作为有限维模空间已经含有严格半稳定的奇点；而几何 Langlands 的 D-模应当放在所有 $G$-丛的叠 $\mathrm{Bun}_G$ 上，而不是只放在半稳定丛的模空间 $M(G,C)$ 上。W08 给出的理由是：Hecke 算符的作用必然把丛带到不稳定区域，而不稳定丛正对应 $M(G,C)$ 的非轨形奇点；此外，半稳定模空间会把不稳定丛丢掉，从而使 Hecke 作用看不全。W08 强调，$\mathrm{Bun}_G$ 不能用有限维的「流形除以有限维群」来统一描述，因为丛的自同构群维数没有上界；Atiyah–Bott 用无限维的连接空间与规范变换群给出了一个表示，而相应的二维 sigma 模型正是四维规范理论〔W08 §6.1 pp.12–13〕。这个「叠/非紧/奇点」的三重问题，会在 §5.3 与后续章节反复出现；本章只需要记住：$\mathcal M_H$ 是一个有奇点、非紧、只在开集上等于 $T^*\mathrm{Bun}_G$ 的空间。

GIT 与半稳定性的关系值得单独说明，因为它是「为什么模空间有奇点」的根源。在 $I$ 侧，稳定对象构成开集，稳定对象的模空间是光滑的；半稳定但非稳定的对象（严格半稳定）在 GIT 商中被按 S-等价类粘合，稳定子非平凡，导致商空间出现奇点。对 $G=\mathrm{SU}(2)$，严格半稳定 Higgs 对的奇点可能比轨形奇点更坏，这正是 KW06 所说的「模空间有奇点」的具体来源〔KW06 §4.2 pp.49–50〕。另一方面，$\mathcal M_H$ 的非紧性来自 $T^*\mathrm{Bun}_G$ 的非紧性：$\varphi$ 可以任意大，Higgs 场的模可以跑到无穷远；Hitchin 纤维 $F_b$ 虽然是紧的环面，但总空间 $\mathcal M_H$ 沿着 $b$ 跑到判别式轨迹或无穷远时并不紧。因此，「纤维紧」与「总空间紧」是两个不同的陈述；在本章中，纤维紧性只用于证明全纯函数沿纤维为常值，并不表示 $\mathcal M_H$ 紧。

从 Hitchin 纤维化的角度，还有一个「第二纤维化」：遗忘 $\varphi$ 的映射 $\mathcal M_H\to\mathcal M$（稳定丛模空间）只在丢掉高余维坏集后才有定义，而且一般不是全纯纤维化，而是把 Higgs 场当作余切方向的投影。KW06 强调，第一纤维化（取 Casimir 不变量）与第二纤维化（忘掉 $\varphi$）不要混淆：前者是全纯的、与复结构 $I$ 相容的完全可积系统；后者只在开集上定义，却在理解 $\mathcal M_H$ 与 $T^*\mathcal M$ 的关系以及 c.c. 膜与 D-模的联系时非常重要〔KW06 §4.3 p.52；W15 §2.3 p.7〕。本章主要用第一纤维化，下一章讨论 c.c. 膜时会用到第二纤维化。

### 4.5 Hitchin 纤维化、谱曲线与对偶纤维

本节回答：Hitchin 纤维化是什么，为什么它是完全可积系统，谱曲线怎样把一般纤维写成 Abel 簇/Prym 簇，以及 $G$ 与 ${}^LG$ 的两套纤维化为什么共用同一个底空间。结论先行：在复结构 $I$ 下，把 Higgs 场代入基本 $G$-不变多项式的值给出映射 $\pi:\mathcal M_H\to \mathcal B$，其中
$$
\mathcal B=\bigoplus_{i=1}^{r}H^0(C,K_C^{d_i}),
$$
$r=\operatorname{rank}G$，$d_i$ 是基本不变多项式的次数；$\dim_{\mathbb C}\mathcal B=(g-1)\dim G=\frac12\dim_{\mathbb C}\mathcal M_H$，一般纤维是 $\frac12\dim_{\mathbb C}\mathcal M_H$ 维的紧复环面，并且是 Lagrange 子流形；这使 $\mathcal M_H$ 在 $I$ 下成为 Hitchin 的完全可积系统〔KW06 §4.3 pp.52–55；W15 §2.4–§2.5 pp.7–9；W08 §3 p.4〕。

对 $G=\mathrm{SU}(N)$，取 $w_n=\operatorname{Tr}\varphi^n$（$n=2,\dots,N$），则 $\pi(E,\varphi)=(w_2,\dots,w_N)$；对 $G=\mathrm{SU}(2)$，底空间只是 $H^0(C,K_C^2)$，维数 $3g-3$，映射是 $\operatorname{Tr}\varphi^2$〔KW06 §4.3 p.52〕。对一般 $G$，用独立的基本不变多项式 $P_i$（次数 $d_i$），并利用 $\dim H^0(C,K_C^n)=(2n-1)(g-1)$ 与 $\sum_i(2d_i-1)=\dim G$，即得上面的维数公式；Hitchin 纤维化是满射，一般纤维的维数也等于 $\dim\mathcal B=(g-1)\dim G$〔KW06 §4.3 pp.52–53；F09 §5.1 p.16〕。

「完全可积」在这里是复几何意义下的：Hitchin 构造了 $\frac12\dim_{\mathbb C}\mathcal M_H$ 个关于全纯辛形式 $\Omega_I$ 两两 Poisson 对易的 $I$-全纯函数。对 $\mathrm{SU}(2)$，取 $H^1(C,T_C)$ 的一组基 $\alpha_a$（与 $\mathcal B=H^0(C,K_C^2)$ 对偶），令
$$
H_a=\int_C\alpha_a\wedge\operatorname{Tr}\varphi^2,
$$
一般 $G$ 则把 $\operatorname{Tr}\varphi^2$ 换成相应的 $P_i(\varphi)$。这些函数在超凯勒商之前定义在 $\mathcal W$ 上，只依赖 $\varphi_z$ 而不依赖 $A_z$，因此在 $\mathcal W$ 上明显 Poisson 对易；限制到 $\mu_I=0$ 并商去复规范群后，它们 descend 为 $\mathcal M_H$ 上的全纯对易函数。由于 Hitchin 纤维是紧的，$\mathcal M_H$ 上的全纯函数只能沿纤维为常值，所以这些 Hamilton 量生成的流在一般纤维上是复环面。这就是 Hitchin 可积性定理（Hitchin 1987，已证）的核心〔KW06 §4.3 pp.53–55；W15 §2.5 p.8〕。纤维在 $\Omega_I$ 下是 Lagrange 的，等价地在实辛形式 $\omega_J,\omega_K$ 下也是 Lagrange 的；这是因为纤维由 $\frac12\dim_{\mathbb C}\mathcal M_H$ 个 Poisson 对易函数的等值面定义，维数达到最大迷向维数〔KW06 §4.3 p.55；W08 §3 p.4〕。

谱曲线给这些环面纤维一个更具体的描述。以 $G=\mathrm{SU}(N)$ 为例，把 $E$ 看成秩 $N$ 复向量丛，$\varphi$ 局部是 $N\times N$ 的全纯 1-形式矩阵；在点 $p\in C$，考虑本征值方程 $\varphi(p)v=yv$。由于 $\varphi(p)$ 取值于 $K_C|_p$，$y$ 不能当作普通数，而应看作 $K_C$ 在 $p$ 的纤维中的元素；特征方程写成
$$
\det(y-\varphi)=0.
$$
这个方程在 $K_C$ 的总空间中定义一条曲线 $D$，它到 $C$ 是 $N$ 重覆盖，称谱曲线。对 $\mathrm{SU}(2)$，因 $\varphi$ 无迹，方程化为 $y^2=\frac12\operatorname{Tr}\varphi^2$，$D$ 是 $C$ 的二重覆盖，分歧点由 $\det\varphi$ 的零点给出，一般有 $4g-4$ 个，故 $g_D=4g-3$；对一般 $\mathrm{SU}(N)$，分歧除子位于 $D$ 上，次数为 $2N(N-1)(g-1)$，谱曲线的亏格是
$$
g_D=g_C+(N^2-1)(g_C-1)=g_C+\dim_{\mathbb C}\mathcal M_H^{\text{纤维}}.
$$
判别式（特征多项式的重根轨迹）在底空间上定义判别式轨迹；当特征多项式有单根时 $D$ 光滑，底点落入判别式轨迹时纤维退化，谱曲线出现结点或更坏的奇点〔W15 §2.6.1 pp.10–11〕。

给定谱数据（即 $D$ 以及 $D$ 上适当次数的线丛 $L$）可以重构 Higgs 对，反之亦然；对 $\mathrm{SU}(N)$，一般 Hitchin 纤维同构于谱曲线 $D$ 的 Prym 簇，即 norm 映射 $\operatorname{Nm}:\mathrm{Jac}(D)\to\mathrm{Jac}(C)$ 的核（更准确地说是其主齐性空间）：
$$
F_{\mathrm{SU}(N)}\simeq \operatorname{Nm}^{-1}(\mathcal O),
\qquad
\dim F_{\mathrm{SU}(N)}=g_D-g_C=(N^2-1)(g_C-1).
$$
对 $\mathrm{U}(N)$，不要求 $\det E$ 平凡，纤维是 $\mathrm{Pic}(D)$（在固定第一陈类的分支上是 $\mathrm{Jac}(D)$）；对 $\mathrm{PSU}(N)$，其连通分支的纤维是 $\mathrm{Jac}(D)/\mathrm{Jac}(C)$。KW06 与 W15 都强调了 $\mathrm{SU}(N)$ 与 $\mathrm{PSU}(N)$ 的对偶：$\mathrm{SU}(N)$ 的纤维是 Prym，$\mathrm{PSU}(N)$ 的纤维是 $\mathrm{Jac}(D)/\mathrm{Jac}(C)$，二者是互为对偶的复环面〔W15 §2.6.2–§2.6.6 pp.13–18；F09 §5.1 p.16〕。

图 4-7 把这些对象画在一起：左上画 $\varphi(x)\in\mathrm{ad}(E)$ 在一点附近的本征值方向，右上画一个环面并标 $\mathrm{Jac}(\tilde C)$，右侧写 $G=\mathrm{GL}(n)$ 时的特征多项式
$$
\det(\varphi(x)-\lambda)=0,\qquad
\lambda^n+\operatorname{Tr}(\varphi)\lambda^{n-1}+\cdots+\det(\varphi)=0,
$$
下方画一条 $n$ 重覆盖的谱曲线 $\tilde C$，旁边标 $\tilde C\to C$ 与 $\lambda$ 的取值。这张图以 $\mathrm{GL}(n)$（或 $\mathrm{U}(n)$）为例，此时一般纤维确实是谱曲线的 Jacobian，且 Jacobian 是自对偶环面；若换成 $\mathrm{SU}(n)$，纤维就变成 Prym 簇，不能把图上的 $\mathrm{Jac}(\tilde C)$ 直接套用。图中把 $\lambda$ 标在 $K_C$ 的纤维旁边，也提醒读者 $\lambda$ 是 $K_C$ 的截面而不是普通数。

![图 4-7　谱曲线：特征多项式 $\det(\varphi(x)-\lambda)=0$ 定义 $C$ 的 $n$ 重覆盖；$\mathrm{GL}(n)$ 情形一般纤维为谱曲线的 Jacobian（$\mathrm{SU}(n)$ 等为 Prym，见正文；图中只画 $\mathrm{Jac}(\tilde C)$）（原讲义第 12 页）](../assets/glp-12.jpg)

图 4-8 画的是 Hitchin 纤维化本身：中间画出若干环面纤维，其中左侧与右侧有退化的「奇异纤维」；底空间写成 $\mathbb C[\mathfrak g]^G$ 或 $\bigoplus_iH^0(C,K^{d_i})$；纤维标注为「Abelian (Prym)」「Lagrangian」「half-dimension」；判别式轨迹标为 $\det(\varphi-\lambda)$ 有重根的地方；图上还写了「completely integrable: (Beilinson \& Drinfeld '04)」与「Geometric quantization $\Rightarrow$ Hecke operators!」。这里要区分几件事：Hitchin 纤维化、一般纤维是 Abel/Prym 簇、完全可积性是 Hitchin 的数学定理；图上「几何量子化给出 Hecke 算符」是 Beilinson–Drinfeld 路线的问题意识与后续数学工作，本章不把它当作已经证明的结论，也不在物理层面使用它；图中的「奇异纤维」只是示意，真实的退化纤维可能比画出的结点复杂得多，判别式轨迹处的拓扑需要另作分析〔W15 §2.6.1 p.10；KW06 §4.3 pp.54–55〕。

![图 4-8　Hitchin 纤维化：底为 Casimir 不变量的空间，一般纤维是半维的 Abelian/Prym 环面，判别式轨迹处纤维退化（原讲义第 13 页）](../assets/glp-13.jpg)

最后是对偶 Hitchin 纤维化。记 ${}^LG$ 为 $G$ 的 Langlands/GNO 对偶群（文献中也写 $\hat G$）。在 $G$ 与 ${}^LG$ 各自的基本不变多项式环之间，Chevalley 定理给出
$$
\mathbb C[\mathfrak g]^G\simeq\mathbb C[\mathfrak h]^W,\qquad
\mathbb C[{}^L\mathfrak g]^{{}^LG}\simeq\mathbb C[{}^L\mathfrak h]^W\simeq\mathbb C[\mathfrak h^*]^W,
$$
而选 $G$ 上一个非退化不变双线性型可把 $\mathfrak h$ 与 $\mathfrak h^*$ 等同，从而把两边的 Hitchin 底空间自然等同。F09 由此写出同一底空间 $\mathcal B$ 上的两个纤维化：一个来自 $\mathcal M_H(G,C)$，一个来自 $\mathcal M_H({}^LG,C)$；一般的 $b\in\mathcal B$ 上，两边的纤维 $F_b$ 与 ${}^LF_b$ 是互为对偶的复环面，且可以用 $F_b\times{}^LF_b$ 上的 Poincaré 线丛来定义这个对偶〔F09 §5.1 pp.15–16；W15 §3 p.22；W08 §3 p.4〕。对一般 $G$，两边底空间上的对应映射记为 $\Xi:\mathcal B\to{}^L\mathcal B$；在单边（simply-laced）$G$ 时，S-对偶在底空间上作用为恒等，$\Xi$ 可取为恒等；非单边时可能有非平凡的 $\Xi$，但底空间仍可通过上面的 Chevalley 等式与不变型选择来识别〔KW06 §5.4–§5.5 pp.71–76；F09 §5.1 pp.15–16〕。

图 4-9 画了这件事的半单群版本：左上用 $B_2$ 与 $C_2$ 的根/余根图说明 $G\leftrightarrow{}^LG$ 交换根与余根；右上写「Chevalley」并把
$$
\mathbb C[\mathfrak g]^G\simeq\mathbb C[\mathfrak h]^W
\;\longleftrightarrow\;
\mathbb C[\mathfrak h^*]^W\simeq\mathbb C[{}^L\mathfrak g]^{{}^LG}
$$
放在一起，箭头把根映到余根；下方画两个 Hitchin 模空间（图中写作 $\mathcal M_a$ 与 ${}^L\mathcal M_a$，其中 $a$ 是底空间的一点）以及它们共用的底空间 $a$。这里图中 $\mathcal M_a$ 是底点 $a$ 上的纤维，不是整个 $\mathcal M_H(G,C)$；正文统一用 $F_b$ 与 ${}^LF_b$ 记纤维。图中没有画非单边群的 $\Xi$，也没有画判别式轨迹上的退化纤维，因此它表达的是「同一底、对偶纤维」的一般图像，而不是逐点定理。

![图 4-9　Langlands 对偶 Hitchin 模空间：Chevalley 等式与根/余根交换使 $G$ 与 ${}^LG$ 的两套纤维化共用底空间，一般纤维互为对偶（原讲义第 14 页）](../assets/glp-14.jpg)

到这里，§4 的舞台已经搭好：$\mathcal M_H(G,C)$ 是一个带 Hitchin 纤维化的超凯勒空间，在 $I$ 下看是 Higgs 丛，在 $J$ 下看是平坦 $G_{\mathbb C}$-丛，一般纤维是与 ${}^LF_b$ 对偶的复环面。下一节要问的正是：四维 S-对偶在这种几何上做了什么？为什么它会在二维表现为镜像对称？在回答之前，必须先把二维拓扑场论族的参数 $\Psi$ 与 $I,J,K$ 的对应弄清楚。

用具体的 $G=\mathrm{SU}(2)$、$g=2$ 检查一遍维数会很有帮助。此时 $\dim_{\mathbb C}\mathcal M_H=(2g-2)\dim G=2\times 3=6$，$\dim_{\mathbb C}\mathcal B=(g-1)\dim G=3$；一般 Hitchin 纤维复维 3。谱曲线 $D$ 是 $C$ 的二重覆盖，分歧点为 $4g-4=4$ 个，故 $g_D=4g-3=5$，Prym 的维数 $g_D-g_C=5-2=3$，与纤维维数一致；$\mathcal B=H^0(C,K_C^2)$ 的维数 $3g-3=3$，也与底维数一致。对 $\mathrm{SU}(2)$，其 Langlands 对偶是 $\mathrm{SO}(3)=\mathrm{PSU}(2)$，后者的 Hitchin 纤维是 $\mathrm{Jac}(D)/\mathrm{Jac}(C)$，维数同样是 3，并与 Prym 对偶〔W15 §2.6.2–§2.6.6 pp.13–18；F09 §5.1 p.16〕。这个例子把本章的所有维数公式串在一起，也说明「纤维维数等于底维数」不是巧合，而是 Hitchin 纤维化作为完全可积系统的结构。

对一般 $G$，谱曲线 $D$ 的构造只对具有「足够小」表示（如 $\mathrm{SU}(N)$、$\mathrm{SO}(N)$、$\mathrm{Sp}(N)$、$G_2$）的群有直接的矩阵/特征多项式版本；对 $E_8$ 这类群，需要更抽象的谱覆盖或 cameral cover 技术。本章不展开 cameral cover 的定义，只强调结论：一般纤维仍是对偶复环面，只是描述它的 Abel 簇不再是某一个矩阵的本征值曲线，而是更一般的谱覆盖上的 Prym 型簇；对一般半单群的谱覆盖分析见 Donagi–Pantev，KW06 把它作为纤维对偶的数学支持〔KW06 §5.5 p.77；F09 §5.1 p.16〕。也正因如此，本章用「一般纤维为复环面」的抽象陈述，而不把 $y^N+\cdots=0$ 的公式误用到所有群。

技术上还要注意，Hitchin 纤维一般不是「带原点的环面」，而是环面的主齐性空间（torsor）：要把它成为 Abel 簇，需要在纤维中选取一个基点，这通常依赖于 $C$ 上一个自旋结构的选择（即 $K_C^{1/2}$ 的选择）；对 $\mathrm{SU}(N)$ 的 $N$ 为奇数时，可取 $K_C^{(N-1)/2}$ 作自然基点；$N$ 为偶数时则可能依赖于 $K_C^{1/2}$，或者改用更典范的 gerbe 描述。W08 明确提醒一般纤维是「abelian variety 的 torsor」；F09 在讨论 $\mathrm{SU}(n)$ 的 Prym 时也指出这种基点选择与 $\mathbb Z_2$-gerbe 不确定性有关〔W08 §3 p.4；F09 §5.1 p.16〕。这一点在物理上对应膜的平坦线丛的基点选择：纤维上的平坦 $U(1)$ 联络模空间本身是带原点的环面，但 Hitchin 纤维作为 Higgs 丛的模空间没有自然原点；二者之间的对偶（Poincaré 线丛）需要选择一个基点或等价地选择 $K_C^{1/2}$。W15 在 §3 用 Poincaré 线丛的对偶性讨论了这一微妙之处，并说明对偶数 $N$，把 $\mathrm{SU}(N)$ 的 Prym 与 $\mathrm{PSU}(N)$ 的商纤维对偶起来时，自旋结构与离散 $B$-场会进入〔W15 §3 pp.22–26〕。本章不展开这些整体拓扑细节，但读者在查阅原始文献时不应把「纤维是环面」的所有技术条件省略。

还可以从方程计数看 Hitchin 纤维化的满射性与纤维的「大小」。KW06 对 $G=\mathrm{SU}(2)$ 给出了一个定性论证：固定一个稳定 $\mathrm{SU}(2)$-丛 $E$，令 $\varphi$ 在 $H^0(C,K_C\otimes\mathrm{ad}(E))$ 中变化，条件 $\operatorname{Tr}\varphi^2=w$ 是 $3g-3$ 个关于 $3g-3$ 个复变量的二次方程；对一般的 $w\in H^0(C,K_C^2)$，解有 $2^{3g-3}$ 个（按重数计）。这个数正是 Hitchin 映射在一般纤维上的覆盖次数，其指数 $3g-3=(g-1)\dim G$ 与纤维的复维数一致，只是一个维数上的巧合还是更深的结构，需要谱曲线与 Prym 的描述来说明；但至少它告诉我们：Hitchin 纤维化不是把一个高维空间简单地投影到一个低维空间，而是把每个一般底点上的纤维做成一个有限覆盖下的 Abel 簇族〔KW06 §4.3 p.53〕。对一般 $G$，类似的计数由基本不变多项式的次数与谱覆盖的度数控制；当 $G$ 不是 $\mathrm{SU}(N)$ 这类有小表示的群时，谱覆盖的构造会更抽象，但「一般纤维是环面、底是半维」的结论不变〔F09 §5.1 p.16；W15 §2.6.7 p.20〕。

## §5 S-对偶即镜像对称

本章的第二部分回答：四维 $\mathcal N=4$ 理论在 $C$ 上紧化后，四维 S-对偶为什么在 $\Sigma$ 上变成两个二维拓扑场论之间的镜像对称；这个「镜像对称」在 Hitchin 纤维化的几何上是什么；它离真正的几何 Langlands 还差哪一步。结论先行：在二维，紧化后的理论具有 $\mathcal N=(4,4)$ 超对称，靶空间是 $\mathcal M_H(G,C)$；四维 S-对偶交换 $G\leftrightarrow{}^LG$ 并把典范参数 $\Psi$ 送到 $-1/(n_g\Psi)$，因而把 $\Psi=\infty$ 处复结构 $J$ 中的 B-模型送到 $\Psi=0$ 处复结构 $K$ 中的 A-模型：
$$
\text{B-模型}_J\bigl(\mathcal M_H(G,C)\bigr)
\;\cong\;
\text{A-模型}_K\bigl(\mathcal M_H({}^LG,C)\bigr).
$$
这是四维 S-对偶在二维的物理推论，不是数学证明〔KW06 §5.3 pp.70–71；W08 §3 pp.4–5；F09 §5 p.15〕。它的几何内容是 Hitchin 纤维化底空间上的经典作用与一般纤维上的 T-对偶；把 S-对偶再与超凯勒旋转 $I:\varphi\mapsto i\varphi$ 复合，可把 $K$ 转回 $J$，得到同一复结构下的镜像对，但 $I$ 会把理论移出四维拓扑场论族，因此这一步要特别谨慎〔KW06 §5.3 pp.70–71〕。

本章路线：§5.1 讲二维模型与 $\Psi$ 的特殊值，明确 B-模型/A-模型与复结构 $J,K$ 的对应；§5.2 讲 Hitchin 纤维上的 T-对偶、SYZ 与图 5-1 至图 5-3；§5.3 讲同调镜像对称、膜的对应以及从 A-膜到 D-模所缺的那一步，对应图 5-4、图 5-5；§5.4 交代哪些是数学定理、哪些是物理推导、哪些仍是猜想，并给下一章接口。

### 5.1 二维拓扑场论的来源与 $\Psi$ 的特殊值

本节回答：紧化得到的二维理论是什么，它何时是 A-模型、何时是 B-模型，四维 S-对偶怎样作用。结论先行：二维理论是靶为 $\mathcal M_H(G,C)$ 的 $\mathcal N=(4,4)$ sigma 模型；选一对复结构 $(J_+,J_-)$ 并作 $(2,2)$ 扭化，若 $J_+=J_-=\hat J$ 得到复结构 $\hat J$ 中的 B-模型，若 $J_+=-J_-=\hat J$ 得到以辛形式 $\omega_{\hat J}$ 定义的 A-模型。四维紧化给出的是 $\mathbb{CP}^1_h\times\mathbb{CP}^1_h$ 中的一个子族，由扭化参数 $t$ 参数化；在 $t=\pm i$ 处是复结构 $J$ 中的 B-模型，在 $t=\pm1$ 且 $\theta=0$ 处是复结构 $K$ 中的 A-模型〔KW06 §5.1 pp.58–61；KW06 §5.2 p.69；KW06 §5.3 pp.70–71〕。

先回忆二维拓扑场论的构造。靶空间为超凯勒流形 $X$ 的 $\mathcal N=(4,4)$ sigma 模型，选择一对复结构 $(J_+,J_-)$ 可得到 $(2,2)$ 子代数；无破缺超对称方程是
$$
(1-iJ_+)\partial\Phi=0,\qquad (1-iJ_-)\bar\partial\Phi=0,
$$
其中 $\partial,\bar\partial$ 是 $\Sigma$ 上的 $(1,0)$、$(0,1)$ 微分。若 $J_+=J_-=\hat J$，两式合为 $(1-i\hat J)d\Phi=0$，在欧氏符号下强迫 $d\Phi=0$，即 $\Phi$ 为常映射，这就是复结构 $\hat J$ 中的 B-模型；若 $J_+=-J_-=\hat J$，两式互为共轭，其方程等价于 $\Phi$ 在 $\hat J$ 中全纯，这就是 A-模型。KW06 特别指出，A-模型真正依赖的是与 $\hat J$ 相伴的辛形式 $\omega_{\hat J}$，而不是 $\hat J$ 作为复结构本身；「复结构 $\hat J$ 中的 A-模型」只是方便的简称〔KW06 §5.1 p.58〕。这一点是后面把 $B_J$ 与 $A_K$ 配成镜像对的关键：两者的「复结构标签」不同，但 A-模型那一侧的几何数据是辛形式 $\omega_K$。

从四维紧化得到的二维理论并不是任意选取 $(J_+,J_-)$，而是落在四维拓扑场论族所确定的子族里。四维 GL 扭化理论有一族由 $\mathbb{CP}^1_g$ 参数化的拓扑场论，参数记为 $t=v/u$，其中 $u,v$ 是 $Q=uQ_\ell+vQ_r$ 的系数；$t$ 与复耦合 $\tau$ 组合成典范参数
$$
\Psi=\frac{\tau+\bar\tau}{2}+\frac{\tau-\bar\tau}{2}\frac{t-t^{-1}}{t+t^{-1}}
=\operatorname{Re}\tau+i\operatorname{Im}\tau\,\frac{t-t^{-1}}{t+t^{-1}}.
$$
KW06 说明，在 $t\neq\pm i$ 时，这个四维场论只依赖 $\Psi$，而不分别依赖 $\tau$ 与 $t$：作用量可写成 $\{Q_t,V\}+i\int\Psi\operatorname{Tr}F\wedge F$ 的形式，变量重新定义后 $t$ 只通过 $\Psi$ 出现〔KW06 §3.5 pp.35–36〕。这里有一个很容易犯的错误：$\Psi$ 不是 $\tau$；$\Psi$ 是 $\tau$ 与扭化参数 $t$ 的组合，只有在 $t=\pm1$ 时才有 $\Psi=\operatorname{Re}\tau$，在 $t=\pm i$ 时 $\Psi=\infty$ 且与 $\tau$ 无关。把 $\Psi$ 直接当成复耦合，会在做 S-对偶与讨论强/弱耦合时得出错误图像。

在特殊值上：
- $t=\pm i$ 时分母为零，$\Psi=\infty$；二维理论是复结构 $J$ 中的 B-模型。KW06 取 $t=i$，此时 $(w_+,w_-)=(-i,-i)$，对应复结构 $J$；这个结论与 $\tau$ 的取值无关，为方便可取 $\tau$ 为纯虚数〔KW06 §5.2 p.69；KW06 §5.3 pp.70–71〕。
- $t=\pm1$ 时 $\Psi=\operatorname{Re}\tau$；若再取 $\theta=0$（即 $\operatorname{Re}\tau=0$），则 $\Psi=0$，二维理论是复结构 $K$ 中的 A-模型。KW06 从 $t=i$ 出发，用 S-对偶得到纯虚 $\tau$ 下的 $t'=1$，对应的正是这一端点〔KW06 §5.3 pp.70–71〕。
- $\Psi$ 取其他复数值时，二维理论既不是纯 A-模型也不是纯 B-模型，而是一般 $(2,2)$ 扭化模型；A-模型依赖的是复化 Kähler 类 $[B+i\omega]$，这在 §4.1 的 $B$-场公式中已经出现〔KW06 §4.1 pp.46–48；KW06 §5.2 pp.67–68〕。

四维 S-对偶在 $(G,\tau)$ 上作用为 $G\leftrightarrow{}^LG$、$\tau\mapsto-1/(n_g\tau)$，其中 $n_g$ 由群决定，单边（simply-laced）$G$ 时 $n_g=1$；它在 $\Psi$ 上作用为
$$
\Psi\longmapsto-\frac{1}{n_g\Psi},
$$
而 $T:\tau\mapsto\tau+1$ 作用为 $\Psi\mapsto\Psi+1$。因此 $S$ 交换 $\Psi=0$ 与 $\Psi=\infty$，并把 $G$ 换成 ${}^LG$〔KW06 §3.5 p.37；KW06 §5.3 pp.70–71〕。把这一点与上面的模型识别合起来：在 $\Psi=\infty$ 处，$G$ 侧的二维理论是 $\text{B-模型}_J(\mathcal M_H(G,C))$；作用 $S$ 后得到 ${}^LG$ 侧 $\Psi=0$ 的理论，即 $\text{A-模型}_K(\mathcal M_H({}^LG,C))$。于是
$$
\text{B-模型}_J\bigl(\mathcal M_H(G,C)\bigr)
\;\cong\;
\text{A-模型}_K\bigl(\mathcal M_H({}^LG,C)\bigr).
$$
KW06 还给出了完整的 Table 2：$I_B\leftrightarrow I_B$、$I_A\leftrightarrow I_A$、$J_B\leftrightarrow K_A$、$J_A\leftrightarrow K_B$、$K_B\leftrightarrow J_A$、$K_A\leftrightarrow J_B$，其中 $I_B$ 表示复结构 $I$ 中的 B-模型，等等〔KW06 §5.3 p.71〕。

这里要立即注意记号的两个陷阱。第一，上式左边是 $G$ 侧的 B-模型，右边是 ${}^LG$ 侧的 A-模型；W08 与 F09 的叙述方向写的是 $\text{B-模型}_J(\mathcal M_H({}^LG,C))$ 与 $\text{A-模型}_K(\mathcal M_H(G,C))$ 互为镜像，这只是把上式两边同时作 $G\leftrightarrow{}^LG$ 的重命名，不是矛盾〔W08 §3 pp.4–5；F09 §5 p.15〕。第二，$J$ 与 $K$ 是两个不同的复结构，$A_K$ 依赖的是辛形式 $\omega_K$；这里要区分 $A_K$ 与「复结构 $K$ 中的 B-模型」，也要区分 $B_J$ 与 $B_K$。KW06 的 Table 2 已经把 $J_B$ 送到 $K_A$，而不是送到 $K_B$；这正是下节纤维 T-对偶的代数入口。

四维 S-对偶还给出 $\Psi$ 上的 Möbius 作用，因而也有 $T$ 变换与更一般的 $\mathrm{SL}(2,\mathbb Z)$ 作用。这里要区分两件事：$S$ 是交换 $G$ 与 ${}^LG$、交换电与磁的物理对偶；$T$ 是 $\theta\mapsto\theta+2\pi$ 的电磁旋转，它不换群，只移动 $\Psi$。$S$ 的平方在 $\Psi$ 上是恒等变换，而不是 $\Psi\mapsto n_g\Psi$；在电/磁荷上 $S^2$ 是整体变号 $(m,n)\mapsto(-m,-n)$，不是整数平移。整数平移来自 $T$ 以及 $T$ 与 $S$ 的复合：$T$ 移动 $\Psi$，而 $T$ 与 $S$ 复合才给出电/磁荷的平移。本章只需要 $S$ 交换 $\Psi=0,\infty$ 这一事实，但若要追踪 $\tau$ 的强/弱耦合极限，必须把 $T$ 一起保留〔KW06 §2.2 p.11；KW06 §3.5 p.37；KW06 §5.3 pp.70–71〕。

在结束本节前，还要回到四维而非二维的 $B$-场。紧化给出的度规与 $B$-场是
$$
ds_g^2=(\operatorname{Im}\tau)ds^2,\qquad B=-(\operatorname{Re}\tau)\omega_I,
$$
所以 A-模型依赖的复化 Kähler 类 $[B+i\omega]$ 既包含 $\operatorname{Im}\tau$ 又包含 $\operatorname{Re}\tau$；在 $t\neq\pm i$ 时，四维场论只依赖 $\Psi$，正是因为 $B$ 与 $\omega$ 的上述组合恰好把 $\tau$ 与 $t$ 合并成 $\Psi$〔KW06 §4.1 pp.47–48；KW06 §5.2 pp.67–68〕。对膜而言，$B$-场的所有 Hodge 分量都可能有影响：A-膜的条件包含 $F+B|_L=0$，因此 $(2,0)$、$(0,2)$ 分量也不能一概忽略。若只做「$\tau\mapsto-1/\tau$、换一个复结构」的算术，而不追踪 $B$-场与 Kähler 类的组合，就会得到不完整的镜像图像。

在一般 $\Psi$ 值，二维理论是 $(2,2)$ 扭化模型；虽然它不再只是「A 或 B」，但它的 A-模型/ B-模型/广义复几何描述之间的变换正是广义复几何的用武之地。KW06 §5.2 用广义复结构把这一族统一起来：对 $t\neq\pm i$，带扭化的模型等价于一个带 $B$-场的 A-模型，其复化 Kähler 类由 $\Psi$ 给出；$t=\pm i$ 时公式出现极点，模型本身是复结构 $\mp J$ 中的 B-模型。因此 $\Psi=0,\infty$ 不是两个孤立点，而是同一族拓扑场论的两个退化端点；广义复几何告诉我们为什么只有 $\Psi$ 是相关的参数。这一段也解释了为什么 KW06 要引入 $\mathbb{CP}^1_g$：四维拓扑场论族参数 $t$ 与 $\tau$ 组合成 $\Psi$，二维模型在一般情况下既不是纯 A 也不是纯 B，只有取特殊值才回到 A/B 模型〔KW06 §5.2 pp.65–69〕。本章不展开广义复几何的技术细节，只强调其结论：镜像对称不是「所有 $\Psi$ 下的 A 与 B 互换」，而是特定参数值之间的对应。

还有一点关于 S-对偶的边界：$S$ 与 $T$ 生成的是 $\mathrm{SL}(2,\mathbb Z)$ 或其子群，但四维 $\mathcal N=4$ 理论还有更一般的 Montonen–Olive 对偶群。$S^2$ 在电/磁荷上是整体变号 $(m,n)\mapsto(-m,-n)$，不是带整数平移；整数平移来自 $T$ 以及 $T$ 与 $S$ 的复合。因此「$S$ 把 $\Psi$ 送到 $-1/(n_g\Psi)$」只是对 $S$ 生成元的作用，要得到完整的对偶群作用还需把 $T$ 与 $S$ 复合。几何 Langlands 主要使用 $S$ 交换 $\Psi=0,\infty$ 这一步，但若讨论强/弱耦合极限（$\operatorname{Im}\tau\to\infty$ 或 $\to0$），就必须把 $S$、$T$ 与其他生成元一并考虑。否则会在「弱耦合下可以直接微扰计算」与「S-对偶把弱耦合送到强耦合」之间产生混淆〔KW06 §2.2 p.11；KW06 §3.5 p.37；KW06 §5.3 pp.70–71〕。

这里必须单独强调：四维 S-对偶本身是物理对偶，不是数学定理。它的证据来自 Montonen–Olive 的原始猜想、$\mathcal N=4$ 理论的 BPS 谱、弦论中的 D3/NS5 构造与超共形对称性；KW06 与 W08 都把 S-对偶作为物理输入，而不是从数学公理推出的命题〔KW06 §2 pp.6–16；W08 §2 p.2〕。因此，整个 §5 的「S-对偶 ⇒ 镜像对称」链条的可靠性取决于四维 S-对偶的物理正确性。若有人问「为什么四维 S-对偶的 $\tau\mapsto-1/(n_g\tau)$ 就能推出 B-模型与 A-模型的等价」，正确的回答不是「因为这是数学恒等式」，而是「因为四维理论在 S-对偶下是同一个理论的两个描述，而这两个二维极限分别被识别为 B-模型与 A-模型」；这里的每一步都需要物理假设（低能极限、忽略量子修正、取一般点等）。这一层诚实性必须在正文中保留，不能为了行文流畅把「物理推导」写成「定理」。

### 5.2 纤维对偶、T-对偶与 SYZ

本节回答：二维镜像对称在几何上为什么表现为 Hitchin 纤维的 T-对偶，SYZ 图像在这里是什么地位。结论先行：四维 S-对偶作用在 Hitchin 纤维化的底空间上（在单边群时为恒等），并在一般纤维上作 T-对偶；一般纤维 $F_b$ 与 ${}^LF_b$ 是互为对偶的复环面，因此镜像对在纤维层面就是环面的 Poincaré 线丛对偶〔KW06 §5.4–§5.5 pp.71–76；W15 §3 p.22；F09 §5.1 pp.15–16〕。这里的「纤维对偶」在酉群等情形有已证的数学结果；把整个二维 A/B 拓扑场论说成等价，则是物理预言，而不是由纤维对偶自动推出的定理。

先从 S-对偶如何作用在 Hitchin 纤维化说起。KW06 §5.4 先论证：S-对偶保持 Hitchin 底空间上的分级环（由局部算符 $H_{P,\alpha}$ 构成），因此它在底空间上给出一个经典映射 $\Xi:\mathcal B\to{}^L\mathcal B$；对于单边群 $\Xi$ 是恒等，对于非单边群则可能非平凡。KW06 在 §5.5 进一步把 $\Xi$ 用于膜：若膜支撑在 $G$ 侧 Hitchin 纤维 $F$ 上，则 S-对偶膜的支撑在 ${}^LG$ 侧纤维 $\Xi(F)$ 上；纤维上的复环面与对偶纤维互为对偶，膜上的平坦线丛与对偶侧纤维上的点互换〔KW06 §5.4 pp.71–74；KW06 §5.5 pp.75–76〕。W15 在 §3 中把这层关系写成更几何的语言：若 $G$ 与 ${}^LG$ 是一对对偶群，则标准 Hitchin 纤维 $F$ 与 ${}^LF$ 是互为对偶的复环面，$F$ 参数化 ${}^LF$ 上的平坦线丛，反之亦然；对偶可以用 $F\times{}^LF$ 上适当的 Poincaré 线丛来编码〔W15 §3 p.22〕。

数学上，纤维对偶在以下情形已被证明：对酉群，Hausel–Thaddeus 证明了 $G=\mathrm{SU}(N)$ 与 $\mathrm{PSU}(N)$（以及自对偶的 $\mathrm{U}(N)$）的 Hitchin 纤维对偶；对例外的 $G_2$，Hitchin 证明了相应的对偶；对任意半单群，Donagi–Pantev 用抽象谱覆盖作了分析。KW06 在 §5.5 末尾明确列出了这些文献，并把它们作为 SYZ 图像的数学支持〔KW06 §5.5 p.77〕。在 $\mathrm{SU}(N)\leftrightarrow\mathrm{PSU}(N)$ 的具体情形，W15 的式 (3.5)–(3.6) 把 $\mathrm{SU}(N)$ 的纤维写成 $\operatorname{Nm}^{-1}(\mathcal O)$（谱曲线 $D$ 的 Prym），把 $\mathrm{PSU}(N)$ 的纤维写成 $\mathrm{Jac}(D)/\mathrm{Jac}(C)$，并用 Poincaré 对偶说明它们互为对偶〔W15 §3.2 pp.25–26〕。因此，这里要区分两种陈述：纤维级别的对偶（在已证情形下是数学定理）与二维场论级别的镜像等价（是物理预言）。

图 5-1 画的是 T-对偶的抽象结构：左上写「fibers $\mathcal M_a$ 与 ${}^L\mathcal M_a$ are dual abelian varieties」，即两边的 Hitchin 纤维互为对偶 Abel 簇；$\mathcal M_a$ 参数化 ${}^L\mathcal M_a$ 上的线丛，反之亦然；对 $G=\mathrm{GL}(n)$，纤维 $\mathcal M_a\simeq{}^L\mathcal M_a\simeq\mathrm{Jac}(\tilde C_a)$，因为光滑谱曲线的 Jacobian 是自对偶环面；中间画出复环面 $T=\mathbb C^n/\Lambda$ 与对偶环面 $\widehat T=\mathbb C^n/\Lambda^*$，以及 $\mathfrak h\leftrightarrow\mathfrak h^*$；右下写 T-对偶在二维模型层面的作用：$\sigma:\Sigma\to M\times S_R^1$ 与 $\sigma:\Sigma\to M\times S_{1/R}^1$ 给出等价。图中把纤维记作 $\mathcal M_a$、把整个模空间记作 $M$，容易与 $\mathcal M_H$ 混淆；正文统一用 $F_b$ 记 Hitchin 纤维，用 $\mathcal M_H$ 记总空间。图上的「$\mathcal M_a\simeq{}^L\mathcal M_a$」只在 $\mathrm{GL}(n)$、$\mathrm{U}(n)$ 这类自对偶群时成立；对 $\mathrm{SU}(N)$ 与 $\mathrm{PSU}(N)$，两边是对偶但不是同一个环面，不能把「对偶」说成「相同」。

![图 5-1　T-对偶：一般 Hitchin 纤维互为对偶 Abel 簇；$\mathrm{GL}(n)$ 情形纤维为自对偶谱曲线 Jacobian（原讲义第 15 页）](../assets/glp-15.jpg)

W15 把对偶关系进一步扩展到 Poincaré 线丛与相交形式：对任意紧致二维流形 $D$，平坦酉线丛模空间 $\mathcal J(D)$ 是自对偶环面，因为 $\mathcal J(D)=(\Lambda\otimes_{\mathbb Z}\mathbb R)/\Lambda$ 而 $\Lambda=H_1(D,\mathbb Z)$；对 Hitchin 纤维，$F$ 与 ${}^LF$ 的对偶则通过 $F\times{}^LF$ 上的 Poincaré 线丛实现，取适当基点后可以把纤维变成 Abel 簇。W15 还讨论了 $\mathrm{SU}(N)$ 与 $\mathrm{PSU}(N)$ 纤维的具体对偶以及 $N$ 为偶数时 $K_C^{1/2}$ 与 $\mathbb Z_2$-gerbe 的微妙之处；这些技术细节超出本章范围，但它们说明「纤维对偶」不是一个空泛口号，而是有具体线丛与格点表述的数学结构〔W15 §3.1–§3.3 pp.23–29〕。

图 5-2 把 T-对偶放到 Strominger–Yau–Zaslow（SYZ）的语境中。左上写「Mirror symmetry: $\sigma:\Sigma\to X\simeq\sigma:\Sigma\to\hat X$」，右上写「Symplectic $X$ ↔ Complex $\hat X$」并问「$\hat m={}^Lm$？」；中间写「Mirror symmetry is T-duality」，下方画在底空间 $B_{\mathrm{reg}}\subset B$ 的稠密开集上，$X$ 与 $\hat X$ 都是特殊拉格朗日环面纤维化，一般纤维 $\pi^{-1}(b)$ 与 $\hat\pi^{-1}(b)$ 互为对偶；左下画 $\mathcal M_H$ 与 ${}^L\mathcal M_H$ 分别投影到同一个 $B$，右下注明「Conjecture (SYZ '96): mirror C.Y. 3-folds are SYZ fibrations」。

对本文的 Hitchin 模空间，W08 说明了为什么它给出一个实际的特殊的拉格朗日纤维化：$\mathcal M_H$ 的超凯勒结构使 Hitchin 纤维在复结构 $I$ 下全纯、在 $\omega_K$ 下是 Lagrange 的，因此从 A-模型（实辛形式 $\omega_K$）的角度看，这些纤维是特殊的拉格朗日环面；这正是 SYZ 机制在 Hitchin 系统中的实现〔W08 §3 p.4〕。不过，$\mathcal M_H$ 是超凯勒流形、复维为偶数的 $(2g-2)\dim G$，一般并不是复维 3 的 Calabi–Yau 三维流形；SYZ 关于 Calabi–Yau 三维流形的镜像对称猜想本身仍是猜想，这里的 Hitchin 纤维化只是它的一个可由超凯勒几何严格构造的特殊缩影。把「Hitchin 纤维是特殊拉格朗日环面」与「SYZ 猜想已被证明」混在一起，是第二个常见的越界。

![图 5-2　SYZ 镜像对称：在 Hitchin 底空间的稠密开集上，一般纤维是特殊拉格朗日环面（此处为超凯勒意义），对偶纤维由 T-对偶给出（原讲义第 16 页）](../assets/glp-16.jpg)

图 5-3 是路线总结：左侧从上到下写「S-duality → Hitchin's eq. → Nonabelian Hodge theory → T-duality → Mirror Symmetry → categories...?」，中间是一面镜子，镜中写着 ${}^L$ 一侧，右上方写「To Be Continued」。这张图不是定理，而是一张纲领图；它的每一根箭头对应不同的认识层级。逐根读：S-对偶到 Hitchin 方程是物理推导（四维对偶紧化后的低能极限）；Hitchin 方程到非阿贝尔 Hodge 对应是数学定理（Hitchin、Corlette–Donaldson、Simpson）；非阿贝尔 Hodge 对应到纤维 T-对偶在已证情形是数学定理（Hausel–Thaddeus 等），但把这说成整个二维镜像对称则是物理预言；镜像对称到「categories」涉及同调镜像对称与几何 Langlands，是猜想/物理预言而非已证定理〔W08 §3.1 p.5；F09 §5.2 pp.17–19〕。图的最后写「categories...?」，也正是下一章用膜与线算符要展开的内容。

![图 5-3　S-对偶的纲领链：Hitchin 方程、非阿贝尔 Hodge 对应、T-对偶、镜像对称与范畴的延续（原讲义第 17 页）](../assets/glp-17.jpg)

这里还要回答一个常见疑问：既然两边的 Hitchin 纤维化有同一个底空间、彼此又是对偶纤维，为什么不能说 $\mathcal M_H(G,C)\simeq\mathcal M_H({}^LG,C)$？答案有两层。第一，对偶环面一般不与自己同构；$\mathrm{SU}(N)$ 的 Prym 与 $\mathrm{PSU}(N)$ 的 $\mathrm{Jac}(D)/\mathrm{Jac}(C)$ 是对偶环面，但当 $N>1$ 时它们通常不是同一个环面。第二，即使底空间相同，总空间上的粘合方式、纤维的复结构与周期也都可能不同；镜像对称说的是二维场论的等价，而不是两个复流形的同构。对自对偶的 $\mathrm{U}(N)$ 或 $\mathrm{GL}(n)$，纤维才可以取为自对偶的 Jacobian，但即便这样，总空间一般也不是同一个复流形，因为底空间的点的对应与纤维上的复结构仍可能是镜像关系〔W15 §3.2 pp.25–26；W08 §3 p.4〕。把「底空间相同」说成「模空间相同」，是把纤维化当成了平凡乘积。

SYZ 图像还有一个容易被忽略的限制：它主要描述一般纤维上的 T-对偶，对奇异纤维上的镜像对称并不自动给出答案。Frenkel 在 F09 §5.1 p.17 明确指出，SYZ 提案把镜像对称实现为特殊拉格朗日纤维化中一般纤维上的 T-对偶，而奇异纤维处的行为是「先验上远不清楚」的问题（原文：what happens for the singular fibers is a priori far less clear; but see Section 6.1）；W08 也指出，非平凡的特殊拉格朗日纤维化之所以难以理解，是因为奇点结构难以刻画，而超凯勒几何使这一例子可处理：Hitchin 纤维在另一复结构 $I$ 下全纯，从而把 A-模型的特殊拉格朗日纤维化与 B-模型的复几何联系起来〔F09 §5.1 p.17；W08 §3 p.4〕。因此，本章的「一般纤维 T-对偶」只适用于一般纤维与光滑点，判别式轨迹上的退化纤维需要单独处理，不能简单当作环面；下一章讨论本征膜与 Hecke 算符时，正是在一般纤维与光滑点上做计算，奇异纤维处的延拓是一个单独的技术问题。

对偶 Hitchin 纤维化的数学证明也应当按情形表述：KW06 说对酉群由 Hausel–Thaddeus 证明、对 $G_2$ 由 Hitchin 证明、对任意半单群由 Donagi–Pantev 分析；W15 在 §3.2 对 $\mathrm{SU}(N)$ 与 $\mathrm{PSU}(N)$ 给出了具体构造，并指出 $N$ 为偶数时需要自旋结构或 $\mathbb Z_2$-gerbe 的修正〔KW06 §5.5 p.77；W15 §3.2 pp.25–26〕。因此，在写「纤维对偶是已证数学定理」时，最好注明「在酉群/$G_2$ 等已证情形」；把「一般半单群的谱覆盖分析」说成「所有群都已严格证明」，会超出 KW06 与 W15 的原文表述。反过来，把纤维对偶说成「物理猜想」也不对：它在本节讨论的情形下是明确的数学结果，只是「整个二维场论的镜像等价」才是物理预言。这个区分是本章最重要的分级之一。

从更一般的镜像对称理论看，SYZ 图像说的是：若一对镜像流形都有特殊拉格朗日环面纤维化，则镜像对称可以通过逐纤维的 T-对偶实现；但要使这句话成为定理，至少需要三件事：第一，存在全局的特殊拉格朗日纤维化；第二，除判别式轨迹外，所有一般纤维都是光滑环面；第三，纤维上的 T-对偶所得到的对偶纤维化确实给出镜像流形。SYZ 原始猜想把这作为 Calabi–Yau 三维流形镜像对称的一个几何机制；在一般情形下，这三件事都很难验证，尤其奇异纤维处的行为与「量子修正」问题长期没有得到完全解决。Hitchin 系统的特殊之处在于，$J$ 侧的 B-模型与 A-模型之间的镜像关系不是从 SYZ 猜想的纤维化假设出发，而是从四维 S-对偶与 Hitchin 方程出发；反过来，Hitchin 纤维化提供了一个可以显式写出特殊拉格朗日纤维化的例子，从而为 SYZ 图像提供了强有力的几何证据〔KW06 §5.5 pp.76–77；W08 §3 p.4〕。因此在本文的逻辑里，SYZ 是「物理图像的解释框架」，不是「Hitchin 镜像对称的前提」；即便有人对一般 SYZ 猜想的真伪持保留态度，Hitchin 系统的 T-对偶与已证纤维对偶仍作为数学事实与物理推导成立（在各自的前提下）。

同样要区分「T-对偶」与「镜像对称」这两个词。T-对偶最早是弦论中紧化圆上的半径反演 $R\leftrightarrow1/R$，在复环面上推广为环面与其对偶环面的对偶；镜像对称则是二维 sigma 模型之间的等价，对同调镜像对称来说还是两个膜范畴之间的等价。对 Hitchin 系统，纤维 T-对偶只给出镜像对在一般纤维上的局部几何，它并没有自动证明两个完整的二维拓扑场论等价；后者还需要把膜、线算符和边界条件都考虑进去，并需要 S-对偶的四维输入。KW06 在 §5.5 用「S-对偶对 Hitchin 纤维化的作用」来论证前者，而 F09 在 §5.2 用「二维 sigma 模型的镜像对称」来陈述后者；两者的语气分别是「物理推导」与「物理预期」，读者不应把它们混成同一个层次的陈述〔KW06 §5.5 pp.75–76；F09 §5.2 p.17〕。

### 5.3 同调镜像对称与缺失的一步

本节回答：S-对偶给出的 B-模型/A-模型等价怎样提升为膜范畴的等价，为什么这还不是几何 Langlands，缺少的那一步是什么。结论先行：在物理图像上，镜像对称应给出 $\mathcal M_H(G,C)$ 上的 A-膜范畴与 $\mathcal M_H({}^LG,C)$ 上的 B-膜范畴的等价，即（导出）范畴的等价
$$
\mathrm{A\text{-}膜}\bigl(\mathcal M_H(G,C)\bigr)
\;\longleftrightarrow\;
\mathrm{B\text{-}膜}\bigl(Y({}^LG)\bigr),
$$
其中 $Y({}^LG)$ 是 ${}^LG$ 的平坦丛模空间，也就是 $\mathcal M_H({}^LG,C)$ 在复结构 $J$ 下的版本；这只是同调镜像对称（HMS）形式的物理预期，不是已证定理〔F09 §5.2 p.17；W08 §3.1 p.5〕。要得到几何 Langlands，还需要把 B-膜范畴与 $\mathrm{Bun}_G$ 上的 D-模范畴联系起来；这一步由 KW06 的典范余各向同性膜（c.c. 膜）在物理上给出，但并非由镜像对称自动得到〔F09 §5.2–§5.3 pp.17–19〕。

为了避免记号混淆，以下采用 W08/F09 的取向：A-模型在 $\mathcal M_H(G,C)$ 上（辛形式 $\omega_K$），B-模型在 $\mathcal M_H({}^LG,C)$ 上（复结构 $J$）。这与 §5.1 的 KW06 公式只差 $G\leftrightarrow{}^LG$ 的重命名。图 5-4 画的是最一般意义上的同调镜像对称：左边 $D^b(X)$ 是 $X$ 上的 B-膜（B-模型边界条件）；右边 $D\,\mathrm{Fuk}(\hat X)$ 是 $\hat X$ 上的 A-膜（A-模型边界条件，用 Fukaya 范畴描述）；中间用双向箭头连起来并写 SYZ；下方画一个 0-膜——支撑在点 $p$ 上的「skyscraper sheaf」 $\mathcal O_p$，它对应到 $\hat X$ 上绕纤维 $\hat\pi^{-1}(p)$ 的 A-膜，带平坦 $U(1)$ 联络；左侧标「moduli of B-branes = $\pi^{-1}(p)$」，右侧标「$\mathrm{Jac}^0(\hat\pi^{-1}(p))$ = moduli of A-branes」，因为绕在环面上的平坦 $U(1)$ 联络的模空间正是该环面的 degree 0 线丛/Jacobian〔F09 §5.3 pp.18–19；W15 §3.1 p.23〕。

这张图在 Hitchin 情形中的具体含义是：在 ${}^LG$ 侧取一个支撑在平坦 ${}^LG$-局部系统上的 0-膜，镜像过去就是 $G$ 侧支撑在相应 Hitchin 纤维上的 A-膜，带一个平坦酉线丛；它正是下一章要讲的磁本征膜的原型。图上的 $X,\hat X$ 是一般镜像对，不特指 Hitchin 模空间；把一般 HMS 套用到 Hitchin 时，必须把 $X$ 取为 $Y({}^LG)$、$\hat X$ 取为 $\mathcal M_H(G)$，并且只在一股一般纤维上得到环面 T-对偶的例子〔F09 §5.3 p.19〕。

![图 5-4　同调镜像对称：B-膜与 A-膜范畴的等价；最简单的 0-膜对应到对偶纤维上的 A-膜（带平坦 $U(1)$ 联络）（原讲义第 25 页）](../assets/glp-25.jpg)

图 5-5 把上述镜像对特化到 Hitchin 模空间，并把几何 Langlands 的一侧也画出来。左上黄色框写「B-branes on $\mathcal M^{\mathrm{Flat}}({}^LG)$」，即 $\mathcal M_H({}^LG,C)$ 的平坦丛版本；下方写其导出范畴 $D^b(\mathrm{coh}(\mathcal M^{\mathrm{Flat}}({}^LG)))$ 与 $\mathrm{Loc}_{{}^LG}$ 上的 $\mathcal O$-模；右上蓝色框写「A-branes on $\mathcal M_H^{\mathrm{Higgs}}(G)$」与 $D\,\mathrm{Fuk}(\mathcal M_H^{\mathrm{Higgs}}(G))$；两者之间是「mirror symmetry」的双向箭头。右下红色框写「D-modules on $\mathrm{Bun}_G$」，并用双向箭头与左边的 $\mathrm{Loc}_{{}^LG}$ 的 $\mathcal O$-模相连，箭头旁写「Geometric Langlands」；左下与右下之间还写了
$$
T^*\mathrm{Bun}_G^{\mathrm{stable}}\subset\mathcal M_H^{\mathrm{Higgs}}(G)
\quad(\text{dense}),\qquad
\mathrm{Bun}_G^{\mathrm{stable}}\subset\mathrm{Bun}_G\quad(\text{dense}),
$$
说明几何 Langlands 的一侧是所有丛的叠 $\mathrm{Bun}_G$，而 $\mathcal M_H$ 只在其稳定部分（开稠密集）上近似为余切丛。最显眼的是蓝色 A-膜框与红色 D-模框之间的竖向箭头，写着「？？？」：这正是缺少的一步——如何从一个 A-膜范畴构造出 $\mathrm{Bun}_G$ 上的 D-模。KW06 的答案是引入 c.c. 膜并定义函子
$$
A\longmapsto\operatorname{Hom}(\mathcal A_{cc},A),
$$
其物理图像是开弦代数；F09 明确指出这一步的物理论证尚未在数学上严格化，并提到 Nadler–Zaslow 提供了另一条从 A-膜到 D-模的数学路线〔F09 §5.3 p.19〕。因此，图 5-5 不是「几何 Langlands 已被物理证明」的图，而是「镜像对称、A-膜到 D-模、几何 Langlands 三条路线」的关系图；其中有一条是物理启发，有一条是数学猜想，还有一条是尚未严格化但极富成果的物理构造。

![图 5-5　特化到 Hitchin 模空间：B-膜、A-膜与 D-模；竖向「???」是 c.c. 膜给出的缺失环节（原讲义第 26 页）](../assets/glp-26.jpg)

图 5-5 还把几个容易混淆的对象并列写出，值得逐项澄清。第一，右下的 D-模在 $\mathrm{Bun}_G$ 上，不是在 $M(G,C)$（半稳定丛的模空间）上；W08 专门说明，Hecke 算符的作用需要允许不稳定丛，而 $\mathrm{Bun}_G$ 作为一个「所有丛的叠」不能由有限维流形除以有限维群得到，只能用无限维的连接空间与规范变换群（Atiyah–Bott）来表示〔W08 §6.1 pp.12–13〕。第二，图左上的 $\mathcal M^{\mathrm{Flat}}({}^LG)$ 约等于 $\mathrm{Loc}_{{}^LG}$，但严格说前者通常指半稳定平坦丛的模空间，后者是平坦丛的叠；F09 指出，二者共享对象（如支撑在稳定平坦丛上的摩天层），但一个是模空间、一个是叠，且代数/解析结构的取法也不同〔F09 §5.2 p.17〕。第三，A-膜范畴不等于 Fukaya 范畴；A-模型边界条件还包括更一般的余迷向膜，而 c.c. 膜正是这种余迷向膜；若把 A-膜范畴仅理解为拉格朗日膜，就会看不到 c.c. 膜，也就看不到通向 D-模的那一步〔F09 §5.2 pp.17–18〕。第四，图中的 $T^*\mathrm{Bun}_G^{\mathrm{stable}}$ 只是开稠密集，且 $\mathrm{Bun}_G^{\mathrm{stable}}$ 也只是 $\mathrm{Bun}_G$ 的开稠密集；这两句「dense」只表示开稠密，既不表示「相等」，也不表示模空间紧或光滑。

W08 对这条链还有一个重要的整体说明：若只用二维 sigma 模型和镜像对称，会丢掉 Hecke 算符与 Wilson/'t Hooft 线算符的物理起源；这些算符最自然地在四维规范理论中定义，Hecke 算符通过三维 Bogomolny 方程与四维线算符相联系。因此，「镜像对称给出几何 Langlands」是一个需要四维理论才能补全的物理图像，不是单纯二维几何的定理〔W08 §2–§3 pp.3–5〕。W15 则从另一个方向直接分析 Hitchin 系统：不假设 S-对偶，直接证明某些简单的 A-膜确实是 't Hooft 算符作用下的磁本征膜，并在 §7 计算 Hecke 本征值；这把 KW06 的 S-对偶预言变成一个可独立检验的几何命题〔W15 §1 p.2；W15 §2–§3 pp.2–34；W15 §4–§7 pp.34–75〕。这两条路线的关系是相互支持的物理证据，而不是一条已被数学证明的逻辑链。

F09 把图 5-5 的三条路线写成一个「等价的三角」，值得把三边逐一说明。第一边同调镜像对称是 A-膜范畴 $\mathrm{A\text{-}膜}(\mathcal M_H(G))$ 与 B-膜范畴 $\mathrm{B\text{-}膜}(Y({}^LG))$ 的等价；第二边是范畴化几何 Langlands 对应，即 B-膜范畴与 $\mathrm{D\text{-}模}(\mathrm{Bun}_G)$ 的等价；第三边是 c.c. 膜给出的 A-膜范畴到 D-模的等价，其函子为 $A\mapsto\operatorname{Hom}(\mathcal A_{cc},A)$。F09 特别说明，第三边不是镜像对称或几何 Langlands 的特例，而是一个一般性的「$X$ 上 D-模与 $T^*X$ 上 A-膜」的对应，物理上由开弦代数实现；Nadler–Zaslow 也提出过另一条数学路线。三边中任何两边的等价都蕴含第三边，但 KW06 的物理论证只对第三边给出启发式构造，第一边（同调镜像对称）与第二边（几何 Langlands）在数学上都仍是需要独立证明的大定理〔F09 §5.3 pp.18–19〕。这解释了为什么不能把「S-对偶给出镜像对称」当作「几何 Langlands 已证」：即使第一边被物理接受，第二边与第三边仍是独立的数学内容。

在这三边的物理图像中，A-膜范畴并不仅仅是拉格朗日膜的范畴。F09 指出，A-膜范畴预期包含 Fukaya 范畴，但还包含更一般的余迷向子流形配以带酉联络的向量丛；c.c. 膜就是空间填满的余迷向膜，带一个满足特殊条件的线丛，而不是平坦的拉格朗日膜。若只用「拉格朗日膜 = A-膜」的简化，就会漏掉 c.c. 膜，而 c.c. 膜正是第三边的核心对象。另一方面，B-膜范畴在 B-模型中理解为 X 上凝聚层的（导出）范畴，这在数学上已较清楚；A-膜范畴则因 Fukaya 范畴与余迷向膜的分类而较难处理。这正解释了 KW06 为什么要用 c.c. 膜而不是直接在 D-模里做：膜的语言提供了一种更「物理」、更容易显式分析的形式体系，尤其对最简单的一类膜（0-膜与纤维上的 A-膜）来说，镜像对应是惊人的简单〔F09 §5.2 pp.17–18〕。

还需要补充 Wilson/'t Hooft 线算符在这一三角中的位置。F09 在 §5.3 指出，几何 Langlands 的中心对象是附着于平坦 ${}^LG$-丛的 Hecke 特征层；在 A-膜侧，它的对应物是 't Hooft 算符作用下的本征膜，而 Wilson 函子与 Hecke 函子的作用应当与等价的三角交换。KW06 的 §9–§10 通过 't Hooft 算符的 Hecke 修改与 Bogomolny 方程，把 't Hooft 算符的物理作用翻译成仿射 Grassmannian 上的几何操作；本章没有展开这些内容，但读者应知道：图 5-5 的三角之所以与通常的几何 Langlands 猜想相连接，正是因为线上算符/膜上的函子给出了 Hecke 作用，而 Hecke 特征层是三角中 D-模一侧的对象〔F09 §5.3 pp.18–19〕。没有 Hecke 算符，图 5-5 只是两个范畴之间的偶然等价；有了 Hecke 作用与 Wilson/'t Hooft 的对应，它才成为几何 Langlands 的物理图像。

还有一个细节值得明说：为什么几何 Langlands 的一侧用 D-模，而不是直接用在 $Y({}^LG)$ 上的凝聚层？表面上看，镜像对称把 B-膜（$Y({}^LG)$ 上的凝聚层）送到 A-膜，而 A-膜再经 c.c. 膜送到 $\mathrm{Bun}_G$ 上的 D-模；如果只想得到「某个范畴的等价」，为什么不把几何 Langlands 直接陈述为 $Y({}^LG)$ 上凝聚层与 $\mathrm{Bun}_G$ 上 D-模的等价？F09 的回答是：两者虽然共享许多对象（例如支撑在稳定平坦 ${}^LG$-丛上的摩天层），但 $Y({}^LG)$ 是半稳定平坦丛的模空间，而几何 Langlands 的谱侧需要的是所有平坦丛的叠 $\mathrm{Loc}_{{}^LG}$；同样，D-模只能放在所有 $G$-丛的叠 $\mathrm{Bun}_G$ 上，而不能放在半稳定模空间上，因为 Hecke 算符会把丛带到不稳定区域〔W08 §6.1 pp.12–13；F09 §5.2 p.17〕。这就是图 5-5 中「模空间」与「叠」、以及「稳定/半稳定」与「全部」之间不能省略的差别：若忽略它，就会得到「镜像对称直接给出几何 Langlands」的过度简化，而实际上中间还要经过 c.c. 膜的构造与叠的修正。

### 5.4 数学地位、边界与后续接口

本节回答：§4–§5 中哪些结论可以作为数学定理引用，哪些只能作为物理推导或猜想，边界在哪里。结论先行：Hitchin 模空间的几何、非阿贝尔 Hodge 对应、Hitchin 可积性、谱曲线与 Prym 描述、以及已证情形下的纤维对偶，都是数学结果；从四维 S-对偶推出二维镜像等价、再推出 Hitchin 纤维上的 T-对偶与 SYZ 图像，是物理推导；同调镜像对称、SYZ 对一般 Calabi–Yau 三维流形的猜想、以及从 A-膜到 D-模再到几何 Langlands 的范畴对应，在本文所据材料中仍是猜想或物理预言，而不是已证定理〔F09 §5.2–§5.3 pp.17–19；W08 §3.1 p.5；KW06 §5 pp.69–77〕。

把这一节前的结论按类型列出：
- 数学定理（已证）：$I$ 侧稳定 Higgs 丛模空间、$J$ 侧稳定平坦 $G_{\mathbb C}$-丛模空间及其非阿贝尔 Hodge 对应（Hitchin、Corlette–Donaldson、Simpson）；Hitchin 纤维化与完全可积性（Hitchin 1987）；一般纤维为 Abel/Prym 环面及谱曲线描述（Hitchin 等）；$\mathrm{SU}(N)\leftrightarrow\mathrm{PSU}(N)$ 与 $\mathrm{U}(N)$ 的纤维对偶（Hausel–Thaddeus）、$G_2$ 的对偶（Hitchin）；以及一般半单群的谱覆盖分析（Donagi–Pantev）〔W08 §2–§3 pp.3–5；F09 §5.1 pp.15–16；KW06 §4.2–§4.3 pp.49–55；KW06 §5.5 p.77〕。
- 物理推导（非证明）：四维 S-对偶的二维约化给出 $\text{B-模型}_J(\mathcal M_H(G,C))\cong\text{A-模型}_K(\mathcal M_H({}^LG,C))$；S-对偶在 Hitchin 底上给出 $\Xi$、在纤维上给出 T-对偶；镜像对称在 Hitchin 系统中由纤维 T-对偶实现；SYZ 图像在这个特殊情形下与超凯勒几何相容〔KW06 §5.3–§5.5 pp.70–77；W08 §3 pp.4–5；F09 §5 p.15〕。
- 猜想/物理预言：同调镜像对称（Kontsevich）在 $\mathcal M_H$ 与 $\mathcal M_H({}^LG)$ 之间的精确范畴等价；把一般 Calabi–Yau 三维流形的镜像对称归结为 SYZ 纤维化的 SYZ 猜想；以及把 A-膜通过 c.c. 膜送到 D-模并由此得到几何 Langlands 的完整桥梁（KW06 的物理构造、F09 承认尚未数学严格化）〔W08 §3.1 p.5；F09 §5.2–§5.3 pp.17–19〕。

这里尤其要说明与 2024 年几何 Langlands 数学证明的关系。2024 年 Gaitsgory–Raskin 等人证明的是特征零、处处非分歧情形下的范畴化几何 Langlands 猜想（其技术路线是 D-模、Kac–Moody 局部化、Whittaker 与归纳凝聚层），它是独立的纯数学证明，不是对 KW06 的物理推导的证明，也不证明 SYZ 猜想或 Hitchin 系统的同调镜像对称。反过来，本章的物理推导也不能被用来「验证」2024 年的定理；二者在对象与结构上相互对应、相互启发，但逻辑上独立。这条边界应与 §10 的讨论合读。W15 对磁本征膜的直接分析、以及 GW21 对一般群的解析形式，都是物理侧继续深化这一图像，而不是替代数学证明〔W15 §1 p.2；GW21 §1 pp.4–5〕。

W08 还给了这条边界一个更具体的提醒：$\mathcal M_H(G,C)$ 有奇点，以它为靶的 sigma 模型并不真正良定义；完整描述必须回到四维规范理论，或回到所有丛的叠 $\mathrm{Bun}_G$ 上。另一方面，量子场论看镜像对时，不仅要看光滑流形，还要看奇点处的附加自由度、叠的自同构群，以及 $\mathcal M_H$ 的非紧端对膜无穷远行为的要求。忽略其中任何一项，都会得到「形式上的镜像对」而不是与几何 Langlands 对接的完整物理理论〔W08 §6 pp.11–13；W15 §2.1 p.3 脚注〕。

最后是给下一章的接口。§5.3 的最简镜像对——${}^LG$ 侧的 0-膜对应 $G$ 侧 Hitchin 纤维上的 A-膜（带平坦酉线丛）——正是 §6 中「线算子—本征膜」的起点：Wilson 线算子对应电本征膜，'t Hooft 线算子对应磁本征膜，S-对偶交换二者；而 c.c. 膜给出的函子 $\operatorname{Hom}(\mathcal A_{cc},\cdot)$ 则是 §7 中从 A-膜到 D-模的桥梁。下一章将把这些膜和线算子放到 $\mathcal M_H$ 的三个复结构下逐一讨论，并说明哪些类型是由 S-对偶预言的、哪些是由 W15 直接验证的、哪些仍只在物理层面成立。换句话说，本章搭好的是「舞台与词典」：$\mathcal M_H$ 的复结构、Hitchin 纤维化、对偶纤维与 S-对偶的模型字典；下一章要演的才是「演员」：膜如何在三个复结构下被分类、线算子如何作为膜范畴的函子作用、本征膜与 Hecke 修改如何给出几何 Langlands 的物理内容。把这一分工记住，可以避免在 §4–§5 就过早声称「已得到几何 Langlands」，也可以避免把后续章节中具体的膜计算误当作本章几何定义的直接推论。

W08 的历史作用也值得一句：它把 Hitchin 纤维化、T-duality 与 Langlands 对偶联系起来，并明确指出真正的出发点是四维规范理论，而不是二维 sigma 模型的镜对称；同时它把「在 $\mathrm{Bun}_G$ 叠上考虑 D-模」「Hecke 算符需要不稳定丛」「奇点使二维 sigma 模型不严格良定义」这三个困难摆上台面。W15 则直接从 Hitchin 系统出发，在没有假设 S-对偶的情况下验证最简单的磁本征膜，并计算 Hecke 本征值；GW21 则把问题推进到「解析形式」，把 Hitchin Hamiltonians 与 Hecke 算符看作作用在量子态 Hilbert 空间上的具体算符，讨论一般群的量子化与 WKB 条件〔W15 §1 p.2；W15 §2 p.3；GW21 §1 pp.4–5〕。这三条路线与 2024 年纯数学证明的关系是：它们从不同角度解释了同一组数学对象，但彼此的逻辑独立性必须保留；在物理侧，它们是相互支持的证据与计算框架；在数学侧，几何 Langlands 的证明仍是独立的代数几何/表示论工作。

为了避免把「物理图像」与「数学证明」混成一团，可以把本章涉及的主要判断分成四层，并在写作中分别用不同的措辞。第一层是数学定理（已证）：Hitchin 方程的模空间在 $I$ 下是稳定 Higgs 丛模空间、在 $J$ 下是稳定平坦 $G_{\mathbb C}$-丛模空间；非阿贝尔 Hodge 对应；Hitchin 纤维化与完全可积性；谱曲线/Prym 描述；酉群与 $G_2$ 等已证情形下的纤维对偶。第二层是物理推导：四维 S-对偶在二维给出 B-模型与 A-模型的等价；S-对偶在 Hitchin 底上给出 $\Xi$、在纤维上给出 T-对偶；镜像对称由纤维 T-对偶实现。第三层是物理预言/数学猜想：同调镜像对称的精确范畴等价；SYZ 关于一般 Calabi–Yau 三维流形的镜像对称猜想；把 A-膜通过 c.c. 膜送到 D-模并由此得到几何 Langlands 的完整桥梁。第四层是纯数学的独立定理：2024 年几何 Langlands 的证明（范围与非分歧、特征零等条件见 §10），它不依赖上述物理链条，也不是对上述物理预言的证明〔F09 §5.2–§5.3 pp.17–19；W08 §3.1 p.5；W08 §6 pp.11–13〕。

把 2024 年证明的位置说准确，需要同时避免两个方向的夸大。一个方向是「物理证明了几何 Langlands」：不对。KW06 的 S-对偶/镜像/本征膜链条是物理推导与预言，F09 明确把它与数学上的几何 Langlands 对应区分开；2024 年的证明走的是 D-模、Kac–Moody 局部化、Whittaker 与归纳凝聚层的数学路线，其结论是特征零、处处非分歧的范畴化几何 Langlands 对应。另一个方向是「几何 Langlands 的证明验证了物理推导」：也不对。数学证明与物理推导在对象和结构上相互对应，但逻辑上彼此独立；证明的成功并不使 SYZ 猜想、同调镜像对称或「本征膜 = Hecke 特征层」的物理构造自动成为数学定理。反过来，本章的物理推导也不是几何 Langlands 数学证明的一个章节。把这两句话写进正文，比在参考文献里堆砌物理与数学文献更能帮助读者判断每一句话的地位。

最后把本章没有解决、但读者应当带走的开放问题列清楚：第一，$\mathcal M_H$ 非紧，膜在无穷远处的边界条件尚需选择，不同的选择可能对应不同的数学紧化或不同的几何 Langlands 变体；第二，判别式轨迹上的奇异 Hitchin 纤维没有在 T-对偶中得到完整处理，本章的纤维对偶只在一般纤维上成立；第三，非单边群、整体形式与中心（例如 $\mathrm{SU}(N)$ 与 $\mathrm{PSU}(N)$）会带来离散磁通、gerbe 与底空间对应 $\Xi$ 的非平凡性，这些在本章只点到为止；第四，分歧与野分歧完全不在此章的讨论范围内，它们需要引入极点与 Stokes 现象，见 §11；第五，四维拓扑场论是否只是「部分拓扑」、二维 sigma 模型在奇点处如何被四维理论替代，仍是概念上的难点；第六，同调镜像对称的精确范畴等价、SYZ 对一般 Calabi–Yau 三维流形的猜想、以及从 A-膜到 D-模的构造，在数学上都还没有完成。把这些开放问题留在章末，比假装它们已经解决更符合本章「严格区分数学定理、物理推导与猜想」的目标。

## 本章小结与易错点

1. **$\varphi$ 是 1-形式，不是标量 Higgs 场。** 它取值于 $\mathrm{ad}(E)\otimes K_C$，在复结构 $I$ 下全纯；把它当成粒子物理的 Higgs 标量、进而讨论「Higgs 机制破缺规范群」，会把 Hitchin 方程与四维场论中的质量生成混为一谈〔W08 §2 p.4 注〕。$\varphi$ 之所以叫 Higgs 场，是因为 GL 扭化把部分标量场改写成了 1-形式。

2. **$\mathcal M_H$ 不是整个 $T^*\mathrm{Bun}_G$，也不紧、不光滑。** 只有丢掉稳定但底丛不稳定的高余维对象后，$\mathcal M_H$ 才同构于 $T^*\mathcal M$；D-模一侧要放在所有丛的叠 $\mathrm{Bun}_G$ 上，而不是半稳定丛的模空间上〔W15 §2.3 p.7；W08 §6.1 pp.12–13〕。把 $\mathcal M_H$ 当成 $T^*\mathrm{Bun}_G$、把 $\mathrm{Bun}_G$ 当成有限维模空间，会同时漏掉 Hecke 算符的不稳定区域与奇点。

3. **$I,J,K$ 是同一个实流形上的三个复结构，不是三个空间；$\Psi=0,\infty$ 对应的模型不是随口可换的。** $I$ 下是 Higgs 丛，$J$ 下是平坦 $G_{\mathbb C}$ 丛；$\Psi=\infty$ 给出复结构 $J$ 中的 B-模型，$\Psi=0$ 给出以辛形式 $\omega_K$ 定义的 A-模型。$A_K$ 不是「复结构 $K$ 中的 B-模型」；$K$ 与 $J$ 互换是 S-对偶在复结构标签上的结果，不能写成 $J$ 内自对偶〔KW06 §5.1 p.58；KW06 §5.3 pp.70–71〕。

4. **S-对偶公式的群取向要小心。** KW06 写的是 $\text{B-模型}_J(\mathcal M_H(G,C))\cong\text{A-模型}_K(\mathcal M_H({}^LG,C))$；W08/F09 常写成 $\text{B-模型}_J(\mathcal M_H({}^LG,C))\cong\text{A-模型}_K(\mathcal M_H(G,C))$。两者只差 $G\leftrightarrow{}^LG$ 的重命名，不是矛盾；但引用时必须连同侧别与复结构标签一起写清，不能只写「B 与 A 互为镜像」而省掉群和复结构。

5. **纤维对偶是数学结果（在已证情形），SYZ 猜想与同调镜像对称是另一层。** Hitchin 纤维的 Poincaré 对偶、$\mathrm{SU}(N)\leftrightarrow\mathrm{PSU}(N)$ 与 $G_2$ 的已证结果，不能自动推出两个二维拓扑场论的等价；SYZ 对 Calabi–Yau 三维流形的猜想也未因此被证明。$\mathcal M_H$ 是超凯勒、复维为偶数的空间，一般不是复维 3 的 Calabi–Yau 三维流形；图 5-2 的「特殊拉格朗日纤维化」是超凯勒几何中的特殊情形，不能当成一般 SYZ 猜想的证明〔W08 §3 p.4；KW06 §5.5 pp.76–77〕。

6. **奇点来自可约解/严格半稳定对象，不是「不稳定 Higgs 丛」。** 不稳定对象在 GIT 商中已被删去，不是 $\mathcal M_H$ 的点；进入模空间边缘的是稳定子非平凡的严格半稳定、可约对象。图 4-6 的斜率公式分母写错为 $\operatorname{rank}(L)$，正确应为 $\operatorname{rank}(E)$；这类图面简写不能直接当公式用〔KW06 §4.2 pp.49–50〕。

7. **不要忽略 $B$-场与 $\tau$。** 二维有效理论的度规是 $\operatorname{Im}\tau$ 倍自然度规，$B$-场是 $-(\operatorname{Re}\tau)\omega_I$；A-模型依赖复化 Kähler 类 $[B+i\omega]$，膜的条件还涉及 $B$ 的所有 Hodge 分量。把 S-对偶只理解为 $\tau\mapsto-1/\tau$、或把 A/B 模型的差别只理解为「换一个复结构」，都会漏掉 $\tau$ 与 $B$-场在镜像对应中的作用〔KW06 §4.1 pp.47–48；KW06 §5.2 pp.67–69〕。

8. **物理预言不等于数学定理。** KW06 的 S-对偶—镜像—本征膜链条是物理推导与预言；W08 的镜像对称图像、F09 的同调镜像对称与范畴化叙述仍是物理/数学预期；2024 年几何 Langlands 的数学证明是另一条独立路线，既不能反证也不能替代本章的物理推导。写作与引用时要把「已证、物理推导、猜想」分清，不能写「物理证明了几何 Langlands」〔F09 §5.2–§5.3 pp.17–19；W08 §6 pp.11–13〕。

## 本章关键断言核对表

| 断言 | 出处简称/节/页 | 类型 |
|---|---|---|
| 四维扭化 $\mathcal N=4$ 理论在 $\Sigma\times C$ 上紧化，低能有效理论是 $\Sigma$ 上靶为 $\mathcal M_H(G,C)$ 的二维 sigma 模型；只在 $\mathcal M_H$ 一般点有效 | 〔KW06 §4 pp.38–39；W15 §2.1 pp.2–4〕 | 物理推导 |
| Hitchin 方程 $F-\varphi\wedge\varphi=0$、$D\varphi=D\star\varphi=0$；$\varphi$ 是取值于 $\mathrm{ad}(E)$ 的 1-形式；$\mathcal A=A+i\varphi$ 平坦 | 〔KW06 §4 p.38；W08 §2 pp.2–3；W15 §2.2 p.4〕 | 数学定理（方程定义/等价性） |
| $\mathcal M_H$ 的复维为 $(2g-2)\dim G$，复结构 $I$ 下为稳定 Higgs 丛模空间、$J$ 下为稳定平坦 $G_{\mathbb C}$ 丛模空间 | 〔KW06 §4.2 pp.49–51；W08 §2 p.3；W15 §2.2 pp.5–7〕 | 数学定理 |
| 二维 $(4,4)$ 模型的三个复结构 $I,J,K$ 与 $\mathbb{CP}^1_h$ 族；超凯勒商 $\mathcal M_H=\mathcal W/\!/\!/\mathcal G$ | 〔KW06 §4.1 pp.40–45〕 | 数学定理（HKLR 超凯勒商） |
| $I$/$J$ 稳定性判据；严格半稳定对象给出奇点，不稳定对象被删去；稳定部分非阿贝尔 Hodge 微分同胚 | 〔KW06 §4.2 pp.49–50；W08 §2 p.3〕 | 数学定理 |
| $\mathcal M_H$ 不等于整个 $T^*\mathrm{Bun}_G$；$T^*\mathrm{Bun}_G$ 只是丢掉高余维对象后的开稠密集；非紧且有奇点 | 〔W15 §2.3 p.7；KW06 §4.3 p.52；W08 §6 pp.11–12〕 | 数学定理 |
| Hitchin 纤维化 $\pi:\mathcal M_H\to\mathcal B$，$\dim\mathcal B=(g-1)\dim G=\frac12\dim\mathcal M_H$；一般纤维是紧复环面并 Lagrange；完全可积 | 〔KW06 §4.3 pp.52–55；W15 §2.4–§2.5 pp.7–9；W08 §3 p.4〕 | 数学定理 |
| $\mathrm{SU}(N)$ 谱曲线亏格 $g_D=g_C+(N^2-1)(g_C-1)$；一般纤维为 Prym $\operatorname{Nm}^{-1}(\mathcal O)$；$\mathrm{PSU}(N)$ 对应 $\mathrm{Jac}(D)/\mathrm{Jac}(C)$ | 〔W15 §2.6.1 p.10；W15 §2.6.2–§2.6.6 pp.13–18；F09 §5.1 p.16〕 | 数学定理 |
| $G$ 与 ${}^LG$ 的 Hitchin 底空间通过 Chevalley 等式与不变型识别；一般纤维互为对偶复环面（酉群、$G_2$ 已证；一般半单有谱覆盖分析） | 〔F09 §5.1 pp.15–16；W15 §3 p.22；W15 §3.2 pp.25–26；KW06 §5.5 p.77〕 | 数学定理（已证情形） |
| 四维 S-对偶给出 $\Psi\mapsto-1/(n_g\Psi)$，从而使 $\text{B-模型}_J(\mathcal M_H(G))\cong\text{A-模型}_K(\mathcal M_H({}^LG))$ | 〔KW06 §5.3 pp.70–71；W08 §3 pp.4–5；F09 §5 p.15〕 | 物理推导 |
| 复合超凯勒旋转 $I:\varphi\mapsto i\varphi$ 可把 $K$ 转回 $J$，得到同一 $J$ 下的镜像对；$I$ 移出四维 TQFT 族 | 〔KW06 §5.3 pp.70–71〕 | 物理推导（附数学说明） |
| S-对偶在 Hitchin 底上作用（单边群为恒等），在一般纤维上作 T-对偶；SYZ 图像 | 〔KW06 §5.4–§5.5 pp.71–76；W08 §3 p.4〕 | 物理推导 |
| 同调镜像对称：A-膜范畴与 B-膜范畴等价；0-膜对应到对偶纤维上的 A-膜 | 〔F09 §5.2–§5.3 pp.17–19；W08 §3.1 p.5〕 | 猜想 |
| 几何 Langlands 的 D-模应放在 $\mathrm{Bun}_G$ 叠上；c.c. 膜给出 A-膜到 D-模的函子，但该构造尚未数学严格化 | 〔W08 §6.1 pp.12–13；F09 §5.2–§5.3 pp.17–19〕 | 物理推导 |

