# BLK-005 第 5 讲笔记：从轨形瞬子计数到可积系统的 Lax 算子

## 元数据

| 项目 | 内容 |
|---|---|
| 课程 | Nikita Nekrasov, *Integrable many-body systems and gauge theories*（5 讲） |
| 讲次 | 第 5 讲（5/5，最后一讲） |
| 日期 | 2024-07-05（周五）11:00–12:30 |
| 时长 | 01:39:19 |
| 录像 | Bilibili BV1NS411P7rm |
| 系列 | BIMSA BMPSW-2024（Beijing Summer Workshop in Mathematics and Mathematical Physics）黑板讲座 |
| 地点 | 北京雁栖湖应用数学研究院（BIMSA）A6-101 |
| 主讲 | Nikita Nekrasov |
| 整理依据 | 原始 ASR（154 段）、联络表（每 240 s 一帧，共 24 帧）、按需抽帧、伴行讲义 Chaban–Nekrasov, arXiv:2512.23099v2 |

## 导读

本讲收束五讲：先在横截平面取 Γ=Z_{r+2} 轨形，把 U(N) 瞬子变成 A_r-hat 箭图理论，令两端 q=0 退化为线性 A_r 理论；再加 Z_N 面缺陷，将基本 qq-character 拆成 N 个分量并矩阵化，其行列式给出谱曲线。有理解下得到 Garnier–Gaudin Lax 算子与 Hitchin Higgs 场；面缺陷期望值通过 Hamilton–Jacobi 关系产生 Lagrange 子簇，仿射 A_0-hat 对应 Krichever 的椭圆 Calogero–Moser Lax 算子。主线是“轨形—箭图—分数 qq-character—矩阵 Lax”路线。

## 论证线

1. 为回答“qq-character 为何叫 character”，讲者把瞬子计数推广到横截 \(\mathbb C^2_{34}\) 上的 \(ADE\) 轨形：取 \(\Gamma=\mathbb Z_{r+2}\) 时规范群变成 \(GL(N)^{r+2}\)，不可约表示给出 \(r+2\) 个耦合 \(q_s\)，于是得到 \(Â_{r+1}\) 箭图理论。 [t=00:10:17]
2. 令两端的 \(q_0=q_{r+1}=0\) 冻结两个节点，\(Â_{r+1}\) 理论退化为线性 \(A_r\) 理论；测度由 \(\mathbb Z_{r+2}\) 电荷投影选出，\(A_1\) 情形回到 \(N\) 个分拆上“分子为 content、分母为臂/腿”的旧测度。 [t=00:36:37]
3. 对带轨形的理论，rank-one 观测量的纤维要按 \(\Gamma\) 的不可约表示标号，于是单个 \(Y\) 观测量变成带指标 \(s\) 的一族；基本 qq-character 的求和中杨图盒子按 \(\mathbb Z_{r+2}\) 电荷染色，\(q_0,q_{r+1}=0\) 只留下电荷在 \(1,\ldots,r\) 内的图，数目为 \(\binom{r+1}{s}\)，对应 Grassmann 流形的 Schubert 胞腔。 [t=00:49:08]
4. 每个基本 qq-character 的期望值对 \(x\) 无极点，因而是线丛的全纯截面（椭圆情形为椭圆曲线上次数 \(N\) 的线丛截面）；在 \(\varepsilon_1,\varepsilon_2\to0\) 的经典极限中，期望值因子化，\(T_s(x)\) 由初等对称函数 \(e_s(\Lambda_0,\ldots,\Lambda_r)\) 给出，生成函数 \(R_{\vec z}(x,z)\) 定义谱曲线。 [t=00:57:45]
5. 加回 \(\mathbb Z_N\) 面缺陷后，\(Y_s\) 分裂为 \(N\) 个分量 \(Y_{s,\omega}\)，基本 qq-character 也分裂；把它们排成 \(N\times N\) 矩阵并用循环移位矩阵 \(\widehat C_z\) 封装，得到矩阵值函数 \(\widehat D(z,x)\)，其行列式恰是未加缺陷的 \(R_{\vec z}(x,z)\)。 [t=01:15:05]
6. 有理解中 \(\widehat D(z,x)=x\widehat D_0(z)+\widehat D_1(z)\)，定义 \(\widehat L=-\widehat D_0^{-1}\widehat D_1\)，则 \(\det(x-\widehat L)=0\) 给出谱曲线；\(\widehat L\) 有简单极点、留数均为 rank 1，\(\widehat L(z)\,dz/z\) 是 \(\mathbb{CP}^1\) 上带 \(r+3\) 个 puncture 的 Hitchin Higgs 场，\(\widehat L\) 是 Garnier–Gaudin 系统的 Lax 算子。 [t=01:22:00]
7. 面缺陷期望值 \(\Psi\) 对耦合的导数给出分数瞬子荷的期望值；经典极限下它成为 Hamilton–Jacobi 势 \(S\)，\(\partial S/\partial z\) 给出 rank-one 留数 \(\widehat L_i\) 的 \(u_i v_i\) 分量，于是枚举几何直接产生相空间中的 Lagrange 子簇。 [t=01:33:04]
8. 对仿射 \(Â_0\) 理论，同样的 matrix 化需要 Jacobi 三重积的无穷乘积版本，其行列式恒等式对应玻色–费米对应；所得 \(\widehat L\) 是 Krichever 给出的椭圆 Calogero–Moser Lax 算子的又一表示。 [t=01:36:38]

## 主题小节

> 分节说明：本笔记正文将 `sections.json` 的 §8 与 §9 合并叙述（见第 8 节末尾「仿射情形收尾」），故正文为 8 个主题小节；大纲共 9 节，块级对应以 `source/p05/BLK-005_p05_notes_map.md` 为准。

### 1. 开场：把两条故事接起来，以及“为什么是特征标”（00:00–02:36）

**本节要回答的问题**：作为全课程最后一讲，今天的総目标是什么？为什么前两天引入的“qq-characters”配得上“character”这个名字？

**板书与口述要点**：开场先处理会务：闭幕致辞移到讲座后加两分钟，随后是习题与自由讨论延长。讲者说本讲要把两条“又富又广、自己只碰了若干侧面”的故事接起来：一条是瞬子计数（模空间上层的积分），另一条是经典与量子可积系统；目标是到黑板前至少理解“可积系统的 Lax 算子如何从瞬子模空间及其推广的几何中产生”。随后他回忆昨天（或前天）引入的观测量，自问它们为什么叫 qq-character、为什么真的是“特征标”。他的解释是把问题推广，让经典李代数与单李代数的根系统出现，这些观测量就会与李代数表示的特征标发生关系；他特别提到 Koli（拼写待核〔?〕）曾问“对其他根系统怎么工作”，所以先勾画这一推广，它也会帮助理解后面的关系。黑板标题为 “Why Characters ?”。

**关键公式**：本段尚无板书公式；论证对象是昨天在 \(\mathbb C^2\) 瞬子模空间上定义的观测量的族，以及把它们推广到更一般根系统后的“特征标”解释。整理者按：对照 ChN §7.8–7.11 与 §8.1 的推广框架。

**留下的东西**：具体推广要靠横截平面上的群作用来落实，下一节开始构造。

### 2. 横截平面上的 \(\mathbb Z_{r+2}\) 轨形与 \(Â_{r+1}\) 瞬子计数（02:36–29:36）

**本节要回答的问题**：如何从 \(\mathbb C^2\) 上的 \(U(N)\) 瞬子计数造出一般 \(A\) 型根系统的版本？新理论有哪些参数与求和规则？

**板书与口述要点**：昨天的问题是在 \(\mathbb C^2_{12}\) 的模空间上积分 rank \(N\) 无挠层（物理上是 \(U(N)\) 瞬子），并把 \(\mathbb C^2_{12}\) 看作横截于四维空间的平面；当时在二维平面内做轨形，制造了从四维看是面缺陷的缺陷。今天改用另一个思路：让观测者所在的 \(\mathbb C^2_{12}\) 上“世界是平的、没有缺陷”，而在横截的 \(\mathbb C^2_{34}\) 上引入群 \(\Gamma\)。由于超对称与辛/代数几何的考虑，自然取 \(\Gamma\subset SU(2)\)（或 \(SL(2)\)），从而有 \(ADE\) 分类；讲者先停在一系列 \(A\) 型：\(\Gamma=\mathbb Z_{r+2}\) 作用为
\[
(z_3,z_4)\longmapsto(\omega z_3,\omega^{-1}z_4),\qquad \omega^{r+2}=1,
\]
不变量环的黑板方程是
\[
A=z_3^{r+2},\qquad B=z_4^{r+2},\qquad C=z_3z_4,\qquad AB=C^{r+2}.
\]
物理上 \(\mathbb C^2_{12}\) 上仍有 rank \(N\) 无挠层（\(U(N)\) 瞬子），但横截方向的“标架”应理解成 \(\mathbb C^2_{34}/\Gamma\) 上的 \(N\) 个点（“N points dancing on this plane”）；等价地，是 \(N\) 个 \(\Gamma\)-轨道，即 \(N(r+2)\) 个点在覆盖空间上。更精确地说，每个表示的纤维是一个 \(\Gamma\)-表示，\(\Gamma=\mathbb Z_{r+2}\) 的不可约表示记为 \(\hat R_0,\ldots,\hat R_{r+1}\)（生成元 \(\omega\) 作用为 \(\omega^s\)），于是
\[
\mathrm{Rep}(\Gamma)=\{\hat R_s\}_{s=0}^{r+1},\qquad
\mathrm{ch}\,\mathcal N=\sum_{\alpha=1}^{N}\sum_{s=0}^{r+1}e^{a_{\alpha,s}}\hat R_s .
\]
标架群由 \(GL(N)^{r+2}\) 给出，它是与大标架群中与 \(\Gamma\) 对易的子群；模空间是 \(\mathbb P^2\) 上带无穷远 \(\mathbb P^1\) 标架的 rank \(N(r+2)\) 无挠层的 \(\Gamma\)-不变轨迹，且要求在无穷远纤维按不可约表示的等型分量秩都为 \(N\)。层可能带有不同的陈类，因此原来的单个耦合 \(q\) 变成向量 \(\vec q=(q_0,\ldots,q_{r+1})\)（黑板写作 \(q\to(q_0,\ldots)\)；末指标写到 \(r+2\) 还是 \(r+1\) 字迹略含混〔?〕，整理者按 ChN §8.1 取 \(q_0,\ldots,q_{r+1}\)），而 \(\varepsilon_1,\varepsilon_2,\varepsilon_3\) 仍保留，因为 \(\mathbb Z_{r+2}\) 与环面作用对易，没有丢掉转动参数。若是二面体/二十面体等例外系列，它们会把 \(z_3,z_4\) 混合，需对 \(\varepsilon\) 施加额外关系，参数更少，今天不展开。新测度由旧公式按 \(\mathbb Z_{r+2}\) 电荷投影得到：给 \(a_{\alpha,s}\) 与 \(q_s\) 赋电荷 \(s\)，\(\varepsilon_1,\varepsilon_2\) 电荷 \(0\)，\(\varepsilon_3\) 电荷 \(1\)，\(\varepsilon_4\) 电荷 \(-1\)，在旧公式中只保留总电荷 \(\equiv0\pmod{r+2}\) 的因子；求和对象变成 \(N(r+2)\) 元杨图组，\(k_s\) 按节点指标 \(s\) 分块计大小。中途穿插了一段关于“大规范群是否存在”的问答：讲者说在量子场论视角它只是投影后的残余规范群，若补上弦激发则来自 D-膜/开弦，而在凝聚态视角所有规范约束都可能是低能有效描述（举 Kitaev toric code）；从常规场论看，这是有双基本超多重态的物质耦合的 \(r+2\) 个 \(U(N)\) 瞬子，满足带物质的非阿贝尔 Seiberg–Witten 方程。

**关键公式**：
\[
\Gamma=\mathbb Z_{r+2}:\ (z_3,z_4)\mapsto(\omega z_3,\omega^{-1}z_4),\qquad
AB=C^{r+2},\ A=z_3^{r+2},\ B=z_4^{r+2},\ C=z_3z_4,
\]
\[
\mathrm{ch}\,\mathcal N=\sum_{\alpha=1}^{N}\sum_{s=0}^{r+1}e^{a_{\alpha,s}}\hat R_s,\qquad
(q_0,\ldots,q_{r+1})=(\text{各节点瞬子耦合}),
\]
\[
[a_{\alpha,s}]=s,\quad [\varepsilon_1]=[\varepsilon_2]=0,\quad
[\varepsilon_3]=1,\quad [\varepsilon_4]=-1,\quad
\text{只保留 }[\text{总}] \equiv 0\pmod{r+2}.
\]
整理者按：对照 ChN §8.1 p.40–41 对 \(Â_{r+1}\) 理论与电荷映射的写法（ChN 还额外用 \(p\) 记录面缺陷阶数，本讲前半段尚未加面缺陷，故只有 \(\mathbb Z_{r+2}\) 一重指标）。

**留下的东西**：一般 \(Â_{r+1}\) 公式仍太复杂；讲者随后用 \(q_0=q_{r+1}=0\) 把它退化为线性箭图，先练手再回到仿射情形。

### 3. McKay 图、线性 \(A_r\) 退化与 \(A_1\) 测度（29:36–42:59）

**本节要回答的问题**：\(Â_{r+1}\) 理论的箭图结构是什么？冻结两端节点后测度长什么样？

**板书与口述要点**：把 \(\Gamma\) 的不可约表示排成 McKay 图：顶点是 \(\hat R_0,\ldots,\hat R_{r+1}\)，边由与二维表示 \(z_3\oplus z_4\)（两个一维表示的直和）张量分解的重数给出；对 \(\mathbb Z_{r+2}\) 这就是 \(A\) 型仿射箭图。讲者把顶点“向量空间化”为 rank \(N\) 的层，并在边上加入层之间的导来同态（derived homs），于是积分的是每个顶点普通带标架层模空间乘积上的对象；这就是 \(Â_{r+1}\) 理论。接着令 \(q_0=q_{r+1}=0\)，这两个节点成为冻结的“味节点”，对应的层退化为固定向量空间（无瞬子），剩下一串线性 \(A_r\) 箭图；相邻节点间的双基本质量由 \(\varepsilon_3/(r+2)+a_{\alpha,s+1}-a_{\alpha,s}\) 给出。对 \(A_1\)，只剩 \(N\) 个分拆的旧求和，测度分母仍是臂/腿因子，分子则换成由“content”构成的另一个因子（讲者口述，未在黑板上展开完整乘积，起处标〔?〕；整理者按：对照 ChN §8.2 p.42 的 \(A_r\) 退化与 §6.4 p.26 的测度语言，ChN 未逐字写出该 \(A_1\) 测度，故此处只作要点转述）。讲者也重申：这些线性箭图理论同样对应量子可积系统，只是不是纯 Calogero，而是“带自旋自由度的 Calogero”；纯 Calogero 要等最后回到仿射 \(Â_0\) 时出现。

**关键公式**：
\[
\text{McKay}: \quad \hat R_s\otimes(z_3\oplus z_4)=\hat R_{s-1}\oplus\hat R_{s+1}
\quad(\text{端点按 }\mathbb Z_{r+2}\text{ 周期}),
\]
\[
q_0=q_{r+1}=0,\qquad N_0=\cdots=N_{r+1}=N,\qquad
m^-_\alpha=a_{\alpha,0},\qquad m^+_\alpha=a_{\alpha,r+1}+\varepsilon_1+\varepsilon_2,
\]
\[
z_i=z_0q_1\cdots q_i,\qquad i=0,\ldots,r.
\]
整理者按：对照 ChN §6.5 p.27（\(A_r\) 理论箭图与 \(W=\{0,r+1\}\)）与 §8.2 p.42（\(A_r\) 退化、质量改写）。

**留下的东西**：有了简单线性箭图作“肌肉训练”，下一步把 qq-character 与面缺陷加进来，再回仿射理论。

### 4. 带轨形指标的 \(Y\) 观测量、着色杨图与基本 qq-character（42:59–57:45）

**本节要回答的问题**：在轨形理论中，旧的 \(Y\)-观测量与 qq-character 如何推广？为什么期待值没有极点？

**板书与口述要点**：讲者先加“一维对象”——沿一条直线的 rank 1 层，即基本 \(Y\)-观测量；由于轨形群作用，rank 1 层的无穷远纤维还可按 \(\Gamma\) 的 \(r+2\) 个不可约表示变换，所以现在不是单个 \(Y\)，而是带指标 \(s=0,\ldots,r+1\) 的一族 \(Y_s(x)\)；每个 \(Y_s\) 又是在对应“色”的 \(N\) 个分拆上定义的（记作 \(\lambda^{(\alpha,s)}\)）。对一般的（仿射）理论，需从单分拆公式做轨形投影；在 \(A_r\) 情形，杨图盒子的 \(\mathbb Z_{r+2}\) 电荷由“\(s+i-j\)”给出，图的权重是
\[
\prod_{\Box=(i,j)\in\lambda^{(\alpha,s)}} q_{s+i-j}.
\]
因为 \(q_0=q_{r+1}=0\)，若盒子电荷落到 \(0\) 或 \(r+1\) 权重就被杀死；只有所有盒子满足 \(1\le s+i-j\le r\) 的图留下。这样的图只有有限个，数目是 \(\binom{r+1}{s}\)，讲者把它对应到 Grassmann 流形 \(\mathrm{Gr}(s,r+1)\) 的不动点/Schubert 胞腔（“vectors in the \(s\)-th fundamental representation”）。在这种简化下，边界项 \(Y_0\)、\(Y_{r+1}\) 只是单个盒子（端点分拆为空），并可用质量 \(m^\pm_\alpha\) 写得很简单。于是基本 qq-character 是这些有限个图上的显式有限和；讲者说其形式让人想起 Frenkel–Reshetikhin 的 qq-character 论文，其中 \(\Lambda_i\) 像是“量子本征值”，求和像在作特征标的对称函数，只是自变量时不时平移，带一点非交换性。

**关键公式**：
\[
Y_s(x)=\prod_{\alpha=1}^{N}
\frac{\prod_{\Box\in\partial^+\lambda^{(\alpha,s)}}\theta\bigl(x-a_{\alpha,s}-c_{12}(\Box)\bigr)}
{\prod_{\Box\in\partial^-\lambda^{(\alpha,s)}}\theta\bigl(x-a_{\alpha,s}-\varepsilon_1-\varepsilon_2-c_{12}(\Box)\bigr)},
\qquad s=1,\ldots,r,
\]
\[
Y_0(x)=\prod_{\alpha=1}^{N}\theta(x-m^-_\alpha),\qquad
Y_{r+1}(x-\varepsilon_1-\varepsilon_2)=\prod_{\alpha=1}^{N}\theta(x-m^+_\alpha),
\]
\[
\Lambda_i(x)=z_i\frac{Y_{i+1}(x+\varepsilon_1+\varepsilon_2)}{Y_i(x)},\qquad i=0,\ldots,r,
\qquad
\text{盒子权重 }\prod_{\Box=(i,j)}q_{s+i-j}.
\]
整理者按：\(Y_s\) 与 \(\Lambda_i\) 的公式对照 ChN §8.2 p.42；盒子电荷与权重见本讲口述与黑板书写的着色图（ChN §8.1 p.41 用二维电荷 \((s,c)\)，本讲此时尚未引入第二重 \(\mathbb Z_N\)）。基本 qq-character 的完整求和式 ChN (8.2) 写作 \(X_l(x)\)，前两项为
\[
X_l=Y_l(x+\varepsilon)+q_l\frac{Y_{l-1}(x)Y_{l+1}(x+\varepsilon)}{Y_l(x)}+\cdots,\qquad \varepsilon=\varepsilon_1+\varepsilon_2,
\]
（整理者按：对照 ChN Exercise 8.1 p.42；板书在 00:50:00 附近写出同形的前两项）。

**留下的东西**：有了无极点性，才能取经典极限并定义谱曲线。

### 5. \(\varepsilon_1,\varepsilon_2\to0\) 极限形状、生成函数与谱曲线（57:45–67:52）

**本节要回答的问题**：如何从 qq-character 的期望值读出经典可积系统的谱曲线？

**板书与口述要点**：对归一化期望值取 \(\varepsilon_1,\varepsilon_2\to0\)，期望值发生“极限形状”因子化（讲者把这一现象追溯到 1970 年代的 Vershik–Kerov、Logan–Shepp）。令 \(Y'_l(x)=\lim\langle Y_l(x)\rangle\)、\(T_l(x)=\lim\langle X_l(x)\rangle\)，则
\[
\langle Y_l(x)^{-1}\rangle\sim \frac{1}{Y'_l(x)},\qquad
\langle\Lambda_i(x)\rangle\sim z_i\frac{Y'_{i+1}(x)}{Y'_i(x)},\qquad
\Bigl\langle\prod_{b=1}^{l}\Lambda_{i_b}(x)\Bigr\rangle\sim\prod_{b=1}^{l}\Lambda_{i_b}(x),
\]
于是
\[
T_l(x)=\frac{Y'_0(x)}{z_0\cdots z_{l-1}}e_l(\Lambda_0,\ldots,\Lambda_r),
\]
其中 \(e_l\) 是初等对称函数。由于 \(\langle X_l\rangle\) 对 \(x\) 无极点且是次数 \(N\) 的线丛截面，它必为 \(N\) 个因子的乘积；另一方面上面的求和又能写成对称函数的组合。讲者引入生成函数
\[
R_{\vec z}(x,z)=Y'_0(x)+\sum_{s=1}^{r+1}z_0\cdots z_{s-1}T_s(x)(-1/z)^s
=Y'_0(x)\prod_{i=0}^{r}\left(1-\frac{z_i}{z}\frac{Y'_{i+1}(x)}{Y'_i(x)}\right),
\]
它对 \(x\) 是次数 \(N\) 的线丛截面、对 \(z^{-1}\) 是 \(r+1\) 次多项式，零集定义谱曲线 \(C_{\vec z}=\{R_{\vec z}(x,z)=0\}\subset E\times\mathbb{CP}^1\)（有理情形 \(x\) 在 \(\mathbb{C}\)）。讲到此处，他特意说“这正是近几月我与 Igor Krichever 合作时的工作，非常符合他对许多事情的看法”。黑板还写出曲线的亏格为 \(g=rN\)（按板书照录；ASR 说“product of R times N”）。

**关键公式**：
\[
T_l(x)=\frac{Y'_0(x)}{z_0\cdots z_{l-1}}e_l(\Lambda_0,\ldots,\Lambda_r),
\]
\[
R_{\vec z}(x,z)=Y'_0(x)\prod_{i=0}^{r}\left(1-\frac{z_i}{z}\frac{Y'_{i+1}(x)}{Y'_i(x)}\right),
\qquad C_{\vec z}=\{R_{\vec z}(x,z)=0\},
\]
\[
g(C_{\vec z})=rN\quad(\text{按 01:08:00 板书}).
\]
整理者按：生成函数与谱曲线对照 ChN §8.3 p.43；整理者未在 ChN 中核到亏格公式，故按板书照录。

**留下的东西**：确定了谱曲线，但还没有“哪个算子的谱”；需要把面缺陷加回来，把标量方程提升为矩阵算子。

### 6. 加回面缺陷：分数 qq-character、矩阵化与行列式恒等式（67:52–82:28）

**本节要回答的问题**：只加 \(\mathbb Z_N\) 轨形缺陷后，标量的 \(R_{\vec z}\) 如何变成算子行列式？

**板书与口述要点**：讲者说现在把昨天/前天引入的二维平面内 \(\mathbb Z_N\) 轨形（面缺陷）也加回来，轨形群成为 \(\mathbb Z_N\times\mathbb Z_{r+2}\)，表示用两个指标 \((s,\omega)\) 标号。每个 \(Y_s\) 分裂成 \(N\) 个 \(Y_{s,\omega}\)（\(s=0,\ldots,r+1\)，\(\omega=0,\ldots,N-1\)），基本 qq-character 同样分裂；对每个 \(\omega\)，其期望值仍无极点，但此时已是次数 1 线丛的全纯截面——因为 \(\mathbb Z_N\) 轨形把原来 rank \(N\) 的 \(Y\) 观测量按面缺陷“分解成一维分量”。把这些分量排成对角矩阵
\[
\widehat Y_s(x)=\mathrm{diag}\bigl(Y_{s,0}(x),\ldots,Y_{s,N-1}(x)\bigr),\qquad
\widehat Z_i=\mathrm{diag}\bigl(z_{i,0},\ldots,z_{i,N-1}\bigr),
\]
其中 \(z_{i,\omega}=z_{0,\omega}q_{1,\omega}\cdots q_{i,\omega}\)，且 \(z_{i,\omega+1}/z_{i,\omega}=q_{i,\omega}\)；再引入唯一的非对角矩阵 \(\widehat C_z\)：它是 \(N\times N\) 循环移位矩阵，末行左端带 \(z^{-1}\)（即“末位乘 \(z^{-1}\) 的循环移位”）。所有分量可封装为矩阵乘积
\[
\widehat D(z,x)=\widehat Y'_0(x)\prod_{i=0}^{r}\bigl(1-\widehat C_z\widehat\Lambda_i(x)\bigr),
\qquad \widehat\Lambda_i(x)=\widehat Z_i\frac{\widehat Y'_{i+1}(x)}{\widehat Y'_i(x)},
\]
展开并按 \(\widehat C_z\) 的幂次重新分组，得到 \(\widehat D=\widehat Y'_0+\sum_{s=1}^{r+1}\bigl(\prod_{i=0}^{s-1}(-\widehat C_z\widehat Z_i)\bigr)\widehat T_s(x)\)，系数正是“分数 qq-character”组成的对角矩阵。关键的矩阵恒等式是：若 \(A\) 为对角矩阵，则
\[
\det(1-\widehat C_z A)=1-z^{-1}\det A.
\]
于是 \(\det\widehat D(z,x)=R_{\vec z}(x,z)\)，\(\det\widehat Z_i=z_i\)，\(\det\widehat Y_i(x)=Y_i(x)\)；谱曲线零点处 \(\widehat D\) 有核，可通过解矩阵方程恢复分量。讲者提到 Anton Dzhamay 是“把矩阵分解成 \(1-\)移位算子乘积”的专家；也知道核就能恢复这些 \(Y\)，但多元分解的细节今天不展开。

**关键公式**：
\[
\widehat D(z,x)=\widehat Y'_0(x)\prod_{i=0}^{r}\bigl(1-\widehat C_z\widehat\Lambda_i(x)\bigr)
=\widehat Y'_0(x)+\sum_{s=1}^{r+1}\Bigl(\prod_{i=0}^{s-1}(-\widehat C_z\widehat Z_i)\Bigr)\widehat T_s(x),
\]
\[
(\widehat C_z)_{ij}=\delta_{i+1,j}\ (i=1,\ldots,N-1),\qquad
(\widehat C_z)_{N,1}=z^{-1},
\]
\[
\det(1-\widehat C_z A)=1-z^{-1}\det A,\qquad
\det\widehat D(z,x)=R_{\vec z}(x,z).
\]
整理者按：对照 ChN §8.4 p.43–44 的矩阵定义、\(\widehat D\) 与 Proposition 8.1（对应 ChN Problem 8）。

**留下的东西**：还差把 \(\widehat D\) 化为“\(x-\widehat L\)”形式。

### 7. 有理解的有理 Lax 算子、留数与 Garnier–Gaudin 系统（82:28–92:22）

**本节要回答的问题**：如何从矩阵 \(\widehat D(z,x)\) 读出可积系统的 Lax 算子？它对应哪个 Hitchin 系统？

**板书与口述要点**：讲者先做有理解，把椭圆情形留作练习。有理解中 \(\widehat D\) 对 \(x\) 是次数 1 的矩阵多项式：
\[
\widehat D(z,x)=x\widehat D_0(z)+\widehat D_1(z).
\]
取 \(x\to\infty\) 极限提出线性项的系数，只有把每个因子中的 \(\widehat Y_{i+1}/\widehat Y_i\to1\)、并把 \(x\) 提出才贡献，因此
\[
\widehat D_0(z)=\prod_{i=0}^{r}\bigl(1-\widehat C_z\widehat Z_i\bigr).
\]
写成 \(\widehat D_0(z)\bigl(x-\widehat L(z)\bigr)\)，即定义
\[
\widehat L(z)=-\widehat D_0(z)^{-1}\widehat D_1(z),
\]
（ChN 约定带负号，使 \(\widehat D=\widehat D_0(x-\widehat L)\)；黑板此处省写负号〔?〕）。由 \(\det\widehat D=R_{\vec z}\) 得 \(\det(x-\widehat L(z))=R_{\vec z}\)，这是谱曲线的 Lax 形式。另一方面 \(\det\widehat D_0=\prod(1-z^{-1}z_i)\)，故 \(\widehat L(z)\) 在 \(z=z_i\) 处有极点，可展为
\[
\widehat L(z)=\sum_i\frac{\widehat L_i}{z-z_i},
\]
且留数 \(\widehat L_i\) 都是 rank 1 矩阵：极点来自行列式的零点，留数是其对偶算子核的投影。这些 \(\widehat L_i\) 依赖全部数据（体理论中的运动积分与面缺陷的 \(z_i\) 数据）；由 \(\widehat L\) 可直接读出谱曲线。讲者说明 \(z_{i,\omega}\) 的乘积由规范耦合固定，每个 \(i\) 留下 \(N-1\) 个动力学参数，故动力学坐标共有 \((N-1)r\) 个，相空间维数为 \(2(N-1)r\)。最后把 \(\widehat L(z)\) 乘 \(dz/z\) 得到 Higgs 场：
\[
\phi(z)=\widehat L(z)\frac{dz}{z},
\]
这是 \(\mathbb{CP}^1\) 上 \(r+3\) 个 puncture 的 Hitchin 系统的 Higgs 场：在 \(0\) 与 \(\infty\) 处有一般（由质量 \(m^\pm_\alpha\) 决定的）留数，在 \(z_i\) 处为 rank 1 留数。\(\widehat L\) 即 Garnier–Gaudin 系统的 Lax 算子。讲者承认时间不够，未能当场验证 \(z\to0,\infty\) 时留数趋于由质量决定的特征值对角矩阵（口头说“I don't have time to verify”，但这是构造的目标）。

**关键公式**：
\[
\widehat D(z,x)=x\widehat D_0(z)+\widehat D_1(z),\qquad
\widehat D_0(z)=\prod_{i=0}^{r}\bigl(1-\widehat C_z\widehat Z_i\bigr),
\]
\[
\widehat L(z)=-\widehat D_0^{-1}(z)\widehat D_1(z),\qquad
\det(x-\widehat L(z))=R_{\vec z}(x,z),
\]
\[
\widehat L(z)=\sum_i\frac{\widehat L_i}{z-z_i},\qquad \mathrm{rank}\,\widehat L_i=1,
\qquad \phi(z)=\widehat L(z)\frac{dz}{z}.
\]
整理者按：对照 ChN §8.4 p.44 的 Proposition 8.1、Problem 8–9 与 Garnier–Gaudin/Hitchin 的最后一段。ChN 第 44 页写极点指标 \(i=0,\ldots,r+1\)，同段却说共 \(r+3\) 个 puncture（连同 \(0,\infty\)）；两处计数相差 1，疑为 ChN 笔误〔?〕，引用时以“有限极点在各 \(z_i\)”与 puncture 总数 \(r+3\) 为准。

**留下的东西**：Lax 算子与谱曲线有了，但它与相空间的辛结构如何从瞬子计数产生？还需要面缺陷的期望值。

### 8. 面缺陷期望值、Hamilton–Jacobi 关系与 Lagrange 子簇（92:22–99:15，含仿射情形收尾）

**本节要回答的问题**：为什么这些 Lax 算子的留数带有辛结构？枚举几何给出的究竟是相空间的什么对象？

**板书与口述要点**：讲者提出：因为这些留数 rank 1，可写成 \(u_i\otimes v_i\)（\(u_i\) 向量、\(v_i\) 余向量），但要先说明相空间泊松结构从何而来。考虑面缺陷的配分函数/期望值（讲者记作 \(\Psi\)，黑板上写 “\(\Psi=\) surface defect expectation value”）：对耦合 \(q_{s,\omega}\) 取导数，按定义会给出分数瞬子荷的期望值（整理者按：可写成 \(\varepsilon_1 q_{s,\omega}\partial\Psi/\partial q_{s,\omega}\) 与某个期望值成正比，但板书与口述中的具体常数因子不够清楚〔?〕）；而分数瞬子荷可从 \(Y_{s,\omega}(x)\) 在 \(x=\infty\) 的展开读出。再取经典极限 \(\varepsilon_1,\varepsilon_2\to0\)，\(\Psi\) 以准经典方式成为 \(S\)（依赖 \(z_{i,\omega},q_{s,\omega},a_{s,\omega}\) 等参数），上述关系变成
\[
\frac{\partial S}{\partial z_{i,\omega}}=\text{（留数 }\widehat L_i=u_i\otimes v_i\text{ 的相应矩阵元）}.
\]
讲者说，这正是 Hamilton–Jacobi 势把“动量”表成“坐标”的方式：\(z_{i,\cdot}\) 是相空间坐标，共轭动量由这个关系给出。因此枚举几何产生的不是一个点，而是相空间中的一个 Lagrange 子簇；相空间不必逐点描述，而是一族 Lagrange 子簇几何化地呈现。讲者接着回到仿射 \(Â_0\) 理论：类似但稍复杂的公式需要双向无穷乘积——Jacobi 三重积的矩阵版本，左边是 \(\widehat Y\) 的因子（此时只有一个规范群，指标 \(i\) 是整数且带 \(\varepsilon_3\) 平移），右边是带 qq-character 修饰的无穷乘积；有限 Dynkin 图时乘积有限，仿射情形则如 Jacobi 三重恒等式那样无限。他称之为玻色–费米对应（费米子 Fock 空间与玻色子 Fock 空间的同构），并说是用这种办法证明的。最后他说：Jacobi 三重积其实对应 \(Â_0\)，再经过同样的“投影歌舞”可以得到任意代数；此时 \(\widehat D\) 的类比将是 Krichever 发现的椭圆 Calogero–Moser 的 Lax 算子的又一个表示，并说“Igor 的遗产还在继续”。全场鼓掌，讲者道歉超时，主持人致谢。

**关键公式**：
\[
\Psi=\text{面缺陷期望值},\qquad
\frac{\partial S}{\partial z_{i,\omega}}\ \longleftrightarrow\ 
\widehat L_i=u_i\otimes v_i\quad(\text{rank 1}),
\]
\[
\text{仿射 }Â_0:\quad
\widehat Y_0(x)\prod_{i\in\mathbb Z}\left(1-\widehat C_z\widehat Z_i\frac{\widehat Y_{i+1}(x)}{\widehat Y_i(x)}\right)
=\text{（带 qq-character 的 Jacobi 三重积型无穷右边）}\quad〔?〕
\]
整理者按：仿射情形的显式无穷乘积只在口述中给出结构，黑板上未写完整公式，且本讲未给出其推导；可对照 ChN §8.4 末段“\(Â_0\) 理论也有类似构造，对应 \(\widehat L(z)\) 是椭圆 Calogero–Moser 的 Lax 算子”（ChN 引 [GN23],[Gre24]）。

**留下的东西**：见下节清单。

## 讲者留下的问题/未完成事项

1. **椭圆情形的 Lax 算子验证**：讲者明确把“椭圆情形做同样的计算”留作练习（“I'll leave it to you as an exercise to do it in the elliptic case”），本讲只完成有理解。
2. **留数在 0 与 \(\infty\) 处特征值的核对**：讲者说没有时间验证 \(z\to0,\infty\) 时 \(\widehat L\) 的留数趋于由质量决定的对角矩阵，只给出结论与构造目标。
3. **一般 \(Â_{r+1}\) 理论加面缺陷的显式公式**：在 \(A_r\) 简化前，面缺陷和 \(\Gamma\) 投影“公式上只是加指标 \(s\)”，但完整公式未写；讲者说习题课可能要算有无面缺陷时的 \(Y\)-观测量，并提醒那时会更复杂。
4. **例外 \(D,E\) 系列轨形**：讲者提到二面体/二十面体群会把 \(\varepsilon_3,\varepsilon_4\) 混合、须加额外关系，理论更复杂，本讲未展开（“for now let's stay within A-series”）。
5. **矩阵分解的多元情形**：要由谱曲线恢复分数 qq-character 的 \(Y\)，需把矩阵分解为 \(1-\)移位算子的乘积；讲者说多元分解“有一点故事”，今天不深入。
6. **仿射 \(Â_0\) 的显式无穷乘积与证明**：只给出 Jacobi 三重积/玻色–费米对应的结构描述，未在黑板上写出矩阵恒等式；具体公式留待参考文献 [GN23],[Gre24]。
7. **带自旋的可积系统**：讲者提到线性箭图理论对应“带自旋自由度的 Calogero”，但未给出自旋链/自旋 Calogero 的哈密顿量。

## 术语与记号表

| 术语/记号 | 含义（本讲用法） |
|---|---|
| \(Â_{r+1}\) 理论 | 横截 \(\mathbb C^2_{34}\) 上取 \(\Gamma=\mathbb Z_{r+2}\subset SU(2)\) 轨形得到的轨形瞬子理论，规范群 \(GL(N)^{r+2}\)，耦合 \(\vec q=(q_0,\ldots,q_{r+1})\)。 |
| \(A_r\) 理论 | 令 \(q_0=q_{r+1}=0\) 冻结两端节点后的线性箭图理论，有 \(r\) 个规范节点、各秩 \(N\)。 |
| \(\Gamma=\mathbb Z_{r+2}\) | 作用 \((z_3,z_4)\mapsto(\omega z_3,\omega^{-1}z_4)\) 的循环群，不可约表示 \(\hat R_s\)（\(\omega\mapsto\omega^s\)）。 |
| McKay 图 | 顶点为 \(\Gamma\) 不可约表示、边由与 \(z_3\oplus z_4\) 张量分解重数给出的箭图；\(\mathbb Z_{r+2}\) 给出 \(A\) 型仿射图。 |
| 无挠层（torsion-free sheaf） | \(\mathbb P^2\) 上在无穷远 \(\mathbb P^1\) 带标架的无挠层；局部化为单项式理想层，由杨图标号。 |
| \(q_s\) | 第 \(s\) 个节点的瞬子耦合；带 \(\mathbb Z_{r+2}\) 电荷 \(s\)，\(q_0,q_{r+1}\) 在 \(A_r\) 理论中取 0。 |
| \(Y_s(x)\) | 带轨形指标 \(s\) 的 rank-one 观测量，定义在 \(N\) 个分拆 \(\lambda^{(\alpha,s)}\) 上，用边界盒子与 \(\theta\) 函数写出；期望值对 \(x\) 无极点。 |
| \(\Lambda_i(x)\) | \(\Lambda_i(x)=z_i Y_{i+1}(x+\varepsilon_1+\varepsilon_2)/Y_i(x)\)，\(z_i=z_0q_1\cdots q_i\)；经典极限下是 \(Y\) 的比值。 |
| 基本 qq-character \(X_l(x)\) | 由 \(Y\)、\(\Lambda\) 构成的有限和，期望值对 \(x\) 无极点；在 \(A_r\) 中求和受盒色限制，项数 \(\binom{r+1}{s}\)。 |
| 极限形状（limit shape） | \(\varepsilon_1,\varepsilon_2\to0\) 时期望值因子化、大杨图轮廓确定的现象（Vershik–Kerov、Logan–Shepp）。 |
| 谱曲线 \(C_{\vec z}\) | \(\{R_{\vec z}(x,z)=0\}\subset E\times\mathbb{CP}^1\)，\(R_{\vec z}=Y'_0\prod(1-z^{-1}z_iY'_{i+1}/Y'_i)\)；有理情形的 Lax 曲线。 |
| 分数 qq-character | 引入 \(\mathbb Z_N\) 面缺陷后，\(X_s\) 分裂出的 \(N\) 个分量 \(X_{s,\omega}\)；排列为 \(N\times N\) 对角矩阵 \(\widehat X_s\)，是次数 1 线丛截面。 |
| \(\widehat C_z\) | \(N\times N\) 循环移位矩阵（次对角为 1，左下角为 \(z^{-1}\)），用于把指标平移封装进矩阵乘积；\(\det(1-\widehat C_z A)=1-z^{-1}\det A\)。 |
| \(\widehat D(z,x)\) | 矩阵值函数 \(\widehat Y'_0\prod_{i=0}^{r}(1-\widehat C_z\widehat Z_i\widehat Y'_{i+1}/\widehat Y'_i)\)，行列式等于 \(R_{\vec z}\)。 |
| Garnier–Gaudin Lax 算子 | 有理解中的 \(\widehat L=-\widehat D_0^{-1}\widehat D_1\)，\(\det(x-\widehat L)=0\)；\(\widehat L\,dz/z\) 是 \(\mathbb{CP}^1\) 上 \(r+3\) puncture 的 Hitchin Higgs 场，留数 rank 1。 |
| Hamilton–Jacobi 势 \(S\) | 面缺陷期望值的经典极限；\(\partial S/\partial z_{i,\omega}\) 给出 rank-one 留数的矩阵元，从而给出 Lagrange 子簇。 |
| 玻色–费米对应 | 仿射 \(Â_0\) 的矩阵 Jacobi 三重积恒等式；费米子与玻色子 Fock 空间的同构，用来证明该无穷乘积公式。 |

## 时间轴

| 时间 | 事件 |
|---|---|
| 00:00 | 会务与闭幕安排；宣布本讲目标：把瞬子计数与可积系统接起来。 |
| 00:02:36 | 提出“Why Characters?”；回忆昨日 qq-characters；提到 Koli 关于其他根系统的问题。 |
| 00:05:00 | 重画 \(\mathbb C^2_{12}\) 与横截 \(\mathbb C^2_{34}\) 图；提出在 \(\mathbb C^2_{34}\) 上做轨形、使 \(\mathbb C^2_{12}\) 上“世界平坦无缺陷”。 |
| 00:10:00 | 取 \(\Gamma=\mathbb Z_{r+2}\subset SU(2)\)；决定 \(z_3,z_4\) 的 \(\omega^s\) 作用与不变量环 \(AB=C^{r+2}\)。 |
| 00:15:00 | 用 \(N\) 个 \(\Gamma\)-轨道/\(N\) 个点解释 rank \(N\)；用 \(\mathrm{ch}\,\mathcal N=\sum e^{a_{\alpha,s}}\hat R_s\) 分解纤维。 |
| 00:20:00 | 写 \(Â_{r+1}\) 模空间：\(\mathbb P^2\) 上 rank \(N(r+2)\) 无挠层的 \(\Gamma\)-不变轨迹；耦合 \(q\to(q_0,\ldots)\)。 |
| 00:25:00 | 电荷投影规则：\(a_{\alpha,s},q_s\) 电荷 \(s\)，\(\varepsilon_3\) 电荷 1，\(\varepsilon_4\) 电荷 \(-1\)；\(N(r+2)\) 元杨图组。 |
| 00:29:35 | 问答：大规范群、D-膜/开弦、Kitaev toric code；解释这就是含双基本物质的 \(r+2\) 个 \(U(N)\) 瞬子。 |
| 00:35:00 | 画 McKay 图（\(A\) 型仿射）；把顶点提升为 rank \(N\) 层并加入导来同态。 |
| 00:36:37 | 令 \(q_0=q_{r+1}=0\) 退化为线性 \(A_r\) 理论；\(A_1\) 情形回到 \(N\) 个分拆，分子为 content、分母为臂/腿。 |
| 00:42:59 | 加入基本 \(Y\)-观测量；说明对 \(A_r\) 理论是带自旋的 Calogero 型可积系统。 |
| 00:49:00 | 给杨图盒子按 \(s+i-j\) 染 \(\mathbb Z_{r+2}\) 电荷；只有电荷 \(1,\ldots,r\) 的图留下，数量 \(\binom{r+1}{s}\)，对应 Grassmann Schubert 胞腔。 |
| 00:55:18 | 写出基本 qq-character 的有限和、\(Y_0\)、\(Y_{r+1}\)、\(\Lambda_i\) 与 \(z_i\)。 |
| 00:57:45 | 取 \(\varepsilon_1,\varepsilon_2\to0\) 极限形状；提到 Vershik–Kerov、Logan–Shepp。 |
| 01:02:35 | 引入生成函数 \(R_{\vec z}(x,z)\)；对照椭圆曲线线丛的全纯截面。 |
| 01:07:52 | 零集定义谱曲线；板书写亏格 \(g=rN\)；提到与 Igor Krichever 近月合作。 |
| 01:12:00 | 引入 \(\mathbb Z_N\) 面缺陷；\(Y_s\to Y_{s,\omega}\)；写出矩阵 \(Y,\Lambda\) 与循环移位矩阵 \(C_z\)。 |
| 01:18:36 | 封装 \(\widehat D(z,x)=\widehat Y'_0\prod(1-\widehat C_z\widehat\Lambda_i)\)；系数给出分数 qq-character。 |
| 01:21:20 | 证明 \(\det(1-\widehat C_z A)=1-z^{-1}\det A\)；得到 \(\det\widehat D=R_{\vec z}\)；提到 Anton Dzhamay 的分解工作。 |
| 01:22:28 | 有理解：\(\widehat D=x\widehat D_0+\widehat D_1\)，\(\widehat D_0=\prod(1-\widehat C_z\widehat Z_i)\)，定义 \(\widehat L=-\widehat D_0^{-1}\widehat D_1\)。 |
| 01:26:00 | \(\widehat L(z)=\sum\widehat L_i/(z-z_i)\)，留数 rank 1；相空间维数 \(2(N-1)r\)。 |
| 01:30:00 | \(\phi=\widehat L\,dz/z\) 是 \(\mathbb{CP}^1\) 上 \(r+3\) puncture 的 Higgs 场；\(\widehat L\) 为 Garnier–Gaudin Lax 算子。 |
| 01:32:22 | 面缺陷期望值 \(\Psi\)；对 \(q\) 取导得分数瞬子荷；经典极限为 Hamilton–Jacobi 势 \(S\)。 |
| 01:36:38 | 回到仿射 \(Â_0\)：Jacobi 三重积的矩阵无穷乘积、玻色–费米对应；Lax 算子为 Krichever 的椭圆 Calogero–Moser 版本。 |
| 01:39:00 | 致谢与闭幕；讲者道歉超时。 |

## 方法与可信度

- **底本**：原始 ASR（154 段，0.3 s–5955.66 s）已完整通读；按 `source/p05/BLK-005_p05_fixes.tsv` 应用 **118 条**高置信度纠错（全部为专名/术语/数学词，如 sheaves、Lax、Gaudin、Calogero–Moser、Fock、qq-character、\(c_1\)、\(Z_{r+2}\) 等），共替换 **174 处**；未改原始 ASR。
- **视频核对**：联络表每 240 s 一帧（24 帧）全部查看；另按需抽取 00:02:30、00:15:00、00:25:00、00:35:00、00:50:00、00:55:00、01:05:00、01:10:00、01:15:00、01:25:00、01:30:00、01:35:00、01:38:20 等帧读板书，确认了主标题、轨形方程、\(Y_s\)/\(\Lambda_i\)、生成函数、\(\widehat D\)、\(\widehat L\) 与极点/留数等板书内容。
- **伴行讲义**：Chaban–Nekrasov, *Lectures on Gauge theories and Many-Body systems*（arXiv:2512.23099v2）第 6.5、6.8、7.8–7.11、8.1–8.4 节；用于核对术语、箭图、电荷投影、测度、矩阵恒等式与 Lax 算子。凡“整理者按：对照 ChN §x.y”均为整理者所加，不是讲者原话；ChN 不保证逐字对应录像，个别计数（如 ChN §8.4 极点指标 vs. puncture 数）给出的〔?〕已按原文标注。
- **等级**：**B 级**（ASR + 联络表 + 伴行讲义交叉核对；无官方本讲讲义 PDF，无分讲标题，讲者口述中的若干细节未写公式）。
- **已知 ASR 问题**：把 sheaves 听成 shifts、Lax 听成 Lux/Laplace/lag separator、Gaudin 听成 Godin、Calogero–Moser 听成 Kalodgera/Legere-Mozo、Fock 听成 fog、Gohomology 听成 chromological、spectral 听成 spherical、把 \(Z_N\) 记成 ZN/Zn、把数学下标 \(q_s,a_{\alpha,s},z_{i,\omega}\) 记成 QS/A0S/ZIS 等；已用上表逐条纠正，但仍有少量残留（如个别 "shift" 指 sheaf、下标大小写与口语化省略），解读时以板书与 ChN 为准。少数无从确认之处（如 Koli 拼写、面缺陷导数式常数因子、\(A_1\) 测度完整乘积、仿射无穷乘积显式公式）已在文中标〔?〕，未作臆造。
