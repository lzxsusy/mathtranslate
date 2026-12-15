## §9 量子 Langlands、六维起源与边界条件

本章回答三个彼此衔接的问题：第一，Kapustin–Witten 的构造为什么不能只停在典范参数 $\Psi=0$ 与 $\Psi=\infty$ 这两个端点，离开端点后物理上还剩什么、数学上又对应什么；第二，四维 $\mathcal N=4$ 超杨–米尔斯理论的 S-对偶与几何 Langlands 对应，能否从六维 $(2,0)$ 型超共形场论得到统一的物理说明；第三，四维半 BPS 边界条件及其 S-对偶，如何与曲线 $C$ 上的膜、D-模、共形块和顶点代数接上。

结论先行：在物理层面，Kapustin–Witten 的 GL 扭化给出的是以 $\Psi\in\mathbb{CP}^1$ 标记的一整族四维拓扑场论，$\Psi=0$ 与 $\Psi=\infty$ 只是其中两个端点；离开端点会得到一类以复参数扭化的 D-模对偶，即量子几何 Langlands（qGL）。Kapustin 2008 从四维规范理论推导出其中一条纯虚量子参数的切片，并给出分歧版本，但这是一条物理论证，不是一般 qGL 的数学证明。六维 $(2,0)$ 理论在 $T^2$ 上紧化，可以把四维 S-对偶实现为环面模群在复结构上的作用；Witten 2009 用这条线索把四维电磁对偶、二维镜像与几何 Langlands 串成一条物理图像，但六维理论本身没有已知的拉氏量，几何 Langlands 也不是这条图像的逻辑推论。Gaiotto–Witten 2008 与 Gaiotto 2016 则把四维半 BPS 边界条件及其 S-对偶变成几何 Langlands 中 Hecke 特征层/本征膜的物理候选；Frenkel–Gaiotto 2020 与 Gaiotto 2021 把这些边界条件的接合处出现的顶点代数及其共形块，组织成 qGL 的物理构造，但其中的核心陈述大多仍是物理推导或明确标出的猜想。

### 9.1 为什么要离开 $\Psi=0,\infty$：GL 扭化族与量子参数

本节回答：典范参数 $\Psi$ 在 Kapustin–Witten 构造中到底标记什么，为什么一般 $\Psi$ 不是端点情形的简单重复，以及量子 Langlands 的「量子参数」与 $\Psi$、$\tau$、$\hbar$ 之间是什么关系。结论先行：$\Psi$ 是四维 GL 扭化拓扑场论族的坐标，标准几何 Langlands 只比较 $\Psi=\infty$ 与 $\Psi=0$ 两个端点理论；对一般 $\Psi$，扭化后的二维理论、其上的膜范畴以及曲线的 D-模范畴都以一种依赖 $\Psi$ 的方式被扭化，这正是 qGL 的物理来源。但「$\Psi$ 一般」与「D-模的量子参数 $q$ 一般」不是同一句话：前者是四维场论的参数，后者是 $\operatorname{Bun}_G$ 上 D-模的扭化参数；两者只在特定构造和特定截面上有可核的等式。

回顾典范参数的定义。四维 $\mathcal N=4$ 超杨–米尔斯理论有复耦合
$$
\tau=\frac{\theta}{2\pi}+\frac{4\pi i}{e^2},
$$
以及 GL 扭化参数 $t\in\mathbb{C}\cup\{\infty\}$，最一般的 BRST 算符是 $Q_t=Q_\ell+tQ_r$。Kapustin 与 Witten 证明，在 $Q_t$ 的上同调中，理论的可观测量实际上只通过组合
$$
\Psi=\frac{\tau+\bar\tau}{2}+\frac{\tau-\bar\tau}{2}\frac{t-t^{-1}}{t+t^{-1}}
\qquad\text{〔KW06 §3.5 (3.50) p.35〕}
$$
依赖参数，他们称 $\Psi$ 为典范参数。在这个意义下，$(t,\tau)$ 并不是两个真正独立的连续参数：作用量可以写成 $I=\delta_t V+\frac{i\Psi}{4\pi}\int_M\operatorname{Tr}F\wedge F$，在 $\delta_t$-上同调层面只剩 $\Psi$；把超荷重新标度后，连 $\delta_t$ 定义中的 $t$-依赖也能去掉〔KW06 §3.5 pp.35–37〕。S-对偶在 $\Psi$ 上的作用就是 $\mathrm{SL}(2,\mathbb{Z})$ 的 Möbius 变换：$T:\Psi\mapsto\Psi+1$，$S:\Psi\mapsto-1/(n_g\Psi)$，其中 $n_g$ 是 $G$ 的 lacing 数，对单边（simply-laced）群为 $1$，对 $B_n,C_n,F_4$ 为 $2$，对 $G_2$ 为 $3$〔KW06 §3.5 p.37；KW06 §2.2 pp.11–12〕。因此 $\Psi$ 的取值覆盖整个 $\mathbb{CP}^1$，而 $\tau$ 始终在复上半平面；把二者混同会立刻导致对 $S$-作用的错误理解。

在这个语言里，标准（非量子）几何 Langlands 对应处于特殊的端点：基本陈述比较的是 $\Psi=\infty$ 与 $\Psi=0$ 这两个四维拓扑场论，$S$-对偶把二者互换，无论 $n_g$ 取值如何〔KW06 §2 p.13〕。这两个端点之所以特殊，是因为在端点处二维约化后的理论分别能用熟悉的 B-模型与 A-模型来理解，膜范畴也分别与 $\operatorname{Loc}_{{}^LG}$ 上的凝聚层和 $\operatorname{Bun}_G$ 上的 D-模相联系。离开端点之后，四维理论仍然是拓扑场论——$Q_t$-上同调的意义上它仍然只依赖 $\Psi$——但它不再是那两个端点模型的简单插值：θ 角与 B-场连续变化，紧化后的二维理论仍然是一族扭化后的二维拓扑场论，只是可用的膜、线算子以及 D-模的扭化方式随 $\Psi$ 改变。Kapustin–Witten 自己明确指出，离开 $\Psi=0,\infty$ 所得到的正是几何 Langlands 的一个推广；他们特别关注有理数 $\Psi$，因为这时四维理论中存在有趣的线算子，而且完整的 $S$-对偶群 $T:\Psi\mapsto\Psi+1$、$S:\Psi\mapsto-1/(n_g\Psi)$ 会把有理 $\Psi$ 映到有理 $\Psi$；他们还构造了推广的典范余各向同性膜与相应的扭化微分算子〔KW06 §11.3 pp.201–202〕。这段目录式的话本身已经是物理推导：它没有证明这个推广就是数学上的 qGL，但明确给出了「为什么不能只取两端点」的物理理由。几何 Langlands 的 qGL 猜想所要求的，正是这种依赖一个复扭化参数的 D-模范畴之间的等价。

Kapustin 2008 的文章把这个物理推广写成了更具体的 qGL 陈述。他在 $\operatorname{Bun}_G(C)$ 上取一个线丛 $\mathcal L_0$，其第一陈类生成 $\operatorname{Bun}_G(C)$ 的二阶上同调（对 $G=\mathrm{SU}(N)$ 就是行列式线丛），并考虑 $\mathcal L_0^{\,q-h^\vee}$ 上的全纯微分算子代数，其中 $h^\vee$ 是 $G$ 的对偶 Coxeter 数。$q=0$ 并不对应未扭化的 D-模，而是对应临界扭化 $\mathcal L_0^{-h^\vee}$。qGL 猜想断言：当一对 Langlands 对偶群的扭化参数满足
$$
{}^L q=-\frac{1}{n_g q}
\qquad\text{〔K08QGL §1 (1) p.2〕}
$$
时，$\operatorname{Bun}_G(C)$ 与 $\operatorname{Bun}_{{}^LG}(C)$ 上的扭化 D-模导出范畴等价。Kapustin 指出，若把 $q$ 解释为「普朗克常数的倒数」，则一侧的经典极限 $q\to\infty$ 对偶于另一侧的「超量子」极限 ${}^L q\to0$；在这个极限下 qGL 退化为经典几何 Langlands〔K08QGL §1 p.2〕。这一句是整个物理解读的核心：这里所谓的「量子」，指的是 D-模的扭化参数偏离经典值，而不是四维理论中加了 $\hbar$ 的普通量子修正。K08QGL 还指出，在旧的推导中 $q$ 自然取实值：由 Kapustin–Witten 的 A-膜范畴与扭化 D-模范畴的对应，$q=\theta/2\pi$，而 θ 与规范理论的普朗克常数无关；新推导改取 $t=0$，即纯左手扭化，这时在 $\theta=0$ 下得到的 $q=\bar\tau=-i\operatorname{Im}\tau$ 是纯虚数，其虚部正是四维规范理论普朗克常数的倒数〔K08QGL §1 pp.2–3〕。因此 K08QGL 的贡献不是「证明 qGL」，而是用另一条物理构造把 qGL 的复参数 $q$ 落实在一个纯虚切片上，并把它与 $\operatorname{Bun}_G$ 上平坦联络模空间的量子化联系起来。

这里必须把几个容易混淆的参数分开。第一，$\Psi$ 是四维 GL 扭化场的典范参数，控制的是四维拓扑场论及其二维约化；$q$ 是 $\operatorname{Bun}_G$ 上 D-模的扭化参数，控制的是自守侧范畴。第二，$\tau$ 是四维规范耦合；在 $t=0$ 且 $\theta=0$ 的特殊截面上，由 $\Psi$ 的定义直接得 $\Psi=\bar\tau=-i\operatorname{Im}\tau$，而 K08QGL 在这个截面上得到 $q=\bar\tau$，所以此时数值上 $q=\Psi$；但这不是对一般 $(t,\theta)$ 成立的关系。在 $t=1$ 的截面上 $\Psi=\operatorname{Re}\tau=\theta/(2\pi)$，与 K08QGL 中旧推导的 $q=\theta/2\pi$ 相符；而在 $t=\pm i$ 时 $\Psi=\infty$，与 $\theta$ 无关〔KW06 §3.5 pp.35–36〕。第三，K08QGL 的 $q$ 是线性的扭化参数，而 Frenkel–Gaiotto 2020 用 $\kappa$ 作线性扭化/能级参数，同时用 $q=e^{\pi i/\kappa}$ 作为量子群参数；两个 $q$ 不是同一个对象〔FG20 §1 p.2；FG20 §3 p.22〕。第四，二维 A-模型的普朗克常数 $\hbar$ 与 $\operatorname{Im}\tau$ 成反比（K08QGL 说 $\operatorname{Im}\tau$ 扮演普朗克常数倒数），它也不是 $\Psi$ 或 $\kappa$。把这几项混为一谈，是阅读 qGL 文献最常见的错误。

| 参数 | 出处与含义 | 主要作用 | 易混点 |
|---|---|---|---|
| $\Psi$ | KW06 典范参数，取值 $\mathbb{CP}^1$ | 标记四维 GL 扭化 TQFT 族；端点 $0,\infty$ 对应标准 GL | 不是 $\tau$，也不是 D-模扭化参数；$t=\pm i$ 时为 $\infty$ |
| $\tau$ | 四维复耦合 $\theta/2\pi+4\pi i/e^2$，上半平面 | 规范耦合；$S$-对偶 $\tau\mapsto-1/(n_g\tau)$ | 不能取 $\infty$；与 $\Psi$ 由 $t$ 联系 |
| $t$ | GL 扭化参数，$Q_t=Q_\ell+tQ_r$ | 选择超荷；$t=i$ 给通常 GL 扭化，$t=0$ 给纯左手扭化 | 与 $q$ 无直接等同；$t=0$ 时无 Wilson/'t Hooft 线 |
| $q$（K08QGL） | $\operatorname{Bun}_G$ 上 $\mathcal L_0^{q-h^\vee}$ 的线性扭化参数 | qGL 参数；$q\to\infty$ 为经典极限；$q=0$ 为临界扭化 | 与 FG20 的 $q=e^{\pi i/\kappa}$ 不同；一般不与 $\Psi$ 等同 |
| $\kappa$（FG20） | 扭化 D-模/仿射 Kac–Moody 能级参数 | qGL 参数；普通 GL 对应 $\kappa\to0$ | 有理 $\kappa$ 需要额外修正；不是 $\Psi$ |
| $\hbar$ | 二维 A-模型普朗克常数 | 与 $\operatorname{Im}\tau$ 成反比；$q$ 可视为其倒数（K08） | 不是四维规范耦合的量子修正参数 |

从数学侧看，qGL 的参数为什么必须是复数，也可从 D-模的扭化线丛直接看出：$\mathcal L_0^{\,q-h^\vee}$ 中的 $q$ 本来是复参数，$q=0$ 对应临界扭化而不是未扭化 D-模，$q\to\infty$ 的极限被解释为经典几何 Langlands。K08QGL 的旧推导只给出实切片 $q=\theta/(2\pi)$，新推导只给出纯虚切片 $q=-i\operatorname{Im}\tau$（$\theta=0$）；这两条切片都不覆盖整个复 $q$ 平面。因此从物理上「推出 qGL」时，严格说只推出了某些实/纯虚参数下的对应；要把它们拼成一般复 $q$ 的陈述，需要额外的解析延拓或另一套构造。Frenkel–Gaiotto 在数学侧的表述是：qGL 猜想期望对无理 $\kappa$ 成立，而有理 $\kappa$ 可能需要修改范畴，阿贝尔群情形已有严格结果〔FG20 §1 p.2 及脚注 1〕。把 K08QGL 的纯虚切片当作「一般 qGL 已由物理证明」，正是把特殊切片误当成全参数空间的典型例子。

一个最小但信息量很大的检验是 $U(1)$ 情形。FG20 在 §7 详细分析了四维 $\mathcal N=4$ 的 $U(1)$ 规范理论：在阿贝尔情形 Nahm 型与 Dirichlet 型边界条件重合，只有一族边界条件 $N_{p,q}$；与基本边界条件 $N_{1,0}$ 相联系的边界线缺陷范畴是 $\mathrm{KL}_\kappa(U(1))$，其不可约对象为整数电荷的线 $L_n$，融合为 $L_n\otimes L_m\simeq L_{n+m}$，拓扑自旋为 $e^{\pi i n^2/\kappa}$；由于 $S,T$ 生成元会把 $\kappa$ 作分式线性变换，自旋只在相差整数倍 $\pi$ 的意义下定义，作者因此把它称为「spin-ribbon」范畴〔FG20 §7.1 pp.56–57〕。

最基本的接合 $N_{0,1}\to N_{1,0}$ 支撑 $\hat{\mathfrak u}(1)$ Kac–Moody 代数（在阿贝尔情形它等于自己的 $W$-代数），顶点算符的共形维数为 $\Delta^{\mathfrak u(1)}_{m,n}(\kappa)=n^2/(2\kappa)+nm+m^2\kappa/2$；把这些接合复合起来会出现自由费米子顶点代数，而为了让其共形块有定义，必须选择 $K^{1/2}$，也就是曲线 $X$ 上的自旋结构〔FG20 §7.2 pp.57–58〕。这段计算之所以重要，不是因为它证明了非阿贝尔 qGL，而是因为它把「边界条件—接合—顶点代数—共形块—自旋结构」这条链在一个可完全手算的例子中走通了，并且显示了自旋结构、gerbe 与线性扭化参数之间的微妙关系；在 $SU(2)$ 情形，作者进一步分析 $D_{p,q}$、$N_{p,q}$ 边界条件、Weyl/W-algebra、Verlinde 型融合规则与 $Z_2$ gerbe，得到的是一套与 U(1) 类似但结构更丰富的检验〔FG20 §8 pp.64–75〕。

还应该补充一层数学现状：与 qGL 相关的某些局部/范畴等价已经有严格结果，另一些仍是猜想。FG20 在讨论对偶边界条件时指出，Kazhdan–Lusztig 范畴 $\mathrm{KL}_\kappa(G)$ 与 Whittaker 范畴 $\mathrm{Whit}_{1/(m\kappa)}({}^LG)$ 的等价（对无理 $\kappa$）本质上是 Gaitsgory–Lurie 的一个猜想，Gaitsgory 对无理 $\kappa$ 证明了它；这个结果涉及的是局部/范畴层面的 Whittaker 等价，而不是全局 $\operatorname{Bun}_G$ 上的 qGL 等价〔FG20 §3 p.22〕。阿贝尔情形 $G=U(1)$ 的 qGL 对偶则有已知的严格结果〔FG20 §1 p.2 脚注 1〕。因此，qGL 的数学现状是「部分情形/局部层面已证，一般全局陈述仍是猜想」，而不是「完全未证」或「已全部证明」；同样，2024 年 GLC 定理处理的是 $\kappa\to0$ 的普通几何 Langlands，而不是一般 $\kappa$ 的 qGL。把「Whittaker/Kazhdan–Lusztig 等价已证」和「qGL 一般情形已证」区分开，是准确理解量子 Langlands 数学地位的关键。

在数学地位上，必须说清楚：「qGL 对偶」本身在一般情形下是一个猜想，而不是 2024 年已经证明的定理。Frenkel–Gaiotto 在 2020 年的综述开篇就把它写成「D-模导出范畴之间的猜测性等价」，并说它被期望对无理 $\kappa$ 成立，而有理 $\kappa$ 可能需要修正范畴；阿贝尔群情形有已知的严格结果〔FG20 §1 p.2 及脚注 1〕。K08QGL 的推导、KW06 的 GL 扭化族、以及后来从边界条件/顶点代数给出的构造，都是物理层面的论证或数学层面的构造，不是对一般 qGL 的证明。另一方面，这并不意味着这些物理推导没有价值：它们给出了 qGL 的机制、参数关系和一系列应当成立的对象对应；Frenkel–Gaiotto 在 U(1) 与 SU(2) 例子中把这些构造逐项实现，Gaiotto 2021 在亏格零情形给出了显式的顶点代数核，这些都是可核的数学/物理工作，但仍不等于一般 qGL 定理。本章后文将把「已知的严格结果」「物理论证」「明确猜想」分开陈述。

K08QGL 的技术核心还可以再展开一层，因为它直接显示了物理推导如何与「形变量子化/非交换代数」接轨。在 $t=0$ 的情形，Kapustin 把 A-膜范畴与平坦 $G_{\mathbb C}$-联络模空间 $\mathcal M_{\mathrm{flat}}(G_{\mathbb C},C)$ 的 B-模型/非交换代数联系起来：取复结构 $I$ 中的 A-膜，这时 $\mathcal M_H(G,C)$ 等同于 $C$ 上 Higgs 丛的模空间；在 $\operatorname{Re}\tau=0$ 时，存在一个由秩一线丛定义的「特异余各向同性（d.c.）A-膜」，其曲率为 $F=\operatorname{Im}\tau\,\Omega_K$，其中 $\Omega_K$ 是不依赖 $C$ 复结构的辛形式；d.c. 膜的边界可观测量是 $\mathcal M_H$ 在复结构 $J=\Omega_I^{-1}\Omega_K$ 下的全纯函数，而在这个复结构下 $\mathcal M_H$ 等同于平坦 $G_{\mathbb C}$-联络的模空间〔K08QGL §4 pp.7–8〕。边界可观测量的代数结构是非交换的，是一阶近似为
$$
[f,g]=-i(\operatorname{Im}\tau)^{-1}\Omega_J^{-1}(df,dg)+O((\operatorname{Im}\tau)^{-2})
$$
的量子化；$\operatorname{Im}\tau$ 扮演普朗克常数倒数的角色，这与前文「$q$ 是普朗克常数倒数」的说法一致〔K08QGL §4 pp.7–8〕。若 $\operatorname{Re}\tau=n\in\mathbb Z$，还可以把 d.c. 膜扭曲成曲率为 $F=\operatorname{Im}\tau\,\Omega_K+\operatorname{Re}\tau\,\Omega_I$ 的膜；对一般的 $\operatorname{Re}\tau$，秩一膜不存在，但有理 $\operatorname{Re}\tau$ 时可以用高秩向量丛构造 Azumaya 代数，其模范畴只依赖 $\operatorname{Re}\tau$ 决定的 Morita 类〔K08QGL §4 pp.8–9〕。这一段的技术细节说明：K08QGL 的物理推导实际上是在论证「A-膜范畴 ↔ 非交换 B-膜范畴 ↔ 扭化 D-模范畴」的等价，而这个等价本身依赖膜量子化、非交换几何与 $\mathcal M_H$ 的复结构识别；它不是单纯写下 $q\leftrightarrow-1/(n_gq)$ 的形式关系。

随后在 §5，Kapustin 把平坦联络模空间写成 $\operatorname{Bun}_G$ 上的扭化余切丛，并把 d.c. 膜的可观测量层识别为 $K^{1/2}\otimes\mathcal L_0^{-i\operatorname{Im}\tau}=\mathcal L_0^{-h^\vee-i\operatorname{Im}\tau}$ 上的全纯微分算子层，从而得到 $q=-i\operatorname{Im}\tau$ 的结论〔K08QGL §5 pp.10–12〕。这里出现的 $K^{1/2}$ 修正与 $\mathcal L_0^{-h^\vee}$ 的识别，是物理推导中两个容易被简化的技术点；K08QGL 的译注也指出，$K^{1/2}\cong\mathcal L_0^{-h^\vee}$ 这一步原文没有给出推导，是按标准事实补注的。

最后，§6.3 把曲面算符插入后得到抛物 Higgs 丛模空间，S-对偶作用在参数 $(\alpha,\eta)$ 上为 $(\alpha,\eta)\mapsto(\eta,-\alpha)$，并由此写出带分歧的 qGL 关系 $\operatorname{Im}{}^L\tau=1/(n_g\operatorname{Im}\tau)$〔K08QGL §6.3 pp.14–16〕。这些推导的物理图像很清晰，但每一步都依赖尚未严格化的膜范畴/量子化假设；它们是理解 qGL 的物理必读材料，却不是数学证明。

### 9.2 六维 $(2,0)$ 起源：S-对偶的几何化

本节回答：四维 $\mathcal N=4$ 的 S-对偶为什么可以从六维理论在 $T^2$ 上的紧化来理解，这种理解在几何 Langlands 的物理图像中占什么位置，以及它能否被当作几何 Langlands 的证明。结论先行：Witten 2009 给出的是一条物理起源链——六维 $(2,0)$ 型超共形场论紧化在 $T^2$ 上给四维 $\mathcal N=4$，$T^2$ 的模群实现四维 S-对偶；四维 S-对偶再经紧化与扭化联系到二维镜像和几何 Langlands〔W09-6D §1 pp.1–4；W09-6D §4 pp.9–15〕。这条链条把 S-对偶的「为什么」讲清楚了，但它假定了六维理论的存在（该理论本身没有已知的拉氏量），也没有从六维直接构造 Hecke 特征层或证明范畴等价；因此它是物理图像，不是数学定理。

先把六维的来源说清楚。对每个单边李群 $G$，存在一个六维超共形场论，其低能描述与「$G$ 型 gerbe」有关；它是 M5 膜的世界体理论，超对称代数是 $(2,0)$ 型（W09-6D 原文按自己的约定写作 $(0,2)$，指同一个六维理论；本文统一写 $(2,0)$ 并在引用时保留原文记号）。它没有已知的拉氏量，存在性来自弦论/M 理论，例如 IIB 型弦论在 ADE 奇点附近或 M 理论中的 M5 膜〔W09-6D §4 pp.9–10〕。把其中一个方向紧化成半径为 $R$ 的圆，长波下得到五维 $G$ 规范理论，五维作用量系数正比于 $1/R$；再把五维理论的一个空间方向紧化成半径 $S$ 的圆，得到四维 $\mathcal N=4$ 超杨–米尔斯理论，其复耦合为 $\tau=iR/S$（或 $iS/R$，取决于两个圆的角色）〔W09-6D §4 pp.9–11〕。在这种语言下，交换 $R$ 与 $S$ 就是交换 $T^2=M_4\times S^1\times S_e^1$ 的两个周期；在四维理论中这正是 $\tau\mapsto-1/\tau$ 的 S-变换。对非单边群，还需要用外自同构把 $S^1$ 的边界条件作扭化，才能得到正确的 Langlands 对偶群；这一点 W09-6D 在 §4.1 与 §5.5.3 中明确处理〔W09-6D §4.1 pp.11–15；W09-6D §5.5.3 pp.26–27〕。

更具体地说，六维理论在一般的六维流形 $M_6$ 上没有普通意义上的「单一配分函数」：由于自对偶三形式场的量子化，理论的配分函数取值于一个共形块空间（一个向量空间）中的向量，而不是一个数〔W09-6D §4.1 pp.12–13〕。Witten 用这点解释六维理论为什么能统一 S-对偶与镜像：取 $M_6=M_5\times S^1$，按 $H^3(M_6,\mathbb{Z})=H^2(M_5,\mathbb{Z})\oplus H^3(M_5,\mathbb{Z})$ 分解，共形块空间有由 $H^2(M_5,\mathbb{Z})$ 标记的一组基；四维规范理论中对应的是按第二陈类/特征类 $a\in H^2(M_4,\mathbb{Z})$ 求和的 partition function $Z_a$。当 $M_6=M_4\times S^1\times S_e^1$ 时，交换两个圆会把 $A=H^2(M_4)\otimes H^1(S^1)$ 与 $B=H^2(M_4)\otimes H^1(S_e^1)$ 互换，两组基之间的关系是 Fourier 变换
$$
\tilde\psi_b=C\sum_{a\in H^2(M_4,\mathbb{Z})}e^{2\pi i(a,b)}\psi_a
\qquad\text{〔W09-6D §4.1 (4.11) p.14〕},
$$
在四维理论中就是 $Z_b(-1/\tau)=C\sum_a e^{2\pi i(b,a)}Z_a(\tau)$〔W09-6D §4.1 (4.12) p.14〕。因此，六维中的 S-对偶表现为共形块基的离散 Fourier 变换；这与二维共形场论中「S-变换是模变换」的图像一致。这个推导是物理的：它假定六维 $(2,0)$ 理论存在，并在低能下可以用五维/四维规范理论描述；它没有从第一性原理构造六维理论，也没有给出共形块的严格数学定义。

六维情形还给「什么是量子场论」出了一个原则性的问题。Witten 在文章开头把 $d$ 维量子场论的输出分为三层：闭 $d$ 维流形给配分函数（一个数），闭 $(d-1)$ 维流形给态空间（一个向量空间），带边流形给态向量，而 $(d-2)$ 维流形给范畴（在二维情形就是边界条件范畴）〔W09-6D §1 pp.1–2〕。通常的 TQFT 公理要求闭流形给一个数；但六维 $(2,0)$ 理论由于自对偶三形式场，在闭六维流形上给的是共形块空间中的一个向量，而不是数；对 $G\neq E_8$ 的情形，这个空间维数大于 $1$，因此严格说它只满足「部分 TQFT」的公理〔W09-6D §4.1 pp.12–14〕。这不是一个可以忽略的细节：它意味着六维理论不能简单地被当作一个「给数的 TQFT」，而必须把共形块、Heisenberg 群扩张与边界条件一起纳入定义；Witten 的处理方式是把这些数据作为理论的一部分接受下来，而不是试图把它改造成一个标准的 TQFT。

类似地，四维 GL 扭化理论由于模空间非紧，也只能得到部分 TQFT；GW21 在脚注中也明确指出，膜与态空间可以定义，但四维配分函数能否对一般四维流形严格定义并不清楚，而且不同的渐近行为会给出 Betti、de Rham 等不同版本〔GW21 §1 p.4 脚注〕。理解这一点，有助于明白为什么几何 Langlands 的物理推导常常以「范畴/边界条件」而不是「配分函数」为出发点：在非紧与自对偶的情形，范畴与态空间比配分函数更基本、也更容易严格定义。

在阿贝尔情形，这一图像可以写得很具体：六维理论是自对偶三形式 $H$ 的量子理论，作用量形如 $\int H\wedge\star H$ 在自对偶约束下退化，物理上把 $H$ 看作 $U(1)$ gerbe 的曲率，量子化需要固定五维流形上 gerbe 的拓扑类再在自对偶约束下量子化〔W09-6D §3 pp.7–8〕。对 $U(1)$，四维电磁对偶可以直接从六维的自对偶三形式理论约化得到；Witten 强调，关键不在于某个经典拉氏量的对称性，而在于六维理论的量子定义中 $SL(2,\mathbb{Z})$ 作为 $T^2$ 的模群几何地作用〔W09-6D §3 pp.8–9；W09-6D §4 pp.9–10〕。非阿贝尔情形则要借助 M 理论：六维 $(2,0)$ 理论是 M5 膜的世界体理论，按 ADE 分类；它没有可用的经典拉氏量，存在性与低能性质主要来自弦论/M 理论的证据〔W09-6D §4 pp.9–10〕。

读者不要把这里的 M5 膜与四维边界条件构造中的 NS5/D5 膜混为一谈：在 GW08B 的膜工程里，D3 膜止于 NS5 膜或 D5 膜，是构造四维半 BPS 边界条件的具体方式〔GW08B §1 pp.3–4；GW08B §2.1 pp.7–10〕；这些五维膜是十维弦论中的对象，不是六维 $(2,0)$ 理论的「体理论」。六维 $(2,0)$ 理论本身是 M5 膜的世界体理论；NS5 膜在物理上与六维理论有亲缘关系（例如 IIA 型弦论的 NS5 膜在图景中也可承载某些六维场论），但本章只引用 W09-6D 明确讨论的 M5 膜与 M 理论证据，不把不同类型的五维膜随意等同。对于几何 Langlands 的六维起源，真正需要的只是「存在一个六维 $(2,0)$ 理论，紧化到四维给出 $\mathcal N=4$ 超杨–米尔斯」这一物理假设；把具体膜实现列入讨论会超出本章范围。Witten 还指出，六维是超共形场论的最高维数（Nahm 的定理），再往上就要进入弦理论而非量子场论；这解释了为什么「六维起源」在物理上是一个自然的终点，而不是随便选的维数〔W09-6D §4.2 pp.14–15〕。

把这条链与几何 Langlands 接起来时，要区分三个层次。第一层是四维 S-对偶：$G\leftrightarrow{}^LG$，$\tau\leftrightarrow-1/(n_g\tau)$，Wilson 与 't Hooft 线算子互换。第二层是把四维理论放在 $C\times\Sigma$ 上并作 GL 扭化：$\Sigma$ 上得到以 $\mathcal M_H(G,C)$ 为靶的二维 sigma 模型，$G$ 与 ${}^LG$ 的四维 S-对偶变成两个 Hitchin 模空间之间的镜像对称〔KW06 §4–§5；W09-6D §1.2 pp.3–4〕。第三层才是几何 Langlands：两侧的膜范畴分别与 $\operatorname{Bun}_G$ 上的 D-模和 $\operatorname{Loc}_{{}^LG}$ 上的凝聚层对应。六维理论直接解释的是第一层，并通过第一层间接解释第二、三层；它没有在六维层面直接给出 $\operatorname{Bun}_G$ 或 $\operatorname{Loc}_{{}^LG}$ 上的层。

W09-6D 自己在 §4.2 中说，把这些六维想法与四维规范理论、几何 Langlands 联系起来的是「还希望做的」事情；在 §5 中他进一步把六维理论放在 $\mathbb R\times S^1\times \mathrm{TN}_k$ 上，从两个极限（$S\to0$ 的瞬子模空间 $L^2$ 调和形式与 $R\to0$ 的级 $1$ 仿射 Kac–Moody 模）计算 BPS 态空间，得到等式 (5.17)，并说这对应于复曲面（四维流形）上的几何 Langlands 类比以及与数学文献 [24,25,26] 的平行结果〔W09-6D §5.5 pp.22–27〕。把这个计算展开一些，可以看出六维物理的力量与局限。

取多 Taub–NUT 空间 $\mathrm{TN}_k$，它是 $A_{k-1}$ 型奇点的超凯勒消解，有 $k$ 个中心；把六维理论放在 $M_6=\mathbb R\times S^1\times\mathrm{TN}_k$ 上，取两个极限：描述 I 令 $S\to0$，此时低能理论是 $G$ 规范理论在 $\mathbb R\times\mathrm{TN}_k$ 上，BPS 态对应时间无关的反自对偶瞬子，态空间为 $\bigoplus_n H^*_{L^2\mathrm{harm}}(M_n)$（$M_n$ 是瞬子模空间，$P$ 为瞬子数）；描述 II 令 $R\to0$，此时 $\mathrm{TN}_k\to\mathbb R^3$，$k$ 个固定点上出现级 $1$ WZW 模型，态空间为 $\bigotimes_j W_j$，$P=L_0$；等式 (5.17) 断言这两套计算给出同一个分级向量空间，且与数学文献的 $L^2$ 上同调/仿射 Kac–Moody 结果平行〔W09-6D §5.4 pp.20–22；W09-6D §5.5 pp.22–27〕。Witten 还用 M 理论在 $\mathbb R^7\times\mathrm{TN}$ 上、$n$ 个 M5 膜在 $\mathbb R^2\times\mathrm{TN}$ 上的构型，沿 TN 圆约化得到 IIA 型弦论中的 D6/D4 膜交点 $W$，其上出现级 $1$ $U(n)$ 流代数；这给出了「BPS 态/共形块」在弦论中的具体来源〔W09-6D §5.2.2 pp.17–18〕。

但这里的四维流形是 $\mathrm{TN}_k$（或其变分），研究的是复曲面上的几何 Langlands 类比，不是曲线 $C$ 上的 $\operatorname{Bun}_G(C)$ 与 $\operatorname{Loc}_{{}^LG}(C)$；W09-6D 也没有从等式 (5.17) 推出曲线上的 Hecke 特征层或范畴等价。把它称为「六维证明几何 Langlands」，或当作 $C$ 上的几何 Langlands 证明，都是双重误读：既误读了维数，也误读了证明的性质（把物理构造当成了数学证明）。还应指出，六维 $(2,0)$ 理论本身至今没有严格的数学构造；2024 年 GLC I–V 的证明完全不使用六维理论。因此，六维起源的正确位置是「物理上最深的统一解释」，而不是「数学证明的路径」。

这里特别要澄清 $T^2$ 的模群与四维 S-对偶的 $\mathrm{SL}(2,\mathbb{Z})$ 的关系。六维紧化在 $T^2$ 上时，$T^2$ 的几何模群 $\mathrm{SL}(2,\mathbb{Z})$ 由交换两个周期、以及做 Dehn 扭结（$T$ 变换）生成；它作用在 $T^2$ 的复结构 $\tau$ 上。把六维理论约化到四维后，这个几何作用被识别为四维 $\mathcal N=4$ 理论的量子 S-对偶群：交换两个周期给出 $S:\tau\mapsto-1/\tau$（在非单边情形还要把 $G$ 换成 ${}^LG$ 并作外自同构扭化），Dehn 扭结给出 $T:\tau\mapsto\tau+1$。因此两者不是两个不同的群，而是同一个 $\mathrm{SL}(2,\mathbb{Z})$ 在六维几何与四维量子场论中的两种显现。

但要注意两点。第一，在四维理论中，$S$ 不是经典作用量的对称性，而是把电、磁基本激发互换的量子对偶；在六维，它来自 $T^2$ 的几何对称性，这与六维理论没有经典拉氏量、其定义本身就是量子的有关，不能简单理解为「把经典六维作用量做一个坐标变换就证明了四维 S-对偶」。第二，六维紧化还给出 $T$ 变换（$\tau\mapsto\tau+1$）的几何解释：它是 $T^2$ 的 Dehn 扭结，而在四维它对应加一个 θ 角 $2\pi$；这个对应隐含了六维理论中自对偶三形式场的量子化条件。K08QGL 在四维所用的 $t\mapsto t|\tau|/\tau$、以及 KW06 的 $\Psi$ 的 Möbius 作用，都是四维 S-对偶群在 GL 扭化参数上的表现，不能与 $T^2$ 的几何模群混同为一个「坐标变换」〔KW06 §3.5 p.37；K08QGL §1 p.3；W09-6D §4 pp.9–11〕。对非单边群，$G$ 与 ${}^LG$ 的 Lie 代数不同，六维理论还要用外自同构在 $S^1$ 方向作扭曲才能得到正确对偶群，这一点在 W09-6D §4.1 与 §5.5.3 有讨论〔W09-6D §4.1 pp.11–15；W09-6D §5.5.3 pp.26–27〕。

### 9.3 边界条件与 S-对偶：从四维数据到 Hecke 特征层与共形块

本节回答：四维 $\mathcal N=4$ 的半 BPS 边界条件如何分类，它们在 S-对偶下如何变换，沿 $C$ 紧化后如何变成二维 BAA/BBB 膜以及 $\operatorname{Bun}_G$ 上的 D-模；两个边界条件的接合处为什么会出现顶点代数，以及这些构造与几何 Langlands、qGL 的关系。结论先行：Gaiotto–Witten 2008 系统构造了一大类半 BPS 边界条件，并用 Nahm 方程、主 $\mathfrak{sl}(2)$ 嵌入等数据刻画；它们可以是 Dirichlet、Neumann、耦合三维理论的界面等，S-对偶交换它们。Gaiotto 2016 把这种 S-对偶与几何 Langlands 的对应写成一个物理策略：四维 Dirichlet 边界条件给出 $C$ 上的局部系统，其 S-对偶边界条件在 BAA 扭化下给出 Hecke 特征层/本征膜；这是一个高度可信的物理对应，但并不是对几何 Langlands 的数学证明。Frenkel–Gaiotto 2020 进一步把两个边界条件的接合与顶点代数、共形块、扭化 D-模联系起来，把 qGL 表述为一个由接合构成的范畴化纲领；其中的核心等价仍是猜想，只在 U(1)、SU(2) 等情形有详细检验。Gaiotto 2021 则在亏格零情形给出了显式的顶点代数核 $K_3,K_4$，把「多重交织」方程变成可计算的关联函数，但同样没有解决一般亏格/一般群的全部情形。

#### 9.3.1 半 BPS 边界条件与 Nahm 极点

四维 $\mathcal N=4$ 超杨–米尔斯理论具有 $SO(6)_R$ R-对称性。所谓半 BPS 边界条件，是指边界条件保持超对称代数的一半；在具体场论中，这要求法向超流在边界上为零，并把部分标量场与规范场的边界条件耦合起来〔GW08B §1 p.3；GW08B §2 p.5〕。Gaiotto–Witten 2008b（GW08B，arXiv:0804.2902）系统地研究了这类边界条件，给出了从 D3–NS5、D3–D5 与 orientifold 构型得到的例子，并说明在 Dirichlet 边界条件中，标量场可以在边界处有 $1/y$ 的极点，这个极点由 $\mathfrak{su}(2)$ 到 $\mathfrak g$ 的嵌入 $\rho$ 标记，称为 Nahm 极点；此时边界上出现 Nahm 方程，边界条件的模空间与 Nahm 方程解的模空间、Slodowy 切片等几何对象相关〔GW08B §2.1 pp.7–11；GW08B §2.4 pp.23–26；GW08B §3 pp.30–45；GW08B §3.2 pp.33–38〕。若 $\rho$ 取主嵌入，就是所谓的主 Nahm 极点；它在几何 Langlands 中对应 oper 结构，也是 Witten 2009 专门讨论的主题之一〔GW08B §3.9 p.67；W09N §1 pp.1–3〕。GW08B 的题目与内容主要是「造数据」：它给出了一大类可显式计算、可用膜/场论语言描述的边界条件，并把它们组织成物理分类；它并没有给出一个对任意 $\mathcal N=4$ 理论、任意耦合都适用的完整数学分类定理，也没有证明所有半 BPS 边界条件都来自这些构造〔GW08B §1 pp.3–4〕。

GW08B 的构造有很具体的膜与场论来源：D3 膜止于 NS5 膜给出 Neumann 型边界条件，D3 膜止于 D5 膜给出 Dirichlet 型边界条件，D3 膜与 orientifold 五平面相互作用给出正交辛型的边界条件；这些构型还可以加上更多膜、做成界面或畴壁〔GW08B §1 pp.3–4；GW08B §2.1 pp.7–11〕。在一个简单的 $SU(2)$ 例子中，最基本的边界条件由两个实数 $(\gamma,u)$ 刻画，它们来自标量的法向导数与规范场的法向磁场边界条件；$\gamma=0$ 是 Neumann 型，$\gamma=\infty$ 是 Dirichlet 型，而一般的 $a$ 给出四维 θ 角；当 $a=0,\infty$ 时得到 NS5 型，当 $a=\pm1$ 时得到 D5 型〔GW08B §2.1 pp.7–10〕。

在 Dirichlet 型边界条件中，标量场允许有 $1/y$ 的极点，极点的留数由 $\rho:\mathfrak{su}(2)\to\mathfrak g$ 给出；当 $\rho$ 是主嵌入时，边界上的 Nahm 方程与 $G$ 的表示论、幂零轨道和 Slodowy 切片联系起来〔GW08B §2.4 pp.23–26；GW08B §3.2 pp.33–38〕。Nahm 方程解的模空间可以用超凯勒商、复几何（共轭轨道与 Slodowy 切片的交）以及膜构造三种方式描述，三者给出相同的维数和几何结构，这是 GW08B 最值得逐项核对的技术内容之一〔GW08B §3.1 pp.31–33；GW08B §3.2 pp.33–38；GW08B §3.4 pp.43–46〕。在此之后，GW08B 还讨论了带更多极点的一般边界条件、包含 $\vec Y_\infty$ 的边界条件、以及 S-对偶的第一步；但这些讨论是初步的，完整的 S-对偶分析要等到 GW08SD 与 G16〔GW08B §3.6–3.9 pp.62–67〕。

这些边界条件在 S-对偶下的行为由 Gaiotto–Witten 2008a（GW08SD，arXiv:0807.3720）研究。GW08SD 通过膜构型与三维规范理论的镜像对称，系统分析了一大类边界条件的 S-对偶，特别是 $U(n)$、正交辛群、quiver 规范理论以及带定向折叠面的构型；一个重要的物理教训是，**边界条件的 S-对偶与三维规范理论的镜像对称密切相关**，而不仅仅是交换边界上的某个场〔GW08SD §1 pp.4–5〕。对于从无质量自由场论构造出来的边界条件，S-对偶往往给出一个耦合了三维物质的界面；GW08SD 用「哪些三维理论在红外互为镜像」来判断边界条件如何变换。这里的「分类」不是纯数学意义上的分类定理，而是物理上的一大类构造与 S-对偶规则；Gaiotto 2016 开头也明确说，GW08B/GW08SD 描述了四维 $\mathcal N=4$ 的一般半 BPS 边界条件及其 S-对偶行为，而当时的困难在于对偶边界条件 ${}^LD$ 往往只能借助一个没有简单拉氏量描述的三维 $\mathcal N=4$ 超共形场论 $T[G]$ 来定义〔G16 §1 pp.1–2〕。

#### 9.3.2 从四维边界条件到 BAA/BBB 膜

Gaiotto 2016 的核心策略是把四维边界条件沿 $C$ 作扭化紧化。四维 $\mathcal N=4$ 的 R-对称群是 $SO(6)_R$，可取子群 $SO(2)_V\times SO(3)_H\times SO(3)_C$；对 $C$ 作扭化只涉及 $SO(2)_V$，紧化后保留二维 $\mathcal N=(4,4)$ 超对称。把 $SO(2)_V$ 嵌入 $SO(3)_H$ 或 $SO(3)_C$ 的 Cartan 子群，就得到二维理论中的 BAA 膜或 BBB 膜：BAA 膜在复结构 $I$ 中是 B-型、在正交的 $J,K$ 中是 A-型，典型地支撑在 Higgs 丛模空间中的复拉格朗日子流形上；BBB 膜在三个复结构中都兼容 B-型，典型地由带超全纯联络的 Chan–Paton 丛或更一般的超全纯对象给出〔G16 §1.1 pp.2–4〕。在 BAA 扭化下，四维 Dirichlet 边界条件 $D$ 给出支撑在 $\operatorname{Bun}_G$ 余切空间上的 $F_p$ 膜；在 BBB 扭化下，$D$ 给出以 $\operatorname{Loc}(C,G)$ 中点标记的零维膜 $D_\mu$。进一步，由典范余各向同性膜 $B_{cc}$，BAA 膜可被「量子化」为 $\operatorname{Bun}_G(C)$ 上的（扭化）D-模〔G16 §1.1 pp.4–5；G16 §9 p.32〕。

S-对偶在这套语言中交换两个 $SO(3)$ R-对称因子，同时把一个四维边界条件 $B$ 映到其对偶 ${}^LB$。Gaiotto 2016 的关键观察是：基本几何 Langlands 中最基本的对象（由 $C$ 上一个 $G$-局部系统标记的膜）来自 Dirichlet 边界条件 $D$，而 S-对偶边界条件 ${}^LD$ 应当映到这些对象的几何 Langlands 对偶像，即 Hecke 特征层〔G16 §1 pp.1–2〕。具体的对应是：$D$ 的 BBB 扭化给出 $\operatorname{Loc}(C,G)$ 上的点/零维膜，它的 S-对偶 ${}^LD$ 的 BAA 扭化给出 $\operatorname{Bun}_G$ 上的 Hecke 特征层；反过来，$D$ 的 BAA 扭化给出 $F_p$ 膜，${}^LD$ 的 BBB 扭化给出一个应当扮演「几何 Langlands 核」的膜 ${}^L F_p$，即对任意 $\operatorname{Loc}(C,G)$ 上的层 $E$，其 B-模型态射空间 $\operatorname{Hom}_B({}^LF_p,E)$ 给出 $E$ 的对偶 D-模的茎〔G16 §1.1 pp.5–6〕。

Gaiotto 2016 用大量可显式构造的例子检验这个策略：U(1) 的粒子–涡旋对偶、双基本/基本界面、一般 $U(N)$ 的 NS5/D5 界面、正交辛例子、三基本 $SU(2)^3$ 界面、规范群约化等〔G16 §3 pp.15–17；G16 §4 pp.18–21；G16 §5 pp.21–24；G16 §6 pp.24–25；G16 §7 pp.25–28；G16 §8 pp.29–31〕。他也明确指出，论文只考虑保持完整三维 $\mathcal N=4$ 超对称（包括完整三维 Lorentz 群）的边界条件；破坏 Lorentz 群的更一般半 BPS 边界条件确实存在，并可能在几何 Langlands 中起重要作用，但本文没有处理；线缺陷、边界线缺陷、一般界面与量子修正等也是遗留问题〔G16 §1.3 p.7〕。

这些例子不只是「验证已有猜想」，它们还显示了物理策略的预测力。$U(1)$ 情形最清楚：在二维 $U(1)$ 规范理论中，粒子与涡旋在 S-对偶下互换；Gaiotto 2016 的 BAA 分析把涡旋实现为复拉格朗日子流形上的膜，把粒子实现为超全纯丛/层，从而在 $U(1)$ 层面重现了「粒子–涡旋」与「局部系统–D-模」的对应〔G16 §3.1–3.2 pp.16–17〕。对一般 $U(N)$，NS5 与 D5 界面在 BAA 与 BBB 两种扭化下分别给出复拉格朗日子流形与超全纯丛；通过拼接这些基本界面，可以得到一般界面与带电缺陷的膜实现〔G16 §4 pp.18–21；G16 §5 pp.21–24〕。三基本 $SU(2)^3$ 例子则显示了更复杂的现象：一个三基本超多重态把三个 $SU(2)$ 耦合起来，在 BBB 侧给出超全纯丛，在 BAA 侧给出复拉格朗日子流形，且在 S-对偶下三透明界面等相关构型互相变换；这些构造后来成为 GW21 与 G21 中「三基本/辛玻色子」构造的先声〔G16 §7 pp.25–28〕。这些例子的物理可信度很高，但它们仍然是「在给定边界条件与给定扭化下，把膜的具体形式写出来」，而不是证明膜的范畴等价于某个数学 D-模范畴。

线缺陷与界面在 Gaiotto 2016 的分析中占据中心位置，也是通向 §11 的接口。Gaiotto 2016 指出，四维规范理论的边界条件可以支撑 Wilson 型与涡旋型的 BPS 线缺陷，二者在 S-对偶下互换；在沿 $C$ 紧化的过程中，可以把这些线缺陷插入 $C$ 上的点，从而修改所得的 BAA 膜与 BBB 膜；S-对偶映射应当是 Witten 2015 所详细讨论的镜像映射的推广。把体线缺陷带到边界上，会映为边界线缺陷，而边界线缺陷出现在体曲面缺陷的端点处；后者正是分歧 Hitchin 系统与分歧几何 Langlands 研究的对象〔G16 §1.3 p.7〕。这意味着，非分歧几何 Langlands 中的 Hecke 修改（在点上插入 't Hooft 线）与分歧几何 Langlands 中的曲面算子（在点附近插入具有特定留数/单值性的缺陷）在物理上属于同一族缺陷的不同特例；§11 将专门讨论驯顺分歧、野分歧与曲面算子，本章只需记住：四维边界条件与线/面缺陷的物理构造是几何 Langlands 从非分歧走向分歧的自然入口，但这条入口同样没有给出数学证明。

这个策略的物理地位要讲准确。它不是一个定理：论文没有定义出一个从「四维边界条件范畴」到「$\operatorname{Bun}_G$ 上 D-模范畴」的严格函子，也没有证明「S-对偶边界条件 = Hecke 特征层」这个等式；它是一个以大量例子支撑的物理构造与期望〔G16 §1.2 p.6；G16 §1.3 p.7〕。但它的价值很大：它把几何 Langlands 的两侧分别实现为同一四维理论的两种边界条件，从而解释了为什么 Hecke 算子、't Hooft 线算符、Wilson 线算符和本征膜会出现在同一个理论里；它还给出了一条从四维局部数据（边界条件、界面、线缺陷）系统构造二维膜范畴的路线，后来被 Frenkel–Gaiotto 与 Gaiotto 2021 发展为接合顶点代数与共形块的框架。

#### 9.3.3 接合、顶点代数与共形块

Frenkel–Gaiotto 2020 把「边界条件」进一步推进为「边界条件的接合」。考虑四维理论在 $X\times[0,1]$ 上，其中 $X$ 是 Riemann 面；在 $[0,1]$ 的两端放两个半 BPS 边界条件 $B_1,B_2$。把四维理论沿 $[0,1]$ 紧化，在接合（junction）$B_1\to B_2$ 上会出现一个二维顶点代数 $V^G_\kappa(B_1\to B_2)$；它的基本性质是带一个仿射 Kac–Moody 代数 $\hat{\mathfrak g}_{\kappa'}$ 的作用，其模范畴与共形块空间有明确关系〔FG20 §2.2 p.9；FG20 §3.7 p.24〕。最典型的例子是：Neumann 接合给出仿射 Kac–Moody 代数；Dirichlet 接合给出 Weyl 代数型顶点代数；Nahm 接合给出 $W$-代数（$W_\kappa(\mathfrak g)$，$U(1)$ 情形是 Heisenberg 型）〔FG20 §2.2 p.9；FG20 §3.7 pp.24–26〕。这些顶点代数的模在曲线 $X$ 上的共形块，按「体—边界」对应应当实现为 $\operatorname{Bun}_G$ 上的扭化 D-模；由此得到紧化函子
$$
F^G_{\kappa,B}:\mathcal C^G_\kappa(B)\longrightarrow D_\kappa(\operatorname{Bun}_G),
$$
以及它的局部化版本 $\Delta_{\kappa'}$〔FG20 §3.8 pp.27–29〕。Frenkel–Gaiotto 的猜想 2.1、2.2、3.1 断言（在适当的非退化条件下）$\operatorname{Hom}(A_1,A_2)$ 等于某个余不变量空间，并且只依赖 $B_1,B_2$ 而不依赖接合细节；猜想 4.1 则断言存在一个对偶群胚 $\mathcal G^G_\kappa$ 作用在这些范畴上，每个元素给出一个由核对象实现的对偶函子〔FG20 §2.3 pp.10–11；FG20 §3.8 pp.27–28；FG20 §4.1 pp.29–31〕。这些陈述都是物理构造加数学猜想，不是已证定理；Frenkel–Gaiotto 也明确指出，qGL 的完整范畴化对偶尚待证明，他们在 U(1) 与 SU(2) 情形逐条检验了框架，并把一般群与离散 θ 角、核顶点代数的构造作为进一步目标〔FG20 §1 pp.1–6；FG20 §4 pp.29–34；FG20 §11 pp.84–85〕。

在这套框架里，$\kappa$ 的变换与 S-对偶/量子对偶紧密相关。FG20 讨论的「对偶群胚」由 $S_m:\kappa\mapsto-1/(m\kappa)$、$T^n:\kappa\mapsto\kappa+n$ 等生成，其中 $m$ 是 lacing 数；普通几何 Langlands 对应 $\kappa\to0$ 的极限，而 qGL 是 $\kappa$ 取一般复值时的对应〔FG20 §1 p.2；FG20 §3.3 pp.20–21〕。这与 §9.1 中 K08QGL 的 $q$ 参数是同一物理图像的不同参数化：FG20 的 $\kappa$ 是线性扭化参数，$q=e^{\pi i/\kappa}$ 是量子群参数；K08QGL 的 $q$ 是线性扭化参数。读者若把两个 $q$ 当作同一个数，会得到错误的「经典极限」图像。FG20 还强调自旋结构、gerbe 与 $\theta$ 角这些拓扑细节，并指出在 $SU(2)$ 的对偶中会出现带 $\Delta$ 因子的 $SO(3)$ 理论等微妙之处〔FG20 §2.7 pp.14–15；FG20 §7.4 pp.61–63；FG20 §8.4 pp.74–75〕。

边界条件框架的基本对象是「边界线范畴」：对每个边界条件 $B$，所有支撑在边界上的线缺陷（Wilson 线、't Hooft 线及其混合）构成一个张量范畴 $\mathcal C^G_\kappa(B)$，线算符的融合给出张量积；不同边界条件之间的接合 $B_1\to B_2$ 给出一个二维接合，沿 $[0,1]$ 紧化后其上的边界线算符 OPE 定义顶点代数 $V^G_\kappa(B_1\to B_2)$〔FG20 §2.1 p.8；FG20 §2.2 p.9〕。这一组织方式解释了为什么接合处会出现仿射 Kac–Moody、Weyl 与 $W$-代数：它们分别是 Neumann、Dirichlet 与 Nahm 边界条件的边界线代数；当接合数据改变时，同一对接合可能给出同一个顶点代数与一个自由费米子顶点代数的张量积，而共形块空间在适当条件下仍应相同，这正是猜想 2.2 的内容〔FG20 §2.2 p.9；FG20 §3.7 pp.24–26；FG20 §7.2 pp.57–58〕。

在 $SU(2)$ 情形，FG20 把 $D_{p,q}$、$N_{p,q}$ 及其变体的边界线范畴、接合图、顶点代数（$\widehat{\mathfrak{sl}}_2$、$W$-代数等）、模范畴与 Verlinde 型融合规则逐一写出，并处理整体形式的选择与自旋结构：$SU(2)$ 的 gerbe 参数为 $Z_2$，而自旋结构的选择会影响共形块的符号与范畴的定义域〔FG20 §8.1–8.4 pp.64–75〕。这些计算是数学层面可逐步核对的构造，但它们仍然是在「物理框架内」对有限个例子的实现，而不是对一般 qGL 的证明；FG20 自己也把完整 qGL 对偶列为猜想，并把临界（有理）水平、自旋细化、辅助顶点代数与存在性判据列为 §11 的未来方向〔FG20 §11 pp.84–85〕。

Gaiotto 2021 在亏格零情形给出一类显式的「乘法核」构造。他在 $\mathbb{CP}^1$ 上取辛玻色子顶点代数，利用三基本表示 $\mathbb C^8=\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2$ 构造 $K_3$；$K_3$ 同时被三组变量的 Gaudin 哈密顿量（也就是亏格零的 Hitchin 哈密顿量）湮灭，并且满足分式线性协变关系；再由两个 $K_3$ 对中间点积分得到 $K_4$〔G21 §1 pp.1–2；G21 §1.1 p.4；G21 §3.2 pp.22–23；G21 §5.1 pp.30–31〕。这些核的关联函数可以写成 $1/\sqrt{\det A}$ 的显式形式，文中对小 $n$ 验证了三重/四重交织，并指出该构造与分歧版本的 Langlands 有直接联系〔G21 §1 pp.2–3；G21 §3.1 p.22；G21 §5.1 p.30〕。

具体地说，G21 取 8 个辛玻色子 $Z^a$（$a=1,\dots,8$），按 $\mathbb C^8=\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2$ 的三重张量积组织；辛玻色子的 OPE 由辛形式 $\omega_{ab}$ 决定，球面关联函数是高斯积分，等于 $1/\sqrt{\det M}$；顶点算子 $V_v=\delta(v_aZ^a)$ 是「纯向量」情形，其模给出 $\mathbb{CP}^{2n-1}$ 上的 D-模，而 Ramond 算子与谱流则给出手征代数的自同构〔G21 §2.1–2.2 pp.8–11；G21 §2.3–2.8 pp.12–18〕。在 $K_3$ 的构造中，三种顶点算子 $V,V_\alpha,W$ 分别对应三组 $\mathfrak{sl}(2)_{-2}$ 流，三组流在 $\mathbb C^8$ 的辛玻色子代数中满足相同的 Sugawara 关系；由 $K_3$ 与 $K_3$ 对中间点积分得到的 $K_4$，以及四点核 (3.24) 与 Lamé 算符 (3.26)，都是可以显式计算的代数对象〔G21 §3.1–3.4 pp.21–27〕。这些计算的严格性在于具体的自由场 OPE 与有限维行列式恒等式；至于「$K_3,K_4$ 确实是亏格零解析几何 Langlands 的乘法核、并能推广到一般群/一般亏格」，那仍是作者的构造与期望，而不是一般定理。

Gaiotto 2021 的题目明确限定「genus zero」，构造主要针对亏格零与特定表示；它并未给出一般亏格、一般群、一般分歧的完整解析 qGL 构造。Frenkel–Gaiotto 的接合顶点代数与 Gaiotto 2021 的亏格零构造，共同构成了 2021 年前后「边界条件 → 顶点代数 → 共形块 → 扭化 D-模」这条物理数学路线的核心内容；它们为 qGL 提供了强有力的结构与可计算检验，但一般 qGL 的严格数学化仍然是开放问题。

### 9.4 小结：物理推导、数学构造与未决问题

综合本节，可以把 §9 的层次分成三类。第一类是**物理推导**：KW06 的 GL 扭化族与 $\Psi$ 的 S-作用；K08QGL 从 $t=0$ 的四维规范理论推导出 $q=-i\operatorname{Im}\tau$ 的纯虚切片；W09-6D 把四维 S-对偶解释为六维 $(2,0)$ 理论在 $T^2$ 上的模群作用；GW08B/GW08SD/G16 把边界条件及其 S-对偶联系到二维膜和 Hecke 特征层。这些推导都有明确的物理假设（S-对偶、拓扑扭化、六维理论存在、膜范畴的量子化等），它们不是数学定理。第二类是**数学构造与部分严格结果**：FG20 的顶点代数/共形块框架在 U(1)、SU(2) 等情形有详细实现，并给出精确的仿射 Kac–Moody、W-代数与核顶点代数构造；G21 在亏格零情形构造了显式的 $K_3,K_4$ 并证明其交织性质；2024 年 GLC I–V 证明的则是另一条独立的代数几何路线（见 §10），不是这些物理构造的严格化。第三类是**明确猜想/未决问题**：一般 qGL 对偶（FG20 猜想 2.1、2.2、3.1、4.1 等）、一般群/一般亏格的解析形式、带分歧的 qGL、以及 qGL 与 2024 年范畴化 GL 定理的精确关系，都还没有被完全解决。把这三类混在一起，尤其是把「物理上高度可信」说成「数学上已证明」，是本节最需要避免的错误。

## §10 2021 解析形式、2024 数学证明与物理的地位

本章回答：Gaiotto–Witten 2021 的「解析形式」究竟提出了什么问题、用了什么物理构造、在哪些意义上推进了几何 Langlands；2024–2026 年 Gaitsgory–Raskin 等人的五部曲证明了什么、没有证明什么；物理推导在这条数学证明旁边处于什么地位。结论先行：GW21 是对几何 Langlands「解析版本」的**规范场论解释**——它把 Hitchin 哈密顿量与 Hecke/'t Hooft 算符实现为某个量子态 Hilbert 空间上的具体算子，并用膜量子化、oper、BAA 边界条件和手征代数组织这些对象；作者自己在摘要中称之为「a gauge-theoretic interpretation」，正文中大量的核心陈述是物理推导或明确标出的猜想，不是数学证明〔GW21 摘要；GW21 §1 p.4〕。2024 年 GLC I–V 则从纯数学路线证明了：在特征 0、处处非分歧、全局情形下，范畴化几何 Langlands 猜想在 de Rham、Betti、étale 三种设定中成立；特征 $p$ 只得到部分结果，分歧情形与数域情形未被覆盖〔SCHOLZE1252 §2 p.18；SCHOLZE1252 §1 Remark 1.9 p.10；GR25 §0 pp.2–3〕。这两条路线在「自守侧对象、谱侧对象、Hecke 作用」上高度吻合，但逻辑上彼此独立：2024 年的证明不依赖 S-对偶、六维理论或膜量子化；KW06/GW21 的物理推导也不是对 2024 年定理的证明或验证。把「物理推导」称为「物理证明」是不准确的；准确的说法是：物理推导给出了机制、对象和大量可检验的预言，数学证明则给出了定理。

### 10.1 解析形式的问题：从范畴等价到 Hilbert 空间上的算子

本节回答：什么是几何 Langlands 的「解析形式」，为什么物理上需要它。结论先行：通常的几何 Langlands 是在讲两个范畴之间的等价（$\operatorname{Bun}_G$ 上的 D-模/可构造层与 $\operatorname{Loc}_{{}^LG}$ 上的凝聚层之间），而「解析形式」把问题改写成：在一个由 Hitchin 模空间量子化得到的 Hilbert 空间上，量子 Hitchin 哈密顿量是一族对易的自伴算子，Hecke 算符/ 't Hooft 算符是另一族作用在这个空间上的算子；几何 Langlands 的「谱分解」就体现为这些算子的联合本征值由某个谱侧对象（如 oper、平坦局部系统）标记。这个改写最早由 Etingof–Frenkel–Kazhdan（EFK）等人在数学上提出，Gaiotto–Witten 2021 给它一个四维 $\mathcal N=4$ 规范场论的解释〔GW21 §1 pp.4–5〕。

Gaiotto–Witten 2021 的出发点是：通常的几何 Langlands 对偶与「把 $\mathcal M_H(G,C)$ 的全纯函数代数作形变量子化」有关，而解析版本关心的是把同一个 $\mathcal M_H(G,C)$ 作为实辛流形作普通量子化，得到一个 Hilbert 空间 $\mathcal H$ 以及作用在其上的算子〔GW21 §1 pp.4–5〕。这两种量子化彼此不同：形变量子化把全纯函数变成非交换代数，对应通常的范畴化几何 Langlands；普通量子化把一个实辛流形变成 Hilbert 空间，对应的才是解析版本。GW21 的基本想法是：实辛流形 $M$ 的量子化可以看成它的复化 $Y$ 的 A-模型的一部分；取 $Y=\mathcal M_H\times\overline{\mathcal M_H}$（两份相反的复结构），用膜量子化（brane quantization）定义 Hilbert 空间，再把 Hitchin 哈密顿量、Hecke 算符实现为作用在其上的算子〔GW21 §1 p.5；GW21 §2.1 pp.6–9；GW21 §2.2 pp.10–12〕。这条思路把 GW21 与 KW06、Gukov–Witten 的膜量子化工作联系起来，也解释了为什么 GW21 中反复出现 c.c. 膜、BAA 膜、角（corner）和手征代数。

为什么解析形式不能直接从经典几何 Langlands 的范畴等价「取个极限」得到？GW21 的讨论给出几点原因。首先，通常的范畴化几何 Langlands 是「全纯/代数」的，而解析形式要求一个实辛流形上的 Hilbert 空间与自伴算子；$\mathcal M_H(G,C)$ 是非紧、奇异的，且其复结构 $I,J,K$ 与超凯勒结构并不提供一个全局的实极化；要把 $\mathcal M_H$ 当作实辛流形量子化，需要选择适当的实形式、处理非紧性与奇点，这本身就是物理/数学上的实质问题〔GW21 §1 pp.4–5；GW21 §2.2 pp.10–12；GW21 §2.3 pp.12–14〕。其次，几何 Langlands 的谱侧是「平坦局部系统/oper」，而解析形式要把这些谱侧对象实现为某个 Hilbert 空间上的联合本征值；这要求把「点 → 特征层」的代数对应提升为「波函数/本征态」的解析对应，后者涉及 $L^2$ 条件、正定性、归一化等范畴语言之外的数据〔GW21 §2.3 pp.12–14；附录 B pp.90–97〕。

第三，Etingof–Frenkel–Kazhdan 等人在数学上提出的「解析 Langlands 对应」研究的是量子 Hitchin 哈密顿量的联合谱，但一般 $G$ 的联合本征态、横截性、实 oper 条件等仍包含深刻的开放问题；GW21 的贡献是给出这些对象的规范场论解释，而不是从范畴等价推出解析对应〔GW21 §1 p.4；GW21 §3.1 pp.25–27〕。因此，解析形式不是「把几何 Langlands 换一种说法」，而是一个要求新结构（Hilbert 空间、自伴算子、$L^2$ 半密度、正定内积）的独立问题；这也是为什么 GW21 用了大量篇幅讨论 BAA 边界条件、手征代数与辛玻色子，而不是只停留在范畴的语言。

「解析形式」所需要的物理数据，可以按 GW21 的目录逐层看：§2 给出基本设置：用 $B_{cc}$ 膜/其共轭、$Y\times Y$ 的折叠与展开、Hilbert 空间 $\mathcal H=\operatorname{Hom}(B_{\bar c c},B_{cc})$ 等定义量子化；§2.3 把 $\mathcal M_H$ 的稠开集看成 $T^*\mathcal M(G,C)$，膜量子化给出 $\mathcal M(G,C)$ 上的 $L^2$ 半密度；§2.4 写 Hitchin 哈密顿量 $H_{P,\alpha}=\int_C\alpha P(\varphi)$，并论证它们可以量子化为对易的微分算子；§3 讨论 Hitchin 哈密顿量的本征值，指出抽象谱是 oper 簇 $L_{\mathrm{op}}$；§4 讨论 Hecke、't Hooft 与 Wilson 算符；§5 讨论量子形变的 WKB 条件；§6 讨论实丛；§7 讨论 BAA 边界条件与角的四维化身、手征代数；§8 讨论 Hecke 算符与谱流模；§9 讨论辛玻色子给出的波函数；附录 A–D 处理沿 c.c. 膜的局部算符、B-模型 Hilbert 空间与正定性、oper 截面关系、以及判别式附近波函数的奇异性〔GW21 目录 pp.1–3；GW21 §1 pp.4–5〕。

这里要把「解析形式」与「量子 Langlands」再区分一次。解析形式（GW21、EFK）关心的是把 $\mathcal M_H$ 作为实辛流形量子化后得到的 Hilbert 空间与 Hitchin 哈密顿量的联合谱；它没有 qGL 中那个复扭化参数 $q$ 或 $\kappa$，也不是把 D-模按 $\mathcal L_0^{q-h^\vee}$ 扭化。qGL 关心的是 $\operatorname{Bun}_G$ 上扭化 D-模范畴之间的等价，参数是 $q$ 或 $\kappa$；它对应的是四维 GL 扭化 TQFT 族中一般 $\Psi$ 的情形，而解析形式对应的是对 Hitchin 模空间作（实）量子化。二者共享 Hitchin 模空间、Hitchin 哈密顿量、oper、Hecke 算子与 $\mathcal N=4$ 规范场论这些对象，但所问的问题、所用的参数与所得的结论都不同。GW21 在 §1 中把「形变量子化」与「普通量子化」的对比作为出发点，正是为了避免把解析形式误解为 qGL 的另一种写法；而 2024 年 GLC 定理处理的是普通几何 Langlands，更不是解析形式或 qGL〔GW21 §1 pp.4–5；SCHOLZE1252 §2 p.18〕。这三者（普通 GL、qGL、解析 GL）是同一物理理论的不同侧面，但在数学上是三个不同的问题；把它们混为一谈，是本章最需要防止的概念错误之一。

在这些内容中，哪些是数学上已有的定理，哪些是物理推导，哪些是作者明确标出的猜想？按 GW21 自己的行文：Hitchin 可积系统本身、Hitchin 哈密顿量的量子化（$SU(2)$ 情形由 Hitchin 证明，一般 $G$ 由 Beilinson–Drinfeld 的构造给出）、量子 Hitchin 代数的抽象谱等于 $L_{\mathrm{op}}$（BD 定理）、临界级 Kac–Moody 代数的中心同构于 $L_{\mathrm{op}}$ 上的全纯函数等，是数学输入或已有结果；GW21 的物理贡献是给出这些对象的膜/规范场论解释与具体实现〔GW21 §2.4 pp.14–17；GW21 §3.1 pp.25–27；GW21 §7.4 pp.62–64〕。

另一方面，$\mathcal H$ 上的具体本征态由 $L_{\mathrm{op}}\cap L_{\bar{\mathrm{op}}}$ 参数化、Hilbert 内积的正定性、EFK 猜想中的横截性、一般 $G$ 的 oper 交集行为、本征态的范数公式、Nahm 极点的 $W$-代数识别、增广 Neumann 边界条件的 S-对偶等，都是物理推导或明确猜想，不是定理〔GW21 §3.1 pp.25–27；GW21 §7.6 pp.67–68；附录 B pp.90–97；G21 §1 pp.1–2〕。GW21 的作者在摘要里用「interpretation」而不是「proof」；在 §1 中他们说的是「把解析版本放进规范场论框架」「说明如何理解」，而不是「证明几何 Langlands」〔GW21 摘要；GW21 §1 p.4〕。因此，把 GW21 说成「解析几何 Langlands 已被严格化」是误读；把它说成「物理上完全没有证明内容、只是猜测」也不对：它在物理框架内给出了大量自洽的推导、显式识别与交叉检验，只是这些推导的严格数学化仍然缺失。

### 10.2 GW21 的物理解释：Hitchin 量子化、oper 与 Hecke 算子

本节回答：GW21 具体建立了一条什么物理图像。结论先行：GW21 把解析几何 Langlands 的核心对象写成「在膜量子化的 Hilbert 空间 $\mathcal H$ 上，Hitchin 哈密顿量与 Hecke/'t Hooft 算符如何作用」。其中 Hitchin 哈密顿量的联合谱由 oper 簇控制；Hecke 算符（'t Hooft 线算符）在谱侧与 Wilson 算符（电侧）通过 S-对偶交换；BAA 边界条件与角的交汇处出现临界级 Kac–Moody 手征代数，谱流模给出 Hecke 算符的顶点算子实现；辛玻色子给出这类波函数的显式构造。这些是物理推导，其中部分有数学输入或可逐行核对的显式计算（如 $SU(2)$、$SU(3)$ 的 oper 截面恒等式、自由辛玻色子 OPE、$Sp(8)\supset SL(2)^3$ 的 Sugawara 恒等式），但整体框架不是数学证明。

先看 Hitchin 哈密顿量。GW21 在 §2.4 定义
$$
H_{P,\alpha}=\int_C\alpha\,P(\varphi),
$$
其中 $P$ 是 $\mathfrak g$ 的 Casimir 不变多项式，$\alpha\in H^1(C,T_C^{\otimes(s-1)})$；这些哈密顿量在经典 Hitchin 系统中对易。GW21 用膜量子化论证它们可以量子化为作用在半密度上的微分算子 $D_{P,\alpha}$，且彼此对易〔GW21 §2.4 pp.14–17；附录 A pp.87–90〕。在 §3.1，GW21 讨论中心平凡的情形：由 $B_{\mathrm{op}}$ 与 $B_{\bar{\mathrm{op}}}$ 膜，量子 Hitchin 代数的抽象谱是 $L_{\mathrm{op}}$（Beilinson–Drinfeld 的定理），而具体的本征态应由 $u\in\Upsilon=L_{\mathrm{op}}\cap L_{\bar{\mathrm{op}}}$ 参数化，即同时全纯与反全纯的 oper 所对应的平坦 ${}^LG_{\mathbb C}$-丛；Hitchin 哈密顿量作用为乘法 $f_{P,\alpha}(u)$〔GW21 §3.1 pp.25–27〕。这一步依赖 EFK 猜想（$\Upsilon$ 横截孤立，且这些 oper 丛实际上是实的）以及 B-模型局域化的物理假设；GW21 明确称之为 conjecture/expectation，只在 $SL(2)$、$U(1)$ 等情形已知或部分证明〔GW21 §3.1 pp.25–27；附录 B pp.90–97〕。中心非平凡时，还要加入 $Z({}^LG)$ 的标签，本征态带一个 torsor 标签，只影响重数〔GW21 §3.2 p.27〕。

再看 Hecke/'t Hooft/Wilson 算符。GW21 在 §4 把四维 $\mathcal N=4$ 的 't Hooft 线算符与 Wilson 线算符实现为作用在 $\mathcal H$ 上的算子：把线算符沿 $C$ 上的点 $p$ 插入，并在横穿长条的方向上移动，端点数据 $\alpha,\beta$ 给出算子 $T(\psi)=w\circ\alpha\circ\psi\circ\beta$；'t Hooft 线算符对应 Hecke 修正，Wilson 线算符对应电侧的和乐〔GW21 §4.1 pp.27–31；GW21 §4.3.3 pp.37–40〕。Hecke 修正的局部模型由仿射 Grassmann 流形 $\mathrm{Gr}_{{}^LG}$ 上的点/轨道参数化；在 $C$ 上某点 $p$ 的 Hecke 对应 $Z_{R,p}$ 是 Higgs 丛模空间中 Hecke 对应的余法丛，'t Hooft 算符的积分核由 $Z_{R,p}$ 上的半密度给出，并且可以作全纯–反全纯分解〔GW21 §4.3.1–4.3.4 pp.34–43〕。Wilson 算符在本征态上的本征值由经典和乐配对给出；这解释了为什么 't Hooft 算符与 Wilson 算符在 $\mathcal H$ 上应当互为 S-对偶，并给出了 Hecke 本征值的半经典计算〔GW21 §4.2 pp.31–34〕。这些推导建立在 B-模型局域化、仿射 Grassmann 流形与半密度的经典分解之上；它们与 2024 年范畴化定理中的 Hecke 作用相对应，但 GW21 没有证明这个对应是严格的算子等价。

§5–§6 讨论解析形式中更接近分析/几何的两块。§5 研究量子形变的 WKB 条件：在 Hitchin 纤维化的半平坦描述中，点膜 $B_x$ 与 $B_{\mathrm{op}}$ 之间存在态当且仅当 $x\in L_{\mathrm{op}}$；对偶地，Hitchin 纤维上的 B-膜带平坦线丛 $S$，态存在当且仅当 $S\cong L|_F$ 且 $S\cong L^{-1}|_F$，即 $L^2|_F$ 平凡——这是经典 WKB 条件；半平坦近似写为 $\exp(i\oint_\gamma\lambda_K)=1$，即 $\oint_\gamma p\,dq\in 2\pi\mathbb Z$；展开到 $t^{-1}$ 阶会给出量子修正的 WKB 条件，涉及特殊几何的周期积分 $\operatorname{Im}Z_\gamma$ 与 Voros 符号〔GW21 §5.1 pp.43–46；GW21 §5.2 pp.46–48〕。

作者明确指出经典 WKB 条件只是最低阶近似，并不声称精确；量子修正项的具体形式也只是「可以论证」存在，没有证明〔GW21 §5.1 pp.43–46〕。§6 讨论实丛：给曲线 $C$ 一个反全纯对合 $\tau$，考虑 $\mathcal M_H$ 的实辛不动点分支 $\mathcal M_H^{\mathbb R}$；膜量子化限制到这个分支上，等于实极化量子化，Hilbert 空间变成 $\mathcal M^{\mathbb R}(G,C)$ 上的 $L^2$ 半密度；四维图像是 $M_\tau=\mathbb R\times U_\tau$，$U_\tau=(I\times C)/\mathbb Z_2$，对偶的谱侧是 $U_\tau$ 上平坦 ${}^LG_{\mathbb C}$-丛且限制到 $C$ 为 oper；当 $\tau$ 的作用不自由时会出现轨形奇点，作者认为这是一个微妙但重要的问题，并把它留作进一步研究〔GW21 §6.1 pp.49–51；GW21 §6.2 pp.51–53；GW21 §6.3 pp.53–55〕。这些分析把「解析形式」中实结构、自伴性、谱实性等要求具体化，但它们仍然是在膜量子化与经典渐近展开的物理框架内进行的；WKB 的量子修正、实分支上的正定性、以及 $\tau$ 不自由时的奇点处理，都还不是完整的数学定理。

GW21 的另一个核心是 §7 的 BAA 边界条件与角。考虑四维理论在 $X\times[0,1]$ 上，其中 $X$ 是带边界的 Riemann 面（或把 $X$ 看作二维理论的空间），$B_{cc}$ 与另一种 BAA 边界条件在角上相交；当边界条件由 Neumann 型向 Dirichlet 型解析延拓时，四维作用量退化为 $\int_N\operatorname{Tr}\varphi_z F_{t\bar z}$，内部规范不变局部算子由 $P[\varphi](z)$ 与费米伙伴给出；角上出现临界级 Kac–Moody 手征代数 $V$，其中心 $S_P(z)$ 与 $V$ 的 OPE 非奇异〔GW21 §7.1 pp.57–59；GW21 §7.2 pp.59–61〕。't Hooft 线算符拉到边界上给出 $V$ 中的端点 $S_{R,n}(p)$，它们满足与 $\alpha_{R,n}(p)$ 相同的微分方程；角插入的态 $|O_1(z_1)\cdots\rangle\in\mathcal H$ 与测试态配对给出满足 Ward 恒等式的关联函数〔GW21 §7.2 pp.59–61；GW21 §7.3 pp.61–62〕。

在 Dirichlet 情形，作用量为 $I'_{\varphi F}=I_{\varphi F}-\int_{\partial N}\operatorname{Tr}\varphi_z(A_{\bar z}-a_{\bar z})$，$\varphi_z$ 是整体 $G$-对称的守恒流；临界 level 是 $\kappa_c=-h$，Sugawara 张量在临界级与流 OPE 非奇异，而 $\Delta(a)$ 在复化规范变换下按反常协变〔GW21 §7.4 pp.62–64〕。在 Nahm 极点情形，GW21 提出手征代数是临界 level 的 $W^G_{\rho;\kappa}$（Drinfeld–Sokolov 约化），正则嵌入时完全中心；这是明确标出的 proposal，只有中心匹配等检验，一般情形未证〔GW21 §7.6 pp.67–68〕。

在增广 Neumann 情形，$\varphi|_{\partial N}=0$，加入三维 $\mathcal N=4$ 边界自由度抵消反常，配分函数 $\Psi(a)$ 是 $\mathcal M(G,C)$ 上的半密度〔GW21 §7.7 pp.68–72〕。

§8 把 Hecke 算符与临界级 Kac–Moody 的谱流模联系起来：Hecke 修正对应仿射 Grassmann 流形上的粘合映射 $z^m$，谱流自同构 $J_n^\alpha\mapsto J_{n+(m,\alpha)}^\alpha$、$J_n^h\mapsto J_n^h-m\kappa\delta_{n,0}$ 由此实现；在临界 level，谱流算符在 $\mathrm{Gr}^m$ 上的积分给出中心 Hecke 算符；GW21 用自由费米子与 Wakimoto 实现验证了这些算符满足 oper 方程 $\partial^2\hat\Sigma_1=S_2\hat\Sigma_1$〔GW21 §8.1–8.5 pp.72–81〕。§9 用辛玻色子构造波函数：非手征配分函数 $\Psi[a]=\int\mathcal DZ\mathcal D\bar Z\,e^{\int_C[\langle Z,\bar\partial_aZ\rangle-\langle\bar Z,\partial_a\bar Z\rangle]}$；手征辛玻色子的流 $J^{ab}=\frac12{:}Z^aZ^b{:}$ 给出 level $-\frac12$；三基本表示 $Sp(8)\supset SL(2)^3$ 的三组 Sugawara 向量相等，因此在 $n=4$ 情形三种极化给出相同的 $H_z\Psi$ 作用〔GW21 §9.1–9.4 pp.81–86〕。

§9.5–9.6 进一步讨论 Ramond 模、三基本表示与 $Sp(2n)\times Spin(2n+2)$、$U(n)$ 的推广，但后者被作者明确写成 conjecture/希望验证的预测〔GW21 §9.6 p.87〕。这些内容的数学地位参差：自由场 OPE、Sugawara 恒等式等是可逐行核对的代数计算；路径积分的严格定义、$L^2$ 半密度空间的存在性、Hilbert 内积正定性等仍是物理推导或猜想〔GW21 附录 B pp.90–97〕。

还应当注意 GW21 对「膜量子化」这个框架本身的依赖。GW21 把 $\mathcal M_H$ 的量子化写成 $Y\times Y$（$Y=\mathcal M_H$，两份相反的复结构）上的 A-模型与 B-模型数据，Hilbert 空间 $\mathcal H=\operatorname{Hom}(B_{\bar c c},B_{cc})$ 由两个共轭的典范余各向同性膜之间的开弦态给出；Hermitian 内积由折叠/展开的图像与半密度配对定义〔GW21 §2.1 pp.6–9；GW21 §2.2 pp.10–12〕。这个构造要成为真正的 Hilbert 空间，需要一个正定的内积；GW21 把它归结为三个条件：$L_{\mathrm{op}}$ 与 $L_{\bar{\mathrm{op}}}$ 的交 $\Upsilon$ 是横截孤立的、交点是实 oper、以及 Morse 指标差为偶数；作者明确说第三条的证明「并不立刻显然」，并把它留作猜想/期待〔GW21 附录 B pp.90–97〕。

附录 A 则讨论沿 $B_{cc}$ 插入局部算符的 BRST 上同调，论证 Hitchin 哈密顿量可以量子化而没有 obstruction（$H^1(\mathcal M_H,\mathcal O)=0$ 的规范理论论证），但这是物理推导，不是完整的数学证明〔GW21 附录 A pp.87–90〕。§5 的 WKB 条件也类似：经典 WKB 条件由半平坦近似在微扰论最低阶得到，作者明确说「不声称结果是精确的」；量子修正 $t^{-2}$ 项只是可论证的渐近展开，未证明〔GW21 §5.1 pp.43–46；GW21 §5.2 pp.46–48〕。把这些地方与 §3.1 中「抽象谱是 BD 定理、具体本征态由 $\Upsilon$ 参数化」区别开，是读 GW21 时最需要保持的谨慎。

GW21 的最终物理图像可以概括为：解析版本的几何 Langlands 是一个谱问题，其 Hilbert 空间由 $\mathcal M_H$ 的膜量子化给出，Hitchin 哈密顿量与 Hecke/'t Hooft 算符是这个空间上的算子；在谱侧，oper 与平坦局部系统参数化本征值，Hecke 算符在谱侧变成张量/点作用；在自守侧，BAA 边界条件与角上的手征代数给出波函数与共形块的实现。这个图像与通常的范畴化几何 Langlands 是「同一物理理论的两个侧面」，但 GW21 没有证明两者严格等价；它给出的是一套物理构造与大量一致性检验。GW21 的摘要用「interpretation」一词，正是对这一地位的自我限定。

### 10.3 2024 年数学证明：范围、工具与边界

本节回答：2024–2026 年 Gaitsgory–Raskin 等人的五部曲证明了什么、使用什么工具、边界在哪里。结论先行：五部曲在**特征 0、处处非分歧、全局**情形证明了范畴化几何 Langlands 猜想：在 de Rham、Betti、étale 三种设定下都有相应的范畴等价；特征 $p$ 只证明了「$p$ 充分大时、在一个开闭子集上的部分结果」；全局分歧情形尚未证明，数域情形不适用〔SCHOLZE1252 §2 pp.18–19；SCHOLZE1252 §1 Remark 1.9 p.10；GR25 §0 pp.2–3〕。Scholze §2 所列的证明工具是 D-模、导出代数几何、Kac–Moody 局部化、Whittaker 系数、Eisenstein/抛物诱导、归纳凝聚层等纯数学工具〔SCHOLZE1252 §2 pp.18–19〕；据此本文编者判断，该证明不以物理上的 S-对偶、六维 $(2,0)$ 理论或膜量子化为前提；物理与数学的事后联系见 BENZVI26 §6.2 pp.29–30 的下游讨论〔编者按〕。

五部曲的篇目与分工如下。GLC I（Gaitsgory–Raskin，arXiv:2405.03599）构造「自守到谱」方向的 Langlands 函子，并证明该猜想的若干版本（de Rham/Betti、restricted/non-restricted、tempered/non-tempered）彼此等价；它本身不证明猜想〔GLC1 §1〕。GLC II（Arinkin、Beraldo、Campbell、Chen、Færgeman、Gaitsgory、Lin、Raskin、Rozenblyum，arXiv:2405.03648）证明临界级 Fundamental Local Equivalence（FLE），并研究 Kac–Moody 局部化与 GLC I 中全局 Langlands 函子的关系〔GLC2 §1〕。

GLC III（Campbell、Chen、Færgeman、Gaitsgory、Lin、Raskin、Rozenblyum，arXiv:2409.07051）证明 Langlands 函子与抛物诱导/Eisenstein 级数的相容性，并由此得到 Eisenstein-generated 子范畴上的等价〔GLC3 §1〕。GLC IV（Arinkin、Beraldo、Chen、Færgeman、Gaitsgory、Lin、Raskin、Rozenblyum，arXiv:2409.08670）证明 ambidexterity，并由此推进到 $G=GL_n$ 与经典群的 GLC，把问题归约到不可约局部系统叠上的几何分析〔GLC4 §1〕。GLC V（Gaitsgory–Raskin，arXiv:2409.09856）证明重数一定理，完成五部曲〔GLC5 §1〕。需要再次强调：这些论文的 v1 在 2024 年 5 月至 9 月陆续贴出，但此后仍有修订（GLC I v3 2025-09-30，GLC V v3 2026-01-16），所以「2024 年完成」是就逻辑链条而言，不是指 2024 年之后不再修改〔附录 D〕。

2024 年证明的准确陈述，按 Scholze 2026 的 Bourbaki 报告，可以写成：对特征 0 的代数闭域 $k$，几何 Langlands 猜想在 de Rham、Betti、étale 三种设定中都成立（Theorem 2.11）〔SCHOLZE1252 §2 p.18〕。在 de Rham 设定中，自守侧是 $\operatorname{Bun}_G$ 上的 D-模，谱侧是 $\operatorname{LocSys}_{{}^LG}$ 上的归纳凝聚层，且必须加幂零奇异支撑条件；Ben-Zvi 2026 把这一陈述写成
$$
\operatorname{Shv}_N(\operatorname{Bun}_G)\simeq \operatorname{IndCoh}_N(\operatorname{Loc}_{{}^LG})
$$
（de Rham 与 Betti 两种版本），并特别指出：若直接写成 $\operatorname{QCoh}(\operatorname{Loc}_{{}^LG})$ 是不对的，因为 $\operatorname{Loc}_{{}^LG}$ 有奇点，必须用 $\operatorname{IndCoh}_N$ 这一更奇异的变体〔BENZVI26 §2.5 p.13；BENZVI26 §5.1 p.22〕。这里的「幂零」条件不是技术装饰：它排除沿 torus 方向的奇异支撑，是使范畴等价成立的必要条件；Ben-Zvi 把这一点追溯到 Laumon 关于「Hecke 特征层都属于该子范畴」的猜想〔BENZVI26 §5.1 p.22；GR25 §0 p.2〕。在 de Rham 设定下，自守侧与谱侧的等价还必须与谱作用（由 $\operatorname{QCoh}(\operatorname{Loc}_{{}^LG})$ 的作用给出）相容；GW21 的 Hecke/'t Hooft 算符在物理上对应的正是这个谱作用，但数学证明并不经过它。

特征 $p$ 的情形要谨慎。Gaitsgory–Raskin 2025（arXiv:2508.02237）证明的是部分结果：在 $p$ 大于取决于 $G$ 的常数（且 $p$ 不是 $G$ 的挠素数）时，存在一个开闭子集 $\operatorname{LocSys}'_{{}^LG}\subset\operatorname{LocSys}_{{}^LG}$，使得 $D(\operatorname{Bun}_G)\simeq\operatorname{IndCoh}_{\mathrm{Nilp}}(\operatorname{LocSys}'_{{}^LG})$；对 $G=SL_n$ 已知 $\operatorname{LocSys}'=\operatorname{LocSys}$，对一般 $G$ 这只是期望〔SCHOLZE1252 §2 p.18；GR25 §0 pp.2–3〕。

GR25 的定理 0.1.4 与 0.1.7 分别陈述了这个开闭子集等价与 $GL_n$ 情形；Scholze 的综述写的是 $SL_n$，两者在中心和连通性上略有差别，但都强调「$GL_n/SL_n$ 情形已知，一般群只是期望」〔GR25 §0 pp.2–3；SCHOLZE1252 §2 p.18〕。不能把「特征 $p$ 已证部分结果」写成「特征 $p$ 已证全部 GLC」。此外，证明的边界还包括：全局分歧（ramified）情形尚未证明；数域情形不由此证明覆盖。Scholze 在 Remark 1.9 中明确说，数域情形「这个策略在第一步就不可修复地断裂」，因为不存在 $X_{\mathbb F_q}$ 的类比〔SCHOLZE1252 §1 Remark 1.9 p.10〕。因此，「2024 年证明了 Langlands 猜想」这种说法若不加限定，至少会漏掉「几何、非分歧、特征 0、全局」这四个条件；若把「Langlands 猜想」理解为包含数域算术情形，则更是错误。

证明的工具与物理完全不同。Scholze 概括了三个关键成分：其一，Whittaker 系数的保守性（Færgeman–Raskin），用来探测所有 tempered/尖点层；其二，Kac–Moody 局部化，用 oper 从谱数据构造自守对象（这是 D-模设定中才有的操作，是「Galois 到自守」方向的来源）；其三，$\operatorname{LocSys}_{{}^LG}$ 的几何，特别是不可约局部系统轨迹虽然连通但仍可作插值论证〔SCHOLZE1252 §2 pp.18–19〕。这些工具都属于代数几何/表示论/导出代数几何，没有任何一步用到四维 S-对偶或六维理论。Ben-Zvi 2026 在 §6.2 中把物理关系作为「下游联系」来讲：KW07 的物理解释给出了几何 Langlands 的直觉与统一框架，2024 年证明之后的 Betti 自守层范畴具有映射类群作用、三维流形不变量、与 skein 模块的量子形变等物理相关结构；但这些是证明的**推论**或后续联系，不是证明的前提〔BENZVI26 §6.2 pp.29–30〕。这一点是本章最重要的边界。

从证明结构看，2024 年的工作是把 1990 年代以来几何 Langlands 的多条数学线索汇合起来。Scholze 在报告 §1 中回顾了 Langlands 纲领的「Weil 三栏」：数域、有限域上的函数域、代数闭域上的曲线；几何 Langlands 属于第三栏，而证明之后又能通过 Frobenius 的迹与第二栏的函数域情形联系起来〔SCHOLZE1252 §1 pp.1–2〕。证明的技术核心在 de Rham 设定：先用 Kac–Moody 局部化（在临界 level）从谱侧的 oper 构造自守侧对象，再用 Whittaker 系数的保守性探测尖点部分，用 Eisenstein/抛物诱导处理连续谱，最后用 $\operatorname{LocSys}$ 的几何与重数一定理把各块拼起来；Scholze 还专门讨论了谱作用、Beilinson 谱投影子、Frobenius 的迹等工具，这些工具使得「范畴等价」与「自守函数的谱分解」之间的对应可以被严格表述〔SCHOLZE1252 §5 pp.25–33；SCHOLZE1252 §7 pp.35–38；SCHOLZE1252 §8 pp.38–40；SCHOLZE1252 §9 pp.40–45；SCHOLZE1252 §10 pp.45–49；SCHOLZE1252 §11 pp.49–52；SCHOLZE1252 §12 pp.52–56〕。

在特征 0 下，de Rham、Betti、étale 三种设定的等价通过 Riemann–Hilbert 对应相互转换；在特征 $p$ 下，则先把曲线提升到 Witt 向量环的特征 0 泛纤维，再用退化论证；由于混合特征下 étale 层的奇异支撑理论仍有微妙之处，才出现开闭子集 $\operatorname{LocSys}'$ 而不是完整的 $\operatorname{LocSys}$〔SCHOLZE1252 §2 pp.18–19〕。Scholze §2 所列的这些论证是纯数学工具；据此本文编者判断，它们没有一步需要四维 S-对偶、六维 $(2,0)$ 理论、D-膜或手征代数，物理对象只在事后比较中出现〔编者按〕。

需要特别强调「重数一定理」与「Hecke 特征层」在 2024 年证明中的位置。GLC V 证明的是：对每个不可约局部系统，存在唯一的 Hecke 特征层（相差与一个向量空间作张量积）；这是对「点 → 特征层」这一物理预言最直接的数学兑现〔GLC5 §1〕。但这只是整个范畴等价的一个推论，而不是等价本身：完整的 2024 年定理说的是 $\operatorname{IndCoh}_N(\operatorname{LocSys}_{{}^LG})$ 与 $\operatorname{DMod}(\operatorname{Bun}_G)$（以及 Betti/étale 版本）之间的等价，它包含所有自守对象的谱分解、Hecke 作用的相容性、以及非本征对象的结构；物理上最简单的「点层/摩天层」对应只是这个等价的一个特例。把 2024 年证明概括为「证明了 KW06 的每个局部系统都有 Hecke 特征层」会严重缩小定理的内容；反过来，把它说成「证明了物理上的所有膜/边界条件对应」又会过度扩张——定理没有涉及 BAA/BBB 膜、qGL 或解析形式。

### 10.4 物理的地位：预言、检验与「物理证明」的误用

本节回答：物理推导在 2024 年数学证明旁边究竟处于什么位置。结论先行：物理推导提供了几何 Langlands 的机制、对象和大量正确预言（Hecke 特征层、Hecke 本征值、't Hooft/Wilson 的 S-对偶、Betti 版本、qGL、解析形式等），但它没有给出 2024 年定理的严格证明；反过来，2024 年的证明也没有「验证 KW06 的每一个物理步骤」。正确表述是：**数学证明与物理推导在对象/结构上高度吻合，但逻辑上独立**；「物理证明了几何 Langlands」与「2024 年证明验证了 KW06 的物理推导」两种说法都超出了这一关系。

物理推导「提供了什么」可以分四类。第一类是**对象与机制**：KW06 给出了自守侧 D-模、谱侧局部系统/Hecke 特征层、镜像对称与 Hitchin 模空间的统一图像；它预言了 Hecke 特征层 $F_E$ 的存在，后来 GLC V 的「重数一定理」证明了「对不可约局部系统存在唯一的 Hecke 特征层（相差张量一个向量空间）」这一较弱但精确的陈述〔GLC5 §1〕。第二类是**可计算检验**：Witten 2015 在不假设 S-对偶的情况下直接计算了一类最简磁本征膜与 't Hooft 本征值；Witten 2009 的 Nahm–Bogomolny 方程把 Nahm 极点、主 $\mathfrak{sl}(2)$ 与 Hecke 算符联系起来；GW21 在 $SU(2)$、$U(1)$ 等情形给出显式本征态与 oper 关系；G21 在亏格零构造了显式的 $K_3,K_4$。这些检验说明物理框架确实捕捉到了大量正确结构。第三类是**统一与延拓**：六维 $(2,0)$ 理论、四维边界条件、Betti 形式、量子形变（qGL）、解析形式（GW21）等都是物理框架自然给出、而在纯数学中需要单独发展的方向；Ben-Zvi 说「过去二十年的工作表明，随着我们关注越来越多被遗忘的物理结构，几何 Langlands 的所有关键特征以及新的特征都浮现出来」〔BENZVI26 §6.2 p.29〕。第四类是**对 2024 年证明的启发**：Betti 形式的几何 Langlands 部分受到 Kapustin–Witten 的启发，Betti/étale 版本在 2024 年定理中成立；但这不意味着证明使用了物理，只是说物理提出了正确的问题与对象〔BENZVI26 §6.2 pp.29–30〕。

物理推导「没有提供什么」同样重要。第一，它没有提供严格证明：KW06、GW21、FG20、G16 的论证都依赖物理假设（S-对偶、拓扑扭化、膜/边界条件范畴的量子化、$\sigma$-模型的存在性等），而这些假设本身没有被数学地构造或证明。第二，它没有提供一般分歧的完整处理：KW06 的原始构造是非分歧的，分歧版本由 Gukov–Witten 与 Witten 的后续工作讨论，但 2024 年证明仍不覆盖全局分歧；qGL 的分歧版本也只有物理构造，没有一般定理〔KW06 §1 p.5；K08QGL §6.3 pp.14–16〕。第三，它没有提供数学上的函子构造：物理上「把线算符映成 Hecke 函子」「把膜映成 D-模」是通过膜范畴/开弦空间的对应来论证的，但数学上需要定义这些范畴并证明函子的存在性与相容性；2024 年证明给出的是完全不同的代数几何构造。第四，它没有解决一般解析形式的严格化：GW21 的 Hilbert 空间、正定性、efk 横截性等仍是开放问题；G21 的顶点代数构造只在亏格零/特定情形。第五，它没有给出量子 Langlands 的一般定理：qGL 的一般情形仍是猜想，2024 年证明只处理 q=经典极限（普通几何 Langlands）的情形〔FG20 §1 p.2；KW06 §11.3 pp.201–202〕。

还可以从「技术细节为何不是小事」看出物理与数学的距离。物理文献常把 $\operatorname{Bun}_G$ 当作一个光滑的模空间，或把 $\mathcal M_H$ 当作整个 $T^*\operatorname{Bun}_G$；在数学上，$\operatorname{Bun}_G$ 是一个叠，$\mathcal M_H$ 有奇点且非紧，$T^*\operatorname{Bun}_G$ 只是在适当开集上的模型。Ben-Zvi 明确说，若把几何 Langlands 的谱侧写成 $\operatorname{QCoh}(\operatorname{LocSys}_{{}^LG})$，定理「按字面并不正确」，必须换成 $\operatorname{IndCoh}_N$（带幂零奇异支撑的归纳凝聚层）〔BENZVI26 §2.5 p.13；BENZVI26 §5.1 p.22〕。同样，GW21 在开头就指出，由于 $G_{\mathbb{C}}$、${}^LG_{\mathbb{C}}$ 及相关模空间非紧，严格说只能得到「部分拓扑场论」；膜与态空间可以定义，但四维配分函数能否对一般四维流形严格定义并不清楚，而且不同的渐近行为选择会导致 Betti、de Rham 等不同版本〔GW21 §1 p.4 脚注〕。这些看似「技术性」的问题直接决定了定理的陈述：物理上「取个空间、写个路径积分」的直观，在数学上必须替换为具体的叠、导出范畴、奇异支撑条件与紧化/边界条件。也正因为如此，物理推导即使给出了正确的对象预言，也不能直接转写成数学定理；反过来，数学定理的严格陈述也不能被简化为物理口号的逐字翻译。

正面地说，物理推导确实「猜对」了许多关键对象，这一点不应因为强调严格性而被抹杀。KW06 预言了每个局部系统应有对应的 Hecke 特征层，GLC V 的重数一定理证明了这一存在唯一性；KW06/W15 关于磁本征膜与 't Hooft 算符本征值的计算，在若干最简情形下被直接验证；W09N 用 Nahm 与 Bogomolny 方程解释了主 $\mathfrak{sl}(2)$ 与 oper 的出现；GW21 用膜量子化把 Hitchin 哈密顿量、Hecke 算符与手征代数放在同一个 Hilbert 空间上；G21 在亏格零给出了显式的 $K_3,K_4$ 与交织性质。更宏观地说，Betti 形式的几何 Langlands 受到 KW06 的物理图像启发，而 2024 年定理表明 de Rham、Betti、étale 三种形式在特征 0 下都成立；Ben-Zvi 也把「物理给出统一框架、预言许多对象与结构」视为几何 Langlands 吸引力的重要来源〔BENZVI26 §6.2 pp.29–30〕。这些成功说明物理推导不是空洞的类比，而是一个有预测力的研究纲领；但它们仍然是对象层面的预言，而不是对定理的证明。物理推导的「证据」与数学证明的「证明」是两种不同的可靠性来源；在综述中把二者并列陈述，并明确指出它们各自的边界，比简单地抬高一方或贬低一方更准确。

2024 年证明之后还出现了一些「物理式」的推论，值得作为例子。Ben-Zvi 说，由于 Betti 自守层范畴已被证明是几何 Langlands 的一侧，它现在具有映射类群作用与简单的切割—粘贴规则；特别地，对三维流形 $M$ 可以定义「$M$ 上的自守形式」向量空间 $A_G^{\mathrm{Betti}}(M)$，它可以通过 Heegaard 分解等技术用曲面上的自守层范畴计算，并满足一个 Langlands 对偶，与特征簇 $\operatorname{Loc}_{{}^LG}(M)$ 上的函数空间（的叠化、导出化版本）对应；在量子形变下，这些空间与三维流形的 skein 模有关〔BENZVI26 §6.2 pp.29–30〕。这些结构在 KW06 的四维 TQFT 框架中是自然预期的，但它们的严格存在性是在 2024 年证明之后才成为数学定理的推论；它们不是 KW06 的证明，也不是 2024 年证明的出发点。把它们作为「物理预言被数学兑现」的例子，比把它们说成「物理证明了数学」更准确：物理提出了一个带有三维流形算子的 TQFT 框架，数学证明了底层范畴等价，从而使得这个框架中的某些对象获得了严格定义。这也说明物理与数学之间可以是「交替推进」的关系：物理提出对象与结构，数学建立严格地基，新的数学结构又反过来支持更多的物理直觉；但这不等于二者互为证明。

最后，可以用一个反例说明「物理推导不是证明」：物理文献有时会把谱侧写成「$\operatorname{LocSys}$ 上的凝聚层」或「$\operatorname{QCoh}$」，把 $\mathcal M_H$ 写成整个 $T^*\operatorname{Bun}_G$，把 $\operatorname{Bun}_G$ 当作光滑模空间；这些简化在物理直觉上通常无害，但在数学陈述中必须修正为叠、奇点、幂零奇异支撑与适当的导出范畴〔BENZVI26 §2.5 p.13；BENZVI26 §5.1 p.22〕。如果物理推导真是数学证明，它就不应该需要这些修正；正因为它是物理推导，它才可以在「物理上等价」的意义下使用这些简化，而把严格化留给数学。反过来，数学证明也不应该被要求去逐条「验证」物理推导中的这些简化，因为它从定义开始就是另一套语言。

如果要把一条物理推导升级为数学证明，至少需要补齐哪些环节？以 KW06 的几何 Langlands 为例：首先需要严格定义四维 $\mathcal N=4$ 超杨–米尔斯理论及其 GL 扭化（或至少严格定义扭化后得到的四维 TQFT 及其边界条件范畴）；其次需要构造出 Hitchin 模空间上的 A-膜/B-膜范畴，并证明它们与 $\operatorname{Bun}_G$ 上的 D-模、$\operatorname{Loc}_{{}^LG}$ 上的凝聚层之间的对应；第三需要给出从四维 S-对偶到二维镜像对称的严格推导，并证明镜像对称把相应的膜范畴等价；最后还需要处理非紧性、奇点、叠结构、幂零奇异支撑、以及不同版本（de Rham/Betti/étale/Dolbeault）之间的关系。这些环节中的每一个都远非显然；2024 年的纯数学证明正是绕开了四维规范理论与膜范畴，直接从代数几何/表示论的定义出发构造了所需的等价。因此，物理推导的「可信度」与数学证明的「严格性」并不是同一维度的标准：物理推导很有说服力，并不等于可以跳过上述任何一步把它称为证明；数学证明没有使用物理语言，也不等于否认物理推导在发现问题、提出对象与提供直觉上的价值。

也正因如此，「物理证明」这个说法不准确。物理推导可以非常有说服力，可以给出精确的预言，可以被后来的数学定理证实其中一部分，但它本身不是数学证明；数学证明可以证实物理预言的某些对象存在，但它并不因此变成对物理推导的「验证」——因为它使用的是另一套定义、另一套范畴和另一套逻辑。对 2024 年定理与 KW06 的关系，最准确的表述是：KW06 给出的自守侧/谱侧对象以及 Hecke 作用，与 2024 年定理中的定义在对象层面一致；KW06 预言的 Hecke 特征层在定理中作为「点支撑对象」的像出现；但 2024 年定理证明的是整个范畴的等价，比「每个点构造一个特征层」丰富得多，它包含了所有自守对象的谱分解、Hecke 作用的相容性、以及重数一定理等 KW06 没有系统处理的内容。因此，「2024 年证明了 KW06 的每个物理步骤」与「物理推导证明了 2024 年定理」都是错误的；本文编者判断：二者在对象与结构上相互印证，但逻辑独立；BENZVI26 §6.2 pp.29–30 讨论的是证明之后的下游物理联系，而非证明前提〔GLC5 §1〕。

### 10.5 2024 年之后：正特征、Betti/étale、解析形变与开放问题

本节回答：2024 年之后几何 Langlands 的现状如何，哪些问题已经解决、哪些只是部分进展、哪些完全开放。结论先行：在「普通、特征 0、处处非分歧、全局」的范畴化几何 Langlands 中，de Rham、Betti、étale 三种形式已证；特征 $p$ 只有部分结果；分歧、数域、相对 Langlands、Dolbeault/twistor 版本、qGL 与解析形式的严格化仍未解决。2024–2026 年的新工作主要沿四个方向展开：特征 $p$ 的推广、Betti/étale 与凝聚层形式的比较、解析/量子的形变、以及相对 Langlands。

第一，特征 $p$。前文已述，GR25 证明了开闭子集上的部分结果，$SL_n/GL_n$ 情形已知 $\operatorname{LocSys}'=\operatorname{LocSys}$，一般群仍是期望〔GR25 §0 pp.2–3；SCHOLZE1252 §2 p.18〕。在此之后，是否能把 $\operatorname{LocSys}'$ 推广到一般 $G$、是否能去掉 $p$ 的常数限制，仍是活跃问题。

第二，Betti/étale 与 de Rham 的关系。2024 年定理在特征 0 下同时覆盖 de Rham、Betti、étale 三种设定；Betti 形式在数学上由 Kapustin–Witten 的物理图像启发，但在 2024 年证明中，de Rham 是主要的工作设定，Betti/étale 通过 equivalence 得到〔SCHOLZE1252 §2 pp.18–19；BENZVI26 §2.5 p.13〕。Ben-Zvi 还指出，物理上的超对称 BPS 膜对应数学上的 Hodge/twistor 结构，这提示了 Dolbeault 版本与 motives 的联系；但 Dolbeault/twistor 版本的完整定理并不在 2024 年五部曲的陈述中〔BENZVI26 §6.2 p.30〕。

第三，解析/量子形变。2024 年的证明处理的是普通几何 Langlands（qGL 的经典极限），并未证明 qGL；FG20 的一般 qGL 猜想、GW21 的解析形式、G21 的亏格零顶点代数构造，都是物理/数学的并行发展。Gaiotto–Teschner 2024（arXiv:2402.00494）提出解析几何 Langlands 的一参数形变：他们把 $H_3^+$ WZNW 模型的配分函数解释为球向量波函数，把 Verlinde 线算符解释为量子化 skein 代数的表示，并猜想这个作用生成 Hilbert 空间的一组基；这是明确的 proposal，不是定理〔GT24 §1 p.4；摘要〕。Aganagic–Frenkel–Okounkov 2025（arXiv:2510.20948）综述了他们此前证明的一个结果：对每个单边李代数，变形 $W$-代数 $W_{q,t}(\mathfrak g)$ 的变形共形块空间与量子仿射代数 $\widehat{\mathfrak g}$ 的变形共形块空间之间存在典范同构，并把它解释为 qGL 的 q-形变；他们提出到非单边情形的推广，但那是 proposal〔AFO25 §1 pp.1–2；摘要〕。

Dolbeault/twistor 版本值得单独多说几句，因为它最容易被物理读者误以为「反正都是 D-模」。物理上，$\mathcal M_H$ 是超凯勒流形，除了复结构 $I$ 的 Higgs 丛解释外，还有 $J,K$ 与整族复结构；带更多超对称的 BPS 膜在数学上对应 Hodge/twistor 模、而不是普通的 D-模。Ben-Zvi 在讨论物理与 2024 年证明的关系时说，超对称 BPS 膜让 Higgs 丛/局部系统的模空间从全纯辛结构增强为超凯勒结构，并让 $\operatorname{Bun}_G$ 上的层论从 D-模增强为 Hodge 或 twistor 模；这提示了几何 Langlands 与 motives（motivic sheaves）的联系，因为 motives 像 BPS 膜一样有不同的实现（de Rham、Betti、Dolbeault、étale）〔BENZVI26 §6.2 p.30〕。但是，2024 年 GLC I–V 证明的是 de Rham/Betti/étale 的范畴等价；Dolbeault 版本（以及更精细的 Hodge/twistor 结构）并不包含在该定理的陈述中。物理上的「Hodge/twistor 增强」是一个有启发性的方向，它甚至可能比已证定理更接近超对称物理的全部结构；但它不是 2024 年定理的推论，也没有在一般情形下被证明。把「D-模等价已证」说成「所有物理 BPS 膜/Hodge 结构都已严格化」，是把一个已经很强的定理再扩大一圈的典型误读。

这些工作与 2024 年五部曲是不同层面的：前者是 qGL/解析 GL 的形变与构造，后者是普通几何 Langlands 的范畴化定理。具体地说，AFO25 所证明的是「对每个单边李代数，$W_{q,t}(\mathfrak g)$ 的变形共形块空间与 $\widehat{\mathfrak g}$ 的变形共形块空间之间的典范同构」，并通过 Nakajima quiver 簇的量子 K-理论与 6d little string 理论来解释它；这是一个在特定变形参数、单边情形下的精确结果，但它不是一般 qGL 范畴等价的证明，也不是 2024 年普通几何 Langlands 定理的替代或延伸〔AFO25 §1 pp.1–2〕。GT24 的「一参数形变」同样是一个提案：作者猜想 Verlinde 线算符生成的表示构成 Hilbert 空间的一组基，但这个猜想本身没有被证明〔GT24 §1 p.4〕。在综述中引用这些工作时，应明确它们各自的「已证/提案/猜想」地位，而不要用「2024 年之后量子 Langlands 已被证明」这类笼统说法。

第四，分歧与相对 Langlands。全局分歧的几何 Langlands 尚未证明；物理上，KW06 的分歧版本、Gukov–Witten 的驯顺分歧、Witten 2007 的野分歧、以及 2021 年后关于解析分歧的工作，都提供了丰富的物理图像，但数学上一般分歧情形仍是开放的〔KW06 §1 p.5；K08QGL §6.3 pp.14–16〕。相对 Langlands 则由 Ben-Zvi–Sakellaridis–Venkatesh 等人的工作系统化，Ben-Zvi 2026 把它作为几何 Langlands 的一个延伸方向介绍，但它不是 2024 年定理的直接推论〔BENZVI26 §5.2 pp.22–23〕。数域情形也不由 2024 年证明覆盖，Scholze 明确指出需要全新的想法〔SCHOLZE1252 §1 Remark 1.9 p.10〕；局部 $p$-进与实数的几何化（Fargues–Scholze、Ben-Zvi–Nadler 等）是另外两条线，不应与全局数域情形混为一谈。

这里要把「已解决」与「未解决」按问题本身分清，而不能按旧综述的开放问题清单机械照搬。就**普通、特征 0、处处非分歧、全局**的范畴化几何 Langlands 而言，一般约化群、任意亏格的光滑射影曲线、非单边群都已包含在 2024 年定理中；de Rham、Betti、étale 三种设定也都成立。因此，「一般群」「高亏格」「非单边」不再是这个定理的开放问题；它们在 **qGL/解析 GL** 或 **分歧情形** 中才仍然开放。反过来，2024 年定理没有处理：全局分歧（ramified）、特征 $p$ 的一般群、数域、相对 Langlands、Dolbeault/twistor 版本、算子/解析形式、以及 qGL 的一般参数。把「已证定理的推论」说成「仍待证明」，或把「qGL 的开放问题」说成「2024 年定理的漏洞」，都是不准确的。另一个容易混淆的点是「非单边」：2024 年定理对非单边群成立（de Rham/Betti/étale 的一般陈述），而 AFO25 讨论的「非单边推广」是 **二参数变形 Langlands 对应** 的推广，属于 qGL/变形理论，不是普通几何 Langlands 的遗漏；两者的层级不同〔AFO25 §1 pp.1–2；SCHOLZE1252 §2 p.18〕。

相对 Langlands 也值得单独说明。普通 Langlands 主要关心自守表示/自守层的谱分解，而相对 Langlands 关心的是带额外对称群作用的「测量」问题：给定一个约化群 $H$ 作用在空间上，研究相应的谱分解与 $L$-函数；Ben-Zvi 把它称为「测量」，并指出它已经被 Ben-Zvi–Sakellaridis–Venkatesh 等人的工作系统化〔BENZVI26 §5.2 pp.22–23〕。相对 Langlands 与 2024 年证明的关系是：几何 Langlands 的定理为它提供了部分工具与直觉，但相对情形涉及额外数据（$H$ 的作用、边界条件/周期），并不由普通 GLC 定理直接推出；物理上，相对 Langlands 对应的是带边界条件/缺陷/界面的量子场论，这与 §9 的边界条件路线有亲缘关系，但没有一个像 KW06 那样成熟的四维规范理论推导〔BENZVI26 §5.2 pp.22–23；BENZVI26 §6.2 pp.29–30〕。此外，2024 年定理还与函数域算术有重要联系：Scholze 指出，把几何 Langlands 等价与 Frobenius 的迹结合，可以给出函数域上一些基本 Langlands 问题的精确答案〔SCHOLZE1252 §1 p.2；SCHOLZE1252 §2 p.19〕；但这是由几何定理推出的算术应用，不是数域情形的证明。把「几何 Langlands 已证」「函数域 Langlands 获得精确答案」「数域 Langlands 被证明」区分开，是理解 2024 年证明意义与边界的必要一步。

从技术上看，2024 年证明与 qGL 之间还有一个「临界能级」的鸿沟。普通几何 Langlands 的证明大量使用临界 level 的仿射 Kac–Moody 局部化：Scholze 把 Kac–Moody localization 列为证明的三个关键成分之一，并指出这是 D-模设定中才有的操作，是「Galois 到自守」方向的来源〔SCHOLZE1252 §2 pp.18–19〕。而 qGL 恰恰是把能级/扭化参数从临界值移开：FG20 的 $\kappa$ 是相对于临界值的位移，AFO25 的变形 $W$-代数也是把能级从临界值 $\hat k=-\hat h^\vee$ 移开并用 $\beta$ 参数化〔FG20 §1 p.2；AFO25 §1 p.1〕。因此，2024 年证明所依赖的临界 Kac–Moody 局部化在 qGL 的一般参数下并不直接可用；这从技术上解释了为什么普通 GLC 的证明不能被自动推广到 qGL。反过来，qGL 的物理构造（K08QGL、FG20、G21）大量依赖临界级与谱流、W-代数等结构，而这些结构在数学上也需要单独处理。把「2024 年用了 Kac–Moody 局部化」误读为「2024 年证明了 qGL」，是对证明所处能级的忽略；把「qGL 是 2024 年定理的极限」当成「qGL 已证」，同样是把参数化的方向弄反了。

GLC V 自己在 §0.4 中列出了「本文没有做」的邻近问题，这份清单比二手概括更直接：带 Iwahori 分歧的几何 Langlands、量子几何 Langlands、局部野分歧几何 Langlands、全局野分歧几何 Langlands、正特征曲线的受限 $\ell$-adic 层几何 Langlands、以及 Fargues–Fontaine 曲线上的几何 Langlands〔GLC5 §0.4〕。这与前文的边界完全一致：2024 年五部曲完成的是全局、非分歧、特征 0 的普通几何 Langlands；qGL、分歧、正特征全部情形、数域/局部算术对应都不在已证范围内。GLC V 还指出，即使在本文的全局、非分歧、de Rham 设定中，作者仍觉得有更多结构值得直接从自守层本身（而不是通过它们的「影子」）来理解，例如从 Whittaker 系数直接恢复尖点 D-模、以及用 oper 空间的可缩性给出另一种证明〔GLC5 §0.4〕。这段话对于读者理解「证明完成」的含义很重要：一个数学定理的完成不等于所有相关问题都被解决，也不等于所有物理上自然的推广都已严格化；GLC V 的作者自己就明确区分了「已证的全局非分歧情形」与「尚未做的量子、分歧、正特征、局部/算术情形」。

| 问题 | 现状（据已核来源） | 依据 |
|---|---|---|
| 特征 0、非分歧、全局范畴化 GLC | 已证；de Rham、Betti、étale 均成立 | SCHOLZE1252 §2 p.18 |
| 特征 $p$ 一般 $G$ | 部分；$p$ 充分大、开闭子集 $\operatorname{LocSys}'$；$SL_n/GL_n$ 已知 | GR25 §0 pp.2–3；SCHOLZE1252 §2 p.18 |
| 全局分歧 | 未证 | SCHOLZE1252 §1 Remark 1.9 p.10（数域）；GLC I–V 范围 |
| 数域全局 | 不适用；需新想法 | SCHOLZE1252 §1 Remark 1.9 p.10 |
| 量子几何 Langlands（一般参数） | 猜想/物理构造；部分低秩/亏格零结果 | FG20 §1 p.2；G21 §1 pp.1–2 |
| 解析几何 Langlands | 物理框架与部分结果；正定性、EFK 猜想等未决 | GW21 摘要；§3.1 pp.25–27 |
| 解析/量子形变（2024–2025） | GT24 提案；AFO25 对单边已证变形共形块同构，非单边为推广 | GT24 §1 p.4；AFO25 §1 pp.1–2 |
| 相对 Langlands | 独立发展议程，不属 2024 定理推论 | BENZVI26 §5.2 pp.22–23 |
| Dolbeault/twistor 版本 | 2024 定理未覆盖；与物理 BPS/Hodge 结构相关 | BENZVI26 §6.2 p.30 |

### 10.6 小结：物理与数学的边界

把 §10 的结论压缩成几句话：GW21 是一部物理论著，它把几何 Langlands 的解析版本「放进规范场论框架」，给出的是解释、构造、推导与猜想；它的价值在于把 Hitchin 哈密顿量、oper、Hecke/'t Hooft 算符、BAA 边界条件、手征代数与辛玻色子组织成一个可计算的物理图像，而不是证明了一个数学定理。2024 年的 GLC I–V 则是纯数学的证明，它证明了特征 0、非分歧、全局的范畴化几何 Langlands，并给出 de Rham、Betti、étale 三种形式；特征 $p$ 只有部分结果，分歧与数域情形未覆盖。两者在对象上互相印证（Hecke 作用、特征层、谱分解），但在逻辑上彼此独立。物理推导的预言可以被数学定理「兑现」一部分，但物理推导不因此成为证明，定理成立也不等于它「验证了物理推导的每一步」。对于仍未解决的 qGL、解析形式、分歧、相对 Langlands 与 Dolbeault/twistor 版本，物理图像仍然是最重要的启发来源之一；把它当作启发是正当的，把它当作定理则不是。

给下一章的接口：本章在 §9 只讨论了非分歧主线上的量子 Langlands、六维起源与边界条件；分歧（驯顺与野分歧）、Nahm 极点的完整技术、曲面算子、四维拓扑场论中的线/面缺陷以及纽结与 Khovanov 同调等更远的物理路线，留待 §11 展开。本章中已经出现但未展开的概念——Nahm 极点与主 $\mathfrak{sl}(2)$ 嵌入、Kac–Moody 临界级与谱流、边界条件的接合、曲面上手征代数的共形块——在那里会以更技术的方式重新出现；读者应把本章的「物理图像 + 已知边界」当作下一章技术细节的框架，而不是把本章的结论当作 §11 的替代。特别地，§11 会讨论 2024 年证明尚未覆盖的全局分歧情形，以及 Witten 2007 的野分歧、Gukov–Witten 的曲面算子等物理构造；这些构造与本章的六维/边界条件路线有交叉，但同样不是对几何 Langlands 的数学证明。

## 本章小结与易错点

1. **$\Psi$ 不是 $\tau$，也不是 D-模的扭化参数 $q$**。$\Psi$ 是四维 GL 扭化 TQFT 族的典范参数，取值 $\mathbb{CP}^1$；$\tau$ 是规范耦合；$q$（K08QGL）是 $\operatorname{Bun}_G$ 上 D-模的线性扭化参数；FG20 的 $q=e^{\pi i/\kappa}$ 又是量子群参数。只有在 $t=0,\theta=0$ 的特殊截面上，才有 $\Psi=\bar\tau=-i\operatorname{Im}\tau$ 与 K08QGL 的 $q=\bar\tau$；不能把这个等式当成一般关系〔KW06 §3.5 pp.35–37；K08QGL §1 pp.2–3；FG20 §1 p.2；FG20 §3 p.22〕。
2. **「量子 Langlands」不是 2024 年已证的定理**。K08QGL 是物理推导；一般 qGL 在 FG20 中明确写为猜想性等价；2024 年 GLC I–V 证明的是普通（非量子）、特征 0、非分歧、全局的范畴化几何 Langlands。不要把「qGL」「解析 GL」「2024 证明」混成同一件事〔FG20 §1 p.2；SCHOLZE1252 §2 p.18〕。
3. **六维 $(2,0)$ 构造不是几何 Langlands 的证明**。W09-6D 用六维理论解释四维 S-对偶，再把 S-对偶作为 GL 的物理起源；六维理论本身没有拉氏量、没有严格构造，W09-6D 的 §5 讨论的是复曲面（四维流形）上的类比，不是原始曲线 $C$ 上的证明〔W09-6D §1 pp.1–4；W09-6D §4 pp.9–15；W09-6D §5 pp.15–28〕。
4. **$T^2$ 的模群与四维 S-对偶的 $\mathrm{SL}(2,\mathbb{Z})$ 要区分又联系**。在六维紧化中，$T^2$ 的几何模变换（交换两个圆）诱导四维 $\tau\mapsto-1/\tau$ 与 $G\leftrightarrow{}^LG$；但四维 S-对偶是量子对偶（经典作用量不显现），不是把某个经典场论对称性直接搬下来。两者是同一个对偶在不同维度的表现，不能把「$T^2$ 的几何对称性」当成「四维 S-对偶已被证明」〔W09-6D §4 pp.9–11；KW06 §2.2 pp.11–14〕。
5. **不要把 W09-6D 的 $(0,2)$ 记号与标准 $(2,0)$ 记号当成两个理论**。W09-6D 原文用 $(0,2)$ 称呼六维超共形理论，现代文献通常写 $(2,0)$；本文统一用 $(2,0)$，但引用 W09-6D 时要说明其原文记号〔W09-6D §4 p.9；W09-6D §4.1 pp.12–13〕。
6. **边界条件/S-对偶给出的是物理对应，不是已证函子**。GW08B/GW08SD 给出半 BPS 边界条件的构造与 S-对偶规则；G16 把 Dirichlet 与其 S-对偶分别对应到局部系统和 Hecke 特征层，但这是物理期望，并在论文中明确列为 open/expectation；FG20 的接合顶点代数、共形块与 qGL 函子同样包含明确猜想〔GW08B §1 pp.3–4；G16 §1 pp.1–2；G16 §1.3 p.7；FG20 §2.3 pp.10–11；FG20 §4.1 pp.29–31〕。
7. **GW21 的「解析」不是「已严格化」**。GW21 摘要把自己定位为「a gauge-theoretic interpretation」；Hitchin 哈密顿量量子化、BD 抽象谱等属于数学输入/已有结果，但具体本征态由 $\Upsilon$ 参数化、Hilbert 内积正定性、EFK 横截性、Nahm 极点 $W$-代数识别等是物理推导或猜想〔GW21 摘要；GW21 §3.1 pp.25–27；附录 B pp.90–97〕。
8. **2024 年定理的范围不能扩大**。已证的是特征 0、处处非分歧、全局、范畴化几何 Langlands（de Rham/Betti/étale）；特征 $p$ 只有部分结果，全局分歧未证，数域情形不适用；并且谱侧必须用 $\operatorname{IndCoh}_N$（带幂零奇异支撑）而不是 $\operatorname{QCoh}$〔SCHOLZE1252 §2 p.18；SCHOLZE1252 §1 Remark 1.9 p.10；GR25 §0 pp.2–3；BENZVI26 §2.5 p.13；BENZVI26 §5.1 p.22〕。
9. **2024 年证明不验证 KW06 的每一步；按本文编者判断，它与物理推导逻辑独立**。Scholze §2 所列的证明工具是 D-模、Kac–Moody 局部化、Whittaker、Eisenstein、归纳凝聚层等纯数学工具〔SCHOLZE1252 §2 pp.18–19〕；据此本文编者判断，它与 KW06 在对象/结构上对应，但逻辑独立。正确表述是「相互印证」，不是「物理证明」或「定理验证了物理推导」；BENZVI26 §6.2 pp.29–30 讨论的是事后联系〔编者按〕。

## 本章关键断言核对表

| 断言 | 出处简称/节/页 | 类型 |
|---|---|---|
| 四维 GL 扭化理论只依赖典范参数 $\Psi\in\mathbb{CP}^1$；$S:\Psi\mapsto-1/(n_g\Psi)$，$T:\Psi\mapsto\Psi+1$；标准 GL 比较 $\Psi=\infty$ 与 $0$，离开两端点得到推广 | KW06 §3.5 (3.50)–(3.54) pp.35–37；§2 p.13；§11.3 pp.201–202 | 物理推导（作用量上同调论证） |
| qGL 猜想：$qGL$ 扭化 D-模范畴在 ${}^Lq=-1/(n_gq)$ 时等价；$q\to\infty$ 退化到经典 GL | K08QGL §1 (1) pp.2–3 | 数学猜想＋物理推导（K08 为物理推导） |
| 在 $t=0,\theta=0$ 时 K08 的 $q=\bar\tau=-i\operatorname{Im}\tau$ 为纯虚；此时无 Wilson/'t Hooft 线，但有曲面算子 | K08QGL §1 pp.2–3；§5 pp.11–12；§6.1 pp.13–14 | 物理推导 |
| 六维 $(2,0)$ 理论在 $T^2$ 上紧化给出四维 $\mathcal N=4$；$\tau=iR/S$，交换两圆给 $\tau\mapsto-1/\tau$ | W09-6D §4 pp.9–11 | 物理推导 |
| 六维共形块在 S-对偶下按 Fourier 变换作用：$Z_b(-1/\tau)=C\sum_a e^{2\pi i(b,a)}Z_a(\tau)$ | W09-6D §4.1 (4.11)–(4.12) pp.13–14 | 物理推导 |
| GW08B 构造半 BPS 边界条件、Nahm 极点与 Nahm 方程模空间；GW08SD 研究其 S-对偶，指出其与三维规范理论镜像对称密切相关 | GW08B §1 p.3；§2 p.5；§2.4 p.23；§3 p.30；§3.9 p.67；GW08SD §1 pp.4–5 | 物理构造/推导 |
| Dirichlet 边界条件 $D$ 的 S-对偶 ${}^LD$ 应映到 Hecke 特征层/本征膜 | G16 §1 pp.1–2；§1.1 pp.5–6 | 物理推导/期望 |
| 接合 $B_1\to B_2$ 给出顶点代数；Neumann→affine KM，Dirichlet→Weyl，Nahm→$W$-代数；共形块给扭化 D-模 | FG20 §2.2 p.9；§3.7 pp.24–26；§3.8 pp.27–29 | 物理构造＋数学猜想 |
| qGL 的一般范畴等价在 FG20 中是猜想；阿贝尔情形有已知严格结果 | FG20 §1 p.2 及脚注 1 | 数学猜想（部分情形定理） |
| G21 在亏格零构造 $K_3,K_4$，显式验证其被三组/四组 Gaudin 哈密顿量湮灭 | G21 §1 pp.1–2；§3.1 p.22；§5.1 pp.30–31 | 数学显式计算/构造 |
| GW21 是解析几何 Langlands 的规范场论解释（原文用 \emph{interpretation}），不是证明 | GW21 摘要；§1 p.4 | 作者自我定位 |
| GW21：Hitchin 量子代数的抽象谱是 oper 簇 $L_{\mathrm{op}}$（BD 定理）；具体本征态由 $\Upsilon$ 参数化是物理推导/猜想 | GW21 §3.1 pp.25–27；附录 B pp.90–97 | 数学定理（抽象谱）＋物理推导/猜想（具体本征态） |
| 2024 年 GLC I–V 在特征 0 证明非分歧全局几何 Langlands；de Rham/Betti/étale 均成立 | SCHOLZE1252 §2 p.18；GLC1–GLC5 §1 | 数学定理 |
| 特征 $p$ 部分结果：$p$ 充分大、开闭子集 $\operatorname{LocSys}'$；$SL_n/GL_n$ 已知相等 | GR25 §0 pp.2–3；SCHOLZE1252 §2 p.18 | 数学定理（部分） |
| 数域情形不适用；全局分歧未证 | SCHOLZE1252 §1 Remark 1.9 p.10；§2 p.18 | 现状/边界（非定理） |
| 2024 年证明不验证 KW06 每一步；Scholze §2 所列工具为纯数学，本文编者判断二者逻辑独立 | SCHOLZE1252 §2 pp.18–19；BENZVI26 §6.2 pp.29–30 | 编者判断（据工具清单与综述） |
