# 第 1 讲：Langlands 纲领作为电磁对偶 I

| 项目 | 内容 |
| --- | --- |
| 讲者 | David Ben-Zvi |
| 课程 | *The Langlands Program as Electric-Magnetic Duality*（4 讲） |
| 讲次 | 1/4 |
| 日期 | 2022-08-01 |
| 时间 | 16:00–17:00（英国时间） |
| 时长 | 01:03:29（3809 s） |
| 录像 | Bilibili BV1Ng411k7Ux（cid 798818681）；YouTube hWjIGAiSmjU |
| 活动 | Isaac Newton Institute（Cambridge）工作坊 NC2W01 *Making the bridge: Exploring new connections between number theory and physics*（2022-08-01 至 08-05） |
| 地点 | Isaac Newton Institute, Cambridge |
| 整理依据 | 原始 ASR（128 段，faster-whisper large-v3）、每 60 秒一帧的 64 张抽帧加联络表、定点截取的 4 张板书图、源纠错表 `BLK-007_p01_fixes.tsv`（47 条，实际命中 47 条、64 处替换）、同讲英中对照；用 Ben-Zvi–Van Dyke 的学期讲义（2021 年春季，*Between electric-magnetic duality and the Langlands program*）核对术语和公式，但不把它的章节号、页码当作录像页锚点 |
| 笔记可信度 | B 级（见文末“方法与可信度”） |

## 导读

本讲要回答的是：**怎样把 Langlands 纲领理解成四维规范理论的电磁对偶。** Ben-Zvi 先把自守形式理论写成算术局部对称空间上的量子力学，再指出它“太特别”，一维量子力学装不下全部结构；于是把自守形式理论升格为四维算术 TQFT $A_G$，把 Galois 表示理论升格为 $B_{G^\vee}$，两者等价。这就是 Kapustin–Witten 的四维 $\mathcal N=4$ 超 Yang–Mills 电磁对偶，只是流形换成了数域。

**核心结论（整理者概括）：** 本讲给出的是纲领性的“漫画”，不是定理。自守形式侧由算术局部对称空间（连同数域 $F$ 与 level structure）承载；Laplace 算子和 Hecke 算子 $T_p$ 构成大的交换代数，使问题成为量子可积系统；Satake 同构把固定素数处的 Hecke 代数识别为 Langlands 对偶群 $G^\vee$ 的表示环，联合本征值即 $G^\vee$ 中的半单共轭类。再把谱分解写成“棱镜”：上同调自守形式的 Hecke 本征值由 Galois 表示 $\operatorname{Gal}(\bar F/F)\to G^\vee(\mathbb C)$ 在 Frobenius 处的本征值给出；更几何地，$H^\bullet_{\mathrm{dR}}([G])\cong H^\bullet_{\mathrm{Dol}}(\operatorname{Loc}_G)$，即 A 型与 B 型超对称量子力学被识别。最后把整个故事提升为 $A_G\simeq B_{G^\vee}$ 的对偶。

**一句话概括：** 把 Langlands 对偶看成四维 $\mathcal N=4$ 超 Yang–Mills 的电磁对偶——自守、磁性的 $A_G$ 与 Galois、电性的 $B_{G^\vee}$ 等价；Hecke 算子的交换性在拓扑场论中来自缺陷可以在时空中彼此绕行。

按工作坊官方摘要，这一视角还打算结合 Mazur–Morishita–Kapranov–Reznikov–Kim 的算术拓扑词典（Kim 即 Minhyong Kim），并解释 $L$ 函数与周期积分；那属于整个系列。本讲没有展开算术拓扑，只走完了“自守形式 = 量子力学”到“$A_G\simeq B_{G^\vee}$”这一段。

## 论证线

1. Langlands 纲领可以先用拓扑量子场论（TQFT）的语言来“画”；这不是精确陈述，而是一连串类比，后面用相对 Langlands 纲领（周期与 $L$ 函数特殊值）作为这种视角的应用。[t=00:01:28]
2. 传统自守形式理论是算术局部对称空间上的量子力学：$X=\Gamma\backslash G(\mathbb R)/K$；对 $G=\mathrm{SL}_2$ 就是 $X=\mathrm{PSL}_2(\mathbb Z)\backslash\mathbb H$。除 $L^2(X)$ 外，还可取微分形式（超对称量子力学）或上同调（拓扑量子力学）；Eichler–Shimura 理论把全纯模形式放进带系数的上同调。[t=00:05:51]
3. 有两个可调变量：数域 $F$（用整数环 $\mathcal O_F$ 代替 $\mathbb Z$；虚二次域给出 Bianchi 双曲三维流形，函数域情形给出 $\operatorname{Bun}_G(C)(\mathbb F_q)$）与 level structure（同余子群、分歧数据，物理上是插在素数处的缺陷）。[t=00:15:24]
4. 真正特殊的是可积性：Laplacian 属于一个大的交换代数，$T_p$ 与它一起作用，联合本征值可用 Satake 同构标成对偶群 $G^\vee$ 中的半单共轭类，即 Satake 参数（Langlands 参数）。[t=00:23:19]
5. 谱分解的“棱镜”把自守形式分成 Galois 表示：对未分歧的 $p$，Hecke 本征值等于 Frobenius 的本征值；自守形式限定在上同调或代数部分，系数与 Galois/Weil/Weil–Deligne 群的选择都被略过。[t=00:31:06]
6. 进一步把 Galois 侧写成 $\operatorname{Loc}_G$（Galois 表示、局部系统的模空间）：$H^\bullet_{\mathrm{dR}}([G])\cong H^\bullet_{\mathrm{Dol}}(\operatorname{Loc}_G)$，即 de Rham 型（A 型）与 Dolbeault 型（B 型）超对称量子力学被识别；这暗示镜像对称。[t=00:37:19]
7. 要承载全部结构，必须把一维量子力学换成四维拓扑场论：$A_G$（自守、磁性侧）与 $B_{G^\vee}$（Galois、电性侧）是等价的两个四维算术 TQFT；这不是与 Kapustin–Witten 的“另一条”路线，而是同一套四维 $\mathcal N=4$ 超 Yang–Mills 配上数域输入；$U(1)$ 情形是 Maxwell 理论，类域论对应 Abel 电磁对偶，Langlands 对应非 Abel $S$ 对偶。[t=00:39:38]
8. 为把 TQFT 说清楚，讲者给出 Atiyah–Segal 型公理：$n$ 维流形给数、$n-1$ 维流形给向量空间、配边给线性映射；再介绍扩张 TQFT 与缺陷。局部算子之所以对易，是因为在拓扑场论中它们可以在位形空间里彼此绕行；这至少是 Hecke 算子交换性的一个来源。[t=00:54:47]

## 主题小节

### 第 1 节 开场：把 Langlands 纲领写成 TQFT 的纲领（00:00–05:22，第 0–10 段）

**本节要回答的问题**

这个四讲系列要做什么？为什么值得用拓扑量子场论的语言来讲 Langlands 纲领？本讲之后的计划是什么？

**板书与口述要点**

- 主持人介绍：今天最后一场由 David Ben-Zvi 主讲，他会讲 Langlands 纲领以及它与物理、几何的联系。[t=00:00:00]
- 讲者的议程分两部分：先给 Langlands 纲领一幅“图景”（他自己说“图景”是客气话，其实是一幅粗糙的漫画），用拓扑量子场论的直觉来表述；再把这个观点用到相对 Langlands 纲领，即自守形式的周期与 $L$ 函数特殊值之间的关系。这是与 Yiannis Sakellaridis、Akshay Venkatesh 的合作工作。[t=00:00:28]、[t=00:01:28]
- 预先声明：这不是精确陈述，而是一系列类比，讲者只想让人相信这是思考 Langlands 纲领的一个好方式；整场讲的都是拓扑量子场论。[t=00:00:59]
- 笔记资源：有一小时版本；也有一学期版本讲义，由 Jackson Van Dyke 根据讲者的一门课整理，篇幅约几百页；本讲介于两者之间。相关论文当时尚未发表。[t=00:02:31]、[t=00:03:26]、[t=00:03:54]
- 学期讲义的封面由讲者另一名学生画成：讲者如 Odysseus，夹在象征数论的 Scylla 与象征物理的 Charybdis 之间；他说自己在两边都不完全自在，正试图小心地穿行其间。[t=00:03:54]
- 对物理与数论的图景都会有简化；Sol Friedberg 从第二天开始的讲座会与本次内容有共鸣。[t=00:04:24]
- 黑板上把“Present picture of Langlands program in terms of TQFT”与“Application to Relative Langlands（periods of aut. forms $\leftrightarrow$ L-fns）”并置。[t=00:04:50]

**关键公式**

本节的“公式”是纲领性口号，而不是定理：
$$
\text{Langlands program}\ \sim\ \text{topological quantum field theory},
\qquad
\text{periods of automorphic forms}\ \leftrightarrow\ L\text{-function values}.
$$
（按 [t=00:01:28] 与 [t=00:04:50] 的口述；黑板在 00:06:00 前后写出，见 `_local/ini/frames/p01/t00060.png`。此处只记目标，不给等式。）

**留下的东西**

“相对 Langlands”与周期的应用留到后面的讲次；本讲先把自守形式理论重写成量子力学，再换上四维场论的语言。此时还没有出现“四维”“$A_G$”“$B_{G^\vee}$”这些词。

### 第 2 节 自守形式的量子力学版本：从 $L^2$ 函数到上同调（05:22–14:54，第 11–30 段）

**本节要回答的问题**

自守形式究竟生活在什么空间上？为什么可以把它看成量子力学？除 $L^2$ 函数外还有哪些版本？这些版本分别对应什么？

**板书与口述要点**

- 取上半平面 $\mathbb H$，除以模群 $\mathrm{PSL}_2(\mathbb Z)$；更几何地，$X=\mathrm{PSL}_2(\mathbb Z)\backslash\mathrm{PSL}_2(\mathbb R)/\mathrm{SO}_2$。这是“算术局部对称空间”的一个例子。[t=00:05:51]、[t=00:06:19]
- 最传统的版本：在 $X$ 上取 $L^2$ 函数，以双曲 Laplacian 为 Hamilton 量；把 $X$ 当成相空间，研究按 Laplacian 本征函数的谱分解。这是“普通量子力学”，只不过空间不是通常的空间。[t=00:07:16]
- 超对称版本：像 Witten 关于 Morse 理论的文章那样，把 $L^2$ 函数换成 $L^2$ 微分形式，加入 de Rham 微分作为费米对称性；仍有一个作用在形式上的 Laplace 算子。[t=00:08:13]
- 拓扑版本：认真对待微分，取 de Rham 复形的上同调；于是研究对象成了模曲线的上同调。[t=00:08:43]
- 为了让问题足够丰富，可以取带局部系数的上同调；Eichler–Shimura 理论说明，经典全纯模形式虽然未必是函数，却可以在带适当系数的上同调中被捕获。这就是在“物理式设置”里寻找模形式的地方。[t=00:09:14]
- 另一种做法：不在 $\mathrm{PSL}_2(\mathbb Z)\backslash\mathbb H$ 上取 $L^2$，而在群 $\mathrm{PSL}_2(\mathbb R)$ 本身上取 $L^2$；于是有整个酉表示作用，问题变成表示论。物理上可把它看成带对称性的量子力学、耦合到规范场的量子力学。[t=00:10:12]、[t=00:11:11]
- 推广到一般约化群 $G$：需要同时理解 $G(\mathbb R)$、$G(\mathbb Z)$ 两个版本；附上一个算术局部对称空间 $X=\Gamma\backslash G(\mathbb R)/K$，即对称空间除以格。讲者说这已经极其复杂：不是 $\mathbb R^n$ 上的自由系统，而是复杂奇异空间上的自由系统；Langlands 纲领在这个设置里已经够难了。[t=00:11:42]、[t=00:12:31]、[t=00:13:35]
- 可加入系数系统（向量值版本、某个丛中的系数），但他不想加入相互作用；大量结构来自群对称性。这个量子力学问题“极其特殊”，有一系列待解释的特征。[t=00:14:06]
- 讲者口述中的 “modulus theory”（[t=00:11:11] 前后）含义不确定，可能是 “modular forms theory” 或 “moduli theory”；此处不据它下结论，语料中已标〔?〕。

**关键公式**

黑板与口述给出的空间：
$$
X=\Gamma\backslash G(\mathbb R)/K,\qquad
\Gamma=G(\mathbb Z),
$$
$$
G=\mathrm{PSL}_2:\quad
X=\mathrm{PSL}_2(\mathbb Z)\backslash\mathbb H
=\mathrm{PSL}_2(\mathbb Z)\backslash\mathrm{PSL}_2(\mathbb R)/\mathrm{SO}_2 .
$$
三个版本可写成（[t=00:07:16] 至 [t=00:08:43]；对应 00:15:00 抽帧里的板书）：
$$
\mathrm{QM}:\ L^2(X),\ \Delta_{\mathrm{hyp}};\qquad
\mathrm{SQM}:\ (\Omega^\bullet X,d);\qquad
\mathrm{TQM}:\ H^\bullet(X,\text{coeff}).
$$
Eichler–Shimura 的要点（口述，不写具体系数）：全纯模形式可在 $H^\bullet(X,\text{局部系数})$ 中实现。
另有群版本 $L^2(\mathrm{PSL}_2(\mathbb R))$，其作用为整个酉表示。[t=00:10:12]

![图 1　[00:07:00] 下板：Automorphic forms as QM；$X=[\mathrm{PSL}_2(\mathbb R)]=\mathrm{PSL}_2(\mathbb Z)\backslash\mathbb H=\mathrm{PSL}_2(\mathbb Z)\backslash\mathrm{PSL}_2(\mathbb R)/\mathrm{SO}_2$，下边分别标注 “arithmetic” 与 “symmetric space”。（画面在 ASR 第 14–15 段之间）](figures/p01_fig1.jpg)

**留下的东西**

量子力学框架还没有把数域 $F$ 与 level structure 装进去，也没有解释为什么 Laplacian 的本征空间会高度简并；这些“特殊特征”是后面几节的主线。讲者自己的判断是：仅靠量子力学不足以讲完 Langlands。

### 第 3 节 算术变量：数域、$\operatorname{Bun}_G$ 与 level structure（14:54–22:16，第 31–45 段）

**本节要回答的问题**

这个量子力学依赖哪些变量？数域 $F$ 进入后空间长什么样？函数域情形为什么会是丛的模空间？同余子群（level structure）在物理上对应什么？

**板书与口述要点**

- 讲者说有三样东西要逐一提出来；第一件是“时空的选择”，其实只是空间的选择。这里有一个依赖 $\mathbb Z$ 的选择，可以将其替换。[t=00:14:54]
- 取 $F$ 为数域，即 $\mathbb Q$ 的有限扩张；真正关心的是整数环 $\mathcal O_F$（它推广 $\mathbb Z$）。[t=00:15:24]
- 于是局部对称空间依赖的不只是 $G$，还有 $F$：
  $\Gamma=G(\mathcal O_F)$，
  $G(F\otimes_{\mathbb Q}\mathbb R)$ 是若干份 $\mathbb R$ 与 $\mathbb C$ 的乘积；再除以极大紧子群和格，得到算术局部对称空间。[t=00:15:53]、[t=00:16:24]
- 例子：取虚二次域 $F$，群仍为 $\mathrm{PSL}_2$，得到 Bianchi 流形——双曲三维流形；这类空间一般不是复流形。[t=00:16:56]、[t=00:17:28]
- 函数域情形：取有限域 $\mathbb F_q$ 上光滑射影曲线 $C$ 上的有理函数域 $F=\mathbb F_q(C)$；这时 $G$ 的空间正是 $C$ 上群 $G$ 的主丛在 $\mathbb F_q$ 上的点，即 $\operatorname{Bun}_G(C)(\mathbb F_q)$。这与 Riemann 曲面上的全纯丛、与规范理论有关。[t=00:18:28]、[t=00:18:57]
- 所以算术局部对称空间可以想成某种“神秘曲线”上某种丛的空间的类似物；$\operatorname{Bun}_G$ 这个词让人感觉在做几何、做规范理论。这一点在物理解释里很重要。[t=00:19:24]、[t=00:19:50]
- 第二个变量更常先做：若只研究整个模群 $\mathrm{PSL}_2(\mathbb Z)$ 的模形式，理论不够丰富，可以取同余子群。讲者称这是“分歧数据”或“level structure”的选择。[t=00:20:19]
- 具体地，取正整数 $N$（想成一堆素数的乘积），模 $N$ 加同余条件，把 $\mathrm{PSL}_2$ 换成同余子群；最著名的是 $\Gamma_0(N)$，即模 $N$ 约化后呈上三角的矩阵。[t=00:20:48]、[t=00:21:16]
- 重要的是：对一个固定的群和域，把所有不同 level 的问题放在一起考虑；level 是问题依赖的自然变量。物理上它将是插在某些素数处的某个“无序算子/缺陷”，在整除 $N$ 的素数处制造奇点；$\operatorname{Bun}$ 与模空间的语言在后面会继续出现。[t=00:21:44]、[t=00:22:16]

**关键公式**

数域情形（[t=00:15:24]–[t=00:16:24]）：
$$
X_{G,F}=G(\mathcal O_F)\backslash G(F\otimes_{\mathbb Q}\mathbb R)/K,
\qquad
F\otimes_{\mathbb Q}\mathbb R\cong \mathbb R^{r_1}\times\mathbb C^{r_2}.
$$
例子（[t=00:16:56]）：
$$
F=\mathbb Q(i),\ G=\mathrm{PSL}_2
\ \Longrightarrow\
\Gamma\backslash \mathrm{PSL}_2(\mathbb C)/K\ \text{为双曲三维流形}.
$$
函数域情形（[t=00:18:28]）：
$$
F=\mathbb F_q(C),\quad C\ \text{光滑射影曲线},\qquad
G(F)\simeq \operatorname{Bun}_G(C)(\mathbb F_q).
$$
level structure 的一个例子（[t=00:20:48]、[t=00:21:16]；讲者口述“mod $N$ 上三角”，不是逐字念公式）：
$$
\Gamma_0(N)=\left\{
\begin{pmatrix}a&b\\c&d\end{pmatrix}\in \mathrm{SL}_2(\mathbb Z):
N\mid c
\right\}.
$$

**留下的东西**

数域 $F$ 与 level structure 这两个变量已经出现，但还没有进入谱分析。讲者口述虚二次域时说“取某个正数的平方根”，板书例子却是 $F=\mathbb Q(i)$；按“虚二次域”的通常定义，应是负数的平方根。此处以板书例子为准。level 对应的同余子群与“缺陷”的语言也只给了定性类比。

### 第 4 节 量子可积性、Hecke 算子与 Satake 同构（22:16–31:06，第 46–63 段）

**本节要回答的问题**

为什么说这个问题是量子可积系统？Hecke 算子是什么？它们为什么重要？如何给它们的联合本征值命名？

**板书与口述要点**

- 讲者强调，这个量子力学问题真正特殊的地方是：Laplacian 的本征空间高度简并，而存在大量与 Laplacian 对易的算子帮助解决简并。用他的话，Laplacian 属于一个大的交换算子代数；应该把它们同时对角化，并且大致有“重数为一”。[t=00:22:16]、[t=00:23:19]
- 这就是“量子可积系统”：不是一个算子，而是一整族对易算子。这些就是 Hecke 算子；在 $\mathrm{PSL}_2$ 情形，对每个素数 $p$（或每个不分歧的素数 $p\nmid N$）有一个 $T_p$；对 $T_p$ 取多项式可以得到更多算子。[t=00:24:15]
- 直观类比是图 Laplacian：模曲线（或椭圆曲线）上的函数可以在 $p$-同源形成的自然“最近邻图”上取平均；这些算术局部对称空间有一大堆自然的对应，产生的算子神奇地对易，并且与 Laplacian 对易。这是 Langlands 纲领视角下最重要的结构。[t=00:25:07]、[t=00:25:37]
- 理解 Hecke 算子来源的一个旁注：在一个素数 $p$ 处引入分歧，再把它拿掉；虽然回到原来的空间，能利用这个“引入-去掉”操作，就多看到了对称性。Hecke 算子可看成“分歧的影子”。[t=00:26:04]
- Satake 同构：固定素数处的 Hecke 代数同构于对偶群 $G^\vee$ 的表示环；等价地，是 $G^\vee$ 上共轭不变函数（或在极大环面 $T^\vee$ 上 Weyl 群不变函数）。对 $\mathrm{PSL}_2$，Langlands 对偶是 $\mathrm{SL}_2$；其有限维表示由基本二维表示生成，于是 Hecke 代数就是 $\mathrm{SL}_2(\mathbb C)$ 的表示环。[t=00:27:06]、[t=00:27:41]
- 因此联合本征值就是 $G^\vee$ 的半单共轭类（一堆本征值），也就是 Satake 参数（Langlands 参数）。讲者明确说他不打算细讲对偶群；例如 $G=\mathrm{GL}_n$ 对偶还是 $\mathrm{GL}_n$，$\mathrm{SL}_n$ 与 $\mathrm{PGL}_n$ 对偶；它甚至会把群型换成不同的型，但组合上是把 Cartan 对偶化、Weyl 群保持不变。[t=00:28:13]、[t=00:28:45]、[t=00:29:15]
- 关键识别：Hecke 算子的联合本征值对应 $G^\vee$ 中的半单共轭类；换句话说，$G^\vee$ 的半单共轭类给出这些联合本征值的“名字”。[t=00:29:49]、[t=00:30:32]

**关键公式**

固定素数处的 Satake 同构（口述；对应 00:30:00 抽帧的板书）：
$$
\mathcal H_p\cong \operatorname{Rep}(G^\vee)
\cong \mathbb C[G^\vee]^{G^\vee}
\cong \mathbb C[T^\vee]^{W}.
$$
于是
$$
\text{Hecke 算子的联合本征值}
\ \longleftrightarrow\
G^\vee\text{ 中的半单共轭类}
\ \cong\ T^\vee/W,
$$
它们被称为 Satake 参数或 Langlands 参数。对 $G=\mathrm{PSL}_2$，$G^\vee=\mathrm{SL}_2$，而
$$
\operatorname{Rep}(\mathrm{SL}_2)=\mathbb C[\text{基本二维表示}],
$$
即 $\mathrm{SL}_2(\mathbb C)$ 的表示环。

**留下的东西**

Satake 同构只解决了“固定素数处”的局部问题，给联合本征值起了名字；还没有说明这些半单共轭类从哪里来，也没有把它们拼成一个整体的对象。下一节用“棱镜”把局部本征值拼成 Galois 表示。

### 第 5 节 Langlands 棱镜：Galois 表示、$\operatorname{Loc}_G$ 与 $A_G/B_G$（31:06–39:38，第 64–80 段）

**本节要回答的问题**

Hecke 本征值为什么能用 Galois 表示来标记？机制是什么？如何把“谱分解”改写成量子力学之间的对应？为什么最终要走向四维场论？

**板书与口述要点**

- 讲者用 Dark Side of the Moon 封面的棱镜作图：光（自守形式）通过棱镜（Hecke 谱分解），分成各种颜色（Galois 表示）。他强调这不是全部自守形式，而是“上同调自守形式”或稍大的“代数自守形式”。[t=00:31:06]、[t=00:31:36]、[t=00:32:09]
- 精确机制：对未分歧的素数 $p$，Galois 表示的 Frobenius 共轭类在 $G^\vee$ 中给出半单共轭类，其本征值就是 Hecke 本征值（Satake 参数）。所以看似随机的一堆 Hecke 本征值，被一个全局的 Galois 表示统一起来。[t=00:33:33]、[t=00:34:02]
- 讲者坦承自己会非常马虎：复系数还是 $\ell$-adic 系数、Galois 群还是 Weil 群还是 Weil–Deligne 群、实（archimedean）处怎么处理，都不细究；这里只把它们统称 Galois 表示。[t=00:32:41]、[t=00:33:15]、[t=00:33:33]、[t=00:35:05]
- 换一种说法：上同调自守形式的空间可以被识别为“Galois 表示上的全纯/代数函数”。记 $\operatorname{Loc}_G$ 为 Galois 表示的空间（即局部系统的空间，也叫 Langlands 参数空间）；希望能得到向量空间的同构，而不只是一组基元素匹配。[t=00:36:15]、[t=00:37:19]
- 于是他写
  $H^\bullet_{\mathrm{dR}}([G])\cong H^\bullet_{\mathrm{Dol}}(\operatorname{Loc}_G)$，
  把 A 型（de Rham）和 B 型（Dolbeault）超对称量子力学等同起来；使用字母 A、B 隐约呼应镜像对称。讲者自己说这一步可能已经超出“有用编码”的范围。[t=00:37:19]、[t=00:37:50]、[t=00:38:18]
- 但结论是：只把自守形式理论想成这个空间上的量子力学，会漏掉故事的一大部分。他提议一个更丰富的范式：把自守形式理论升级为某种 $A_G$，把 Galois 表示理论升级为某种 $B_{G^\vee}$；$A_G$ 是某种“三维加一维的拓扑量子场论、算术拓扑量子场论”（不管这些词具体是什么意思），Langlands 纲领则是两个场论的等价——物理意义上的对偶。[t=00:38:46]、[t=00:39:17]
- 板书把 $A_G$ 一侧标为“magnetic”，把 $B_G$ 一侧标为“electric”，中间是棱镜；两侧都写“3+1 dim arithmetic TQFT”。[t=00:41:02]

**关键公式**

Hecke 本征值来自 Frobenius（[t=00:34:02]）：
$$
\rho:\operatorname{Gal}(\bar F/F)\longrightarrow G^\vee(\mathbb C),
\qquad
\rho(\operatorname{Frob}_p)\in G^\vee_{\rm ss}/\text{conj}
\ \longleftrightarrow\
\{T_p\text{ 的本征值}\}.
$$
向量空间层面的改写（[t=00:37:19]，板书约 00:38:00 写出）：
$$
H^\bullet_{\mathrm{dR}}([G])
\ \cong\
H^\bullet_{\mathrm{Dol}}(\operatorname{Loc}_G),
\qquad
\operatorname{Loc}_G=\{\rho:\pi_1\to G(\mathbb C)\},
$$
即 de Rham 型（A 型）与 Dolbeault 型（B 型）超对称量子力学被识别。讲者口述中的 “$0q0$ star cohomology” 听不清，但板书给出的就是 $H^\bullet_{\mathrm{Dol}}$，通常与 $H^{0,\bullet}$ 相关；语料中对应处标〔?〕。

更高层的提议（[t=00:38:46]、[t=00:41:02]）：
$$
A_G\ \simeq\ B_{G^\vee},
\qquad
A_G:\ \text{automorphic/magnetic},\quad
B_{G^\vee}:\ \text{Galois/electric}.
$$
（ASR 把两侧都记作 “$A_G$、$B_G$”；按学期讲义与板书，Galois 侧应对偶群 $G^\vee$。）

![图 2　[00:35:00] 下板：Langlands 棱镜与 Galois 表示。可读 “colors: Galois reps”“Joint spectrum of Hecke on $H^\bullet([G])$”“$\operatorname{Gal}\bar F/F\to G^\vee$”“$[\rho(\operatorname{Frob}_p)]$”；上板残留 “joint eigenvalues of Hecke operators $\leftrightarrow$ ss conj classes in $G^\vee$” 等字样。（画面在 ASR 第 72 段附近）](figures/p01_fig2.jpg)

**留下的东西**

$A_G\simeq B_{G^\vee}$ 仍只是提议；没有定义 $A_G$ 或 $B_{G^\vee}$，也没有证明。下一步要回答它与 Kapustin–Witten 的关系，以及为什么可以有“算术”版本。

### 第 6 节 Kapustin–Witten 与电磁对偶：这条路线与几何 Langlands 的关系（39:38–44:08，第 81–89 段）

**本节要回答的问题**

这跟 Kapustin–Witten 用镜像对称讲几何 Langlands 是两回事吗？电磁对偶在数域上是什么意思？有没有严格定义？

**板书与口述要点**

- 听众问：这是否与 Kapustin–Witten 的路线完全不同？Kapustin–Witten 也用镜像对称给出非常类似的对偶。讲者答：这是同一个东西；他要用同一套四维规范理论，但输入新的对象——不是二维、三维、四维流形，而是数域这样的“算术怪兽”。[t=00:39:38]、[t=00:40:07]、[t=00:40:31]
- Kapustin–Witten 在 2008 年漂亮地解释了如何把几何 Langlands 纲领放进四维规范理论；那是一个关于 Riemann 曲面、没有数论的故事。现在要把同一个图景从“真正的流形”扩张到“神话般的算术怪兽”。[t=00:40:07]、[t=00:40:31]
- 没有严格的数学定义：讲者明确说不知道如何在算术流形上定义规范理论或超对称规范理论。这只是范式、思考方式。他主张把“几何 Langlands”与“算术 Langlands”的区分划掉：这是同一个主题，只是在不同体制下求值。[t=00:40:31]、[t=00:41:02]
- 规范理论的设置：Kapustin–Witten 考虑四维超 Yang–Mills（具体是某种超对称扩张）；若 $G=U(1)$，就是 Maxwell 理论的超对称版本。经典 Maxwell 理论与量子 Maxwell 理论都有电磁对偶，这一点会写在这块黑板上。[t=00:41:55]、[t=00:42:25]
- 但不是在普通时空上研究电和磁，而是“想象在整数的谱（$\operatorname{Spec}\mathbb Z$）上研究电和磁”；这应当就是类域论。于是类域论成为数域上的电磁对偶理论。[t=00:42:25]、[t=00:42:54]
- 于是 Langlands 纲领成为数域设置下的非 Abel $S$ 对偶理论。讲者再次强调这是漫画：他并不声称能在算术流形上定义超对称规范理论。[t=00:42:54]、[t=00:43:35]
- 他还提到时间安排（“530？520？”），说不想耽误酒会，决定讲到五点。[t=00:43:35]

**关键公式**

口号层面的对应（[t=00:42:25]、[t=00:42:54]）：
$$
\begin{aligned}
G=U(1):\quad &\text{四维 }\mathcal N=4\text{ 超 Yang--Mills}
\ \sim\ \text{超对称 Maxwell},\\
&\text{类域论}\ \longleftrightarrow\ \text{数域上的（Abel）电磁对偶},\\
&\text{Langlands}\ \longleftrightarrow\ \text{数域上的非 Abel }S\text{ 对偶}.
\end{aligned}
$$
这里的“四维”指 Kapustin–Witten 的 $4d$ $\mathcal N=4$ 规范理论；“算术”指把 $\operatorname{Spec}\mathcal O_F$（特别是 $\operatorname{Spec}\mathbb Z$）当作三维空间、再乘上 $S^1$ 或区间得到四维对象。本讲只给了隐喻，没有给出作用量。

**留下的东西**

这一节没有构造任何算术规范理论；它只是把上一节的 $A_G\simeq B_{G^\vee}$ 与 Kapustin–Witten 的物理图景对齐。讲者说“下一个问题”要弄清楚 TQFT 到底是什么，于是转入形式定义。

### 第 7 节 TQFT 的形式：Atiyah–Segal、配边函子与扩张 TQFT（44:08–54:47，第 90–110 段）

**本节要回答的问题**

什么是拓扑量子场论？配分函数、状态空间、配边之间如何组织？为什么四维规范理论的顶维配分函数难定义？有哪些自然的推广？

**板书与口述要点**

- 接下来只给大抵是 Atiyah–Segal 的形式主义；不给量子场论的完整定义，但 TQFT 这个结构有明确的数学理论。[t=00:44:07]、[t=00:44:38]
- TQFT $Z$ 是配边范畴的一个表示：给流形附不变量，给配边附态射；先看维数至多 $n$ 的流形。[t=00:45:11]
- 顶维：给一个紧 $n$ 维流形 $M$ 附一个复数 $Z(M)$，即配分函数；它在不交并下乘法：$Z(M_1\sqcup M_2)=Z(M_1)Z(M_2)$。[t=00:45:32]、[t=00:46:04]
- 配分函数出了名地难在数学上定义：在代数形式主义里基本永远不会被定义；存在时需要分析，有时根本不存在。所以讲者将只谈生活在更低维的结构。[t=00:46:04]
- 余一维：给一个 $(n-1)$ 维流形 $N$ 附一个复向量空间 $Z(N)$；不交并映到张量积。这可以想成“固定时间的量子化”，即状态空间。[t=00:46:36]、[t=00:47:05]
- 相对版本：若 $M$ 是带边界的 $n$ 维流形，$Z(M)$ 不是数，而是 $Z(\partial M)$ 中的向量（对边界场的某种泛函）。等价地，把 $M$ 看成从入射边界到出射边界的配边，则 $Z(M)$ 是从 $Z(N_{\rm in})$ 到 $Z(N_{\rm out})$ 的线性映射；它们在配边复合下复合。因此 TQFT 是从配边范畴出发的函子。[t=00:47:36]、[t=00:48:07]、[t=00:48:36]
- 裤子面给乘法；把一个 $n$ 维流形沿余一维子流形切开，$Z(M)$ 可写成两侧向量的配对。这是配分函数局域性的强版本。[t=00:49:08]、[t=00:49:39]、[t=00:50:09]
- 由公理可得 $Z(N\times S^1)=\dim Z(N)$。因此若顶维真的给数，则所有 $Z(N)$ 都必须有限维。可惜在四维感兴趣的例子（如规范理论）中，状态空间基本都不是有限维的；所以顶维配分函数在这个形式主义里实际上得不到。[t=00:50:34]、[t=00:51:08]
- 两种扩充：其一是扩张 TQFT：$n-2$ 维流形给范畴，带边界的 $n-1$ 维流形给范畴中的对象；与 Ruth Lawrence、Dan Freed、Baez、Dolan 等人有关。[t=00:51:43]、[t=00:52:15]、[t=00:53:13]
- 其二是物理上更自然的“缺陷”：取一个 $n$ 维 QFT，允许各种维度的延展对象存在。这是下一节的内容。[t=00:54:16]、[t=00:54:47]

**关键公式**

Atiyah–Segal 型数据（[t=00:45:32]–[t=00:47:36]；对应 00:47:00 抽帧）：
$$
Z:\ \operatorname{Bord}_n\longrightarrow \mathrm{Vect},\qquad
Z(M)\in\mathbb C\ (M^n\text{ 闭}),\qquad
Z(N)\in\mathrm{Vect}\ (N^{n-1}),
$$
$$
Z(M):Z(N_{\rm in})\to Z(N_{\rm out}),\qquad
Z(M_1\cup_N M_2)=\langle Z(M_1),Z(M_2)\rangle,
$$
$$
Z(\text{裤子面})\ \text{给出}\ Z(S^1)\ \text{上的乘法},\qquad
Z(N\times S^1)=\dim Z(N).
$$
扩张版本（[t=00:53:13]）把 $n-2$ 维流形映到范畴，把带边界的 $n-1$ 维流形映到该范畴的对象。

![图 3　[00:47:00] 下板：“Rough sketch of $n$-dim TQFT”；$Z$ 把配边范畴映到向量空间，顶维流形给 $\mathbb C$（配分函数），$(n-1)$ 维流形给向量空间（Hilbert 空间）。讲者正在解释。](figures/p01_fig3.jpg)

**留下的东西**

TQFT 公理只给出了“数据怎么组织”；还没有解释为什么对自守形式问题有用。讲者说下一步进入物理上更自然的缺陷语言，并在时间允许处收尾。

### 第 8 节 缺陷、局部算子的对易性与问答（54:47–01:02:46，第 111–127 段）

**本节要回答的问题**

缺陷在 TQFT 中如何形式化？为什么局部算子的代数往往是交换的？这与 Hecke 算子的对易性有什么关系？讲者如何回答关于二维 CFT 与几何 Langlands 的提问？

**板书与口述要点**

- 物理中极重要的一环是缺陷；讲者转述 Seiberg 的报告：场论的结构很大程度上由各种维度的缺陷给出。[t=00:54:47]
- 给定 $n$ 维 QFT $Z$，允许它有各种维度的延展对象：线缺陷、局域算子等。数学上，这相当于不只给流形 $M$ 附不变量，而是给 $M$ 连同某个低维嵌入子流形附不变量；讲者用绿色粉笔作标记，称绿色为线缺陷。[t=00:55:18]、[t=00:56:18]
- 局域算子是零维缺陷，即发生在一点的东西；有闭流形 $M$ 时，插入局域算子给的是期望值。可以问：在时空一点允许做什么测量？[t=00:56:47]、[t=00:57:17]
- 这些缺陷定义代数，而且往往是交换代数。例子：取 $N$ 乘以时间区间，插入绿色和黄色两个局域算子。没有插入时，柱体给恒等映射；在 TQFT 中没有时间演化。插入绿色给一个算子，插入黄色给另一个算子；两个都插入给出某种复合。[t=00:57:48]、[t=00:58:21]、[t=00:58:48]
- 关键：只要图景超过一维，因为一切都是拓扑的，可以让这些算子连续移动、彼此绕行；一切计算在位形空间上局部常值。于是绿色乘黄色等于黄色乘绿色。讲者说，在量子场论中你有很多缺陷算子；一旦有足够空间让它们彼此绕行，就得到对易算子；这至少是 Hecke 算子交换性的一个来源。[t=00:59:22]、[t=00:59:50]、[t=01:00:00]
- 时间到。讲者预告接下来讲 A、B 理论；再往后讲维数 0、1、2、3 的算子，并解释它们如何对应 Langlands 纲领中的现象。[t=01:00:31]
- 问答：有人问二维 CFT 中 Frenkel 的几何 Langlands 图景是否属于这一套。讲者答：相关。临界 level 的故事出现在 Feigin–Frenkel、Beilinson–Drinfeld 等人工作中；它在四维超 Yang–Mills 中不太自然，在六维 $(2,0)$ 超共形场论中更自然。KW 图景能表达它们，却不会把它们挑出来；六维理论的结构才提示研究 $W$ 代数、临界 level，这与 AGT 猜想有关。[t=01:01:13]、[t=01:01:31]、[t=01:01:56]
- 主持人再次感谢讲者，说这是当天最后一场；楼里某处应该有酒。[t=01:02:28]

**关键公式**

缺陷的插入（[t=00:56:18]、[t=00:57:48]）：
$$
Z(M;\text{green})\quad(\text{线缺陷}),\qquad
Z(M;\{x\})=\langle \mathcal O\rangle\quad(\text{点处局域算子}),
$$
柱体与局域算子的对易（[t=00:58:48]、[t=00:59:22]、[t=01:00:00]）：
$$
Z(N\times I)=\operatorname{id}_{Z(N)},\qquad
\mathcal O_{\rm green}\mathcal O_{\rm yellow}
=\mathcal O_{\rm yellow}\mathcal O_{\rm green}
\quad(\dim>1).
$$
这里 $\dim>1$ 指有时空空间让两个点绕行；若只有一维则不能交换。

![图 4　[00:58:00] 板书：Defects；$Z$ 是 $n$ 维 QFT，拥有不同维数的延展对象；“$Z(M,\text{green})$”，并写 “green = line defect”，画出带线缺陷的柱面。（画面在 ASR 第 117–118 段之间）](figures/p01_fig4.jpg)

**留下的东西**

缺陷代数与 Hecke 算子的关系只给了类比；下一讲要从 $A$、$B$ 两个具体的四维场论出发，并把维数 0、1、2、3 的缺陷逐一对上 Langlands 现象。二维 CFT 的临界 level 故事在问答中被定位到六维 $(2,0)$ 理论，但本讲没有展开。

## 讲者留下的问题

1. **没有算术规范理论的严格定义。** 讲者反复说他不知道如何在算术流形上定义规范理论或超对称规范理论；$A_G\simeq B_{G^\vee}$ 只是范式、隐喻。这既是本讲的边界，也是后续几讲要填的内容。
2. **为什么“在 $\operatorname{Spec}\mathbb Z$ 上做电动力学”是合理的？** 他只说应该如此、并给出类域论的类比，没有给出从数域到四维 TQFT 的构造或证明。
3. **自守形式侧被缩减到上同调/代数自守形式。** 讲者明确说不会看所有自守形式；复系数与 $\ell$-adic 系数、Galois/Weil/Weil–Deligne 群、实处境（archimedean place）都被故意略过。这些选择如何影响结论，本讲没有讨论。
4. **$H^\bullet_{\mathrm{dR}}([G])\cong H^\bullet_{\mathrm{Dol}}(\operatorname{Loc}_G)$ 与扩张 TQFT 的地位。** 讲者自己说前一种类比可能“超出有用范围”；扩张 TQFT 往往不是物理学家思考的方式，缺陷更自然，但两者的等价或取舍本讲没说。ASR 中相关词听不清（见下）。
5. **二维 CFT 的临界 level 故事应放在哪里？** 问答中答道：可以在 Kapustin–Witten 图景中表达，但更自然地属于六维 $(2,0)$ 超共形场论；与 $W$ 代数、AGT 猜想的精确关系，本讲只点到为止。
6. **下一讲的具体任务。** 讲者预告：讲 A、B 两个场论；讲维数 0、1、2、3 的缺陷与算子，并逐一对应 Langlands 纲领中的现象。

## 术语与记号表

| 术语/记号 | 本讲中的含义（附说明） |
| --- | --- |
| 算术局部对称空间 | $\Gamma\backslash G(\mathbb R)/K$，$\Gamma=G(\mathcal O_F)$ 或 $G(\mathbb Z)$；本讲的基本舞台。$G=\mathrm{PSL}_2$、$\Gamma=\mathrm{PSL}_2(\mathbb Z)$ 时就是模曲线。 |
| $\mathbb H$ | 上半平面；$\mathrm{PSL}_2(\mathbb R)$ 的对称空间，$X=\mathrm{PSL}_2(\mathbb Z)\backslash\mathbb H$。 |
| $L^2(X)$、$\Delta_{\mathrm{hyp}}$ | 自守形式理论的 Hilbert 空间与双曲 Laplacian；谱分解的对象。 |
| 超对称量子力学（SQM） | 把函数换成微分形式 $(\Omega^\bullet X,d)$；讲者以 Witten 的 Morse 理论文章为例。 |
| 拓扑量子力学（TQM） | 取上同调 $H^\bullet(X,\text{系数})$；模形式可在带局部系数的上同调中出现（Eichler–Shimura）。 |
| 数域 $F$、整数环 $\mathcal O_F$ | 把 $\mathbb Q$、$\mathbb Z$ 换成 $F$、$\mathcal O_F$；$F\otimes_{\mathbb Q}\mathbb R\cong\mathbb R^{r_1}\times\mathbb C^{r_2}$。 |
| Bianchi 流形 | 取虚二次域、群为 $\mathrm{PSL}_2$ 时得到的双曲三维流形（本讲板书例子 $F=\mathbb Q(i)$）。 |
| $\operatorname{Bun}_G(C)(\mathbb F_q)$ | 函数域 $\mathbb F_q(C)$ 情形下的“$G(F)$”：$C$ 上 $G$-主丛的模空间在 $\mathbb F_q$ 上的点；几何 Langlands 的舞台。 |
| level structure / 分歧数据 | 用同余子群 $\Gamma_0(N)$（模 $N$ 上三角）等替换 $\mathrm{PSL}_2(\mathbb Z)$；物理上对应插在整除 $N$ 的素数处的缺陷。 |
| Hecke 算子 $T_p$ | 对应 $p$-同源/最近邻平均状的一族算子，与 Laplacian 对易；$p\nmid N$。 |
| 量子可积系统 | 指存在大的对易算子代数（含 Laplacian），可同时对角化，并非通常意义下的可积 PDE。 |
| Satake 同构 | $\mathcal H_p\cong\operatorname{Rep}(G^\vee)\cong\mathbb C[G^\vee]^{G^\vee}\cong\mathbb C[T^\vee]^W$；给 Hecke 本征值命名为 $G^\vee$ 中的半单共轭类。 |
| Langlands 对偶群 $G^\vee$ | 与 $G$ 对偶的复群；$\mathrm{PSL}_2$ 对偶 $\mathrm{SL}_2$，$\mathrm{SL}_n$ 对偶 $\mathrm{PGL}_n$。本讲也用“对偶群”或“dual group”。 |
| Satake 参数 / Langlands 参数 | Hecke 算子的联合本征值，即 $G^\vee$ 中的半单共轭类；也可看成 $\operatorname{Loc}_G$ 中的点。 |
| 上同调自守形式 / 代数自守形式 | 出现在 $H^\bullet$ 中的自守形式，或稍大的代数族；讲者的棱镜只处理这一部分。 |
| Galois 表示 | $\rho:\operatorname{Gal}(\bar F/F)\to G^\vee(\mathbb C)$；未分歧素数处取 Frobenius 的共轭类。 |
| $\operatorname{Loc}_G$ | Galois 表示/局部系统的模空间，也叫 Langlands 参数空间；本讲把 $H^\bullet([G])$ 与 $\operatorname{Loc}_G$ 上的 Dolbeault 上同调联系起来。 |
| A 型 / B 型超对称量子力学 | 分别指 de Rham 型与 Dolbeault 型；字母 A、B 隐约呼应镜像对称。 |
| 拓扑量子场论（TQFT） | Atiyah–Segal 意义下配边范畴的表示；$n$ 维流形给数，$n-1$ 维流形给向量空间。 |
| 缺陷（defect） | 场论中允许发生在低维轨迹上的特殊对象；线缺陷、局域算子（0 维）等。 |
| $A_G$、$B_{G^\vee}$ | 本讲提议的两个四维算术 TQFT：$A_G$ 自守/磁性侧，$B_{G^\vee}$ Galois/电性侧；$A_G\simeq B_{G^\vee}$ 是 Langlands 对偶的物理表述。 |

## 时间轴

| 时间 | 段号 | 内容 |
| --- | --- | --- |
| 00:00 | 0–1 | 主持人介绍；四讲议程；用 TQFT 讲 Langlands。 |
| 00:05 | 11–14 | $X=\mathrm{PSL}_2(\mathbb Z)\backslash\mathbb H$；算术局部对称空间；$L^2$ 与 Laplacian。 |
| 00:08 | 15–18 | 超对称量子力学（微分形式）；拓扑量子力学（上同调）。 |
| 00:11 | 24–30 | 一般约化群；$G(\mathbb Z)\backslash G(\mathbb R)/K$；“不是自由系统”。 |
| 00:15 | 32–40 | 数域 $F$、$\mathcal O_F$；Bianchi 流形；$\operatorname{Bun}_G(C)(\mathbb F_q)$。 |
| 00:19 | 41–45 | 同余子群、level structure、分歧；缺陷类比。 |
| 00:22 | 46–53 | 大交换代数；$T_p$；量子可积；图 Laplacian；Hecke 对应。 |
| 00:27 | 54–63 | Satake 同构；对偶群；表示环；半单共轭类。 |
| 00:31 | 64–70 | 棱镜；上同调/代数自守形式；Galois 表示；Frobenius 本征值。 |
| 00:35 | 71–76 | $\operatorname{Loc}_G$；de Rham 与 Dolbeault 上同调；$A$、$B$ 型超对称量子力学。 |
| 00:39 | 81–89 | 与 Kapustin–Witten 相同；$G=U(1)$ 与 Maxwell；类域论；非 Abel $S$ 对偶。 |
| 00:44 | 90–100 | TQFT 公理；配分函数、状态空间、配边函子；裤子面与切割。 |
| 00:51 | 104–110 | 扩张 TQFT；范畴与对象；转向缺陷。 |
| 00:55 | 111–122 | 缺陷；线缺陷；局域算子；对易性来自绕行。 |
| 01:00 | 123–127 | 总结；下一讲计划；二维 CFT/六维 $(2,0)$ 的问答；致谢。 |

## 方法与可信度

- **材料与流程**：原始 ASR 共 128 段（下标 0–127），已完整通读；按 `BLK-007_p01_fixes.tsv` 纠错后生成 fixed 版本、117 个语料块和 8 个主题小节；每块都有英中对照。抽帧为每 60 秒一张，另有联络表；正文引用 4 张板书图。
- **可信度：B 级。** 依据是 ASR + 抽帧 + 同主题学期讲义交叉核对，**没有逐条回放原始音频/录像**。板书公式尽量以画面确认；讲者只口述而板书未写出的公式（如具体同余子群条件、$H^{0,\bullet}$ 等）已标明来源。本讲没有官方 2022 年讲义页，因此 `alignment.jsonl` 的 `page`、`anchor` 全部为 `null`；学期讲义只用于核对术语和公式，不作为录像页面锚点。
- **ASR 与纠错**：ASR 模型为 faster-whisper large-v3。纠错表共 **47 条，命中 47 条，合计 64 处替换**（原始 ASR 未改，另存 `BLK-007_p01_asr_fixed.json`）。典型误识包括 `Yanis Sakellaridis`→`Yiannis Sakellaridis`、`Bun-G`→`Bun_G`、`loc g check`→`Loc_G`、`Duran/Durand/Durham`→`de Rham`、`Dolbeau/Dilbaugh`→`Dolbeault`、`T.S. Segal/Atiyah-Siegel`→`Atiyah–Segal`、`Wey group/Wey-Delin`→`Weil group/Weil–Deligne`、`ellatic`→`ℓ-adic`、`comedian place`→`archimedean place`、`carton`→`Cartan`、`vial group`→`Weyl group`、`ball group`→`dual group`、`60 theory`→`6D theory`、`in 40/in 60`→`in 4D/in 6D`、`Fagin-Fraenkel`→`Feigin–Frenkel`、`Williamson-Drinfield`→`Beilinson–Drinfeld`。最后一项是据“临界 level、Feigin–Frenkel、6D 超共形”上下文和文献常识作出的**推测性订正，未回放确认**。
- **标〔?〕的地方**：英中对照中出现 4 处 `〔?〕`，另有一些未在语料中标〔?〕但本笔记注明不确定的点：
  1. 块 4（[t=00:01:59] 附近）：“in this western hemisphere” 无法确定指什么（可能是某个网页/讲座系列名），译为〔?〕。
  2. 块 62（[t=00:33:33] 附近）：“complex Klee groups” 可能指复 Lie 群，也可能是别的复群；译为“复〔?〕群”。
  3. 块 68（[t=00:36:48] 附近）：“0q0 star cohomology” 听不清；板书对应的是 $H^\bullet_{\mathrm{Dol}}$，推测为 $H^{0,\bullet}$ 型上同调，译为〔?〕。
  4. “modulus theory”（[t=00:11:11] 附近）含义未定；语料中保留并标〔?〕，本笔记不据此下结论。
  5. 疑问句 “B_G” 还是 “B_{G^\vee}”：讲者口述模糊，ASR 记作 $B_G$；本笔记按学期讲义和板书统一写 $B_{G^\vee}$，并已注明。
  6. 讲者口述虚二次域时说“正数的平方根”，与板书例子 $F=\mathbb Q(i)$ 不符；按标准定义应为负数平方根，已在小节中说明。
- **图片说明**（均在 `notes/figures/`，可用 `BLK_PART=p01` 重新生成）：
  - `p01_fig1.jpg`：[t=00:07:00]，下板截图；“Automorphic forms as QM”与 $X=\mathrm{PSL}_2(\mathbb Z)\backslash\mathbb H=\mathrm{PSL}_2(\mathbb Z)\backslash\mathrm{PSL}_2(\mathbb R)/\mathrm{SO}_2$；画面在 ASR 第 14–15 段之间。
  - `p01_fig2.jpg`：[t=00:35:00]，整帧截图；棱镜与 Galois 表示，板书含 “colors: Galois reps”“Joint spectrum of Hecke on $H^\bullet([G])$”和 $\operatorname{Gal}\bar F/F\to G^\vee$；画面约在 ASR 第 72 段。
  - `p01_fig3.jpg`：[t=00:47:00]，整帧截图；“Rough sketch of $n$-dim TQFT”，$n$ 维流形给 $\mathbb C$、$(n-1)$ 维流形给向量空间；画面约在 ASR 第 83 段前后。
  - `p01_fig4.jpg`：[t=00:58:00]，整帧截图；“Defects”、$Z(M,\text{green})$、“green = line defect”及带线缺陷的柱面；画面在 ASR 第 117–118 段之间。
- **完成度**：ASR 段 128；blocks 117；sections 8；翻译批次 11（`--per 11`，最后一批 7 块），缺失译文 0；图片 4 张；本笔记共 7987 个汉字。
