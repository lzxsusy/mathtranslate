# BLK-005 第 3 讲笔记：多分拆上的测度、重言复形与规范理论局域化

## 元数据

| 项目 | 内容 |
|---|---|
| 课程 | Nikita Nekrasov, *Integrable many-body systems and gauge theories*（5 讲） |
| 讲次 | 第 3 讲（3/5） |
| 日期 | 2024-07-03（周三）11:00–12:30 |
| 时长 | 01:30:55 |
| 录像 | Bilibili BV16f421z7G7 |
| 系列 | BIMSA BMPSW-2024（Beijing Summer Workshop in Mathematics and Mathematical Physics）黑板讲座 |
| 地点 | 北京雁栖湖应用数学研究院（BIMSA）A6-101 |
| 主讲 | Nikita Nekrasov |
| 整理依据 | 原始 ASR（137 段）、联络表（每 240 s 一帧，共 23 帧）、按需抽帧、伴行讲义 Chaban–Nekrasov, arXiv:2512.23099v2 |

## 导读

本讲是课程从“规范理论/可积多体”转向“分拆测度/局域化”的转折点：先用杨图、单项式理想和重言复形复习分拆的组合与上同调，再把 4、5、6 维超对称规范理论的瞬子局域化写成多分拆上的测度，给出 A_0-hat 例子、N=1 求和、Plancherel 极限、Hilbert 概形与 N=2 共形块的接口。讲者最后把可观测量的 KZ/BPZ 方程、自旋链、Seiberg–Witten 预势和谱曲线串成一张路线图。整理者判断：本讲的核心不是某个最终公式，而是“边界盒子 = 生成元/关系”以及“s_λ 的虚拟特征标 = 重言复形的 Euler 特征”这套翻译语言。

## 论证线

1. 杨图的外边界与内边界分别对应单项式理想 J_λ 的生成元与关系，且 #∂+λ − #∂−λ = 1。 [t=00:04:00]
2. 特征标 χ_λ(q1,q2) 经 s_λ = 1 − (1−q1)(1−q2)χ_λ 变换后，正好分解为 ∂+ 与 ∂− 两类盒子的虚拟特征标。 [t=00:12:00]
3. 分拆的重言复形把 s_λ 范畴化：讲者把外/内边界分别识别为 H^1 与 H^0（其度数约定与 ChN 相差一次平移〔?〕）。 [t=00:25:30]
4. 4/5/6 维超对称规范理论经两次局域化（先到瞬子模空间，再取不动点）给出多分拆上的测度；三种上同调理论只替换 θ 函数。 [t=00:40:50]
5. A_0-hat 测度是 θ 函数的双重乘积，参数含 a_α、ε_i（Σε_i=0）与 q=e^{2πiτ}；N=1 时化为对单个杨图的求和，并具有 ε1↔ε2、ε3↔ε4 的对称性。 [t=00:50:20]
6. 有理情形 θ(x)=x 下 N=1 求和有闭式 ∏(1−q^n)^{−(ε3+ε1)(ε3+ε2)/(ε1ε2)}；ε3=0 时完全抵消为均匀测度，重现 Euler 分拆生成函数的计算。 [t=01:03:00]
7. 取 ε3→∞、q→0、ε1+ε2→0 并固定 Λ²=ε3²q，得到 Plancherel 测度与钩长公式；再取 ℏ→0 即 Vershik–Kerov 极限形状。 [t=01:08:30]
8. N=2 配分函数是带一个 puncture 的椭圆曲线上 2d CFT（Liouville + free boson）的共形块；q 为椭圆曲线模参数，次日将引入 qq-character。 [t=01:16:30]

## 主题小节

> 分节说明：本笔记正文将 `sections.json` 的 §3 与 §4 合并叙述，故正文为 8 个主题小节；大纲共 9 节，块级对应以 `source/p03/BLK-005_p03_notes_map.md` 为准。

### 1. 开场：从 4/5/6 维超对称规范理论到多分拆上的测度（00:00–03:55）

**本节要回答的问题**：为什么一门讲可积多体的课要突然讲分拆和概率测度？

**板书与口述要点**：讲者说今天“翻页”，引入一批新角色，希望最终把它们与课程前半段的角色重新会合。主体是 4、5、6 维的超对称规范理论；把细节略去后，它给出一类统计模型（讲者先说 “statistical mechanical models”，又省略 “mechanical”），具体就是多分拆集合上的概率测度，或更准确地说是“复化概率测度”。测度依赖许多参数，因此需要花时间介绍。讲者提到这与校内其他报告的联系：刚到的 Shlosman 的报告、Veselov 的报告、另一位讲者的报告（ASR 记作 “Professor Kunkov”，姓名待核〔?〕），以及昨天 Olshanski 的报告。联络表 00:00–04:00 显示黑板标题 “Statistical models”，下一行 “measures on the set of multi-partitions”，上方有 “Cl…” 及向下箭头（整理者按：疑为 “Class of statistical models”，字迹被遮挡〔?〕）。

**关键公式**：本段尚无板书公式。口述的随机变量集合是
\[
(\lambda^{(\alpha)})_{\alpha\in A},\qquad \lambda^{(\alpha)}\in\Pi,
\]
其中 \(A\) 是有限指标集。整理者按：对照 ChN §6.4 p.26 对多分拆空间 \(\{\lambda^{(\alpha)}\}_{\alpha\in A}\) 的定义。

**留下的东西**：测度的精确定义、参数和来源都待给出；今天的路线是先复习分拆，再进入测度。

### 2. 分拆、杨图、边界与特征标（03:55–12:03）

**本节要回答的问题**：如何用图形和代数刻画一个分拆，并为后面的理想与复形做准备？

**板书与口述要点**：分拆记为 \(\lambda=(\lambda_1\ge\lambda_2\ge\cdots\ge\lambda_{\ell(\lambda)}>0)\)，\(|\lambda|=\sum_i\lambda_i\) 称为大小（size），整数个数 \(\ell(\lambda)\) 称为长度（length）。几何上用杨图表示：盒子总数等于 \(|\lambda|\)，第 \(i\) 行有 \(\lambda_i\) 个盒子。讲者特意说明自己的记号与 Sasha Veselov 的相反：\(i\) 竖直向下标行，\(j\) 水平标列，盒子坐标记为 \((i,j)\)；\((i,j)\in\lambda\) 等价于 \(1\le j\le\lambda_i\)，等价于 \(1\le i\le\lambda^t_j\)（00:08:00 板书）。沿对角线反射得到转置分拆 \(\lambda^t\)，其盒子坐标互换。对给定大小的分拆只有有限个，但不限制大小时是可数无限集，可排成无限图：顶点是分拆，若两个分拆相差一个盒子则连边，这张图称为杨图（Young graph；ASR 原记 “Yang graph”）。“从当前位置能走到哪里”由可添加盒子的集合与可移除盒子的集合给出，分别称为外边界 \(\partial^+\lambda\) 与内边界 \(\partial^-\lambda\)；它们的大小可以很随机，但总有拓扑不变量 \(\#\partial^+\lambda-\#\partial^-\lambda=1\)。最后定义分拆的特征标
\[
\mathrm{ch}\,\lambda=\chi_\lambda(q_1,q_2)=\sum_{(i,j)\in\lambda}q_1^{i-1}q_2^{j-1},
\]
它与分拆一一对应：给定这个函数可以重构分拆，反之亦然。整理者按：对照 ChN §6.2 p.22 的 Definition 6.1 与 §6.3 p.24 的 Definition 6.2。

**关键公式**：
\[
\lambda=(\lambda_1\ge\cdots\ge\lambda_{\ell(\lambda)}>0),\qquad |\lambda|=\sum_i\lambda_i,\qquad \chi_\lambda(q_1,q_2)=\sum_{(i,j)\in\lambda}q_1^{i-1}q_2^{j-1},
\]
\[
\#\partial^+\lambda-\#\partial^-\lambda=1.
\]

**留下的东西**：为什么这个特征标是有意义的？讲者说为了给出一个定理，需要分拆的另一个定义——单项式理想。

### 3. 单项式理想、商空间与重言复形（12:03–40:49）

**本节要回答的问题**：边界盒子、特征标与分拆之间有没有范畴化的解释？

**板书与口述要点**：分拆可等同于有限余维的单项式理想 \(J_\lambda\subset\mathbb C[z_1,z_2]\)，余维数等于 \(|\lambda|\)。用黑板上的格点图（坐标 \(z_1,z_2\)）解释：理想对乘以多项式封闭，因此一个单项式 \(z_1^A z_2^B\in J_\lambda\) 会带来它右上方整片象限；为了让补集有限，生成元中必须既有 \(A=0\) 的也有 \(B=0\) 的，于是补集形状正是一个倒置的杨图。外边界（蓝盒子）正好是 \(J_\lambda\) 的极小生成元，内边界（红盒子）对应生成元之间的关系；讲者举例说明，穷举的生成元清单可以有多余元素，而蓝盒子给出极小集。商空间
\[
K_\lambda=\mathbb C[z_1,z_2]/J_\lambda
\]
有基 \(z_1^{i-1}z_2^{j-1}\)（\((i,j)\in\lambda\)），因此 \(\dim K_\lambda=|\lambda|\)。\(J_\lambda\) 在环面 \(\mathbb C^*\times\mathbb C^*:(z_1,z_2)\mapsto(t_1z_1,t_2z_2)\) 下不变，故 \(K_\lambda\) 是二维环面的表示，其特征标正是上面的 \(\chi_\lambda\)（讲者故意用 \(q_1,q_2\) 而不是 \(t_1,t_2\)，“为了把 Vanya 搞糊涂”）。并非所有理想都环面不变：如 \((z_1^5+z_2,z_2^3)\) 会被环面作用移到别的理想。

接着讲者引入与 \(\chi_\lambda\) 相关的虚拟特征标
\[
s_\lambda=1-(1-q_1)(1-q_2)\chi_\lambda(q_1,q_2)
=\sum_{\Box\in\partial^+\lambda}q_1^{i-1}q_2^{j-1}-\sum_{\Box\in\partial^-\lambda}q_1^{i-1}q_2^{j-1}.
\]
（00:28:00 板书清楚写出 \(s_\lambda=1-(1-q_1)(1-q_2)\chi_\lambda\)，并说“你们一小时前见过这个”。）口述的“锥/子代/共同抚养权”是在用容斥计算生成元与关系：每个生成元生成一整片单项式，但有些单项式被多个生成元重复计数，需要按内角移位减去；因子 \(q_1q_2\) 来自 Ksenia 的观察——内角盒子与外角盒子相差一个平移。随后讲者给出范畴化：存在与 \(\lambda\) 相伴的重言复形（tautological complex）
\[
0\longrightarrow K_\lambda\otimes\wedge^2 Q\xrightarrow{\ d_2\ }K_\lambda\otimes Q\oplus\mathbb C\xrightarrow{\ d_1\ }K_\lambda\longrightarrow 0,
\]
其中 \(Q\simeq\mathbb C^2\) 是环面的定义表示；讲者口头写出 \(d_2(k\otimes z_1z_2)=z_1k\otimes z_2+z_2k\otimes z_1\)、\(d_1(k_1\otimes z_2+k_2\otimes z_1+u)=z_2k_1-z_1k_2+u\)（整理者按：对照 ChN Definition 6.5 p.25 的标准写法；板书在 00:36:00–00:39:00 写了复形与微分）。讲者称这“一部分是 Koszul 复形”（ASR 原记 “Casull complex”），并说 \(d_1\circ d_2=0\) 可直接验证。其上同调：讲者说 2 次上同调为 0，H^1 的特征标是外边界（蓝盒子），H^0 的特征标是内边界（红盒子）；“2 次上同调消失”是 Lagrange 插值/离散差分的练习。整理者按：ChN Exercise 6.3 给出的是 \(H^0(\mathcal C^\bullet_\lambda)=0\)、\(\mathrm{ch}\,H^1=\sum_{\partial^+}e^{c(\Box)}\)、\(\mathrm{ch}\,H^2=\sum_{\partial^-}e^{c(\Box)}\)，且 \(s_\lambda=-\mathrm{ch}\,\mathcal C^\bullet_\lambda=\mathrm{ch}\,H^1-\mathrm{ch}\,H^2\)；这与讲者口述的 H^0/H^1 编号相差一次平移，可能是复形或度的约定不同〔?〕，引用时以 ChN 或原始板书为准。

**关键公式**：
\[
J_\lambda=\{z_1^{i-1}z_2^{\lambda_i}\}_{i=1,\ldots,\ell(\lambda)}
=\{z_1^{a-1}z_2^{b-1}\}_{(a,b)\in\partial^+\lambda},\qquad K_\lambda=\mathbb C[z_1,z_2]/J_\lambda,
\]
\[
s_\lambda=1-(1-q_1)(1-q_2)\chi_\lambda(q_1,q_2)
=\sum_{\Box\in\partial^+\lambda}e^{c(\Box)}-\sum_{\Box\in\partial^-\lambda}e^{c(\Box)},\qquad e^{c(i,j)}=q_1^{i-1}q_2^{j-1}.
\]

**留下的东西**：这套分拆语言已经准备好，可以进入多分拆与测度；再往下要问物理上这些测度从哪里来。

### 4. 多分拆上的测度：三种上同调理论、参数与 A_0-hat 例子（40:49–50:21）

**本节要回答的问题**：规范理论给出的测度是什么？参数和三种版本如何组织？

**板书与口述要点**：多分拆就是一族分拆 \((\lambda^{(\alpha)})_{\alpha\in A}\)。我们想算配分函数
\[
Z=\sum_{(\lambda^{(\alpha)})}\mu\bigl((\lambda^{(\alpha)});a,\varepsilon\bigr)\prod_{\alpha}q_{\alpha}^{|\lambda^{(\alpha)}|},
\]
测度依赖分拆形状和参数。“有三种理论”：上同调（cohomological，4 维）、K-理论（K-theoretic，5 维紧化在圆上）、椭圆（elliptic，6 维紧化在椭圆曲线上）。区别只在函数族：有理函数、三角函数、椭圆函数；后两者有极限退化到前者。讲者说公式可以统一写在椭圆范畴里。其来源是“某个模空间上的椭圆上同调局域化”，而这些模空间是 \(\mathbb R^4\) 上某些偏微分方程解的模空间（板书 00:48:00 写 “M^(α) originate from localization in elliptic cohomology of some moduli spaces of solutions to PDE on R^4”）；\(\mathbb R^4\) 加椭圆曲线的两维给出 6 维，K-理论情形则隐藏一个圆。黑板上还有一个层级示意 \(H\leftarrow K\leftarrow Ell\)，并注明 “There are more general with \(\sum_g\)”——高亏格曲面只给有理函数，因此据讲者所知没有 K-理论版本。讲者强调曲线编码的是指标集 \(A\) 的类型，不是测度的类型（口述较绕，整理者按：此处仅照录，未完全展开〔?〕）。

具体例子 \(A_0\)-hat：\(A=\{1,\ldots,N\}\)，元素称为“颜色”。参数是
\[
a=(a_1,\ldots,a_N)\in\mathbb C^N,\quad \sum_{\alpha=1}^N a_\alpha=0;
\qquad
(\varepsilon_1,\varepsilon_2,\varepsilon_3,\varepsilon_4)\in\mathbb C^4,\quad \sum_{i=1}^4\varepsilon_i=0;
\qquad
q=e^{2\pi i\tau},\ \mathrm{Im}\,\tau>0.
\]
（00:53:00 板书把这些参数框出；整理者按：ChN §6.7 p.28 取 \(a\in\mathbb C^N\)、\(\varepsilon=(\varepsilon_1,\varepsilon_2,\varepsilon_3)\in\mathbb C^3,\ \varepsilon_4=-\sum_{a=1}^3\varepsilon_a\)、\(q=e^{2\pi i\tau}\)，与板书 \(\sum_{i=1}^4\varepsilon_i=0\) 一致。）椭圆情形还另有一个参数 \(p\)（另一条椭圆曲线的模），讲者说它“不属于测度参数，而属于基域”。此外测度里会出现 \(a_\alpha-a_\beta\)；当 \(\alpha=\beta\) 时靠臂/腿保证分母不为零，但一般 \(\alpha\ne\beta\) 时可能出现零，因此必须加上 \(a_\alpha-a_\beta\)。

**关键公式**：
\[
Z=\sum_{(\lambda^{(\alpha)})}\mu\bigl((\lambda^{(\alpha)});a,\varepsilon\bigr)\prod_{\alpha}q^{|\lambda^{(\alpha)}|},
\qquad
\theta(x)=
\begin{cases}
x, & \text{H / 4d},\\
1-e^{-x}, & \text{K / 5d},\\
\prod_{n=1}^\infty (1-p^n)(1-p^{n-1}e^{-x})(1-p^n e^x), & \text{Ell / 6d}.
\end{cases}
\]
整理者按：\(\theta(x)\) 的分段定义对照 ChN §6.6 p.27。但 00:52:45 的板书只写出 \(\prod_{n=1}^\infty(1-p^{n-1}e^x)(1-p^n e^{-x})\)（未见 \((1-p^n)\) 因子，且指数符号与 ChN 写法相反），ASR 也只听到两个因子，此处椭圆乘积的规范形式以 ChN 为准，板书差异存疑〔?〕。

**留下的东西**：测度 \(\mu\) 的乘积公式即将给出；\(\theta\) 的替换规则决定了 4d/5d/6d 的统一写法。

### 5. A_0-hat 测度公式、臂/腿与 N=1 求和（50:21–1:06:44）

**本节要回答的问题**：测度的具体乘积是什么？N=1 时如何化简？

**板书与口述要点**：一般公式是 \(\alpha,\beta=1,\ldots,N\) 的双重乘积，对杨图盒子 \((i,j)\) 求和，每项是 θ 函数之比；讲者把第二重写得更“聪明”，利用转置图 \(\lambda^{(\beta)t}\) 的列指标。整理者按：完整公式见 ChN §6.7 p.28 式 (6.40)，本笔记不逐字重抄以免与讲者“更聪明”的记法混用；口述的核心是每因子形如
\[
\frac{\theta(\varepsilon_3+\cdots+a_\alpha-a_\beta)}{\theta(\cdots+a_\alpha-a_\beta)}.
\]
当 \(\alpha=\beta\) 时出现盒子的臂长与腿长：
\[
a_\Box=\lambda_i-j,\qquad l_\Box=\lambda^t_j-i,
\]
讲者说这里组合是“臂 \(+1\)”与“\(-腿\)”。对一般的一对图形，可以定义相对另一图形的广义臂/腿，因此这些量可以为负；\(\alpha\ne\beta\) 时也可能为零。

在 \(N=1\) 情形，没有 \(A\) 的差别，配分函数化为单个杨图求和：
\[
Z^{N=1}=\sum_{\lambda}q^{|\lambda|}\prod_{\Box\in\lambda}
\frac{\theta\bigl(\varepsilon_3+\varepsilon_1(-l_\Box)+\varepsilon_2(a_\Box+1)\bigr)\,
\theta\bigl(\varepsilon_3+\varepsilon_1(l_\Box+1)-\varepsilon_2a_\Box\bigr)}
{\theta\bigl(\varepsilon_1(-l_\Box)+\varepsilon_2(a_\Box+1)\bigr)\,
\theta\bigl(\varepsilon_1(l_\Box+1)-\varepsilon_2a_\Box\bigr)}.
\]
（01:04:30 板书；与 ChN (6.40) 在 \(N=1\) 的特化一致。）该式有对称性：交换 \(\varepsilon_1\leftrightarrow\varepsilon_2\)、交换 \(\varepsilon_3\leftrightarrow\varepsilon_4\)，其中 \(\varepsilon_4=-(\varepsilon_1+\varepsilon_2+\varepsilon_3)\)；讲者称 \(\varepsilon_3\) 为“伴随质量”（adjoint mass）。有序情形 \(\theta(x)=x\) 时，上式奇迹般地求和为
\[
Z^{N=1}_{\text{rational}}
=\prod_{n=1}^\infty(1-q^n)^{-\frac{(\varepsilon_3+\varepsilon_1)(\varepsilon_3+\varepsilon_2)}{\varepsilon_1\varepsilon_2}}
\]
（01:07:35 板书；整理者按：对照 ChN Remark 6.6 p.28）。若 \(\varepsilon_3=0\)，指数变成 1，完全抵消为均匀测度，只是在按大小计数分拆，这正是 Euler 的分拆生成函数计算，也就是 Shlosman 前几天的报告重现的内容。若 \(\varepsilon_1,\varepsilon_2,\varepsilon_3\) 非零，则只是“多了一个复幂次”。讲者还给出一个物理图像：把杨图旋转 135°，看成从复平面上的种子点 \(a_1,\ldots,a_N\) 按步长 \(\varepsilon_1,\varepsilon_2\) 生长的砖块堆；不同边界之间有吸引/排斥的势，蓝/红角盒子像偶极子，整体像“偶极子库仑气体”（连续极限下）。

**关键公式**：
\[
a_\Box=\lambda_i-j,\quad l_\Box=\lambda^t_j-i,\qquad
Z^{N=1}=\sum_\lambda q^{|\lambda|}\prod_{\Box\in\lambda}
\frac{\theta(\varepsilon_3+\varepsilon_1(-l_\Box)+\varepsilon_2(a_\Box+1))\,
\theta(\varepsilon_3+\varepsilon_1(l_\Box+1)-\varepsilon_2a_\Box)}
{\theta(\varepsilon_1(-l_\Box)+\varepsilon_2(a_\Box+1))\,
\theta(\varepsilon_1(l_\Box+1)-\varepsilon_2a_\Box)},
\]
\[
\theta(x)=x\ \Longrightarrow\
\sum_\lambda q^{|\lambda|}\prod_{\Box\in\lambda}(\cdots)
=\prod_{n=1}^\infty(1-q^n)^{-\frac{(\varepsilon_3+\varepsilon_1)(\varepsilon_3+\varepsilon_2)}{\varepsilon_1\varepsilon_2}}.
\]
整理者按：对照 ChN §6.7 p.28 式 (6.40) 与 Remark 6.6。

**留下的东西**：特殊极限——当 \(\varepsilon_3\to\infty\)、\(q\to0\) 时，能否得到熟知的概率测度？

### 6. Plancherel 极限、极限形状与 Hilbert 概形（1:06:44–1:16:34）

**本节要回答的问题**：这些测度有哪些有意义的极限和几何解释？

**板书与口述要点**：讲者取极限
\[
\varepsilon_3\to\infty,\qquad q\to0,\qquad \varepsilon_1+\varepsilon_2\to0,
\qquad \Lambda^2=\varepsilon_3^2 q\ \text{固定},\quad \varepsilon_1=-\varepsilon_2=\hbar,
\]
此时极限测度正比于
\[
\mu_\lambda=\left(-\frac{\Lambda^2}{\hbar^2}\right)^{|\lambda|}\frac{1}{|\lambda|!}
\prod_{\Box\in\lambda}\frac{1}{(a_\Box+l_\Box+1)^2}
=\left(-\frac{\Lambda^2}{\hbar^2}\right)^{|\lambda|}\frac{(\dim\lambda)^2}{|\lambda|!},
\]
即对称群表示论中的 Plancherel 测度（讲者提到 Vershik–Kerov 的工作；ASR 原记 “Verschek–Karev”，已按 ChN 订正）。这就是著名的钩长公式：钩长 \(h_\Box=a_\Box+l_\Box+1\)。讲者对比了物理中的两种系综：微正则系综固定杨图大小再取无限大；巨正则系综不固定大小而固定逸度（fugacity），二者在适当极限下等价。再取 \(\hbar\to0\) 而 \(\Lambda\) 固定，就得到极限形状（limit shape）问题。板书写有 “limit shape \(\varepsilon_1\to0,\Lambda\) fixed” 及 “\(S(n)\) representations”，01:20:00 给出上述 Plancherel 公式。

几何解释方面：\(N=1\) 的配分函数是 \(n\) 点 Hilbert 概形上的等变积分：
\[
Z^{N=1}(\tau,\varepsilon_3;\varepsilon_1,\varepsilon_2)
=\sum_{n=0}^\infty q^n\int_{\mathrm{Hilb}^n(\mathbb C^2)}(\cdots),
\]
被积式是等变 Euler 类/陈类以及 \(\wedge^\bullet T^*\mathrm{Hilb}^n(\mathbb C^2)\) 的组合（01:16:00 板书；整理者按：ChN Theorem 6.1 p.28 给出精确的 \(\sum_i(-q_3)^i\wedge^iT^*\mathrm{Hilb}^n(\mathbb C^2)\) 形式〔?〕）。口述解释：这是与 Andrei Okounkov 讲座的接口；用“楔积外代数/余切丛”的说法，奇次项带 \((-1)^i\) 符号。讲者进一步说：我们以为生活在 \(\mathbb R^4=\mathbb C^2\)，其实 \(\mathbb C^2\subset\mathbb C^4\)，四个 \(\varepsilon_i\) 是 \(\mathrm{SL}_4\) 的三维环面的权；我们的 \(\mathbb C^2\) 只是四维空间中的一个二维切片，\(\varepsilon_3,\varepsilon_4\) 是某个二维丛的权（01:12:00 板书：\(\mathbb R^4=\mathbb C^2\hookrightarrow\mathbb C^4\supset(\mathbb C^\times)^3\subset\mathrm{SL}(4)\)）。交换 \(\varepsilon_3\leftrightarrow\varepsilon_4\) 的对称性来自辛结构/\(T^*\)。

**关键公式**：
\[
\mu_\lambda=\left(-\frac{\Lambda^2}{\hbar^2}\right)^{|\lambda|}\frac{1}{|\lambda|!}\prod_{\Box\in\lambda}\frac{1}{(a_\Box+l_\Box+1)^2}
=\left(-\frac{\Lambda^2}{\hbar^2}\right)^{|\lambda|}\frac{(\dim\lambda)^2}{|\lambda|!},
\qquad h_\Box=a_\Box+l_\Box+1,
\]
\[
Z^{N=1}=\sum_{n\ge0}q^n\int_{\mathrm{Hilb}^n(\mathbb C^2)}(\cdots).
\]
整理者按：对照 ChN §6.8 p.29 式 (6.42) 与 §6.7 Theorem 6.1 p.28。

**留下的东西**：\(N>1\) 时生活不再简单；\(N=2\) 的配分函数已经联系到共形场论。

### 7. N=2 共形块、Liouville 与极点（1:16:34–1:21:41）

**本节要回答的问题**：\(N>1\) 时配分函数是什么？为何与 Liouville/共形场论有关？

**板书与口述要点**：讲者说 \(N=2\) 的配分函数已经“描述椭圆曲线上带一个 puncture 的二维 CFT 的共形块”，椭圆曲线参数为 \(q\)，并提及如果 Stas 把他前一天关于二维环面的工作搬到这个 setting、插入特定 defect 再取连续极限，全纯部分会出现在这里。黑板 01:17:30 写 “For \(N>1\) not so simple”，并圈出 “\(N=2\)：\(Z\) already describes conformal blocks of 2d CFT…”。组合上，\(N=2\) 意味着一对杨图；讲者说“一切连着一切”：一对杨图联系到 \(\widehat{\mathfrak{gl}}_2\) 的表示论，其中含 \(\widehat{\mathfrak{sl}}_2\)，再经 Drinfeld–Sokolov 约化得到 Virasoro，这是 Liouville 理论的对称性。一个杨图几乎平凡，对应一个自由玻色子；因此需要把 Liouville 与自由玻色子解耦（整理者按：对照 ChN Example 6.3 p.28 的“Liouville CFT + free boson”）。

最后讲极点问题：公式分母可能为零，极点位于
\[
a_\alpha-a_\beta+\varepsilon_1 i+\varepsilon_2 j=0,
\qquad \text{对某些 }\alpha,\beta,\ i,j\ge1,
\]
即 01:22:05 板书 “Poles at \(a_\alpha-a_\beta+\varepsilon_1 i+\varepsilon_2 j=0\) for some \(\alpha,\beta;\ i,j\ge1\)”。讲者说并非所有极点都坏：若 \(\varepsilon_1/\varepsilon_2\) 是正有理数，单个贡献虽有极点但会抵消，因为对应模空间（例如 Hilbert 概形）的不动点集虽非孤立但紧；若含 \(a_\alpha-a_\beta\) 的极点出现，不动点集非紧，就是真正的奇点。讲者称此为“需要小心的地方”，并说这是明天的预告。

**关键公式**：
\[
a_\alpha-a_\beta+\varepsilon_1 i+\varepsilon_2 j=0\quad(\alpha,\beta=1,\ldots,N;\ i,j\ge1),
\]
\[
N=2:\quad Z\ \text{描述椭圆曲线上带一个 puncture 的 2d CFT 共形块（Liouville + free boson）}.
\]
整理者按：对照 ChN §6.7 p.28 Example 6.3。

**留下的东西**：明天的新工具 qq-character；以及极点/紧性问题的完整处理。

### 8. 收尾与展望（1:21:41–1:30:55）

**本节要回答的问题**：这套测度接下来用来做什么？

**板书与口述要点**：面对“有些人可能已经迷路”，讲者重新概括目标：在 00:21 前后曾说过的测度定义好后，要研究集合上的可观测量的期望值；可观测量就是多分拆集合上的函数，好的可观测量的期望值满足有趣的方程：Knizhnik–Zamolodchikov（KZ）方程（对流代数）以及 BPZ 方程（对 Virasoro），并已被推广到 \(W_3\)、或许 \(W_N\)。它们可以是自旋链的波函数（ADE 自旋链、ADE-hat 自旋链）；配分函数本身在 \(\varepsilon_1,\varepsilon_2\to0\) 时，作为参数 \(\varepsilon_3,q\) 的函数有领先奇性，这就是某个特殊 Kähler 几何的预势，也就是 Seiberg–Witten 几何；通常有一族带曲线数据的曲线捕捉这些渐近，而在杨图层面就是极限形状问题，是 Vershik–Kerov 问题的巨大推广。讲者还说：当 \(\varepsilon_2\to0\)、\(\varepsilon_1\) 固定时，配分函数仍有惊喜——渐近的奇性减弱、多出一个参数，描述特殊几何的形变，有时可称为量子化，有时是旋转复结构下的经典几何；这里涉及一个著名技巧/错误（ASR 记作 “Cherenik mistake”，〔?〕），并说这是另外两讲的预告。

最后是“返回可积多体”的对话：对于 \(N\) 个粒子，所描述的 \(A_0\)-hat 测度描述椭圆 Calogero–Moser 系统的量子化与形变（ASR 曾把 “elliptic Calogero–Moser” 误识为 “elliptical algebra model system”，已订正）；椭圆性来自椭圆曲线。椭圆 Calogero–Moser 与 \(A_0\)-hat 自旋链相关（对非椭圆/rational θ）；与 Vanya 的通信中关于一般 \(\beta\)、一般 Cartan 矩阵的公式，讲者指出当时可能不知道还可以放非仿射 Cartan 矩阵，因为那需要额外参数 \(\varepsilon_3\)，而 \(\varepsilon_3\) 只在对应代数的 Dynkin 图有非平凡 \(\pi_1\)（一个 loop，即 \(H_1\)）时出现；非单连通 Dynkin 图的情形对应 \(H_1\)。同事问“对应多个 loop 的代数叫什么？”答案是 ultra-hyperbolic（超双曲）代数。讲者还猜测 Vanya 可能推广到非阿贝尔参数（非阿贝尔 \(\varepsilon\)），对“怪物代数”做非阿贝尔扩张。次日将引入研究这些配分函数与期望值的新工具——qq-character。

**关键公式**：本段主要是展望，无新的板书公式；可观测量的方程是 KZ/BPZ，\(\varepsilon_1,\varepsilon_2\to0\) 的领先奇性给出 Seiberg–Witten 预势。讲者用“一切与一切相连”概括。

**留下的东西**：非阿贝尔 \(\varepsilon\)、多 loop/超双曲代数、高亏格与 K-理论版本、以及下一讲的 qq-character。

## 讲者留下的问题/未完成事项

- 一般 \(N>1\)（尤其 \(N=2\)）的配分函数没有在课上展开成标量公式，只给出与 2d CFT 共形块、\(\widehat{\mathfrak{gl}}_2/\widehat{\mathfrak{sl}}_2\)、Drinfeld–Sokolov 约化和 Liouville + 自由玻色子的接口；完整技术留给后续讲座/文献。
- 三种上同调理论（4d 有理、5d K-理论、6d 椭圆）之间的退化关系只给了 \(\theta\) 函数的分段替换与 \(H\leftarrow K\leftarrow Ell\) 的层级示意；高亏格曲面版本据讲者所知只有有理/同调版本，是否存在 K-理论版本是开放的。
- 极点抵消的完整判据只说了“\(\varepsilon_1/\varepsilon_2\) 为正有理数时抵消、不动点集非孤立但紧；含 \(a_\alpha-a_\beta\) 的极点对应非紧和真正的奇点”，未给证明。
- \(\varepsilon_3\) 只在 Dynkin 图有非平凡 \(\pi_1/H_1\) 时出现；非阿贝尔 \(\varepsilon\) 参数、对应多个 loop 的“ultra-hyperbolic”代数是讲者与 Vanya 对话中提出的开放方向，未定义。
- 极限形状/预势与谱曲线族的严格对应、\(\varepsilon_2\to0\) 时“特殊几何的形变/量子化”只作展望，讲者自己说这是另外两讲的内容。
- 名字与术语的残留不确定处：开场提到的 “Professor Kunkov”〔?〕、1:24:40 左右的 “Cherenik mistake”〔?〕、复形上同调度数与 ChN 的平移〔?〕，均已在正文标注，未擅自补全。

## 术语与记号表

| 记号/英文 | 中文 | 说明 |
|---|---|---|
| \(\lambda=(\lambda_1\ge\cdots)\) | 分拆 | 非增正整数列；\(\lambda^t\) 为转置分拆 |
| \(\|\lambda\|,\ \ell(\lambda)\) | 大小、长度 | 盒子总数、非零行数 |
| \(\partial^+\lambda,\ \partial^-\lambda\) | 外边界、内边界 | 可添加/可移除盒子的集合；\(\#\partial^+-\#\partial^-=1\) |
| \(\chi_\lambda(q_1,q_2)\) | 分拆特征标 | \(\sum_{(i,j)\in\lambda}q_1^{i-1}q_2^{j-1}\)；也等于 \(K_\lambda\) 的环面特征标 |
| \(J_\lambda,\ K_\lambda\) | 单项式理想、商空间 | \(J_\lambda\) 由外边界盒子对应的单项式生成；\(K_\lambda=\mathbb C[z_1,z_2]/J_\lambda\) |
| \(s_\lambda\) | 虚拟特征标 | \(1-(1-q_1)(1-q_2)\chi_\lambda\)；等于外边界和减内边界和 |
| \(\mathcal C^\bullet_\lambda\) | 重言复形 | \(K_\lambda\otimes\wedge^2Q\to K_\lambda\otimes Q\oplus\mathbb C\to K_\lambda\) |
| \(a_\Box,\ l_\Box\) | 臂长、腿长 | \(a_\Box=\lambda_i-j,\ l_\Box=\lambda^t_j-i\)；钩长 \(h_\Box=a_\Box+l_\Box+1\) |
| \(\theta(x)\) | theta 函数（分段） | 4d: \(x\)；5d: \(1-e^{-x}\)；6d: 无穷乘积 |
| \(a_\alpha,\ \varepsilon_i,\ q\) | 测度参数 | \(\sum_\alpha a_\alpha=0,\ \sum_i\varepsilon_i=0,\ q=e^{2\pi i\tau}\)；另有椭圆参数 \(p\) |
| \(A_0\)-hat | A_0-hat 理论 | 单规范节点带一个 loop 的箭图理论；本讲的主要显式例子 |
| Plancherel 测度 | Plancherel 测度 | \(\propto(\dim\lambda)^2/|\lambda|!\)；钩长公式 |
| \(\mathrm{Hilb}^n(\mathbb C^2)\) | \(n\) 点 Hilbert 概形 | \(N=1\) 配分函数的等变积分模空间 |
| KZ / BPZ | Knizhnik–Zamolodchikov / Belavin–Polyakov–Zamolodchikov 方程 | 可观测量的期望值方程；分别对当前代数与 Virasoro |
| qq-character | qq-特征标 | 次日引入的新工具（本讲未展开） |

## 时间轴

| 时间 | 内容 |
|---|---|
| 00:00 | 开场：新角色、4/5/6 维超对称规范理论到多分拆测度 |
| 03:55 | 分拆、杨图、转置、杨图与边界 |
| 08:00 | 盒子坐标约定、\(\lambda\) 与 \(\lambda^t\) 的关系 |
| 12:03 | 单项式理想 \(J_\lambda\)、商空间 \(K_\lambda\)、生成元/关系 |
| 22:00 | 环面作用、\(s_\lambda\) 与边界特征标 |
| 25:31 | 重言复形、微分、上同调与 \(s_\lambda\) 的范畴化 |
| 40:49 | 多分拆、三种理论（4d/5d/6d）、参数、A_0-hat |
| 50:21 | A_0-hat 测度乘积、臂/腿、N=1 公式 |
| 01:00:00 | N=1 求和、对称性、有理极限与均匀测度 |
| 01:06:44 | Plancherel 极限、钩长公式、极限形状 |
| 01:12:00 | Hilbert 概形、\(\mathbb C^2\subset\mathbb C^4\) 与 \(\mathrm{SL}_4\) 环面 |
| 01:16:34 | \(N=2\)：椭圆曲线上的共形块、Liouville、极点 |
| 01:21:41 | 总结：KZ/BPZ、自旋链、预势、极限形状、椭圆 Calogero–Moser |
| 01:30:55 | 结束（讲者提到只剩几分钟） |

## 方法与可信度

- **材料与流程**：先通读原始 ASR 的 137 段（`source/p03/BLK-005_p03_asr.jsonl`，总长 5454 s，与录像 01:30:55 一致）；写 `fixes.tsv` 50 条（真实 TAB，无表头；原草拟 51 条，删除 1 条未单独命中的条目），实际命中 50 条、共 76 处替换（`fix_asr.py` 输出；其中 “Yang diagram(s)/Yang graph”→“Young …” 13+2+2 处，“chromological/chronology/chronological”→“cohomological/cohomology” 等）；再用 `make_blocks.py ... 240` 得到 109 块。`sections.json` 划 9 节，覆盖 0..136 无重叠，`align.py` 生成 alignment.jsonl，`translate_batches.py --per 11` 生成 10 个 batch 与 PROTOCOL.md。
- **联络表与抽帧**：通读 `_local/bimsa/frames/p03/contact.png`（每 240 s 一帧，共 23 帧，00:00–1:28:00），并用 `frame_at.py` 补抽 836 s 附近若干帧（3165、3260、3325、3840、3870、3960、4055、4180、4320、4560、4645、4800、4910、4925、5040、5280 等）。关键公式（\(s_\lambda\)、A_0-hat 参数框、N=1 求和、有理闭式、Plancherel、极点条件）均以 852×480 抽帧核对；联络表本身分辨率较低（约 426×240），只用于定位板书。
- **伴行讲义**：以 Chaban–Nekrasov, *Lectures on Gauge theories and Many-Body systems*, arXiv:2512.23099v2 的 §6.2–6.8（印刷页 22–29）核对术语与公式；正文用“整理者按：对照 ChN §x.y”明确标出引用，不把讲义当讲者逐字原话。讲义据 2024 北京 BMPSW 讲座整理，但不保证与录像逐字对应；本讲义的复形度数、椭圆 θ 乘积因子与录像板书存在差异时，已在正文标注〔?〕。
- **已知 ASR 问题**：专名误识（Nikrasov→Nekrasov、Schlossman→Shlosman、Vissilov→Veselov、Olshansky→Olshanski、Karev→Kerov、Sakalov→Sokolov、Virasora/Virasor→Virasoro、BPD→BPZ、Malochnikov→Zamolodchikov、Drinfeld-Sakalov→Drinfeld–Sokolov、Siena→Senya、Xenia→Ksenia 等）；术语误识（Yang→Young、chromological→cohomological、modular space→moduli space、Casull→Koszul、platistic→plethystic、peak-point→fixed point、2G→2d、W-Witten→Seiberg–Witten、elliptical Lager-Moser→elliptic Calogero–Moser、Dinkin→Dynkin、superconnected→simply connected、hydrogen's surface→higher genus surface、k-heuristic→K-theoretic 等）；公式口语转写（“1 to the minus”“p slash n minus 1”“E2 2 pi tau”“Q slash” 等）；另有句子残缺、重复、口音导致不确定之处，均以〔?〕保留。
- **可信度等级**：B 级。ASR 与板书、讲义三方交叉核对，主干论证与明确公式可靠；但本讲涉及大量口述人名、公式下标与度数约定，未逐帧核对全部板书，也未做音频复听，残留不确定项已在文中标出，不应视为 A 级定稿。
