# 第 3 讲：Langlands 纲领作为电磁对偶——从四维拓扑场论到 Hecke 算子与缺陷

| 项目 | 内容 |
| --- | --- |
| 讲者 | David Ben-Zvi |
| 课程 | *The Langlands Program as Electric-Magnetic Duality*（4 讲） |
| 讲次 | 3/4 |
| 日期 | 2022-08-04 11:15–12:15（英国时间） |
| 时长 | 01:10:08 / 4208 s |
| 录像 | Bilibili BV1DY4y1F7Zu（cid 798820950）；YouTube e1tOtjtcPZM |
| 活动 | Isaac Newton Institute（Cambridge）工作坊 NC2W01 *Making the bridge: Exploring new connections between number theory and physics*（2022-08-01 至 08-05） |
| 地点 | Isaac Newton Institute，Cambridge |
| 整理依据 | faster-whisper large-v3 原始 ASR 140 段（末段止于 4206.97 s；开头 0–8 s 仅有室内声音）；每 60 秒一帧的联络表与定点抽帧；`source/BLK-007_p03_fixes.tsv`（63 条）；讲者提到的 Ben-Zvi–Van Dyke 课程笔记（仅作术语核对） |

## 导读

本讲要回答的问题是：Langlands 纲领的各个“主打部件”——类域论、几何 Langlands、局部 Langlands、迹公式、Hecke 算子、水平结构——能否被放进**同一个**四维拓扑场论的两侧，并由一个统一的对偶读出？在前两讲给出 $A_G$ 与 $B_{G^\vee}$ 这对“算术 $3+1$ 维拓扑量子场论”之后，Ben-Zvi 这一讲不再引入新的总体框架，而是把 Langlands 纲领的常用结构逐一登记到这张表中：四维流形给出数（迹公式、配分函数），三维流形给出向量空间（自守形式与 Galois 表示侧的函数），二维流形给出范畴（边界条件）；随后他退到向量空间的层次，用不同维数的**缺陷**（局部算子、线算子、曲面算子）来读同一张表。

**核心结论（整理者概括）：** 讲者主张，Kapustin–Witten 的电磁对偶不只是物理与数论“出现同一份群清单”，而是同一个结构在不同维度的实现；在算术情形里，$A_G$ 与 $B_{G^\vee}$ 分别对应拓扑与代数几何的两类对象，$A_G$ 的二维输出是二维拓扑场论，三维输出是自守形式或其线性化版本，四维输出由 Arthur 迹公式与正则化承接。缺陷给出更细的字典：零维缺陷与局部算子环、Coulomb 分支、Arthur $\mathrm{SL}_2$ 及 Venkatesh 外代数相连；一维缺陷把非分歧 Hecke 算子与 't Hooft 圈、Wilson 圈及 Galois 侧迹函数对应；二维缺陷对应水平结构、素数乘积与局部–整体相容性。整个图景仍是启发性的：完整量子场论在算术侧没有已知对应。

**一句话概括：** 用四维 theory 的“维数—输出”阶梯和缺陷谱，把 Langlands 纲领的部件排进 $\mathrm{Hecke}\leftrightarrow\text{'t Hooft/Wilson}$、水平结构$\leftrightarrow$链接、局部 Langlands$\leftrightarrow$局部域这些格子，并交代哪些格子只是猜想的漫画。

## 论证线

1. 历史动机：Maxwell 方程的电/磁对称、类域论作为 Fourier 理论的宏大版本、Montonen–Olive 的非阿贝尔 $S$ 对偶，以及同一张对偶群表先后出现在物理与数论中；Atiyah 与 Witten 注意到这一点，直到 Kapustin–Witten 才给出几何 Langlands 与 $S$ 对偶属同一故事的开端。[t=00:00:32]
2. 总纲回顾：$A_G\leftrightarrow B_{G^\vee}$ 的算术 $3+1$ 维拓扑场论。四维流形给数、三维流形给向量空间、二维流形给范畴；$A$ 侧是拓扑（$Bun_G$、算术局部对称空间），$B$ 侧是代数几何（$LocSys_{G^\vee}$、Galois 表示、平坦联络、局部系统）。[t=00:07:11]
3. 四维输出与迹公式：把三维流形乘以 $S^1$，四维配分函数应给向量空间的维数；自守形式空间无限维，必须正则化，其在 Langlands 侧的对应物是 Arthur 迹公式。把“维数”换成自然算子的迹，就为下一讲的缺陷语言留出接口。[t=00:14:52]
4. 二维输出是范畴：四维拓扑场论在二维流形上紧化得到二维拓扑场论，而二维 TFT 的对象是其边界条件（物理上的 D 膜），边界条件之间的弦量子化给 Hom 空间；因此“范畴”可读作“二维 TFT”。几何 Langlands 就是这套话在二维流形情形下的 $A$ 模型/ $B$ 模型镜像对称。[t=00:18:22]
5. 局部 Langlands 的范畴化：对局部域 $F$（如 $F/\mathbb{Q}_p$），$A_G(F)\simeq Shv(Bun_G)$ 包含光滑表示范畴 $Rep^{smooth}G(F)$，$B_{G^\vee}(F)\simeq Coh(LocSys_{G^\vee}(F))$；Fargues–Scholze 把局部 Langlands 猜想按这种方式表述为范畴的等价（或全嵌入）。[t=00:27:51]
6. 零维缺陷：拓扑 Maxwell 理论的局部算子环是 $H^*(BU(1))\simeq\mathbb{C}[\varphi]$（$\varphi$ 二次），一般群给 $H^*(BG)\simeq\mathbb{C}[\mathfrak{g}]^G$；Arinkin–Gaitsgory 观察到该环以零作用于几何 Langlands 的空间，讲者把它解释为幂零元与 Arthur $\mathrm{SL}_2$ 的出现，并联系 Venkatesh 的外代数结构。[t=00:31:11]
7. 一维缺陷：$A$ 侧的非分歧 Hecke 算子对应物理的 't Hooft 圈，$B$ 侧的 Wilson 圈对应 Galois 侧的迹函数；'t Hooft 圈是磁单极子的世界线，其非阿贝尔标签是 $G^\vee$ 的表示。把时间塌缩，线算子变成 $M^3$ 在一点自粘合，得到“在一之外相同”的两份丛，这正是 Hecke 对应的几何；Maxwell 例子则把磁通量格上的平移与平坦 $\mathbb{C}^\times$ 联络环面上的乘法实现为 Fourier 对偶。[t=00:38:02]
8. 二维缺陷：余维二的曲面算子可由纽结 $\times$ 时间/链接 $\times$ 时间来想；数论侧纽结是素数、链接是素数乘积 $N$，于是曲面缺陷对应水平结构与 $\Gamma_0(N)$。标签由“链接”上的局部数据给出：挖去小圆盘后，奇点定义边界圆上的态；带穿孔曲面的场论给 $\bigotimes Z(S^1)$ 中的元素；与整体数据的配对就是局部–整体相容性，局部标签来自局部 Langlands。[t=00:52:20]

## 主题小节

### 第 1 节 从 Maxwell 方程到 Langlands 纲领：电磁对偶与算术拓扑的开场（00:00:08–00:07:10，第 0–15 段）

**本节要回答的问题**

为什么把 Langlands 纲领与电磁对偶放在同一个框架里讲？历史上这两条线分别从哪里来，哪里开始合流？本讲要搭的“表”有哪些格子？

**板书与口述要点**

- 主持人介绍：这是上午场的最后一场，也是 David 的第三讲，还有第四讲。[t=00:00:08]
- 讲者从在剑桥走了一圈说起：Newton 与 Maxwell 都曾在这里；Maxwell 方程在电与磁之间具有美妙的对称性。[t=00:00:32]
- 数论侧的类域论是 Fourier 理论的“宏大版本”，描述 Galois 群的阿贝尔商；讲者想把类域论与 Maxwell 理论类比为同一角色的两个面向，二者都来自 Fourier 变换。[t=00:01:00]
- 1970 年代，Montonen、Olive 与 Goddard 发展了 Maxwell 方程对偶的非阿贝尔版本（$S$ 对偶）；他们证明在某种超对称设定中，电/磁对称延续到非阿贝尔规范理论。[t=00:02:00]
- 对偶群表：$GL_n\leftrightarrow GL_n$、$SL_n\leftrightarrow PGL_n$、$SO_{2n+1}\leftrightarrow Sp_{2n}$。讲者回忆 Atiyah 听过 Montonen–Olive $S$ 对偶报告后看到同一张表，建议他们去和 Langlands 谈；Witten 从 1970 年代末起一直关心这个表的含义。[t=00:04:00]（见下图）
- 讲者的主题：不只是同一组群，而是**同一结构**，甚至同一理论在不同领域中被求值。他把上次的“维数表”搬到这里：三维一侧是 honest 三维流形；数域、有限域上的曲线是“拟三维流形”；二维一侧是 Riemann 曲面（以及代数闭包上的曲线）；局部域 $F/\mathbb{Q}_p$ 与正特征局部域 $\mathbb{F}_q((t))$ 是“拟二维流形”。[t=00:04:34]
- 目标：一边用 Kapustin–Witten 的物理对应，一边在“拟”情形中直接对上 Langlands 纲领，并放进同一个包里。[t=00:06:40]

![双群表：黑板中央两列分别是 GL_n 与 GL_n、SL_n 与 PGL_n、SO_{2n+1} 与 Sp_{2n}，左侧上方有“3”，下方另有维数表的“3/2”标记。[t=00:04:00]](figures/p03_fig1.jpg)

**关键公式**

Langlands 对偶群的基本对子：
$$
GL_n\leftrightarrow GL_n,\qquad
SL_n\leftrightarrow PGL_n,\qquad
SO_{2n+1}\leftrightarrow Sp_{2n}.
$$
维数/“拟流形”表（讲者以 honest 与 mock 区分）：
$$
\begin{array}{c|ccc}
3 & F/\mathbb{Q} & C/\mathbb{F}_q & \text{honest 3-manifolds}\\
2 & F/\mathbb{Q}_p & \mathbb{F}_q((t)) & \text{Riemann surfaces}
\end{array}
$$

**留下的东西**

表还只是“地图”：$A_G$ 与 $B_{G^\vee}$ 的定义、四维/三维/二维输出的内容都要在后面补；术语“拟三维流形”“拟二维流形”也不是标准叫法，而是讲者为类比临时起的名字。

### 第 2 节 算术 3+1 维拓扑场论的两侧：四维、迹公式与范畴（00:07:11–00:18:21，第 16–37 段）

**本节要回答的问题**

$A_G$ 与 $B_{G^\vee}$ 到底是什么？为什么四维场论在三个维度给出不同层次的输出？为什么要把理论拓扑化，又为什么会出现“范畴”？

**板书与口述要点**

- 回顾：群 $G$ 与它的 Langlands 对偶群 $G^\vee$；拟议的电磁对偶是两头怪兽 $A_G$ 与 $B_{G^\vee}$ 的等价，它们是算术 $3+1$ 维拓扑量子场论。[t=00:07:11]
- $A_G$ 与拓扑有关：算术局部对称空间或丛的模空间 $Bun_G$ 的拓扑；$B_{G^\vee}$ 与代数几何有关：$LocSys_{G^\vee}$，即 Galois 表示的空间、Galois 群的特征簇、平坦联络或局部系统。[t=00:07:41]
- 四维场论的输出：四维流形给数，三维流形给向量空间，二维流形给范畴。$A_G$ 侧的三维输出应是某种上同调自守形式；$B_{G^\vee}$ 侧是 Galois 表示空间上的代数函数，或更确切地是分布；一个 delta 函数在字典下应送到相应的自守形式。[t=00:09:17]
- 四维输出：取 $M^3\times S^1$，得到向量空间的维数；自守形式空间无限维，必须正则化，物理上类似配分函数的困难。[t=00:14:28]
- 其对应物是 Arthur 迹公式：在 Langlands 侧把“维数”改成某些自然算子的迹；这些算子将通过缺陷来理解。[t=00:15:54]
- 为什么拓扑化？只取 $N=4$ 超对称 Yang–Mills 电磁对偶的极小拓扑扇区；数学家对拓扑场论更有把握；这与镜像对称提取 A/B 拓扑场论的历史类似。[t=00:11:45]
- 讲者承认：在算术设定中对完整（非拓扑）量子场论毫无头绪；自守形式的 $L^2$ 理论是否与物理有关，没有证据。[t=00:13:49]
- 范畴为什么出现：四维拓扑场论在二维流形上紧化得到二维拓扑场论；二维 TFT 附着一个范畴——边界条件（物理上 D 膜）的范畴；两个 D 膜之间的弦的量子化给范畴的 Hom 空间。因此“范畴”和“二维 TFT”基本同义。[t=00:16:28]
- 在这个意义上，几何 Langlands 对应就是同一个故事在二维流形情形中的版本；Kapustin–Witten 解释了它如何从这项研究中出来，本质上是 Hitchin 模空间上的镜像对称。[t=00:18:22]

**关键公式**

两侧的基本对应：
$$
A_G\ \simeq\ B_{G^\vee},\qquad
A_G \sim \text{topology of } Bun_G \text{ / arithmetic locally symmetric spaces},
$$
$$
B_{G^\vee}\ \sim\ \text{algebraic geometry of } LocSys_{G^\vee}
=\{\text{Galois reps}\}=\{\text{flat connections}\}.
$$
四维—三维—二维输出与 $M^3\times S^1$：
$$
4d \mapsto \mathbb{C},\qquad
3d \mapsto \text{vector space},\qquad
2d \mapsto \text{category},
$$
$$
A_G(M^3\times S^1)\ \leadsto\ \dim A_G(M^3)
\quad\text{（需正则化，对应 Arthur 迹公式）}.
$$

**留下的东西**

“维数”如何严格定义？正则由迹公式承担，但讲者只把它作为接口。二维侧的范畴仍待具体化：下一节把 $A_G$ 写成 $Bun_G$ 上的层，把 $B_{G^\vee}$ 写成 $LocSys_{G^\vee}$ 上的凝聚层，才真正把几何 Langlands 说出来。完整的非拓扑理论在算术侧也仍无定义。

### 第 3 节 几何 Langlands 即镜像对称：Hitchin 模空间上的 A 模型与 B 模型（00:18:22–00:21:50，第 38–44 段）

**本节要回答的问题**

在二维流形（Riemann 曲面）上，几何 Langlands 对应的 $A$ 侧与 $B$ 侧分别是什么？为什么它是镜像对称？

**板书与口述要点**

- 取 Riemann 曲面 $C$。几何 Langlands 对应的 $A$ 侧由全纯 $G$-丛的模空间 $Bun_G(C)$ 的余切丛上的 $A$ 模型给出；对数学家而言，这对应某种层的范畴。[t=00:19:17]
- 层的三种实现：de Rham 版本、Betti 版本，以及讲者称作 restricted 的版本。$A$ 模型应当被理解为某个层范畴。[t=00:20:20]
- $B$ 侧更具体：$LocSys_{G^\vee}(C)$ 是平坦联络/局部系统的空间，至少在一种模型里就是 $\pi_1(C)\to G^\vee$ 的表示模共轭；然后取该空间上的凝聚层（全纯变化的向量空间族）。[t=00:20:42]
- 于是几何 Langlands 猜想就是：$A$ 侧的层范畴与 $B$ 侧的凝聚层范畴互为镜像对称。这在 Hitchin 模空间上由 Kapustin–Witten 实现。[t=00:21:10]（见下图）

![几何 Langlands 板面：上方写“Geometric Langlands (Kapustin–Witten)”，中央是 $A_G(C)=Shv(Bun_G C)$，箭头分出 de Rham、Betti 与 restricted 三个版本；右边写着局部常值向量丛族。[t=00:21:20]](figures/p03_fig2.jpg)

**关键公式**

$$
A\text{-模型 side}:\quad \text{sheaves on } T^*Bun_G(C),
\qquad
B\text{-模型 side}:\quad Coh\bigl(LocSys_{G^\vee}(C)\bigr),
$$
$$
LocSys_{G^\vee}(C)
\simeq \{\rho:\pi_1(C)\to G^\vee\}/G^\vee
=\{\text{flat }G^\vee\text{-connections}\}.
$$
镜像对称陈述的粗略形式：
$$
Shv_{dR/Betti/restricted}\bigl(Bun_G(C)\bigr)
\ \longleftrightarrow\
Coh\bigl(LocSys_{G^\vee}(C)\bigr).
$$

**留下的东西**

为什么把曲线换成数论关心的二维流形（局部域）时也是同一个故事？这正是下一节的题目。$A$ 模型的三个版本（de Rham、Betti、restricted）讲者只报名字，没有展开定义；Hitchin 空间上的具体镜像对称也只是概述。

### 第 4 节 局部 Langlands 的范畴形式与阿代尔语言（00:21:50–00:31:11，第 45–62 段）

**本节要回答的问题**

局部域 $F/\mathbb{Q}_p$ 的 Langlands 对应为什么会以范畴等价的形式出现？表示范畴中的“层”从哪里来？阿代尔（adeles）在这个图景中处于什么位置？

**板书与口述要点**

- 几何 Langlands 与数论的关系长期晦涩；最近五年，范畴与等价进入数论。局部算术设定中，$F/\mathbb{Q}_p$，考虑群 $G$ 的表示。[t=00:22:54]
- 解一个早已存在的范畴：群 $G(F)$ 的光滑表示；光滑性本质上是一种连续性概念；表示范畴中有扩张、族，可以作调和分析，不只是不可约表示。[t=00:23:49]
- $A_G$ 应包含 $Rep^{smooth}G(F)$ 作为全子范畴；更精确地说还需要（Levi 子群的）纯内形式，因此比单一表示范畴更大。[t=00:24:50]
- 用谱定理作类比：不可约表示对应某空间的点；大表示分解为以不可约为标签的向量空间族（广义特征空间）；“由空间参数化的一族向量空间”就是层。$B$ 侧的 $LocSys_{G^\vee}(F)$ 是局部 Galois 群的表示空间；不可约表示对应点，大对象对应重数空间/该空间上的向量空间族，因此在代数几何侧就是凝聚层。[t=00:26:18]
- Fargues–Scholze 把局部 Langlands 猜想表述为范畴等价；现在 p-进、$\ell$-进、几何三种局部 Langlands 基本都采用这种形式。[t=00:27:51]（板书写到 $A_G(F)=Shv(Bun_G)$、$B_{G^\vee}(F)=Coh(LocSys_{G^\vee}(F))$、$LocSys_{G^\vee}(F)$ 是 Galois 表示空间。）[t=00:29:00]
- 听众问阿代尔在哪里。讲者说阿代尔不是表的另一部分：它意味着“挑有限多个素数在那里做有趣的事，但允许该有限集合变化”，也即把各种有限插入放在一起；这将在缺陷出现后自然出现。[t=00:28:56]
- Witten 1988 年的文章《Quantum field theory, Grassmannians, and algebraic curves》指出共形场论的结构是阿代尔的：关联函数只在有限多个点插入算子，其余点放真空。[t=00:29:33]
- 讲者总结：目前局部与整体 Langlands 对应都可以用这张表的“两侧”来表述；局部 Langlands 是范畴等价，整体部分有待后面。

**关键公式**

$$
A_G(F)\simeq Shv(Bun_G),\qquad
A_G(F)\supset Rep^{smooth}G(F),
$$
$$
B_{G^\vee}(F)\simeq Coh\bigl(LocSys_{G^\vee}(F)\bigr),
\qquad
LocSys_{G^\vee}(F)
=\{\rho:Gal(\bar F/F)\to G^\vee\}/G^\vee.
$$
范畴化陈述：
$$
Rep^{smooth}G(F)\ \simeq\ \text{“bounded” objects of } Coh\bigl(LocSys_{G^\vee}(F)\bigr)
\quad\text{（Fargues–Scholze 的表述形式）}.
$$

**留下的东西**

“阿代尔”要等缺陷语言才讲清（第 7 节）；纯内形式/Levi 子群的修正只被提及；$A_G(F)$ 与 $Rep^{smooth}G(F)$ 的包含关系是“全子范畴”还是更大多重结构，讲者只说后者更大。

### 第 5 节 零维缺陷：局部算子、Coulomb 分支与 Arthur–Venkatesh 结构（00:31:11–00:38:02，第 63–76 段）

**本节要回答的问题**

四维拓扑场论的“点缺陷”（局部算子）是什么？它在 Langlands 侧对应什么？为什么讲者说这个对应需要导出结构？

**板书与口述要点**

- 缺陷按维数分：0 维为局部算子/点缺陷，1 维为线算子，2 维为曲面算子，3 维为边界条件/畴壁（留到明天）。[t=00:31:40]
- 局部算子在物理上首先与 Coulomb 分支算子有关。[t=00:32:48]
- 以三维流形上的量子 Maxwell 理论为例：U(1) 联络空间，模掉规范自同构，等价于与 $BU(1)$ 有关；$U(1)$ 是阿贝尔群，每个联络都有 $U(1)$ 自同构。取该空间的上同调，除几何部分外还有 $H^*(BU(1))=H^*(\mathbb{C}P^\infty)$。[t=00:33:21]
- $H^*(BU(1))$ 是一元、生成元为二次的多项式环；这就是该拓扑 Maxwell 理论中局部算子的环。[t=00:34:21]
- 一般非阿贝尔 $G$：局部算子环是 $H^*(BG)$，即 Cartan 上 Weyl 群不变的多项式函数（秩那么多个变量）；物理学家称这些为 Coulomb 分支算子，这个空间是四维理论的 Coulomb 分支。[t=00:34:50]
- 谱侧（$B$ 侧）要看到这些算子更微妙，需要导出性的思考；讲者迅速带过。[t=00:35:17]
- 文献中的角色：Arinkin–Gaitsgory 研究这些多项式环，主要观察是该环以零作用于 Riemann 曲面几何 Langlands 的空间；讲者强调这其实深刻，因为 $H/W$ 处是元素特征多项式所在，环以零作用意味着存在幂零自同态/幂零算子。[t=00:35:44]
- 这个幂零元正是 Arthur 幂零元，属于 Arthur $\mathrm{SL}_2$ 的一部分；后者是 Langlands 纲领中较深的结构，用来探测对应中更精细的结构。[t=00:36:38]
- 算术 Langlands 中，Venkatesh 猜想涉及导出结构；Venkatesh 找到作用在局部对称空间上同调上的某个外代数，它是局部算子环/装置的一部分。[t=00:37:10]
- 讲者明说这里只是路线图，没有时间解释这些对象；重点是在零维缺陷已出现 Arthur $\mathrm{SL}_2$ 与 Venkatesh 外代数这些已知算术现象。[t=00:37:40]

**关键公式**

$$
H^*(BU(1))\simeq \mathbb{C}[\varphi],\quad |\varphi|=2;
\qquad
H^*(BG)\simeq \mathbb{C}[\mathfrak{g}]^G
\simeq \mathbb{C}[\mathfrak{t}]^W,
$$
$$
\text{Arinkin–Gaitsgory：}\quad
\mathcal{O}_{\text{loc}}\ \text{acts by }0
\ \Longrightarrow\ \exists\ \text{nilpotent endomorphism}
\ \leftrightarrow\ \text{Arthur nilpotent / } \mathrm{SL}_2.
$$
可能的算术对应物（讲者只报名字）：
$$
\text{Venkatesh：外代数}\ \Lambda^\bullet(\cdots)
\ \text{作用在 } H^*_{\text{loc sym}}(\cdots)\ \text{上}.
$$

**留下的东西**

谱侧局部算子为什么需要导出结构、如何显式写出，讲者没有解释；Venkatesh 外代数的具体对象与“局部算子环”的精确对应也只是路线图；零维缺陷与迹公式中“自然算子的迹”如何接上也未展开。

### 第 6 节 一维缺陷：Hecke 算子、't Hooft 圈与 Wilson 圈（00:38:02–00:52:18，第 77–104 段）

**本节要回答的问题**

线缺陷在 $A$ 侧与 $B$ 侧分别是什么？物理的磁单极子世界线（'t Hooft 圈）为什么对应数论的 Hecke 算子？最具体的 Maxwell 例子怎样体现 Fourier 对偶？

**板书与口述要点**

- $A$ 理论中的线缺陷恰是非分歧 Hecke 算子；谱侧（$B$ 侧）有对应的东西。物理中 Hecke 算子的名字是 't Hooft 圈，而 't Hooft 圈对应 Wilson 圈；电磁对偶交换二者。这些都是表示的迹函数。[t=00:38:29]
- 't Hooft 圈在 Maxwell（$U(1)$）情形应称 Dirac 圈：制造磁单极子改变物理。单极子世界线是缺陷，其补集上才有 U(1) 丛与联络，沿该线联络奇异。[t=00:39:32]
- 用 Gauss 定律探测：在四维中一条线的链环是二维球面，$\int_{S^2}F$ 给出内部的单极子数/磁通量。非阿贝尔情形下，单极子数的类比由 Langlands 对偶群的不可约表示（或共轭类）标记，与在该球面上解 Yang–Mills 方程有关。[t=00:41:00]
- 为什么是算子？取三维流形乘时间，在其中放一个圈，得到 $M^3\times I$ 中的配边，端点都是 $M^3$，给出从三维流形对应的 Hilbert 空间到自身的算子；这就是 't Hooft 圈算子。[t=00:43:00]
- Kapustin–Witten 的观察：'t Hooft 圈恰对应 Hecke 算子。把时间塌缩（拓扑场论中时间演化平凡），图景变成 $M^3$ 与自身在一点处粘合——所谓 UFO/ravioli；等价地，是 $M^3$ 上的一对联络，在一点之外相同。这正是 Hecke 对应的几何，也像椭圆曲线的 $p$-同源。[t=00:44:00]
- $B$ 侧：Wilson 圈简单得多。选 $G^\vee$ 的表示 $V$，取伴随向量丛与联络，沿圈的 holonomy 的迹就是 Wilson 圈算子；在 Galois 侧对应“取 Galois 表示在给定表示中的迹”。[t=00:46:30]
- 讲者强调：在几何 Langlands 中，我们正是通过这类迹函数“探测”对偶侧；因此只靠圈算子的作用就能建立对偶的一大部分。[t=00:47:30]
- 问答：听众提到 Bachas 把弦论中的瞬子与 Hecke 算子联系；讲者说没听说过，可以会后讨论。又有人问 Hecke 算子与自守形式的关系是否太间接；讲者承认关系经由拟几何，Hecke 算子只是 't Hooft 圈的类比。[t=00:48:02]（见下图）
- Maxwell 例子：三维流形对应的 Hilbert 空间含磁通量格 $H^2(M^3;\mathbb{Z})$ 的群代数；制造单极子的 't Hooft 算子对应格上的平移（移动磁通量）。Galois 侧则是平坦 $\mathbb{C}^\times$ 联络的环面上的代数函数；多项式函数是 Fourier 模式，即 $\mathbb{C}^\times$ 表示的迹函数。平移对应乘法，故再次是 Fourier 变换。[t=00:50:16]

![线缺陷板面：左栏“line defects”，$A$ 侧写“Hecke operators”并由双箭头对应“'t Hooft loops”，$B$ 侧由“trace fns of reps”对应“Wilson loops”；右侧画有一个圈穿过的圆柱状时空。[t=00:48:00]](figures/p03_fig3.jpg)

**关键公式**

磁单极子数与 't Hooft 圈：
$$
\int_{S^2}F \;=\; m\ \in\ \mathbb{Z},
\qquad
\text{'t Hooft 圈的标记：}G^\vee\text{ 的不可约表示（或共轭类）},
$$
Wilson 圈（B 侧）与 Hecke 算子（A 侧）：
$$
\mathcal{O}_{\text{Wilson}}(V,\gamma)
=\operatorname{tr}_V\operatorname{Hol}_\gamma(A),
\qquad
\text{Galois 侧：}\ \rho\mapsto \operatorname{tr}_V\rho(\cdots),
$$
时间塌缩后的 Hecke 对应几何：
$$
M^3\times I\ \longrightarrow\ M^3\cup_{\{pt\}}M^3,
\qquad
\{\text{在一点之外相同的两份丛}\}.
$$
Maxwell 的具体字典：
$$
A(M^3)\supset \mathbb{C}\bigl[H^2(M^3;\mathbb{Z})\bigr],
\qquad
\text{平移（'t Hooft）}\ \leftrightarrow\ \text{乘法（迹函数）},
$$
$$
\text{Galois 侧：}\ \text{平坦 }\mathbb{C}^\times\text{ 联络的环面}
\quad\leftrightarrow\quad \mathbb{C}^\times\text{ 的表示},
$$
$$
\text{平移}\ \leftrightarrow\ \text{乘法}\qquad\Longrightarrow\qquad \text{Fourier 变换}.
$$

**留下的东西**

非阿贝尔情形下 't Hooft 圈的严格构造、单极子标签与表示论之间更精确的对应未展开；Hecke 算子只在“拟几何”中经由 't Hooft 圈出现，讲者承认缺少更直接的出现方式；瞬子与 Hecke 算子的关系未讨论；谱侧的线算子（除 Wilson 圈外）也没有细讲。

### 第 7 节 二维缺陷：水平结构、链接与局部–整体相容性（00:52:20–01:01:07，第 105–121 段）

**本节要回答的问题**

余维二的曲面缺陷在数论侧对应什么？为什么“链接 = 素数乘积”会给出水平结构？局部数据与整体数据如何配对成为局部–整体相容性？

**板书与口述要点**

- 曲面缺陷（二维缺陷）：若取三维流形乘时间，可取纽结 $\times$ 时间或链接 $\times$ 时间作为二维子流形。更自然的是按余维数数：在固定的三维流形中，余维二就是链接。[t=00:53:00]
- 算术字典：三维流形是数域，纽结是素数，链接（互不相交纽结之并）是素数乘积，即正整数 $N$（带重数）。沿链接做手脚就是引入水平结构；这就是自守侧取同余子群，例如 $SL_2$ 情形的 $\Gamma_0(N)$。[t=00:54:00]
- Galois 侧：对应链接补集上的局部系统，或允许在相应素数集合上有奇点/分歧的 Galois 表示。[t=00:55:20]
- 这些“颜色”从哪里来？这就是局部–整体相容性：缺陷由它的链接上的态/局部数据标记。将三维流形降维画成带点的二维曲面，在点周围挖小圆盘。[t=00:57:00]
- 局部性：在圆盘上，带奇点的场论定义边界圆上的一个对象，即场论附着于该 $S^1$ 的向量空间中的一个态（态–算子对应）。[t=00:58:40]
- 整体性：带穿孔曲面是带边流形；它上面的场论给边界 Hilbert 空间 $\bigotimes Z(S^1)$ 的一个元素；闭曲面上的对象由局部数据与整体数据配对得到。这就是局部–整体相容性的场论表述。[t=01:00:00]（见下图）
- 链接的管状邻域边界就是局部域：素数 $p$ 的局部域 $\mathbb{Q}_p$ 对应局部 Langlands 的范畴，即 p-进群的表示范畴。给曲面加装饰就是“取完全分歧的故事，挖掉所有点，与局部数据配对”，等价于指定每个点放哪个表示。[t=01:00:01]
- 讲者以“这就是 Langlands 纲领处理分歧的局部–整体/阿代尔表述”收束；明天从周期与 $L$ 函数开始，用边界条件解释。[t=01:01:07]

![局部–整体粘合：左侧曲面标有几个点与一个红点，旁边写“红点定义一个对象”；右侧曲面有穿孔，写有 $(Z(\Sigma)=\bigotimes Z(S^1))$ 与“局部域”指向边界圆。[t=01:00:00]](figures/p03_fig4.jpg)

**关键公式**

链接、素数乘积与水平：
$$
\text{link}=\prod_i p_i^{e_i},\qquad
N=\prod_i p_i^{e_i},\qquad
\Gamma_0(N)\ \text{（例如 }SL_2\text{ 情形）}.
$$
缺陷的标记与粘合：
$$
\text{圆盘上的奇点}\ \longmapsto\ \text{边界 }S^1\text{ 上的态}\ \in Z(S^1),
$$
$$
Z(\Sigma_{\text{punctured}})
=\bigotimes_{\text{边界圆}} Z(S^1),
\qquad
\text{闭曲面：}\ \langle \text{局部数据},\ \text{整体态}\rangle.
$$
局部域与局部 Langlands：
$$
\text{素数 }p\ \longleftrightarrow\ \mathbb{Q}_p,
\qquad
\text{局部范畴}=\text{局部 Langlands 给出的 }Rep\bigl(G(\mathbb{Q}_p)\bigr).
$$

**留下的东西**

“允许的分歧”如何由局部表示精确标签、局部 Langlands 范畴与缺陷的严格对应，讲者只给出图景；“完全分歧”与整体自守态的判定是下一讲边界条件的核心；阿代尔的部分仍只是说明性。一个自然的疑问是：整体数据何时来自自守形式，讲者明确说这非常深刻。

### 第 8 节 问答：相对 Langlands、Fargues–Scholze 与学科难度（01:01:07–01:10:07，第 122–139 段）

**本节要回答的问题**

这套图景能产出什么新结果？局部 Langlands 的范畴形式与几何 Langlands 有何关系？数论与几何谁更难？讲完后还有哪些未解决的问题？

**板书与口述要点**

- 问题：会不会讲从这个图景出来的新结果？讲者答：明天讲。与 Sakellaridis、Venkatesh 关于相对 Langlands 的工作把它理解成“这个场论对边界条件所做的东西”，并由此预测了原本不知道存在的结构。[t=01:01:43]
- 另一类应用：局部的 Langlands 应该看起来像几何 Langlands 的猜想——这正是 Fargues–Scholze 工作等所做的；从这套图景看极其自然。Fargues–Scholze 的因子化结构思想来自物理中的 OPE，经由 Beilinson–Drinfeld 传播，到 Scholze 时已不提物理。[t=01:02:10]
- 这套思维方式相当稳健：Arthur 参数等许多微妙现象可以在这里排出“漫画”；但整体图景不能替代数论的严格证明。[t=01:03:00]
- 关于局部到整体的困难：Sol 强调过，即使理解了每个局部，仍需要一个非常特殊的整体态（来自整体曲面的关联函数）。什么时候一个整体态是自守的？极其深刻。[t=01:03:56]
- 学生问：把场论对象编码进素数与自然数，是否能把难问题改写成容易的？讲者：几何/函数域/Riemann 曲面设定明显更容易；物理设定（真正的规范理论）仍很难。例如 $N=4$ 超对称 Yang–Mills 的电磁对偶在物理意义上不是定理，而是物理猜想，可从 M-理论推出但没有量子场论证明。[t=01:05:36]
- 几何 Langlands 在二维侧，比算术侧容易；但它在**范畴**层次，所以也有复杂性。讲者的“漫画”最糟处是所有点都一样；数论中每个素数、每个 $\mathbb{Z}_p$ 都有自己的生命，更不用说 Archimedes 素点。[t=01:06:34]
- 讲者认为最困难最深的地方是清楚的，但想法是从几何中汲取灵感、给数论提供思考方式。[t=01:07:54]
- 主持人感谢 David，上午场结束；午休因拖堂而缩短，一点半回来。[t=01:08:59]
- 午休后有人问 Witten 的 Grassmannian、量子场论与 Grassmannian 工作如何纳入图景。讲者说 Witten 长期想理解 Langlands，那篇论文里确实看到阿代尔结构，还有一篇配套文章讲自由费米子。[t=01:09:39]

**关键公式**

本段没有新的独立公式。可记录的是讲者的判断：$N=4$ 超对称 Yang–Mills 的电磁对偶是物理猜想而非定理；以及相对 Langlands 的图景：
$$
\text{Relative Langlands}\ \sim\ \text{“这个场论在边界条件下的行为”}.
$$

**留下的东西**

相对 Langlands 与边界条件的细节留到第 4 讲；$N=4$ 对偶的量子场论证明仍缺失；算术侧的整体性、自守性判定与 Archimedes 素点的几何仍极难；Witten 的 Grassmannian/自由费米子文章与本图景的确切关系没有展开。

## 讲者留下的问题

1. **完整量子场论的算术版本未知。** 讲者明确说，对完整的（非拓扑）量子场论在这个算术设定中毫无头绪；自守形式的 $L^2$ 理论是否与物理理论有关，完全没有证据。[t=00:13:49]
2. **谱侧的局部算子需要导出结构。** Arinkin–Gaitsgory 的“以零作用”在 $B$ 侧要看到，需要导出性的思考；讲者没有时间解释，只把它作为路线图。[t=00:35:17]
3. **Hecke 算子缺少更直接的出现方式。** 在本讲中 Hecke 算子只作为 't Hooft 圈的类比、经由拟几何出现；讲者说找到其他更直接的方式会很有意思。[t=00:48:02]
4. **瞬子与 Hecke 算子的关系。** 听众提到 Bachas 的旧工作认为弦论中的瞬子由 Hecke 算子构造；讲者说没听说过，可以会后讨论。[t=00:48:02]
5. **整体自守性如何判定。** 即使知道每个局部，仍需特殊的整体态；什么时候某个东西是自守的，讲者说极其深刻。[t=01:04:00]
6. **局部到整体的困难、阿代尔与分歧的严格表述**只给出图景，留待后面。
7. **相对 Langlands 纲领**（与 Sakellaridis、Venkatesh）是明天的主题；本讲只说明它应以带边界条件的这个场论来理解。[t=01:01:43]
8. **局部几何 Langlands 在更低维（一维）方向**“偏离主路”，讲者只提及而没有展开。[t=00:31:11]
9. **Witten 的 Grassmannian/自由费米子文章**与当前图景的关系，只在午休问答中点到。[t=01:09:39]

## 术语与记号表

| 术语/记号 | 本讲中的含义（附说明） |
| --- | --- |
| $A_G$，$B_{G^\vee}$ | 一对“算术 $3+1$ 维拓扑量子场论”：$A_G$ 来自 $G$ 的拓扑侧，$B_{G^\vee}$ 来自对偶群 $G^\vee$ 的代数几何侧；讲者提出的电磁对偶声称二者等价。 |
| 拟三维流形 / 拟二维流形 | 讲者的临时叫法：数域、有限域上的曲线（拟三维）；局部域、Riemann 曲面（拟二维）。与 honest 三维/二维流形相对。 |
| $Bun_G$ | $G$-丛的模空间/叠；$A$ 侧的拓扑与几何对象。 |
| $LocSys_{G^\vee}$ | $G^\vee$ 的局部系统/平坦联络空间；也等同于适当的 Galois 表示空间或特征簇。 |
| Hecke 算子 | $A$ 侧线缺陷/非分歧 Hecke 算子；本讲把它与物理的 't Hooft 圈对应，与 $B$ 侧的 Wilson 圈互为电磁对偶。 |
| 't Hooft 圈 | 磁单极子世界线定义的线算子；在 Maxwell 情形是 Dirac 圈；非阿贝尔标签由 $G^\vee$ 的表示给出。 |
| Wilson 圈 | 沿圈取表示 $V$ 中 holonomy 的迹；$B$ 侧线算子，对应 Galois 侧表示的迹函数。 |
| Coulomb 分支算子 | 物理中对局部算子环（$H^*(BG)$、Cartan 上 Weyl 不变多项式）的称呼；该空间是四维理论的 Coulomb 分支。 |
| Arthur $\mathrm{SL}_2$ / Arthur 幂零元 | 局部算子环以零作用所隐含的幂零结构；讲者把它与 Arthur 幂零元、Arthur $\mathrm{SL}_2$ 联系起来。 |
| Venkatesh 外代数 | Venkatesh 猜想中作用在局部对称空间上同调上的外代数；讲者视其为局部算子环的一部分。 |
| 点/线/曲面缺陷 | 0/1/2 维缺陷；3 维为边界条件或畴壁。 |
| 水平结构，$\Gamma_0(N)$ | 曲面缺陷在数论侧的对应；$N=\prod p_i^{e_i}$ 来自链接（素数乘积），自守侧取同余子群。 |
| 局部–整体相容性 | 缺陷由链接上的局部数据标记，局部数据与整体曲面数据配对给出闭流形的对象。 |
| 态–算子对应 | 圆盘上的奇点（局部算子）对应边界 $S^1$ 上的态；带边曲面的场论给边界空间的元素。 |
| 阿代尔（adelic） | 不是新的一张表，而是“在有限多个素数处做插入、允许集合变化”的表述；关联函数天然带此味。 |
| 因子化 / OPE | Fargues–Scholze 中的因子化结构；讲者说其思想来自物理中的 OPE，经由 Beilinson–Drinfeld 传播。 |
| $N=4$ 超对称 Yang–Mills | 电磁对偶的诚实四维量子场论；其 $S$ 对偶是物理猜想，非定理。 |

## 时间轴

| 时间 | 段号 | 内容 |
| --- | --- | --- |
| 00:00:08 | 0 | 主持人介绍第三讲；讲者从剑桥、Newton 与 Maxwell 谈起。 |
| 00:00:32 | 1–3 | Maxwell 方程、类域论/Fourier、Langlands 纲领；Montonen–Olive $S$ 对偶。 |
| 00:02:42 | 6–8 | 对偶群表；Atiyah/Witten 的观察；Kapustin–Witten 2008（讲者年份）。 |
| 00:04:07 | 9–15 | 讲者主题；honest/mock 三维与二维流形表；剑桥/INI 的目标。 |
| 00:07:11 | 16–22 | $A_G\leftrightarrow B_{G^\vee}$；$Bun_G$、$LocSys$；四维/三维输出；分布与 delta 函数。 |
| 00:09:24 | 19–24 | $M^3\times S^1$ 给维数；自守形式无限维；Arthur 迹公式；明天相对 Langlands。 |
| 00:11:45 | 25–29 | 为什么拓扑化；$N=4$ 超对称；镜像对称类比；完整 QFT 的算术对应未知。 |
| 00:14:28 | 30–33 | 四维流形给数；正则化；迹公式与算子的迹。 |
| 00:16:28 | 33–37 | 二维输出为范畴；D 膜/边界条件；范畴 = 二维 TFT；几何 Langlands 登场。 |
| 00:18:22 | 38–44 | 几何 Langlands：$A$ 模型的层与 $B$ 模型的凝聚层；镜像对称；三种版本。 |
| 00:21:50 | 45–54 | 局部 Langlands 的范畴形式；光滑表示；谱定理类比；Fargues–Scholze。 |
| 00:28:56 | 59–62 | 阿代尔问答；Witten 1988；关联函数；接下来是缺陷。 |
| 00:31:11 | 63–76 | 缺陷维数；零维局部算子；Coulomb 分支；Arinkin–Gaitsgory；Arthur $\mathrm{SL}_2$；Venkatesh。 |
| 00:38:02 | 77–87 | 线算子；'t Hooft 圈与 Wilson 圈；单极子世界线；Gauss 定律；圈算子。 |
| 00:42:00 | 88–96 | 时间塌缩与 Hecke 对应；$p$-同源；Wilson 圈的迹；Kapustin–Witten。 |
| 00:48:02 | 97–100 | 问答：瞬子与 Hecke 算子；Hecke 算子的间接性。 |
| 00:50:16 | 101–104 | Maxwell 例子：磁通量格上的平移与 $\mathbb{C}^\times$ 环面上的乘法；Fourier 对偶。 |
| 00:52:20 | 105–112 | 曲面缺陷；纽结/链接；素数乘积 $N$；$\Gamma_0(N)$；分歧。 |
| 00:57:00 | 113–117 | 局部–整体相容性；圆盘上的态；$Z(\Sigma)=\otimes Z(S^1)$；局部域。 |
| 00:58:48 | 118–121 | 问答前的过渡；相对 Langlands；明天周期与 $L$ 函数。 |
| 01:01:07 | 122–131 | 相对 Langlands = 边界条件；Fargues–Scholze；整体自守性；学科难度；上午场结束。 |
| 01:09:39 | 132–139 | 午休后问答：Witten 的 Grassmannian 与自由费米子文章。 |

## 方法与可信度

- **材料**：原始 ASR 共 140 段（下标 0–139，末段结束于 4206.97 s；整段录像 4208 s），已完整通读；每 60 秒一帧的联络表通看，并对关键板书定点抽取 4 帧核对（[t=00:04:00] 的双群表、[t=00:21:20] 的几何 Langlands、[t=00:48:00] 的线缺陷、[t=01:00:00] 的局部–整体粘合）。没有逐条回放原始音视频。
- **可信度：B 级。** ASR + 联络表 + 定点黑板帧交叉核对，并参考讲者提到的 Ben-Zvi–Van Dyke 课程笔记核对术语（不作为本讲逐字稿或页面锚点）。讲者口述的年份、人名与公式偶有口误或听误，正文已标注。
- **ASR 与纠错**：转写用 faster-whisper large-v3。`BLK-007_p03_fixes.tsv` 共 **63 条**，其中 **62 条实际命中**，合计 **95 处替换**；未改原始 ASR，另存 fixed 版本。主要纠错包括：Montonen–Olive、't Hooft 圈、Fargues–Scholze、Arinkin–Gaitsgory、Grassmannian、Beilinson、U(1)、$Q_p$、$SL_2$、Chern 类相关词，以及把 idyllic/adellic 改为 adelic、把 Conger（误听）等。讲者说 Kapustin–Witten 论文在 2008 年；按课程参考文献，该文为 arXiv:hep-th/0604151（2006）、2007 年发表，正文保留讲者口述年份。
- **未修正的残误**：英文转写中仍有 `periodic points`（[t=00:23:18] 前后，疑为 $F$-points）、`sheave`（[t=00:20:20] 附近）、`U-1`（[t=00:41:20] 附近）、`Conger and Subgroup`（[t=00:56:33]）、`Fb`（[t=00:05:54]）、`finally many`（[t=00:29:33]）、`sum manifold`（[t=00:57:44]）、`conformal filter`（[t=01:02:33]）、`non-ebellion`（[t=00:42:00]）、`churn class`（[t=00:41:00]）、`rig of`（[t=00:37:10]）等。译者按上下文译出，凡无法确定处以 `〔?〕` 保留（见下）。
- **〔?〕与未确认**：中文译文中 id 41 的“模群〔?〕”、id 74 的“〔?〕”（对应英文 `where DC is`）；id 46 的“周期点”按英文原样译出，疑为 $F$-点。人名修正中，`Steve Kugler`→Steve Kudla、`Bacchus`→Bachas、`Danielson`→Beilinson 属于依据上下文的合理推断，尚未逐帧/逐条核实。`Corvallis 2 or 3` 的所指（会议/版本）讲者未解释。
- **笔记插入的 4 张图**（均由 `tools/notes_fig.py` 从录像抽取，存 `notes/figures/`，每讲 2–4 张，不单独成集）：
  - `p03_fig1.jpg`：[t=00:04:00]，完整画面，双群表 $GL_n/SL_n/SO_{2n+1}$ 与 $GL_n/PGL_n/Sp_{2n}$。
  - `p03_fig2.jpg`：[t=00:21:20]，上黑板，$A_G(C)=Shv(Bun_G C)$ 与 de Rham/Betti/restricted 三分，右侧“局部常值向量丛族”。
  - `p03_fig3.jpg`：[t=00:48:00]，下黑板，线缺陷：Hecke operators $\leftrightarrow$ 't Hooft loops，trace functions of reps $\leftrightarrow$ Wilson loops。
  - `p03_fig4.jpg`：[t=01:00:00]，下黑板，带穿孔曲面与红点，$Z(\Sigma)=\bigotimes Z(S^1)$ 及“局部域”标注。
- **完成度**：ASR 段 140；fixes 63 条（命中 62、替换 95 处）；blocks 134；sections 8；翻译 13 批（`--per 11`，最后一批 2 块），翻译条目 134/134，缺失 0；本笔记共 **7995** 个汉字。
