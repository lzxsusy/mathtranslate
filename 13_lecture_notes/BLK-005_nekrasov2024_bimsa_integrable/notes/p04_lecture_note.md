# 第 4 讲：交叉瞬子、qq-character 与曲面缺陷

| 项目 | 内容 |
| --- | --- |
| 讲者 | Nikita Nekrasov |
| 课程 | *Integrable Many-Body Systems and Gauge Theories*（5 讲） |
| 讲次 | 4/5 |
| 日期 | 2024-07-04（官方日程 11:00–12:30） |
| 时长 | 01:38:29 |
| 录像 | Bilibili BV1iS421R75L |
| 活动 | BIMSA BMPSW-2024 黑板讲座（Beijing Summer Workshop in Mathematics and Mathematical Physics 2024） |
| 地点 | A6-101 |
| 分讲标题 | 官网未列分讲标题；本笔记标题为整理者拟定 |
| 整理依据 | 原始 ASR（152 段）、每 240 秒一帧的联络表、定点板书帧、Chaban–Nekrasov 伴行讲义（arXiv:2512.23099v2，下称 ChN） |

## 导读

昨天局域化把等变亏格写成杨图上的统计模型，但配分函数本身不是目的。本讲先引入 Y 可观测量的定义、零极点与椭圆上同调解释，再说明如何用 $Q/Y$ 项逐次消极点、得到基本 qq-character，并证明其期望值全纯、等于 $N$ 个 $\theta$ 函数之积。随后用交叉瞬子（两张正交复平面上的 sheaf）重写这个公式，把 $Q_1,\dots,Q_4$ 放回平等地位；最后引入无序算符：用 $\mathbb Z_N$ orbifold 与杨图染色给出曲面缺陷的测度，并把它与准映射、KZB 方程相接。

## 论证线

1. 昨天得到的是秩 $N$、电荷 $K$ 瞬子模空间（$\mathbb P^2$ 上在线无穷远平凡的无挠 sheaf）的等变亏格生成函数；参数 $Q_1,Q_2$ 在 $\mathrm{GL}_2$ 极大环面中，$Q_3=e^{\varepsilon_3}$ 却只用于给切丛外幂加权，二者的地位不平等。[t=00:00:05]
2. 局域化给出不动点（多杨图）上的统计力学配分函数；真正要研究的是关联函数，因此必须问“好的可观测量的什么”，答案是序算符与无序算符。[t=00:05:20]
3. Y 可观测量的定义是每个图 $\lambda^{(\alpha)}$ 上外边界盒子与内边界盒子的 $\theta$ 函数比值；椭圆情形它取值为椭圆曲线上次数 $N$ 线丛的截面，其零极点位置正好标记可加/可去盒子的位置。[t=00:11:37]
4. $\langle Y(x)\rangle$ 有极点；去掉内边界盒子后另一个态的 Y 在该点为零，于是可用 $Q/Y$ 项抵消，但新项又带来 $\varepsilon_3,\varepsilon_4$ 平移的新极点，必须逐级求和，所得级数收敛并被称为 qq-character。[t=00:21:00]
5. 基本 qq-character 的期望值关于 $x$ 全纯，等于 $X_0\prod_{\alpha=1}^N\theta(x-A_\alpha)$，其中 $A_\alpha=a_\alpha+q(\cdots)$；这是讲者所说的“主定理”，也把统计模型真正接到谱几何。[t=00:41:43]
6. qq-character 的公式可以重写成 $\mathbb C^4$ 中两张正交复平面上的交叉瞬子模型：水平 rank $N$、竖直 rank $1$，把竖直自由度积掉就回到 $\chi$；其量子化版本由环面代数/qqW 代数描述。[t=00:46:20]
7. 无序算符是给路径积分下达修改构型的指令；在四维规范理论中它对应余维二曲面缺陷，代数几何上就是沿曲线 $z_2=0$ 带抛物结构的 sheaf，即一个子 sheaf 旗标。[t=00:55:46]
8. 用 $\Gamma=\mathbb Z_N$ 的 orbifold 与把 framing 空间取为正则表示，可以把抛物结构写成一个新的、带染色选择规则的多杨图测度；它对普通测度的推前给出曲面缺陷算符，而投影纤维由到余旗簇余切丛的准映射描述，其配分函数满足 KZB 方程。[t=01:09:24]

## 主题小节

> 分节说明：本笔记正文将 `sections.json` 的 §5/§6 与 §9/§10 分别合并，故正文为 8 个主题小节；大纲共 10 节，块级对应以 `source/p04/BLK-005_p04_notes_map.md` 为准。

### 第 1 节 回顾、两类可观测量与“恢复民主”的口号（00:00:05–00:11:17，第 0–16 段）

**本节要回答的问题**
昨天的局域化结果是什么？为什么它还不是最终目标？接下来要研究什么对象？

**板书与口述要点**
- 讲者先感谢上一讲（听众席上的 Andrei）说明了昨天讨论的对象：它是秩 $N$、电荷 $K$ 的瞬子模空间的等变亏格，更准确说是等变亏格的生成函数；模空间是 $\mathbb P^2$ 上在线无穷远平凡的秩 $N$ 无挠 sheaf。[t=00:00:05]
- 这个函数取值于“你喜欢的任一上同调理论”，具体是等变上同调；等变群是线无穷远处平凡化的变换群，再乘上保持线无穷远的 $\mathrm{GL}_2$ 作用。[t=00:01:38]
- 参数 $Q_1,Q_2$ 属于 $\mathrm{GL}_2$ 的极大环面，用于旋转 sheaf 所在的空间；$Q_3$ 就是昨天的 $e^{\varepsilon_3}$，原先只用来给切丛外幂加权。讲者说这种观点有用，但把 $Q_1,Q_2,Q_3$ 区别对待，所以今天要“恢复民主”，办法是引入交叉瞬子（crossed instantons）；他自嘲说“要上十字架”。[t=00:02:10]–[t=00:03:59]
- 局域化把亏格写成不动点求和，不动点又是多杨图，于是整个表达式成为某个统计力学模型的配分函数；但讲者强调“配分函数本身不是我们感兴趣的，我们要研究关联函数”，所以核心问题是：什么是好的可观测量的？[t=00:04:38]–[t=00:05:21]
- 据 Stas Smirnov 的报告，有趣的可观测量有两类：序算符（order operators）与无序算符（disorder operators）。这里“算符”还不是哈密顿量意义下作用在态空间上的算子，而更接近概率论（复化概率论）意义下的 observable；序算符就是可测集上的函数，其期望值直接对测度积分；无序算符则是对路径积分修改构型的指令。[t=00:05:22]–[t=00:08:31]
- 讲者预告先引入 Y 可观测量的动机：给多杨图集合赋予一个有意义的质量。字母 Y 与 Y 系统的 Y 函数有某种关系，后面还会有 Q 函数；他还说聪明做法是把序算符、无序算符都写出来，“把它们放在一起，生命就开始了”，并戏称“就像创世记”。[t=00:08:31]–[t=00:10:14]
- 新的 observable 带有参数 $X$，而随机变量是多杨图；接下来必须给出求值规则。[t=00:10:14]–[t=00:11:17]

**关键公式**
本段只有回顾性的参数关系
$$
Q_3=e^{\varepsilon_3},
\qquad Q_1,Q_2\in T\subset \mathrm{GL}_2 .
$$
（整理者按：$Q_3=e^{\varepsilon_3}$ 来自讲者的口头更正；等变群的描述对照 ChN §7 开头 p.29。）

**留下的东西**
还没有写出任何可观测量的显式定义；下一节从 Y 开始。

### 第 2 节 Y 可观测量的定义、取值与极点（00:11:37–00:20:08，第 17–30 段）

**本节要回答的问题**
Y 的显式公式是什么？它为什么是“有用的东西”？它的零点和极点意味着什么？

**板书与口述要点**
- 黑板 00:12:00 写出 Y-observable 的定义：对每个颜色 $\alpha=1,\dots,N$ 取 $\lambda^{(\alpha)}$ 外边界盒子的 $\theta$ 函数乘积，除以内边界盒子的 $\theta$ 函数乘积；盒子的 $12$-content 为 $c_{12}(\Box)=\varepsilon_1(i-1)+\varepsilon_2(j-1)$。[t=00:11:37]–[t=00:12:37]
- 取值随上同调理论而变：有理（H）情形是有理函数，K 情形是亚纯函数，椭圆情形是椭圆曲线上次数 $N$ 线丛的亚纯截面；因为 $Y$ 总是可以看作点的线无穷远处的 universal sheaf 局部化，得到椭圆上同调类。[t=00:12:37]–[t=00:16:52]
- 零点和极点的解释：分子盒子（外边界，可添加的蓝盒子）给出零点，分母盒子（内边界，可去除的红盒子）给出极点。[t=00:12:37]–[t=00:13:33]（整理者按：ASR 在这一段把两处都说成“boxes which can be added”，据 ChN 式 (7.45)–(7.46)，分子 $\partial_+\lambda$ 对应可添加盒子、分母 $\partial_-\lambda$ 对应可去除盒子；这里按数学含义纠正。）
- 有理情形在无穷远处展开，给出 universal sheaf 在相应点的 Chern 特征；黑板 00:16:00 只写出展开的结构 $Y(x)=x^N\exp(\sum_{k\ge1}(\cdots)/x^k)$，具体系数未在 ASR 中留下〔?〕。[t=00:13:33]–[t=00:15:02]
- Y 对描述 Seiberg–Witten 曲线很重要，但对 $N=2^*$ 理论，曲线上的点 $W$ 由 $Y$ 与平移质量后的 $Y$ 之比给出；Y 本身其实很复杂。讲者还提到有理、三角情形有特殊的无穷远展开点，而椭圆情形失去这一性质，只能整体地看它代表的椭圆上同调类。[t=00:15:02]–[t=00:17:20]（整理者按：$N=2^*$ 处 ASR 为“ratio of Y over Y of X plus the mass”，记号不完整，故只作口头描述〔?〕。）
- 在椭圆情形，$Y$ 是 universal sheaf 限制到 $\mathbb C^2=\mathbb P^2\setminus \mathbb P^1_\infty$ 中环面不动点 $0$ 后再取椭圆上同调得到的类；它是有理/亚纯函数，带有极点。[t=00:16:52]–[t=00:19:38]
- 讲者旁及六维：到了六维，参数 $x$ 变成环面上平坦联络的选择，因而没有“无穷远”，只有一个特殊的（可能平凡的？）点；微扰区是 $Q\to0$，此时整个对象消失。[t=00:18:29]–[t=00:19:38]
- 这个表达式本应像向量丛的 Chern 多项式；但 sheaf 情形它是亚纯函数而非多项式，所以把 sheaf 限制在一个点并不是个好操作。[t=00:19:38]–[t=00:20:08]

**关键公式**
$$
Y(x)[\lambda^{(1)},\dots,\lambda^{(N)}]
=\prod_{\alpha=1}^{N}
\frac{\prod_{\Box\in\partial_+\lambda^{(\alpha)}}\theta\!\left(x-a_\alpha-c_{12}(\Box)\right)}
{\prod_{\Box\in\partial_-\lambda^{(\alpha)}}\theta\!\left(x-a_\alpha-c_{12}(\Box)-\varepsilon_1-\varepsilon_2\right)},
\qquad
c_{12}(\Box)=\varepsilon_1(i-1)+\varepsilon_2(j-1).
$$
（整理者按：对照 ChN §7.8 p.36 式 (7.45)；黑板 00:12:00 给出同一结构。分子为可添加盒子，分母为可去除盒子。）

**留下的东西**
$\langle Y(x)\rangle$ 有极点；怎样用其他项消掉极点，是下一节的主题。

### 第 3 节 消极点与 qq-character 级数的诞生（00:21:00–00:35:23，第 31–53 段）

**本节要回答的问题**
$\langle Y\rangle$ 的极点出现在哪里？怎样构造一个关于 $x$ 全纯的可观测量？

**板书与口述要点**
- 讲者先说记号约定：$\varepsilon$ 用于加性记号，$Q$ 用于乘性记号；生成参数加斜杠以免混淆。然后令 $Y$ 的自变量平移 $\varepsilon_1,\varepsilon_2$，计算 $\langle Y\rangle$ 的极点。[t=00:21:00]–[t=00:21:40]
- 极点在 $x=a_\alpha+\varepsilon_1(i-1)+\varepsilon_2(j-1)$，其中盒子 $(i,j)$ 位于 $\lambda^{(\alpha)}$ 的内边界 $\partial_-\lambda^{(\alpha)}$；来自那些内边界包含该盒子的杨图。[t=00:23:10]–[t=00:23:50]
- 若从 $\lambda^{(\alpha)}$ 中移去盒子 $(i,j)$ 得到 $\tilde\lambda^{(\alpha)}$，则盒子变成外边界（蓝盒子），于是 $Y(x)$ 在原来极点的位置恰好为零；因此可以加上正比于 $Y(x)^{-1}$ 的项来抵消极点；但移去盒子使图的大小减少 $1$，需乘上瞬子计数参数 $Q$，所以这是 $Q$ 的小修正。[t=00:23:50]–[t=00:28:46]
- 讲者说按下述规则“楼下出现的因子 upstairs 也应有同样因子、平移 $\varepsilon_3$”可写出第一项；但这一项又带来平移 $\varepsilon_3,\varepsilon_4$ 的新极点。原先 $\varepsilon_3,\varepsilon_4$ 只是“沉默的观察者”，现在要“认真对待”，于是项数不断增殖、系数越来越小，最后求和成无穷级数；幸运的是这个级数收敛（并非保证，某些推广只是形式幂级数）。[t=00:29:17]–[t=00:31:46]
- 在有理/三角极限，可同时令 $\varepsilon_3$ 或 $\varepsilon_4\to\infty$、$Q\to0$，部分项消失，公式变简单。若原来的测度里分子不是分母平移 $\varepsilon_3$，而是 content 多项式之类，过程会在第二步停止，得到更简单的模型。[t=00:32:37]–[t=00:33:57]
- 这个可观测量记作 $\chi(x)$（亦写作 $X$），称为 fundamental qq-character；它推广了 Frenkel–Reshetikhin 的 Q-character，名称中的第二个 Q 来自等变 K-理论参数 $Q_1,Q_2$。讲者强调那一项虽小，但若 $\varepsilon_1$ 或 $\varepsilon_2$ 为零就看不到，它是打开新世界的窗口。[t=00:34:14]–[t=00:35:23]

**关键公式**
极点位置：
$$
x=a_\alpha+\varepsilon_1(i-1)+\varepsilon_2(j-1),\qquad (i,j)\in\partial_-\lambda^{(\alpha)}.
$$
消极点的第一步修正（整理者按：对照 ChN §7.9 p.37 Exercise 7.1）：
$$
Y(x)+q\,\frac{(\varepsilon_1+\varepsilon_3)(\varepsilon_1+\varepsilon_4)}{\varepsilon_3\varepsilon_4}\,
\frac{Y(x-\varepsilon_3)Y(x-\varepsilon_4)}{Y(x)}.
$$
（整理者按：黑板 00:36:00 后的公式写法有涂抹，ASR 未记全系数；此式取自 ChN 练习 7.1，并与讲者“楼下因子 upstairs 平移 $\varepsilon_3$”的口述一致。是否带 $q$ 的归一化以 ChN 为准。）

**留下的东西**
级数的完整求和式下一节给出；级数为何收敛、$\langle\chi\rangle$ 到底是什么，也要看那个公式。

### 第 4 节 基本 qq-character 公式与全纯性定理（00:36:09–00:46:20，第 54–68 段）

**本节要回答的问题**
$\chi(x)$ 的闭式是什么？为什么它的期望值全纯？全纯性带来什么结构？

**板书与口述要点**
- 黑板 00:40:00 写出 fundamental qq-character：先对单个杨图 $\lambda$ 求和，带 $q^{|\lambda|}$；再乘上一个由 $\varepsilon_3,\varepsilon_4$ 和 box-content $c_{34}$ 组成的 $\theta$ 函数 prefactor，以及 $\prod_{\Box\in\partial_+}Y(x+\cdots)/\prod_{\Box\in\partial_-}Y(x+\cdots)$。[t=00:36:09]–[t=00:40:30]
- 讲者解释：$c_{34}(\Box)=\varepsilon_3(i-1)+\varepsilon_4(j-1)$ 是用另一组参数测量的 content；整个 prefactor 正是 $\mathrm{Hilb}^k(\mathbb C^2)$（$k=|\lambda|$）在环面 $Q_3,Q_4$ 作用下的等变局域化因子，$z$ 参数换成 $e^{\varepsilon_1}=Q_1$。所以这个公式是 K-理论/椭圆上同调中对 $\mathrm{Hilb}^k(\mathbb C^2)$ 的推前，只不过这个 $\mathbb C^2$ 由 $3,4$ 坐标构成，不是原来瞬子所在的 $\mathbb C^2$。[t=00:38:15]–[t=00:41:43]
- 主定理：$\langle\chi(x)\rangle$ 关于 $x$ 全纯，全部极点相消；于是可以写成 $\prod_{\alpha=1}^N\theta(x-A_\alpha)$（乘一个与 $x$ 无关的常数因子），其中 $A_\alpha$ 依赖 $q$。$Y$ 是次数 $N$ 的线丛（因为蓝盒子总比红盒子多一个，且乘积有 $N$ 个因子），所以 $\langle\chi\rangle$ 也是次数 $N$，所有项给同一次数。[t=00:41:43]–[t=00:43:12]
- 观众问能否把 $N$ 个分拆包成一个大分拆、有没有只加减分拆的关系；讲者答：这里对 $N$ 元组的极点结构，已经由一个单杨图求和“一手包办”。[t=00:43:12]–[t=00:45:49]
- 讲者再次强调：这个公式不是凭空的，而是交叉瞬子模空间的配分函数；接下来要解释它的几何来源。[t=00:45:49]–[t=00:46:20]

**关键公式**
$$
\chi(x)=\sum_{\lambda}q^{|\lambda|}
\prod_{\Box\in\lambda}
\frac{\theta\!\left(\varepsilon_3(a_\Box+1)-\varepsilon_4 l_\Box+\varepsilon_1\right)
\theta\!\left(-\varepsilon_3 a_\Box+\varepsilon_4(l_\Box-1)+\varepsilon_2\right)}
{\theta\!\left(\varepsilon_3(a_\Box+1)-\varepsilon_4 l_\Box\right)
\theta\!\left(-\varepsilon_3 a_\Box+\varepsilon_4(l_\Box+1)\right)}
\frac{\prod_{\Box\in\partial_+\lambda}Y\!\left(x+\varepsilon_1+\varepsilon_2+c_{34}(\Box)\right)}
{\prod_{\Box\in\partial_-\lambda}Y\!\left(x+c_{34}(\Box)\right)},
$$
$$
\langle\chi(x)\rangle=X_0\prod_{\alpha=1}^{N}\theta(x-A_\alpha),
\qquad A_\alpha=a_\alpha+q(\cdots),\quad X_0=1+q(\cdots).
$$
（整理者按：对照 ChN §7.9 p.37 Proposition 7.1 式 (7.47) 及其后一行；ASR 中 $a_\Box,l_\Box$ 的 arm/leg 记号未逐字说明，这里采用 ChN 公式的写法。）

**留下的东西**
这个公式的“几何意义”还没有讲出来；下一节用交叉瞬子回答。

### 第 5 节 交叉瞬子、$\mathbb C^4$ 与 qqW 代数（00:46:20–00:55:46，第 69–85 段）

**本节要回答的问题**
$\chi$ 的公式是在什么空间上做出来的？它和 $\mathbb C^4$、两个规范群以及代数结构有什么关系？

**板书与口述要点**
- 原先的配分函数是等变亏格，可看成模空间上“切丛外代数的推前”；也可改写成“$1$ 的推前”——把模空间看作某个商丛的零截面，换一个一般截面后就只是在数点。在紧致刚性情形不能用普通计数代替，要用等变积分/局域化；所谓零维虚拟基本类由局域化公式代表。[t=00:46:20]–[t=00:48:20]
- 推广到交叉瞬子：在 $\mathbb C^4$ 中放两张相互横截的复平面（横截意义是四元数的“十字”），一张上研究秩 $N$ sheaf，另一张上秩 $1$ sheaf，二者互相耦合；黑板 01:00:00 前画出蓝色竖线与红色横线两组栈，标上 $M,b_1,\dots,b_M$ 与 $N,a_1,\dots,a_N$ 以及中心 $U(M)\times U(N)/U(1)$。[t=00:48:20]–[t=00:49:30]
- 竖直方向的测度正是普通单杨图测度，只是参数换成 $\varepsilon_3,\varepsilon_4$，对应坐标 $3,4$ 的 $\mathbb C^2$ 上 $\mathrm{Hilb}$ 的积分；水平方向是秩 $N$ sheaf 的测度；交叉因子是两个 Y 函数之比。代回 Y 的定义后，公式的对称性部分恢复。[t=00:49:30]–[t=00:50:38]
- 竖直方向是秩 $1$ 规范理论，它与秩 $N$ 规范理论耦合；把它的自由度积掉就得到秩 $N$ 理论中的可观测量的 $\chi$。这些 $\chi$ 是量子对象：若某个 $Q$ 参数趋于 $1$，它们变成 Q-character，即转移矩阵的本征值；Q-character 对应量子仿射/量子圈代数，而这些对象需要环面代数。[t=00:50:38]–[t=00:51:15]
- 听众提到 Kono 教授等人的工作：在 K-理论情形，Pestun–Kimura 证明这些对象生成所谓 qqW 代数；它不是严格的 W-代数，但已尽可能接近可交换的本征值。讲者说历史上人们用一个 $Q$ 参数和一个 $T$ 参数，关系很别扭；更自然的是 $Q_1,Q_2$ 完全对称，故应叫 qqW。[t=00:51:15]–[t:00:54:15]
- 公式的另一种理解是在 $\mathbb C^4$ 上：支持在 $\mathbb C^2$ 上的 sheaf 在横向方向写成某个 Koszul 复形的上同调，分子分母对应四种相互作用（$+,+$，$-,-$，$+,-$ 等）；也有一个有限维的交叉瞬子模空间模型，可从中积分导出该公式。讲者承认二维解释不容易，“因为它是一个奇异曲面”，但基本故事如此。[t=00:54:15]–[t=00:55:46]

**关键公式**
交叉瞬子版本把测度写成两个测度之积（整理者按：对照 ChN §7.10 p.38 Proposition 7.2）：
$$
\mu_1=\mu(\vec a,\tau,\varepsilon_3;\varepsilon_1,\varepsilon_2),\qquad
\mu_2=\mu(\vec b,\tau,\varepsilon_1;\varepsilon_3,\varepsilon_4),
$$
$$
\chi=\pi_{1*}\tilde X,\qquad \pi_1:\Pi^N\times\Pi^M\to\Pi^N .
$$
（整理者按：$\tilde X$ 的显式 $\theta$ 函数乘积见 ChN 式 (7.10 节) Proposition 7.2；其结构是对两因子外/内边界盒子的双重乘积。讲者口述未逐项念出。）

**留下的东西**
序算符（qq-character）到此告一段落；接着引入与它相对的无序算符。

### 第 6 节 无序算符、Wilson loop 与余维二曲面缺陷（00:55:46–01:09:24，第 86–107 段）

**本节要回答的问题**
无序算符与序算符的区别是什么？在四维规范理论中它对应什么几何对象？为什么可用抛物 sheaf 描述？

**板书与口述要点**
- 无序算符不是 $\lambda$ 的显函数，而是给路径积分一个指令，让积分在某种被修改（可能非局部）的构型上进行；讲者说这是真正的“民主”，因为现在 $N$ 和 $M$、两组参数 $A_\alpha$ 与 $B_\beta$ 处于对等地位，另有一个相对参数 $x$（两质量中心的距离）。$x$ 可看作杨–杨（Yang–Yang）型基本表示的求值参数。[t=00:55:46]–[t=00:58:53]
- 瞬子数 $K$ 在蓝色与红色两组 sheaf 之间共享，像两党共用一个钱袋；公式的冗余来自中心 $U(1)$，约化 $U(M)\times U(N)$ 后只剩下这个对角 $U(1)$，$x$ 就住在这里。原来 $x$ 是转移矩阵/QQ-character 的谱参数，也正是 framing 等变参数，但只有看到两张正交的栈才看得见：单栈时 framing 群其实是 $\mathrm{PGL}_N$，双栈时 $\mathrm{GL}_M\times\mathrm{GL}_N$ 模去一个 $\mathbb C^*$，多出的 $\mathbb C^*$ 使 $x$ 获得生命。[t=00:58:53]–[t=01:00:46]
- 几何上，昨天研究的是 $\mathbb P^2$ 上在线无穷远平凡的 sheaf，对应 $\mathbb R^4=\mathbb C^2$ 上的 $U(N)$ 规范理论；规范理论中的 Wilson loop 是典型可观测量的，但在全纯 sheaf 的语言里我们无法直接触及它。在三维 Chern–Simons 理论中，Wilson loop 可改写成无序算符：沿结/链积分，规范场在链上有奇性，曲率有 $\delta$ 函数源，奇性强度由所取表示决定。[t=00:56:46]–[t=01:03:40]
- 把三维 Chern–Simons 的这一面向推广到四维：取余维二缺陷，即在复曲面 $S$ 上沿复曲线 $C$ 加奇性。代数几何上，条件是把 sheaf 在 $C$ 上的限制配上子 sheaf 的旗标；若 $C$ 由 $z_2=0$ 局部定义，可要求全局 sheaf 的子 sheaf 构成一个 filtration，最后一项是乘以方程 $z_2$ 后的 sheaf。[t=01:03:40]–[t=01:05:50]
- 局部横截面看，规范场的曲率有一个由矩阵 $J$ 标记的二维 $\delta$ 函数支撑在 $C$ 上；$J$ 的本征值给出子空间的旗标，这是把一堆阿贝尔涡旋嵌入非阿贝尔规范群的方式，涡旋强度排序即旗标。$J$ 不必固定为 $z_2$，只是传统上把曲面缺陷放在 $z_1$ 方向。[t=01:05:50]–[t:01:08:20]
- 讲者强调这里说的是 sheaf 的模空间而不是 Hilbert 概形：若 sheaf 秩 $1$、$S=\mathbb P^2$，模空间才是 $\mathbb C^2$ 上点的 Hilbert 概形。这套结构可以推广到高维，称为抛物结构；它和全纯向量丛上的抛物结构是同一个故事。[t=01:06:20]–[t:01:08:20]

**关键公式**
抛物结构（filtration）的公式（整理者按：对照 ChN §7.11 p.38 式 (7.48)）：
$$
E=E_0\supset E_1\supset\cdots\supset E_{N-1}\supset E_N=E(-D),
\qquad D=\{z_2=0\}\subset\mathbb C^2 .
$$
（整理者按：ASR 中“Hilbert scheme”是听众追问时的词，讲者本人坚持说“sheaf 的模空间”。）

**留下的东西**
怎样显式构造带抛物结构的模空间，并得到多杨图上的新测度？下一节用 orbifold 回答。

### 第 7 节 $\mathbb Z_N$ orbifold、染色与普通测度的推前（01:09:24–01:25:40，第 108–131 段）

**本节要回答的问题**
抛物结构如何用 orbifold 实现？新测度长什么样？它和原来的测度是什么关系？

**板书与口述要点**
- 黑板 01:12:00 画出覆盖：$\mathbb C\times\mathbb C/\mathbb Z_N$，坐标 $(z_1,\tilde z_2)$，满足 $\tilde z_2^N=z_2$，再投影到 $(z_1,z_2)$，在原点出现锥形缺陷；讲者说这部分暂不讨论引力（没有“land space”），只把它当作缺陷构造。ASR 在“只商 $\mathbb C$ 还是商 $\mathbb C\times\mathbb C$”处口述不顺，而板书与 ChN 均用 $\mathbb C^2$ 沿 $z_2=0$ 的 $\mathbb Z_N$ 覆盖，此处以板书/ChN 为准〔?〕。[t=01:09:24]–[t=01:12:13]
- 新测度仍定义在同一组 $N$ 元组杨图上，但更精细：除了环面 $q_1,q_2,q_3$ 的特征标，还要记录隐藏的 $\Gamma=\mathbb Z_N$ 的表示内容。$\Gamma$ 在 $\mathbb C^4$ 上作用为反向旋转 $z_2,z_4$ 两个坐标，是 Calabi–Yau 四维结构的一部分；同时在 framing 空间 $\mathbb C^N$ 上取正则表示，这对应“取最大旗标”的抛物结构；取其他表示则对应更一般的通量。[t=01:12:13]–[t:01:16:00]
- 给每个 $\alpha$ 赋一个“电荷” $c(\alpha)\in\mathbb Z_N$，即 $\Gamma$ 的不可约表示标号 $0,\dots,N-1$；$\varepsilon$ 对应的荷为 $[\varepsilon_1]=0,[\varepsilon_2]=1,[\varepsilon_3]=0,[\varepsilon_4]=-1$。新测度只在组合的 $\mathbb Z_N$ 荷为零时保留因子：定义一个投影 $f\mapsto f^\delta$，它对荷为零的自变量取 $f$，否则取 $1$（黑板 01:36:00 有该表与“$R$ trivial rep”）。[t=01:16:00]–[t:01:18:03]
- 新的是瞬子计数参数：沿曲线的拓扑需要记录各个商 sheaf 的第一 Chern 类，因此有多个 fugacity $q_\omega$（$\omega\in\mathbb Z_N$）。$k_\omega$ 按列染色统计：$\lambda^{(\alpha)}$ 的第 $j$ 列有颜色 $c(\alpha)+j-1\bmod N$；讲者在黑板 01:24:00 画了三个阶梯图说明竖列染色。[t=01:18:03]–[t:01:21:32]
- 这个 $N$ 元组杨图并不是原来模空间上的 $N$ 元组！有一个组合映射 $\pi$ 把它投到原来的 $N$ 元组：第 $\alpha$ 个分拆的转置分拆的第 $j$ 行等于 $\lambda^{(\alpha)}$ 的第 $\alpha+N(j-1)$ 行；即 $\Lambda_j^{(\alpha)t}=\lambda_{\alpha+N(j-1)}^{(\alpha)t}$。这对应从抛物 sheaf 模空间到普通 sheaf 模空间、忘掉抛物结构的投影。[t=01:21:32]–[t:01:26:00]
- 推前关系为 $\pi_*\mu^{\mathrm{orb}}=\mu\cdot S(\vec w)$，其中 $S(\vec w)$ 就是曲面缺陷/无序算符：对给定普通 sheaf，它等于在其抛物结构模空间上积 $1$，并按第一 Chern 类 $k_\omega$ 加权；各 $q_\omega$ 的乘积等于旧 $q$。重新组织为 $Q_\omega$ 后满足 $Q_{\omega+N}=Q\,Q_\omega$，这已经是一段椭圆曲线的开始。[t=01:26:00]–[t:01:28:00]

**关键公式**
染色与荷：
$$
c(\alpha)\in\mathbb Z_N,\qquad
[a_\alpha]=c(\alpha),\quad [\varepsilon_1]=0,\quad [\varepsilon_2]=1,\quad [\varepsilon_3]=0,\quad [\varepsilon_4]=-1,
$$
$$
k_\omega=\sum_{\alpha=1}^{N}\#\left\{(i,j)\in\lambda^{(\alpha)}:c(\alpha)+j-1\equiv \omega\pmod N\right\}.
$$
投影映射（整理者按：对照 ChN §7.11 p.39，黑板 01:32:00 写作 $\Lambda_j^{(\alpha)t}=\lambda_{\alpha+N(j-1)}^{(\alpha)t}$）：
$$
\pi:(\lambda^{(\alpha)})\longmapsto(\Lambda^{(\alpha)}),\qquad
\Lambda_j^{(\alpha)t}=\lambda_{\alpha+N(j-1)}^{(\alpha)t}.
$$
推前关系（整理者按：对照 ChN 式 (7.52) 附近 p.39–40）：
$$
\pi_*\mu^{\mathrm{orb}}=\mu\bigl(a,\tau,\varepsilon_3;\varepsilon_1,\varepsilon_2\bigr)\times S(\vec w),
\qquad
S(\vec w)[(\Lambda^{(\alpha)})]
=\sum_{k_\omega\ge0}\prod_{\omega\in\Gamma}q_\omega^{k_\omega}
\int_{\mathcal M_{(k_\omega)}(\Lambda)}1 .
$$

**留下的东西**
投影 $\pi$ 的纤维有多大？它为什么会出现旗标簇与准映射？

### 第 8 节 纤维、准映射与 KZB 方程；收尾问答（01:25:40–01:38:24，第 132–151 段）

**本节要回答的问题**
$\pi$ 的纤维是什么？为什么会出现准映射与 Gelfand–Zeitlin 三角？本讲最后留下什么结论？

**板书与口述要点**
- $\pi$ 是无穷对一的：每个普通多分拆的原像有无穷多个，但结构很有意思。取 $\alpha=1$：由公式 $\Lambda_j^{(1)t}=\lambda_{1+N(j-1)}^{(1)t}$，对 $j=1$ 得 $\Lambda_1^{(1)t}=\lambda_1^{(1)t}$，知道 $\Lambda$ 就知道 $\lambda^{(1)}$ 的第一列；对 $j=2$ 得第二行/第二列，它可比已知整数大任意多，于是多出一个整数自由度；对 $j=3$ 又有一个受序约束的整数……如此得到 $N-1$ 个整数的三角形结构，是 Gelfand–Zeitlin 三角表的开始。[t=01:29:30]–[t=01:31:40]
- 这些整数实际上是 $\mathbb P^1$（坐标 $z_1$ 配点成为 $\mathbb P^1$）到余旗簇余切丛 $T^*\mathrm{Fl}$ 的准映射的度数。为理解这个三角，可用 $T^*\mathrm{Fl}$ 的箭图簇表示：它是某个向量空间对一族酉群的商的约化；这解释了纤维的大部分，但还有有限部分，来自在 $N$ 个相邻步骤之间插入列的可能性。[t=01:31:40]–[t=01:34:40]
- 讲者说时间到了，抛物 sheaf 的关系留到习题课讨论；但主要论断是：该无序算符（曲面缺陷）的配分函数/期望值是 Knizhnik–Zamolodchikov–Bernard（KZB）方程的解，KZB 方程是量子椭圆 Calogero–Moser 方程的非定常版本，椭圆可积模型的所有本征函数都包含在这里。[t=01:33:45]–[t=01:35:07]
- 收尾问答：有基本 qq-character，也有 $M$ 个基本表示相乘的公式；与 Q-character 的简单乘积不同，这些对象有非平凡的 OPE，prefactor 会涉及秩 $M$ 无挠 sheaf 模空间的测度；Pestun–Kimura 用顶点算符的 OPE（融合过程）解释这些 prefactor，于是可以不算几何只算代数。Y 算符则是顶点算符，相当于自由场的指数。[t=01:35:08]–[t=01:36:30]
- 关于缺陷曲线：讲者说取的是 $z_1$ 曲线（$z_2=0$）；沿曲线趋近 $z_2=0$ 时看到曲率的 $\delta$ 奇性，矩阵 $J$ 沿曲线变化，属于某个余伴随轨道（即旗标簇的商），所以计数的是从 $z_1$ 曲线到该轨道的全纯映射；但本讲不是从这一困难问题出发，而是从组合测度出发。[t=01:36:30]–[t=01:38:24]
- 最后一句：“剩下的问题可以放到习题和讨论课，午饭。”[t=01:38:24]

**关键公式**
无新的独立公式；纤维的三角形结构由投影公式 $\Lambda_j^{(\alpha)t}=\lambda_{\alpha+N(j-1)}^{(\alpha)t}$ 递推给出（见第 7 节）。KZB 方程与准映射的显式公式讲者未写出，本笔记不补〔?〕。

**留下的东西**
抛物 sheaf 与模空间的严格对应、有限纤维片段的计数、KZB 方程的推导都推到习题课/后续。

## 讲者留下的问题与未完成事项

- 明确推到习题课：抛物 sheaf 的关系（黑板 01:36:00 写 “Relation to parabolic sheaves at exercises”），以及曲面缺陷与抛物 sheaf 对应的细节。[t=01:33:45]–[t=01:38:24]
- 没有解释如何从多杨图重建原来的 sheaf；他只说这些杨图枚举新模空间的不动点，投影 $\pi$ 对应忘掉抛物结构。[t=01:21:32]–[t=01:23:00]
- 纤维的完整计数未完成：准映射/Gelfand–Zeitlin 三角解释了“大部分”，但“在 $N$ 个相邻步骤之间插入列的有限片段”只被点名，未给出公式。[t=01:33:45]–[t=01:34:40]
- 基本 qq-character 的乘积、非平凡 OPE 与 Pestun–Kimura 的融合解释只作为收尾问答提及，未展开；$M$ 个基本表示情形的 prefactor 测度也未写出。[t=01:35:08]–[t=01:36:30]
- 讲者自问 $1/\text{等变亏格}$（one over equivariant genus）是否有意义，未回答；又说“也许有意义”。[t=00:22:30]–[t=00:23:20]
- 六维情形下 $x$ 变成环面上平坦联络的选择、没有无穷远、微扰区为 $Q\to0$；更高维与更一般表示（通量）只点到为止。[t=00:18:29]–[t=00:19:38]
- 收尾还留下：$J$ 沿曲线属于余伴随轨道（旗标簇商），数据是全纯映射到该轨道；这是另一起点，与组合测度的等价性未在课上证明。[t=01:36:30]–[t=01:38:24]

## 术语与记号表

| 术语/记号 | 本讲中的含义（附说明） |
| --- | --- |
| 等变亏格（equivariant genus） | 模空间上等变上同调类的推前；昨天讨论的秩 $N$、电荷 $K$ 瞬子模空间生成函数。 |
| 交叉瞬子（crossed instantons） | $\mathbb C^4$ 中两张正交互补复平面上的 sheaf，一张秩 $N$、一张秩 $1$，彼此耦合；用来恢复 $Q_1,\dots,Q_4$ 的对称性。 |
| Y 可观测（Y-observable） | 对多杨图 $\lambda^{(\alpha)}$ 的外/内边界盒子取 $\theta$ 函数比值的函数；椭圆情形是次数 $N$ 线丛的亚纯截面。 |
| content $c_{ab}(\Box)$ | $\varepsilon_a(i-1)+\varepsilon_b(j-1)$，本讲用 $c_{12}$ 定义盒子位置、用 $c_{34}$ 平移 Y 的自变量。 |
| qq-character | 由 $\langle Y\rangle$ 逐级消极点得到的级数；基本情形的期望值全纯，等于 $\prod_{\alpha}\theta(x-A_\alpha)$。 |
| 序算符（order operator） | 多杨图集合上的显函数，期望值直接对测度积分；Y 与 qq-character 都是序算符。 |
| 无序算符（disorder operator） | 给路径积分指定奇性构型的指令；对应四维余维二曲面缺陷。 |
| 曲面缺陷（surface defect） | 沿复曲线 $C\subset S$ 的余维二缺陷，由曲率 $\delta$ 奇性/抛物结构定义；参数含 $B_\beta$ 与 $x$。 |
| 抛物 sheaf / 抛物结构 | 带 filtration $E=E_0\supset\cdots\supset E_N=E(-D)$ 的 sheaf，$D=\{z_2=0\}$。 |
| $\Gamma=\mathbb Z_N$ orbifold | 用 $\tilde z_2^N=z_2$ 的覆盖在 $C$ 上制造缺陷；同时在 framing 空间取正则表示。 |
| 染色荷 $c(\alpha)$ 与 $k_\omega$ | $c(\alpha)$ 给每个颜色赋 $\Gamma$ 的不可约表示标号；$k_\omega$ 统计第 $\omega$ 色列的总长度，是新的第一 Chern 类。 |
| 投影 $\pi$ | $(\lambda^{(\alpha)})\mapsto(\Lambda^{(\alpha)})$，$\Lambda_j^{(\alpha)t}=\lambda_{\alpha+N(j-1)}^{(\alpha)t}$；忘掉抛物结构的组合对应。 |
| 准映射（quasi-map） | 从 $\mathbb P^1$ 到余旗簇余切丛 $T^*\mathrm{Fl}$ 的映射；纤维的 Gelfand–Zeitlin 三角记录其度数。 |
| qqW 代数 | K-理论情形下这些 qq-character 生成的代数；Pestun–Kimura 证明其结构，是 W-代数的量子变形。 |
| KZB 方程 | Knizhnik–Zamolodchikov–Bernard 方程；讲者称其为量子椭圆 Calogero–Moser 方程的非定常版本。 |

## 时间轴

| 时间 | 段号 | 内容 |
| --- | --- | --- |
| 00:00 | 0–7 | 回顾昨天的等变亏格；$Q_1,Q_2,Q_3=e^{\varepsilon_3}$ 的不对称；交叉瞬子恢复民主；局域化→统计模型；提出“好的可观测量的”。 |
| 00:05 | 7–11 | Stas Smirnov 的两类可观测量；序算符是测度上的函数；无序算符修改路径积分；Y/Q 函数与 Y 系统的关系。 |
| 00:10 | 12–16 | 字母 Y 与 Q 的动机；objective 带参数 $X$、随机变量为多杨图；预告“创世记”式合体。 |
| 00:11 | 17–20 | content、Y 定义（板 00:12）；零极点与盒子；取值（有理/K/椭圆）；展开给出 Chern 特征。 |
| 00:16 | 21–26 | 有理展开板 00:16；$N=2^*$ 曲线上的 $W$；椭圆上同调/universal sheaf；Veselov 矩阵的插话；六维情形。 |
| 00:20 | 27–33 | 六维 $x$ 变平坦联络；亚纯性/Chern 多项式；记号 $\varepsilon$ 加性、$Q$ 乘性；开始算 $\langle Y\rangle$ 的极点。 |
| 00:25 | 34–39 | 极点位置与移去盒子；蓝盒子零、红盒子极点；$Q$ 小修正；级数增殖。 |
| 00:30 | 40–47 | 有理/三角极限；content 多项式的简化模型；qq-character 命名与 Frenkel–Reshetikhin；$Q_1,Q_2$ 来源。 |
| 00:35 | 48–54 | 级数收敛；基本 qq-character 公式（板 00:40）；prefactor 为 $\mathrm{Hilb}^k(\mathbb C^2)$ 的 $\varepsilon_3,\varepsilon_4$ 测度。 |
| 00:40 | 55–61 | 公式各项与推前解释；主定理：$\langle\chi\rangle$ 全纯、$\prod_\alpha\theta(x-A_\alpha)$；次数 $N$。 |
| 00:45 | 62–68 | $A_\alpha=a_\alpha+q(\cdots)$；单杨图求和“包办” $N$ 元组；公式来源是交叉瞬子。 |
| 00:50 | 69–76 | 亏格作为 $1$ 的推前；交叉瞬子两张平面；竖直 rank $1$、水平 rank $N$；交叉因子与 Y 对称性。 |
| 00:55 | 77–81 | 积掉竖直理论得 $\chi$；$Q\to1$ 得 Q-character；环面代数；qqW 代数；分子分母四类项。 |
| 01:00 | 82–87 | $\mathbb C^4$ 解释；无序算符与两栈 $M,N$；参数 $B_\beta$、$x$；瞬子数共享。 |
| 01:05 | 88–93 | 中心 $U(1)$；$x$ 是 framing 等变参数；曲面缺陷；Wilson loop 与 Chern–Simons 的无序算符改写。 |
| 01:10 | 94–101 | 余维二缺陷；抛物 sheaf filtration；$z_2=0$；矩阵 $J$ 与旗标；非阿贝尔涡旋。 |
| 01:15 | 102–107 | orbifold 覆盖 $(\tilde z_2)^N=z_2$；$\mathbb C\times\mathbb C/\mathbb Z_N$；沿 $z_2,z_4$ 反向旋转；framing 取正则表示。 |
| 01:20 | 108–113 | $\Gamma$ 表示标号与 $c(\alpha)$；荷表；$[\varepsilon_i]$；投影 $f^\delta$ 选择规则；$k_\omega$ 染色；新 fugacity。 |
| 01:25 | 114–122 | 投影 $\pi$ 与推前公式；$Q_\omega$ 与椭圆曲线；纤维无穷大；Gelfand–Zeitlin 三角。 |
| 01:30 | 123–129 | 准映射 $\mathbb P^1\to T^*\mathrm{Fl}$；箭图簇；有限片段；“时间到了”；KZB 方程。 |
| 01:35 | 130–136 | 收尾问答：基本 qq-character 乘积与非平凡 OPE；Pestun–Kimura 融合；Y 为顶点算符；余伴随轨道与全纯映射；致谢/午饭。 |

## 方法与可信度

- **材料与流程**：完整通读原始 ASR 的 152 段（下标 0–151，末段到 5904 s，与录像 01:38:29 一致）；通看每 240 秒一帧的联络表（25 帧），并核对关键板书帧 00:12、00:16、00:20、00:24、00:40、00:44、00:48、00:56、01:00、01:12、01:16、01:24、01:28、01:32、01:36。写 `fixes.tsv` 61 条（真实 TAB、无表头），实际命中 56 条、共 114 处替换；用 `make_blocks.py ... 240` 得 118 块；`sections.json` 划 10 节（0–16、17–30、31–53、54–68、69–85、86–93、94–107、108–131、132–145、146–151），连续覆盖 0..151；`align.py` 生成 alignment.jsonl；`translate_batches.py --per 11` 生成 11 个 batch 与 PROTOCOL.md。本笔记未自行翻译。
- **伴行讲义的使用**：ChN §7（p.29–40）的 7.7–7.11 节是本讲最直接的对照材料；式 (7.45)–(7.48)、Proposition 7.1/7.2、Remark 7.2 用于补全讲者口述中省掉的系数、prefactor 和推前记号。凡引用讲义处均标「整理者按：对照 ChN §x.y」。B 级可信度来自 ASR + 板书抽帧 + 伴行讲义三方交叉核对；未回放音频。
- **ASR 已知问题**：本讲 ASR 对专名、术语、数学词的误识较多，已纠错的例子包括：Nikrasov→Nekrasov、chromology/chromological→cohomology/cohomological、creature-aware/creature-variant→equivariant、shifts/ship/ships/sheeps→sheaves/sheaf、Yang diagrams→Young diagrams、modular/modulus/moduli place→moduli space、Z-Riputin curve→Seiberg–Witten curve、quad joint orbit→coadjoint orbit、Lipsy curve→elliptic curve、elliptical geomotor equation→elliptic Calogero–Moser equation、Knižnik-Zamaločíkov-Bernard→Knizhnik–Zamolodchikov–Bernard、Frankel and Rishitikhin→Frenkel and Reshetikhin、Peston→Pestun、Chen-Simons→Chern–Simons、Mirnov→Smirnov、QQ character→qq-character、QTW/QQW→qqW、absorbable→observable；另把多处 “the/my/that shift” 按 sheaf 修正，把 “covariant rigid/integrals” 修正为 “compact rigid/equivariant integrals”。
- **未决或保留的疑点**：
  - ASR 中反复出现的 “Krich-Virginus / Krisch-Varginas / Kirchhoff-Virginius” 指某个局域化 prefactor 规则，未能可靠还原人名，故 `fixes.tsv` 未改，正文只称“局域化公式/局域化 prefactor”〔?〕。
  - 讲者在 orbifold 处口述“只商 $\mathbb C$ 不商 $\mathbb C\times\mathbb C$”与黑板 $\mathbb C\times\mathbb C/\mathbb Z_N$ 及 ChN 的覆盖描述不一致；本笔记按板书/ChN 处理并标注〔?〕。
  - $N=2^*$ 中 $W$ 的比值表达式、$Y$ 在有理情形的展开系数、$\chi$ 公式中 $a_\Box,l_\Box$ 的定义，ASR 都不完整；分别按 ChN 补全或标〔?〕。
  - 板书分辨率只有 426×240（480p 录像），部分 $\theta$ 函数上下标和 $q$ 的位置无法逐字辨认；本笔记公式以 ChN 校正，并与 ASR 口述描述交叉核对。
  - 讲者反复提到的“恢复民主”、两张正交栈的图示（01:00:00 板）是直观图像；交叉瞬子的严格有限维模空间模型在 ChN §7.10 也只有简述，本笔记不把它当成已证定理。
- **完成度**：本笔记约 **7033** 个汉字（满足 ≥2500 汉字要求）；ASR 段 152；blocks 118；sections.json 10 节（正文合并为 8 个主题小节）；batch 11；fixes 61 条 / 114 处替换。
