# 第 2 讲：空间 R、卷积同调与库仑分支的性质——从 monopole 公式到几何 Satake

| 项目 | 内容 |
| --- | --- |
| 讲者 | Hiraku Nakajima（中岛启） |
| 课程 | *Coulomb branches of 3d N=4 gauge theories*（3 讲） |
| 讲次 | 2/3 |
| 活动 | ICTP *School and Workshop on Gauge Theories and Differential Invariants*（smr 3326），2019-09-30 至 10-02，Trieste |
| 时长 | 01:04:42（ASR 覆盖至 01:04:33） |
| 录像 | Bilibili BV1u64y1d7QH，P2；投稿清晰度 480p |
| 合作者 | Braverman、Finkelberg（据课程前后文；本讲未重复介绍） |
| 整理依据 | 原始 ASR 96 段、纠错表 135 条、人工改写 1 段、切块 59 块、7 个主题小节、6 批译文；无官方讲义 |
| 质量等级 | B（详见文末「方法与可信度」） |

## 导读

本讲要回答的问题是：第一讲把库仑分支（Coulomb branch）定义成等变同调环的谱之后，这个定义能推出哪些性质？它与物理学的预期在哪里相符、在哪里还有缺口？这套构造又能推广到哪些没有拉氏量的理论？讲者开场先重述空间 $R$ 与主构造，随后逐条检验性质；他明确说，大部分性质在物理文献中是被预期的，而他要做的是「在这个定义中去检验那些性质」。[t=00:06:46]

主线有三段：第一段重新说明 $R$、卷积同调与量子化，检验 $\mathbb Z$-分次、期望的 $SU(2)$ 作用，并用仿射 Grassmann 形分层导出 Poincaré 多项式；第二段把同调换成等变 K 理论，联系四维理论、class S 与 Hitchin 系统，回到 $G=\mathbb C^\times$ 的两个例子，并提到 Ooguri–Vafa 度量的比较问题；第三段只占最后约十分钟，用对偶化复形、可构造层导出范畴与卷积环对象接近 class S 理论的希格斯分支（Higgs branch），最后引用几何 Satake，把环对象送到 Langlands 对偶群的表示范畴中。

整理者按：本讲不是一条定理的连续证明，而是「定义—检验—推广—遗留问题」的并列展开；同调环交换、有限生成的主定理由第一讲给出，本讲只反复调用。补充解释均以「整理者按：」标出，转写含混处标〔?〕。

## 论证线

1. 重述 $R$、$H_*^{G(\mathcal O)}(R)$ 与卷积，取谱定义库仑分支；并入环路旋转得到量子化。[t=00:00:04]–[t=00:08:12]
2. $\mathbb Z$-分次给出 $\mathbb C^\times$ 作用；物理期望的 $SU(2)$ 与超 Kähler 度量在定义中不可见，只看见 $S^1$。[t=00:08:12]–[t=00:11:15]
3. 仿射 Grassmann 形按支配余权分层，得 Poincaré 多项式；它就是 Hilbert 级数，即 monopole 公式；连通分支又给出 $\pi_1(G)$ 分次与味对称性。[t=00:11:15]–[t=00:28:12]
4. 同调换成等变 K 理论仍得交换卷积代数；它与四维 $R^3\times S^1$ 的库仑分支相关，需小心。[t=00:28:13]–[t=00:32:04]
5. 四维只期望 $S^1$ 作用；class S 情形的库仑分支是 Higgs 丛模空间，Nekrasov 配分函数编码在特殊复结构中。[t=00:32:04]–[t=00:39:24]
6. K 理论下两个 $G=\mathbb C^\times$ 例子给出 $(\mathbb C^\times)^2$ 与 $\mathbb C^2$ 的开子簇；后者涉及 Ooguri–Vafa 度量。最后用可构造层、几何 Satake 与正则表示构造 class S 的希格斯分支。[t=00:39:27]–[t=01:04:33]

## 主题小节

### 第 1 节 R 空间、等变同调与 Coulomb 分支的定义（00:00:04–00:11:15）

**本节要回答的问题**

第一讲定义中的空间 $R$ 到底是什么？为什么取 $G(\mathcal O)$-等变 Borel–Moore 同调、再在其上取卷积就能得到坐标环？量子化从何而来？这个定义看得见、看不见哪些结构？

**板书与口述要点**

- 出发点仍是第一讲的数据：$G$ 为复约化群，$M=N\oplus N^*$ 为辛表示；$D=\operatorname{Spec}\mathcal O$、$D^\times=\operatorname{Spec}K$。讲者说，圆盘上的任何 $G$-丛都同构于平凡丛，因此总可以取平凡化。[t=00:00:04]
- $R$ 的原始叙述用了两份圆盘、两个 $G$-丛 $P_1,P_2$、各自的一个 $N$-值截面，以及在穿孔圆盘上的同构 $\mathrm{FI}$，并要求 $\mathrm{FI}$ 把一个截面送到另一个截面。转写中的「$S^1$、$S^2$」在此应是截面 $s_1,s_2$，「FI」是粘合同构 $\varphi$〔?〕。[t=00:02:04]
- 由于 $P_2$ 可假设为平凡丛，固定其平凡化后，条件就是另一个截面在穿孔圆盘上的限制能延拓到圆盘。讲者说，粘合与一个截面已经决定另一个截面；截面在穿孔圆盘上的限制决定其自身，因此不必独立指定第二个截面。[t=00:03:15]
- 讲者说，若忘掉平凡化，就得到较粗的「丛加截面」的模空间；$R$ 是保留平凡化的版本。$G(\mathcal O)$ 作用在这个平凡化上，所以接下来的等同调是 $G(\mathcal O)$-等变的。[t=00:04:47]
- 更精确地说，取 $H_*^{G(\mathcal O)}(R)$，即 $R$ 的等变 Borel–Moore 同调；讲者口述的乘法是卷积乘法，并断言它是交换的。用符号写，主定义为
$$
\mathcal M_C=\operatorname{Spec}H_*^{G(\mathcal O)}(R),\qquad \text{乘法为卷积 }*.
$$
这正是主定理：同调环有限生成、性质良好，故为仿射代数簇的坐标环。[t=00:04:47]–[t=00:05:59]
- 量子化：在圆盘上引入环路旋转（loop rotation）的 $\mathbb C^\times$ 作用；它保持原点，因此与 $G(\mathcal O)$ 合成半直积。取 $G(\mathcal O)\rtimes\mathbb C^\times$（或相应的 $S^1$）等变同调，就得到带参数的环；讲者说明这正是量子化。第一讲已经说过，它给出 $\mathbb C[\hbar]$ 上的代数，取 $\hbar=0$ 回到上述坐标环。[t=00:05:59]–[t=00:08:12]
- 第一条性质是分次。讲者提醒：由于空间与同调都是无穷维的，这里的分次不是通常的非负分次；$\mathbb Z$-分次的两边都可能有非零部分。他明确说这里「稍微作弊」，严格定义分次需要更多小心；但请听众相信它是 $\mathbb Z$-分次，且与乘法相容。这个分次导致 $\mathcal M_C$ 上的 $\mathbb C^\times$ 作用。[t=00:08:12]–[t=00:09:46]
- 物理上还期望一个 $SU(2)$ 作用，用来旋转整个超 Kähler 结构；其子群 $S^1$ 保持一个固定复结构。讲者的关键自白是：这个定义给的是仿射代数簇，他「接触不到超 Kähler 度量」，所以定义里看不到这个 $SU(2)$ 作用；能看见的只是保持复结构的 $S^1$ 作用。「这仍然是一个问题。」[t=00:09:46]–[t=00:10:34]
- 他补充：在例子里，标准的 $SU(2)$ 作用在适当归一化之后与同调分次相符；但这是例子中的观察，不是定义自动给出的结构。[t=00:10:34]–[t=00:11:15]

**关键公式**

$$
D=\operatorname{Spec}\mathcal O,\quad D^\times=\operatorname{Spec}K,\quad
\mathcal O=\mathbb C[[t]],\quad K=\mathbb C((t)),
$$
$$
R=\{(P,s,\tau)\},\qquad
P\to D\ \text{为 }G\text{-丛},\quad
s\in\Gamma\bigl(D,P\times_G N\bigr),\quad
\tau\ \text{为 }P|_{D^\times}\ \text{的平凡化},
$$
$$
\mathcal M_C=\operatorname{Spec}H_*^{G(\mathcal O)}(R),\qquad
H_*^{G(\mathcal O)\rtimes\mathbb C^\times}(R)\ \text{给出 }\mathbb C[\hbar]\text{ 上的量子化}.
$$

整理者按：上式是对讲者口述的整理；$R$ 的条件、$P_1,P_2$ 与 $\varphi$ 的写法转写不完整，应以录像板书为准。一个常用等价模型是固定平凡化后取 $G(K)\times N(\mathcal O)$ 按 $G(\mathcal O)$ 作用的商，作用为 $(g,s)\mapsto(gh^{-1},h\cdot s)$；投影 $R\to\mathrm{Gr}_G$ 即忘掉截面。这是整理者的标准改写，并非逐字板书；$R$ 的纤维是截面空间，不可与 $\mathrm{Gr}_G$ 混同。

**讲者往哪走**

定义与第一批性质（分次、期望的 $SU(2)$ 作用）说完，讲者说「其他性质来自仿射 Grassmann 形上的事实」[t=00:11:15]。下一节转向 $\mathrm{Gr}_G$ 的 $G(\mathcal O)$-轨道分层，并用它把 $R$ 的同调计算化。

### 第 2 节 C* 分级、SU(2) 作用与仿射 Grassmannian 分层（00:11:15–00:20:00）

**本节要回答的问题**

仿射 Grassmann 形上的 $G(\mathcal O)$-轨道由什么参数化？$R$ 怎样按这些轨道分层？每个层的几何是什么？由此得到的 Poincaré 多项式是什么样子？

**板书与口述要点**

- 仿射 Grassmann 形 $\mathrm{Gr}_G=G(K)/G(\mathcal O)$ 带有 $G(\mathcal O)$-作用。讲者说，这些轨道由一个离散集参数化，具体地与支配余权（dominant coweight）双射。[t=00:11:15]–[t=00:11:55]
- 余权是群同态 $\mathbb C^\times\to T$，$T$ 是极大环面。若 $G=\mathrm{GL}_N$，余权由整数向量 $\lambda=(\lambda_1,\dots,\lambda_N)$ 给出，对应 $\operatorname{diag}(t^{\lambda_1},\dots,t^{\lambda_N})$；Weyl 群做置换，支配条件是在 Weyl 轨道中选代表，即 $\lambda_1\ge\cdots\ge\lambda_N$。把 $t^\lambda$ 看作穿孔圆盘上的矩阵值函数，就得到 $\mathrm{Gr}_G$ 中的点。[t=00:11:55]–[t=00:13:53]
- $\mathrm{Gr}_G$ 是这些轨道的并；每个轨道闭包是 Schubert 簇。这里有无穷多个胞腔；讲者说轨道本身「不是真正的胞腔，但非常接近胞腔」。每个轨道还带有到部分旗簇的投影，对应的抛物子群记作 $P_\lambda$；重数决定分块，所有分量互异时 $P_\lambda$ 为 Borel 子群。[t=00:13:53]–[t=00:16:59]
- 忘掉截面便有投影 $\pi:R\to\mathrm{Gr}_G$。把轨道 $\mathrm{Gr}^\lambda$ 的逆像记作 $R_\lambda$。讲者说，这是部分旗簇 $G/P_\lambda$ 上的向量丛全空间；它是无限秩向量丛，使用时要稍加小心。[t=00:15:43]–[t=00:17:00]
- 记 $P_t$ 为 Poincaré 多项式。部分旗簇 $G/P_\lambda$ 的齐性空间只有偶次同调；讲者说把 $R_\lambda$ 看作分层，用 Mayer–Vietoris 计算同调，就得到
$$
P_t\bigl(H_*^{G(\mathcal O)}(R)\bigr)
=\sum_{\lambda\in\Lambda_+}P_t\bigl(H_*^{G(\mathcal O)}(G/P_\lambda)\bigr)\,t^{\delta(\lambda)}.
$$
他指出，有限维情形 $\delta(\lambda)$ 基本上就是该向量丛的秩；此处无限秩，所以要小心定义次数。做法是：$R_\lambda$ 是某个环境向量丛的子丛，两者秩之差有限，$\delta(\lambda)$ 就是那个有限的差。[t=00:17:00]–[t=00:20:00]

**关键公式**

对 $G=\mathrm{GL}_N$，
$$
\Lambda_+=\{(\lambda_1,\dots,\lambda_N)\in\mathbb Z^N:\lambda_1\ge\cdots\ge\lambda_N\},
\qquad
\lambda\leftrightarrow t^\lambda=\operatorname{diag}(t^{\lambda_1},\dots,t^{\lambda_N}),
$$
$$
\mathrm{Gr}_G=\bigcup_{\lambda\in\Lambda_+}\mathrm{Gr}^\lambda,\qquad
R_\lambda=\pi^{-1}(\mathrm{Gr}^\lambda)\longrightarrow G/P_\lambda,
$$
$$
P_t\bigl(H_*^{G(\mathcal O)}(R)\bigr)
=\sum_{\lambda\in\Lambda_+}P_t\bigl(H_*^{G(\mathcal O)}(G/P_\lambda)\bigr)\,t^{\delta(\lambda)}.
$$

整理者按：$\delta(\lambda)$ 在有限秩时等于向量丛的秩，在无限秩时定义为与环境向量丛的秩差；本讲没有写出这个环境向量丛，只说「在某种意义上也是仿射 Grassmann 形上的向量丛」，故这里只给口述定义，不补写精确构造。$P_t$ 中的 $t$ 是分次变量，不是时间。一般约化群应写成 $X_*(T)$ 中的支配余权，讲者没有写出一般形式〔?〕。Mayer–Vietoris 是讲者的概括说法，严格计算应使用分层谱序列。

**讲者往哪走**

有了这个分层与 Poincaré 多项式，讲者说接下来要把它与库仑分支的 Hilbert 级数认出来，并得到 monopole 公式；见下一节。

### 第 3 节 monopole 公式与味的对称性（π1(G) 分级）（00:20:00–00:28:12）

**本节要回答的问题**

第 2 节的 Poincaré 多项式为什么就是库仑分支的 Hilbert 级数？它和物理中的 monopole 公式是什么关系？除了同调次数，还有什么分次？为什么这对应味对称性？

**板书与口述要点**

- 讲者把第 2 节的公式写成对支配余权的组合求和。等变同调环按同调次数的 $\mathbb C^\times$ 作用的特征就是其分次 Hilbert 级数，所以这个组合表达式正是库仑分支的 Hilbert 级数。[t=00:20:00]–[t=00:21:00]
- 这个公式称为 monopole 公式，由 Cremonesi、Zaffaroni 发现。讲者说，他部分地受到他们工作的启发；他的想法是：「这应该是某个簇的同调群」，于是尝试构造一个簇，使它的 Poincaré 多项式重现这个 monopole 公式。这是他认为定义正确的另一项证据。[t=00:21:00]–[t=00:22:25]
- 接着讲另一种分次，他说物理文献中称为 fugacity（逸度）。取 $R$ 的连通分支：$R$ 投影到 $\mathrm{Gr}_G$，纤维是向量空间因而连通；所以 $\pi_0(R)$ 与 $\mathrm{Gr}_G$ 的连通分支相同，也就是 $\pi_1(G)$。讲者说这是熟知的拓扑事实。[t=00:22:26]–[t=00:23:40]
- 因此同调群按 $\pi_1(G)$ 分解，而且卷积乘法与这个分解相容；换言之，$H_*^{G(\mathcal O)}(R)$ 是一个 $\pi_1(G)$-分次代数。于是有一个群作用在谱上：这里的群是 Pontryagin 对偶 $\widehat{\pi_1(G)}=\operatorname{Hom}(\pi_1(G),\mathbb C^\times)$。在 $\mathbb Z$-分次情形，这个作用就是前面的 $\mathbb C^\times$ 作用；在当前情形则是味道对称性的作用。[t=00:23:40]–[t=00:24:37]
- 若 $G$ 半单，$\pi_1(G)$ 是有限循环群，其对偶也是有限群，这个作用「不那么有意思」。例如 $G=\mathbb C^\times$ 时 $\pi_1(G)=\mathbb Z$，其对偶是 $\mathbb C^\times$；讲者说这时应自然地把它看作对偶环面，因而有环面作用，是有意思的情形。[t=00:24:37]–[t=00:25:35]
- 讲者用 $G=\mathbb C^\times$ 的同调例子核对分次与作用。$N=0$ 时，库仑分支是 $\mathbb C\times\mathbb C^\times$；$N=\mathbb C$（一维）时是 $\mathbb C\times\mathbb C$，转写如此〔?〕。第一种情形 $\mathrm{Gr}_{\mathbb C^\times}$ 就是整数集，记 $R_n$ 为相应分支的基本类，分次为 $n$；$W$ 是一点的等变同调生成元。讲者说 $\mathbb C^\times$ 只作用在第二个因子上。第二种情形 $X=R'_1$、$Y=R'_{-1}$，权为 $1,-1$，因此是 $\mathbb C^2$ 上的双曲 $\mathbb C^\times$ 作用。[t=00:25:35]–[t=00:28:12]

**关键公式**

$$
\operatorname{Hilb}_t\mathcal O(\mathcal M_C)
=P_t\bigl(H_*^{G(\mathcal O)}(R)\bigr)
=\sum_{\lambda\in\Lambda_+}P_t\bigl(G/P_\lambda\bigr)\,t^{\delta(\lambda)},
$$
$$
H_*^{G(\mathcal O)}(R)
=\bigoplus_{\gamma\in\pi_1(G)}H_\gamma,
\qquad
\widehat{\pi_1(G)}\ \text{作用在 }\mathcal M_C,
$$
$$
N=0:\quad
H_*^{G(\mathcal O)}(\mathrm{Gr}_{\mathbb C^\times})
\cong\mathbb C[W]\otimes\mathbb C[R_1^{\pm1}],
\quad R_nR_m=R_{n+m},
$$
$$
N=\mathbb C:\quad
X=R'_1,\quad Y=R'_{-1},\quad
\operatorname{wt}(X)=1,\quad \operatorname{wt}(Y)=-1
\quad(\text{双曲 }\mathbb C^\times\text{ 作用}).
$$

整理者按：Hilbert 级数公式把 $H_*^{G(\mathcal O)}(R)$ 按同调次数分次；讲者反复提醒这个分次允许负次数，且无限维同调的分次定义并非不言而喻，所以这里不宜把它当成收敛的幂级数计算。$N=\mathbb C$ 时讲者口述的谱是「$\mathbb C\times\mathbb C$」，但第一讲与上下文的结论是 $\mathbb C^2$，本笔记按 $\mathbb C^2$ 处理〔?〕。$W$ 的确切次数、$X,Y$ 权重符号，讲者只用口头带过；本笔记只记录「两个因子」与「权 $1,-1$」两点结构信息。monopole 公式的标准形式一般带与规范群、物质表示有关的权重与归一化；本讲只给出「对支配余权求和」的骨架，引用时须查原论文。

**讲者往哪走**

同调情形的两个例子核对完毕，讲者说下一张幻灯片要回到四维理论：把等变同调换成等变 K 理论，并说明它与四维、class S 和 Hitchin 的联系。[t=00:28:13]

### 第 4 节 K-理论 Coulomb 分支与 4d / class S、Hitchin 的联系（00:28:13–00:39:24）

**本节要回答的问题**

若把等变同调换成等变 K 理论，会得到什么？为什么讲者说这与四维理论、class S 理论有关？Hitchin 模空间与 Higgs 丛在其中扮演什么角色？定义能看到哪些复结构？

**板书与口述要点**

- 讲者先作四维附注：同一数据 $(G,M)$ 也定义四维 $N=2$ 理论，并有「四维库仑分支」（更精确地说是 $R^3\times S^1$ 上）的概念。他提到 u 平面：它是向量空间，也被称为库仑分支，但那是 $R^4$ 的；u 平面上有椭圆纤维化，其全空间对应 $R^3$（或 $R^3\times S^1$）的库仑分支。口述省略，转写为「Coulomb branch for $R^3$ equals this one」〔?〕。[t=00:28:13]–[t=00:30:00]
- 回到构造：把 $R$ 的等变同调群换成 $R$ 的等变 K 理论群 $K^{G(\mathcal O)}(R)$。它仍有卷积乘法、仍是交换的，因此可以取谱，记作 $\mathcal M_C^K$，称 K 理论库仑分支。讲者说它「事实上就是这个库仑分支」，但马上补充「对这个陈述必须小心」。[t=00:30:00]–[t=00:32:04]
- 三维与四维的区别：三维情形期望库仑分支是超 Kähler 的，并且有旋转整个超 Kähler 结构的 $SU(2)$ 作用；四维情形则只期望 $S^1$ 作用。在超 Kähler 流形中，复结构由 $S^2$ 参数化，$S^1$ 作用只是旋转这个 $S^2$。[t=00:32:04]
- 这与 Hitchin 系统、Higgs 丛模空间相似：Hitchin 模空间是超 Kähler 的，数据是 Riemann 面上的一对向量丛与 Higgs 场，$\mathbb C^\times$ 作用由 $\lambda\cdot(E,\varphi)=(E,\lambda\varphi)$ 给出。[t=00:32:04]–[t=00:34:05]
- 作为 Higgs 丛的复结构，对应超 Kähler $S^2$ 中的北极或南极；其余所有复结构都是等价的，且同构于表示空间 $\operatorname{Rep}(\pi_1(\Sigma),G)/G$，即特征簇（character variety）。[t=00:34:09]–[t=00:35:01]
- 这不只是类比：从六维 $(2,0)$ 理论沿 Riemann 面 $\Sigma$ 紧化得到一个四维理论；一般它不是规范理论，但它的库仑分支正是 Higgs 丛模空间。因此，至少在 class S 情形，这个等同是确切的；讲者说一般情形也期望成立。[t=00:35:01]–[t=00:36:06]
- 但讲者再次强调：按照他的定义，这只是一个仿射代数簇；定义不能说明任何超 Kähler 结构。他重复说，已经强调过好几次，「我们的定义不能对超 Kähler 结构说出任何东西」。[t=00:36:06]–[t=00:36:51]
- 更深一层的期待：讲者说这个说法是从 Gaiotto 那里学来的。库仑分支上的「一般复结构」对应超对称规范理论；而 Nekrasov 配分函数、瞬子计数的信息编码在一个特殊的复结构中，即可以定义 Hitchin 纤维化的那个复结构。换到另一个复结构，这个复代数簇就完全不知道瞬子配分函数；所以要用它说有用的话，必须理解库仑分支上的其他复结构，而讲者说此刻不知道如何定义它们。[t=00:36:51]–[t=00:38:48]
- 三维情形稍好：所有复结构在 $SU(2)$ 作用下等价，所以可以挑一个；虽然仍看不到超 Kähler 结构，但至少能看到所有复结构。四维则不那么好。[t=00:38:48]–[t=00:39:24]

**关键公式**

$$
\mathcal M_C^K=\operatorname{Spec}K^{G(\mathcal O)}(R),
\qquad
\text{Hitchin 数据 }(E,\varphi),\quad \lambda\cdot(E,\varphi)=(E,\lambda\varphi),
$$
$$
\mathcal M_{C,\,\text{class S}}\simeq \mathcal M_{\text{Higgs 丛}}(\Sigma,G),
\qquad
\text{其他复结构}\ \simeq\ \operatorname{Rep}\bigl(\pi_1(\Sigma),G\bigr)/\!/G.
$$

整理者按：讲者说 K 理论库仑分支「事实上就是这个库仑分支」，但没有给出完整对应陈述；从上下文看，他是在把它与四维 $R^3\times S^1$ 的库仑分支对应，故加了「必须小心」。本笔记把 $\mathcal M_C^K$ 单列，不把它与三维的 $\mathcal M_C$ 混同。特征簇记号 $\operatorname{Rep}(\pi_1(\Sigma),G)/\!/G$ 是整理者按「模共轭」补出的标准写法〔?〕。本节「四维」「三维」切换频繁，且涉及 u 平面与椭圆纤维化，转写多处含混；凡「哪个空间等于哪个库仑分支」的精确陈述，应以录像板书或讲者论文为准。另，第 1 讲曾提到箭图规范理论中这套定义可显式计算；本讲没有回到那项检验。

**讲者往哪走**

讲者说「总之，我给出例子，对应我解释过的两个例子」[t=00:38:48]。下一节给出 $G=\mathbb C^\times$ 在 K 理论下的两个计算，并引入 Ooguri–Vafa 度量。

### 第 5 节 例：G=C* 的 K-理论 Coulomb 分支与 Ooguri–Vafa 度量（00:39:27–00:48:41）

**本节要回答的问题**

$G=\mathbb C^\times$ 时，K 理论定义给出什么环和什么簇？它与同调情形的两个例子差别在哪里？Ooguri–Vafa 度量在哪里出现，讲者还弄清了什么？

**板书与口述要点**

- 第一个例子仍是 $G=\mathbb C^\times$、$N=0$。空间本身与前面相似：$\mathrm{Gr}_{\mathbb C^\times}$ 是整数集；考虑 $G(\mathcal O)$ 的等变 K 理论，它按分支分解为点的等变 K 理论。[t=00:39:27]–[t=00:40:00]
- 记这些类为 $R_n$。讲者提醒：同调情形里 $R_n$ 是基本类；在 K 理论里，$R_n$ 是点的结构层。乘法仍是 $R_nR_m=R_{n+m}$，但点上的因子改了：$K^{G(\mathcal O)}(\mathrm{pt})$ 是 $\mathbb C^\times$ 的表示环，即 Laurent 多项式环 $\mathbb C[W,W^{-1}]$。前面同调情形是 $\mathbb C[W]$，现在 $W$ 必须可逆；$W$ 是权 $1$ 的标准表示，$W^{-1}$ 是权 $-1$ 的表示。[t=00:40:01]–[t=00:41:18]
- 于是 $N=0$ 时，K 理论库仑分支不再是 $\mathbb C\times\mathbb C^\times$，而是 $(\mathbb C^\times)^2$。讲者把它描述为 $\mathbb R^2\times S^1\times S^1$，带平坦度量；Hitchin 纤维化此时只是到 $\mathbb R^2$ 的投影，纤维是环面；识别周期后可以看作椭圆纤维化。[t=00:41:18]–[t=00:42:40]
- 第二个例子取 $N=\mathbb C$（一维）。讲者说 R 的纤维随 $n$ 变化，正负情形不同，具体细节转写不清〔?〕。K 理论群由 $K^{G(\mathcal O)}(\mathrm{pt})$ 与相应的 $R'_n$ 组成；带撇的 $R'_n$ 表示用纤维代替点。和前面一样，关键在算乘积 $R_1R_{-1}$。[t=00:42:40]–[t=00:44:56]
- 在同调情形，$R_1R_{-1}=W$，这相当于计算子丛的 Poincaré 对偶。在 K 理论中必须把 Poincaré 对偶换成结构层／Koszul 解消；讲者说，这给出 $R_1R_{-1}=1-W$。其中 $1-W$ 来自 $\mathbb C$ 中原点的结构层（Koszul 解消）。[t=00:43:35]–[t=00:44:56]
- 他把两个生成元写成 $X,Y$。环由 $X,Y,W$ 生成，$W$ 可逆，关系是 $XY=1-W$。消去 $W$ 后得到 $\mathbb C[X,Y,(1-XY)^{-1}]$；这要求 $1-XY$ 可逆，即 $1-xy\ne0$，所以谱是 $\mathbb C^2$ 中的一个开子簇。讲者说这就是 K 理论库仑分支的一个描述，其谱在 $\mathbb C^2$ 中。[t=00:44:56]–[t=00:46:00]
- 这个开子簇是四维超 Kähler 流形；四维超 Kähler 的例子不多。讲者说存在所谓的 Ooguri–Vafa 度量，它是这里的一个超 Kähler 度量；特别地，它的另一个复结构中可以看到椭圆纤维化。[t=00:45:53]–[t=00:47:15]
- Ooguri–Vafa 度量是这个 Hitchin 模空间的局部模型，原点处有奇异纤维；与 Hitchin 纤维的类比是目标空间为圆盘，上有椭圆纤维化。[t=00:47:15]–[t=00:48:00]
- 讲者最后不确定：这个仿射簇是否就是「带一般超 Kähler 结构的 Ooguri–Vafa 度量」？他说需要看差别，如果看论文明天再解释；这是他明确留下的比较问题。[t=00:48:00]–[t=00:48:41]

**关键公式**

$$
K^{G(\mathcal O)}(\mathrm{pt})\cong\mathbb C[W,W^{-1}],
\qquad
R_nR_m=R_{n+m},
$$
$$
N=0:\quad
K^{G(\mathcal O)}(\mathrm{Gr}_{\mathbb C^\times})
\cong\mathbb C[W,W^{-1}]\otimes\mathbb C[R_1^{\pm1}],
\qquad
\mathcal M_C^K\cong(\mathbb C^\times)^2,
$$
$$
N=\mathbb C:\quad
X,Y,\quad W\ \text{可逆},\quad
XY=1-W,
\qquad
K^{G(\mathcal O)}(R)\cong\mathbb C[X,Y,(1-XY)^{-1}],
$$
$$
\mathcal M_C^K\cong\{ (x,y)\in\mathbb C^2:1-xy\ne0\}.
$$

整理者按：K 理论中的关系 $R_1R_{-1}=1-W$ 来自把同调的 Poincaré 对偶换成 K 理论的 Koszul 解消；讲者只口述「origin in $\mathbb C$ 的结构层」，本笔记补出「Koszul 解消」这个标准名称，具体符号与归一化以录像板书为准。$N=0$ 的 K 理论库仑分支是 $(\mathbb C^\times)^2$；同调情形则是 $\mathbb C\times\mathbb C^\times$，两者不能混同。Ooguri–Vafa 度量与一般超 Kähler 结构的比较，讲者本人公开表示不确定，本笔记不替他把结论定死；这是全讲最清楚的开放问题之一。

**讲者往哪走**

讲者说「好，所以这是关于 K 理论库仑分支的」[t=00:48:41]。接着他说还剩十分钟，转向没有拉氏量的 class S 理论的 Higgs 分支构造。[t=00:48:46]

### 第 6 节 无拉氏量的 class S 理论：Higgs 分支的范畴化雏形（00:48:46–00:59:10）

**本节要回答的问题**

对没有拉氏量的 class S 理论，如何谈它的希格斯分支？为什么这里要改用对偶化复形与可构造层，而不是直接取同调？这一构造与规范理论中使用的 $R$ 是什么关系？

**板书与口述要点**

- 讲者说，最后十分钟解释没有拉氏量的理论——即来自六维 $(2,0)$ 理论的理论——的库仑分支与希格斯分支。他的构造其实并不真的需要量子场论的拉氏量描述。Class S 理论由六维 $(2,0)$ 理论沿可能有穿孔的 Riemann 面紧化得到。[t=00:48:46]–[t=00:50:51]
- 四维 class S 理论的库仑分支同构于 Higgs 丛模空间，这已在上节说明。但这里他感兴趣的却是希格斯分支；他说这是 Moore 与 Tachikawa 提出的问题：给出希格斯分支的严格构造并检验预期性质。他声明不会解释这些预期性质是什么。[t=00:51:47]–[t:00:52:29]
- 希格斯分支被期望独立于 Riemann 面的复结构；因此只需构造 $\sigma=\mathbb P^1$ 上少数穿孔的情形。转写含混地说「$0$ 和 $1$ 和 $2$，或许 $0$ 和 $3$ 个穿孔」〔?〕，先处理球面上的基本构件，再沿边界粘合。[t=00:52:33]–[t:00:54:11]
- 关键观察来自规范理论的旧语言：$R$ 投影到 $\mathrm{Gr}_G$，同时投影到点。讲者说，上世纪人们已注意到，与其只取抽象同调，不如取相对同调；并且一切都应等变地理解。于是他取 $R$ 上的对偶化复形 $\omega_R$，先推前到仿射 Grassmann 形，再推前到点；取上同调就恢复原空间的等变同调。[t=00:54:12]–[t:00:57:27]
- 具体地，若 $\pi:R\to\mathrm{Gr}_G$，则 $\pi_*\omega_R$ 位于 $G(\mathcal O)$-等变可构造层的导出范畴中。可构造层是局部系统的推广：普通局部系统局部常值，这里只在每个分层上局部常值。[t=00:55:49]–[t:00:57:27]
- 这个导出范畴不是阿贝尔的，但包含阿贝尔子范畴——等变反常层（perverse sheaf）。卷积乘法在这个范畴上给出幺半结构；且若按 $\mathrm{Gr}_G$ 的轨道分解，$\pi_*\omega_R$ 在每条轨道上像是局部常值向量丛。[t=00:57:27]–[t:00:59:10]

**关键公式**

$$
\pi:R\longrightarrow\mathrm{Gr}_G,\qquad
p:R\longrightarrow\mathrm{pt},\qquad
\mathcal A:=\pi_*\omega_R\in
D^{\mathrm{constr}}_{G(\mathcal O)}(\mathrm{Gr}_G),
$$
$$
p_*\omega_R\ \text{的等变上同调}\ \simeq H_*^{G(\mathcal O)}(R),
\qquad
\mathrm{Perv}_{G(\mathcal O)}(\mathrm{Gr}_G)
\subset D^{\mathrm{constr}}_{G(\mathcal O)}(\mathrm{Gr}_G).
$$

整理者按：这是讲者口头构造的范畴化改写。把等变 Borel–Moore 同调看成 $p_*\omega_R$ 的等变上同调，是标准做法；讲者用「相对同调」「对偶化复形」与「可构造层」三种说法描述同一件事。$D^{\mathrm{constr}}_{G(\mathcal O)}(\mathrm{Gr}_G)$ 记 $G(\mathcal O)$-等变可构造层导出范畴；严格定义以讲者论文为准。讲者说 $\pi_*\omega_R$「在每个轨道上像是局部常值向量丛」，这是直观描述；在导出范畴中它是一个复形，未必是单只层。

**讲者往哪走**

有了这个范畴，讲者说下一步是把它写成交换环对象，并引用几何 Satake。见下一节。

### 第 7 节 几何 Satake、对偶群与 Higgs 分支构造（00:59:10–01:04:33）

**本节要回答的问题**

可构造层导出范畴中的卷积在表示论里对应什么？几何 Satake 给出的是什么等价？如何不借助 $R$、只在这个范畴里定义一个「环对象」，从而得到 class S 理论的希格斯分支？这套构造还缺什么？

**板书与口述要点**

- 讲者说，前面的对象有卷积乘法；用这个范畴的语言，$\pi_*\omega_R$ 连同卷积是交换环对象：有交换、结合的乘法 $\mathcal A*\mathcal A\to\mathcal A$。他说「与其引入空间 $R$，也许只需在这个范畴中给一个交换环对象，就能定义（这里的）希格斯分支」；这是看待希格斯分支的新定义方式。[t=00:59:10]–[t=01:01:56]
- 这个范畴在几何表示理论中已被研究。讲者说出著名的几何 Satake（geometric Satake）等价：$G(\mathcal O)$-等变反常层构成的幺半范畴，等价于 Langlands 对偶群 $\widehat G$ 的有限维表示范畴；幺半结构对应张量积。讲者强调这是非常非平凡的陈述：$\widehat G$ 通常由 $G$ 经过某个组合小工具定义，而这里给出的是概念性的解释。[t=01:01:58]–[t:01:03:08]
- 在这个表示范畴（或其适当完备化）中有一个环对象：取 $\widehat G$ 的正则表示；环的乘法由群的乘法（正则表示上的卷积）给出，幺半结构就是张量积。[t=01:03:09]–[t:01:03:52]
- 最后，讲者说基于这个正则表示，可以在这个范畴中取某个乘积，构造出新的交换环对象；然后套用前面的构造，就得到 class S 理论的希格斯分支。他在这里收尾，说「我必须结束了，谢谢大家的关注」。[t=01:03:52]–[t:01:04:33]
- 但结束时他留下严重保留：新构造的代数性质还不知道；正规性不知道，有限生成性也不知道，只对 $A$ 型检查过。转写此处出现「Coulomb branch」字样，上下文却在讲希格斯分支，所指待核〔?〕。[t=01:03:52]–[t:01:04:33]

**关键公式**

$$
\mathrm{Perv}_{G(\mathcal O)}(\mathrm{Gr}_G)\simeq\operatorname{Rep}(\widehat G),
\qquad
\mathcal A*\mathcal A\longrightarrow\mathcal A\ \text{（交换、结合）},
$$
$$
\text{环对象：}\ \widehat G\ \text{的正则表示（或适当完备化）},\qquad
\text{乘法由群乘法／卷积给出}.
$$

整理者按：几何 Satake 的准确表述是「$G(\mathcal O)$-等变反常层范畴到有限维 $\widehat G$-表示范畴的幺半等价」，不是把导出范畴整体等同于表示范畴；讲者口述用的是「this monoidal category」，本笔记按标准陈述写明。正则表示是否有限维取决于 $\widehat G$；讲者说要用其合适完备化，故这里不把它当有限维表示对象。最后一步只给出思路，没有写出具体是哪一个乘积、对哪些穿孔与边界条件成立；本笔记不补写。

**讲者往哪走**

讲者在本讲的最后一句是「我必须结束了，感谢关注」。关于 Ooguri–Vafa 度量的精确比较，他先前说要看论文后在下一讲解释 [t=00:48:00]–[t=00:48:41]；class S 希格斯分支的构造也只是在此开了一个头。

## 本讲留下的问题

1. **超 Kähler 结构与 $SU(2)$ 作用仍不可见。** 讲者反复承认，定义给出的是仿射代数簇，接触不到超 Kähler 度量，因而看不到旋转整个超 Kähler 结构的 $SU(2)$ 作用；只能看到保持一个复结构的 $S^1$／分次作用 [t=00:09:46]–[t=00:11:15]、[t=00:36:06]–[t=00:36:51]。这是整个定义最根本的限制，不是技术细节。
2. **$\mathbb Z$-分次的严格定义未给出。** 由于同调群来自无穷维空间，分次不是非负分次，讲者明确说此处「稍微作弊」[t=00:08:12]。$R$ 的等变 Borel–Moore 同调在无穷维情形下如何取分次，本讲没有定义。
3. **$R$ 的精确定义与卷积的严格构造仍被推后。** 本讲只是重述 $R$（$G$-丛、截面、平凡化或粘合），转写对条件、$S^1,S^2$（截面）与 $\mathrm{FI}$ 的记号多有含混；卷积乘法在 $R$ 奇异时需 Poincaré 对偶，讲者未在本讲展开，第一讲也明确说「我不讲那部分」。[t=00:00:04]–[t=00:05:59]
4. **$\delta(\lambda)$ 与无限秩向量丛的「次数」缺严格定义。** 公式中 $t^{\delta(\lambda)}$ 依赖于无限秩向量丛与环境向量丛的秩差；讲者说必须小心，但只给了概念 [t=00:18:18]–[t=00:20:00]。
5. **monopole 公式只被引用，未被证明。** 本讲把它作为支持定义的证据，并说构造 $R$ 的动机之一是重现 Cremonesi–Zaffaroni 的公式；但没有证明两者恒等的全部一般性 [t=00:21:00]–[t=00:22:25]。
6. **K 理论库仑分支与四维／三维的对应需要精确化。** 讲者说 K 理论版本「事实上就是这个库仑分支」，又说「必须小心」；三维 $SU(2)$ 与四维 $S^1$ 的差别、u 平面、$R^3\times S^1$ 与 $R^4$ 的取舍，本讲只作口头说明 [t=00:30:00]–[t=00:34:09]。
7. **Nekrasov 配分函数所在的特殊复结构可否被定义，是核心难题。** 讲者说，一般复结构下簇不知道瞬子配分函数；要得到有用的陈述，需要理解库仑分支上的其他复结构，而他「此刻不知道如何定义它们」[t=00:36:51]–[t=00:38:48]。
8. **Ooguri–Vafa 度量与仿射簇的比较未决。** 讲者问这个仿射簇是否是带一般超 Kähler 结构的 Ooguri–Vafa 度量，自己说不确定，需要看论文后再说 [t=00:48:00]–[t=00:48:41]。这是本讲最明确留给下一讲的问题。
9. **class S 希格斯分支的环对象构造远未闭合。** 最后一步「取正则表示、在范畴中取乘积、得到希格斯分支」只给出纲领；具体穿孔与粘合如何对应、选哪个乘积，未写出 [t=00:59:10]–[t=01:04:33]。
10. **规范性与有限生成性未知。** 讲者在结尾说不知道新构造的正规性，甚至不知道有限生成性，只对 $A$ 型检查过 [t=01:03:52]–[t=01:04:33]。这比对同调情形的已知主定理（有限生成）更弱。

## 术语与记号

| 术语/记号 | 本讲中的含义（附说明） |
| --- | --- |
| $N$、$M$ | $N$ 为复表示，$M=N\oplus N^*$ 为相应辛表示；本讲输入数据为 $(G,M)$，主要例子 $G=\mathbb C^\times$。 |
| $G(\mathcal O)$ | 圆盘上的环路群；作用在 $R$ 的平凡化上，等变同调／等变 K 理论都取关于它的等变。 |
| $R$ | 「$G$-丛＋$N$-值截面＋平凡化／粘合」的模空间（讲者口述的细节未完全展开）；投影到仿射 Grassmann 形。 |
| $\mathrm{Gr}_G$ | 仿射 Grassmann 形 $G(K)/G(\mathcal O)$；$M=0$ 时的底空间。 |
| $G(\mathcal O)$-轨道 $\mathrm{Gr}^\lambda$ | 由支配余权 $\lambda$ 参数化；闭包为 Schubert 簇。 |
| 支配余权 $\Lambda_+$ | 余权 $\mathbb C^\times\to T$ 的 Weyl 轨道代表；$\mathrm{GL}_N$ 时为递减整数向量。 |
| $H_*^{G(\mathcal O)}(R)$ | 等变 Borel–Moore 同调；卷积乘法使其成为交换代数。 |
| 卷积代数／卷积乘法 $*$ | 由三份圆盘沿穿孔圆盘粘合、投影与推前定义；本讲只重述，不证明细节。 |
| $\mathcal M_C$ | 库仑分支，$\operatorname{Spec}H_*^{G(\mathcal O)}(R)$；主定理说它是有限生成的仿射代数簇。 |
| 环路旋转（loop rotation） | 圆盘上的 $\mathbb C^\times$ 作用；并入 $G(\mathcal O)$ 得半直积，等变同调给出 $\mathbb C[\hbar]$-量子化。 |
| 超 Kähler 结构 / $SU(2)$ 作用 | 物理上期望 $SU(2)$ 旋转复结构 $S^2$；定义只看到 $S^1$，看不到度量。 |
| monopole 公式 | Cremonesi–Zaffaroni 的 Hilbert 级数公式；本讲把它的求和写成支配余权求和，作为 $\mathcal M_C$ 的 Hilbert 级数。 |
| 味对称性（flavor symmetry） | 由 $\pi_1(G)$ 分次给出的对称性；对偶群 $\widehat{\pi_1(G)}$ 作用在谱上，物理称 fugacity。 |
| $K^{G(\mathcal O)}(R)$ | 等变 K 理论；同样有交换卷积乘法与谱，称 K 理论库仑分支 $\mathcal M_C^K$。 |
| u 平面 | 四维 $N=2$ 理论中 $R^4$ 的库仑分支；讲者用它对照 $R^3\times S^1$ 的库仑分支与椭圆纤维化。 |
| Hitchin 模空间 | 超 Kähler 模空间，参数化 $(E,\varphi)$，$\mathbb C^\times$ 作用 $\lambda\varphi$；与 Higgs 丛模空间相关。 |
| Higgs 丛模空间 | class S 理论（四维）的库仑分支；不同复结构又给出特征簇。 |
| 特征簇（character variety） | $\operatorname{Rep}(\pi_1(\Sigma),G)/G$；讲者说它是 Higgs 丛模空间中除南北极外的一般复结构。 |
| 对偶化复形 $\omega_R$ | $R$ 上的对偶化复形；推前到点给出 Borel–Moore 型同调，也是后面范畴化构造的起点。 |
| 可构造层导出范畴 | $G(\mathcal O)$-等变可构造层的导出范畴；非阿贝尔，含反常层阿贝尔子范畴，卷积给出幺半结构。 |
| 反常层（perverse sheaf） | 等变反常层；本讲说它是该导出范畴中的阿贝尔子范畴，卷积乘法在其中可谈。 |
| 几何 Satake 等价 | $G(\mathcal O)$-等变反常层范畴 $\simeq$ Langlands 对偶群 $\widehat G$ 的有限维表示范畴；幺半结构对应张量积。 |
| 正则表示 | $\widehat G$ 的正则表示（或适当完备化）；借群乘法给出表示范畴中的交换环对象。 |
| class S 理论 | 六维 $(2,0)$ 理论沿 Riemann 面紧化所得四维 $N=2$ 理论；一般没有拉氏量。 |

## 方法与可信度

**材料与流程.** 本笔记依据第 2 讲的英中对照语料（59 块、7 个主题小节）写成。语料由 96 段原始 ASR 经纠错表修正、1 段人工改写、按 240 秒切块、6 批翻译得到；没有官方讲义，故无页码或板书页锚点，时间锚点均取自语料块起点。讲者的公式与定理表述以转写为准；凡讲者只用口述、板书未见的公式，均在「整理者按」中说明来源与不确定处。讲者的相关论文（Braverman–Finkelberg–Nakajima 系列及 Nakajima 的综述）只用于核对术语与标准陈述，不把论文内容冒充本讲板书。

**录像与质量.** 录像为 Bilibili 的 BV1u64y1d7QH（P2），投稿清晰度只有 480p；画面中板书约 852×480，小字、上下标与局部擦写难以从转写中确认。本笔记的质量等级为 **B**：依据纠错后的 ASR 与英中对照写成。引用公式前请回原录像或讲者论文核对。

**已知识别问题与修正.**

- **纠错表**：`BLK-006_p02_fixes.tsv` 共 135 条。典型修正包括 Ravioli→R、modular stack→moduli stack、equivalent homology→equivariant homology、equivalent K theory→equivariant K-theory、while group→Weyl group 等；只改专名、术语与数学词，不改口语。[t=00:00:04] 起。
- **一段人工改写**：ASR 第 20 段（约 [t=00:13:53]–[t=00:15:40]）原始识别陷入重复循环「that you have to have, you have to have, …」，无法使用。整理流程依 `BLK-006_p02_overrides.json` 将其整段人工改写为「The affine Grassmannian is the union of these G(O)-orbits. The closure of each orbit is a Schubert variety.」；这是全讲唯一一段人工改写，直接决定本节分层叙述的可读性，属于必须声明的干预。
- **$S^1,S^2$ 的记号冲突**：本讲同时使用 $S^1$（环面／等变子群）、$S^2$（球面／复结构参数空间）与截面 $s_1,s_2$；第 1 节定义 $R$ 时的「$S^1,S^2$」从上下文看应指截面。本笔记在涉及 $R$ 的地方按截面理解，并在正文标〔?〕；保留原转写中的球面、圆周记号，以免混淆几何对象。
- **其余不确定处**：$R$ 的精确条件与两张圆盘数据的处理；$\delta(\lambda)$ 的环境向量丛与次数定义；第 3 节 $N=\mathbb C$ 的「$\mathbb C\times\mathbb C$」是否应为 $\mathbb C^2$；第 4 节 u 平面、$R^3\times S^1$、$R^4$ 与椭圆纤维化的对应；第 5 节 K 理论关系式的符号与归一化；第 6 节「$\mathbb P^1$ 上 0、1、2 或 3 个穿孔」的准确措辞；第 7 节最后「Coulomb branch」字样的指称。这些均已就地标〔?〕或写入「整理者按」，但不影响本讲的三条主线（定义与性质、K 理论例、class S Higgs 分支）的叙述。

**完成度.** 主题小节 7 个，覆盖全部 59 块；首块起于 00:00:04，末块止于 01:04:33，覆盖开场与结尾；本笔记共 7975 个汉字（按 CJK 统一表意文字计，不含标点、拉丁字母与公式）。
