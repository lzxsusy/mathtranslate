# 第 4 讲：Langlands 纲领作为电磁对偶——余维一缺陷、周期与 L 函数

| 项目 | 内容 |
| --- | --- |
| 讲者 | David Ben-Zvi |
| 课程 | *The Langlands Program as Electric-Magnetic Duality*（4 讲） |
| 讲次 | 4/4 |
| 日期 | 2022-08-05 11:15–12:15（英国时间） |
| 时长 | 01:15:40 / 4540 s |
| 录像 | Bilibili BV18U4y1e78w（cid 798821474）；YouTube z2wY5fl9QFE |
| 活动 | Isaac Newton Institute（Cambridge）工作坊 NC2W01 *Making the bridge: Exploring new connections between number theory and physics*（2022-08-01 至 08-05） |
| 地点 | Isaac Newton Institute，Cambridge |
| 整理依据 | faster-whisper large-v3 原始 ASR 153 段（末段结束于 4539.83 s）；每 60 秒一帧的联络表与定点抽帧；`source/BLK-007_p04_fixes.tsv`（70 条）；讲者提到的 Ben-Zvi–Van Dyke 课程笔记（仅作术语核对，不是本讲逐字稿或页面锚点） |

## 导读

本讲要回答的问题是：在前三讲把 Langlands 对应写成四维拓扑场论 $A_G\leftrightarrow B_{G^\vee}$ 之后，余维一（即三维）缺陷——界面与边界条件——在这个图景中扮演什么角色？它们能否同时编码自守形式的周期与 Galois 表示 L 函数的特殊值，并把相对 Langlands 纲领纳入其中？

**核心结论（整理者概括，约 200 字）：** 讲者在与 Yiannis Sakellaridis、Akshay Venkatesh 的合作工作（BZSV）中提出：相对 Langlands 纲领应被理解为“带边界条件的 Langlands 纲领”。$A_G$ 侧的边界条件由 Hamilton $G$-空间 $M$ 经自守量子化得到，记为 $P_M$，它编码自守形式的周期；$B_{G^\vee}$ 侧的边界条件由对偶的 Hamilton $G^\vee$-空间 $M^\vee$ 经谱量子化得到，它编码 Galois 表示 L 函数的特殊值。基本猜想是 $P_M$ 与 $L_{M^\vee}$ 在电磁对偶下互换；物理依据是 Gaiotto–Witten 对 $N=4$ 超对称 Yang–Mills 边界条件电磁对偶的研究。为作出可检验的陈述，讲者把范围限制在仿射光滑、带有缩放辛形式的 $\mathbb C^\times$ 作用、且不变函数 Poisson 交换的“超球簇”（hyperspherical variety），并猜想此类在 $M\mapsto M^\vee$ 下自对偶、$M^{\vee\vee}\simeq M$。在至少一个例子上，对偶把 Gan–Gross–Prasad 周期与 theta 对应的数据互换（$SO(2n)\times SO(2n+1)$ 与 $Sp(2n)\times SO(2n)$）。

**一句话概括：** 把相对 Langlands 纲领写成四维拓扑场论中“带边界条件的 Langlands 对应”：余维一的边界条件由 Hamilton 空间 $M$ 标记，$A$ 侧给出周期、$B$ 侧给出 L 值，电磁对偶把两者互换。

## 论证线

1. 开场重访两侧：$A_G$ 是自守的、代数几何的、磁性的一侧，$B_{G^\vee}$ 是 Galois（谱）的、拓扑的、电性的一侧。上一讲按维数考察缺陷：一维线算子对应 Hecke 算子与迹函数，二维曲面算子对应分歧与级结构；本讲转到余维一（三维）缺陷，最简单的实现是界面。[t=00:00:38]
2. Langlands 函子性的位置：对偶群同态 $H^\vee\to G^\vee$ 诱导 Galois 表示（局部系统）空间的映射，在对偶下应给出自守理论 $H$ 到 $G$ 的界面；但 $H$ 与 $G$ 之间不必有同态，所以这远非显然的构造，Eisenstein 级数理论是少数可以写出的情形。[t=00:06:57]
3. 界面与边界条件：两个 TQFT 的界面是在分块流形上取值的一类态射，$M\times I$ 中放入界面给出 $Z(M)$ 之间的映射；取平凡理论可把界面看成 $Z\otimes W^{\mathrm{op}}$ 的边界条件。代数类比是 $A$-$B$ 双模与 $A\otimes B^{\mathrm{op}}$-模、或 $A$-模范畴到 $B$-模范畴的函子。[t=00:09:48]
4. 边界条件给出完整结构：数域上给自守形式或线性泛函，局部域上给表示，三维流形给向量空间中的元素，二维流形给范畴中的对象；去掉有限个素数（纽结）的配边给出与 theta 级数同型的算子，并应有电磁对偶的另一侧。[t=00:16:39]
5. BZSV 的执行摘要：相对 Langlands = 带边界条件的 Langlands；$P_M$ 编码周期、$L_{M^\vee}\in B_{G^\vee}$ 编码 L 函数特殊值；来自 Gaiotto–Witten 的物理，这里用拓扑版本，$M$ 是带 $G$ 作用的 Hamilton 全纯辛簇，自守量子化是几何量子化的高阶版本，其特殊情形为 Weil 表示。[t=00:22:03]
6. 周期：$H\subset G$ 的积分；模形式的常项对应 $H=N$，$T=\operatorname{diag}\subset SL(2)$ 的 $T$ 周期即 Hecke 周期给出尖点形式的 $L$ 函数；更一般有 Gan–Gross–Prasad、对称子群、Eisenstein 级数等球子群例子；局部问题是 $L^2(G/H)$ 的 Plancherel 分解。[t=00:28:41]
7. 扩大周期类：Riemann ζ 是 theta 的 Mellin 变换；Tate 论文把 $\mathbb G_m$ 作用在 $\mathbb A^1$ 上的调和分析变成 Abel L 函数，$X$ 可以为球簇；Whittaker 周期和 theta 对应（Weil 表示但辛群不保持极化）迫使把 $X$ 换成 Hamilton $G$-空间 $M=T^*X$，再限制到超球簇并猜想自对偶。[t=00:38:02]
8. Galois 侧：$L$ 因子的几何级数解释为 $\operatorname{Sym}^\bullet V$ 上的分次迹，从而 $\operatorname{Sym}^\bullet V=\mathcal O(V^\vee)$ 揭示隐藏的簇；函数方程要求 $V\oplus V^\vee$ 的对称性，两个方向的纤维积给出 $M^\vee=T^*X^\vee$。猜想 $P_M$ 对应 $B_{G^\vee}$ 侧由 $M^\vee$ 给出的边界条件，局部几何情形可恢复 $M^\vee$，整体情形给 L 值与周期的对应；GGP 与 theta 数据互换。[t=00:54:01]

## 主题小节

### 第 1 节 开场：从各维缺陷到余维一缺陷（00:00:00–00:03:41，第 0–7 段）

**本节要回答的问题**

上一讲的缺陷谱给今天的讨论准备了什么？为什么今天要从余维一缺陷讲起？

**板书与口述要点**

- 讲者致谢，并回顾两个理论：$A_G$ 是自守的、代数几何的、磁场的一侧；$B_{G^\vee}$ 是 Galois（谱）的、拓扑的、电场的一侧。上一讲按维数看缺陷：零维（局部算子）在规范理论中不多，难以找到实际表现；一维线算子（制造磁单极或测量联络的和乐）对应 Hecke 算子与各类迹函数，是这门学问最核心的部分；二维曲面算子对应 Langlands 纲领中的分歧与级结构。[t=00:00:38][t=00:01:34][t=00:02:00]
- 讲者补上电磁学的例子：曲面缺陷的天然例子是螺线管（solenoid），它在空间一维、时间一维延展，因而是一个二维缺陷。[t=00:02:16]
- 今天要谈的是余维一、也就是三维缺陷，以及它们对 Langlands 纲领的含义。从场论看，余维一缺陷是“时空中的余维一子流形上发生的事情”，这已经是相当极端的缺陷；最容易先想的其实是把两个同维场论分开的界面。[t=00:02:44][t=00:03:14]

**关键公式**

$$
A_G \;\longleftrightarrow\; B_{G^\vee},
\qquad
\text{线算子}\leftrightarrow\text{Hecke 算子/迹函数},
\qquad
\text{曲面算子}\leftrightarrow\text{分歧/级结构}.
$$

**留下的东西**

本讲主角是余维一缺陷。最简单的余维一对象是两个场论的界面；下一节把它当作场论之间的态射来定义。

### 第 2 节 场的界面、边界条件与 Langlands 函子性（00:03:41–00:16:13，第 8–33 段）

**本节要回答的问题**

什么是界面？它为什么是场论间的态射？Langlands 函子性、theta 对应与边界条件如何嵌入这个语言？

**板书与口述要点**

- 取两个同维场论，例如绿色理论 $Z$ 与黄色理论 $W$。它们在分块流形上都有意义；界面允许在流形的绿色部分与黄色部分之间过渡。等价地，取 $M\times I$，在“半途”放入界面，就得到 $Z(M)\to W(M)$ 的映射。界面的等价类应当给出场论之间的态射；等价的两个场论应当交换界面（畴壁）。[t=00:03:41][t=00:05:05]
- Langlands 函子性：对偶群的代数群同态 $H^\vee\to G^\vee$ 把 Galois 表示（局部系统）复合成到 $G^\vee$ 的表示，从而诱导表示空间的映射；在对偶下，这应给一个从 $H$ 的自守理论到 $G$ 的自守理论的界面。可是 $H$ 与 $G$ 之间不必存在任何同态，所以这不是显然的构造。讲者说自己并不是在“证明”函子性，只是在把函子性放进这个框里。[t=00:06:57][t=00:08:24]
- 边界条件是界面的特例：把一端换成平凡理论。平凡理论在三维流形上取值 $\mathbb C$，在二维流形上取值全体复向量空间构成的范畴，在四维流形上（若有意义）取值 $1$；于是从平凡理论到 $Z$ 的态射，在三维流形上就是 $Z(M)$ 中的一个元素，在二维流形上就是 $Z(N)$ 的一个对象。讲者用 $P$（记作 $P\in A_G$）表示边界条件。[t=00:09:48][t=00:10:46][t=00:11:46][t=00:12:15]
- 反过来，界面也可以折起来看成一个理论的边界条件：$Z$ 与 $W$ 的界面等价于 $Z\otimes W^{\mathrm{op}}$ 的边界条件。代数类比是两个结合代数 $A,B$ 的双模，可以看成 $A\otimes B^{\mathrm{op}}$-模；在 TQFT 中则是“把平面沿中间折起，绿色与红色的不交并留在内部，外圈成为边界”。[t=00:12:42][t=00:13:41][t=00:14:13][t=00:14:47]
- 例：theta 对应已出现在 Steve Kudla 的报告中。它既可以看作两个群的自守形式之间双向的操作，也可以看作乘积上的一个自守分布；选择哪种解释取决于你怎样“解析”这份数据。这正是讲者要建立的字典。[t=00:15:12][t=00:15:45]

**关键公式**

$$
\begin{aligned}
&\text{界面：}\quad Z\text{-}W\ \longleftrightarrow\ \text{边界条件 of } Z\otimes W^{\mathrm{op}},\\
&\text{平凡理论：}\quad \operatorname{Triv}(M^3)=\mathbb C,\qquad
\operatorname{Triv}(M^2)=\mathrm{Vect},\qquad
\operatorname{Triv}(M^4)=1,\\
&\text{边界条件：}\quad P\ \in\ A_G,\qquad
\mathbb C=\operatorname{Triv}(M^3)\longrightarrow Z(M).
\end{aligned}
$$

（整理者按：板书 [t=00:12:00] 写有 $\operatorname{Triv}(M^4)=1$、$\operatorname{Triv}(M^3)=\mathbb C$、$\operatorname{Triv}(M^2)=\mathrm{Vect}$ 与 $P\subset A_G$；[t=00:24:00] 的 BZSV 图上记为 $P_M\in A_G$。讲者口述“not being careful about directions”，这些箭头方向未作统一约定。）

**留下的东西**

一般界面的理论只给出“函子性应放在哪里”，并没有给出构造。下面只研究边界条件这一特例；这既简化了问题，也足以容纳后来出现的周期。

### 第 3 节 边界条件的结构；BZSV 纲领与自动量子化（00:16:13–00:28:41，第 34–58 段）

**本节要回答的问题**

一个边界条件在三维、二维、数域和局部域上分别给出什么？为什么 BZSV 要把相对 Langlands 纲领写成边界条件？Gaiotto–Witten 的物理给出什么启发？

**板书与口述要点**

- 对一个边界条件 $P$：三维流形 $M$ 上给 $Z(M)$ 的元素（或对偶空间上的线性泛函）；二维流形 $N$ 上给 $Z(N)$ 中的对象；若取 $M$ 为数域 $F$，则给自守形式空间中的一个状态（或自守形式上的线性泛函）；对每个局部域 $F_v$（例如 $\mathbb Q_p$ 的有限扩张）给该局部群的一个表示。它们之间还有场论结构保证的大量相容性。[t=00:16:39][t=00:17:40][t=00:18:13][t=00:18:38]
- 去掉有限个素数（数域图像中即去掉对应的纽结）后，配边图景给出一个从局部对象的张量积出发的算子。黑板上把它写成 theta 级数型映射；把有限个素数集 $S$ 上的局部对象张量化，再映到 $A_G(F,S)$（在 $S$ 处分歧的域的自守理论）。Kudla 的报告把有限个素数一次性处理，得到阿代尔版本。[t=00:19:08][t=00:19:38][t=00:20:36][t=00:21:04]
- 讲者的图景是：如果能在理论中找到边界条件，就同时得到整体与局部对象、几何版本的对象，以及 Langlands 纲领各层级之间的许多关系；而且还应该在 $B$ 侧（Galois/谱侧）找到匹配的电磁对偶版本。若能做到，$L$ 函数就应与周期对应。[t=00:21:31][t=00:22:03]
- BZSV 的执行摘要（“这是与 Sakellaridis、Venkatesh 合作工作的内容”）：把相对 Langlands 纲领理解为（或包含于）“带边界条件的 Langlands 纲领”。记 $A_G$ 为自守理论、$B_{G^\vee}$ 为谱的 Galois 理论；$A_G$ 的边界条件 $P_M$ 编码自守形式的周期，$B_{G^\vee}$ 的边界条件编码 Galois 表示 L 函数的特殊值。电磁对偶会告诉你：哪个周期应对应哪个 $L$ 值。[t=00:22:03][t=00:22:36][t=00:23:07][t=00:23:38][t=00:24:04]
- 物理来源：Gaiotto–Witten 约十年前在 $N=4$ 超对称 Yang–Mills 中研究边界条件的电磁对偶。他们的物理里出现带 $G$ 作用的超凯勒流形；这里只做拓扑场论，所以换成带 $G$ 作用的全纯辛簇。这个过程是某种高阶的几何量子化，讲者称之为**自守量子化**；特殊情形正是 Weil 表示。经典轨道方法则给出更朴素的类比：辛流形 + $G$ 作用 $\mapsto$ 向量空间 + $G$ 表示。[t=00:24:32][t=00:25:02][t=00:25:31][t=00:26:05][t=00:26:30]
- 猜想：某一类 $G$-簇应对偶于某一类 $G^\vee$-簇；这是真的对偶，所以应有双重对偶，并应反映数论中的各种现象。讲者说 $M$、$M^\vee$ 的确切定义会在后面给出。[t=00:26:59][t=00:27:28]

![BZSV 对偶图的核心：$P_M\in A_G$ 与 $L_{M^\vee}\in B_{G^\vee}$ 的对应，左侧“automorphic quantization”、右侧“spectral quantization”，右上为 $M^{\vee\vee}=M$（[t=00:28:00]，下黑板）](figures/p04_fig1.jpg)

**关键公式**

$$
\text{BZSV：}\quad
\begin{array}{ccc}
P_M\in A_G & \longleftrightarrow & L_{M^\vee}\in B_{G^\vee}\\
\uparrow\text{自守量子化} & & \uparrow\text{谱量子化}\\
G\curvearrowright M\ \text{（全纯辛簇）} & \longleftrightarrow & G^\vee\curvearrowright M^\vee\ \text{（全纯辛簇）}
\end{array}
\qquad
M^{\vee\vee}\simeq M.
$$

（整理者按：板书 [t=00:28:00] 把 $L_{M^\vee}$ 写在 $B_{G^\vee}$ 旁，并写 $M^{\vee\vee}=M$；这一条与 $P_M$ 的对应是猜想，不是已证定理。）

**留下的东西**

$M$ 与 $M^\vee$ 的具体含义尚未给出；讲者接下来从“周期”重新出发，说明为什么自然的标签不是子群而是 Hamilton 空间。

### 第 4 节 自守形式的周期：常项、Hecke 周期、GGP 与球子群（00:28:41–00:38:03，第 59–77 段）

**本节要回答的问题**

什么是自守形式的周期？常项与 Hecke 周期为什么是两种不同的积分？这些例子为什么都属于“球子群”？

**板书与口述要点**

- 这里的“周期”不是代数几何中与上同调相联系的周期。它是取一个自守形式，在某个特殊空间上积分；这个空间可能没有任何代数结构。某些情形下两类周期恰好一致，但那是“魔法”般的原因。[t=00:28:41][t=00:29:05]
- 最初的数据是一个约化子群 $H\subset G$，然后在 $H$ 的局部对称空间 $[H]$ 位于 $G$ 的局部对称空间 $[G]$ 中时，对自守形式作积分。[t=00:29:35]
- 模形式的两个例子：沿水平线的积分是 Fourier 展开的常数项，对应 $H=N$（上三角幺幂子群）。$N$ 不是约化群，但相关空间可视为一个 $N$-轨道（讲者口述的 “horse cycle” 疑为 horocycle，即极限圆；〔?〕）。沿竖直轴的积分对应 $T=\operatorname{diag}\subset SL(2)$，称为 $T$-周期或 **Hecke 周期**；它其实是 Mellin 变换的一个版本：对 $\mathbb R_+$ 的特征积分。[t=00:30:00][t=00:30:31][t=00:30:59]
- Hecke 证明这个积分（在适当归一化下）给出与尖点形式 $\phi$ 相联系的 Dirichlet 级数 $L(s,\phi)=\sum a_n n^{-s}$；由此得到解析延拓与函数方程。讲者当场确认了指数符号（n^{-s}，不是 n^{s}）。[t=00:31:30][t=00:32:04]
- 更多周期：Gan–Gross–Prasad 周期（例如 $SO(2n)\subset SO(2n)\times SO(2n+1)$，以及 $GL(N)\subset GL(N+1)$ 的限制/分支问题）；对称子群 $K$（对合的不动点，$G/K$ 为对称空间）；Eisenstein 级数/抛物子群/Borel/幺幂根。它们都是球子群的例子。[t=00:32:32][t=00:34:05][t=00:34:38][t=00:35:08]
- 球子群：$\mathcal O(G)$ 作为 $H$-表示重数一；讲者说 Yiannis Sakellaridis 最早强调这个条件的重要性。对每个这样的 $H$，有整体问题（周期何时非零，即区分问题）与局部问题（群在 $L^2(G/H)$ 上的表示如何分解、Plancherel 理论）。[t=00:35:38][t=00:36:10][t=00:36:33][t=00:37:00]
- 但只考虑这些子群时，看不到对偶侧应在哪里；这正是下一步要引入空间 $M$ 的动机。[t=00:37:32]

![周期由什么标记：$H\subset G$ 的积分变为 $[H]\subset[G]$ 上的积分；常项 $H=N$，$T=\operatorname{diag}\subset SL(2)$ 的 T-周期/Hecke 周期给出尖点形式的 Dirichlet 级数 $\sum a_n/n^s$（[t=00:32:00]，下黑板）](figures/p04_fig2.jpg)

**关键公式**

$$
P_\phi(H)=\int_{[H]}\phi(h)\,dh,\qquad
\text{常项：}\ H=N,\qquad
\text{T-周期：}\ T=\operatorname{diag}\subset SL(2),
$$
$$
\int_{\mathbb R_+}\phi\!\begin{pmatrix}t&0\\0&1\end{pmatrix}\chi(t)\,d^\times t
=L(s,\phi)=\sum_{n\ge1}a_n n^{-s},\qquad
\text{局部：}L^2(G/H).
$$

（整理者按：黑板 [t=00:32:00] 写有 “What indexes a period? $H\subset G$”“integrate on $[H]\subset[G]$”“constant term: $H=N$”“T-period $T=\operatorname{diag}$”“Hecke: this gives Dirichlet series of cusp form”与 $\sum a_n/n^s$。$[H]\subset[G]$ 的约化空间记号按通常自守形式约定；讲者未写显式测度。）

**留下的东西**

子群标签不足以看出对偶。下一节转向 Riemann 与 Tate 的 Abel 情形，再引入球簇、Whittaker 周期与 theta 对应。

### 第 5 节 Riemann–Tate、球簇、Whittaker 周期与 theta 对应的困难（00:38:03–00:45:48，第 78–93 段）

**本节要回答的问题**

Riemann ζ 与 Tate 论文怎样给出不是来自子群的周期？为什么球簇还不够？Whittaker 周期与 theta 对应暴露了什么障碍？

**板书与口述要点**

- Riemann 的 ζ 函数（差一个 gamma 因子和 $\pi$ 的幂，即完备化版本）是 theta 级数的积分，也就是 theta 的 Mellin 变换；这给出 ζ 的解析延拓与函数方程。讲者把它称为“第一个（或最早的之一）周期”。[t=00:38:02][t=00:38:32]
- 这里 $G=\mathbb G_m$（或 $GL_1$）作用在 $\mathbb A^1$ 上。Tate 的论文与 Iwasawa 的工作表明：$\mathbb A^1$ 上的调和分析、相对乘法群的 Fourier 理论，会给出 Riemann ζ；Tate 论文还覆盖 Dedekind ζ、Dirichlet L 等 Abel L 函数。$X=\mathbb A^1$ 不是齐性空间，但它是环面簇，有一个开的 $\mathbb G_m$-轨道；这就是“球性”的类比：不是 $H$ 大，而是 $X$ 相对 $G$ 够“小”。[t=00:38:58][t=00:39:29][t=00:39:55][t=00:40:20]
- 于是周期可以写成积分变换而不是子集上的积分：在 $G(F)\backslash G(\mathbb A)\times X(F)$ 上积分，把 $X$ 上的函数与自守形式联系起来；也可以对 $G$ 取级结构、在各处取 $K$。细节不是关键，关键是给定一个 $G$-空间就能写出这类变换。[t=00:40:50][t=00:41:19][t=00:41:51]
- 这样，周期类从球子群扩大为球簇：$X$ 有开的 Borel 轨道；这是自然的条件，但还不是全部。[t=00:42:17]
- Whittaker 周期：对模形式不取常数项，而取第一个 Fourier 系数（$q$ 的一次项）；从积分看仍是沿 $N$-轨道积分，但被积函数乘上 $N$ 的一个非退化特征。这还没有被“周期”的原定义直接涵盖，但可以看作“加一个特征”，相差不大。[t=00:42:50][t=00:43:20]
- theta 对应：给定辛向量空间 $W$，要附上的是 Weil 表示。它看起来像“一半变量上的 $L^2$”：取 $W$ 的一个极化，取一半变量的函数。问题是，辛群并不保持这个拉格朗日子空间，所以这半个变量组成的空间不是辛群作用的空间；这正是 metaplectic 覆叠出现的原因。若硬把这半个变量当成 $X$，得到的不是群作用的空间，因此 theta 对应不能直接放进前面的“球簇/周期”字典。[t=00:43:47][t=00:44:16][t=00:44:47][t=00:45:18]

**关键公式**

$$
\Lambda(s):=\pi^{-s/2}\Gamma(s/2)\zeta(s)
=\int_0^\infty \theta(it)\,t^{s/2-1}\,dt,
\qquad
\int_{G(F)\backslash G(\mathbb A)\times X(F)}\phi(g)\,f(x)\,dg\,dx,
$$
$$
X=\mathbb A^1,\quad G=\mathbb G_m;\qquad
\text{Weil：}\ L^2(\text{Lagrangian}),\quad \text{辛群不保持该 Lagrangian}.
$$

（整理者按：黑板 [t=00:39:00] 只写 “Riemann $\zeta(s)\Gamma(s/2)=\int\theta$-series” 一类的示意式，并未写出 $\pi^{-s/2}$ 与 $t^{s/2-1}$ 的精确指数；上面给出的是通常的完备化写法，仅作对照，不冒充板书。黑板 [t=00:42:00] 写有 $G=\mathbb G_m\curvearrowright \mathbb A^1=X$、Tate–Iwasawa，以及 $X(\mathbb A)$、$G(F)\backslash G(\mathbb A)\times X(F)$ 的积分变换。）

**留下的东西**

球簇仍不足以容纳 Whittaker 与 theta。下一节把 $X$ 换成 $T^*X$，引入 Hamilton $G$-空间；这是本讲的核心构造步骤。

### 第 6 节 从球簇到 Hamilton G-空间 M；超球簇猜想（00:45:48–00:54:01，第 94–109 段）

**本节要回答的问题**

如何把 $H$、$X$、Whittaker、theta 都统一成同一类数据？Hamilton $G$-空间是什么？超球簇的条件与自对偶猜想是什么？

**板书与口述要点**

- 从 $X$ 到 $M$：若 $X$ 是一个 $G$-空间，就取其余切丛 $M=T^*X$；它有辛形式、有到 $\mathfrak g^*$ 的矩映射。于是 $M$ 成为 Hamilton $G$-空间。例子：余伴随轨道（矩映射是包含映射）；theta 对应取 $M=W$（辛表示自动是 Hamilton 的）；Whittaker 周期取 $M=T^*G//N$，其中 $N$ 为上三角矩阵、带一个非退化特征作 Hamilton 约化。$M$ 一般比余伴随轨道大，但起着类似的“标签”作用。[t=00:45:48][t=00:46:19][t=00:46:41][t=00:47:11][t=00:47:39][t=00:48:09]
- 自守量子化：对已经极化的余切丛，量子化容易；一般情形涉及 Weil 表示，这正是可以做事的地方。自守量子化给出 $A_G$ 的边界条件 $P_M$；$M$ 标记一个周期、每个位的局部表示，以及它们之间的许多关系；在几何 Langlands 中也有对应版本（Riemann 曲面情形）。[t=00:48:38][t=00:49:09]
- 现场问答交代范围：论文中提出的是很宽的纲领，真正能作出“可否证”断言的地方通常简单得多，往往在函数域上、且是非分歧的；“处处分歧”的情形只是假设，讲者仍相信图景在相当一般的情形下成立。精确预测放在更小的类上。[t=00:50:02][t=00:50:32][t=00:51:03]
- 超球簇（hyperspherical variety）：这是把 $M$ 限制到一个带若干形容词的类。条件是：$M$ 仿射且光滑；$\mathbb C^\times$（乘法群）作用在 $M$ 上并缩放辛形式；最有趣的是球性条件：不变函数 $\mathcal O(M)^G$ 在 Poisson 括号下交换（Poisson commutative）；讲者口述还加了“中心化子连通性”等更技术性的条件。这个类排除了 $G/U$、$G/U^-$ 等例子；现场还提到 $A^1$ 是否被包含的讨论，其具体答复听不清（〔?〕）。[t=00:51:31][t=00:51:58][t=00:52:24][t=00:53:03]
- 猜想：这个类是自对偶的；对偶的一个（$M^\vee$）仍是这个类中的另一个；限制条件 weaken 后对偶会变成更有趣的东西。讲者接下来转向 Galois 侧。[t=00:53:03][t=00:53:34]

![超球簇定义的后两条：$\mathbb C^\times$ 在 $M$ 上缩放辛形式，以及不变函数 $\mathcal O(M)^G$ 的 Poisson 交换性（[t=00:54:00]，下黑板；本帧裁切未包含此前的仿射光滑与自对偶等条目）](figures/p04_fig3.jpg)

**关键公式**

$$
\begin{aligned}
&\text{Hamilton }G\text{-空间：}\quad \mu:M\to\mathfrak g^*,\qquad
\{(f,g)\}=0\ \ \forall f,g\in\mathcal O(M)^G,\\
&\text{例子：}\quad M=T^*X,\qquad M=W\ (\text{theta}),\qquad
M=T^*G//N\ (\text{Whittaker});\\
&\text{超球簇：}\quad M\ \text{仿射光滑},\quad
\mathbb C^\times\curvearrowright M\ \text{缩放}\ \omega,\quad
\mathcal O(M)^G\ \text{Poisson 交换},\quad
M\mapsto M^\vee\ \text{自对偶}.
\end{aligned}
$$

（整理者按：板书 [t=00:48:00] 写有 $M=T^*G//N$；[t=00:54:00] 写有 “BZSV: focus on class hyperspherical”“$M$ affine, smooth”“$\mathbb G_m\curvearrowright M$ rescaling $\omega$”“$\mathcal O(M)^G$ Poisson comm.”。“$\mathbb C^\times$”与“$\mathbb G_m$”是同一乘法群的不同记号。中心化子连通性条件只在口述中出现，未见黑板。）

**留下的东西**

$A$ 侧的边界条件还不够；真正的对偶要在 $B$ 侧由 $M^\vee$ 给出 L 函数。下一节给出 Galois 侧的操作。

### 第 7 节 Galois 侧的 L 函数与对偶空间 M∨；GGP 与 theta 的交换（00:54:01–01:02:42，第 110–128 段）

**本节要回答的问题**

$B_{G^\vee}$ 侧的边界条件如何定义？L 函数怎样由同一个 $M$ 组织？GGP 与 theta 的交换说明什么？

**板书与口述要点**

- 周期的理论在 $B$ 侧应有完美影子；L 函数应由同一类 $M$ 组织。讲者回顾 Sakellaridis–Venkatesh 的数据：从一个球簇 $X$ 出发，对偶群中有一个子群（讲者口述的 “Nadler-Gatesquare” 应为 Nadler–Gaitsgory；据上下文与文献暂定），可能还有一个交换的 $\mathrm{SL}(2)$（Arthur $\mathrm{SL}(2)$），以及这个群的一个辛表示。把这些数据重新包装，就得到 $M^\vee$——一个 Hamilton $G^\vee$-空间；若无 $\mathrm{SL}(2)$，它是某种 Hamilton 诱导；有 $\mathrm{SL}(2)$ 时可作 Whittaker 扭化版本。[t=00:54:01][t=00:54:32][t=00:54:59][t=00:55:29][t=00:55:57]
- 给定 $M^\vee$，可以定义 Galois 表示的 L 函数，准确说只取特殊值；它应是谱理论边界条件的一个特例，记 $L_{M^\vee}\in B_{G^\vee}$。L 函数是它在数域上的取值。[t=00:56:26][t=00:58:50]
- 经典 L 函数：有 Galois 群、到复群（或 $G^\vee$）的 Galois 表示 $\rho$，取一个表示 $V$，在未分歧处附上局部因子 $1/\det(1-p^{-s}\rho_v(\mathrm{Fr}))$，再取乘积。把 $1/\det$ 按几何级数展开，就是 $\operatorname{Sym}^\bullet V$ 上的分次迹（以 $p^{-s}$ 的幂为权）。而 $\operatorname{Sym}^\bullet V=\mathcal O(V^\vee)$，因此在 L 函数理论中暗藏一个簇 $V^\vee$；讲者把它写成 $X^\vee$。[t=00:56:59][t=00:57:23][t=00:57:49][t=00:58:20][t=00:58:50]
- 延拓 L 函数有两个方向：把 $V$ 换成一个带 $G^\vee$ 作用的簇 $X^\vee$；以及利用函数方程所编码的额外对称性：$V$ 与 $V^\vee$ 的对称性、$V\oplus V^\vee$ 上的辛对称性。把这两个方向作纤维积，就得到 $M^\vee$，它可看作 $X^\vee$ 的余切丛 $T^*X^\vee$，带 Hamilton $G^\vee$-作用。一般地，这只是某些不动点处切空间对应的标准 L 函数之和；从 L 函数角度并不奇异，但是一种不同的组织方式。[t=00:59:21][t=00:59:55][t=01:00:00][t=01:00:25]
- 猜想：$M$ 所给的周期／$A_G$ 边界条件，对应 $B_{G^\vee}$ 侧由 $M^\vee$ 所给的边界条件；这给出大量相容性。几何局部域上可恢复 $M^\vee$（重释球函数的 Plancherel 分解），整体域上则给出 L 值与周期的方程。[t=00:59:21][t=01:00:55][t=01:01:20]
- 最酷的特征：把 Gan–Gross–Prasad 的数据与 theta 对应的数据交换。讲者自嘲会把群写错：GGP 一侧大致是 $SO(2n)\subset SO(2n)\times SO(2n+1)$，theta 对应一侧是 $Sp(2n)\times SO(2n)$；把后者取 Langlands 对偶就得到前者（差 $n$/$N$ 的记号）。于是 GGP 周期理论可解释 theta 对应的 Rallis 内积公式。[t=01:01:51][t=01:02:11]

![Gan–Gross–Prasad 与 theta 对应在对偶下交换：左侧 $SO(2n)\subset SO(2n)\times SO(2n+1)$，右侧 $Sp(2n)\times SO(2n)$（[t=01:04:00]，下黑板）](figures/p04_fig4.jpg)

**关键公式**

$$
L(s,\rho,V)=\prod_v\det\!\left(1-p^{-s}\rho_v(\mathrm{Fr})\right)^{-1}
\quad\Longleftrightarrow\quad
\frac{1}{\det(1-p^{-s}V)}
=\operatorname{tr}_{\operatorname{Sym}^\bullet V},
\qquad
\operatorname{Sym}^\bullet V=\mathcal O(V^\vee),
$$
$$
L(s,\rho,V)=L(s,\rho,V\oplus V^\vee)\text{（对称性）},\qquad
M^\vee=T^*X^\vee,\qquad
P_M\ \longleftrightarrow\ L_{M^\vee}.
$$

（整理者按：黑板 [t=00:58:00] 写有 $G^\vee\curvearrowright M^\vee$ 与 “version of L-function for Galois reps”、$Gal\xrightarrow{\rho}G^\vee\to GL(V)$、$L_{M^\vee}\in B_{G^\vee}$、$1/\det(1-p^{-s}\rho_v(\mathrm{Fr}))$；[t=01:01:00] 写 $M^\vee(=T^*X^\vee)$。黑板上的 $X^\vee$ 与 $V^\vee$ 是对偶簇的不同记号；“函数方程即 $V\oplus V^\vee$ 的对称性”是讲者口述的类比，不是对一般 L 函数的证明。）

**留下的东西**

讲者说时间不够，只读了最酷的一个特征。文中所说的论文／长手稿当时尚未完成；有限域、实数域的版本，以及更一般的“哪些 $M$ 在自对偶下封闭”，都留作后续。

### 第 8 节 问答与会议事务：一维流形、局部几何 Langlands、有限域与实数情形（01:02:42–01:15:40，第 129–152 段）

**本节要回答的问题**

这个图景里“一维流形”是什么？边界条件与局部几何 Langlands、几何 Satake 有什么关系？有限域和实数域还能说什么？手稿何时可得？

**板书与口述要点**

- 问一维流形是什么。讲者说，在故事中他真正理解的唯一一维流形是复数的穿孔圆盘（圆盘的某个版本，扮演圆周的角色）。在这种局部几何背景中有**局部几何 Langlands 对应**；若问这个对应如何处理边界条件，就得到几何 Satake 对应的推广：与对偶超球簇相关联的两个范畴之间的等价。群的情形就是几何 Satake。这恰是从 $M$ 提取 $M^\vee$ 的地方，因而是全部工作的核心。[t=01:03:35][t=01:04:06][t=01:04:31]
- 有限域也扮演一维流形的角色；此时应形成两范畴。给定有限群，可以考虑它的范畴化表示（群在范畴上的作用），这与 Lusztig 的特征层理论有关；讲者说可以作出一些预测，但尚未想透、也未写下。实数/阿基米德背景也有类似轨道方法的预测，同样没有仔细展开。论文中做得仔细的部分是整体非分歧、局部非分歧与几何情形。[t=01:05:00][t=01:05:29][t=01:06:00]
- 关于手稿：有一份很长的手稿，他们一直在说“快完成了”，原本打算那年夏天开始分发；到讲时仍不可得。[t=01:06:00]
- 此后（约 [t=01:07:16] 起）是组织者关于 Slack 讨论串的 announcement（非讲者数学内容），随后是致谢与“希望 PCR 是阴性”的告别；本讲报告在“还有问题吗”后结束。[t=01:11:28][t=01:14:48]

**关键公式**

本段没有新的独立公式。可整理的信息是：

$$
\text{局部几何 Langlands：}\quad
\text{边界条件，对偶超球簇}\ \Longrightarrow\
\text{两个范畴的等价},
\qquad
\text{群情形}:\ \text{几何 Satake}.
$$

（整理者按：这里只给出讲者口述的框架；“与对偶超球簇相关联的两个范畴”未在板书上写出具体范畴或函子，本笔记不补造。）

**留下的东西**

- 局部几何 Langlands 中该猜想的确切陈述（两个范畴、与超球簇条件的关系）尚未展开；
- 有限群的范畴化表示与 Lusztig 特征层理论的对应、实数域的轨道方法类似物，都只说“可预测”；
- 手稿未公开；
- 更一般的对偶类、非超球簇情形，留待后续。

## 讲者留下的问题

1. **精确的 $M$、$M^\vee$ 类别是什么？** 超球簇是一个自对偶的充分类，但 \(G/U\)、\(G/U^-\) 等被“仿射、光滑”等条件排除；$A^1$ 是否被包含的现场讨论因录音不清而未确认（〔?〕）。讲者相信图景在更一般情形成立，但“精确预测”只在更小的类上作出。[t=00:51:31][t=00:53:03]
2. **为什么周期理论在 $B$ 侧有完美影子？** 这是 BZSV 的核心猜想，而不是已证定理；$L$ 函数由同一类 $M$ 组织的机制（$V^\vee$、$X^\vee$、$M^\vee$ 的“纤维积”）讲者只给了示意。[t=00:59:21][t=01:00:55]
3. **$\mathrm{SV}$ 数据如何精确重包装？** 对偶群中的 Nadler–Gaitsgory 子群、交换的 Arthur $\mathrm{SL}(2)$ 与辛表示，怎样变成 Hamilton $G^\vee$-空间 $M^\vee$？讲者说“某种 Hamilton 诱导”，没有展开细节。[t=00:54:32][t=00:55:29]
4. **GGP 与 theta 的交换能否系统化？** 讲者自嘲群可能写错；$SO(2n)\times SO(2n+1)$ 与 $Sp(2n)\times SO(2n)$ 的交换在例子上被检验，但更一般的群和 $L$ 函数关系未给出。[t=01:01:51][t=01:02:11]
5. **几何 Satake 的推广是什么？** 局部几何 Langlands 下边界条件应给出两个范畴的等价；群情形是几何 Satake。具体范畴与检验未写。[t=01:04:06][t=01:04:31]
6. **有限群与实数群呢？** 有限群的两范畴化表示与 Lusztig 特征层、实数域的轨道方法类似物都只是预测，讲者说“尚未想透”。[t=01:05:00][t=01:05:29]
7. **手稿何时可得？** “几乎完成”已说了一段时间，讲座时仍不可得。[t=01:06:00]
8. **本讲的现场空缺：** 一般函子性在这里只是一个“放入框中”的口号；讲者说自己并未给出关于 Langlands 函子性的洞见。[t=00:06:57][t=00:09:19]

## 术语与记号表

| 术语/记号 | 本讲中的含义 |
| --- | --- |
| $A_G$ | 自守理论（自守侧、磁场一侧）；此处是与之对偶的场论记号。 |
| $B_{G^\vee}$ | 谱/Galois 理论（Galois 侧、电场一侧），记为 $B_{G^\vee}$。 |
| 缺陷（defect） | 在时空的某个子流形上支持的场论对象；本讲讲余维一（三维）缺陷。 |
| 界面（interface） | 两个同维场论之间的余维一对象，是场论间态射的自然概念；也称畴壁（domain wall）。 |
| 边界条件（boundary condition） | 从平凡理论到 $Z$ 的态射；$A_G$ 的边界条件记为 $P$ 或 $P_M$。 |
| 平凡理论 $\operatorname{Triv}$ | 三维流形给 $\mathbb C$、二维流形给 $\mathrm{Vect}$、四维流形给 $1$ 的最简单 TQFT。 |
| 折叠（folding） | 把 $Z$-$W$ 界面折成 $Z\otimes W^{\mathrm{op}}$ 的边界条件；代数类比是 $A$-$B$ 双模。 |
| Langlands 函子性 | 对偶群同态 $H^\vee\to G^\vee$ 在对偶下给出的自守理论界面；本讲只定位，不构造。 |
| 周期（period） | 把自守形式在特殊空间 $[H]$ 或 $X$ 上积分；不是代数几何的上同调周期。 |
| 常数项 | 沿水平线（$N$-轨道）积分，$H=N$（上三角幺幂群）。 |
| T-周期 / Hecke 周期 | 沿竖直线积分，$T=\operatorname{diag}\subset SL(2)$；给出 $\sum a_n n^{-s}$。 |
| 球子群 | $H\subset G$ 使 $\mathcal O(G)$ 作为 $H$-表示重数一；上述周期例子的共同性质。 |
| 球簇（spherical variety） | 有开 Borel 轨道的 $G$-簇；$G/H$ 与环面簇 $\mathbb A^1$ 都是例子。 |
| Whittaker 周期 | 取第一个 Fourier 系数；沿 $N$-轨道积分并乘 $N$ 的非退化特征。 |
| theta 对应 | 由辛向量空间 $W$ 的 Weil 表示给出的自守形式提升；本讲用 $M=W$ 表示。 |
| Weil 表示 / metaplectic | 由辛空间极化后的 $L^2$ 构造；辛群一般不保持拉格朗日，需 metaplectic 覆叠。 |
| Hamilton $G$-空间 | 带 $G$ 作用的辛簇，连同矩映射 $\mu:M\to\mathfrak g^*$。 |
| 矩映射（moment map） | $\mu:M\to\mathfrak g^*$，编码 $G$ 的无穷小作用；余伴随轨道的矩映射是包含。 |
| 余伴随轨道（coadjoint orbit） | Hamilton $G$-空间的经典例子；本讲中 $M$ 一般比它大。 |
| 自守量子化（automorphic quantization） | 把带 $G$ 作用的 Hamilton 空间变成 $A_G$ 的边界条件 $P_M$ 的过程；几何量子化的高阶版本。 |
| 谱量子化（spectral quantization） | 对偶侧 $G^\vee\curvearrowright M^\vee$ 的相应过程。 |
| $M^\vee$ | $M$ 的对偶 Hamilton $G^\vee$-空间；$M^\vee=T^*X^\vee$（在 B 侧构造中）。 |
| 超球簇（hyperspherical variety） | 仿射光滑、带缩放辛形式的 $\mathbb C^\times$ 作用、$\mathcal O(M)^G$ Poisson 交换的 Hamilton 空间；猜想自对偶。 |
| 双重对偶 | $M^{\vee\vee}\simeq M$；来自物理对偶的对称性。 |
| BZSV | Ben-Zvi–Sakellaridis–Venkatesh 合作工作的简称；讲 2022 年时论文尚在准备。 |
| Tate 论文 / Iwasawa | 用 $\mathbb G_m$ 作用在 $\mathbb A^1$ 上的调和分析解释 ζ 与 Abel L 函数。 |
| Gan–Gross–Prasad（GGP） | 由 $SO(2n)\subset SO(2n)\times SO(2n+1)$ 等限制问题给出的周期理论。 |
| Rallis 内积公式 | theta 提升与 L 值关系的公式；本讲作为 GGP/theta 交换的例证。 |
| 几何 Satake | 群情形的范畴等价；本讲问其在“边界条件 + 超球簇”下的推广。 |
| 局部几何 Langlands | 在穿孔圆盘（局部几何背景）上的 Langlands 对应；与边界条件结合给出上述推广。 |

## 时间轴

| 时间 | 段号 | 内容 |
| --- | --- | --- |
| 00:00:00 | 0–7 | 致谢；回顾 $A_G$、$B_{G^\vee}$ 与一/二维缺陷；引入余维一缺陷。 |
| 00:03:41 | 8–20 | 界面作为场论态射；$M\times I$ 图景；Langlands 函子性作为界面。 |
| 00:09:48 | 21–33 | 边界条件作为从平凡理论出发的态射；折叠；theta 对应的两种看法。 |
| 00:16:12 | 34–46 | 边界条件的三维、二维、整体、局部数据；配边与 theta 级数型算子。 |
| 00:21:31 | 45–58 | BZSV 执行摘要；Gaiotto–Witten；自守量子化；对偶类的猜想。 |
| 00:28:41 | 59–77 | 周期的定义；常数项、Hecke 周期、GGP、球子群；整体/局部问题。 |
| 00:38:03 | 78–93 | Riemann ζ、Tate–Iwasawa、球簇；Whittaker；theta 与 Weil 表示的障碍。 |
| 00:45:48 | 94–109 | $X\mapsto T^*X$；Hamilton $G$-空间、自守量子化；超球簇与自对偶。 |
| 00:54:01 | 110–128 | $B$ 侧：SV 数据的重包装；L 函数的几何级数解释；$M^\vee$；GGP↔theta。 |
| 01:02:42 | 129–152 | 问答：穿孔圆盘、局部几何 Langlands、几何 Satake 推广、有限群/实数域；手稿；Slack；致谢。 |

## 方法与可信度

- **材料**：原始 ASR 共 153 段（下标 0–152，末段结束于 4539.83 s；录像总长 4540 s），已完整通读；每 60 秒一帧的联络表通看，并对关键板书定点抽取 34 帧核对（如 [t=00:28:00] 的 BZSV 图、[t=00:32:00] 的周期与 Hecke、[t=00:48:00] 的 $M=T^*G//N$、[t=00:54:00] 的超球簇条件、[t=00:58:00] 的 L 因子、[t=01:01:00] 的 $M^\vee=T^*X^\vee$、[t=01:04:00] 的 GGP↔theta 群交换）。没有逐条回放原始音视频；另外用同一模型重转写了约 54:00、38:55、7:30 三个片段，用以核对 "Iwasawa"、对偶群记号等（“Nadler-Gatesquare”经重转写仍不清楚，见下）。
- **可信度：B 级。** ASR + 联络表 + 定点黑板帧交叉核对；讲者提到的 Ben-Zvi–Van Dyke 课程笔记只用于核对术语，不作为本讲逐字稿或页面锚点。BZSV 的正式成文见 arXiv:2409.04677（2024），晚于本讲；本笔记只把它当作后续核对材料，不当作 2022 年的讲义。
- **ASR 与纠错**：转写用 faster-whisper large-v3。`BLK-007_p04_fixes.tsv` 共 **70 条**，**70 条全部命中**，合计 **113 处替换**；原始 ASR 保持不变，另存 fixed 版本。主要纠错包括：Gaiotto–Witten、Gan–Gross–Prasad、Nadler–Gaitsgory、Whittaker、Mellin、Frobenius、Lusztig、Rallis、Godement–Jacquet、Yiannis Sakellaridis、Akshay Venkatesh、Steve Kudla、Sol's talk、$G^\vee$、$M^\vee$、$X^\vee$、$SL(2)$、$SO(2N)$、$\mathrm{Sym}^\bullet V$、$\operatorname{Triv}$、$Q_p$、$A^1$ 等（其中 $A^1$ 由 “A1” 校正）。把 “the dual G-dual” 校正为 “the dual $g^*$”（与黑板矩映射 $\mu:M\to\mathfrak g^*$ 一致），其余对偶群记号统一为 $G^\vee$。
- **未修正的残误/推断**：英文转写中仍有 `TQF2`（[t=00:13:41] 附近，按上下文应为 TQFT）、`G of A`（[t=00:41:00] 附近，应为 $G(\mathbb A)$）、`GL1`、`R plus`（应为 $\mathbb R_+$）、`A tensor B up`（应为 $A\otimes B^{\mathrm{op}}$）、`V plus V dual`（应为 $V\oplus V^\vee$）、`for B, G^∨`（应为 $B_{G^\vee}$ 一侧）等；这些已在译文中按上下文译出，但未纳入 70 条纠错表。`Everyone ramified` 按上下文译作“处处分歧”。`Nadler-Gatesquare` 仍无法由重转写确认；据上下文和 Gaitsgory–Nadler 关于球簇对偶群的文献，暂定为 Nadler–Gaitsgory，未另标〔?〕，但应视为待核实。`A check` 据上下文改为 $H^\vee$（[t=00:07:56] 附近），也属推断。
- **〔?〕与未确认**：中文译文中有 4 处 `〔?〕`，对应 id 8（听不清的 “could mention one thing”）、id 12（“quote-unmentioned defects”）、id 28（“general case of neutrality”）、id 58（“horse cycle”，疑为 horocycle/极限圆）。此外，[t=00:51:58] 附近 $A^1$ 是否被包含的讨论、[t=00:43:47] 的 theta 表示“一半变量”的极化表述、[t=00:53:03] 附近的 “next big classes” 等，建议回原录像核对。`P of FVs over V and S` 这段 ASR 在译文中按黑板 [t=00:21:00] 的公式语境译作 $\bigotimes_{v\in S}P(F_v)$ 的映射，原词仍保留在英文 fixed 中，也可视为推断。
- **笔记插入的 4 张图**（均由 `tools/notes_fig.py` 从录像抽取，存 `notes/figures/`，每讲 2–4 张，不单独成集）：
  - `p04_fig1.jpg`：[t=00:28:00]，下黑板，BZSV 对偶图核心：$P_M\in A_G\leftrightarrow L_{M^\vee}\in B_{G^\vee}$，自守/谱量子化，$M^{\vee\vee}=M$。本帧裁掉了上方的 “Relative Langlands ↔ Langlands w/ boundary conditions” 标题行。
  - `p04_fig2.jpg`：[t=00:32:00]，下黑板，周期标记：$H\subset G$、$[H]\subset[G]$、常项 $H=N$、T-周期与 Hecke、$\sum a_n/n^s$。
  - `p04_fig3.jpg`：[t=00:54:00]，下黑板，超球簇定义中的 $\mathbb C^\times$ 缩放辛形式与 $\mathcal O(M)^G$ 的 Poisson 交换性；本帧裁切未包含更早的“仿射光滑、自对偶”条目。
  - `p04_fig4.jpg`：[t=01:04:00]，下黑板，GGP 与 theta 对应的群交换：$SO(2n)\subset SO(2n)\times SO(2n+1)$ 与 $Sp(2n)\times SO(2n)$。
- **完成度**：ASR 段 153；fixes 70 条（命中 70、替换 113 处）；blocks 137；sections 8；翻译 13 批（`--per 11`，最后一批 5 块），翻译条目 137/137，缺失 0；本笔记共 7847 个汉字；图片 4 张；`check_all.py` 6/6 通过。
