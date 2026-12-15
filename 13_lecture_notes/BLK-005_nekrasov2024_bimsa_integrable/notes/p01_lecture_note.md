# 第 1 讲：规范理论与可积多体系统——从 Calogero–Moser 到二维 Yang–Mills

| 项目 | 内容 |
| --- | --- |
| 讲者 | Nikita Nekrasov |
| 课程 | *Integrable Many-Body Systems and Gauge Theories*（5 讲） |
| 讲次 | 1/5 |
| 日期 | 2024-06-30 |
| 时长 | 01:40:02 |
| 录像 | Bilibili BV1WS421R7ET |
| 活动 | BIMSA BMPSW-2024 黑板讲座（Beijing Summer Workshop in Mathematics and Mathematical Physics 2024） |
| 地点 | A6-101 |
| 整理依据 | 原始 ASR（149 段）、每 240 秒一帧的联络表、定点抽取的板书帧、Chaban–Nekrasov 伴行讲义（arXiv:2512.23099v2，下称 ChN） |

## 导读

本讲要回答的问题是：一个规范理论，为什么、以及在什么意义上，会“等于”一个可积多体系统？Nekrasov 在开场就把答案分成两条路线：**直接联系**（direct relation），即规范理论的拉格朗日量经约束消元后，在适当变量下“肉眼可见”地就是一个多体系统，两边共享同一个 Planck 常数 $\hbar$；以及**间接联系**（indirect relation），即量子规范理论的关联函数服从某个可积系统（经典或量子）的方程，此时两边 $\hbar$ 的含义不同。本讲几乎全部时间都花在直接联系的最简单例子——有理 Calogero–Moser 系统与二维 Yang–Mills 理论上，并把“Lax 表示”作为可积系统可能来自规范理论的最重要线索。

**核心结论（整理者判断，约 200 字）：** 本讲的主线是“直接对应”：$U(N)$ 规范理论的大相空间经矩映射零水平集作辛商，Calogero–Moser 的 Lax 矩阵与哈密顿量便从约束方程中直接出现；加入 $A_t$ 后，同一系统成为时间方向上的最小规范理论；把 $u(N)$ 换成环代数的中心扩张，并把 $[P,X]$ 换成协变导数，二维 Yang–Mills 的 Gauss 定律就给出 Sutherland 模型。另一条“间接对应”让规范理论关联函数服从可积系统方程，两边量子化参数含义不同，留待后三讲。

## 论证线

1. 规范理论与可积系统有两条联系：直接对应的两边共享同一个 $\hbar$，间接对应则把一边的量子问题翻译成另一边的经典/量子方程，并由此联系不同的规范理论。[t=00:04:32]
2. 有理 Calogero–Moser 系统由 $N$ 个一维非相对论粒子组成，排斥势去掉对角线；其运动方程打包成 Lax 方程，$L$ 的特征值就是渐近动量，$\operatorname{Tr}L^k$ 给出运动积分。[t=00:16:10]
3. 用 Olshanetsky–Perelomov 的投影方法，把 $T^*(u(N)\times\mathbb{R}^N)$ 上自由运动按 $U(N)$ 作用作辛商，就能得到 Calogero–Moser 系统；关键是矩映射与辛商。[t=00:21:28]
4. 矩映射经计算为 $[P,X]$ 加秩一项 $z\otimes z^\dagger$ 再减中心常数；固定规范 $X=\operatorname{diag}(x_i)$、$z_i=\sqrt{\nu}$ 后，$\mu=0$ 直接给出 Lax 矩阵 $P_{ij}=p_i\delta_{ij}+(1-\delta_{ij})i\nu/(x_i-x_j)$。[t=00:44:15]
5. 加入拉格朗日乘子 $A_t$ 后，约束 $\mu=0$ 成为规范约束，$A_t$ 按联络的仿射变换律变化；于是可积多体系统就是“时空只有时间”的一维规范理论。[t=00:56:14]
6. 若把 $X,P$ 也看成规范场分量，就得到推广表：从有理/三角/椭圆 Calogero–Moser 到 Ruijsenaars–Schneider 系统，对应二维 Yang–Mills、三维 Chern–Simons 及混合拓扑-全纯理论。[t=01:04:36]
7. 为看见额外维度，把 $u(N)$ 提升为环代数的中心扩张，$[P,X]$ 变成电场 $E$ 的协变导数，$z z^\dagger$ 项变成 $x=0$ 处的 $\delta$ 函数源；约化方程正是二维 Yang–Mills 的 Gauss 定律。[t=01:12:15]
8. 用 Floquet–Lyapunov 理论把 $A_x$ 规范到常数对角形式，其障碍是和乐；剩余周期规范变换给出仿射 Weyl 群，解 Gauss 定律并计算电场平方的积分即得 Sutherland 哈密顿量。[t=01:22:16]

## 主题小节

### 第 1 节 开场：规范理论与可积多体系统的直接与间接对应（00:00–12:26，第 0–17 段）

**本节要回答的问题**
这门课讨论什么？规范理论与可积多体系统之间可以有哪几种“对应”，为什么值得研究？

**板书与口述要点**
- 黑板标题为 “GAUGE THEORIES and MANY-BODY SYSTEMS”。[t=00:04:00]
- 规范理论对物理学家重要，是因为它描述已知的基本粒子相互作用；对数学家重要，是因为由规范理论激发出的偏微分方程解空间、模空间、交截数、枚举几何、四维流形不变量、纽结不变量与范畴化，推动了拓扑与微分拓扑的发展。[t=00:02:53]
- 讲者把“对偶”视为数学中古老而多 incarnation 的观念：从 Fourier 变换、Legendre 变换一直到 Langlands 对偶；本课程讲的是其中较简单的一个版本。[t=00:05:04]（“Legendre”按 ChN §1 的措辞校正；板书与 ASR 中该词被听成 “genre”。）
- 两种联系：
  - **① 直接联系**：板书 “GAUGE THEORY IS EQUIVALENT TO AN INTEGRABLE SYSTEM”，并写 $\hbar_G=\hbar_I$。意思是规范理论拉格朗日量中的约束在合适变量下直接变成多体动力学，经典层面等价，量化后仍由同一个 $\hbar$ 对应。[t=00:05:30]
  - **② 间接联系**：量子规范理论的关联函数服从某个可积系统的经典或量子方程；此时“规范理论的 $\hbar$”与“可积系统的 $\hbar$”含义不同，因此可以把一个难问题换成另一个系统里较易的问题，也由此联系两个不同的规范理论。[t=00:06:58]
- 讲者提到刚下飞机收到同事邮件说相关主题已在习题课讲过（人名 ASR 作 “Parshasingov”〔?〕），于是决定多讲例子与 Lax 表示这类具体内容。[t=00:10:17]
- 今日目标：给出一批可积系统的例子，并介绍 Lax 表示；Lax 表示往往是可积系统与规范理论有联系的“最好提示”。他最喜欢的是 Calogero–Moser 家族。[t=00:11:31]

**关键公式**
本段没有独立公式。可确认的只有两条对应的口号，以及板书上的 $\hbar_G=\hbar_I$（[t=00:08:04] 附近，见联络表 08:00 帧）。

**留下的东西**
“直接/间接”二分是整门课的骨架；本讲只做直接联系的最简单例子。间接联系与高维时空要到最后三讲才展开。

### 第 2 节 Calogero–Moser 系统、Lax 对与运动积分（12:26–21:28，第 18–29 段）

**本节要回答的问题**
什么是有理 Calogero–Moser 系统？为什么说它可积？Lax 矩阵是什么？

**板书与口述要点**
- 系统描述 $N$ 个在一维直线上运动的粒子，坐标 $x_1,\dots,x_N$，非相对论，动量二次型；粒子不可区分，位形空间要去掉对角线并对 $S_N$ 取商。[t=00:12:26]
- 势能在 $\nu$ 为实数时是排斥的，因此有限能量的位形不会让粒子相撞或重叠，这正是删去对角线的物理理由。[t=00:15:25]
- 相空间是 $T^*(\mathbb{R}^N\setminus\Delta)/S_N$，$S_N$ 同时作用在坐标与动量上；哈密顿量含参数 $\nu^2$。[t=00:14:11]
- 运动方程可写成一个矩阵方程：$L$ 是 $N\times N$ Hermitian 矩阵，对角元为动量、非对角元为 $\nu/(x_i-x_j)$ 乘以 $i$；存在矩阵 $A$ 使 $\dot L=[L,A]$（找 $A$ 是留给学生的练习）。[t=00:16:10]
- 于是 $L$ 的特征值保持不变；当 $t\to\pm\infty$ 时排斥粒子彼此远离，非对角项可忽略，特征值趋于渐近动量 $p_i^\pm$。[t=00:18:41]
- 取 $L$ 的幂的迹得到动量的多项式、坐标的有理函数，这些都是运动积分；$H_1$ 是总动量，$H_2$ 就是哈密顿量。[t=00:20:44]

**关键公式**
板书给出（[t=00:16:00]、[t=00:20:00]）：
$$
H=\sum_{i=1}^N \frac12 p_i^2+\frac12\nu^2\sum_{i<j}\frac{1}{(x_i-x_j)^2},
\qquad
L_{ij}=p_i\delta_{ij}+(1-\delta_{ij})\frac{i\nu}{x_i-x_j},
\qquad
\dot L=[L,A].
$$
（整理者按：对照 ChN §2.1 定义 2.1 与 §2.2 式 (2.3)、(2.5)；ChN 把 Lax 方程写成 $\dot L=[A,L]$，与黑板上的 $[L,A]$ 差一个整体符号，取决于 $A$ 的定义。显式 $A_{ij}=(1-\delta_{ij})i\nu/(x_i-x_j)^2-\delta_{ij}\sum_{k\ne i}i\nu/(x_i-x_k)^2$ 见 ChN 式 (2.4)，讲者只口述存在性。）
$$
H_k=\frac1k\operatorname{Tr}L^k,\qquad H_1=P,\ H_2=H.
$$
（整理者按：对照 ChN §2.2 式 (2.7) 附近的定义与注 2.1；ASR 只口述“取幂、取迹得到多项式不变量”。）

**留下的东西**
$L$ 的引入把可积性归约为等谱流；但 $H_k$ 之间为何 Poisson 对易尚未证明。讲者说这将在后面的“更大但更简单”的系统中得到解释。

### 第 3 节 投影方法：大相空间、$U(N)$ 作用与矩映射（21:28–35:04，第 30–49 段）

**本节要回答的问题**
Calogero–Moser 的“看似非平凡”运动，能否看作更大相空间中一个自由运动的投影？需要什么几何机器？

**板书与口述要点**
- 这称为 Olshanetsky–Perelomov 投影方法：表面复杂的演化其实是大相空间中简单运动的投影。[t=00:22:08]
- 大相空间取 $T^*(u(N)\times\mathbb{R}^N)$：$X,P$ 为 $N\times N$ Hermitian 矩阵（严格说坐标可写成 $iX,iP$），$z\in\mathbb{C}^N$；标准辛结构 $\omega=\operatorname{Tr}dP\wedge dX+dz^\dagger\wedge dz$（因子 $i$ 取决于坐标选择）。[t=00:24:00]
- 上面的动力学极其简单：哈密顿量为 $\kappa_k=\frac1k\operatorname{Tr}P^k$；在 $\kappa_2$ 生成的流下，$X$ 作匀速平移、$P$ 与 $z$ 不变。[t=00:26:38]
- 再引入 $U(N)$ 对称性：$g$ 同时共轭 $P,X$ 并旋转 $z$。这个作用保持辛形式与哈密顿量；于是可以取辛商“大相空间 / $U(N)$”。[t=00:28:08]
- 直观例子：三维空间中自由粒子在 $SO(3)$ 下的商；轨道收缩后只剩径向坐标，径向运动看起来受到离心（排斥）势的作用。这就是“旋转桌”上观察简单运动的类比。[t=00:32:09]
- 普通商把轨道压成一点，但辛流形的普通商不再是辛流形；补救办法是矩映射（moment map）。讲者插话说，与 Pasha Wiegmann 讨论后确认英文应叫 “momentum map”，而法语原词 “moment” 来自角动量，容易误译。[t=00:34:36]
- 矩映射 $\mu:M\to\mathfrak{g}^*$ 把对称性的所有生成哈密顿量收集起来；对 $U(N)$ 作用，需要先算无穷小变换再找生成元。矩映射只在差一个常数的意义下确定；要求等变性（$\{H_{\xi_1},H_{\xi_2}\}=H_{[\xi_1,\xi_2]}$）可固定大部分常数，但若群有中心，仍可加中心项。这里 $U(N)$ 有 $U(1)$ 中心，故可平移一个常数 $\nu$。[t=00:42:32]

**关键公式**
$$
P_L=T^*\bigl(u(N)\times\mathbb{R}^N\bigr),\quad
G=U(N),\quad
g(P,X,z)=\bigl(g^{-1}Pg,\ g^{-1}Xg,\ g^{-1}z\bigr),
$$
$$
\kappa_k=\frac1k\operatorname{Tr}P^k,\qquad
H_\xi(x)=\langle\mu(x),\xi\rangle,\qquad
\{H_{\xi_1},H_{\xi_2}\}=H_{[\xi_1,\xi_2]}.
$$
（整理者按：对照 ChN §2.3 定义 2.2、§2.4 式 (2.9)–(2.10)、(2.12)；黑板 [t=00:24:00] 写有 $X=X^\dagger$、$P=P^\dagger$、$\omega=\operatorname{Tr}dP\wedge dX+\cdots$ 与 $\mu:P_L\to\operatorname{Lie}(G)^*$。）

**留下的东西**
矩映射尚未显式计算；“中心常数”如何进入约束也还没落地。下一节把这些全部算出来。

### 第 4 节 矩映射的计算、辛商与 Calogero–Moser 哈密顿量（35:04–51:51，第 50–75 段）

**本节要回答的问题**
对上述 $U(N)$ 作用，矩映射具体是什么？辛商如何具体求解？解出的是什么系统？

**板书与口述要点**
- 对 $\xi\in\operatorname{Lie}(U(N))$，无穷小向量场为 $V_\xi(P,X,z)=([P,\xi],[X,\xi],-\xi z)$（符号取决于共轭约定）；因此生成函数 $H_\xi=\operatorname{Tr}\xi([P,X]+z\otimes z^\dagger)$，矩映射含 $[P,X]$ 与秩一矩阵 $z\otimes z^\dagger$ 两部分。[t=00:40:01]
- 讲者现场发现并纠正了一个 Hermitian/反 Hermitian 的符号错误（“I made a mistake... there is an $i$ somewhere missing”）。[t=00:43:34]
- 矩映射的常数自由度由等变性限制；$U(N)$ 的中心允许一个形如 $\nu\mathbf{1}_N$ 的平移，于是可写成 $\mu(P,X,z)=[P,X]+i(z\otimes z^\dagger-\nu\mathbf{1}_N)$（符号与因子 $i$ 按约定）。[t=00:45:34]
- 辛商：取 $\mu^{-1}(0)$ 再除以 $G$；当 $\nu>0$ 时零是正则值，得到流形。由每个 $U(N)$ 轨道可共轭使 $X$ 对角，剩余对称性是 $U(1)^N$ 与置换；再用相位把 $z_i$ 化为正实数 $\sqrt{\nu}$。[t=00:48:03]
- 解 $\mu=0$：$i=j$ 时方程迫使 $|z_i|^2=\nu$；$i\ne j$ 时 $(x_i-x_j)P_{ij}=\cdots$ 给出 $P_{ij}=p_i\delta_{ij}+(1-\delta_{ij})i\nu/(x_i-x_j)$，其中对角元 $p_i$ 由 $\mu=0$ 的 $i=j$ 分量无法确定，作为自由坐标保留。[t=00:50:47]
- 约化后的相空间就是 $T^*\{(x_1<\cdots<x_N)\}$，辛形式为 $\sum_i dp_i\wedge dx_i$，哈密顿量是 $\frac1k\operatorname{Tr}P^k$，$L=P$ 正是上一节的 Lax 矩阵。大空间中的自由流在商空间里变成非线性流：必须同时作一个随时间变化的补偿变换，才能让 $X$ 始终保持对角；这个补偿变换就是 $A$（$A=-g^{-1}\dot g$）。[t=00:51:51]
- 于是有理 Calogero–Moser 被完整恢复；$H_k$ 的 Poisson 对易也随约化得到解释（ChN §2.6 注 2.6）。

**关键公式**
$$
V_\xi(P,X,z)=\bigl([P,\xi],[X,\xi],-\xi z\bigr),\qquad
H_\xi=\operatorname{Tr}\xi\bigl([P,X]+z\otimes z^\dagger\bigr),
$$
$$
\mu(P,X,z)=[P,X]+i\bigl(z\otimes z^\dagger-\nu\mathbf{1}_N\bigr),
\qquad
\mu=0:\ [P,X]=i\bigl(\nu\mathbf{1}_N-z\otimes z^\dagger\bigr),
$$
$$
P_{ij}=p_i\delta_{ij}+(1-\delta_{ij})\frac{i\nu}{x_i-x_j},\qquad
z_i=\sqrt{\nu}\in\mathbb{R}_{>0}.
$$
（整理者按：对照 ChN §2.4 式 (2.13)–(2.14) 与 §2.6 问题 2、式 (2.15)。板书 [t=00:44:00] 写 $\mu(P,X,z)=[P,X]+(z\otimes z^\dagger-\nu\mathbf{1}_N)$，[t=00:56:00] 写 $\mu=0$ 为 $[P,X]=\sqrt{-1}(\nu\mathbf{1}_N-z\otimes z^\dagger)$；讲者同时口述“符号可能差一个 $i$”，故具体因子以 ChN 为准，结构不变。）

**留下的东西**
经典约化已经闭合，但“为什么这是规范理论”还没有说清。下一节把 $\mu=0$ 升格为 Gauss 型约束，引入 $A_t$。

### 第 5 节 一维规范理论、拉格朗日形式与推广表（51:51–70:19，第 76–101 段）

**本节要回答的问题**
约化中的 $A$ 和 $A_t$ 是什么？为什么说多体系统本身就是规范理论？往高维走会得到哪些模型？

**板书与口述要点**
- 一阶拉格朗日量由辛形式与哈密顿量写出：$L\sim \operatorname{Tr}(P\dot X)+iz^\dagger\dot z-\frac12\operatorname{Tr}P^2$。它只具有“把解映到解”的对称性；要把它变成规范对称、减少自由度，需引入拉格朗日乘子 $A_t$（传统上记为 $A_t\mu$，更规范地可写 $\mu A_t$）。[t=00:56:14]
- $A_t$ 是取值在 $\mathfrak{g}$ 中的时间方向 1-形式，即“时间上的联络”；它按 $iA_t\mapsto g^{-1}iA_t g-g^{-1}\dot g$ 变换。这里 $\dot g$ 项正来自 $\operatorname{Tr}(P\dot X)$ 在 $g(t)$ 下的修正，这解释了规范场仿射变换律的经典起源。[t=00:57:26]
- 因此作用量是“时间依赖的 $(P,X,z)$ 场”与“取值于群的一形式 $A_t$”的泛函；加上 $\operatorname{Tr}(\mu A_t)dt$ 后，即使 $g$ 依赖时间也规范不变。$A_t$ 是平凡 $G$-丛在时间轴上的联络。[t=00:58:43]
- 讲者的评论：多体系统其实是“最简单的一维规范理论”，时空只有时间、没有空间；但 $P,X$ 是矩阵、带度量结构，这提示它们可能也是某个更高维规范场的分量 $A_x=X,\ A_y=P$。[t=01:00:49]
- 这个猜测的答案是肯定的：由此得到一串推广与变形：
  - 有理 CM、三角 CM（即 Sutherland），以及椭圆 CM；
  - 相对论性有理 Ruijsenaars–Schneider（RS）、三角 RS、椭圆 RS；
  - 谱系图上的箭头对应“揭示额外的空间维度”，不同模型对应不同时空维数的规范理论：2d Yang–Mills、3d Chern–Simons、混合拓扑-全纯 2d Yang–Mills、4d 混合拓扑-全纯 Chern–Simons。[t=01:04:36]
- 三角 CM 的粒子生活在圆上，$x$ 周期为 $2\pi$；置换群被提升为仿射 Weyl 群（除置换外还有周期平移）。[t=01:07:16]
- 讲者说表示论是背后的故事，但今天先讲经典力学；量子化、把 $P$ 换成 $\partial_x$ 等留到后面。[t=01:09:10]
- 另有一条老构造：Kazhdan–Kostant–Sternberg（KKS）投影方法，把大相空间中的 Lie 代数 $u(N)$ 换成群再重复整个故事；但这不是看见额外维度的方法。要看额外维度，需把一切提升到环空间。[t=01:11:41]

**关键公式**
$$
S=\int\left[\operatorname{Tr}(P\,dX)+iz^\dagger dz-\frac12\operatorname{Tr}P^2\,dt+\operatorname{Tr}\bigl(\mu(P,X,z)A_t\bigr)dt\right],
\qquad
iA_t\mapsto g^{-1}iA_t g-g^{-1}\dot g.
$$
（整理者按：对照 ChN §3.1 式 (3.1) 与练习 3.1；板书 [t=00:56:00] 写有 $iz^\dagger\dot z-\frac12\operatorname{Tr}P^2+A_t$ 部分，[t=00:55:00] 写 “$A_t\mapsto g^{-1}A_t g+g^{-1}\dot g$”，差一个 $i$ 是坐标约定。）
$$
H^{\text{tCM}}=\sum_{i=1}^N\frac12 p_i^2+\frac12\nu^2\sum_{i<j}\frac{1}{\sin^2\!\bigl((x_i-x_j)/2\bigr)}
$$
（板书 [t=01:08:00]；整理者按：对照 ChN §3.4 练习 3.3，ChN 用周期 $2\pi$ 坐标写为 $\sum_i p_i^2/2+\frac{\nu^2}{4}\sum_{i<j}1/\sin^2\bigl(\pi(x_i-x_j)\bigr)$，二者在坐标缩放后一致。）

**留下的东西**
推广表的下半部分（椭圆 CM/RS 与高维规范理论的对应）讲者明确说是“猜测、尚未探索的领域”；RS 谱系的确切规范理论配对部分箭头被讲者身体遮挡、板书未逐项读清〔?〕，本笔记按口述顺序与 ChN §3.4 的清单互校。表示论、量子化也尚未开始。

### 第 6 节 环代数、K-联络与高斯定律（70:19–82:16，第 102–119 段）

**本节要回答的问题**
如何把有限维的矩映射构造提升到环空间，从而让额外维度显形？$[P,X]$ 和 $z\otimes z^\dagger$ 分别变成什么？

**板书与口述要点**
- 先回顾规范变换的起源：$P\dot X$ 项在 $g(t)$ 下产生 $\mu$ 与 $\dot g$ 的修正，这就是联络仿射变换律“非齐次项”的经典来源。[t=01:11:02]
- 把 $u(N)$ 提升为 $u(N)$ 的环代数（取值于 $S^1$ 的 $u(N)$-值函数），并取中心扩张（仿射/Kac–Moody 型）：
  $$\bigl[(E_1,c_1),(E_2,c_2)\bigr]=\Bigl([E_1,E_2],\ \int_{S^1}\operatorname{Tr}E_1\partial_X E_2\Bigr),$$
  中心项 $c_1,c_2$ 从对易子中消失，代之以闭链上的积分；验证 Jacobi 恒等式是给学生的练习。[t=01:13:52]
- 对偶空间由带一阶微分算子的数据组成：
  $$\widehat{u(N)}^{*}\ni\bigl(E(X),c,k\partial_X+A_X\bigr),\qquad k,c\in\mathbb{R},\quad E,A_X\ \text{为}\ S^1\ \text{上的}\ u(N)\text{-值函数}.$$
  这类一阶算子也称 $\lambda$-联络，讲者称之为 $K$-联络（因为出现 $k$）；配对为 $\int_{S^1}\operatorname{Tr}(E A_X)\,dX+kc$。[t=01:15:17]
- 余伴随作用到群层面：对 $E$ 逐点共轭，对 $A$ 作规范变换；$k$ 不变，$c$ 按可计算的方式变化（板书未写具体变换）。[t=01:16:25]
- 对应关系：$P$ 的类比是 $E$，$X$ 的类比是 $A_X$。于是 $[P,X]$ 提升为电场的协变导数 $D_XE=\partial_XE+[A_X,E]$（讲者口误说成 “square derivative”，按上下文与板书应为 covariant derivative）；$z\otimes z^\dagger-\nu\mathbf{1}_N$ 这一项则变成 $x=0$ 处的 $\delta$ 函数源，因为 $z$ 仍只取单个常数向量、不是场。[t=01:18:02]
- 于是约束为（板书标 “Gauss law”）：
  $$\mu=D_XE+\delta(X)\bigl(\nu\mathbf{1}_N-z\otimes z^\dagger\bigr)=0$$
  （符号按约定）；协变导数 $D_XE$ 就是非 Abel 的一维电场散度，即一维 Gauss 定律。[t=01:20:29]
- 为什么 $z$ 不像 $A$ 那样变成场？类比有限维情形：固定 $X$ 对角后还剩 $U(1)^N$ 对角规范对称，需要一个 $\mathbb{C}^N$ 向量吸收它；无限维情形中 $A_X$ 可规范到常数对角，剩余对称性仍是 $U(1)^N$，所以只需一个常数向量 $z$。[t=01:21:02]

**关键公式**
$$
\bigl[(E_1,c_1),(E_2,c_2)\bigr]
=\Bigl([E_1,E_2],\ \int_{S^1}\operatorname{Tr}E_1\partial_X E_2\Bigr),
\qquad
\widehat{u(N)}^{*}\ni\bigl(E(X),c,k\partial_X+A_X\bigr),
$$
$$
D_XE=\partial_XE+[A_X,E],\qquad
\mu=D_XE+\delta(X)\bigl(\nu\mathbf{1}_N-z\otimes z^\dagger\bigr)=0,
\qquad
H=\int_{S^1}\operatorname{Tr}E^2\,dX\ \ (\text{归一化按约定}).
$$
（整理者按：前两式见板书 [t=01:16:00]；$D_XE$ 与 Gauss 定律见板书 [t=01:32:00] 及口述 [t=01:18:34]、[t=01:20:29]；电场平方积分见 ChN §3.3 与板书末栏。讲者明说“从 $[P,X]$ 到 $D_XE$ 这一步并不很有动机，但我先这么做”，这是一个值得注意的讲解缺口。）

**留下的东西**
方程已写出，但还没有求解；要先确定 $A_X$ 的规范标准形，这需要和乐与 Floquet–Lyapunov 理论。

### 第 7 节 和乐、Floquet–Lyapunov 与 Sutherland 哈密顿量（82:16–91:49，第 120–134 段）

**本节要回答的问题**
环上的 $A_x$ 能否规范到零？若不能，障碍是什么？标准形是什么？最后得到什么哈密顿量？

**板书与口述要点**
- 规范变换为 $A_x(x)\mapsto g^{-1}(x)A_x(x)g(x)+g^{-1}(x)\partial_x g(x)$，$g:S^1\to U(N)$ 周期。[t=01:24:00]
- 想“杀掉”$A_x$ 等价于解 $\partial_xg=A_xg$；这是一阶常微分方程，给定初值有路径排序指数（Dyson 级数）解 $g(x)=\mathcal{P}\exp\int_0^x A_x$。但在圆上绕一圈后，$g(2\pi)$ 未必等于 $g(0)$；其差异就是和乐（单值性），也是杀掉 $A_x$ 的障碍。[t=01:25:40]
- 不能完全杀掉 $A_x$，但可用 Floquet–Lyapunov 理论把每个 $A_x$ 规范到常数对角矩阵 $\operatorname{diag}(x_1,\dots,x_N)$；和乐矩阵 $M$ 的特征值正是 $e^{2\pi i x_i}$。[t=01:26:55]
- 剩余规范变换分两类：
  1. 常数对角相位变换 $g=\operatorname{diag}(e^{i\theta_1},\dots,e^{i\theta_N})$，它不改变 $A$，用来把 $z_i$ 化为正实数；
  2. 周期性对角变换 $g(x)=\operatorname{diag}(e^{2\pi i n_i x})$（$x\in[0,2\pi]$，周期性迫使 $n_i\in\mathbb{Z}$），它把 $x_i$ 平移整数倍。这与置换一起构成仿射 Weyl 群 $S_N\ltimes\mathbb{Z}^N$。[t=01:29:10]
- 因此 $z$ 只是一个常数 $\mathbb{C}^N$ 向量，其矩映射项变成 $\delta(X)(\nu\mathbf{1}_N-z\otimes z^\dagger)$；把 Gauss 定律解出 $E$ 并计算 $\int\operatorname{Tr}E^2$，即得 Sutherland 哈密顿量。[t=01:30:40]
- 讲者总结：在几个例子里已经展示，如何直接看到一个简单规范理论等价于一个经典相互作用粒子系统。[t=01:31:49]

**关键公式**
$$
A_x\mapsto g^{-1}A_x g+g^{-1}\partial_x g,\qquad
g(x)=\mathcal{P}\exp\int_0^x A_x,\qquad
\operatorname{hol}(A_x)\ \text{的特征值}=e^{2\pi i x_i},
$$
$$
g=\operatorname{diag}(e^{2\pi i n_i x})\in\operatorname{Aff}(W),\qquad
(x_1,\dots,x_N)\mapsto(x_1+n_1,\dots,x_N+n_N),
\qquad
H_2=\sum_i\frac12p_i^2+\frac12\nu^2\sum_{i<j}\frac{1}{\sin^2\bigl((x_i-x_j)/2\bigr)}.
$$
（整理者按：对照 ChN §3.4 关于仿射 Weyl 群 $S_N\ltimes\mathbb{Z}^N$、Floquet–Lyapunov 定理与练习 3.3。ChN 还给出 Gauss 定律解
$E_{ij}(x)=p_i\delta_{ij}$（$i=j$），$E_{ij}(x)=\dfrac{i\nu\,e^{-\pi i(x_i-x_j)}}{2\sin(\pi(x_i-x_j))}e^{i(x_i-x_j)x}$（$i\ne j$），见 ChN 练习 3.2；此处仅作对照，不冒充板书。讲者没有在黑板完整写出该解，只说“解矩映射方程并计算哈密顿量”。）

**留下的东西**
经典直接对应到此闭合；但解 $E(x)$ 的显式公式、量化与表示论、以及多条 Wilson 线的情形未展开。下一节回答听众关于严格性、Wilson 线与后续课程的提问。

### 第 8 节 总结与问答：二维 Yang–Mills、Wilson 线与后续课程（91:49–99:58，第 135–148 段）

**本节要回答的问题**
这套推导是否严格？$\delta$ 函数源代表什么？二维规范理论为什么可解？后面几讲要做什么？

**板书与口述要点**
- 下一步计划：讨论二维 Yang–Mills 在光滑流形（柱面、裤子面）上的情形；推广到“forms”上的规范理论，得到大量可积系统。讲者说 “forms” 是别人塞给他的词，他自己称这些带角、带交汇的图形为 **origami**（折纸）。[t=01:32:22]
- 有人问推导是否只是启发式。讲者答：完全严格；有两条理解方式：
  1. 把有限维代数到 Kac–Moody 代数的分析逐字推广；
  2. 从标准 Yang–Mills 作用量出发，在源存在下作 Legendre 变换到 Hamiltonian 形式；$\delta$ 函数对应某个表示中的一条 Wilson 线，这正是二维 Yang–Mills 中单条 Wilson 线下的 Gauss 定律分析。[t=01:34:17]
- 讲者强调二维 Yang–Mills 没有传播自由度；所谓二维规范理论其实等价于一维系统。粒子的坐标正是动力学规范场绕圆的和乐的特征值。表中其他例子也类似：没有局部自由度，只有全局自由度；放在不同时空流形上就得到非平凡的经典/量子力学系统。[t=01:35:48]
- 最后三讲将讨论更精细的可积系统—规范理论关系：规范理论活在更高维时空，有局部自由度，但会出现一个新算符，其同调（homology）是某个有限维系统的态空间；这就是“间接联系”。[t=01:36:52]
- 关于 Wilson 线：它可想象为很重的带电粒子（如顶夸克）沿经典轨迹运动；轻夸克无法被定域，而重粒子可以定域在空间一点，所以 $z,z^\dagger$ 只生活在 $x=0$。若对所有 Wilson 线求和、让它们有动力学，就会得到带带电梯度的理论，例如二维 QCD（Yang–Mills 加带电物质）；该理论本身不可解，但可按每个扇区中的粒子数展开，至少可用某类可积系统或其推广来近似。[t=01:37:22]
- 讲者以“time is up, see you in the afternoon”结束并致谢。[t=01:39:40]

**关键公式**
本段没有新公式。板书保留着 Gauss 定律与 $\delta$ 函数源，并画了一条带 Wilson 线的裤状/管状图形，旁边写 “Wilson line”“Origami → lots of integrable systems”（[t=01:36:00]）。

**留下的东西**
- 明天：多条 Wilson 线、交汇点与更一般图形；
- 后三讲：高维时空、局部自由度、新算符的同调与间接对应；
- 二维 QCD 的粒子数展开是否就是可积系统、如何推广，讲者只给出方向，未在本讲定论。

## 讲者留下的问题/未完成事项

1. **椭圆与相对论版本的对应仍在“猜测/未探索”地带。** 讲者在列出推广表后说板书下方是 conjectures、still unexplored territory，自己“已经没有黑板空间了”。[t=01:05:43]
2. **表示论与量子化尚未开始。** 讲者明说今天的说法都属于经典力学；表示论通常与量子系统相关，把 $P$ 换成 $\partial_x$、寻找本征函数是以后的事。[t=01:09:10]
3. **从 $[P,X]$ 到 $D_XE$ 的一步“并不很有动机”。** 讲者自己指出这一步是“先这么干”，缺少从有限维到环代数的自然性论证。[t=01:18:34]
4. **Gauss 定律解的显式公式与系数归一化未在板书完整给出。** 板书只到方程与 $\int\operatorname{Tr}E^2$；具体 $E_{ij}(x)$ 见 ChN 练习 3.2，讲者要求“解出来再算哈密顿量”。
5. **仿射 Weyl 群与 $z$ 向量的角色需要更系统的解释。** 讲者临时说“抱歉，我忘了解释这个”，随后补充了 $U(1)^N$ 剩余对称性与 $z$ 的关系。[t=01:29:53]
6. **多条 Wilson 线、交汇与更一般图形。** 留给第二天及后续讲座；二维 QCD 的粒子数展开与可积性也只是展望。[t=01:38:40]
7. **留给学生的练习（口述）**：找 Lax 矩阵 $A$、验证 $U(N)$ 作用保持辛形式、验证矩映射等变性、验证环代数 Jacobi 恒等式、完成规范变换下 $A_t$ 的仿射变换律。

## 术语与记号表

| 术语/记号 | 本讲中的含义（附说明） |
| --- | --- |
| Calogero–Moser（CM）系统 | 一维 $N$ 粒子系统，势 $\propto\sum_{i<j}(x_i-x_j)^{-2}$；本讲讲有理版本。 |
| Sutherland 系统 | 三角 CM 系统，粒子在圆上，势 $\propto\sum 1/\sin^2((x_i-x_j)/2)$；又叫 Calogero–Moser–Sutherland。 |
| Ruijsenaars–Schneider（RS）系统 | 相对论性推广；分有理、三角、椭圆版本，讲者把它列为 CM 谱系的另一支。 |
| Lax 对 $(L,A)$ | 矩阵 $L,A$ 使运动方程等价于 $\dot L=[L,A]$；$L$ 的特征值是运动积分，取 $H_k=\frac1k\operatorname{Tr}L^k$（$H_1$ 总动量，$H_2=H$）。 |
| 大相空间 $P_L$ | $T^*(u(N)\times\mathbb{R}^N)$，坐标为 $(P,X,z)$；动力学简单（自由流）。 |
| 矩映射 / 动量映射 $\mu$ | 把辛流形映到 $\mathfrak{g}^*$，生成对称性的哈密顿量；本讲强调英文应叫 momentum map。 |
| 辛商 / Hamiltonian reduction | $\mu^{-1}(0)/G$（或半稳定部分）；把大相空间按 $U(N)$ 约化到小相空间。投影方法即 Olshanetsky–Perelomov 构造，KKS 构造是另一版本。 |
| 仿射 Weyl 群 | $S_N\ltimes\mathbb{Z}^N$；由置换与周期规范变换引起的整数平移组成。 |
| 环代数/中心扩张 | 取值于 $S^1$ 的 $u(N)$-值函数加中心项；对易子的中心项为 $\int_{S^1}\operatorname{Tr}E_1\partial_X E_2$（Kac–Moody 型）。 |
| K-联络（或 $\lambda$-联络） | 一阶微分算子 $k\partial_X+A_X$，是环代数对偶中的元素。 |
| 和乐（holonomy） | 绕圆的路径排序指数 $g(2\pi)$；其共轭类特征值 $e^{2\pi i x_i}$ 给出粒子坐标。 |
| Floquet–Lyapunov 理论 | 保证周期系数矩阵 $A_x$ 可规范到常数对角形式的定理；用于环上约化。 |
| Gauss 定律 | $\mu=D_XE+\delta(X)(\nu\mathbf{1}_N-z\otimes z^\dagger)=0$；一维非 Abel 电场散度。 |
| Wilson 线 | $\delta(x)$ 源对应定域的重带电粒子/一条 Wilson 线；本讲中 $z,z^\dagger$ 只生在 $x=0$。 |
| origami | 讲者对带角、交汇的时空/图形（如裤子面）的称呼；对应形式规范理论与可积系统。 |

## 时间轴

| 时间 | 段号 | 内容 |
| --- | --- | --- |
| 00:00 | 0 | 起始段只有 “Okay.”，随后主持人介绍本讲。 |
| 00:05 | 6–10 | 两种联系：直接（同 $\hbar$）与间接（不同 $\hbar$）。 |
| 00:10 | 15–17 | 讲者提到同事邮件；今日目标：例子与 Lax 表示。 |
| 00:15 | 18–22 | 有理 CM 的定义、相空间、排斥势。 |
| 00:20 | 23–29 | Lax 矩阵、$\dot L=[L,A]$、特征值/渐近动量、迹不变量。 |
| 00:25 | 32–36 | $T^*(u(N)\times\mathbb{R}^N)$ 大相空间与辛形式。 |
| 00:30 | 39–43 | $U(N)$ 对称性与辛商。 |
| 00:35 | 48–52 | 矩映射的概念、$SO(3)$ 例子。 |
| 00:40 | 55–58 | 无穷小向量场与 $H_\xi$，矩映射计算。 |
| 00:45 | 62–66 | 等变性、中心常数；现场修正符号。 |
| 00:50 | 69–74 | 固定规范、解 $\mu=0$、得到 $P_{ij}$。 |
| 00:55 | 76–82 | Lax 矩阵 $P$；拉格朗日量与 $A_t$。 |
| 01:00 | 86–90 | 规范不变性；一维规范理论；额外维度的提示。 |
| 01:05 | 94–98 | 推广表；2d YM/3d CS/混合理论；三角 CM。 |
| 01:10 | 100–104 | 仿射 Weyl 群；表示论留待以后；KKS 构造。 |
| 01:15 | 105–111 | 环代数、中心扩张、K-联络、余伴随作用。 |
| 01:20 | 113–118 | 协变导数、Gauss 定律、$\delta$ 源与剩余对称性。 |
| 01:25 | 120–125 | Floquet–Lyapunov、路径排序指数、和乐。 |
| 01:30 | 128–133 | 仿射 Weyl 平移、$z$ 向量、解 Gauss 定律得 Sutherland。 |
| 01:35 | 137–143 | 总结：2d YM 无局部自由度；最后三讲为间接联系。 |
| 01:40 | 145–148 | Wilson 线/重夸克、二维 QCD 展开；致谢。 |

## 方法与可信度

- **材料**：原始 ASR 共 149 段（下标 0–148，时长约 99:58；录像总长 01:40:02，ASR 末尾略短），已完整通读；联络表 25 帧（每 240 秒一帧）通看，并对关键板书另抽约 15 帧核对（如 16:00 的 $H$、20:00 的 $L$、44:00 的矩映射、56:00 的拉格朗日量、64:00 的推广表、68:00 的 Sutherland 哈密顿量、76:00 的环代数对偶、84:00 的 Floquet–Lyapunov、92:00 的 Gauss 定律、96:00 的 Wilson 线图）。伴行讲义 ChN 用于核对术语、公式与章节对应，未当作逐字讲稿。
- **可信度**：B 级——ASR + 联络表 + 伴行讲义交叉核对，未逐条回放原始音频/录像。板书公式已尽量以画面确认；讲者口述而板书未写出的公式（如显式 $E_{ij}(x)$）明确标注“整理者按：对照 ChN”。
- **ASR 问题**：人名与术语误识严重，如 Nekrasov→“Nikrasov”、Calogero–Moser 的多种拼法、Ruijsenaars–Schneider→“Reusiner-Schneider”、Olshanetsky–Perelomov→“Olszanyewski and Pirolog”、Floquet–Lyapunov→“Flake-Lepounov”、Kac–Moody→“Cosmode”、Kazhdan–Kostant–Sternberg→“Kasdan, Koston, and Sternberg”、affine Weyl group→“affine wild group”、covariant derivative→“square derivative” 等。本讲的纠错表 `BLK-005_p01_fixes.tsv` 共 **42 条**（其中 41 条实际命中，合计 **58 处替换**），只改专名、术语与数学词，不改口语和一般英文；原始 ASR 保持不变，另存 fixed 版本。
- **已知缺口/不确定处**：讲者现场承认并修正矩映射的符号（[t=00:43:34]）；他说从 $[P,X]$ 到 $D_XE$ 的一步“不很有动机”；推广表中部分箭头与配对被身体遮挡，未逐项读清（标〔?〕）；Sutherland 势的系数因坐标周期与归一化不同，板书与 ChN 差一个缩放因子；ASR 中 “Parshasingov” 等人名无法确认，本笔记只在非关键处提及并标〔?〕。开场 0:00–1:48 的 ASR 只有 “Okay.”，主持人的介绍（“second talk of this morning session”）与讲者开头部分重叠，已据 [t=00:01:48] 段记录。
- **完成度**：ASR 段 149；blocks 115；sections 8；翻译批次 11（`--per 11`，最后一批 5 块）；本笔记共 6225 个汉字，满足 ≥2500 汉字要求。
