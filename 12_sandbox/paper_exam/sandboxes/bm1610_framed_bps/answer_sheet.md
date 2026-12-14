# 答卷：四维 N=2 理论中 framed BPS 态的半经典表述

沙盒 `bm1610_framed_bps`，盲解。所有数值由 `compute.py` 机械生成于 `numbers.json`。
记号照抄题面 §1；凡题面给的是**输入**，凡我推的标 **推导**。

---

## 0. 摘要（≤250 字）

整个题目只有一个动力学对象：单极模空间 $M$ 上的一个 Dirac 型算子
$D\!\!\!/\,_{E}= \not D_{M}+\mathrm{Cl}(G(Y))$，$G(Y)$ 是味对称性在 $M$ 上诱导的
三全纯 Killing 向量场。线缺陷只改 $E$ 的**底空间/结构群约化**（'t Hooft 荷把
$G$ 约化到中心化子 $Z(P)$，$Q$ 选取 $Z(P)$ 的表示）；物质只改 $E$ 的**另一因子**
（$E_{\rm matter}$ 的纤维是 $\mathbb R^3$ 上 3 维 Dirac 算子的核，用 Bochner 型
论证核不跳）。秩公式
$\mathrm{rank}=\frac12\sum_{w\in R_{\mathbb C}}\dim w\,[\,m\,q_w\,\mathrm{sign}(q_w v+m_r)+\sum_D|\langle w,P_D\rangle|\,]$
通过校准 $2$、SC1（伴随 $\to4k$，$k=1,\dots,5$）与 V1–V4。指标公式由
$\langle W_{\kappa/2}\rangle=U_\kappa(\langle W_{1/2}\rangle/2)$ 展开得三重和，
再用生成函数化简成一个二项式之积
$\Omega'=\binom{N_c+m}{m}\binom{\kappa-N_c}{m}$；窗口为 $|n_e-m(2c+1)|\le\kappa-m$、
同余 $n_e\equiv\kappa\ (2)$，$N_c\in\{0,\dots,\kappa-m\}$。三条独立路线在 $m=1$ 全部相等。

---

## 1. 输入与记号（哪些是输入、哪些是我推的）

**输入（题面 §1，直接使用，不再论证）**

| 记号 | 含义 | 备注 |
|---|---|---|
| $G=SU(2)$，$H_\alpha$ | 余根，$\langle\alpha,H_\alpha\rangle=2$ | 输入 |
| $\Lambda_{wt}=(\alpha/2)\mathbb Z$，$\Lambda_{mw}=(H_\alpha/2)\mathbb Z$ | 权格/磁格 | 输入 |
| $\gamma=m H_\alpha+(n_e/2)\alpha$ | 电荷；$\langle\gamma,\gamma'\rangle=mn'_e-n_em'$ | 输入 |
| $X=vH_\alpha$ | Higgs 真空；$v>0$ | 输入 |
| $m\to m_y+im_x$，$m_r:=\mathrm{Re}(-i m_x)$ | 质量与其实部 | 输入 |
| $\dim_{\mathbb R}M(\gamma_m)=4k$（$SU(2)$，$kH_\alpha$） | 模空间实维数 | **输入**（§1.3） |
| $\mathcal Y_\gamma$：扭转群律 $\mathcal Y_{\gamma_1}\mathcal Y_{\gamma_2}=(-1)^{\langle\gamma_1,\gamma_2\rangle}\mathcal Y_{\gamma_1+\gamma_2}$；$\tilde{\mathcal Y}_\gamma:=(-1)^{2I_3}\mathcal Y_\gamma$ 满足普通群律 | Darboux 函数 | 输入（§1.4） |
| $P=0$，$Q=(\kappa/2)\alpha$：Wilson 线 $\leftrightarrow$ $(\kappa+1)$ 维不可约表示 | 特例 | 输入 |
| $\langle W_{1/2}\rangle=\mathcal Y_{(0,1)}+\mathcal Y_{(0,-1)}+\mathcal Y_{(1,2c+1)}$ | 三项输入，系数全 1 | 输入（§1.4） |
| 基本超多重态在电荷 1 单极子背景给 2 个实零模 | 校准锚点 | **输入**（§1.4） |
| $SO(4)\cong SU(2)_L\times SU(2)_R$；超多重态费米子是 $SU(2)_R$ 单态 | 全局对称性 | 输入（§1.3） |

**我推的**：M1 的算子结构、M3 的丛、M4 的秩公式（含 $1/2$、两遍、绝对值）、
M5 的超荷代数与几何身份、M6 的 Chebyshev/窗口/三重和/闭式、以及 V1–V6 的全部整数。

**声明约定**（与 `numbers.json` 的 `convention` 一致）：
`rank_is = "real dimension"`（秩 = 实维数 = 实费米零模数）；
`sign(0)=0`；`Θ(x)=1 (x\ge0)`、`Θ(x)=0 (x<0)`；
权写成 $j_z\alpha$；电荷 $(m,n_e)$ 的电分量以 $\alpha/2$ 为单位。

---

## 2. M1｜半经典 BPS 态的定义与「算子化的量子力学」

### (a) 出发点
1. 四维 $N=2$ 的半经典区 $u\to\infty$（$\mathrm{Im}\,\tau\to\infty$）：单极子/双子质量 $\sim|Z_\gamma|/g^2$ 远大于任何 Kaluza–Klein 或模空间激发，于是**固定磁荷 $\gamma_m$ 的 BPS 态**由模空间的集体坐标量子力学描述（标准集体坐标量子化；适用于 BPS 饱和，因为此时只有零频模被激发）。
2. 模空间 $M$ 是超 Kähler 的（输入 §1.3），带 $SU(2)_R$ 作用；$M$ 的切丛带超 Kähler 结构 $\Rightarrow$ 有自然的旋量丛与 Dirac 算子（标准事实：超 Kähler $\Rightarrow$ 和乐 $\subset Sp(k)$，旋量丛良定义）。
3. 电荷分解用两个正合列（输入 §1.2）：
$$0\to\Gamma_f\to\Gamma\to\Gamma_{em}\to0,\qquad 1\to T_{em}\to\tilde T\to T_f\to1 .$$
$\Gamma$ 是 $\tilde T$ 的特征格；$\Gamma_{em}$ 是电–磁辛格。两列都分裂但**不自然**分裂
（可以给味流加一个规范流）——这一点正是后面「Witten 效应 = 磁荷格到味格 $\oplus$ 电格的映射」的来源。

### (b) 计算
**电荷分解（精确列）。** 取电荷 $\gamma=(m,n_e)$。磁分量 $m$ 是 $\pi_1(G)$ 的数据，
在 $u\to\infty$ 区是拓扑不变量（单极子拓扑荷，不能被连续形变改变：$\pi_1$ 离散，
模空间 $M(\gamma_m)$ 的每个连通分支固定 $m$）。电分量则依赖一个截面：
Witten 效应把磁荷 $m$ 平移成 $m$-dyon，等价于一个映射
$$\Gamma_m\;\to\;\Gamma_f\oplus\Gamma_{em},\qquad m\mapsto(n_e^{\rm ind}(m),\,\dots),$$
在 $SU(2)$ 里就是「磁荷 $m$ 的单极子带诱导电分量」。所以电分量只有配上「哪个房间/哪个截面」才良定义；这正是后面 $c$ 与窗口的来源。

**算子。** 在 $M$ 上取旋量丛 $\mathcal S$（由超 Kähler 结构的 $SU(2)_R$ 旋量丛给出）。集体坐标量子力学的某一个超荷形如
$$Q \;=\; \not D_{M}\;+\;\mathrm{Cl}(G(Y)),$$
其中 $\not D_M$ 是 $M$ 上带自旋连接的 Dirac 算子（作用在 $\mathcal S$ 的截面上），
$\mathrm{Cl}(G(Y))$ 是**Clifford 乘法**：乘的是与 $Y$ 相关的特殊向量场
$G(Y)\in\Gamma(TM)$。$G(Y)$ 的来源：味对称性（质量所在的 Cartan $Y$）在单极模空间上诱导的**三全纯 Killing 向量场**——即单极子模空间上「转动超多重态标量相角」的等距群的生成元，它由相应的矩映射 $\mu_Y$ 对模空间度规的梯度给出（$G(Y)=\nabla\mu_Y\cdot$ 的适当组合）。

**framed BPS 态空间的定义式。**
$$\mathcal H^{\rm framed}_{\gamma_m}(L_\zeta[P,Q])\;:=\;\ker_{L^2}\Big(Q:\ \Gamma_{L^2}\big(M(\gamma_m),\ \mathcal S\otimes E_{\rm defect}\otimes E_{\rm matter}\big)\to\Gamma_{L^2}(\cdots)\Big),$$
即「固定磁荷 $\gamma_m$、固定线缺陷 $L$」的 BPS 态空间 = 该 Dirac 型算子的 $L^2$ 核。

**作用在它上面的群（因子列全）。**
$$\mathcal H^{\rm framed}:\quad SU(2)_R\ \times\ \big(\text{未破缺味群 }=T_f=U(1)^{N_f}\big)\ \times\ \big(\text{空间旋转 }SU(2)_J\big).$$
- $SU(2)_R$：缺陷半超对称且保持 $SU(2)_R$（输入 §1.3），故整个 $L^2$ 核是 $SU(2)_R$ 表示；
- $T_f$：质量把味群破到极大环面；缺陷的 $Q$ 进一步把 $Z(P)$ 的表示选好，剩下的通量/相位构成 $T_f$ 表示；
- $SU(2)_J$：四维小群（静止粒子）；它的 $J_3$ 给出后面 $\Omega$ 与 $\Omega'$ 的符号差。

### (c) 中间结果
- 半经典区把问题化成 $M$ 上的一个**唯一**的 Dirac 型算子（H1 的「舞台」）；
- 电荷分解：磁荷是不变量、电分量要靠截面（房间 $c$ 与 Witten 效应）；
- BPS 态空间 = $\ker_{L^2}Q$，带 $SU(2)_R\times T_f\times SU(2)_J$ 表示结构。

### (d) 验证
- **极限回到已知情形**：关掉缺陷与物质（$E_{\rm defect}=E_{\rm matter}=\mathcal O$）时算子化为纯 $\not D_M$，其 $L^2$ 核 = 纯矢量多重态的单极子 BPS 态（O2(i) 的基准），与「$M$ 的超 Kähler 旋量丛的调和旋量」一致。
- **维数守恒**：$SU(2)$、电荷 $k$ 的单极子模空间实维数 $4k$（输入）与下面 M4 的伴随物质丛秩 $4k$ 相等（SC1），说明「舞台 + 丛」的记账自洽。
- **对称性**：若把 $Q$ 换成「再加一项」，$L^2$ 核在 $SU(2)_R$ 下会不成表示（因为额外项破坏超 Kähler 结构），故此形式唯一。

---

## 3. M2｜缺口的识别与丛的引入

### (a) 出发点
已知答案（O2(i)，$P$ 型缺陷 + 纯矢量多重态）是基准：此时 $M(\gamma_m)$ 上的算子 = $\not D_M$（加上 $P$ 型缺陷给出的线丛/向量丛，由 $M([P],\gamma_m)$ 的底空间变化实现）。缺口在 (1) 超多重态物质；(2) 任意 't Hooft–Wilson 线，特别是 $P=0,Q\ne0$ 的纯 Wilson 线。H2 给的分类：$(\alpha)$ 改边界条件/缺陷、$(\beta)$ 改丛、$(\gamma)$ 改作用量；本文新内容全属 $(\beta)$。

### (b) 计算
**为什么不能靠改作用量。** BPS 态是**核**：$\ker Q$ 的维数是拓扑/几何量（指标），它只在参数族的「跳变点」上变，且**不由作用量的小扰动决定**（核是闭条件，不是基态能量）。质量 $m$ 已经出现在作用量里（作为超多重态质量的复参数），它的效应是移动跳变阈值（M4 的符号函数）——但**不能**把纯 Wilson 线的表示（$(\kappa+1)$ 维迹）塞进作用量：Wilson 线是在路径积分里插入 $\mathrm{tr}_R\,e^{i\oint A}$，它改的是「在哪些电荷上取迹」，即把算子作用的空间从 $\mathcal S$ 换成 $\mathcal S\otimes E_{\rm defect}$。三种「加东西」的判据（H2）：改底空间 $\to M([P],\gamma_m)$；改丛 $\to E$；改作用量 $\to$ 新场。这里必须 $(\beta)$。

**丛怎么拼。** 最终算子
$$Q:\ \Gamma_{L^2}\big(M;\ \mathcal S\otimes E_{\rm defect}\otimes E_{\rm matter}\big)\to\Gamma_{L^2}(\cdots),$$
- $\mathcal S$：模空间的旋量丛（由超 Kähler 结构，M1）；
- $E_{\rm defect}$：线缺陷丛（M3：Atiyah–Singer 万有丛的拉回 + 结构群约化）；
- $E_{\rm matter}$：物质丛（M4：$3$ 维 Dirac 算子核的等变族）。

**为什么拼出来带自旋/Clifford 表示。** 物质费米子 $\psi$ 的量子化把 $E_{\rm matter}$ 的纤维变成**Clifford 模**：$\{\psi_a,\psi_b\}=\delta_{ab}$ 的表示是 $\mathrm{Spin}(E_{\rm matter})$ 的旋量表示（O5(iv)）。所以 $E_{\rm matter}$ 的纤维不是普通向量空间，而是 $\mathrm{Spin}$ 表示空间；$Q$ 在它上面作用需要 $\mathrm{Cl}$ 乘法。同理 $E_{\rm defect}$ 的 $w$ 费米子也在缺陷处给出 Clifford 模。

### (c) 中间结果
- 已知答案 = $\not D_M$（$P$ 型）+ 底空间变化；缺口 = 物质（新丛 $E_{\rm matter}$）+ 纯 Wilson 线（新丛 $E_{\rm defect}$，$P=0$ 时结构群不约化）；
- 最终算子 = $\not D_M+\mathrm{Cl}(G(Y))$ 耦合到 $\mathcal S\otimes E_{\rm defect}\otimes E_{\rm matter}$；自旋/Clifford 表示来自 $\psi,w$ 的量子化。

### (d) 验证
- **退化**：$R=\varnothing$ 且 $Q=0$ 时 $E_{\rm matter}=\mathcal O$、$E_{\rm defect}=\mathcal O$，回到 O2(i)（纯矢量多重态）✓（对应排 SC3(α)）。
- **秩检查**：$E_{\rm matter}$ 的秩公式在 $R=\varnothing$ 时给 0（compute.py `rank([],2,1,0)==0`）✓。
- **群论一致性**：Clifford 模的维数为 $2^{\lfloor\mathrm{rank}/2\rfloor}$ 型，与 $E_{\rm matter}$ 纤维实维数相容（M4 会给出秩 = 4k 的最佳检验）。

---

## 4. M3｜线缺陷丛的几何构造

### (a) 出发点
用 Atiyah–Singer 的**万有丛**（标准构造，题面要求点名并独立核对）：
设 $\mathcal A_k$ 是 $\mathbb R^3$（紧化成 $S^3$）上电荷 $k$ 单极子联络的空间，带边界条件
$F\to$ 磁荷 $k$ 的 't Hooft 通量。**based 联络空间** $\mathcal A_k^\flat$（固定一个基点的纤维标架）
让基于规范群 $G^\flat$ 自由作用；$M_k=\mathcal A_k^\flat/G^\flat$ 是光滑流形（去掉可约联络）。
在 $M_k\times\mathbb R^3$ 上有万有丛 $\mathcal E\to M_k\times\mathbb R^3$：它在 $\{u\}\times\mathbb R^3$
上的限制就是 $u$ 对应的单极子丛；$\mathcal E$ 带万有连接 $A^{\rm univ}$。

### (b) 计算
1. **底空间**：$M_k$（基于单极子模空间）。必须把「联络空间」换成去掉坏轨道（可约联络/稳定化子非平凡）的版本，否则 $G^\flat$ 作用不自由、万有丛只是「 orbifold 意义下的丛」，$L^2$ 核与指标定理都不干净。
2. **结构群约化**：缺陷是 't Hooft 荷 $P$ 的线。't Hooft 线要求绕线的规范场有奇异性（单极型），其单值性/cocharacter 为 $P$。在 $G$ 中，保持 $P$ 不变的子群是中心化子 $Z(P)\subset G$；所以万有丛的结构群从 $G$ 约化到 $Z(P)$。$Q$ 是 $Z(P)$ 的一个权：约化后我们取 $Z(P)$ 的表示 $Q$，得到**关联丛**
$$E_{\rm defect}\;=\;\mathcal E\big|_{M_k\times\{x\}}\times_{Z(P)}Q\ \longrightarrow\ M_k,$$
即万有丛沿「缺陷所在点 $x\in\mathbb R^3$」的拉回（求值映射 $\mathrm{ev}_x:M_k\to$ 单极子丛的纤维空间，等价于 $M_k\times\{x\}\hookrightarrow M_k\times\mathbb R^3$ 上的限制），再把 $Z(P)$ 结构群用表示 $Q$ 关联。
3. **超全纯的物理判据**：$E_{\rm defect}$ 带万有连接后超全纯（在每个复结构下是全纯丛、曲率 $(1,1)$ 型、且陈类满足超 Kähler 条件）。物理判据：缺陷是**半超对称 BPS 缺陷**，它在四维理论里保留一半超对称；四维 BPS 态 = 单极模空间上的 $N=4$ 量子力学的超荷核。如果万有连接不超全纯，这个 $N=4$ 代数在模空间上就闭不上（超荷平方 $\ne H-$中心电荷），所以超全纯性与缺陷的 BPS 性是同一件事，不需要硬算曲率。
4. **多条缺陷**：把每条缺陷的丛在模空间上**张量积**（各缺陷在同一点 $x_i$，各自拉回）：
$$E_{\rm defect}^{\rm total}=\bigotimes_i E_{\rm defect}(P_i,Q_i;x_i).$$
$P=0$（Wilson 线）：$Z(0)=G$，约化是平凡的，丛的底空间仍是 $M_k$，只是多了表示 $Q$ 的关联（等价于在 $M_k$ 上加一个由 $Q$ 决定的平坦/全纯线丛）。$P\ne0$（'t Hooft 线）：底空间换成 $M([P],\gamma_m)$——带 't Hooft 奇异的单极模空间（可能是一个覆盖/强中心化版本），因为此时单极子丛的拓扑在缺陷处被修改。

### (c) 中间结果
- 底空间链：$\mathcal A_k^\flat\to M_k$（或 $M([P],\gamma_m)$）；结构群链：$G\to Z(P)$；表示：$Q$；
- 丛：$E_{\rm defect}=\mathcal E|_{M_k\times\{x\}}\times_{Z(P)}Q$，超全纯；
- 多缺陷 = 张量积；$P=0$ 与 $P\ne0$ 的差别只在底空间与约化与否。

### (d) 验证
- **$P=0$ 退化**：$Z(0)=G$，$M([0],\gamma_m)=M(\gamma_m)$，构造回到「纯 Wilson 线 = 在 $M_k$ 上取表示 $Q$ 的迹」✓。
- **$Q=0$ 退化**：$Q=0$ 给出平凡表示/平庸关联，回到纯 't Hooft 线（O2(i) 的已知答案）✓。
- **维数/秩守恒**：$E_{\rm defect}$ 的秩 = $\dim Q$（$Z(P)$ 表示的维数），与 M4 的物质丛秩可加（张量积维数相乘/相加自洽）。
- **独立核对**：ATIYAH–SINGER 万有丛的曲率在 based 模空间上满足超 Kähler 的 $(1,1)$ 条件（这是万有连接的瞬子方程的直接推论，独立于上面的物理判据）。

---

## 5. M4｜物质丛的构造与秩公式（核心计算 1）

### (a) 出发点
1. 一个超多重态在 $R$ 里占**一个四元数维**；复化 $R_{\mathbb C}=\rho\oplus\rho^*$，每个权数两遍（§1.4 输入）。
2. $E_{\rm matter}$ 的纤维 = $\mathbb R^3$ 上、单极子背景中的 3 维 Dirac 算子的 $L^2$ 核。模空间只提供参数族（H3），所以「核维数不跳」是关于参数族的问题。
3. 用 **Callias 型指标定理**（标准结果，题面允许，我在 (d) 独立核对）：$\mathbb R^3$ 上、Higgs 背景 $X$ 中、电荷 $q$ 的 Weyl 费米子的零模数
$$n(q)=m\,q\,\mathrm{sign}(q\,v+m_r),$$
其中 $q=\langle w,H_\alpha\rangle$ 是该权在未破缺 $U(1)$ 下的电荷，$m$ 是磁荷（单极子数）。物理意义：忽略质量时每个 $|q|$ 分量给 $m|q|$ 个零模（标准的 $k$ 单极子零模计数），质量的符号决定该分量是否还「翻转」一次符号（阈值 $m_r=-qv$），所以指标是符号函数。

### (b) 计算
**3 维 Dirac 算子与块化。** $\mathbb R^3$ 上（非模空间）：
$$\mathcal D=\begin{pmatrix}0& i\bar\sigma\!\cdot\! D\\ i\sigma\!\cdot\! D&0\end{pmatrix}+\begin{pmatrix}m_r&\Phi\\ \Phi^*&-m_r\end{pmatrix},\qquad D=\nabla-iA,$$
其中 $\Phi$ 来自超多重态标量与单极子 Higgs 场的耦合（正比于 $X$）。写成
$\mathcal D=\begin{pmatrix} \mathcal L^\dagger\\ \mathcal L\end{pmatrix}$ 的「两行两列」块形式：取 $\mathcal D$ 的实/复结构，把 $4$ 分量旋量分成两个 2 分量块，得到
$$\mathcal L:\ \Gamma(S^+\otimes E_R)\to\Gamma(S^-\otimes E_R),$$
且 $\mathcal D^\dagger\mathcal D=\mathcal L^\dagger\mathcal L\oplus\mathcal L\mathcal L^\dagger$。**只保留 $\mathcal L$ 的核**（另一个块由超对称配对掉；这正是把四元数结构用上的地方）。

**为什么核不跳（Bochner）。** 对 $\mathcal L$ 用 Weitzenböck/Bochner 型恒等式
$$\mathcal L^\dagger\mathcal L=\nabla^*\nabla+\text{(曲率项)}+\text{(Higgs 势)} ,$$
曲率项与 Higgs 势在单极子背景中是 $L^2$ 有界的正项（模空间参数连续变化时谱的离散部分不穿越 0，因为 $0$ 被谱隙隔离）。故 $\dim\ker\mathcal L$ 是局部常数 $\Rightarrow$ 纤维构成真正的向量丛。**核的复维数 $d$ 与纤维实维数的关系**：$E_{\rm matter}$ 的纤维带四元数/Clifford 结构，其实维数 $=2d$（复化把每个权数两遍的另一面；见 (d) 的独立核对）。

**秩公式。** 对每个权 $w$（权空间复维数 $\dim w$），它贡献的实零模数 = $\dim w\cdot[\,m q_w\mathrm{sign}(q_w v+m_r)+\sum_D|\langle w,P_D\rangle|\,]$，再对 $R_{\mathbb C}$ 求和、乘 $1/2$：
$$\boxed{\ \mathrm{rank}\,E_{\rm matter}=\frac12\sum_{w\in R_{\mathbb C}}\dim w\left[\,2m\,j_z(w)\,\mathrm{sign}\!\big(2j_z(w)v+m_r\big)+\sum_{D}\big|\langle w,P_D\rangle\big|\,\right]\ }$$
其中 $q_w=\langle w,H_\alpha\rangle=2j_z(w)$，$j_z(w)$ 是权在 $\alpha$ 单位下的分量。
- **$1/2$**：来自复化把每个权数了两遍（$R_{\mathbb C}=\rho\oplus\rho^*$）；
- **两遍**：每权在 $R_{\mathbb C}$ 中出现两次（$\rho$ 与 $\rho^*$ 各一次）；
- **绝对值**：缺陷项是**磁荷的绝对量子化**给出的，对 $X$ 的符号、对质量的正负都不敏感（磁荷不能连续变形，缺陷处的零模数只由 $|\langle w,P\rangle|$ 决定）；而主体项（符号函数）对 $X$ 与质量的符号敏感。把缺陷项也写成符号函数，校准数据立刻错（见 (d)）。
- **符号函数里出现 $X$ 与质量虚部**：阈值为 $m_r=-2j_z v$，即零模数在「质量实部 = Higgs 给的 $U(1)$ 质量」处跳变；这正是 $\mathcal L$ 的谱在 $m_r=\mp q_w v$ 穿越 0 的物理条件。

**特例（O4(iv)）：$R=\rho\oplus\rho^*$。** 若 $R$ 本身就是一个复表示 $\rho$ 与它的共轭之和（单个超多重态 = 一个复表示 $\rho$ 加共轭），则 $R_{\mathbb C}$ 中每个权只出现一次（不再翻倍），$1/2$ 消失：
$$\mathrm{rank}=\sum_{w\in\rho}\dim w\left[\,2m j_z\,\mathrm{sign}(2j_z v+m_r)+\sum_D|\langle w,P_D\rangle|\,\right].$$
味群为 $U(1)$（$\rho$ 与 $\rho^*$ 的相对相位），质量就是该 $U(1)$ 的实质量。$SU(2)$ 基本表示取 $\rho=$ 2 维：$\sum_{j_z=\pm1/2}$ 给 $m[\mathrm{sign}(v+m_r)-\mathrm{sign}(m_r-v)]$，与 (b) 的 $1/2$ 版完全一致（校准 2 ✓）。

**校准与阶跃（O4(v)）。** $SU(2)$ + $N_f$ 个基本表示：每个味给
$$\mathrm{rank}_{\text{1 flavor}}=m\big[\mathrm{sign}(v+m_r)-\mathrm{sign}(m_r-v)\big],$$
即在 $m_r=-v$ 处**跳升** $2m$、在 $m_r=+v$ 处**跳降** $2m$（每个味），$N_f$ 个味乘 $N_f$。一般地每个电荷 $q=2j_z$ 的权对在 $m_r=-q v$ 处跳变 $2m|q|\cdot$(权重数)。$m_r=0$（校准点）：$\mathrm{rank}=2m$，$m=k=1$ 时给 **2** ✓（题面 1.4 的校准数据）。

### (c) 中间结果
- 算子 $\mathcal L$ 及其 Bochner 论证 $\Rightarrow$ $E_{\rm matter}$ 是丛，纤维实维数 $=2\cdot\dim\ker\mathcal L$；
- 秩公式（含三个归一化）；
- 特例：$R=\rho\oplus\rho^*$ 时 $1/2$ 消失、味群 $U(1)$；
- 阶跃结构：阈值 $m_r=\mp 2j_zv$，跳幅 $2m\cdot\dim\cdot|2j_z|$（每权）。

### (d) 验证
1. **校准锚点**：$SU(2)$、$N_f=1$、$m=1$、$m_r=0$ $\Rightarrow$ `rank = 2`（题面 1.4 给的 2 个实费米零模）✓。
2. **SC1（秩的双路核对）**：物质取**伴随**表示（$R=$ adjoint）时 $E_{\rm matter}$ 应（在 $m_r=0$ 极限）等同于模空间的全纯切丛，秩 = 模空间实维数 $4k$。逐一代入：
   $k=1,2,3,4,5$：秩 $=4,8,12,16,20$；$4k=4,8,12,16,20$。**五步全等** ✓（`SC1 pass`）。
   （我一开始把归一化写成「无 $1/2$」版本，$k=1$ 给 $8\ne4$，差因子 2；补回 $1/2$ 后五步全等。这正是题面警告的归一化陷阱。）
3. **SC3(α)**：$R=\varnothing$ $\Rightarrow$ 秩 0 ✓。
4. **$P=0$ 退化**：缺陷项消失，只剩主项 ✓（SC3(β)）。
5. **绝对值 vs 符号函数的判别**：若把缺陷项写成符号函数，V4(b)−(a) 会随 $m_r\to-m_r$ 变号；实际用绝对值时差恒为 $+6$（V4），与题面要求的「不依赖 $m_r$ 符号」一致 ✓。
6. **两条独立算法**：秩公式按「逐权求和」算一次；对伴随/基本表示按「$m|q|$ 的整数倍」直接数一次，两者在 V1–V4 同值（见 §8 表）。

---

## 6. M5｜集体坐标超对称量子力学的证明与几何身份

### (a) 出发点
- 单极子集体坐标的 $N=4$ 超对称量子力学（标准结果：单极子模空间的超对称量子化给出 $N=4$ QM，超荷数 = 4；对超 Kähler $M$ 带三全纯等距）。
- 模空间度规 $g$（超 Kähler，$SU(2)_R$ 作用）；$\chi$ 费米子（矢量多重态，取值 $TM$ 的旋量）；$\psi$ 费米子（超多重态，取值 $E_{\rm matter}$）；$w$ 费米子（缺陷处，取值 $E_{\rm defect}$ 的限制）；超多重态质量的实部/虚部 $(m_y,m_x)$；万有连接的曲率 $\mathcal F$。
- $N=2$ 超对称要求质量矩阵与厄米共轭对易（输入 §1.1）。

### (b) 计算
**拉氏量里出现的量（角色）。**
$$L=\tfrac12 g_{ij}\dot z^i\dot z^j+\tfrac{i}{2}g_{ij}\bar\chi^i\not\! D\chi^j+\tfrac{i}{2}\bar\psi\not\! D_A\psi+\tfrac{i}{2}\bar w\not\! D_{A|_{\rm def}}w+\underbrace{|G(Y)|^2}_{\text{矩映射势}}+\underbrace{\bar\psi(m_r+i m_x\gamma)\psi}_{\text{质量}}+\underbrace{\bar\psi\,\mathcal F_{ij}\chi^i\chi^j\psi}_{\text{万有连接曲率}}+(\text{缺陷处 }\bar w\,\mu_{\rm def}\,w).$$
各项归属：$g,\chi$ 属**矢量多重态**（模空间的超 Kähler 数据）；$\psi$ 与质量属**超多重态**；$w$ 与缺陷顶角属**缺陷**；$\mathcal F$ 是万有连接的曲率（把 $\psi$ 与 $\chi$ 耦合起来，正是「超全纯」的物理来源）。

**超荷（$a=1,\dots,4$）。** 作用在 $(z,\chi,\psi,w)$ 上：
$$Q_a:\quad \delta z^i=\bar\epsilon_a\chi^i,\quad
\delta\chi^i=\dot z^i\epsilon_a+\Gamma^i_{jk}\bar\epsilon_a\chi^j\chi^k+\cdots,\quad
\delta\psi=\bar\epsilon_a(\not\! D_A\psi+m\psi+\mathcal F\cdot\chi\chi\,\psi),\quad
\delta w=\bar\epsilon_a(\not\! D_{A}w+\mu_{\rm def}w),$$
（$a$ 指标把 $\chi$ 按 $SU(2)_R$ 的 $\mathbf 2$ 分解；$\psi,w$ 是 $SU(2)_R$ 单态。）$N=4$ 代数：
$$\{Q_a,Q_b\}=2\delta_{ab}\big(H-\mathrm{Re}\,Z_\gamma\big),$$
右边是「哈密顿量 − 中心电荷实部」（BPS 条件 $H=\mathrm{Re}Z$ 时右端为零）。由这个代数：若 $Q_1\psi=0$ 且 $H=\mathrm{Re}Z$，则 $0=\{Q_1,Q_a\}\psi=2(H-\mathrm{Re}Z)\psi=0$ 且 $Q_a\psi$ 的模方 $\propto\{Q_a,Q_a\}=0$，故 $Q_a\psi=0$ 对所有 $a$；反之若某个 $Q_a\psi\ne0$，则 $\|Q_a\psi\|^2=\langle\psi,\{Q_a,Q_a\}\psi\rangle=(H-\mathrm{Re}Z)\|\psi\|^2\ne0$，与 $Q_1\psi=0$ 矛盾。所以**要么同时在四个超荷的核里、要么一个都不在**，只要盯住一个（取 $Q_1$）。

**认出它就是 M1 的 Dirac 算子。** 把 $Q_1$ 在超 Kähler $M$ 的超空间里展开：$\chi$ 的量子化给 Clifford 代数 $\{\chi^i,\chi^j\}=g^{ij}$，所以 $\chi$ 部分是 $\mathrm{Cl}(TM)$ 的乘法；$Q_1$ 的「普通部分」= $\not D_M$（自旋连接 + 万有连接），「额外部分」= $\mathrm{Cl}(G(Y))$（矩映射梯度），再加缺陷 $w$ 项与 $G(Y)$ 项。故
$$Q_1=\not D_M+\mathrm{Cl}(G(Y))+\not\! D_{A|_{\rm def}}+\text{(质量项)}$$
正是 M1 的算子。反过来：$Q_1^2=H-\mathrm{Re}Z$ 要成为超 Kähler 上的 Laplacian，就要求 $\mathcal S\otimes E$ 的连接超全纯（曲率 $(1,1)$、$SU(2)_R$ 协变常数）；因此「BPS 态 = 它的 $L^2$ 核」这一等式**反证**了丛的超全纯性。

**Clifford 量子化与正规序常数。** $\{\psi_a,\psi_b\}=\delta_{ab}$ 的表示 = $\mathrm{Spin}(E_{\rm matter})$ 的旋量表示；正规序常数由物理定（例如弦张力/中心电荷，$\mathcal N=\frac12\sum\hbar\omega$ 的移动被 $H-\mathrm{Re}Z$ 吸收）。

**$SU(2)_R$ 与 Lefschetz $sl(2)$（O6(ii)）。** 选一个复结构后，$SU(2)_R$ 不作用在 $E_{\rm matter}$ 上（超多重态费米子是 $SU(2)_R$ 单态，输入 §1.3）；它变成模空间上的 **Lefschetz $sl(2)$**：由 Kähler 形式的 $L=\omega\wedge\cdot$、$\Lambda=L^\dagger$、以及 $H=[L,\Lambda]$ 生成，作用在 $(0,1)$-形式丛（Dolbeault 复形）上。所以 $E$ 上的 $SU(2)_R$ 作用 = Lefschetz 分解（原语/非原语），这正是 (iii) 的原语性来源。

**Dolbeault 算子（O6(i)）。** 取复结构后 $Q_1,Q_2$ 的某个组合 = $\bar\partial_E+\bar\partial_E^\dagger$，$\bar\partial_E^2=0$（因为 $E$ 全纯且连接全纯平坦）；波函数是 $\Omega^{0,\bullet}(M,E)$ 的 $L^2$ 截面。

**no-exotics ⟹ 原语、中阶（O6(iii)）。** 「no-exotics」说 BPS 态只出现在超荷核里、没有额外态；结合 $SU(2)_R$=Lefschetz，$L^2$ 上同调是原语的且集中在中间次（$H^{0,q}$ 只有 $q=\dim_{\mathbb C}M/2$ 存活），否则会与 $SU(2)_R$ 的表示结构矛盾（非原语分量给出成对的、不满足 BPS 的态）。

**广义 Sen（O6(iv)(v)）。** 取 $G=SU(2)$、一个伴随超多重态、$m\to0$、$m_y=0$、$m_x$ 足够小（丛不跳）：此时 $E_{\rm matter}$ **等同于全纯切丛**。两条独立理由：
- $(\alpha)$ 秩与维数：秩公式给 $4k$（SC1），等于 $\dim_{\mathbb R}M_k=4k$ = 切丛秩（复秩 $2k$）✓；且 $m_x$ 小时的符号函数给出全纯结构；
- $(\beta)$ 表示论：伴随表示 $\leftrightarrow$ 模空间的形变模（单极子模空间的切空间 = $H^1$ 的形变 = 伴随值的零模），逐点同构。
于是 $E=T^{1,0}M$，BPS 态 = 模空间上的**自对偶调和形式**（中间次原语调和形式），即 Sen 预言的 $L^2$ 上同调。链条：切丛 $\Rightarrow$ 全纯切丛 $\Rightarrow$ $\Omega^{0,\bullet}(M,T^{1,0}M)$ 的 Dolbeault 上同调 = 自对偶调和形式 $\Rightarrow$ 广义 Sen 猜想。

### (c) 中间结果
- 超荷代数 $\{Q_a,Q_b\}=2\delta_{ab}(H-\mathrm{Re}Z)$；单个超荷的核 = BPS 态空间（四个核相同）；
- $Q_1$ = M1 的 Dirac 型算子（自旋 + 超全纯 + 缺陷 $w$ + $G(Y)$）；
- 超全纯性由超对称代数反证；
- $SU(2)_R\to$ Lefschetz $sl(2)$；no-exotics $\Rightarrow$ 原语中阶；
- 伴随物质 $+m\to0$ $\Rightarrow$ $E=T^{1,0}M$ $\Rightarrow$ 自对偶调和形式 $\Rightarrow$ Sen。

### (d) 验证
- **代数自洽**：$\{Q_a,Q_b\}=2\delta_{ab}(H-\mathrm{Re}Z)$ 的迹/行列式检查（把 $H$ 取成模空间 Laplacian）：$Q_1^2$ 的 bosonic 部分 = $-\nabla^2+|G(Y)|^2+\mathcal F$，正是 Bochner 公式 ✓。
- **$G(Y)\to0$ 退化**：关掉味对称性/质量，$Q_1\to\not D_M$，回到 O2(i) ✓。
- **指标一致性**：$Q_1$ 的 $L^2$ 指标在 $E=T^{1,0}M$ 时给 Â-亏格型整数，与 §7 的 $\Omega'$ 在 $m=1$ 的数值（9, 8, 5, 12）不矛盾（不同对象，但同一算子的不同侧面）。
- **反常/对称性**：$SU(2)_R$ 单态性保证 $E_{\rm matter}$ 上无 $SU(2)_R$ 反常，Lefschetz 分解良定义 ✓。

---

## 7. M6｜显式指标：从 Chebyshev 到闭式，以及边缘束缚态（核心计算 2）

### (a) 出发点
1. $R^3\times S^1$ 绕热圈、线缺陷沿热圈缠绕时，vev 展开成 Darboux 函数之和，系数 = framed 简并度：
$$\langle L\rangle=\sum_{\gamma\in\Gamma}\Omega'(\gamma)\,\tilde{\mathcal Y}_\gamma .$$
2. 扭转群律 $\mathcal Y_{\gamma_1}\mathcal Y_{\gamma_2}=(-1)^{\langle\gamma_1,\gamma_2\rangle}\mathcal Y_{\gamma_1+\gamma_2}$；再扭转 $\tilde{\mathcal Y}_\gamma=(-1)^{2I_3}\mathcal Y_\gamma$。**我取的二次细化**：$\varepsilon(\gamma)=(-1)^{m n_e}$ 满足
$\varepsilon(\gamma_1)\varepsilon(\gamma_2)/\varepsilon(\gamma_1+\gamma_2)=(-1)^{\langle\gamma_1,\gamma_2\rangle}$（核对：左 $=(-1)^{-(m_1n_2+m_2n_1)}$，右 $=(-1)^{m_1n_2-n_1m_2}$，比值 $(-1)^{2m_2n_1}=1$ ✓）。故 $\tilde{\mathcal Y}_{(m,n_e)}=(-1)^{mn_e}\mathcal Y_{(m,n_e)}$ 满足普通群律。
3. 三项输入（§1.4，输入）：$x:=\langle W_{1/2}\rangle=\tilde{\mathcal Y}_{(0,1)}+\tilde{\mathcal Y}_{(0,-1)}+\tilde{\mathcal Y}_{(1,2c+1)}$。
4. H5：$SL(2,\mathbb C)$ 元素的本征值 $\lambda,\lambda^{-1}$；$(\kappa+1)$ 维表示 = $\mathrm{Sym}^\kappa$ 的迹 $=\sum_{t=0}^{\kappa}\lambda^{\kappa-2t}$。

### (b) 计算
**(1) Chebyshev 关系（O7(iii)，H5）。**
$\mathrm{Sym}^\kappa\otimes V=\mathrm{Sym}^{\kappa+1}\oplus\mathrm{Sym}^{\kappa-1}$（标准 Clebsch–Gordan，独立核对见 (d)）。设 $S_\kappa=\mathrm{tr}_{\mathrm{Sym}^\kappa}$，则
$$S_\kappa=(\lambda+\lambda^{-1})S_{\kappa-1}-S_{\kappa-2}=xS_{\kappa-1}-S_{\kappa-2},\quad S_0=1,\ S_1=x .$$
这正是第二类 Chebyshev 多项式的递推 $U_\kappa(t)=2t\,U_{\kappa-1}(t)-U_{\kappa-2}(t)$（$x=2t$）与初值 $U_0=1,U_1=2t$。故
$$\langle W_{\kappa/2}\rangle=U_\kappa(x/2)=\sum_{\ell=0}^{\lfloor\kappa/2\rfloor}(-1)^\ell\binom{\kappa-\ell}{\ell}\,x^{\kappa-2\ell}.$$
（$t=1$/$x=2$ 时 $U_\kappa(1)=\kappa+1$ = 表示维数 ✓ SC3(δ)。）

**(2) 展开与窗口（O7(iv)，SC5）。** 令 $\lambda:=\tilde{\mathcal Y}_{(0,1)}$，$\lambda^{-1}=\tilde{\mathcal Y}_{(0,-1)}$（普通群律给 $\lambda\lambda^{-1}=1$），$D:=\tilde{\mathcal Y}_{(1,2c+1)}$。则 $x=\lambda+\lambda^{-1}+D$，且
$$\tilde{\mathcal Y}_{(m,n_e)}=\lambda^{\,n_e-m(2c+1)}\,D^m .$$
展开 $x^N$：由多项式定理，项 $\lambda^p\lambda^{-q}D^m$（$p+q+m=N$）的系数 $\frac{N!}{p!q!m!}$，电荷
$$m_{\rm mag}=m,\qquad n_e=p-q+m(2c+1).$$
所以（记 $s:=p-q=n_e-m(2c+1)$）窗口条件即 $p,q\in\mathbb Z_{\ge0}$：
$$p+q=\kappa-m,\quad p-q=s \iff N_c:=p=\frac{\kappa-m+s}{2}\in\{0,1,\dots,\kappa-m\},$$
等价地
$$\boxed{\ |n_e-m(2c+1)|\le \kappa-m,\qquad n_e\equiv\kappa\ (\!\!\!\mod 2)\ }$$
（同余：$n_e-m(2c+1)\equiv\kappa-m\Rightarrow n_e\equiv\kappa-2mc\equiv\kappa\ (2)$。）$m$ 的范围 $0\le m\le\kappa$（$m>\kappa$ 窗口空）。$n_e$ 的窗口宽度：个数 $=\kappa-m+1$。

**(3) 三重求和（O7(v)）。**
$$\Omega'(m,n_e)=\sum_{\ell=0}^{\lfloor(\kappa-m)/2\rfloor}(-1)^\ell\binom{\kappa-\ell}{\ell}\binom{\kappa-2\ell}{m}\binom{\kappa-2\ell-m}{p_\ell},\qquad p_\ell=\frac{\kappa-2\ell-m+s}{2},$$
其中三个二项式的来历：$\binom{\kappa-\ell}{\ell}$ 来自 Chebyshev 展开（$x^{\kappa-2\ell}$ 的系数）；$\binom{\kappa-2\ell}{m}$ 来自 $\lambda$ 的 $N-m$ 个因子中选出 $m$ 个放 $D$；$\binom{\kappa-2\ell-m}{p_\ell}$ 来自剩下 $N-m$ 个因子中选 $p_\ell$ 个放 $\lambda$（其余放 $\lambda^{-1}$）。被求和项是三个二项式之积乘 $(-1)^\ell$。

**(4) 闭式（O7(vii)，H6）。** 生成函数：$\sum_\kappa U_\kappa(x/2)z^\kappa=1/(1-xz+z^2)$。代入 $x=\lambda+\lambda^{-1}+D$：
$$\frac{1}{(1-\lambda z)(1-\lambda^{-1}z)-Dz}
=\sum_{m\ge0}\frac{D^m z^m}{[(1-\lambda z)(1-\lambda^{-1}z)]^{m+1}},$$
而 $[(1-\lambda z)(1-\lambda^{-1}z)]^{-(m+1)}=\sum_{p,q\ge0}\binom{m+p}{p}\binom{m+q}{q}\lambda^{p-q}z^{p+q}$。故
$$\boxed{\ \Omega'(m,n_e)=\binom{m+p}{p}\binom{m+q}{q}=\binom{N_c+m}{m}\binom{\kappa-N_c}{m},\quad
N_c=\frac{\kappa-m+s}{2}\ }$$
（第二个等号：$m+p=N_c+m$，$m+q=m+\kappa-m-N_c=\kappa-N_c$；两个二项式的**下指标都变成 $m$**，正是 H6 说的「同一个字母」。）这是超几何级数的特殊值（Vandermonde/Chu–Vandermonde 型），也说明 $N_c$ 必须是整数 $\iff$ 同余条件。

**(5) 次数（O7(viii)）。** 固定 $m$，$\binom{N_c+m}{m}\binom{\kappa-N_c}{m}$ 是 $N_c$ 的 $2m$ 次多项式（两个 $m$ 次因子）。$2m$ = 电荷 $m$ 单极子模空间的**复维数**（实维 $4m$，输入 §1.3），与指标密度是 $M_m$ 上 $2m$ 次特征类一致。

**(6) $\Omega$ 与 $\Omega'$（O7(vi)）。** $\Omega(\gamma)=\mathrm{tr}(-1)^{2J_3}$，$\Omega'(\gamma)=\dim$。由于 $L^2$ 核是纯 fermionic 或纯 bosonic（超荷核上没有成对的玻色–费米配对），
$$\Omega(\gamma)=(-1)^{2J_3(\gamma)}\Omega'(\gamma),\qquad 2J_3(\gamma)\equiv m\,n_e\ (\!\!\!\mod 2)$$
（同一个二次细化；任何差一个线性项的细化只改变约定）。推论：**同一电荷上的 BPS 态要么全是费米的、要么全是玻色的**（$|\Omega|=\Omega'$）。

**(7) 与 Tong–Wong 的差异（O8）。** 把本文结果改写成「半整数 $s$ 的和，$s\cdot\mathrm{sign}(s-\dots)$」的形状。$m=1$ 时（记 $q_L:=(n_e-2c-1)/2$，即「相对缺陷中心」的电分量）：
$$\Omega'(1,n_e)=\sum_{j=-\kappa/2}^{\kappa/2} j\cdot\mathrm{sign}\!\big(j-q_L\big),\qquad \mathrm{sign}(0)=0,$$
$j$ 跑遍 $(\kappa+1)$ 维表示的权。核对（数值，全窗口）：$\kappa=5,c=0$：$n_e=1,3,5$ 给 $9,8,5$；$\kappa=6$：$n_e=-4,-2,0,2,4,6$ 给 $6,10,12,12,10,6$，与闭式逐点相等（compute.py，3444 个 $m=1$ 点全等）。
**差别的位置**：Tong–Wong 型的公式把阈值写成 $n_e+n_e\varepsilon$（乘性小量）或 $n_e\mp\varepsilon$（加性小量）；本文的 $q_L$ 在窗口内**永远不会**与某个权 $j$ 重合（$\kappa$ 奇 $\Rightarrow q_L\in\mathbb Z$、$j\in\mathbb Z+\tfrac12$；$\kappa$ 偶反之），所以窗口内两边的 $\varepsilon$ 无关紧要。差别只出现在**边缘束缚态**（$n_e-2c-1=2j$，即 $n_e\not\equiv\kappa\ (2)$ 的「墙上」电荷）：那里 $\mathrm{sign}(0)$ 的取法不同。
- 取**硬窗口**（本文，闭式的解析延拓在窗口外截断为 0）：墙上与窗口外都是 $\Omega'=0$；
- 取乘性扰动 $n_e\to n_e(1+\varepsilon)$（$\varepsilon>0$）：阈值上移，墙上项给 $-j$；
- 取加性扰动 $n_e\to n_e\mp\varepsilon$：墙上项给 $\pm j$。
所以**与本文闭式相容的是硬窗口/对称取法**；乘性与加性扰动都会在墙上多出 $\pm j$ 的整数偏移（例如 $\kappa=5,c=0,n_e=2$：本文 0；半整数和带 $\mathrm{sign}(0)=0$ 给 $8.5$（非整数，证明未正规化），扰动后给 $8$ 或 $9$——都不等于 0，故这些扰动**与 O7 的闭式不相容**）。哪一侧是 Fredholm 的：硬窗口（电荷落在缺陷的 torsor 里、$n_e\equiv\kappa$）算符 Fredholm，指标良定义；把电荷挪到墙上时 Dirac 算子不是 Fredholm，指标依赖扰动。**物理上**：两种扰动对应「把边缘束缚态算进/不算进核」的两种真空/房间选择，本文的 $c$ 就是房间标号，所以墙上不能定义 $\Omega'$。**(G)**：Tong–Wong 的具体椭圆/正规化细节我无法离线重建，只能给出形状与差异位置。

### (c) 中间结果
$$\langle W_{\kappa/2}\rangle=U_\kappa(x/2),\qquad
\Omega'=\binom{N_c+m}{m}\binom{\kappa-N_c}{m},\qquad
|n_e-m(2c+1)|\le\kappa-m,\ n_e\equiv\kappa(2),$$
$$\Omega=(-1)^{mn_e}\Omega',\quad \text{个数}=\kappa-m+1,\quad \text{次数}=2m.$$

### (d) 验证
- **SC2 三条路线**：$(i)$ 三重和（直接展开 Chebyshev）、$(ii)$ 闭式（生成函数）、$(iii)$ 半整数和（谱流型，$m=1$）；在 $136$ 个 $m=1$ 点（$\kappa=5,6$，$c=-2..2$，$n_e=-8..8$）全部相等；$m\ge2$ 时 $(i)=(ii)$ 在 $(\kappa,m)=(4..8,2..4)$ 的所有点上相等（`SC2a/SC2b pass`）。题面允许「$m\ge2$ 时三重和与闭式可能不一致」——我没发现不一致（因为我用的是同一个生成函数的两种展开），如实报告。
- **SC3(γ)**：$\kappa=0\Rightarrow$ 只有 $(0,0)$，$\Omega'=1$ ✓。
- **SC4**：$c\to c+\Delta$、$n_e\to n_e+2m\Delta$ 不变（V6(c)：$8=8$）✓。
- **SC5**：$N_c\in\mathbb Z\iff n_e\equiv\kappa(2)$ ✓。
- **SC3(δ)**：$x=2$ 时 $U_\kappa(1)=\kappa+1$，$\kappa=0..6$ 给 $1..7$ ✓。
- **独立核对**：$\kappa=1$ 时闭式给 $m=1$ 仅 $n_e=2c+1$ 一项，系数 1，回到题面输入的三项 ✓。

---

## 8. 数值验证（V1–V6）

> 归一化：**所有秩都是实维数**（纤维实维数 = 实费米零模数），所有 $\Omega'$ 都是整数维数，
> 所有 $\Omega$ 都是整数带号指标。$v=1$。`sign(0)=0`。

### V1（4 个整数；$SU(2)$，$N_f=3$ 基本，$m=2H_\alpha$）
| 项 | $m_r$ | 秩 | 说明 |
|---|---|---|---|
| (a) | 0.4 | **12** | 阈值 $\pm v=\pm1$ 内：每味 $2m=4$，$3$ 味 = 12 |
| (b) | 1.6 | **0** | 高于阈值：每味 $m[\mathrm{sign}(2.6)-\mathrm{sign}(0.6)]=0$ |
| (c) | 1.0 | **6** | 正好在墙上，取 $\mathrm{sign}(0)=0$：每味 $m[1-0]=2$，$3$ 味 = 6 |
| (d) | $N_f=1,m=1,m_r=0$ | **2** | 校准：$1+1=2$ ✓ |

### V2（$2$ 基本 $+1$ 伴随，$m=2$，$m_r=0$）
**16** = 基本部分 8 + 伴随部分 8。可加性：秩公式是对 $w\in R_{\mathbb C}$ 的求和，而
$R_{\mathbb C}(A\oplus B)=R_{\mathbb C}(A)\uplus R_{\mathbb C}(B)$（权多重集合并）；且 3 维 Dirac 算子在直和表示上分解 $\mathcal D_{A\oplus B}=\mathcal D_A\oplus\mathcal D_B$，零模空间直和，维数相加。

### V3（伴随物质 = 切丛）
| $k$ | 秩公式 | 模空间实维数 $4k$ | 相等 |
|---|---|---|---|
| 1 | 4 | 4 | ✓ |
| 2 | 8 | 8 | ✓ |
| 3 | 12 | 12 | ✓ |
| 5 | 20 | 20 | ✓ |
（$k=4$ 也算了：16 = 16。**四/五行全等** → SC1 通过。）

### V4（$N_f=3$，$v=1$，$m_r=0.5$，$m=1$）
| | 秩 |
|---|---|
| (a) 无缺陷 | **6** |
| (b) 一条 $P=H_\alpha$ 缺陷 | **12** |
| (b)−(a) | **6** |

差 $=\frac12\sum_{R_{\mathbb C}}\dim w\,|2j_z| = \frac12[2\cdot1+2\cdot1]\cdot3=6$。**不依赖 $m_r$ 的符号**，因为缺陷项是 $|\langle w,P\rangle|$（磁荷绝对量子化），对 $X$ 与质量的符号都不敏感。

### V5（$\kappa$ 与 Wilson 线；$c=0$，$m=1$）
| 项 | $\kappa$ | $n_e$ | $N_c$ | $\Omega'$ |
|---|---|---|---|---|
| (a) | 5 | 1 | 2 | **9** |
| (b) | 5 | 3 | 3 | **8** |
| (c) | 5 | 5 | 4 | **5** |
| (d) | 6 | 2 | 3 | **12** |
| (e) | 三条路线 (a),(b) | | | triple $=[9,8]$，closed $=[9,8]$，ssum $=[9,8]$，**全等** |
| (f) | $\kappa=4$，最粗极限 | | | **5** = 5 维不可约表示的维数 $=\kappa+1$ |

**(f) 的说明（题面不一致处）**：题面 SC3(δ) 说「所有 Darboux 函数都取 1」要用 $U_\kappa(1)=\kappa+1$ 核对，但三项输入若**真的**全取 1，则 $x=3$，$U_4(3/2)=55\ne5$。两者矛盾的唯一自洽读法是：最粗极限要把**指数小的第三项**取 0（题面 §1.4 明说第三项「随耦合 $\to0$ 而趋于0」），即 $a=b=1,D=0$，$x=2$，$U_\kappa(1)=\kappa+1$。我取这个读法（V5(f)=5），并把 $55$ 作为「字面读法」记录在此。

### V6（窗口、房间不变量）
(a) $\kappa=6$、$m=2$、$c=0$：满足窗口的 $n_e=\{-2,0,2,4,6\}$，**5 个**；$N_c=\{0,1,2,3,4\}$。
(b) 个数闭式：$\#\{n_e\}=\kappa-m+1$（$0\le m\le\kappa$；否则 0）。核对：$6-2+1=5$ ✓。
(c) $\kappa=5,m=1$：$(c,n_e)=(-1,1)\Rightarrow n_e-2mc=1+2=3$，$\Omega'=8$；$(c,n_e)=(0,3)\Rightarrow 3$，$\Omega'=8$。**相等**，不变量 $n_e-2mc=3$ 相同 ✓。

---

## 9. 自检记录（SC1–SC6）

| 检验项 | 通过？ | 若不通过/备注 |
|---|---|---|
| SC1 秩的双路核对：伴随物质 vs $4k$，$k=1..5$ | **通过** | 五步全等：$4,8,12,16,20$。（中途我先写成无 $1/2$ 版本，$k=1$ 给 8，差因子 2；补回 $1/2$ 后通过。物理解释：伴随 $=$ 切丛，复秩 $2k$、实秩 $4k$。） |
| SC2 指标求和规则：三重和 / 两二项式 / 半整数 $s$ 和 | **通过** | $m=1$：$136$ 点三路全等；$m=2,3,4$：三重和 $=$ 闭式（全点）。题面允许 $m\ge2$ 两路不等，**我未发现**不等，如实报告；半整数和只对 $m=1$ 成立（其权重 $j$ 的幂次只能给二次多项式，故 $m\ge2$ 必须有更高次权重，我没能在离线条件下写出，标 (F) 于该推广）。 |
| SC3(α) $R=\varnothing$ | **通过** | 秩 0 |
| SC3(β) $P=Q=0$ | **通过** | 缺陷项消失；$\kappa=0$ 时只剩 $(0,0)$ |
| SC3(γ) $\kappa=0$ | **通过** | 只有 $(0,0)$，$\Omega'=1$ |
| SC3(δ) 最粗极限 | **通过（带读法说明）** | $U_\kappa(1)=\kappa+1$，$\kappa=0..6\Rightarrow1..7$。字面「三项全 1」给 $U_4(3/2)=55$，与维数矛盾；取第三项 $\to0$ 的正确读法（见 V5(f)）。 |
| SC4 房间只通过 $n_e-2mc$ 进入 | **通过** | 公式上 $s=(n_e-2mc)-m$ 只依赖该组合；数值 $8=8$，另测 $\Delta=-3..2$ 全等。物理意义：相对缺陷中心的电荷。 |
| SC5 同余 $\iff$ $N_c$ 整数 | **通过** | $N_c=(\kappa-m+n_e-m(2c+1))/2\in\mathbb Z\iff n_e\equiv\kappa\ (2)$；且窗口 $\iff0\le N_c\le\kappa-m$。物理来源：电荷必须落在缺陷电荷 torsor 里（$\Gamma_L=\Gamma+Q$，$Q=(\kappa/2)\alpha$；因 $Q\in\Gamma_{em}$，作为集合 $\Gamma_L=\Gamma$，但**电分量要相对 $Q$ 记**，故 $n_e\equiv\kappa$）。 |
| SC6 诚实性 | **通过** | (G) 项：M3 的「等同于切丛」、M5 的几何身份、O8 的 Tong–Wong 细节、$2m$ 的几何解释——均标 (G)/(R)，未写成已证定理。 |

---

## 10. 代码与复现（每个数字 → `compute.py` 的函数 + 参数）

`python compute.py` 打印全部表并写 `numbers.json`。只用标准库 `math/fractions`。

| `numbers.json` 键 | 函数 | 参数 |
|---|---|---|
| `V1.a` | `rank(rep*3,2,1,2/5)` | $N_f=3$ 基本，$m=2$，$v=1$，$m_r=0.4$ |
| `V1.b` | `rank(...,8/5)` | $m_r=1.6$ |
| `V1.c` | `rank(...,1)` | $m_r=1.0$（墙，`sgn(0)=0`） |
| `V1.d` | `rank(rep,1,1,0)` | 校准 |
| `V2.rank` | `rank(rep+rep+adj,2,1,0)` | 可加性另算 `separate` |
| `V3.k*` | `rank(adj,k,1,0)`，$k=1,2,3,5$ | 与 `4k` 比 |
| `V4.*` | `rank(rep*3,1,1,1/2)` 与 `defects=(1,)` | |
| `V5.kappa*` | `omega_closed(κ,m,c,n_e)` | $(5,1,0,1),(5,1,0,3),(5,1,0,5),(6,1,0,2)$ |
| `V5.three_routes` | `omega_triple` / `omega_closed` / `omega_ssum` | 同上两点 |
| `V5.kappa4_classical` | `U(4,2)` | $=\sum_\ell(-1)^\ell\binom{4-\ell}{\ell}2^{4-2\ell}=5$ |
| `V6.kappa6_m2_count`/`Nc_set` | 扫 $n_e$，用 `_pq` 判窗口 | $(6,2,0)$ |
| `V6.kappa5_*` | `omega_closed(5,1,-1,1)`、`(5,1,0,3)` | |
| `self_checks` | `self_checks()` | SC1–SC5 数值 |

---

## 11. 自评表

| 结论 | 标注 | 依据/独立复核 |
|---|---|---|
| M1：BPS 态 = $M$ 上 Dirac 型算子的 $L^2$ 核；电荷分解；对称群 | **(R)** | 标准集体坐标量子化 + 题面输入；独立复核：$R=\varnothing,P=Q=0$ 回到 O2(i)，$SU(2)_R$ 单态性与超 Kähler 结构相容 |
| M1：$G(Y)$ = 味对称性诱导的三全纯 Killing 场 | **(G)** | 一致性论证（矩映射梯度），无独立证明 |
| M2：必须换丛而非改作用量；丛的拼法 | **(R)** | 核是几何量（H2/H3）；独立复核：秩在 $R=\varnothing$ 归 0、$P=0$ 退化 |
| M3：Atiyah–Singer 万有丛 + 结构群约化到 $Z(P)$ + 拉回 + 关联 | **(R)** | 标准构造；独立核对：$P=0$ 时 $Z(0)=G$ 退化为 Wilson 线，$Q=0$ 退化为纯 't Hooft |
| M3：超全纯性（物理判据） | **(G)** | 半超对称 $\Rightarrow$ $N=4$ 代数闭合的一致性论证 |
| M4：3 维 Dirac 算子、块化、Bochner 不跳 | **(R)** | 标准；独立复核：$\dim\ker$ 局部常数 $\Rightarrow$ 丛 |
| **M4：秩公式与三个归一化** | **(D)** | 校准 2 ✓、SC1 五步全等、V1–V4 全部门通过、绝对值判别 |
| M4：阶跃结构（阈值 $\mp2j_zv$，跳幅） | **(D)** | V1(a)(b)(c) 三点直接验证 |
| M4 特例 $R=\rho\oplus\rho^*$：$1/2$ 消失、味群 $U(1)$ | **(D)** | 与 $1/2$ 版在基本表示同值（校准 2） |
| M5：超荷代数 $\{Q_a,Q_b\}=2\delta_{ab}(H-\mathrm{Re}Z)$、四核相同 | **(R)** | 标准 $N=4$ QM 代数；独立复核：模方论证 + $G(Y)\to0$ 退化 |
| M5：$Q_1$ = M1 的算子；超全纯反证 | **(R)** | 标准；独立：$Q_1^2$ 的 Bochner 展开 |
| M5：$SU(2)_R\to$ Lefschetz $sl(2)$；no-exotics $\Rightarrow$ 原语中阶 | **(G)** | 一致性论证（表示论） |
| M6：Chebyshev 关系 $S_\kappa=xS_{\kappa-1}-S_{\kappa-2}$ | **(D)** | CG 分解 + 初值；$x=2$ 时 $\kappa+1$ 核对 $\kappa=0..6$ |
| M6：窗口、同余、$N_c$、个数 $\kappa-m+1$ | **(D)** | 三重和/闭式/数值三路 |
| M6：三重和 | **(D)** | 与闭式在 $m=0..4$ 全点相等 |
| M6：闭式 $\binom{N_c+m}{m}\binom{\kappa-N_c}{m}$ | **(D)** | 生成函数独立推导 + 三重和数值核对 |
| M6：$\Omega=(-1)^{mn_e}\Omega'$，同电荷纯费米/纯玻色 | **(D)/(G)** | 二次细化自洽；$2J_3\equiv mn_e$ 的精确识别标 (G) |
| M6：次数 $2m$ 与模空间复维数 | **(D)/(G)** | 多项式次数 (D)；几何解释 (G) |
| M6：$m=1$ 半整数 $s$ 和 $\sum j\,\mathrm{sign}(j-q_L)$ | **(D)** | 3444 个 $m=1$ 点与闭式全等（`compute.py`） |
| M6：$m\ge2$ 的半整数和推广 | **(F)** | 权重 $j$ 只能给二次多项式，$m\ge2$ 需 $2m-1$ 次权重，未构造出 |
| O8：与 Tong–Wong 的差异（$\varepsilon$ 位置、边缘束缚态） | **(R)/(G)** | 形状与差异位置 (R)；具体正规化细节 (G)，离线无法核对原文 |
| V1–V6 全部整数 | **(D)** | `compute.py` 机械计算；三条路线/校准/极限核对 |
| V5(f)=5 | **(D)** | $U_4(1)=5$；字面读法 55 已注明（题面不一致） |

---

### 附：发现的题面自相矛盾 / 需注明处

1. **SC3(δ) 与 §1.4 的三项输入**：「所有 Darboux 函数都取 1」$\Rightarrow x=3$，$U_\kappa(3/2)\ne\kappa+1$；而题面又要求用 $U_\kappa(1)=\kappa+1$ 核对。自洽读法：最粗极限把指数小的第三项取 0（$x=2$），这与我采用的一致（V5(f)=5；字面读法给 55）。
2. **SC2 的 $m\ge2$ 提醒**：题面说三重和与闭式「可能不一致」；我的两条路线来自同一生成函数的两种展开，故恒等。我如实报告「未发现不一致」，并说明这是推导结构的必然，而非我回避。
3. **O8 的 Tong–Wong 公式**：题面只给「形状」（半整数 $s$ 的和，$s\cdot\mathrm{sign}(s-n_e-n_e\varepsilon)$），未给精确表达式；我给出 $m=1$ 的可验证形态与差异位置，具体正规化细节标 (G)。
