# 第 2 讲：复化、椭圆 Calogero–Moser 系统与 Hitchin 系统

| 项目 | 内容 |
| --- | --- |
| 讲者 | Nikita Nekrasov |
| 课程 | *Integrable Many-Body Systems and Gauge Theories*（5 讲） |
| 讲次 | 2/5 |
| 日期 | 2024-07-01（官方日程 11:00–12:30） |
| 时长 | 01:40:37 |
| 录像 | Bilibili BV1CT421k7kd |
| 活动 | BIMSA BMPSW-2024 黑板讲座（Beijing Summer Workshop in Mathematics and Mathematical Physics 2024） |
| 地点 | A6-101 |
| 分讲标题 | 官网未列分讲标题；本笔记标题为整理者拟定 |
| 整理依据 | 原始 ASR（160 段）、每 240 秒一帧的联络表、定点板书帧、Chaban–Nekrasov 伴行讲义（arXiv:2512.23099v2，下称 ChN） |

## 导读

本讲要问：复化经典力学改变了什么？Nekrasov 从相空间路径空间的复化讲起：椭圆 Calogero–Moser 的 Weierstrass 势迫使坐标与动量取复值，相空间须紧化为 (T*E)^N/S_N 的光滑化；N=2 时可算出四个不动点附近的 A₁ 奇点、形变参数与辛形式的非零周期。随后他把二维 Yang–Mills 约化复化到椭圆曲线：用 Atiyah 分裂定理对角化 Ā，解矩映射得到 θ 函数形式的 Krichever–Lax 矩阵；谱曲线为 genus N−1，相空间成为以 Jacobian 为纤维的纤维化。结论：椭圆 Calogero–Moser 是带一个最小 puncture 的 Hitchin 系统，复化使谱曲线结构显露。

## 论证线

1. 复化不是把公式里的实数换成复数，而是把相空间中的路径空间或相空间本身整体复化，从而可以用复分析和围道变形来计算实问题中的积分。[t=00:00:39]
2. 把 Weierstrass 势放进 Calogero–Moser 哈密顿量后，复 τ 使运动自然需要复的 $p,x$；粒子相撞不再需要无限能量，于是不能删去对角线，而要对 $(T^*E_\tau)^N/S_N$ 的奇点作紧化与解消。[t=00:06:03]
3. $N=2$ 的局部模型是 $\mathbb C^2/\mathbb Z_2$ 的 $A_1$ 奇点；形变参数 $\zeta$ 让全纯辛形式 $\omega_{\mathbb C}$ 在不可缩的 $S^2$ 上获得周期 $4\pi i\zeta$。[t=00:19:03]
4. $N=2$ 的全局相空间由不变量 $\wp(x)$、$p\wp'(x)$、$p^2$ 的代数关系描述，并呈椭圆纤维化，纤维在 $e_1,e_2,e_3,\infty$ 四处退化。[t=00:36:03]
5. 椭圆 Calogero–Moser 的 Lax 表示由 Krichever 在 1980 年给出，它实际上就是带一个最小 puncture 的椭圆曲线 Hitchin 系统的例子。[t=00:49:44]
6. 复化昨天的二维 Yang–Mills 约化：把圆换成椭圆曲线，用 Atiyah 分裂定理把 $\bar A$ 对角化，解矩映射得到 $\theta$ 函数形式的 Krichever–Lax 矩阵。[t=00:59:10]
7. $\operatorname{Tr}E^2$ 是椭圆曲线上只有二阶极点的亚纯函数，其常数项给出哈密顿量；谱曲线 $\det(\lambda-L(z))=0$ 的 Jacobian 给出相空间的 Abel 纤维。[t=01:20:10]
8. 紧化时被迫引入的不稳定丛以及其他根系统缺少 Hitchin 解释，仍是讲者明说的未完成部分；量子化与对偶化留到后续讲次。[t=01:38:28]

## 主题小节

### 第 1 节 复化作为一种方法：从实相空间路径到全纯辛相空间（00:00–06:03，第 0–9 段）

**本节要回答的问题**
为什么要复化一个实相空间？复化相空间与复化路径空间分别是什么？这两条路有何关系？

**板书与口述要点**
- 开场：昨天讲的是 “simple classical things”，今天 “we'll complexify”，后天开始 “quantizing and dualizing”。[t=00:00:02]
- 复化是一种过程、一门艺术、一种心态：$\mathbb R$ 变成 $\mathbb C$，$\mathbb Z_2$ 依照“复化的程度”可以变成 $U(1)$，也可以变成 $\mathbb C^*$。[t=00:00:39]
- 昨天讨论过相空间中的路径空间。这里出现分岔：第一条路是复化相空间而保持路径为实——路径成为复化相空间 $P_{\mathbb C}$ 中的路径，而 $P_{\mathbb C}$ 是带全纯辛结构的复流形；第二条路是直接取原空间中的复路径。[t=00:01:21]–[t=00:05:11]
- 为什么值得复化：其一，便于使用复分析；其二，统计力学中要在相空间上对由 Liouville 测度与哈密顿量诱导的概率测度积分，而计算积分时不必只在给定的实空间上积，可以用 Stokes 定理变形围道，结果往往变成复化空间上的积分。讲者强调“时间只是一个标签”。[t=00:03:30]–[t=00:05:11]
- 第二条路（复路径）正是弦论的起点：把 worldline 换成 worldsheet，是另一种复化问题的方式。两条路最终可能相关：在“量子化即研究周期”的进路里，最终要研究的不只是路径，而是高维对象到相空间的映射。讲者说这些 “in due time” 再讲。[t=00:05:11]–[t=00:06:03]

**关键公式**
复化相空间 $P_{\mathbb C}$ 上的全纯辛形式（黑板 00:04:00 帧）：
$$
\omega_{\mathbb C}\in \Omega^{2,0}(P_{\mathbb C}),\qquad
d\omega_{\mathbb C}=0,\qquad \omega_{\mathbb C}\ \text{非退化}.
$$
（整理者按：这是全纯辛流形的标准定义；板书写成 “$\omega_{\mathbb C}\in\Omega^2(P_{\mathbb C})$，$d\omega_{\mathbb C}=0$”。）

**留下的东西**
世界面路线与“量子化作为周期研究”的关系只被点到，未展开；今天只走第一条路，并马上进入椭圆 Calogero–Moser 这个具体例子。

### 第 2 节 椭圆 Calogero–Moser 系统：Weierstrass 势、复化相空间与 N=2 约化（06:03–19:03，第 10–28 段）

**本节要回答的问题**
椭圆 Calogero–Moser 系统的哈密顿量是什么？为什么它迫使动量与坐标取复值？复化后的相空间是什么，为什么要紧化？

**板书与口述要点**
- 把昨天的有理/三角势换成椭圆曲线
  $E_\tau=\mathbb C/(\mathbb Z+\tau\mathbb Z)$ 上的 Weierstrass 函数 $\wp(x,\tau)$：它带有二维周期格，参数 $\tau$ 满足 $\operatorname{Im}\tau>0$，与耦合常数 $\nu$ 一样都是系统的参数。[t=00:06:48]–[t=00:12:22]
- 除非 $\tau$ 很特殊（例如纯虚），$\wp$ 在实轴上不取实值，哈密顿量定义的动力学看起来“awkward”；最自然的做法是允许 $p,x$ 取复值。[t=00:07:32]–[t=00:08:05]
- 实轴上粒子相撞需要无限能量；复化后可以让 $x_1\to x_2$，同时让动量以复的方式趋于无穷大，使动能与势能抵消，总能量保持有限。因此讲者说：“我不删对角线；我除以对称群，然后解消对称积的奇点”，得到光滑的超 Kähler 流形。坐标 $p,x$ 不是全局坐标。[t=00:09:00]–[t=00:10:49]
- $N=1$ 没有势，相空间就是 $T^*E_\tau$，哈密顿量是 $p^2/2$；虽平凡但结论仍成立。[t=00:11:34]–[t=00:12:22]
- 实切片：$E_\tau$ 内有一条实际的实圆 $S^1$。取实初始条件时，复 $\tau$ 会使粒子在演化中离开这条圆；也可以只限制在坐标实的子空间。量子化后哈密顿量成为作用在圆邻域解析函数上的微分算子；只要求沿圆可归一化，并不要求 $\tau$ 纯虚，所以算子本征值一般是 $\nu,\tau$ 的复函数。[t=00:13:01]–[t=00:15:34]
- 辛形式 $\omega_{\mathbb C}=\sum_i dp_i\wedge dx_i$ 在局部坐标下看起来是恰当形式，但因 $p,x$ 不是全局坐标，它其实不是恰当的，具有非平凡上同调类；空间中有实二维球面，使 $\omega_{\mathbb C}$ 的周期正比于 $\nu$。因此耦合常数度量了辛形式的拓扑非平凡性。[t=00:15:34]–[t=00:16:47]
- $N=2$ 的质心约化：椭圆曲线 $E_\tau$ 自身通过整体平移作用在粒子上，矩映射就是总动量。固定总动量为零并按这一平移取商——即昨天的辛商语言。用 $x=x_1-x_2$（ChN 归一化为 $(x_1-x_2)/2$）作为椭圆曲线坐标，$\mathbb Z_2$ 交换两粒子，也交换动量，于是作用为 $(p,x)\mapsto(-p,-x)$。[t=00:16:47]–[t=00:22:24]

**关键公式**
$$
H_2=\sum_{i=1}^N\frac{p_i^2}{2}
+\nu^2\sum_{i<j}\wp(x_i-x_j,\tau),
\qquad E_\tau=\mathbb C/(\mathbb Z+\tau\mathbb Z),\quad \operatorname{Im}\tau>0,
$$
$$
\omega_{\mathbb C}=\sum_i dp_i\wedge dx_i\quad\text{（局部坐标；非全局恰当）}.
$$
（整理者按：对照 ChN §4 p.13 Definition 4.1 与 Remark 4.1。ChN 写 $H=\sum_i p_i^2/2+\nu^2\sum_{i<j}\wp(x_i-x_j,\tau)$，并指出 $\omega_{\mathbb C}$ 到紧化的扩张方式依赖 $\nu$；讲者口述说复结构也依赖 $\nu$，两者措辞略有差别，见本节末与第 3 节。）

**留下的东西**
奇点究竟怎样修好？为什么辛形式的延拓与 $\nu$ 有关？$N=2$ 的四个不动点给出可以逐点看清的局部模型。

### 第 3 节 A₁ 奇点附近的局部几何：形变、分解与 4πiζ 周期（19:03–36:03，第 29–54 段）

**本节要回答的问题**
相空间紧化时究竟加入了什么？为什么辛形式会有非零周期？局部奇点长什么样？

**板书与口述要点**
- 坐标 $p,x$ 不覆盖整个相空间：为了让能量有限，需要允许 $x_1\to x_2$ 同时 $p\to\infty$ 的点的加入；加入的方式必须与哈密顿量相容。[t=00:19:03]–[t=00:20:18]
- 讲者说，解消对称积的奇点会产生一个复结构依赖 $\nu$ 的流形（ChN Remark 4.1 更谨慎地说，是 $\omega_{\mathbb C}$ 到紧化的扩张方式依赖 $\nu$）。[t=00:20:19]–[t=00:20:56]
- $N=2$ 的约化相空间是 $(T^*E_\tau)/\mathbb Z_2$；$x=x_1-x_2$ 是椭圆曲线上的坐标，$\mathbb Z_2$ 交换 $x_1,x_2$ 与 $p_1,p_2$。[t=00:20:57]–[t=00:22:24]
- 不变点在 $x=0,\frac12,\frac{\tau}{2},\frac{1+\tau}{2}$，且 $p=0$，共四个（听众答“四”后讲者确认）。[t=00:22:32]–[t=00:24:07]
- 若把坐标和动量都椭圆化，整体是四维环面 $T^4/\mathbb Z_2$，有 $16$ 个不动点；这是 K3 的“婴儿版”。一般每个不动点可独立形变，但本系统有额外对称性，只有一个可及参数（与 $\nu$ 有关）；$16$ 个独立参数的情形对应 K3 的丰富复形变。[t=00:24:52]–[t=00:27:07]
- 局部模型：$\mathbb C^2/\mathbb Z_2$，不变量函数为 $X=z_1z_2,\ Y=z_1^2,\ Z=z_2^2$，关系 $X^2=YZ$，即 $\mathbb C^3$ 中的锥。[t=00:27:07]–[t=00:28:55]
- 这个奇点可以解消（blow-up），得到 $\mathcal O(-2)$ 在 $\mathbb C P^1$ 上的全空间，不可缩的 $S^2$ 取代奇点；也可以作复形变 $X^2-YZ=\zeta^2$。从实四维流形看，blow-up 与形变只是同一对象在不同复结构下的样子，$\zeta$ 参数化 $\omega_{\mathbb C}$ 的延拓。[t=00:28:56]–[t=00:33:04]
- 取参数化 $X=\zeta x,\ Y=\zeta(y+iz),\ Z=-\zeta(y-iz)$，方程变成 $x^2+y^2+z^2=1$：实 $x,y,z$ 时就是球面。此时
  $\omega_{\mathbb C}=dz_1\wedge dz_2=\frac{dY\wedge dZ}{4X}=i\zeta\frac{dy\wedge dz}{2x}$，限制在 $S^2$ 上是体积形式，周期为 $4\pi i\zeta$。[t=00:33:05]–[t=00:36:03]

**关键公式**
$$
\mathbb C^2/\mathbb Z_2=\operatorname{Spec}\mathbb C[X,Y,Z]/(X^2-YZ),
\qquad X=z_1z_2,\ Y=z_1^2,\ Z=z_2^2,
$$
$$
S_\zeta:\ X^2-YZ=\zeta^2,\qquad
X=\zeta x,\quad Y=\zeta(y+iz),\quad Z=-\zeta(y-iz),
$$
$$
\omega_{\mathbb C}=\frac{dY\wedge dZ}{4X}=i\zeta\,\frac{dy\wedge dz}{2x},
\qquad
\int_{S^2}\omega_{\mathbb C}=4\pi i\zeta.
$$
（整理者按：对照 ChN §4.2 p.14；ASR 在参数化处漏掉了虚数单位与分母，这里按 ChN 补全；板书的锥、球面与周期结构与 ChN 一致。）

**留下的东西**
局部奇点已修好，“可及形变参数只有一个”与“周期 $4\pi i\zeta$”把辛形式的拓扑性质落到了实处；接下来要给出 $N=2$ 的全局代数方程。

### 第 4 节 N=2 的代数模型：不变量环、谱曲线与椭圆纤维化（36:03–49:44，第 55–76 段）

**本节要回答的问题**
$(T^*E_\tau)/\mathbb Z_2$ 的全局代数描述是什么？它怎样纤维化？纤维在哪里退化？

**板书与口述要点**
- 允许在 $x$ 处有极点的亚纯函数（椭圆曲线紧，若不许极点就没有非平凡函数）；在 $x\mapsto-x$ 下不变的函数中，最著名的是 Weierstrass 函数 $\wp(x)$；其导数 $\wp'(x)$ 是奇函数，乘以动量 $p$ 后又给出不变函数；再加上 $p^2$。任意对 $p,x$ 的不变亚纯函数都是这三者的多项式。[t=00:36:03]–[t=00:39:50]
- 用恒等式 $\wp'^2=4\wp^3-g_2\wp-g_3$ 得到关系。讲者说 $\wp$ 满足 KdV 方程，$g_2,g_3$ 可由四阶、六阶 Eisenstein 级数显式表出；证明方法是在 $x=0$ 附近展开，比较所有奇异项，剩下来的差无奇异点是常数，再调常数使其为零。[t=00:39:50]–[t=00:42:20]
- 三次多项式的三个根 $e_1,e_2,e_3$；第四个特殊点在 $x_1\to\infty$。把哈密顿量 $H=X_2+\nu^2X_1$ 代入关系，再令 $u=H/\nu^2$，得到被积关系对应的谱曲线；固定 $u$ 的纤维是椭圆曲线。[t=00:42:20]–[t=00:46:55]
- 仿射方程 $y^2=\text{四次式}$ 描述的椭圆曲线缺两个点；把两点加回就是紧化纤维。复结构依赖交比 $(u,e_1,e_2,e_3)$；基可紧化为 $\mathbb C P^1$，在 $u=e_1,e_2,e_3,\infty$ 四处纤维退化。[t=00:46:56]–[t=00:49:14]
- 结尾观察：只看实切片时椭圆曲线的行为很不规则，复化后“everything becomes regular and beautiful”；不同基点上纤维以不同方式退化，这是实切片看不到的。[t=00:49:14]–[t=00:49:43]

**关键公式**
令
$$
X=\wp(x),\qquad Y=p\,\wp'(x),\qquad Z=p^2,\qquad H=Z+\nu^2X.
$$
则
$$
Y^2=Z\bigl(4X^3-g_2X-g_3\bigr),\qquad
\wp'^2=4\wp^3-g_2\wp-g_3,
$$
$$
Y^2=\bigl(H-\nu^2X\bigr)\bigl(4X^3-g_2X-g_3\bigr).
$$
（整理者按：对照 ChN §4.3 p.15 与 Proposition 4.1。ChN 取 $A=\wp(x)$、$B=p\wp'(x)/(2\nu)$、$u=H/\nu$，并写
$$
B^2=(u-A)(A-e_1)(A-e_2)(A-e_3);
$$
ChN 明说 $(T^*\mathbb C_\tau)/\mathbb Z_2$ 是 $\mathbb P^1_u$ 上的椭圆纤维化，四个奇异纤维 $u=e_1,e_2,e_3,\infty$ 带节点奇点。ChN 的归一化与讲者板书的 $X,Y,Z,H=Z+\nu^2X$ 不同，此处两套公式并列，不互相代入。）

**留下的东西**
$N=2$ 的代数纤维化已经清楚；它为何对所有 $N$ 成立、Lax 表示从何而来，需要 Krichever 的构造与规范理论解释。

### 第 5 节 Krichever Lax 表示与复化 2d Yang–Mills 的回顾（49:44–59:10，第 77–90 段）

**本节要回答的问题**
所有 $N$ 都有类似结构吗？椭圆 Calogero–Moser 的 Lax 表示是什么？它和昨天的二维 Yang–Mills 约化有什么关系？

**板书与口述要点**
- 上述结构对所有 $N$ 都成立；但要看清，需要椭圆 Calogero–Moser 的 Lax 表示。它由 Igor Krichever 在 1980 年发现（讲者说“也许更早，但 1980 年发表”）。正是这一 Lax 表示后来成为 Hitchin 系统。[t=00:49:44]–[t=00:50:56]
- 讲者把将在本讲给出的构造呈现为昨天二维 Yang–Mills 约化的“复化”。先极简回顾：无限维相空间 $P_\infty$ 的元素是电厂 $E$ 与规范场 $A_x$ 的配对，再乘一个有限维轨道 $\mathbb C P^{N-1}$；$G=SU(N)$，作用群是圈群 $\operatorname{Maps}(S^1,G)$（不加基点的任意映射，但作用需要标记点）；$E,A_x$ 逐点共轭/规范变换，轨道上的点由在标记点处的取值作用。[t=00:51:47]–[t=00:53:47]
- 圈群作用的矩映射为 $\mu_\infty=[\partial_x-A_x,E]+J\delta(x)$，加上固定标记点 $0$ 的 $\delta$ 函数源；$J$ 是 $\mathbb C P^{N-1}\to\mathfrak g^*$ 的矩映射，形如 $i(zz^\dagger-\nu\mathbf 1_N)$（ChN 的写法），给出耦合常数 $\nu$ 的尺度。解约束后哈密顿量 $H=\int\operatorname{Tr}E^2$ 变成三角 Calogero–Moser 哈密顿量。[t=00:54:47]–[t=00:57:13]
- 复化第一步：前面说 $\mathbb Z_2$ 可复化为 $U(1)$ 或 $\mathbb C^*$，而 $U(1)$ 又可复化为 $\mathbb C^*$；圆 $S^1$ 则“加胖”成椭圆曲线——这是圆的一种复化。复用昨天结果：只挪动标记点不改变系统，增加两个、三个标记点才会改变系统（昨天的多 Wilson 线就对应多点情形）。[t=00:57:13]–[t=00:59:10]

**关键公式**
实相空间与矩映射（ChN §5 表 p.15–16）：
$$
P_\infty=\{(E,A_x)\in \operatorname{Maps}(S^1,\mathfrak{su}(N))
\times \operatorname{Conn}(S^1)\}\times \mathbb C P^{N-1},
$$
$$
\mu_\infty=[\partial_x-A_x,E]+J\delta(x)=0,\qquad
J=i(z\otimes z^\dagger-\nu\mathbf 1_N),
$$
$$
H=\frac1{2\pi}\int_0^{2\pi}\frac12\operatorname{Tr}E^2\,dx
\ \longrightarrow\ \text{三角 Calogero–Moser 哈密顿量}.
$$
（整理者按：对照 ChN §3.4 与 §5 表；ASR 把 $J$ 中 $\nu$ 的位置听乱，这里按 ChN 表写。讲者只口述 $J$ 的结构，没有在黑板上完整写系数。）

**留下的东西**
复化把 $S^1$ 变成 $E_\tau$，但复相空间、规范作用、轨道 $\mathbb C P^{N-1}$ 的复化以及矩映射的求解还没写；下一节开始。

### 第 6 节 复规范固定：Ā 对角化、剩余规范变换与 θ 函数（59:10–01:18:15，第 91–120 段）

**本节要回答的问题**
复化后的相空间、规范群与矩映射是什么？怎样求矩映射的零点？剩余规范自由度怎样量子化坐标？

**板书与口述要点**
- 新的相空间：$E$ 现在是椭圆曲线（实二维环面）上取值于 $\mathfrak{gl}(N,\mathbb C)$ 的函数，依赖 $z$ 与 $\bar z$，不要求亚纯；$E$ 原本是 $(1,0)$-形式，$\bar A$ 是 $(0,1)$-联络。复化把自由度数大大增加，也把群换成 $\operatorname{Maps}(E_\tau,GL(N,\mathbb C))$；在椭圆曲线上有全局的全纯 $1$-形式，所以可以平凡化。[t=00:59:10]–[t=01:02:13]
- 轨道的复化：$\mathbb C P^{N-1}$ 的复化为
  $$\mathcal O_{\mathbb C}=\{(Z,W):Z\in\mathbb C^N,\ W\in(\mathbb C^N)^*,\ W(Z)=1\}/\mathbb C^*,$$
  其中 $\mathbb C^*$ 以 $(Z,W)\mapsto(tZ,t^{-1}W)$ 作用（这就是 $U(1)$ 的复化）。矩阵 $J$ 是 $Z_iW_j-\delta_{ij}$ 型的秩一差标量矩阵，乘 $\nu$ 与 $i$（ASR；ChN 表记作 $i(\nu\mathbf 1_N-v\otimes w^t)$）。[t=01:02:14]–[t=01:04:43]
- 规范作用：$E\mapsto g^{-1}Eg$（逐点共轭）；$\bar A$ 上出现 $\bar\partial$ 算符（只对 $\bar z$ 求导，这是复结构进入的地方）；轨道变量由 $g$ 在标记点 $0$ 的取值及其逆作用。[t=01:04:46]–[t=01:06:15]
- 矩映射为 $\mu_\infty^{\mathbb C}=[\bar\partial-\bar A,E]+J\cdot 2\pi\delta^2(z,\bar z)$，是实情形协变导数 + $\delta$ 源的二维版本；讲者说这个计算可以放在习题课。[t=01:06:16]–[t=01:07:12]
- 求解办法：复规范变换把“一般位置”的 $\bar A$ 化成常数对角 $\operatorname{diag}(\alpha_1,\dots,\alpha_N)$。这是 Atiyah 定理（讲者说它是 Floquet–Lyapunov 理论的复化版本）：椭圆曲线上秩 $N$、次数 $0$ 的复向量丛同构于 $N$ 条次数 $0$ 线丛的直和。非一般位置时会遇到非平凡的 $U(1)$ 丛/第一陈类，讲者提及其与石墨烯物理的联系但今天不谈；这里取的是斜率 $0$ 的半稳定丛。[t=01:07:16]–[t=01:11:25]
- 剩余规范变换：对角矩阵，对角元是 $z,\bar z$ 的周期函数；显式地
  $g=\operatorname{diag}\bigl(\exp\frac{2\pi i}{\tau-\bar\tau}((z-\bar z)n_i+(z\bar\tau-\bar z\tau)m_i)\bigr)$
  给出 $\alpha_i$ 的平移 $(2\pi i/(\tau-\bar\tau))(n_i+m_i\tau)$。因此自然令 $\xi_i=\frac{\operatorname{Im}\tau}{\pi}\alpha_i$，它在 $\xi_i\mapsto\xi_i+m_i+n_i\tau$ 下等价。[t=01:11:25]–[t=01:13:53]
- 解 $\mu_\infty^{\mathbb C}=0$ 的对角部分：$i=j$ 时 $E_{ii}$ 在 $z=0$ 外全纯、在 $0$ 处至多一阶极点，所以只能是常数 $p_i$；又 $J_{ii}=0$ 得 $Z_iW_i=1$，再用剩余 $\mathbb C^*$ 变换可取 $Z_i=W_i=1$。$i\ne j$ 的方程下一节处理。[t=01:13:54]–[t=01:18:14]

**关键公式**
$$
\mathcal O_{\mathbb C}
=\{(Z,W)\in\mathbb C^N\times(\mathbb C^N)^*:W(Z)=1\}/\mathbb C^*,
$$
$$
\mu_\infty^{\mathbb C}=[\bar\partial-\bar A,E]+J\cdot2\pi\delta^2(z,\bar z)=0,
\qquad
J^{\mathbb C}=i\bigl(\nu\mathbf 1_N-v\otimes w^t\bigr).
$$
$$
g=\operatorname{diag}\!\Bigl(\exp\frac{2\pi i}{\tau-\bar\tau}
\bigl((z-\bar z)n_i+(z\bar\tau-\bar z\tau)m_i\bigr)\Bigr),
\qquad
\xi_i=\frac{\operatorname{Im}\tau}{\pi}\alpha_i
\sim \xi_i+m_i+n_i\tau.
$$
（整理者按：对照 ChN §5 表 p.15–16、§5.1 p.16 与 Theorem 5.1（[Ati57]）。$J$ 的符号与 $\nu$ 的位置在 ASR 与 ChN 中略有出入；此处以 ChN 的 $J^{\mathbb C}=i(\nu\mathbf 1_N-v\otimes w^t)$ 为主，ASR 口述的 $Z_iW_j-\delta_{ij}$ 只作结构提示。$\bar A$ 对角化后对角元 $E_{ii}=p_i$、$Z_iW_i=1$ 与 ChN §9.3 一致。）

**留下的东西**
非对角方程的解、$\operatorname{Tr}E^2$ 的亚纯结构、谱曲线与 Jacobian 纤维化都还没写；下一节把这些收拢。

### 第 7 节 Krichever–Lax 矩阵、谱曲线与 Jacobian 纤维（01:18:15–01:32:19，第 121–143 段）

**本节要回答的问题**
非对角方程怎样解？为什么会出现 $\theta$ 函数？守恒量与谱曲线是什么？相空间如何纤维化为 Abel 簇？

**板书与口述要点**
- $i\ne j$ 时，指数前因子来自 $\bar\partial$ 方程。令
  $L_{ij}(z)=e^{(\alpha_i-\alpha_j)(z-\bar z)}E_{ij}(z)$，
  则 $L_{ij}$ 是亚纯函数，在 $z=0$ 有一阶极点、留数由 $J_{ij}$ 给出（正比于 $\nu$），并满足周期/准周期与极点条件：$L_{ij}(z+1)=L_{ij}(z)$，$L_{ij}(z+\tau)=e^{2\operatorname{Im}\tau(\alpha_i-\alpha_j)}L_{ij}(z)$。这三个性质唯一确定 $L_{ij}$。[t=01:18:15]–[t=01:20:10]
- 解为奇 $\theta$ 函数：
  $$L_{ij}(z)=\nu\,\theta'(0)\,\frac{\theta(z+\xi_i-\xi_j)}{\theta(\xi_i-\xi_j)\,\theta(z)}\quad(i\ne j),\qquad L_{ii}=p_i.$$
  讲者说“就像 Andrei 那样，我不写下标、不写自变量”。这就是 Krichever–Lax 矩阵。[t=01:20:10]–[t=01:21:18]
- 与三角情形对照：那里 $E$ 的解也有指数依赖，但前因子（负责 Lax 算符的部分）对圆上标记位置没有有趣的依赖；这里 $\theta$ 前因子有非平凡的 $z$ 依赖，正是谱曲线的来源。[t=01:21:18]–[t=01:22:01]
- 电场的不变量 Casimir $\operatorname{Tr}E^2$：虽然 $E$ 同时依赖 $z,\bar z$，但由矩映射方程，$\operatorname{Tr}E^2$ 不含 $\bar z$，只是 $z$ 的亚纯函数，在 $z=0$ 有二阶极点。椭圆曲线上只有一个二阶极点的亚纯函数空间是二维的，由 $\wp(z)$ 与常数张成；$\wp$ 的系数正比于 $\nu^2$，常数项正是哈密顿量 $H$。[t=01:22:01]–[t=01:23:58]
- 因此哈密顿量是 $\int \operatorname{Tr}E^2\,dz\,d\bar z$ 的主值版本：挖去 $z=0$ 周围小圆盘，先对角向积分，奇异部分消失，结果是良好定义的哈密顿量。它在无限维相空间上定义了一个简单演化，经规范群约化后给出椭圆 Calogero–Moser 粒子的非平凡演化。[t=01:23:58]–[t=01:25:46]
- 相空间现在具有“$N$ 维底上的纤维化，纤维为 Abel 簇”的结构，即复化意义下的 Liouville–Arnold 可积系统（讲者口述的术语 ASR 作 “Liouville-Toray or Friel”〔?〕）。[t=01:25:46]–[t=01:26:36]
- 守恒量的来源：在无限维相空间上，任何由电场正则化 Casimir 生成的流都与 $\operatorname{Tr}E^2$ 的流 Poisson 对易；而规范变换不触碰电场的谱不变量。所以谱不变量给出运动积分，且随椭圆曲线上的点变化。[t=01:26:36]–[t=01:28:24]
- 谱曲线：$C=\{\det(\lambda-L(z))=0\}$。它位于 $T^*E_\tau$ 去掉一点的部分紧化中；由于 $z=0$ 处 $L$ 的留数是“标量矩阵减秩一矩阵”，$z=0$ 附近需要一点 blow-up 才能把曲线放进去而不出问题。$C$ 是 genus $N-1$ 的曲线，$N$ 重覆盖椭圆曲线；$L$ 的系数是 $z$ 的亚纯函数，计数后只有 $N$ 个参数，记作 $U$；固定 $U$ 的纤维是 $\operatorname{Jac}(C_U)$（Abel 簇）。[t=01:28:24]–[t=01:31:47]
- 还差一个自由度：椭圆曲线本身，它对应质心运动。[t=01:31:48]–[t=01:32:19]

**关键公式**
$$
L_{ij}(z)=\nu\,\theta'(0)\,
\frac{\theta(z+\xi_i-\xi_j)}{\theta(\xi_i-\xi_j)\,\theta(z)}
\ (i\ne j),\qquad L_{ii}=p_i,
$$
$$
L_{ij}(z+1)=L_{ij}(z),\qquad
L_{ij}(z+\tau)=e^{2\operatorname{Im}\tau(\alpha_i-\alpha_j)}L_{ij}(z),
\qquad L_{ij}(z)\sim\frac{\nu}{z}\ (z\to0),
$$
$$
\operatorname{Tr}E^2=c\,\nu^2\wp(z)+H
\quad(\text{只说 }c\text{ 为常数}),
\qquad
P_U(\lambda)=\det(\lambda-L(z))=0.
$$
（整理者按：对照 ChN §5.2 p.17 与 §9.3 p.46，式 (9.4) 后的显式解；$\theta$ 是奇 $\theta$ 函数，$\theta'(0)$ 为归一化因子。ASR 只口述 $\theta$ 结构并漏掉若干系数，此处按 ChN 补全；$\operatorname{Tr}E^2$ 的系数 $c$ 讲者只说“正比于 $\nu^2$”，未给数值，故保留为 $c$。谱曲线 genus $N-1$、$N$ 重覆盖与 $\operatorname{Jac}$ 纤维见 ChN §5.2。）

**留下的东西**
质心对应的椭圆曲线还没有算进纤维；本节得到的 Hitchin 图像向一般基点曲线、其他群与量子情形的推广，是结尾问答的内容。

### 第 8 节 收束与问答：Hitchin 系统、自旋 Calogero–Moser 与紧化的代价（01:32:19–01:40:32，第 144–159 段）

**本节要回答的问题**
这套构造还能推广到哪些可积系统？它与 Hitchin 系统是什么关系？紧化时丢掉了什么、代价是什么？

**板书与口述要点**
- 这只是带谱参数的可积系统与 Lax 表示的众多例子之一；本讲讲的是其中椭圆曲线单点这一种。其他系统可以取 base 为带多个标记点的 genus $0$ 曲线，对应昨天在圆上打多点的复化。[t=01:32:19]–[t=01:33:21]
- 后天起会从高维规范理论的一段看似不同的故事开始，但终点正是这里的结构：从普通上同调理论中某种极限形状的计算（概率论的极限定理）恢复经典与量子可积系统。讲者说这与椭圆 genus 无关；椭圆版本通向“double elliptic”；$P$ 的依赖随理论而变：上同调给出有理依赖，K 理论给出三角依赖，椭圆上同调给出椭圆依赖。[t=01:33:21]–[t=01:35:14]
- “double elliptic” 其实是误名（讲者自嘲部分责任）：当纤维与底都椭圆化后，很难说清谁纤维化在谁上面。最简单的 $N=2$ 总空间是 genus $2$ 曲线的 Jacobian；局部可看成一个椭圆曲线在另一个上的纤维化，全局则是 genus $2$ 曲线的周期矩阵；$N$ 更大时也应如此。[t=01:35:14]–[t=01:36:38]
- 与 Hitchin 系统的关系：这正是椭圆曲线上带一个最小 puncture 的 Hitchin 模空间（对 $GL(N)$）；留数为“标量矩阵减秩一矩阵”使它成为最小 puncture。Hitchin 系统技术上定义在 genus $\ge2$ 的曲线上，但 Hitchin 系统生活在曲线模叠上；让曲线退化就会得到带 punctures 的低 genus 曲线。[t=01:36:38]–[t=01:37:47]
- 若 $J$ 取一般轨道，$L$ 除了上述因子外还会有动力学前因子，得到 spin Calogero–Moser 系统。Olshanetsky–Perelomov 说明这些系统对任意根系统都有意义；但对其他单李群，没有 Hitchin 系统/轨道能解释其 Lax 算符——讲者称这里仍有“mystery”。[t=01:37:58]–[t=01:39:30]
- 关于紧化时丢掉的“特殊联络”：为了使纤维紧，必须允许不稳定丛；物理语言中这对应粒子跑到无穷远或以无穷速度互相穿过。此时 $\bar A$ 的相应分量变成常数磁场，$\alpha$ 出现线性 $z,\bar z$ 依赖，原来的 $\xi$ 坐标失去意义。讲者说：“我没有完整的story，但这只是开始。”[t=01:39:31]–[t=01:40:29]

**关键公式**
本节没有新公式；保留的公式是 $P_U(\lambda)=\det(\lambda-L(z))=0$ 与
$\operatorname{Tr}E^2=c\nu^2\wp(z)+H$。

**留下的东西**
- 紧化边界（不稳定丛）的完整描述；
- 其他单李群的 Lax 算符为何没有 Hitchin/轨道解释；
- 量子化与对偶化：后天起的新故事；
- 多点（多 puncture）情形与 K 理论/椭圆版本。

## 讲者留下的问题/未完成事项

1. **紧化边界的完整故事尚未给出。** 为使纤维紧化必须加入不稳定丛，对应粒子逃向无穷远或无限速度穿越；此时 $\bar A$ 出现“常数磁场”、$\alpha$ 线性依赖于 $z,\bar z$，坐标 $\xi$ 失去意义。讲者明说 “I don't have the complete story there, but it's just the beginning”。[t=01:39:59]
2. **其他根系统的 Hitchin 解释是开放的。** Olshanetsky–Perelomov 的根系统可积系统存在，但对 $GL(N)$ 以外的单李群，没有 Hitchin 系统/轨道能解释 Lax 算符，讲者称为 “mystery”。[t=01:38:28]–[t=01:39:30]
3. **量子化与对偶化被明确推迟。** 开场说 “the day after tomorrow we'll start quantizing and dualizing and do other things”；结尾说后天起从高维规范理论恢复这套经典与量子结构。[t=00:00:02]、[t=01:33:21]
4. **复路径/世界面路线与“量子化即周期研究”的关系只点到为止。** 讲者说如果时间允许，会说明复化相空间路径与复路径（worldsheet）两条路的关系；今天没有展开。[t=00:05:11]–[t=00:06:03]
5. **复化矩映射的计算留作练习。** 讲者说 $\mu_\infty^{\mathbb C}$ 的计算 “maybe in the exercise session”；本讲只给出形式与求解策略。[t=01:06:16]–[t=01:07:12]
6. **伴行讲义中的相关练习（非讲者口述）**：ChN Exercise 5.1 要求证明约化后的哈密顿量就是椭圆 CM 哈密顿量；Problem 3 要求在选定规范下解 $\mu_\infty^{\mathbb C}=0$；§9.3 给出 $L_{ij}$ 的显式形式。这些可补足本讲的板书细节。
7. **关于“double elliptic”的命名与纤维/底的角色。** 讲者指出当底与纤维都椭圆化后，谁是纤维、谁是底并不清楚；$N=2$ 的总空间是 genus $2$ 曲线的 Jacobian，这已超出“一个椭圆纤维化在另一个椭圆上”的局部图像。[t=01:35:14]–[t=01:36:38]

## 术语与记号表

| 术语/记号 | 本讲中的含义（附说明） |
| --- | --- |
| 复化（complexification） | $\mathbb R\to\mathbb C$、$\mathbb Z_2\to U(1)$ 或 $\mathbb C^*$；复化相空间使路径成为全纯辛流形中的路径。 |
| 全纯辛形式 $\omega_{\mathbb C}$ | 复相空间上的闭、非退化 $(2,0)$-形式；局部写作 $\sum_i dp_i\wedge dx_i$，但非全局恰当，有非零周期。 |
| 椭圆曲线 $E_\tau$ | $\mathbb C/(\mathbb Z+\tau\mathbb Z)$，$\operatorname{Im}\tau>0$；$\tau$ 是模参数，$\nu$ 是耦合常数。 |
| Weierstrass 函数 $\wp(x,\tau)$ | $E_\tau$ 上二阶极点的偶函数；本讲用作椭圆 Calogero–Moser 的两体势。 |
| 椭圆 Calogero–Moser（eCM） | 哈密顿量 $H=\sum_i p_i^2/2+\nu^2\sum_{i<j}\wp(x_i-x_j,\tau)$ 的多体系统。 |
| 相空间紧化 $(T^*E_\tau)^N/S_N$ | 不删对角线，而是对对称积的奇点作解消/形变；$N=2$ 局部为 $\mathbb C^2/\mathbb Z_2$。 |
| $A_1$ 奇点 / $\mathbb C^2/\mathbb Z_2$ | 不变量环 $\mathbb C[X,Y,Z]/(X^2-YZ)$，$X=z_1z_2,Y=z_1^2,Z=z_2^2$。 |
| 形变参数 $\zeta$ | $X^2-YZ=\zeta^2$；它参数化 $\omega_{\mathbb C}$ 的延拓，局部周期为 $4\pi i\zeta$。 |
| 谱曲线 | $\det(\lambda-L(z))=0$ 定义的曲线，位于 $T^*E_\tau$ 的部分紧化中，genus $N-1$，$N$ 重覆盖 $E_\tau$。 |
| Krichever–Lax 矩阵 $L(z)$ | $L_{ij}=\nu\theta'(0)\theta(z+\xi_i-\xi_j)/[\theta(\xi_i-\xi_j)\theta(z)]$（$i\ne j$），$L_{ii}=p_i$；$\theta$ 为奇 $\theta$ 函数。 |
| $\bar A$ | 椭圆曲线上的 $(0,1)$-联络，复规范场的一部分；规范变换为 $\bar A\mapsto g^{-1}\bar A g-g^{-1}\bar\partial g$。 |
| 轨道 $\mathcal O_{\mathbb C}$ | $\{(Z,W)\in\mathbb C^N\times(\mathbb C^N)^*:W(Z)=1\}/\mathbb C^*$，是 $\mathbb C P^{N-1}$ 的复化。 |
| 矩映射 $\mu_\infty^{\mathbb C}$ | $[\bar\partial-\bar A,E]+J\cdot2\pi\delta^2(z,\bar z)$，是复化 Gauss 定律；其零点除以规范群给出 eCM 相空间。 |
| 最小 puncture（minimal puncture） | 椭圆曲线上一个留数为“标量矩阵减秩一矩阵”的 puncture；对应 $GL(N)$ 的椭圆 Hitchin 系统。 |
| Jacobian $\operatorname{Jac}(C_U)$ | 固定 $N$ 个谱参数 $U$ 后谱曲线的 Jacobian，是相空间纤维化的 Abel 簇纤维。 |

## 时间轴

| 时间 | 段号 | 内容 |
| --- | --- | --- |
| 00:00 | 0–5 | 开场：昨天简单经典，今天复化；$\mathbb R\to\mathbb C$、$\mathbb Z_2\to U(1)/\mathbb C^*$；两条复化路线。 |
| 00:05 | 6–13 | Stokes 围道与 Liouville 测度；worldsheet；改用椭圆势，$\wp$ 与复 $\tau$。 |
| 00:10 | 14–19 | 有限能量碰撞；$(T^*E)^N/S_N$ 解消；$N=1$；$\nu,\tau$ 为参数。 |
| 00:15 | 20–28 | 实切片与量子化；$\omega_{\mathbb C}$ 非恰当、周期 $\propto\nu$；$N=2$ 质心约化。 |
| 00:20 | 29–38 | 坐标非全局；$(T^*E)/\mathbb Z_2$ 的四个不动点；$T^4/\mathbb Z_2$ 的 16 个不动点与 K3。 |
| 00:25 | 39–43 | 局部 $\mathbb C^2/\mathbb Z_2$；不变量 $X,Y,Z$；锥 $X^2=YZ$。 |
| 00:30 | 44–52 | 解消与复形变；$X^2-YZ=\zeta^2$；参数化与 $S^2$ 上的周期。 |
| 00:35 | 53–61 | $\omega_{\mathbb C}$ 的体积形式与 $4\pi i\zeta$；$N=2$ 的不变函数 $\wp,p\wp',p^2$。 |
| 00:40 | 62–67 | $\wp'^2=4\wp^3-g_2\wp-g_3$；KdV 与 Eisenstein 级数；紧化与纤维化。 |
| 00:45 | 68–74 | 代入 $H=X_2+\nu^2X_1$；$u=H/\nu^2$；$e_1,e_2,e_3$；纤维退化。 |
| 00:50 | 75–82 | 四个退化点；Krichever 1980 与 Hitchin；二维 Yang–Mills 回顾。 |
| 00:55 | 83–90 | 圈群作用与矩映射 $J$；三角 CM；把圆复化为椭圆曲线；标记点。 |
| 01:00 | 91–100 | 复相空间 $(E,\bar A)$；$\mathcal O_{\mathbb C}$；$J^{\mathbb C}$ 与规范作用。 |
| 01:05 | 101–106 | Dolbeault 算子；复矩映射；Atiyah 对角化；generic 性。 |
| 01:10 | 107–113 | 非一般位置与半稳定丛；周期规范变换；$\xi_i$ 的整数平移。 |
| 01:15 | 114–120 | 解对角方程：$E_{ii}=p_i$，$Z_iW_i=1$，$Z_i=W_i=1$。 |
| 01:20 | 121–128 | 非对角 $L_{ij}$ 的准周期性；$\theta$ 函数解；Krichever–Lax 矩阵；$\operatorname{Tr}E^2$ 的亚纯性。 |
| 01:25 | 129–136 | $\operatorname{Tr}E^2=c\nu^2\wp+H$；主值积分与哈密顿量；纤维化与谱不变量。 |
| 01:30 | 137–143 | 谱曲线 $\det(\lambda-L(z))=0$；genus $N-1$；$N$ 个参数；Jacobian 纤维；质心。 |
| 01:35 | 144–152 | 推广、后续课程、double elliptic、genus 2 Jacobian、Hitchin 与 minimal puncture。 |
| 01:40 | 153–159 | spin CM、Olshanetsky–Perelomov、其他根系统之谜、不稳定丛；致谢。 |

## 方法与可信度

- **材料**：原始 ASR 共 160 段（下标 0–159，末段到 01:40:32；录像总长 01:40:37），已完整通读；联络表（每 240 秒一帧）通看，并核对多张关键板书帧（如 04:00、16:00、24:00、28:00、32:00、40:00、44:00、48:00、52:00、56:00、01:00:00、01:04:00、01:12:00、01:16:00、01:20:00、01:24:00、01:28:00、01:32:00、01:36:00）。伴行讲义 ChN 主要对照 §4（p.13–15）、§5（p.15–17）与 §9.3（p.46），用于补全公式与术语，不当作逐字讲稿。
- **可信度**：B 级——ASR + 联络表 + 伴行讲义交叉核对，未回放原始音频。凡 ASR 丢失指标/符号/系数而 ChN 明确给出者，均以“整理者按：对照 ChN”标出；讲者口述而板书未写出的公式与系数（如 $\operatorname{Tr}E^2$ 的常数 $c$、$J$ 的符号）不冒充黑板原文。
- **已知 ASR 问题与纠错条数**：本讲 ASR 对人名、术语与数学词误识较多，例如 Nekrasov→“Nikrasov”、Liouville→“Neuville”、symplectic→“suplexic”、fibration→“vibration”、cohomology→“chromology”、meromorphic→“miramorphic”、Weierstrass→“pay”、Krichever→“Krishivar/Inger”、Atiyah→“ITIA”、Floquet–Lyapunov→“Flocchelli-Pounot”、Dolbeault→“Delbaugh”、Krichever–Lax→“Kirchhofer-Lux”、Olshanetsky–Perelomov→“Alshonetski/Perilomov”、K3→“Q3”、$\operatorname{Tr}E^2$→“Tracy/Tracey squared”、Lax operator→“lag separator/lux operator”、$\nu$ 与 $\mu$ 混用等。纠错表 `BLK-005_p02_fixes.tsv` 共 **48 条**（全部命中，合计 **78 处替换**），只改专名、术语与数学词，不改口语与一般英文；原始 ASR 保留不动，另存 fixed 版本。
- **已知缺口/不确定处**：
  - 由 ASR 补写公式时，参数化中的 $i$、分母 $4X$、Lax 矩阵的整体系数与 $\theta'(0)$ 因子、$J$ 的符号都需依 ChN 核对；本笔记已标出。板书帧分辨率仅 426×240（480p 录像），个别公式无法逐字辨认。
  - 讲者说“复结构依赖 $\nu$”，ChN Remark 4.1 只说 $\omega_{\mathbb C}$ 的紧化延拓依赖 $\nu$；两处措辞不完全相同，已并列注明。
  - $\operatorname{Tr}E^2=c\nu^2\wp(z)+H$ 中 $c$ 的数值讲者未给、ASR 也未记下，故保留为 $c$。
  - ASR 中 “Liouville-Toray or Friel” 一段术语无法确认，正文标〔?〕；“ITM bundles” 一处（听众/讲者问答）也未能确定原词，未写入正文。
  - 讲者口述的“$N=2$ 相空间是 K3 的婴儿版”是直观类比；正式构造见 ChN §4，本笔记不把“16 个形变参数”当作已证明的定理。
  - 讲者说“$H=X_2+\nu^2X_1$”中的 $X_1,X_2$ 记号与 ChN 的 $A,B,u$ 记号不同，本笔记保留讲者的板书记号，并另列 ChN 归一化。
- **完成度**：ASR 段 160；blocks 116；sections 8；翻译批次 11（`--per 11`，最后一批 6 块）；fixes 48 条 / 78 处替换；本笔记共 **6398** 个汉字（满足 ≥2500 汉字要求）。
