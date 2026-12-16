# 第 2 讲：Langlands 纲领作为电磁对偶 II

| 项目 | 内容 |
| --- | --- |
| 讲者 | David Ben-Zvi |
| 课程 | *The Langlands Program as Electric-Magnetic Duality*（4 讲） |
| 讲次 | 2/4 |
| 标题 | The Langlands Program as Electric-Magnetic Duality II |
| 日期 | 2022-08-02 |
| 时间 | 14:30–15:30（英国时间） |
| 时长 | 01:03:17（3797 s） |
| 录像 | Bilibili BV1Yg411y7mx（cid 798820309）；YouTube 1-BPvyDx8lA |
| 活动 | Isaac Newton Institute（Cambridge）工作坊 NC2W01 *Making the bridge: Exploring new connections between number theory and physics* |
| 地点 | Isaac Newton Institute, Cambridge |
| 官方讲义 | 无（黑板讲座） |
| 整理依据 | 原始 ASR（faster-whisper large-v3，127 段，末段 3792.56 s）、纠错表 45 条（119 处替换）、每 60 s 抽帧与定点板书帧；伴行笔记 Ben-Zvi–Van Dyke, *Between electric-magnetic duality and the Langlands program* 仅用于术语与公式核对 |

## 导读

**本讲要回答的问题。** 上一讲把拓扑场论（TQFT）作为理解 Langlands 纲领的比喻。本讲前半先补足 TQFT 的结构：不仅有关闭环形上的配边赋值，还有缺陷（defect）以及局部算子在拓扑场论中必然对易这一事实；后者正是 Hecke 算子族的拓扑来源。但把 Langlands 对应说成两个场论的等价时，立刻遇到障碍：Langlands 对应生活在数域上，那里并没有流形。于是讲者借用算术拓扑的字典，把数域、函数域、局部域和有限域分别放到三维、二维、一维的类比位置上，再把 Kapustin–Witten 关于几何 Langlands 的四维 $N=4$ 超对称 Yang–Mills 电磁对偶图像，扩张成一个 $(3+1)$ 维的“算术拓扑场论”。最后，在 $G=U(1)$ 的 Maxwell 理论中把这个抽象说法落到可计算的层面。

**核心结论。** 本讲给出的图景是：Langlands 对应可视为两个 $(3+1)$ 维算术拓扑场论的等价；限制到真正的三维流形时，它恢复为 Kapustin–Witten 对几何 Langlands 的解释；$A$ 侧取“自守的”拓扑（丛模空间的拓扑、上同调自守形式），$B$ 侧取“谱的/Galois 的”代数几何（Langlands 参数空间、局部系统）。在 $G=U(1)$、普通三维流形上，量子 Maxwell 理论通过连接空间的 Fourier 对偶确实具有电磁对称；做 $A$ 扭化与 $B$ 扭化后，这一对称表现为“连接空间的拓扑”与“平坦连接空间的代数几何”之间的 Poincaré 对偶。可是在算术情形，讲者明确表示不知道任何对称版本；这一讲只做到把结构摆出来，真正的 Hecke 作用要留到处理二维流形上的范畴时再讲。

**一句话概括。** 用算术拓扑把数域搬到三维流形的类比位置，再将几何 Langlands 的电磁对偶图像扩张为 $(3+1)$ 维算术场论，并用 $U(1)$ Maxwell 理论说明 $A$/$B$ 两侧的“整块拼图”只是完整电磁对称被拓扑扭化后的两半。

## 论证线

1. $n$ 维拓扑场论是 Atiyah–Segal 函子：闭 $n$ 维流形给数，$(n-1)$ 维流形给向量空间，$(n-2)$ 维流形给范畴；圆柱上时间演化是恒等算子，一切赋值对输入数据局部常值。[t=00:02:00]
2. 缺陷是场论到“带嵌入子流形的流形”的扩张；局部算子即零维缺陷，由小球面上的态标记（态—算子对应）；在足够高的维数中这些局部算子对易，因为点可以在构形空间里连续移动。[t=00:08:24]
3. 高维缺陷之间的界面给出 $\operatorname{Hom}$，因此缺陷构成（高阶）范畴；Lurie 的带奇点配边假设给出分类框架，但要求越来越强的有限性条件，物理上有兴趣的例子通常做不到最顶层。[t=00:14:00]
4. 数域的整环谱 $\operatorname{Spec}\mathcal{O}_F$ 像三维流形：Artin–Verdier 对偶类比 Poincaré 对偶，但它无定向（分圆特征扭化）且非紧（漏掉无穷处的素点）；函数域上的曲线像“在圆上纤维化的三维流形”，有限域像圆，素数像结，局部域像二维环面。[t=00:22:00]
5. 于是可以设想一个 $(3+1)$ 维算术拓扑场论，时间方向仍取 $\mathbb{R}$，不引入新的四维流形；限制到真正的三维流形时恢复 Kapustin–Witten 的图像，而 $A$ 侧与 $B$ 侧分别对应自守侧与谱/Galois 侧。[t=00:37:00]
6. 在整体算术情形，$A$ 侧是上同调自守形式，可写成丛空间 $\mathrm{Bun}_G$ 的上同调；$B$ 侧是 Galois 表示形变空间上的代数分布（对偶化丛的截面），Langlands 对应该识别这两个向量空间；数域情形尚无精确表述，函数域情形已有 Arinkin–Gaitsgory–Kazhdan–Raskin–Rozenblyum–Varshavsky 的精确表述。[t=00:44:00]
7. 取 $G=U(1)$ 之后才第一次出现“电”和“磁”：量子 Maxwell 理论把 Hilbert 空间取为连接空间的 $L^2$，连接空间分解为磁通量格 $H^2(M;\mathbb{Z})$、无穷维微分形式部分（可忽略）与平坦连接 $H^1(M;U(1))$；经典与量子的电磁对偶分别对应 $F\leftrightarrow *F$ 与 Fourier 对偶。[t=00:53:00]
8. 拓扑化之后：$N=4$ 超对称 Maxwell 理论把 $U(1)$ 连接换成 $C^\times$ 连接；$A$ 扭化取连接空间的上同调，$B$ 扭化取平坦 $C^\times$ 连接上的全纯函数/Dolbeault 上同调；$b_2=b_1$ 使两侧对上，非阿贝尔推广就是 Kapustin–Witten 的 $S$ 对偶。[t=00:57:00]

## 主题小节

### 第 1 节 拓扑场论的回顾：Atiyah–Segal 公理、局部常值与 bordism（00:00–05:31，第 0–10 段）

**本节要回答的问题**

什么是 $n$ 维拓扑场论？时间演化在拓扑场论中如何体现？“拓扑”这一要求对场论的数据意味着什么？

**板书与口述要点**

- 开场说明时间紧、前一场报告与后一场报告可能和本讲多处呼应（Sol Friedberg、Steve Kudla）。接着从上一讲末尾继续。[t=00:00:01]
- 板书把 $n$ 维拓扑场论写成 $\mathcal{Z}$：闭 $n$ 维流形 $M$ 给数，$(n-1)$ 维流形 $N$ 给向量空间，$(n-2)$ 维流形 $P$ 给范畴。这是 Atiyah–Segal 框架的函子性一面。[t=00:02:00]
- 场论定义在拓扑/光滑流形上而非黎曼流形上，因此不依赖度规；时间演化对应 $N$ 与区间的乘积，给出恒等算子，哈密顿量被“杀掉”；一般配边 $N_1\to N_2$ 才给出非平凡态射。[t=00:02:30]
- “拓扑”要求每一项赋值在所有参数上局部常值：例如在构形空间上是局部常值的，流形族上的数在连通分支上为常数。[t=00:04:30]
- 除配边函子性外，物理上同样重要但数学上较少讨论的是缺陷（defects）；这将是后文主线。[t=00:05:20]

![图 1　[t=00:05:00] 黑板上 $n$ 维拓扑场论的三行赋值：$n$ 维流形给数、$(n-1)$ 维给向量空间、$(n-2)$ 维给范畴；右侧写着“$\mathcal{Z}$ locally constant over config space”。图中可见 Board 1 与 Board 2 的板书。](figures/p02_fig1.jpg)

**关键公式**

$$
\mathcal{Z}(M^n)\in\mathbb{C},\qquad
\mathcal{Z}(N^{n-1})\in\mathrm{Vect},\qquad
\mathcal{Z}(P^{n-2})\in\mathrm{Cat}.
$$

$$
\mathcal{Z}(N^{n-1}\times I)=\operatorname{id}_{\mathcal{Z}(N^{n-1})}.
$$

配边 $W:N_1\to N_2$ 给出态射 $\mathcal{Z}(W):\mathcal{Z}(N_1)\to \mathcal{Z}(N_2)$；配边的粘合对应态射的复合。

**留下的东西**

“缺陷”这一物理结构以及局部算子的对易性。讲者预告：Hecke 算子给出一大族对易算子，这正是 Langlands 纲领的起点，而拓扑场论中的缺陷将解释这种对易性。

### 第 2 节 缺陷、局部算子的对易性与态—算子对应（00:05:31–00:19:01，第 11–37 段）

**本节要回答的问题**

缺陷是什么？局部算子从哪里来？为什么局部算子在拓扑场论中对易？高阶范畴为什么会从缺陷中出现？

**板书与口述要点**

- 缺陷按余维（codimension）编号。一条余维 $k$ 的缺陷意味着把场论从“裸流形”扩张到“带一个嵌入余维 $k$ 子流形的流形”，并要求同样的局部常值不变性。[t=00:05:31]
- 局部算子是零维缺陷（点）。在 $N\times I$ 的图中放进一个绿点或红点，因为一切局部常值，点的位置无关紧要，于是得到算子 $\mathcal{Z}(\text{绿点})$、$\mathcal{Z}(\text{红点})$，它们作用在同一个 Hilbert 空间上。[t=00:07:30]
- 对易性的图像：先做绿再做红是一个复合；把红点沿构形空间中的一参数路径移到绿点之前是另一个复合。路径上一切局部常值，所以两个复合相同，即 $ab=ba$。板书在该处写着 $ab=ba$。[t=00:09:00][t=00:11:00]
- 态—算子对应：在一个点周围挖掉一个小球 $B^n$，得到从 $N\sqcup S^{n-1}$ 到 $N$ 的配边；因此小球面上的向量空间元素给出 $N$ 上的算子。讲者说这是拓扑场论和共形场论中才有的干净陈述，在一般量子场论中并不如此。[t=00:12:30][t=00:13:30]
- 最一般的版本是 Lurie 的带奇点配边假设：局部算子的数据等价于小球面上的一个态。[t=00:14:10]
- 线缺陷（余维二）的链环是圆，所以由附在圆上的态/范畴标记；缺陷之间的界面给出态射与 $\operatorname{Hom}$，所以线缺陷成范畴，更高维缺陷成高阶范畴。讲者说这是“为什么场论里出现高阶范畴”的较物理的说法。[t=00:15:30][t=00:18:00]
- 讲者特别强调：他不知道算术情形中配边是什么，这也是后面要改以缺陷为主线的理由（见第 5 节）。[t=00:43:15]

**关键公式**

局部算子 $a,b$ 来自 $N\times I$ 中的点缺陷，且

$$
a=\mathcal{Z}(\text{绿点}),\qquad b=\mathcal{Z}(\text{红点}),\qquad ab=ba.
$$

态—算子对应给出映射

$$
\mathcal{Z}(S^{n-1})\otimes \mathcal{Z}(N)\longrightarrow \mathcal{Z}(N),
$$

即小球面上的态给出 $\mathcal{Z}(N)$ 上的算子。更一般地，余维 $k$ 缺陷由链环 $S^{k-1}$ 上的态标记；例如 $n=3$ 时，余维 2 的线缺陷链环为 $S^1$，零维局部算子的链环为 $S^2$。（讲者现场对 $n-k$ 与 $\pm 1$ 的记号表示犹豫，此处按他给出的两个例子补注。）

**留下的东西**

局部算子的对易性，以及“缺陷→高阶范畴”的结构。下一小节将用配边假设回答“拓扑场论有多少”的分类问题，再转入 Langlands 纲领。

### 第 3 节 分类问题、有限性条件与转向 Langlands 纲领（00:19:04–00:21:29，第 38–42 段）

**本节要回答的问题**

拓扑场论的空间有多大、有多少不等价对象？配边假设给出的分类为什么需要有限性？既然 Langlands 对应没有流形，如何继续？

**板书与口述要点**

- 听众问：这种扩张拓扑场论有多少非平凡、不等价的对象？讲者的回答是：Lurie 的配边假设给出一种分类定理，本质上是配边范畴的生成元—关系描述；但要把场论一直定义到能为 $n$ 维流形给出数，需要极大量的有限性条件。[t=00:19:04][t=00:19:30]
- 具体地，形式体系中 $(n-1)$ 维流形上的 Hilbert 空间必须是有限维的：它与圆相乘得到其维数。物理上有兴趣的例子几乎从不满足这一条件。[t=00:20:00]
- 如果只做到 $0,1,2,3$ 维的部分、不需要在最顶层取数，就容易得多：三维有很多完全扩张的场论；四维中感兴趣的例子基本到不了数；更高维几乎没有，这与物理相符。[t=00:20:30]
- 转向：Langlands 对应的世界里没有流形，所以必须先把“流形”这一概念扩展。讲者说“这里的流形”与 Langlands 对应“那里没有流形”是基本矛盾。[t=00:21:00]
- 解决办法是算术拓扑：一种字典、一种思考方式，而不是定义。[t=00:21:25]

**关键公式**

本节的约束可概括为

$$
\dim_{\mathbb{C}}\mathcal{Z}(N^{n-1})<\infty,\qquad
\mathcal{Z}(N^{n-1}\times S^1)=\dim_{\mathbb{C}}\mathcal{Z}(N^{n-1}).
$$

（第二条即“与圆相乘得到维数”；它是有限性要求的来源。）

**留下的东西**

配边假设是一个“有限对象”的分类，并非对所有物理上感兴趣的场论的分类。为了在数论世界中使用场论，下一节引入算术拓扑字典。

### 第 4 节 算术拓扑字典：数域、函数域与结—素数类比（00:21:29–00:36:51，第 43–72 段）

**本节要回答的问题**

数域如何类比三维流形？函数域、局部域、有限域分别落在什么维数？素数与结、环面与局部域的对应如何建立？

**板书与口述要点**

- 算术拓扑不是定义，而是字典；板书列出 Mazur、Mumford、Morishita、Kapranov 等名字（讲者口述提到“Mazur and Mumford in the 60s”）。[t=00:21:29][t=00:22:00]
- 数域 $F/\mathbb{Q}$ 的整环谱 $\operatorname{Spec}\mathcal{O}_F$ 类比三维流形。严格说这不是真的三维流形，而是一个在许多方面表现得像三维流形的对象。[t=00:22:30]
- 支持这一类比的是 Artin–Verdier 对偶：数环的 étale 上同调有一种对偶，看起来像三维流形的 Poincaré 对偶（$H^1$ 与 $H^2$、$H^0$ 与 $H^3$）。但得到的“三维流形”无定向（Poincaré 对偶要用定向层扭化，此处是分圆特征），而且非紧（$\operatorname{Spec}\mathcal{O}_F$ 漏掉无穷处的素点）。[t=00:23:30][t=00:25:00]
- 三维流形的世界有三类：真正的三维流形、数域、以及函数域（有限域上的光滑射影曲线 $C/\mathbb{F}_q$）。函数域情形要用 étale 上同调来理解：有限域不像一个点，$\operatorname{Spec}\mathbb{F}_q$ 像圆，其“基本群”是整数。[t=00:26:00][t=00:26:40]
- 因此 $C/\mathbb{F}_q$ 的正确图像是“在圆上纤维化的三维流形”，是某个微分同胚的映射柱；纤维是代数闭包上的曲线，而 $\operatorname{Spec}\mathbb{F}_q$ 是底部的圆。[t=00:27:30][t=00:28:30]
- 素数 $p$ 给出 $\mathbb{Z}\to\mathbb{Z}/p$，几何上是 $\operatorname{Spec}(\mathbb{Z}/p)\to\operatorname{Spec}\mathbb{Z}$。由于 $\operatorname{Spec}\mathbb{Z}$ 是三维流形、$\operatorname{Spec}(\mathbb{Z}/p)$ 是圆，所以素类比作 $\operatorname{Spec}\mathbb{Z}$ 中的结；这就是“结—素数”字典。[t=00:30:00]
- 取结的管状邻域并取边界：边界是二维环面，对应局部域 $\mathbb{Q}_p$；管状邻域本身对应完备局部环 $\mathbb{Z}_p$。局部域的 Galois 群的行为像二维流形的基本群，实际上像一个环面：经度对应 Frobenius，经线对应“$T$-单值性”的生成元，二者满足 $\sigma\tau\sigma^{-1}=\tau^q$（讲者口述为 “sigma U, sigma inverse is U to the q”；$T$-单值性一词按 ASR 原样保留，疑为 tame monodromy，未确认）。[t=00:31:00][t=00:31:30]
- 局部域在字典里是二维流形，可以有任意特征：特征零的 $\mathbb{Q}_p$、特征 $p$ 的 $\mathbb{F}_p((t))$；代数闭域上的曲线也应是二维流形。有限域和圆则是一维流形。[t=00:33:00]
- 答疑：$\mathbb{Q}_p$ 在什么意义上是 $\mathbb{Z}_p$ 的边界？讲者纠正：不是边界，$\operatorname{Spec}\mathbb{Q}_p$ 是“穿孔圆盘”的模拟，$\operatorname{Spec}\mathbb{Z}_p$ 是形式管状邻域，因为 $\operatorname{Spec}\mathbb{Q}_p$ 是 $\operatorname{Spec}\mathbb{Z}_p$ 中把 $p$ 可逆化所得。[t=00:35:30]
- 因此通常的 Langlands 纲领与几何 Langlands 相差一维：前者在三维流形世界（数域），后者在二维流形世界（黎曼曲面）；不要因为都用“Riemann 曲面”就把它认成同一层。几何 Langlands 的“范畴化”说法正是来自这个维数差。[t=00:34:00][t=00:34:40]
- 由表可读出：局部域在二维行，所以期待局部 Langlands 的范畴化版本；整体 Langlands 在三维行，因此讲者被问到“是否不该期待范畴化整体 Langlands”时回答“正是”。[t=00:36:00][t=00:36:20]

![图 2　[t=00:30:00] 黑板上写 $\operatorname{Spec}\mathbb{Z}/p\to\operatorname{Spec}\mathbb{Z}$，下方标“circle → 3-mfld”，左侧画着结与管状邻域。这里 $p$ 的谱（一个圆）在 $\operatorname{Spec}\mathbb{Z}$ 中代表一个结。](figures/p02_fig2.jpg)

**关键公式**

算术拓扑字典的核心条目（按讲者的口述整理）：

$$
\begin{aligned}
&\operatorname{Spec}\mathcal{O}_F \;\longleftrightarrow\; M^3,\\
&C/\mathbb{F}_q \;\longleftrightarrow\; \text{在 }S^1\text{ 上纤维化的三维流形},\\
&\operatorname{Spec}\mathbb{F}_q \;\longleftrightarrow\; S^1,\\
&p \;\longleftrightarrow\; \operatorname{Spec}\mathbb{Z}\text{ 中的结},\\
&\text{局部域} \;\longleftrightarrow\; 2\text{-环面},\\
&\mathbb{Z}_p \;\longleftrightarrow\; \text{管状邻域},\quad \mathbb{Q}_p \;\longleftrightarrow\; \text{穿孔圆盘}.
\end{aligned}
$$

局部域 Galois 群的生成元关系：

$$
\sigma\tau\sigma^{-1}=\tau^q.
$$

数环上的对偶类比：

$$
H^i(\operatorname{Spec}\mathcal{O}_F)\ \longleftrightarrow\ H^{3-i}(M^3).
$$

**留下的东西**

一套把数域、函数域、局部域、有限域、素数放进三维/二维/一维流形世界的字典。讲者强调要“跟踪自己处在哪个维数”，否则把几何 Langlands 和数论 Langlands 混为一谈。下一节把场论扩张到这些“三维流形”。

### 第 5 节 算术拓扑场论：A 侧与 B 侧、Kapustin–Witten 的算术推广（00:36:51–00:43:13，第 73–85 段）

**本节要回答的问题**

如何把 Langlands 对应写成两个算术场论的等价？为什么两侧叫 $A$ 与 $B$？两侧分别研究什么？超凯勒结构在故事里处于什么位置？

**板书与口述要点**

- 讲者把 Langlands 对应想成两个 $(3+1)$ 维“算术拓扑场论”的等价，而不是四维流形上的场论。原因是没有四维流形：时间方向仍然是 $\mathbb{R}$，把前面那些“三维流形”与时间相乘即可；这套字典不扩张到真正的四维流形。[t=00:36:51][t=00:37:40]
- 这个场论应在所有这些算术三维流形上有定义，并且限制到真正的三维流形时恢复 Kapustin–Witten 对几何 Langlands 的解释。[t=00:38:30]
- 两侧叫 $A$ 和 $B$：来自镜像对称的 $A$/$B$ 侧；同时 $A$ 又恰好代表 automorphic（自守），$B$ 侧是谱侧/Galois 侧。$B$ 侧研究 Langlands 参数空间（局部系统）的代数几何：$G^\vee$ 的局部系统是基本群到 $G^\vee$ 的表示模共轭；几何上是三维流形的特征簇、表示簇。[t=00:39:00]
- $A$ 侧研究与代数几何相对的拓扑：群 $G$ 的丛模空间（全纯/代数丛）的拓扑。Langlands 对应的“电磁对偶”就是这两种图像之间的等价。[t=00:40:00]
- 板书把整体 Langlands 写成 $A_G\leftrightarrow B_G$，并注明“限制到 honest mflds $\Rightarrow$ Kapustin–Witten”；其下一行写出“$\mathrm{Topology\ of\ Bun}_G \leftrightarrow A_G\ \mathrm{of}\ \mathrm{Loc}_{G^\vee}$”。[t=00:40:40]
- 答疑：Kapustin–Witten 故事中的超凯勒结构很重要，它在这里如何出现？讲者说：在物理图像中两侧比数论中对称得多；超凯勒结构以及旋转它的参数使陈述可以对称。特定的扭化只是理论族中的一个成员；一旦固定扭化，两侧就显出不同风味，这与经典镜像对称中 $A$ 扭化/B 扭化类似。[t=00:41:00][t=00:42:00]
- 讲者明确说：据他所知，没有这种超凯勒式的更对称的算术版本；这也正是需要寻找新模式的地方。[t=00:42:40]

![图 3　[t=00:41:00] 板书：Langlands 对应的 $A_G\leftrightarrow B_G$ 两侧——“$A_G$ automorphic”“$B_G$ spectral/Galois”——以及“restrict to honest mflds $\Rightarrow$ Kapustin–Witten”；下一行是“Topology of $\mathrm{Bun}_G$ $\leftrightarrow$ $A_G$ of $\mathrm{Loc}_{G^\vee}$”。上方还写有数域与三维流形、上同调对偶与 Poincaré 对偶的对应。](figures/p02_fig3.jpg)

**关键公式**

算术拓扑场论的核心表述：

$$
\mathrm{Langlands}:\qquad
\mathcal{A}_G(M)\ \longrightarrow\ \mathcal{B}_G(M),
$$

其中 $M$ 是“算术三维流形”。两侧的粗略定义：

$$
\mathcal{A}_G:\ \text{群 }G\text{ 的丛模空间（}\mathrm{Bun}_G\text{）的拓扑},
$$

$$
\mathcal{B}_G:\ \mathrm{LocSys}_{G^\vee}(M)=\{\rho:\pi_1(M)\to G^\vee\}/\text{共轭}
\quad\text{上的代数几何}.
$$

限制到真正的三维流形：

$$
\mathcal{A}_G,\mathcal{B}_G\big|_{\text{honest }M^3}
\ \Longrightarrow\ \text{Kapustin–Witten}.
$$

**留下的东西**

一个尚未完全定义的 $(3+1)$ 维算术场论；$A$ 侧、$B$ 侧的明确分工；以及“算术情形没有已知超凯勒对称版本”这一空白。下一节在整体算术情形中写出两侧的具体向量空间。

### 第 6 节 整体算术两侧：自守形式、Galois 表示与函数域情形（00:43:13–00:49:39，第 86–98 段）

**本节要回答的问题**

在数域或函数域这种整体设定下，$A$ 侧和 $B$ 侧分别是什么向量空间？为什么此时还没有“电”和“磁”？哪一侧已有精确表述？

**板书与口述要点**

- 算术情形没有现成的配边，所以讲者说要以缺陷结构为主，而非配边。到讲末为止，他只看了三维流形上附着的向量空间，还没有谈缺陷。[t=00:43:15]
- 整体算术情形：$F$ 取数域或有限域上的函数域。$A$ 侧应附着上同调自守形式；数域情形下是某个算术局部对称空间的上同调，也可以想成曲线上丛空间的上同调。讲者板书 $A_G(M_F)\simeq H^*([G]_F)$；括号内记号按黑板原样记录，讲者未在此展开其定义。[t=00:44:00][t=00:45:00]
- 这里只看到上同调（或代数）自守形式，而不是全部自守形式。[t=00:45:40]
- $B$ 侧应附着 Galois 表示的形变理论所构成的空间上的“代数分布”，也就是全纯/代数函数环的对偶，或对偶化丛的截面。[t=00:46:10]
- Langlands 对应当识别这两侧的向量空间。这样一个强的陈述在数域情形尚未精确表述；函数域情形则正是 Arinkin、Gaitsgory、Kazhdan、Raskin、Rozenblyum、Varshavsky 的工作把它精确表述为这些向量空间的同构。[t=00:47:00][t=00:47:30]
- 讲者自我提醒：报告题目是电磁对偶，但到目前为止“既没有电，也没有磁”。于是接下来取 $G=U(1)$ 的 Maxwell 理论作为显式例子。[t=00:48:30]
- 答疑：$A$ 侧还有 Hecke 模结构，它如何体现在另一侧？讲者说这幅图应该捕捉大部分显著结构；Hecke 算子将来自线缺陷的作用，但他今天讲不到。[t=00:49:00][t=00:49:20]

**关键公式**

整体算术两侧：

$$
A_G(M_F)\simeq H^*([G]_F)\quad(\text{板书原样；讲者未展开 }[G]_F),
$$

$$
B_G(M_F)\simeq \big(\text{Galois 表示形变空间上的全纯函数}\big)^{\vee}
\simeq \Gamma(\text{对偶化丛}).
$$

Langlands 对应：

$$
A_G(M_F)\ \overset{\sim}{\longrightarrow}\ B_G(M_F).
$$

函数域情形（Arinkin–Gaitsgory–Kazhdan–Raskin–Rozenblyum–Varshavsky）给出该同构的精确表述。

**留下的东西**

数域情形仍是猜想/尚未精确表述；函数域情形已有同构定理/猜想；Hecke 作用尚未解释。接下来取最简单的 $G=U(1)$，在真正的三维流形上把两侧算出来。

### 第 7 节 圆群与 Maxwell 理论：量子电磁对偶及 A/B 扭化（00:49:40–00:59:13，第 99–117 段）

**本节要回答的问题**

取 $G=U(1)$ 时这个场论是什么？量子 Maxwell 理论的电磁对偶如何实现？拓扑扭化后 $A$/$B$ 两侧各留下什么？

**板书与口述要点**

- 取 $G=U(1)$，但讲者用复群标记：$U(1)$ 的复化是 $C^\times$。这就是 Maxwell 理论。[t=00:49:40][t=00:50:10]
- 经典真空 Maxwell 方程：$dF=0=d*F$，有对称 $F\leftrightarrow *F$，对应 $E\leftrightarrow B$。离开真空（有源）或量子化时，若用势 $A$、$F=dA$ 来表述，该对称被破坏。[t=00:50:30][t=00:51:30]
- 量子 Maxwell 理论仍然有电磁对称，但实现方式不同。把它取值在三维流形 $M$ 上，固定空间切片，Hilbert 空间为连接空间上的 $L^2$：$\mathcal{H}\simeq L^2(\mathrm{Conn}_{U(1)}(M))$。[t=00:52:00][t=00:53:00]
- 连接空间的分解（讲者说有三部分，加上规范对称的额外因子）：$H^2(M;\mathbb{Z})$（丛的第一 Chern 类，物理上是磁通量，构成一个格）；无穷维微分形式部分（讲者基本忽略）；$H^1(M;U(1))$（平坦连接）。若追踪规范对称，还要加上分类空间 $BU(1)$ 的因子。[t=00:53:30][t=00:54:30]
- 该空间的对称性就是 Fourier 级数（Pontryagin 对偶）：格上的 $L^2$ 与对偶环面上的 $L^2$ 互相识别，正好交换磁通量与绕环面的绕行模式（电通量）。另有 Fourier 变换部分的自对称。[t=00:55:00][t=00:56:00]
- 拓扑 Maxwell 理论：换成 $N=4$ 超对称 Maxwell 理论，即把 $U(1)$ 连接换成 $C^\times$ 连接，并引入费米场；然后取超对称上同调，这一步会破坏电—磁对称，使两侧看起来完全不同。[t=00:56:30][t=00:57:00]
- $A$ 扭化：取连接空间的上同调。它杀掉无穷维向量部分，留下环面的上同调（外代数）与格上的函数（Fourier 级数）；这一侧看到的是磁通量。[t=00:57:30]
- $B$ 扭化：现在 $U(1)$ 已换成 $C^\times$，只看平坦 $C^\times$ 连接；不再取 $L^2$，而取全纯函数（Dolbeault 上同调）。$H^1(M;C^\times)$ 是一个复环面，其全纯函数是 Laurent 多项式，正好像格上的函数；这一侧看到的是电。[t=00:58:00][t=00:58:40]
- 于是两侧通过三维流形的 Poincaré 对偶 $b_2=b_1$ 对上：“连接空间的拓扑”匹配“平坦连接空间的代数几何”。这就是为什么这里叫电磁对偶；在 Abel 情形、普通流形上，它确实是 Maxwell 理论的对称，只是被扭化得不易辨认：一侧只见磁，一侧只见电，像是完整拼图的一半。[t=00:58:40][t=00:59:00]
- 非阿贝尔推广就是 Kapustin–Witten 的 $S$ 对偶；算术情形没有理由期待对称版本。[t=00:59:10]

![图 4　[t=00:57:00] 黑板上连接空间的两块：$H^1(M,\mathbb{R}/\mathbb{Z})$（flat U(1) conn，平坦 U(1) 连接）与 $H^2(M,\mathbb{Z})$（$c_1=$ magnetic flux，磁通量）；箭头标出 $A$-twist 指向 $H^*(\mathrm{Conn}(M))$、$B$-twist 指向另一侧。](figures/p02_fig4.jpg)

**关键公式**

Maxwell 方程与对称：

$$
dF=0=d*F,\qquad F\leftrightarrow *F,\qquad E\leftrightarrow B,\qquad F=dA.
$$

量子化：

$$
\mathcal{H}\simeq L^2\big(\mathrm{Conn}_{U(1)}(M)\big).
$$

连接空间的粗略分解：

$$
\mathrm{Conn}_{U(1)}(M)\ \sim\
\underbrace{H^2(M;\mathbb{Z})}_{\text{磁通量，格}}\times
\underbrace{\Omega^1(M)/d\Omega^0(M)}_{\text{无穷维，忽略}}\times
\underbrace{H^1(M;U(1))}_{\text{平坦连接}}.
$$

Fourier 对偶交换两侧：

$$
L^2\big(H^2(M;\mathbb{Z})\big)\ \simeq\ L^2\big(H^1(M;U(1))\big).
$$

扭化：

$$
A\text{-twist}:\quad H^*\big(\mathrm{Conn}_{U(1)}(M)\big),
$$

$$
B\text{-twist}:\quad
\Gamma_{\mathrm{hol}}\big(\mathrm{LocSys}_{C^\times}(M)\big)
\quad(\text{Dolbeault 上同调}),
$$

并用到 $b_2(M)=b_1(M)$。

**留下的东西**

$G=U(1)$ 的完整检查。非阿贝尔情形为 Kapustin–Witten $S$ 对偶；讲者说这仅在真正的流形上成立，算术情形未知。下一步：二维流形上的范畴（局部 Langlands）与各维缺陷。

### 第 8 节 收尾与提问：一般群、超凯勒对称性与后续课程（00:59:14–01:03:13，第 118–126 段）

**本节要回答的问题**

$U(1)$ 的图像如何与一般群 $G$ 衔接？Kapustin–Witten 理论中是否存在一个更对称的“顶层”对象？算术情形能否有对称版本？

**板书与口述要点**

- 讲者总结：本讲只聚焦三维流形上的向量空间；下一讲讲二维流形上的范畴，即局部 Langlands 对应，并会解释各维缺陷的结构如何与 Hecke 算子、分歧等对齐；周五最后一讲讲这个四维场论的边界条件，与相对 Langlands 纲领有关。[t=00:59:15]
- 答疑：一般 $G$ 情形下，是否预期在 $A$/$B$ 两侧之上有某种普遍对象，通过对称性破缺得到两侧？讲者说：在几何 Langlands（真正的流形）中，原本的表述是非对称的，但可加入额外参数得到一个完全对称的版本；两个版本可以说研究同一个超凯勒流形——$G$-丛空间的余切丛与 $G^\vee$-丛空间的余切丛——从而以对称方式联系同一类问题。[t=01:00:00][t=01:01:00]
- Kapustin–Witten 的伟大之处：在两侧完全对称，只是在一侧做一种测量、另一侧做另一种测量；可以翻转测量，或加入参数使两侧完全相同。[t=01:01:00]
- 在算术情形，讲者说没有任何理由认为存在对称版本。[t=01:01:30]
- 答疑：Kapustin–Witten 中是否也有“坐在上面”的对象？讲者说他们研究的是同一个四维 $N=4$ 超对称 Yang–Mills 场论；完整量子场论像研究所有 $L^2$ 一样，非阿贝尔的电磁 $S$ 对偶是物理中的著名猜想，在 Abel 情形可直接写出，非 Abel 情形可从 M 理论等推导但不能真正直接验证。[t=01:01:40][t=01:02:10]
- 超对称代数的奇元素平方为零；打开其中一个、取它的上同调，在另一侧对应打开另一个。$A$/$B$ 拓扑扭化对应 de Rham 型与 Dolbeault 型微分交换；因此拓扑扭化破坏了对称，但在完整物理理论层面一切都是完全对称的。[t=01:02:20][t=01:02:50]
- 末尾：Zoom 听众没有问题，主持人再次感谢 David。[t=01:03:10]

**关键公式**

四维 $N=4$ 超对称 Yang–Mills 中的超荷（奇元素）满足 $Q^2=0$；取 $Q$-上同调即拓扑扭化。Kapustin–Witten 的模空间两边为

$$
T^*\mathrm{Bun}_G \qquad\text{与}\qquad T^*\mathrm{Bun}_{G^\vee},
$$

$S$ 对偶猜想把二者联系起来；$A$/$B$ 扭化交换 de Rham 型与 Dolbeault 型微分（按讲者口述）。

**留下的东西**

下一讲：二维流形上的范畴（局部 Langlands）与各维缺陷（Hecke 算子、分歧）；再下一讲：四维场论的边界条件与相对 Langlands 纲领。算术情形是否存在对称版本，讲者明确留作未知。

## 讲者留下的问题

1. 算术情形是否存在某种对称（超凯勒式）版本？讲者的回答是“没有任何理由认为存在”，但这也正是后续工作要寻找的东西。[t=00:41:00][t=01:01:30]
2. 数域情形能否把 Langlands 对应精确表述为两侧向量空间的同构？目前只有函数域情形的精确表述。[t=00:47:00]
3. 算术三维流形之间有哪些配边？讲者说“我不知道”，这是改用缺陷视角的原因之一。[t=00:43:15]
4. $A$ 侧的 Hecke 模结构如何由缺陷作用实现？讲者指出这要靠线缺陷的作用，但本讲未讲。[t=00:49:00]
5. 非阿贝尔电磁 $S$ 对偶仍是物理猜想，不能在这些框架内直接验证；算术情形的对称版本更远。[t=01:02:00]
6. 局部域的“$T$-单值性”生成元与 Frobenius 的关系，讲者当场以 $\sigma\tau\sigma^{-1}=\tau^q$ 给出；其精确命名与润色留待核对（ASR 记为 “T-monodromy”）。[t=00:31:00]

## 术语与记号表

| 记号 / 术语 | 含义（本讲用法） |
| --- | --- |
| TQFT | 拓扑场论：不依赖度规、赋值局部常值的场论 |
| $\mathcal{Z}$ | 场论的赋值函子；$\mathcal{Z}(M^n)\in\mathbb{C}$ 等 |
| bordism（配边） | 连接两个 $(n-1)$ 维流形的 $n$ 维流形；场论中的“时间演化” |
| defect（缺陷） | 场论到带嵌入子流形的流形的扩张；按余维编号 |
| local operator | 零维缺陷；由小球面上的态标记 |
| state-operator correspondence | 态—算子对应；局部算子是球面上的态 |
| cobordism hypothesis | 配边假设；Lurie 的分类框架，需要有限性 |
| arithmetic topology | 算术拓扑：数域/函数域与三维流形之间的类比字典 |
| $\operatorname{Spec}\mathcal{O}_F$ | 数域整环的谱，类比三维流形（非真流形） |
| $\operatorname{Spec}\mathbb{F}_q$ | 有限域的谱，类比圆 |
| $\operatorname{Spec}\mathbb{Z}_p$ | 完备局部环，类比管状邻域 |
| $\operatorname{Spec}\mathbb{Q}_p$ | 局部域，类比穿孔圆盘 |
| $\mathrm{Bun}_G$ | 群 $G$ 的丛模空间；$A$ 侧研究其拓扑 |
| $\mathrm{LocSys}_{G^\vee}$、$\mathrm{Loc}_{G^\vee}$ | 局部系统/特征簇；$B$ 侧的 Langlands 参数空间 |
| $G^\vee$ | Langlands 对偶群 |
| $A$ 侧 | 自守（automorphic）侧；丛模空间的拓扑、上同调自守形式 |
| $B$ 侧 | 谱（spectral）/Galois 侧；参数空间的代数几何 |
| $A$ 扭化 / $B$ 扭化 | $N=4$ 超对称理论中的两种拓扑扭化；对应 de Rham/Dolbeault 型 |
| $U(1)$、$C^\times$ | Maxwell 理论的圆群及其复化，用于标记 $G$ |
| $\mathrm{Conn}_{U(1)}(M)$ | $M$ 上的 $U(1)$ 连接空间 |
| Maxwell 理论 | $G=U(1)$ 的规范理论；本讲的显式例子 |
| $N=4$ SYM | 四维 $N=4$ 超对称 Yang–Mills 理论 |
| Kapustin–Witten | 把几何 Langlands 解释为四维 $N=4$ SYM 的电磁对偶 |
| $S$ 对偶 | 电磁对偶在完整物理理论层面的猜想 |
| hyper-Kähler | 超凯勒结构；Kapustin–Witten 中的额外对称参数 |
| Hecke operators | Hecke 算子；本讲只指出其来自线缺陷作用 |
| $A_G(M_F)$、$B_G(M_F)$ | 整体算术情形两侧的向量空间 |
| $H^i(M)$ | 上同调；三维流形上 $H^1$ 与 $H^2$ 给出磁/电两侧 |

## 时间轴

| 时间 | 主题 | ASR 段 | 对应块 |
| --- | --- | --- | --- |
| 00:00:01–00:05:31 | 拓扑场论回顾：Atiyah–Segal、局部常值、配边 | 0–10 | 0–10 |
| 00:05:31–00:19:01 | 缺陷、局部算子对易、态—算子对应、高阶范畴 | 11–37 | 11–36 |
| 00:19:04–00:21:29 | 分类与有限性；转向 Langlands | 38–42 | 37–41 |
| 00:21:29–00:36:51 | 算术拓扑字典：数域、函数域、素数、局部域 | 43–72 | 42–67 |
| 00:36:51–00:43:13 | $(3+1)$ 维算术场论；$A$/$B$ 两侧；超凯勒答疑 | 73–85 | 68–80 |
| 00:43:13–00:49:39 | 整体算术两侧：自守形式与 Galois 表示 | 86–98 | 81–93 |
| 00:49:40–00:59:13 | $G=U(1)$ Maxwell、量子电磁对偶、$A$/$B$ 扭化 | 99–117 | 94–112 |
| 00:59:14–01:03:13 | 收尾、一般群、Kapustin–Witten、致谢 | 118–126 | 113–121 |

## 方法与可信度

**级别与依据。** 本条目按 B 级整理：讲者是领域专家，黑板讲座无官方讲义页，也没有逐字稿；英文转写由 faster-whisper large-v3 得到，127 段，最后一段结束于 3792.56 s。讲座日期、时间、时长与录像编号取自 INI 官方日程与 B 站/YouTube 元数据。讲者提到的伴行笔记 Ben-Zvi–Van Dyke, *Between electric-magnetic duality and the Langlands program* 是更长的一学期笔记，不是 2022 年四讲的逐字稿；本条目只用它核对术语与公式，不把它的章节号当作录像页面锚点。

**ASR 纠错。** 原始 ASR 不改，另存为 `source/p02/BLK-007_p02_asr.jsonl`；纠错表 `BLK-007_p02_fixes.tsv` 共 45 条（真实 TAB 分隔），经 `fix_asr.py` 实际替换 119 处。主要纠正了人名与术语：Kudla、Segal、Freed、Gaitsgory、Kazhdan、Rozenblyum、Atiyah–Segal、Artin–Verdier、étale、cyclotomic、orientation sheaf、bordism、co-dimension、Hom、$G^\vee$、$\mathrm{Bun}_G$、hyper-Kähler、Dolbeault、de Rham、Laurent、$U(1)$、$C^\times$、$H^1/H^2$、$Q_p$、$F_p$、$Z_p$、$F_q$、$\operatorname{Spec}$ 等。修正只在人名、术语、数学写法层面，普通英语与口语未改写；`T-monodromy` 等仍不确定的词按 ASR 原样保留。

**未回放与未确认。** 整理者没有逐句回放音轨核对（条件所限），英文与中文都以 ASR 纠错稿为工作底本；数学公式以每 60 秒抽帧与定点板书帧为准逐条比对（如 [t=00:02:00]、[t=00:11:00]、[t=00:30:00]、[t=00:41:00]、[t=00:55:00]、[t=00:57:00]）。以下位置保留不确定标记或需读者注意：

- `〔?〕` 共 4 处，均在中文译文中：块 33 的 ASR “quarter-dimensional”、块 39 的 “Lucid”、块 54 的 “stack of a, for a number of ring”、块 61 的 “vase Rosetta stone”。原词保留在英文对照中，中文以 `〔?〕` 标出。
- 讲者口述的 “$T$-monodromy” 疑为 tame monodromy，未确认；正文按原样保留该词。
- 局部域 Galois 群关系在 ASR 中为 “sigma U, sigma inverse is U to the q”，整理为 $\sigma\tau\sigma^{-1}=\tau^q$；下标 $q$ 对应局部域剩余域的大小，讲者口述为 “q”。
- 第 6 节板书 $A_G(M_F)\simeq H^*([G]_F)$ 的括号内记号讲者未展开，整理者按黑板原样记录。
- 讲者把 $A$ 扭化与 $B$ 扭化的微分分别称作 “de Rham-type” 与 “Dolbeault-type”；这是讲者口述，正文照录，未额外断言更精细的对应。

**图片说明。** 本笔记含 4 张板书截图，均由 `tools/notes_fig.py` 从同一录像抽取，保存在 `notes/figures/`：图 1 为 [t=00:05:00] 的 $n$ 维 TQFT 表；图 2 为 [t=00:30:00] 的 $\operatorname{Spec}\mathbb{Z}/p\to\operatorname{Spec}\mathbb{Z}$ 与结的示意；图 3 为 [t=00:41:00] 的 $A_G\leftrightarrow B_G$ 与 Kapustin–Witten 对应；图 4 为 [t=00:57:00] 的连接空间分解与 $A$/$B$ 扭化。其余抽帧只留 `_local/`，不入仓。图注中的时间由 ASR 段边界与抽帧时刻共同确定。
