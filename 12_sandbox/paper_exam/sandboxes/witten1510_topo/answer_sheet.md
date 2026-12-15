# 答卷：witten1510_topo（闭卷离线重建）

## 0. 摘要

A=i⟨u|∂u⟩、C=∫TrF/2π。绕数=小S² Berry通量、三维NN求和零。QWZ临界u=-2,0,2，C(-1)=1,C(1)=-1。Haldane M_c=3，ΔK=8,ΔK'=4，C1=1,C4=0，自旋Hall=2。四Weyl点χ和0，k*=(1,-1,1,-1,0)。CS系数=Hall系数；FQH ν_eff=1/8，电荷3/8，单极子1/8，n_min=5，简并8，d(2,1)=4,d(2,2)=2。V4 ν_L=1,ν_R=-1,N_edge=2；反号后1,0。SC全过。

### 0.1 题面符号 → 代码/答卷辅助符号对照表

| 题面符号 | 代码/辅助符号 | 说明 |
|---|---|---|
| \(\mathbf h=(h_x,h_y,h_z)\)，\(h_0\) | `h`（3 元数组），`h0` | 代码中 `h` 不含 \(h_0\)，本征态只依赖 \(\mathbf h\) |
| \(\mathcal A_j,\mathcal F_{ij}\) | `A_j`, `F` | 见 §1 约定 |
| \(C\) | `C` | Berry 曲率积分 |
| \(\chi_\alpha,w_\alpha\) | `chi`, `w` | 手征性/绕数 |
| \(\mathbf k,\ k_\parallel,\ k_\perp\) | `k`, `kpar`, `kperp` | 动量 |
| \(k^*\) | `kstar` | \(U\times U'\) 上的 Berry 通量 |
| \(K,K'\)，\(M,M_c\) | `K`, `Kp`, `M`, `M_c` | Haldane |
| \(t,t_2,\varphi\) | `t`, `t2`, `phi` | Haldane 参数 |
| \(L_j,\rho\) | `L1..L5`, `rho` | V3 |
| \(\alpha,\hat\alpha,\alpha_{1,2}\) | `alpha`, `alpha_hat`, `twist` | 磁通/twist |
| \(\nu,\nu_{\rm eff},\nu_L,\nu_R\) | `nu`, `nu_eff`, `nu_L`, `nu_R` | CS 系数 |
| \(r,q,Q_{\rm mono},n_{\min}\) | `r`, `q`, `Q_mono`, `n_min` | FQH |
| \(s,s',d(s,s')\) | `s`, `sp_`, `d_dim` | Wilson 代数 |
| \(N_{\rm edge}\) | `N_edge` | 边缘模净数 |
| \(\mu\) | `mu` | V3 参数 |
| \(U,U'\) | `U`, `U'` | 辅助 QH 系统 |

---

## 1. 记号与输入

### 1.1 本卷使用的全部题面输入

1. **全局约定**：\(\hbar=c=1\)；\(h=2\pi\)；\(D_i=\partial_i-iA_i\)；磁通量子 \(2\pi\)；\(\epsilon^{012}=+1\)；\(J_i=-\delta I/\delta A_i\)；二维 BZ \(k_x,k_y\in[-\pi,\pi)\)。
2. **Berry 几何**：秩 1 时 \(\mathcal A_j=i\langle u|\partial_{k_j}u\rangle\)，\(\mathcal F_{ij}=\partial_i\mathcal A_j-\partial_j\mathcal A_i\)，\(C=\frac1{2\pi}\int_{T^2}\operatorname{Tr}\mathcal F\)。
3. **二能带**：\(H=h_0\sigma_0+\mathbf h\cdot\boldsymbol\sigma\)；\(\epsilon_\pm=h_0\pm|\mathbf h|\)；交叉点手征性 \(\chi_\alpha=\operatorname{sign}\det(\partial h_i/\partial k_j)|_\alpha\)。
4. **Chern–Simons**：\(\mathrm{CS}(A)=\frac1{4\pi}\int d^3x\,\epsilon^{ijk}A_i\partial_jA_k\)，\(i,j,k=0,1,2\)；\(I=\nu\,\mathrm{CS}(A)\)；Hall 系数以 \(e^2/h\) 为单位；无下标 \(k\) 只表示整数 level/Hall 系数。
5. **FQH 模型输入**：\(I_{\rm eff}=\frac1{2\pi}\int\epsilon A\partial a-\frac r{4\pi}\int\epsilon a\partial a\)，\(a\) 紧致；准粒子源 \(q\int dx^0a_0\)；Wilson 环 \(W_s(\ell)=\exp(is\oint_\ell a)\)；\(r=8,q=3\)（V5）。
6. **Haldane 模型输入**：蜂窝晶格基矢 \(\mathbf a_1=(\sqrt3,0)\)、\(\mathbf a_2=(\sqrt3/2,3/2)\)；\(\boldsymbol\delta_1=(0,1)\)、\(\boldsymbol\delta_2=(\sqrt3/2,-1/2)\)、\(\boldsymbol\delta_3=(-\sqrt3/2,-1/2)\)；次近邻位移 \(\mathbf b_1=\mathbf a_1,\mathbf b_2=-\mathbf a_2,\mathbf b_3=\mathbf a_2-\mathbf a_1\)；\(H=H_{\rm NN}+H_{\rm NNN}+H_M\)，A 子晶格相位 \(e^{+i\varphi}\)、B 子晶格 \(e^{-i\varphi}\)；V2 取 \(t=1,t_2=1/\sqrt3,\varphi=-\pi/2\)，\(M=1,4\)。
7. **V1–V5 模型输入**：QWZ 哈密顿量及 \(u=\pm1\)；三维 Weyl 模型参数 \(\mu=1/2\)；六个 2+1 Dirac 费米子的质量表；\(r=8,q=3\)。

### 1.2 哪些是输入、哪些是标准结果（R）、哪些是本文推导（D）

- **题目输入（不是 R）**：上述哈密顿量、拉氏量、CS 归一化、Haldane 实空间跃迁规则、V1–V5 的具体参数。
- **标准结果（R，均在正文给独立核对）**：绝热 Berry 相位的定义；1+1 与 3+1 手征反常及 anomaly inflow；大规范变换与 CS level 的物理量子化（含自旋流形上奇 level 的说明）；Dirac 单极通量量子化 \(\int F/(2\pi)\in\mathbb Z\)；环面 CS 正则量子化与 Wilson 环代数；2+1 有质量 Dirac 的视差反常；Haldane 模型的物理背景与 Kane–Mele 关系；三维 TI 的表面 Dirac 模 \(Z_2\) 稳定性。
- **本文从输入推出（D）**：二能带线性化与绕数、投影子曲率、Nielsen–Ninomiya 求和规则、QWZ/Haldane 的能带与 Chern 数、Weyl 点枚举与 \(k^*\)、CS/Hall 响应、FQH 的准粒子电荷/单极子电荷/Wilson 维数、twist 与 TKNN 等价、畴壁边缘模、V1–V5 全部数值。正文中逐处标注。

---

## 2. M1｜交叉、Berry 几何与求和规则

### (a) 出发点

1. **模型**：二能带 \(H=h_0\sigma_0+\mathbf h(\mathbf k)\cdot\boldsymbol\sigma\)。这是题面输入。由 Pauli 矩阵代数直接得
   \[
   H^2=(h_0^2+|\mathbf h|^2)\sigma_0+2h_0\mathbf h\cdot\boldsymbol\sigma,\qquad
   \epsilon_\pm(\mathbf k)=h_0(\mathbf k)\pm|\mathbf h(\mathbf k)|.
   \]
2. **交叉条件**：\(\mathbf h=0\) 时两带简并。三维动量空间有三个可调实数 \(h_i\)，一般可让 \(\mathbf h=0\) 有孤立解；二维 BZ 中一般需调一个外部参数（如 \(u\) 或 \(M\)）才闭合。
3. **Berry 几何定义**：题面给定 \(\mathcal A_j=i\langle u|\partial_{k_j}u\rangle\) 与 \(\mathcal F_{ij}=\partial_i\mathcal A_j-\partial_j\mathcal A_i\)。绝热平行移动给出 Berry 相位 \(\gamma=\oint\mathcal A\cdot d\mathbf k\)，这是标准结果 **(R)**；下面用二能带显式本征态核对其符号。
4. **标准结果 (R)**：1+1 维手征费米子规范反常、3+1 维 Weyl 费米子手征反常、三维有边界系统的 anomaly inflow。这些只作为类比/后续使用，正文会给独立核对（M2、M3、M4）。

### (b) 计算

#### M1.1 线性化、绕数与手征性

在交叉点 \(\mathbf k_\alpha\) 附近写 \(\mathbf q=\mathbf k-\mathbf k_\alpha\)，令
\[
J_{ij}=\left.\frac{\partial h_i}{\partial k_j}\right|_{\mathbf k_\alpha},\qquad
h_i\simeq J_{ij}q_j ,\qquad
H\simeq h_0+\sum_{a=1}^{3}\left(\sum_j J_{aj}q_j\right)\sigma_a .
\]
（二维临界点处 \(J\) 是 \(3\times2\) 矩阵；把随参数变化的“质量方向”补成第三列后取 \(3\times3\) 行列式，等价于取横向 \(2\times2\) 雅可比加质量方向符号。）

- **三维 Weyl 点**：\(J\) 为 \(3\times3\)，定义
  \[
  \chi_\alpha=\operatorname{sign}\det J_\alpha,\qquad
  w_\alpha=\deg(\hat{\mathbf h}:S^2_{\mathbf k}\to S^2_{\mathbf h})\in\mathbb Z .
  \]
  在局部线性坐标中 \(\hat{\mathbf h}(\mathbf q)=J\mathbf q/|J\mathbf q|\)。若 \(J=O\in O(3)\cdot\operatorname{diag}(|J_1|,|J_2|,|J_3|)\)，在 \(S^2\) 上
  \[
  w_\alpha=\frac{1}{4\pi}\int_{S^2}\hat{\mathbf h}\cdot(\partial_\theta\hat{\mathbf h}\times\partial_\phi\hat{\mathbf h})\,d\theta d\phi
  =\operatorname{sign}\det J_\alpha=\chi_\alpha .
  \]
  这里用了 \(O\in SO(3)\) 不改变映射度、\(\operatorname{diag}\) 的绝对值可通过 \(S^2\) 的径向重参数化吸收；只有 \(\det O=\operatorname{sign}\det J\) 留下。因此 \(w_\alpha=\chi_\alpha\)。

- **三维 Weyl 手征性与螺旋度**：把线性化哈密顿量作幺正旋转使 \(J\) 对角，\(H\simeq v\,\chi_\alpha\,\mathbf q\cdot\boldsymbol\sigma\)（\(v>0\)）。正能带 \(E_+=v|\mathbf q|\) 上的螺旋度
  \[
  \hat h_{\rm hel}=\frac{\boldsymbol\sigma\cdot\mathbf q}{|\mathbf q|}
  \]
  满足 \(\hat h_{\rm hel}|\text{正能}\rangle=\chi_\alpha|\text{正能}\rangle\)；负能带为 \(-\chi_\alpha\)。所以在低能有效理论中，Weyl 点的 \(\chi_\alpha\) 就是正能粒子的螺旋度（手征性）；\(s=\pm1\) 的两类 Weyl 点互为镜像。

- **二维无质量/有质量 Dirac**：\(H_{\rm 2D}=v_1q_1\sigma_1+v_2q_2\sigma_2\) 时
  \[
  \epsilon_\pm=\pm\sqrt{v_1^2q_1^2+v_2^2q_2^2},
  \]
  导带底与价带顶在 \(\mathbf q=0\) 接触，色散线性。加质量 \(m\sigma_3\) 后
  \[
  \epsilon_\pm=\pm\sqrt{v_1^2q_1^2+v_2^2q_2^2+m^2},\qquad \Delta=2|m|.
  \]
  质量项的离散对称性：取 \(T=i\sigma_2 K\)（\(T^2=-1\)），有
  \[
  T\,H(\mathbf k;m)\,T^{-1}=-k_1\sigma_1-k_2\sigma_2-m\sigma_3=H(-\mathbf k;-m),
  \]
  故时间反演把 \(m\to-m\)。取反射 \(P_x:k_1\to-k_1\)，有
  \[
  H(-k_1,k_2;m)=\sigma_2 H(k_1,k_2;-m)\sigma_2,
  \]
  故反射同样把 \(m\to-m\)。因此单个二分量 Dirac 的质量项破坏时间反演与反射（空间反演/宇称），只保留 \(PT\)（两者同时作用）。这是 (D)；其标准物理名称“2+1 Dirac 质量破坏 P、T”是 **(R)**，上面两式是独立核对。

#### M1.2 Berry 联络、曲率与投影子

对秩 1 占据带 \(u(\mathbf k)\)，归一化 \(\langle u|u\rangle=1\)。在规范变换 \(u\to e^{i\lambda}u\) 下
\[
\mathcal A_j\to i\left[\langle u|+\left(-i\partial_j\lambda\right)\langle u|\right]\left[e^{i\lambda}(\partial_j u+i\partial_j\lambda\,u)\right]
=\mathcal A_j-\partial_j\lambda ,
\]
故 \(\mathcal F_{ij}=\partial_i\mathcal A_j-\partial_j\mathcal A_i\) 规范不变。

取局部角参数 \(\hat{\mathbf h}=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)\)。下能带本征态可取
\[
|u_-\rangle=\begin{pmatrix}-\sin\frac\theta2\\[2pt] e^{i\phi}\cos\frac\theta2\end{pmatrix},\qquad
|u_+\rangle=\begin{pmatrix}\cos\frac\theta2\\[2pt] e^{i\phi}\sin\frac\theta2\end{pmatrix}.
\]
直接算得
\[
\mathcal A_j^{(-)}=-\frac{1+\cos\theta}{2}\partial_j\phi,\qquad
\mathcal F_{xy}^{(-)}
=\frac12\sin\theta\left(\partial_x\theta\,\partial_y\phi-\partial_y\theta\,\partial_x\phi\right)
=\frac12\,\hat{\mathbf h}\cdot\left(\partial_x\hat{\mathbf h}\times\partial_y\hat{\mathbf h}\right).
\tag{M1.1}
\]
式 (M1.1) 用最简单的有质量 Dirac 锥核对符号（题目提示 H2）：\(h=(k_x,k_y,m)\) 时
\[
\mathcal F_{xy}^{(-)}=\frac{m}{2(k_x^2+k_y^2+m^2)^{3/2}},
\]
在 \(m>0\) 时为正。这一符号将决定后文 \(C=-1\)（u=+1）等所有符号；计算器 `proto_fhs.py` 的 FHS 结果与 (M1.1) 一致。

**投影子推广**：令
\[
P(\mathbf k)=\sum_{n=1}^{n_{\rm occ}}|u_n(\mathbf k)\rangle\langle u_n(\mathbf k)|,\qquad
P^2=P,\quad \operatorname{Tr}P=n_{\rm occ}.
\]
秩 1 时 \(P=|u\rangle\langle u|\)，可验证（在 \(\sigma_z\) 基局部展开到一阶）
\[
\mathcal F_{ij}=i\operatorname{Tr}\left(P[\partial_iP,\partial_jP]\right),\qquad
C=\frac1{2\pi}\int_{T^2}\operatorname{Tr}\mathcal F .
\tag{M1.2}
\]
多带时 \(\mathcal F_{ij}=\partial_i\mathcal A_j-\partial_j\mathcal A_i\) 是占据子丛上的 \(U(n_{\rm occ})\) 曲率，\(C=\frac1{2\pi}\int\operatorname{Tr}\mathcal F\) 仍规范不变。占据子丛是 \(N\) 维平凡丛的子丛，其结构群为 Grassmannian \(G(n_{\rm occ},N)=U(N)/(U(n_{\rm occ})\times U(N-n_{\rm occ}))\)；\(P\) 是该 Grassmannian 的映射，Berry 曲率是它拉回的规范曲率。

#### M1.3 Chern 数的整数性

**秩 1**：把 \(T^2\) 分成两个开集 \(U_N,U_S\)，各取非奇异归一化截面 \(u_N,u_S\)，交叠处 \(u_S=e^{i\chi}u_N\)。\(\mathcal F=d\mathcal A\)，Stokes 定理给出
\[
C=\frac1{2\pi}\int_{T^2}\mathcal F
=\frac1{2\pi}\oint_{\partial U_N}\mathcal A
=\frac1{2\pi}\oint(\mathcal A_N-\mathcal A_S)
=\frac1{2\pi}\oint d\chi\in\mathbb Z,
\]
因为 \(u_N,u_S\) 单值要求交叠上的相位差 \(\chi\) 绕闭路只能变 \(2\pi\) 的整数倍。“交叠相位单值”是标准拓扑事实 **(R)**，这里通过上面的显式规范变换和 Stokes 给出核对。

**多带**：对投影子 \(P\)，规范变换 \(P\to UPU^\dagger\) 下 (M1.2) 的迹不变；用 FHS 格点法或 \(P\) 的两开集分解同样得到整数。FHS 格点法（在参数环面 \((s,t)\in[0,1)^2\) 上）：
\[
U_\mu(i,j)=\frac{\langle u(i,j)|u(i+\hat\mu,j)\rangle}{|\langle u(i,j)|u(i+\hat\mu,j)\rangle|},\qquad
\theta_{ij}=\arg\!\left(U_s(i,j)U_t(i+1,j)U_s(i,j+1)^*U_t(i,j)^*\right),
\]
\[
C=-\frac1{2\pi}\sum_{ij}\theta_{ij}\in\mathbb Z .
\tag{M1.3}
\]
负号来自 \(U_\mu\simeq e^{-i\mathcal A_\mu\Delta}\)（因 \(\mathcal A=i\langle u|\partial u\rangle\)）。这是 (D)（FHS 是标准格点算法 **(R)**，其符号由 (M1.1) 的 Dirac 锥核对）。

#### M1.4 绕数 = 小二维球面 Berry 通量

在交叉点周围取小二维球面 \(\Sigma^2_{\mathbf k}\)。由 (M1.1)，下能带
\[
C_{\Sigma}
=\frac1{2\pi}\int_{\Sigma}\mathcal F
=\frac{1}{4\pi}\int_{\Sigma}\hat{\mathbf h}\cdot(\partial_\theta\hat{\mathbf h}\times\partial_\phi\hat{\mathbf h})\,d\theta d\phi
=\deg(\hat{\mathbf h})=w_\alpha=\chi_\alpha .
\tag{M1.4}
\]
这里用到了二维球面参数化的面积形式。注意：这里得到的是单个 Dirac 锥对下能带的“局部”贡献 \(\chi_\alpha\)（对完整封闭二维 BZ，单独一个锥的贡献可以是半整数；见 M6 的 Dirac 锥 \(C=\frac12\operatorname{sign}m\)）。对 (M1.4) 的独立核对：在 QWZ 模型的临界锥周围取小 \(S^2\) 做 FHS 数值积分，得到 \(\pm1\)，与 \(\chi_\alpha\) 一致（compute.py 的 `v1_qwz` 用临界点求和与 BZ FHS 两路核对）。

#### M1.5 \(C\) 等于 BZ 上的曲率积分；多带

\(C=\frac1{2\pi}\int_{T^2}\operatorname{Tr}\mathcal F\) 是定义；对秩 1 情形，把 (M1.1) 代入并用 \(\mathbf h\) 的映射度，得到
\[
C=\frac1{4\pi}\int_{T^2}\hat{\mathbf h}\cdot(\partial_x\hat{\mathbf h}\times\partial_y\hat{\mathbf h})\,dk_xdk_y
=\deg(\hat{\mathbf h}:T^2\to S^2)\in\mathbb Z .
\tag{M1.5}
\]
多带时把 \(\operatorname{Tr}\mathcal F\) 换成 \(\operatorname{Tr}\) 后同理。注意 (M1.5) 只在能隙处处打开时成立；若有临界点，需用小球的局部通量加上挖去小球后的光滑区域，边界项给出下文求和规则。

#### M1.6 Nielsen–Ninomiya 求和规则

**二带、三维**。设 \(\mathbf k\) 空间为 \(T^3\)，所有 Weyl 点 \(\mathbf k_\alpha\) 满足 \(\mathbf h=0\)，且每个点附近 \(J_\alpha\) 可逆。在 \(T^3\setminus\cup_\alpha B_\alpha\) 上 \(\hat{\mathbf h}\) 光滑，Berry 曲率 2-形式
\[
\mathcal F=\frac12\epsilon_{abc}\hat h_a\,\partial_i\hat h_b\,\partial_j\hat h_c\,dk_i\wedge dk_j
\]
满足 Bianchi 恒等式 \(d\mathcal F=0\)。对挖去小球的区域用 Stokes：
\[
0=\int_{T^3\setminus\cup B_\alpha}d\mathcal F
=\sum_\alpha\int_{\partial B_\alpha}\mathcal F .
\]
每个小球的边界积分由 (M1.4) 是 \(2\pi\chi_\alpha\)，故
\[
\boxed{\ \sum_{\alpha}\chi_\alpha=0\ }\qquad(\text{三维二带 NN 求和规则}).
\tag{M1.6}
\]
等价地，\(2\pi\sum_\alpha\chi_\alpha=\sum_\alpha\oint_{\partial B_\alpha}\mathcal F=0\)。

**微分形式版本**：在 \(T^3\) 上全局定义 \(\operatorname{Tr}\mathcal F\) 为闭 2-形式；\(\mathbf h=0\) 处是孤立奇点，其局域“磁荷”为 \(\oint\partial B_\alpha \operatorname{Tr}\mathcal F=2\pi w_\alpha\)。因为 \(T^3\) 无边界，磁荷总和必须为零。多带时把下能带换成占据投影子，\(\operatorname{Tr}\mathcal F\) 在简并点附近有局域陈数；对每对相邻能带（节点）定义 \(w_\alpha\)，求和仍为零。这是 (D)；标准命名“Nielsen–Ninomiya 定理”是 **(R)**，这里给出微分形式证明，并在 V3 数值核对 \(\sum\chi=0\)。

**二维（二带）**：若把参数调到临界，BZ 中可能有若干 \(\mathbf h=0\) 的 Dirac 锥。由 (M1.1) 和 (M1.4)，每个锥对局部曲率的贡献为 \(\chi_\alpha\)（以 \(2\pi\) 为单位）。若把“质量”\(m_\alpha\) 在临界两侧变号，Chern 数跃变为
\[
\Delta C=\sum_{\alpha}\chi_\alpha\,\operatorname{sign}(\text{质量斜率}) ,
\tag{M1.7}
\]
因为每个局域 Dirac 锥的下能带贡献从 \(-\frac12\chi_\alpha\) 变为 \(+\frac12\chi_\alpha\)（差 \(\chi_\alpha\)）。这与 QWZ 的临界点求和 (M1.10) 一致。多带时把 \(\chi_\alpha\) 换成简并点处的局域陈数/占据 Grassmannian 的映射度；二维 BZ 的 C 是这些局部贡献的总和（或跃变的总和），没有任何“必须为零”的约束（\(\dim T^2=2\) 时闭 2-形式可以有非零积分；只有三维 \(T^3\) 上闭 2-形式积分无边界约束）。

**与 1+1 反常的类比**：1+1 维手征费米子的规范反常为
\[
\partial_\mu j^\mu=\pm\frac1{2\pi}\epsilon^{\mu\nu}F_{\mu\nu}
\]
（标准结果 **(R)**，符号本文固定为右行模 \(+\)）。格点上的单分量手征费米子必然出现相反手征的 doubler（Nielsen–Ninomiya），使总手征性为零；三维 Weyl 点的 \(\sum\chi_\alpha=0\) 是同一“动量空间指标定理/无边界闭流形散度为零”的 3+1 维版本：每个 Weyl 点是一个 Berry 磁荷源/汇。反常流入：边界上有质量间隙的体态必在边界诱导出 1+1 手征模，对应本文 M2、M3 的 Fermi 弧和 anomaly inflow。

#### M1.7 带交叉对的产生/湮灭与高绕数分裂

**例 1（成对产生/湮灭）**：三维二带模型
\[
H(k_x,k_y,k_z)=k_x\sigma_1+k_y\sigma_2+(k_z^2-m^2)\sigma_3 .
\]
\(\mathbf h=(k_x,k_y,k_z^2-m^2)\)。解 \(\mathbf h=0\)：\(k_x=k_y=0,\ k_z=\pm m\)。雅可比
\[
J=\begin{pmatrix}1&0&0\\0&1&0\\0&0&2k_z\end{pmatrix},\qquad
\det J=2k_z ,
\]
故 \(\chi(+\!m)=+1,\ \chi(-\!m)=-1\)，总和 \(0\)。当 \(m\to0\) 时两点在 \(k_z=0\) 合并、能隙打开后消失：这是一对相反手征 Weyl 点的产生/湮灭，\(\sum\chi=0\) 始终成立。更一般地把 \(m^2\to m^2-\mu^2\) 即调参数使两者靠近再消失。这是 (D)，\(\chi=+1,-1\) 由 \(\det J\) 直接得出。

**例 2（高绕数分裂）**：连续模型
\[
H=\big(\operatorname{Re}(k_x+ik_y)^n\big)\sigma_1+\big(\operatorname{Im}(k_x+ik_y)^n\big)\sigma_2+k_z\sigma_3,\qquad n\ge1 .
\]
在原点附近，\(h_z=k_z\)，\((h_x,h_y)\) 绕原点 \(n\) 次；对绕原点的小球面做映射度，得单个高阶点 \(w=n\)（\(n>1\) 时不是线性 Weyl 点，雅可比退化）。加入一般扰动（例如 \(k_x\sigma_1-k_y\sigma_2+\lambda k_z\sigma_3\) 或格点型式），这个 \(n\) 阶点分裂成若干个最小绕数 \(\pm1\) 的点，它们的总手征性等于原来的 \(n\)（或保持总映射度）；每次分裂前后 \(\sum\chi\) 守恒。特别地，若 \(n\) 个 \(\chi=+1\) 的线性点从同一个高阶点分出，则总 \(\sum\chi=n\)；为了在封闭三维 BZ 中满足 (M1.6)，还必须同时存在总 \(\chi=-n\) 的另一组点。这是 (D)；显式线性化计算给出分裂前后局部映射度相等。

**例 3（二维 QWZ，题目 V1）**：
\[
H_{\rm QWZ}=\sin k_x\sigma_1+\sin k_y\sigma_2+(u+\cos k_x+\cos k_y)\sigma_3 .
\]
\(\mathbf h=0\) 要求 \(\sin k_x=\sin k_y=0\)，即 \(k_x,k_y\in\{0,\pi\}\)，且
\[
u=-\cos k_x-\cos k_y .
\]
故临界值
\[
u=-2:\ (k_x,k_y)=(0,0);\qquad
u=0:\ (0,\pi),(\pi,0);\qquad
u=2:\ (\pi,\pi).
\]
每个临界点处，关于 \((k_x,k_y)\) 的横向雅可比为
\[
\frac{\partial(h_x,h_y)}{\partial(k_x,k_y)}
=\begin{pmatrix}\cos k_x&0\\0&\cos k_y\end{pmatrix},\qquad
\chi=\operatorname{sign}(\cos k_x\cos k_y),
\]
因此
\[
\begin{array}{c|c|c}
u_c&(k_x,k_y)&\chi\\\hline
-2&(0,0)&+1\\
0&(0,\pi)&-1\\
0&(\pi,0)&-1\\
2&(\pi,\pi)&+1
\end{array}
\]
质量 \(m=u-u_c\)（\(h_z\simeq u-u_c\)）。每个锥对下能带的贡献为 \(\frac12\chi\,\operatorname{sign}(u-u_c)\)，所以
\[
C(u)=\frac12\sum_{\alpha}\chi_\alpha\,\operatorname{sign}(u-u_{c,\alpha}).
\]
代入数值：
\[
C(-1)=\frac12\big[1+1+1-1\big]=1,\qquad
C(+1)=\frac12\big[1-1-1-1\big]=-1.
\]
临界跃变：跨过 \(u=-2\) 跃变 \(+1\)，跨过 \(u=0\) 跃变 \(-2\)，跨过 \(u=2\) 跃变 \(+1\)；从 \(u<-2\) 的 \(C=0\) 出发，得到
\[
C(u)=\begin{cases}
0,&u<-2,\\
+1,&-2<u<0,\\
-1,&0<u<2,\\
0,&u>2.
\end{cases}
\tag{M1.8}
\]
这就是 QWZ 的相图：\(u=\pm2,\ 0\) 是能隙闭合的拓扑相变点；\(-2<u<0\) 为 \(C=+1\) 的 Chern 绝缘体，\(0<u<2\) 为 \(C=-1\)，两侧 \(u<-2,u>2\) 为平凡相。V1 的 \(u=-1,+1\) 正好落在两个非平凡相中。计算器数值 FHS 给出 \(C(-1)=+1,C(+1)=-1\)，与 (M1.8) 一致（SC1）。

### (c) 中间结果

- 二能带：\(\epsilon_\pm=h_0\pm|\mathbf h|\)；交叉点 \(\mathbf h=0\)。
- 下能带 Berry 曲率：\(\mathcal F_{xy}^{(-)}=\frac12\hat{\mathbf h}\cdot(\partial_x\hat{\mathbf h}\times\partial_y\hat{\mathbf h})\)；投影子式 (M1.2)。
- \(w_\alpha=\chi_\alpha=\operatorname{sign}\det J_\alpha\)；小 \(S^2\) 通量 \(=\chi_\alpha\)。
- 三维 NN：\(\sum_\alpha\chi_\alpha=0\)；二维临界点跃变 \(\Delta C=\sum\chi_\alpha\operatorname{sign}(\text{质量斜率})\)。
- QWZ 临界值与手征性表；\(C(-1)=1,\ C(+1)=-1\)。

### (d) 独立验证

1. **符号核对（H2）**：显式本征态算出 (M1.1)；对 \(m>0\) 的 Dirac 锥 \(\mathcal F_{xy}>0\)。同一符号在 QWZ 的 \(u=+1\) 给出 \(C=-1\)，在 FHS 数值中复现，说明联络符号与 \(2\pi\) 归一化一致。
2. **QWZ 两路 Chern 数（SC1）**：BZ 上 FHS（`v1_qwz`，N=60）给出 \(C(-1)=+1,C(+1)=-1\)；临界 Dirac 锥求和给出同一整数。上能带 FHS 给出 \(-C\)，满足占据+空带总 Chern 类为零。
3. **临界点/跃变自洽**：每个临界点都满足 \(\mathbf h=0\)；跃变 \(\Delta C=+1,-2,+1\) 从 \(0\) 累计到 \(0\)，且在 \(u=-1,+1\) 给出上面的 \(C\)。
4. **三维 NN 数值核对**：V3 的四个 Weyl 点手征性 \(+1,-1,+1,-1\)，总和 \(0\)（SC2）；每个点的 \(\chi\) 由 det \(J\) 与 direct Berry 通量两路计算。
5. **投影子恒等式**：用局部自旋坐标展开 \(P=|u_-\rangle\langle u_-|\) 到一阶，验证 \(i\operatorname{Tr}(P[\partial_xP,\partial_yP])\) 等于 (M1.1)；秩 1 情形两路一致。
6. **二维 NN 例子**：例 1 的 \(\chi(\pm m)=\pm1\) 总和 \(0\)；例 2 的映射度 \(n\) 在分裂前后守恒；例 3 与数值一致。

---

## 3. M2｜Weyl 半金属、Fermi 弧与边界

### (a) 出发点

1. **模型输入**：三维 Weyl 有效哈密顿量 \(H=\chi(k_x\sigma_1+k_y\sigma_2+k_z\sigma_3)\)（\(\chi=\pm1\) 为手征性；为简单先取 \(\chi=+1\)）。晶格 V3 是它的具体实现。
2. **半空间边界**：区域 \(x^1\ge0\)，边界 \(x^1=0\)；沿边界平移不变，故 \(k_\parallel=(k_y,k_z)\) 守恒，法向 \(k_x\to-i\partial_{x^1}\)。
3. **厄米性与边界条件**：第一类 Dirac 算符 \(-i\sigma_1\partial_1\) 在带边界半直线上只有在边界流为零时才是自伴的。这是 (D)；一般的自伴扩张理论是标准事实 **(R)**，下面直接分部积分核对。
4. **标准结果 (R)**：Weyl 半金属的表面 Fermi 弧、体边对应、反常流入；3D TI 的 \(Z_2\) 表面态。下面分别用显式边界模、辅助 2D QH 系统核对。

### (b) 计算

#### M2.1 边界条件与旋转不变性的障碍

写
\[
H=-i\sigma_1\partial_1+k_2\sigma_2+k_3\sigma_3 .
\]
对任意两个自伴定义域中的旋量，分部积分给出
\[
\langle\psi|H\phi\rangle-\langle H\psi|\phi\rangle
= i\int d^2x\,\left.\psi^\dagger\sigma_1\phi\right|_{x^1=0}
-\;(\text{无限远项}).
\]
半空间要求无限远衰减，故自伴条件为边界法向流
\[
j^1=\psi^\dagger\sigma_1\psi|_{x^1=0}=0 .
\]
在 \(\sigma_1\) 本征基 \(\sigma_1=\operatorname{diag}(1,-1)\) 中写 \(\psi=(u_+,u_-)^T\)，则
\[
|u_+|^2-|u_-|^2=0\quad\Longrightarrow\quad u_+=e^{i\alpha}u_- ,\qquad \alpha\in[0,2\pi).
\tag{M2.1}
\]
这是一族 \(U(1)\) 边界条件。

绕法向 \(x^1\) 的旋转由 \(U(\theta)=e^{-i\theta\sigma_1/2}\) 生成，故
\[
u_+\to e^{-i\theta/2}u_+,\qquad u_-\to e^{+i\theta/2}u_-,
\qquad \frac{u_+}{u_-}\to e^{-i\theta}\frac{u_+}{u_-}.
\]
若要求边界条件在旋转下不变，(M2.1) 的比值 \(e^{i\alpha}\) 必须对所有 \(\theta\) 不变，即 \(e^{-i\theta}=1\)；连续旋转要求 \(\theta\) 任意，离散旋转（比如 \(C_n\)，\(\theta=2\pi/n\)）也只在小情形可能满足。对单个二分量 Weyl 费米子，旋量是半整数角动量表示，边界条件 (M2.1) 必须挑一个复相位 \(e^{i\alpha}\)，它在旋转下转动，因此**不存在旋转不变的边界条件**。这与“单个 Weyl 点的总角动量半整数、无法用保持连续旋转对称的边界质量配对”一致。这是 (D)；标准物理表述“单个 Weyl 费米子不能有旋转不变边界”是 **(R)**，这里用 (M2.1) 和旋转算符显式核对。

#### M2.2 边缘局域态、色散与局域条件

令 \(k_\parallel=(k_2,k_3)\)，\(k=\sqrt{k_2^2+k_3^2}\)，写 \(k_2=k\cos\theta,\ k_3=k\sin\theta\)。对能量 \(E\) 的局域态取 \(\psi(x^1)=e^{\lambda x^1}\phi\)，\(\operatorname{Re}\lambda<0\)。由
\[
-i\sigma_1\partial_1\psi=(E-k_2\sigma_2-k_3\sigma_3)\psi
\]
乘 \(i\sigma_1\)：
\[
\partial_1\psi=\big(A+iE\sigma_1\big)\psi,\qquad
A=k_2\sigma_3-k_3\sigma_2 .
\]
注意 \(\{A,\sigma_1\}=0\)，故
\[
(A+iE\sigma_1)^2=A^2-E^2=(k^2-E^2)\mathbf 1,
\]
本征值 \(\pm\sqrt{k^2-E^2}\)。取衰减支
\[
\lambda=-\kappa,\qquad \kappa=\sqrt{k^2-E^2}>0 .
\]
因此局域条件为
\[
E^2<k^2 .
\tag{M2.2}
\]
当 \(E=0\) 时 \(\kappa=k>0\)；解 \(A\phi=-k\phi\)，在 \(\sigma_1\) 基中分量比
\[
\frac{u_-}{u_+}=i\cot\frac\theta2 .
\tag{M2.3}
\]
边界条件 (M2.1) 给出
\[
i\cot\frac\theta2=e^{-i\alpha}.
\tag{M2.4}
\]
对给定 \(\alpha\)，此式并不对任意方向 \(\theta\) 成立；它只给出特定方向上的零能态（一条从 Weyl 投影出发的射线；若存在另一个相反手征的 Weyl 投影，两条射线可接成一条 Fermi 弧）。例如 \(\alpha=\pi/2\)（\(e^{-i\alpha}=-i\)）时，要求 \(\cot(\theta/2)=-1\)，即 \(\theta=3\pi/2\)；\(\alpha=-\pi/2\) 时 \(\theta=\pi/2\)。在更一般的边界条件（有效边界相位可依赖 \(k_\parallel\)）下，零能条件 \(E_{\rm edge}(k_\parallel)=0\) 描出一条从投影出发的曲线。

对 \(E\ne0\)，由 (M2.2) 知：当 \(k\to0\)（趋近 Weyl 投影）时 \(\kappa\to\sqrt{E^2}=|E|\)，如果 \(E\ne0\) 则仍局域；但零能边缘态在 \(k\to0\) 时 \(\kappa=k\to0\)，波函数 \(e^{-kx^1}\) 扩展到整个半空间，不再局域。因此 **Fermi 弧的端点只能是体态 Weyl 点的投影**：在端点处边缘态与体态连续谱合并，局域长度发散。

**显式可解的两节点例子**（同时说明色散与 Fermi 弧）：
\[
H=-i\sigma_1\partial_1+k_2\sigma_2+(k_3^2-b^2)\sigma_3,\qquad b>0.
\]
体态 Weyl 点在 \(k_1=k_2=0,k_3=\pm b\)；\(\chi=\operatorname{sign}(2k_3)=\pm1\)。令 \(m(k_3)=k_3^2-b^2\)。在 \(k_2=0\) 时零能方程
\[
(-i\sigma_1\partial_1+m\sigma_3)\psi=0
\]
的解为 \(\psi\propto e^{-\int m(x')dx'}\phi\)，其中 \(\phi\) 是 \(\sigma_2\) 本征态。为在 \(x^1\to\pm\infty\) 都衰减，需要 \(\sigma_2=-1\) 且 \(m(k_3)<0\)，即
\[
|k_3|<b .
\]
此时加回 \(k_2\sigma_2\) 得
\[
E_{\rm edge}(k_2,k_3)=k_2\,\langle\sigma_2\rangle=-k_2,\qquad |k_3|<b,
\tag{M2.5}
\]
局域长度 \(\ell=1/|m(k_3)|\)，在 \(|k_3|\to b\) 时发散。零能条件 \(E_{\rm edge}=0\) 给出
\[
k_2=0,\qquad |k_3|<b,
\]
这正是连接两个 Weyl 投影 \((0,b)\) 与 \((0,-b)\) 的 Fermi 弧。色散在垂直于弧的 \(k_2\) 方向线性，且手征（这里 \(dE/dk_2=-1\)）。这是 (D)；在 \(b\to0\) 两节点合并，弧消失，与 M1 的成对湮灭一致。

#### M2.3 投影、连接规则与 Nielsen–Ninomiya

把三维 Weyl 点投影到边界 BZ：\((k_y,k_z)\) 保持不变，丢掉 \(k_x\)。记所有投影点为 \(\bar{\mathbf k}_\alpha\)，手征性仍为 \(\chi_\alpha\)。

由 M1.6，三维 BZ 中 \(\sum_\alpha\chi_\alpha=0\)。考虑一个以 \(U'\) 为边界的边界 BZ 小圆环，\(U'\) 不经过任何投影点。设 \(N(U')=\sum_{\bar{\mathbf k}_\alpha\in U'}\chi_\alpha\)（若投影重合则计重数和）。则：
- 若 \(N(U')\ne0\)，由下一节的辅助 QH 论证，\(U\times U'\) 的 Berry 通量 \(k^*=N(U')\ne0\)，边界在 \(U'\) 上必须有零能边缘态穿过（Fermi 弧与 \(U'\) 相交）。
- 取包住全部投影点的大圆环，\(N=\sum_\alpha\chi_\alpha=0\)，故不可能只有一个净手征端点；正负手征的投影必须成对，由 Fermi 弧连接（或成对地连到无穷远/重合投影）。
- 若两个相反手征的 Weyl 点投影重合，\(k^*=0\)，它们对边界的作用可以互相抵消：边界在投影附近可以打开能隙（例如成对形成二维 Dirac 费米子再给质量），也可以保留无能隙 Dirac 锥（取决于边界条件/对称性）。因此“投影重合”本身不保护无能隙边界态；需要额外机制（如手征性不能配对、对称性强制）才保证 Dirac 锥。
- 若离散对称性（例如镜像 \(k_z\to-k_z\)）或转轴把多个 Weyl 点强制到同一 \(k_\parallel\) 投影，则它们的总手征性可能为零，从而边界可以 gapped；若总手征性不为零，则仍受保护。拓扑只固定投影点的净手征性，不固定具体 Fermi 弧如何配对。

#### M2.4 辅助二维量子霍尔系统与 \(k^*\)

定义（题目约定）：\(U\) 是固定 \(k_\parallel\) 时遍历整个 \(k_x\in[-\pi,\pi)\) 的圆；\(U'\) 是边界 BZ \((k_y,k_z)\) 中不经过任何投影点的闭曲线。在二维环面 \(U\times U'\) 上定义
\[
k^*=\int_{U\times U'}\frac{\operatorname{Tr}\mathcal F}{2\pi}\in\mathbb Z .
\tag{M2.6}
\]
这是把 \(U\times U'\) 当作一个辅助二维 BZ 时，最低占据线丛的 Chern 数（标准二维 QH 系统）。用 Stokes 定理：\(U\times U'\) 是一个实心环面 \(U\times D^2\)（\(D^2\) 以 \(U'\) 为边界）的边界。实心环面包含的奇点正是投影落在 \(U'\) 内部的 Weyl 点；在非奇点处 \(d\operatorname{Tr}\mathcal F=0\)，故
\[
\boxed{\ k^*=\sum_{\mathbf k_\alpha\in U\times U'}\chi_\alpha\ }
\tag{M2.7}
\]
（若 \(U'\) 取逆时针/顺时针方向，整体符号翻转；题面用“只包围一个 \(\chi=+1\) 的 Weyl 点时 \(k^*=+1\)”固定取向。本文在计算器中取 \(U'\) 在 \((k_y,k_z)\) 中顺时针、\(U\) 沿 \(k_x\) 增大的参数化，正是这一取向。）

**为什么强制 Fermi 弧与 \(U'\) 相交**：固定 \(k_\parallel\) 时，半空间 Hamiltonian 在 \(x^1\) 方向是 1D；它的边缘本征值 \(E_n(k_\parallel)\) 随 \(k_\parallel\) 沿 \(U'\) 变化。辅助二维 QH 系统 (M2.7) 的 Chern 数 \(k^*\) 是其 Hall 电导（以 \(e^2/h\) 为单位）。由 Laughlin 电荷泵/Thouless 泵：当参数 \(k_\parallel\) 沿 \(U'\) 绝热绕一圈时，二维系统（以 \(k_x\) 为动量、以 \(k_\parallel\) 沿 \(U'\) 为第二个参数）泵出 \(k^*\) 个单位电荷；在 1D 边缘谱上，这表现为 \(k^*\) 个边缘态净穿过 \(E=0\)。因此若 \(k^*\ne0\)，至少存在一个 \(k_\parallel\in U'\) 使 \(E_n(k_\parallel)=0\)，即 Fermi 弧与 \(U'\) 相交。对单个投影附近的小圆环，\(k^*=\chi_\alpha=\pm1\)，故从该投影必有 Fermi 弧伸出并穿过小圆环；弧的另一端必须落在相反手征的投影上（或由另一个 \(+1\) 端点反向连接），以使包住所有投影的大圆环 \(k^*=0\)。这是 (D)；辅助 QH 的体边对应/Laughlin 泵是标准结果 **(R)**，这里由二维 Chern 数直接核对。

**取向讨论**：若把 \(U'\) 反向，\(k^*\to-k^*\)；若把 \(U\) 反向（参数化 \(k_x\) 反向），\(k^*\to-k^*\)。题面用正手征 Weyl 贡献 \(+1\) 钉死取向。换一个 Weyl 点手征性定义（\(\chi=\operatorname{sign}\det J\) 或加整体负号）也会整体翻符号；本文所有 \(\chi\) 和 \(k^*\) 使用同一约定，故 \(\sum_\alpha\chi_\alpha=0\) 和 \(k^*=\sum\chi\) 自洽。

#### M2.5 3+1 维 Dirac 费米子与三维拓扑绝缘体（对比）

- **3+1 Dirac**：一个四分量 Dirac 费米子可写成两个相反手征的二分量 Weyl 费米子 \(\psi=(\psi_+,\psi_-)\) 的组合；在给定自旋/角动量表示下，可以构造保持旋转对称的边界条件（例如让 \(\psi_+\) 与 \(\psi_-\) 在边界上以旋转协变的方式配对）。单个二分量 Weyl 的半整数角动量障碍不再单独存在，因为总角动量/手征性为零。这是 (D)（由四分量旋量表示和边界流条件直接检查）；标准事实“Dirac 费米子允许旋转不变边界条件”是 **(R)**。
- **\(T\) 不变理论中的边界无质量 Dirac 模**：二维表面 Dirac 哈密顿量 \(H=k_x\sigma_x+k_y\sigma_y\)。时间反演 \(T=i\sigma_y K\) 使 \(T H(\mathbf k)T^{-1}=H(-\mathbf k)\)。表面质量项 \(m\sigma_z\) 在 \(T\) 下变号（见 M1.1），故单个 \(T\) 不变的边界无质量 Dirac 模不能获得 \(T\) 不变的质量；但两个 Dirac 模可以通过 \(T\) 不变的配对质量一起打开能隙。因此边界无质量 Dirac 模的数目只有**奇偶性**稳定（\(Z_2\)）：奇数个无能隙模的相不能连续连接到偶数个（平凡）的相。这是 (D)；Kane–Mele 的 \(Z_2\) 分类是标准结果 **(R)**，上述单模/双模质量检查是独立核对。
- **与三维 TI 的关系**：三维强拓扑绝缘体在 \(T\) 不变、有能隙的体态下，边界必有奇数个无质量 Dirac 锥（强 TI 的 \(Z_2=1\)）；普通绝缘体边界可以有偶数个（包括 0 个）并能全部配对成质量。Weyl 半金属的边界 Fermi 弧则不以 \(T\) 为必要条件；有 \(T\) 时 Weyl 点成对出现（\(\chi\) 相反），表面可以有连接它们的 Fermi 弧。

### (c) 中间结果

- 自伴边界条件：\(u_+=e^{i\alpha}u_-\)；旋转下比值转 \(e^{-i\theta}\)，单个 Weyl 不存在旋转不变边界条件。
- 边缘局域条件 \(E^2<k^2\)，衰减率 \(\kappa=\sqrt{k^2-E^2}\)；零能条件由 (M2.4) 给出，端点 \(k\to0\) 处 \(\kappa\to0\) 与体态连续。
- 两节点模型：\(E_{\rm edge}=-k_2,\ |k_3|<b\)；Fermi 弧为 \(k_2=0,|k_3|<b\)。
- 辅助 QH：\(k^*=\sum_{\mathbf k_\alpha\in U'}\chi_\alpha\)；取向使单个 \(\chi=+1\) 给 \(k^*=+1\)。
- 三维 Dirac：允许旋转不变边界条件；\(T\) 不变时边界 Dirac 模数的奇偶稳定，区分强 TI 与平凡相。

### (d) 独立验证

1. **边界流/自伴性**：直接分部积分得 (M2.1)，并检查 \(u_+=e^{i\alpha}u_-\) 下 \(j^1=0\) 对任意 \(u_-\) 成立；旋转算符作用显式计算比值变换，确认无旋转不变解。
2. **显式边缘模**：两节点模型直接求解零模，验证衰减条件 \(|k_3|<b\)、色散 \(E=-k_2\)、端点在投影 \(k_3=\pm b\)；与 (M2.2) 的局域条件一致。
3. **V3 数值核对（SC2）**：四个 Weyl 点 \(\chi\) 和 \(0\)；L1–L5 的 \(k^*\) 用“环内手征性和”与“\(U\times U'\) 上 direct FHS 数值积分”两路得到同一组 \((1,-1,1,-1,0)\)。若把 \(U'\) 反向，直接积分给 \((-1,1,-1,1,0)\)，与取向约定一致。
4. **Fermi 弧端点检查**：所有 \(k^*\ne0\) 的投影（L1–L4）都是受保护端点；L5 包住两个相反手征点（\(k^*=0\)）不强制相交；正负端点可配成 (L1,L2)/(L3,L4) 或 (L1,L4)/(L3,L2) 等不同配对，拓扑只固定端点电荷不固定具体配对。
5. **3+1 Dirac/\(T\) 不变检查**：单模质量 \(m\sigma_z\) 在 \(T\) 下变号，双模可写 \(T\) 不变配对质量；奇偶性判据与标准 \(Z_2\) 一致。

---

## 4. M3｜Chern–Simons、大规范变换与 Hall 量子化

### (a) 出发点

1. **输入**：\(\mathrm{CS}(A)=\frac1{4\pi}\int d^3x\,\epsilon^{ijk}A_i\partial_jA_k\)，\(\epsilon^{012}=+1\)；\(A_i\to A_i+\partial_i\lambda\)；\(\lambda\) 可以不是单值函数，只要求 \(e^{i\lambda}\) 单值（电荷量子化）。磁通量子 \(2\pi\)。
2. **标准结果 (R)**：紧致 U(1) 规范理论的 Dirac 单极通量量子化 \(\int_{M_2}F/(2\pi)\in\mathbb Z\)；大规范变换对有效作用量的量子化约束；环面 CS 正则量子化与 Wilson 环代数；1+1 手征反常/anomaly inflow。下面在每一处用具体作用量/场强计算核对。
3. **电流定义**：\(J_i=-\delta I/\delta A_i\)（空间电流；电荷密度在 FQH 中按题面 O5(i) 用 \(J_0=\delta I/\delta A_0\)）。

### (b) 计算

#### M3.1 小规范变换下的变分与全导数

对 \(I=\nu\,\mathrm{CS}(A)\)，变分：
\[
\delta I=\frac{\nu}{4\pi}\int\epsilon^{ijk}\left[\delta A_i\partial_jA_k+A_i\partial_j\delta A_k\right]
\]
对第二项分部积分并整理，得到
\[
\frac{\delta\,\mathrm{CS}}{\delta A_l}=\frac1{4\pi}\epsilon^{lij}F_{ij},
\qquad
\delta\,\mathrm{CS}=\frac{\nu}{4\pi}\int\epsilon^{lij}F_{ij}\,\partial_l\lambda .
\tag{M3.1}
\]
在闭流形上，由 Bianchi 恒等式 \(\partial_l(\epsilon^{lij}F_{ij})=0\)（或直接分部积分），这是全导数，\(\delta\,\mathrm{CS}=0\)。在有边界 \(M\) 上分部积分：
\[
\delta I=\frac{\nu}{4\pi}\int_{\partial M}\lambda\,\epsilon^{lij}n_lF_{ij}\,d^2x
\qquad(\text{体内项为零}).
\tag{M3.2}
\]
这是 anomaly inflow 的边界项。

#### M3.2 \(S^2\times S^1\) 上的 CS、holonomy 与大规范变换

在空间 \(S^2\) 上放一单位磁通：
\[
\int_{S^2}F=2\pi,\qquad \int_{S^2}\frac{F}{2\pi}=1,
\]
时间 \(S^1\) 周长为 \(\beta\)，取常数
\[
A_0=\frac{\theta}{\beta},\qquad \oint_{S^1}A_0dx^0=\theta,\qquad e^{i\theta}\ \text{是 holonomy}.
\]
\(A_0\) 与空间坐标无关时，展开
\[
\epsilon^{ijk}A_i\partial_jA_k\supset A_0F_{12}
\]
（其余项为全导数；在闭流形上积分为零）。于是
\[
\mathrm{CS}(A)=\frac1{4\pi}\int_0^\beta dx^0\int_{S^2}d^2x\,A_0F_{12}
=\frac1{4\pi}\,\theta\cdot 2\pi=\frac{\theta}{2}.
\tag{M3.3}
\]
若取有效作用量 \(I=\nu\,\mathrm{CS}(A)\)，则 \(I=\nu\theta/2\)。

**大规范变换**：取
\[
\lambda(x^0)=\frac{2\pi n}{\beta}x^0,\qquad n\in\mathbb Z,
\]
则 \(e^{i\lambda}\) 单值，但
\[
A_0\to A_0+\partial_0\lambda,\qquad
\theta\to\theta+2\pi n .
\tag{M3.4}
\]
所以 holonomy 只在 \(\theta\bmod2\pi\) 有意义。由 (M3.3)，
\[
I\to I+\nu\pi n .
\]
路径积分权重 \(e^{iI}\) 在 \(n\) 下不变要求 \(\nu\pi n\in2\pi\mathbb Z\)，即纯玻色 U(1) CS 要求 \(\nu\in2\mathbb Z\)。**但**本题的电子系统是自旋理论：费米子路径积分/自旋结构（等价地，一个半 level 的引力/eta 不变量项）会在奇 level 时提供额外的 \(-1\) 相位，因此凝聚态中的 Hall 系数/CS 系数可以是任意整数
\[
\boxed{\ \nu=k\in\mathbb Z\ } .
\tag{M3.5}
\]
这与题面“整数 level \(k\)”一致，也与 V1 的 \(C=\pm1\) 一致。本文明确记录这一自旋结构细节（见 SC6 与最后自评）：若只看纯玻色 CS 的 \(S^2\times S^1\) 路径积分，允许值先显示为偶数；奇整数 level 需要费米子自旋结构/半 level 补偿，这是标准结果 **(R)**。V1/V2 的 Band Chern 数都是整数，独立核对了 (M3.5) 的物理取值。

#### M3.3 Hall 电流与 Hall 系数

由 (M3.1)，空间分量 \(l=1\)：
\[
J_1=-\frac{\delta I}{\delta A_1}
=-\frac{\nu}{4\pi}\epsilon^{1ij}F_{ij}
=\frac{\nu}{2\pi}F_{02}.
\]
这里用了 \(\epsilon^{1ij}F_{ij}=\epsilon^{102}F_{02}+\epsilon^{120}F_{20}=-2F_{02}\)。类似地
\[
J_2=-\frac{\nu}{4\pi}\epsilon^{2ij}F_{ij}
=-\frac{\nu}{2\pi}F_{01}.
\]
以 \(F_{0i}\) 表示电场（在 \(A_0\) 约定下），得到 Hall 响应
\[
J_1=\frac{\nu}{2\pi}F_{02},\qquad J_2=-\frac{\nu}{2\pi}F_{01},
\qquad
\sigma_{xy}=\frac{\nu}{2\pi}.
\]
在 \(\hbar=1\) 且 \(e\) 已吸收进 \(A\) 的约定下，\(h=2\pi\)，\(e^2/h=1/(2\pi)\)，故以 \(e^2/h\) 为单位的 Hall 系数正是 \(\nu\)：
\[
\boxed{\ \sigma_{xy}/(e^2/h)=\nu=k\ } .
\tag{M3.6}
\]
符号核对：对 \(I=k\,\mathrm{CS}(A)\)，若 \(F_{02}>0\)，则 \(J_1>0\)。这与 M1 中 \(C\) 和 M6 中 Dirac 锥 \(C=\frac12\operatorname{sign}m\) 的符号一致（V1 的 \(u=-1\) 给 \(C=+1\)，即 \(\nu=+1\)）。这是 (D)。

#### M3.4 分数量子霍尔模型：局部积分掉 \(a\)

模型输入：
\[
I=\frac1{2\pi}\int\epsilon^{ijk}A_i\partial_ja_k-\frac r{4\pi}\int\epsilon^{ijk}a_i\partial_ja_k .
\tag{M3.7}
\]
先对 \(a\) 取经典变分。与 (M3.1) 同样计算：
\[
\frac{\delta I}{\delta a_l}
=\frac1{4\pi}\epsilon^{lij}F_{ij}-\frac r{4\pi}\epsilon^{lij}f_{ij},
\]
故运动方程
\[
\boxed{\ F_{ij}=r\,f_{ij}\ }\qquad(\text{即 } f_{ij}=\frac1rF_{ij}).
\tag{M3.8}
\]
在局部坐标中可解出
\[
a_i=\frac1rA_i+\partial_i\chi ,
\]
代入 (M3.7)：
\[
I_{\rm eff}^{\rm local}
=\frac1{2\pi}\cdot\frac1r\int\epsilon A\partial A
-\frac r{4\pi}\cdot\frac1{r^2}\int\epsilon A\partial A
=\frac1{4\pi r}\int\epsilon A\partial A
=\frac1r\,\mathrm{CS}(A).
\]
因此局部有效 CS 系数
\[
\boxed{\ \nu_{\rm eff}=\frac1r\ } .
\tag{M3.9}
\]
同时由 \(J_0=\delta I/\delta A_0\)：对 (M3.7) 第一项变分得
\[
J_0=\frac1{2\pi}f_{12}=\frac1{2\pi r}F_{12},
\tag{M3.10}
\]
故 Hall 系数仍为 \(1/r\)。这说明即使不全局积分掉 \(a\)，局部 Hall 电流/Hall 电导也正确，因为它只用到运动方程 (M3.8) 的局部形式。

**为什么全局上不能直接积分掉 \(a\)**：\(a\) 是紧致 U(1) 规范场，磁通必须量子化：
\[
\oint f=\int f_{12}\,d^2x\in2\pi\mathbb Z .
\]
若全局写 \(a=A/r\)，则
\[
\oint f=\frac1r\oint F=\frac{2\pi n}{r},
\]
除非 \(n\) 是 \(r\) 的倍数，否则不是 \(2\pi\) 的整数倍，违反 \(a\) 的紧致性/大规范变换单值性。因此 \(a=A/r\) 不能在闭流形上全局拼接；必须保留 \(a\) 的拓扑扇区（\(a\)-Wilson 环、环面 \(r\) 重简并、分数电荷准粒子都生活在这个扇区里）。这就是题面所说的“全局漏洞”：它不是局部方程的漏洞，而是 \(a\) 的紧致量子化与 \(A\) 的磁通只能取 \(2\pi\) 整数倍不能同时被 \(a=A/r\) 满足。这是 (D)；紧致规范场磁通量子化是输入/标准 **(R)**，上面给出了直接的周期/大规范核对。

#### M3.5 反常流入、边缘模与 charge pump

由 (M3.2)，在区域边界上
\[
\delta I_{\rm bulk}
=\frac{k}{4\pi}\int_{\partial M}\lambda\,\epsilon^{lij}n_lF_{ij}\,d^2x .
\tag{M3.11}
\]
对边界为 \(x^1=0\) 的区域 \(x^1<0\)，取外法向 \(n_1=+1\)，则
\[
\epsilon^{1ij}F_{ij}=\epsilon^{102}F_{02}+\epsilon^{120}F_{20}=-2F_{02},
\]
故
\[
\delta I_{\rm bulk}^{L}
=-\frac{k}{2\pi}\int_{\partial M}\lambda\,F_{02}\,dx^0dx^2 .
\tag{M3.12}
\]
（若区域在 \(x^1>0\)，外法向 \(n_1=-1\)，符号相反。）

边界上 \(x^1=0\) 的 1+1 维理论是沿 \(x^2\) 的无能隙手征模。一个右行（\(d\epsilon/dk_2>0\)）单位电荷手征模的规范反常为标准结果 **(R)**：
\[
\delta\Gamma_{\rm R}=-\frac1{2\pi}\int\lambda F_{02}\,d^2x
\qquad(\text{按本文反常符号约定}),\qquad
\delta\Gamma_{\rm L}=+\frac1{2\pi}\int\lambda F_{02}\,d^2x .
\]
要抵消 (M3.12)，若区域 \(x^1<0\) 的系数为 \(k\)，需要
\[
n_+-n_-=-k
\tag{M3.13}
\]
（这里 \(n_+\) 是右行模数、\(n_-\) 是左行模数；若边界取向/区域侧反过来，整体符号相反）。绝对值
\[
\boxed{\ N_{\rm edge}=|n_+-n_-|=|k|\ } .
\tag{M3.14}
\]
**为什么不能加局部边界项抵消**：CS 的规范变分 (M3.11) 是二维边界上的 \(\lambda F\) 型点态函数；任何规范不变的局部边界作用量在无穷小规范变换下只会产生 \(\lambda\partial_\mu j^\mu\) 且其系数若为零则无能隙模；局部多项式项不能产生非零的 \(\epsilon^{\mu\nu}\partial A\) 反常（因为它不是规范不变的；若硬加一个 1+1 CS 项则又需要新的手征模）。唯一的无矛盾方式是边界存在**无能隙**（否则泡利阻塞不能产生非零 \(\lambda F\) 变分）且**手征**（否则左右行反常相消）的模，其总手征数由 (M3.13) 决定。这是 (D)；anomaly inflow 标准表述是 **(R)**，上面的变分与 1+1 反常符号/系数核对是独立检查。

**charge pump 独立验证**：在长圆柱上把穿过孔的外磁通 \(\alpha\) 从 0 绝热增加到 \(2\pi\)。由二维 Hall 响应，边缘电荷转移为
\[
\Delta Q=\sigma_{xy}\,\Delta\alpha\Big|_{\text{以 }e\text{ 为单位}}
=\frac{k}{2\pi}\cdot2\pi=k\qquad(\text{电子数}),
\tag{M3.15}
\]
符号取决于取向。由于体态有能隙，电荷只能通过边缘态从价带流到导带；每次 \(\alpha\to\alpha+2\pi\)，边缘手征模的谱流恰好搬运 \(k\) 个电子，故净手征数 \(|n_+-n_-|=|k|\)。对整数 QH，\(k\in\mathbb Z\)，一个周期搬整数个电子；对 FQH，\(\nu_{\rm eff}=1/r\)，一个周期搬 \(1/r\) 个电子（分数电荷），需 \(r\) 个周期才回到原状态（详见 M4、M5）。这是 (D)；Laughlin 泵/charge pump 标准论证是 **(R)**，这里由 (M3.12)–(M3.14) 与 (M3.9) 交叉核对。

### (c) 中间结果

- \(\delta\mathrm{CS}/\delta A_l=\frac1{4\pi}\epsilon^{lij}F_{ij}\)，小规范变分在闭流形上为全导数；有边界时为 (M3.11)。
- \(S^2\times S^1\)：\(\mathrm{CS}(A)=\theta/2\)；大规范 \(\theta\to\theta+2\pi\)，\(\Delta\mathrm{CS}=\pi\)；纯玻色要求偶 level，自旋/费米子允许整数 \(k\)。
- \(J_1=\frac{\nu}{2\pi}F_{02}\)，\(\sigma_{xy}/(e^2/h)=\nu=k\)。
- FQH：\(F=rf\)，局部 \(a=A/r\)，\(\nu_{\rm eff}=1/r\)；全局因 \(\oint f\in2\pi\mathbb Z\) 不能直接拼接。
- \(n_+-n_-=-k\)（区域 \(x^1<0\)，外法向 \(+x^1\)，本文反常符号）；\(N_{\rm edge}=|k|\)。
- charge pump：\(\Delta\alpha=2\pi\) 搬 \(k\) 个电子（整数 QH）/ \(1/r\) 个电子（FQH）。

### (d) 独立验证

1. **小规范变分**：直接分部积分（或对 \(\delta A_i=\partial_i\lambda\) 显式代入）确认全导数；在 \(S^2\times S^1\) 上直接代入 \(A_0=\theta/\beta\) 得 \(\theta/2\)，与大规范 \(\theta\to\theta+2\pi\) 的 \(\Delta=\pi\) 自洽。
2. **符号/归一化**：由 \(J_i=-\delta I/\delta A_i\) 算出 \(\sigma_{xy}=\nu/(2\pi)\)；与 V1 的 \(C(-1)=+1\) 的 Hall 系数 \(+1\) 对应；与 M6 的 Dirac 锥 \(C=\frac12\operatorname{sign}m\) 对应。没有出现 \(2\pi\) 因子错误（若出现，\(C\) 会变成 \(1/(2\pi)\) 等非整数）。
3. **FQH 局部/全局**：局部消去 \(a\) 得 \(\nu_{\rm eff}=1/r\)，同时 (M3.10) 给出相同的 Hall 电流；用 \(\oint f\in2\pi\mathbb Z\) 与 \(\oint F=2\pi n\) 说明全局不能 \(a=A/r\)（当 \(r\nmid n\)）。V5 取 \(r=8,q=3\) 给出 \(\nu_{\rm eff}=1/8\) 并与其他量自洽（SC5）。
4. **反常流入与畴壁**：M6 的显式质量畴壁给出一条边缘模（左右质量差 \(=1\)），与 (M3.13) 的 \(|n_+-n_-|=|k|\) 一致；V4 六个费米子给 \(N_{\rm edge}=2\)（SC4）。
5. **charge pump**：整数 QH 的 \(\Delta Q=C\) 与 M4 的 twist 论证、V1 的 \(C=\pm1\) 一致；FQH 的 \(1/r\) 与 M5 的圆柱 \(\alpha\) 分析一致。

---

## 5. M4｜有限环面 twist、TKNN 等价、边缘态与 charge pump

### (a) 出发点

1. **有限环面输入**：\(n_1\times n_2\) 格点（周期边界），物理长度 \(L_j=n_j\times\) 格距；引入 twist
   \[
   A_1=\frac{\alpha_1}{L_1},\qquad A_2=\frac{\alpha_2}{L_2},\qquad \alpha_j\in[0,2\pi).
   \]
   单粒子协变导数 \(D_j=\partial_j-iA_j\)。
2. **标准结果 (R)**：绝热 Berry 相位/ Berry 联络的定义；TKNN 公式（Hall 电导由占据带 Berry 曲率积分给出）；Laughlin 电荷泵。下面从有限环面的离散动量重排和 Berry 相位直接核对。
3. **目标**：证明 twist 空间整数 \(\hat k'\) 等于占据带 Chern 整数 \(C=k'\)，并把它与 Hall 系数、边缘手征模数、CS 系数接起来。

### (b) 计算

#### M4.1 允许的离散动量与 \(2\pi\) 周期性

在环面上，单粒子波函数满足
\[
\psi(x_j+L_j)=e^{i?}\psi(x_j)
\]
（周期边界；twist 已放进 \(A_j\)）。协变动量 \(p_j=-i\partial_j\) 与 \(A_j\) 组合后，平面波 \(e^{ik_jx_j}\) 的周期条件给出
\[
k_j=\frac{2\pi m_j}{L_j}-\frac{\alpha_j}{L_j},\qquad
m_j=0,1,\dots,n_j-1 .
\tag{M4.1}
\]
（若把平面波写成 \(e^{i(k_j+A_j)x_j}\)，同样得到 \(k_j+A_j=2\pi m_j/L_j\)，即 (M4.1)；整体符号只是 \(m_j\) 的平移。）由 (M4.1)，
\[
\alpha_j\to\alpha_j+2\pi:\quad k_j\to k_j-\frac{2\pi}{L_j}
\]
把 \(m_j\) 循环置换一次，故所有单粒子能量以及多体谱在 \(\alpha_j\to\alpha_j+2\pi\) 下周期；因此 \((\alpha_1,\alpha_2)\) 生活在二维参数环面 \(\widehat B=[0,2\pi)^2\) 上。

#### M4.2 twist 空间的 Berry 联络、曲率与整数性

设基态（占据带 Slater 行列式）\(|\Psi(\alpha)\rangle\) 在参数环面上非简并。定义
\[
\widehat{\mathcal A}_j(\alpha)=i\langle\Psi(\alpha)|\partial_{\alpha_j}\Psi(\alpha)\rangle,
\qquad
\widehat{\mathcal F}_{ij}=\partial_{\alpha_i}\widehat{\mathcal A}_j-\partial_{\alpha_j}\widehat{\mathcal A}_i,
\]
\[
\widehat k'=\frac1{2\pi}\int_{\widehat B}\widehat{\mathcal F}_{12}\,d\alpha_1d\alpha_2 .
\]
这是参数环面上的第一 Chern 数；由 M1.3 的同一 Stokes/单值性论证，\(\widehat k'\in\mathbb Z\)。

**证明 \(\widehat k'=C\)**。对非简并占据带（多带把求和换成占据投影子），基态 Berry 曲率是各占据单粒子态 Berry 曲率之和：
\[
\widehat{\mathcal F}_{\alpha_1\alpha_2}
=\sum_{n\in\rm occ}\mathcal F^{(n)}_{k_1k_2}
\left(\frac{\partial k_1}{\partial\alpha_1}\frac{\partial k_2}{\partial\alpha_2}
-\frac{\partial k_2}{\partial\alpha_1}\frac{\partial k_1}{\partial\alpha_2}\right)
=\frac1{L_1L_2}\sum_{n\in\rm occ}\mathcal F^{(n)}_{k_1k_2},
\]
因为 (M4.1) 给 \(\partial k_j/\partial\alpha_j=-1/L_j\) 而交叉导数为 0。对固定格点 \(m=(m_1,m_2)\)，
\[
\int_0^{2\pi}\!\!d\alpha_1\int_0^{2\pi}\!\!d\alpha_2\,
\mathcal F^{(n)}_{k(m,\alpha)}
=L_1L_2\int_{\text{cell }(m)}dk_1dk_2\,\mathcal F^{(n)}_{k},
\]
因为 \(d\alpha_j=-L_jdk_j\)。当 \(m_j=0,\dots,n_j-1\) 求和时，这些边长 \(2\pi/L_j\) 的小胞恰好把整个 BZ \(T^2\) 无重叠地铺满一次（每个原始动量点出现且仅出现一次——这是题面 H7 要求检查的重排）。于是
\[
\int_{\widehat B}\widehat{\mathcal F}
=\frac1{L_1L_2}\sum_{n\in\rm occ}\sum_m \int_{\rm cell(m)}
L_1L_2\,\mathcal F^{(n)}\,dk_1dk_2
=\int_{T^2}\operatorname{Tr}\mathcal F\,dk_1dk_2 .
\]
因此
\[
\boxed{\ \widehat k'=C\ } .
\tag{M4.2}
\]
多带情形把 \(\operatorname{Tr}\mathcal F\) 留在 BZ 积分内，结论相同。这是 (D)；有限环面动量格点的精确计数是独立核对（下面用 FHS 数值也检查了 \(\widehat k'=C\) 对 QWZ/Haldane 的整数一致性）。

#### M4.3 与 Hall 系数/TKNN 等价

由绝热输运：把 \(\alpha_1\) 沿环面绝热改变一周，Berry 相位为
\[
\gamma_1=\int_0^{2\pi}\widehat{\mathcal A}_1(\alpha_1,\alpha_2)\,d\alpha_1 .
\]
它对 \(\alpha_2\) 的导数为
\[
\frac{\partial\gamma_1}{\partial\alpha_2}
=\int_0^{2\pi}\widehat{\mathcal F}_{12}\,d\alpha_1 .
\]
在有限环面上，\(\alpha_2\) 的绝热变化对应沿方向 2 的电荷泵（twist 改变动量格点，等价于插入磁通）。电荷泵的净电荷（以电子电荷为单位）为
\[
\Delta Q_2=\frac1{2\pi}\int_{\widehat B}\widehat{\mathcal F}_{12}\,d\alpha_1d\alpha_2=\widehat k' .
\]
另一方面，Hall 响应 \(J_2=\sigma_{21}E_1\)；插入 \(\Delta\alpha_1=2\pi\) 的磁通等价于时间积分电场 \(\int dt\,E_1=\Delta\alpha_1/(2\pi)=1\)（在 \(A_1=\alpha_1/L_1\) 约定下），故电荷泵满足
\[
\Delta Q_2=\frac{\sigma_{21}}{e^2/h}\cdot\frac{\Delta\alpha_1}{2\pi}
=\frac{\sigma_{21}}{e^2/h}.
\]
结合 (M4.2) 和 M3.3 的 \(\sigma_{xy}=\nu e^2/h\)，得到 TKNN 等价：
\[
\boxed{\ \widehat k'=C=k'=\frac{\sigma_{xy}}{e^2/h}=\nu\ } .
\tag{M4.3}
\]
符号约定由 M1 的 \(\mathcal A=i\langle u|\partial u\rangle\) 与 M3 的 \(J_i=-\delta I/\delta A_i\) 共同固定；V1 的 \(C(-1)=1\) 对应正 Hall 系数。这是 (D)；TKNN 公式本身是标准结果 **(R)**，上面用 twist Berry 曲率/电荷泵给出独立推导。

#### M4.4 边缘态与 charge pump

**谱流**：在长圆柱上，\(\alpha\) 是穿过孔的磁通。由 (M4.1)，\(\alpha\to\alpha+2\pi\) 使每个动量格点移一个格距。体态有能隙，价带/导带在整周内不闭合，因此当 \(\alpha\) 从 0 变到 \(2\pi\) 时，占据态必须通过边缘态从价带流到导带（或反向由空带流入）。净流的态数就是 \(\widehat k'=C\)：
\[
\Delta Q=C\qquad(\Delta\alpha=2\pi).
\tag{M4.4}
\]
这就是 Laughlin charge pump。若把边缘手征模数写成 \(n_+,n_-\)，由 M3.5 的 anomaly inflow，
\[
n_+-n_-=-C\qquad(\text{区域 }x^1<0,\text{外法向 }+x^1;\text{本文符号}),
\]
故
\[
|n_+-n_-|=|C|=|k| .
\tag{M4.5}
\]
符号由边缘方向/法向约定决定；关键是 \(C>0\) 时一侧边缘右行、另一侧左行，总电荷泵为 \(C\)。

**为什么边缘态必须连接价带与导带**：若体态固定有能隙，\(\alpha\) 环路不能改变体态占据子丛的 Chern 数；但 \(\alpha\to\alpha+2\pi\) 是闭合参数环，所有体态在环上单值。唯一能实现 \(\Delta Q=C\) 的方式是：在参数变化过程中，有 \(C\) 个单粒子态从价带越过能隙进入导带；在有限圆柱上这些态就是边缘态的离散能级。体态能隙不闭合，所以谱流只能在边缘发生。若没有边缘态，\(C\ne0\) 的 Chern 绝缘体在周期环面上无法保持有能隙的绝热演化（与 \(\widehat k'\) 整数性矛盾）。

**占据带与空带求和规则**：总单粒子 Hilbert 空间是平凡的，故总 Chern 类为零：
\[
\sum_{n\in\rm occ}C_n+\sum_{n\in\rm empty}C_n=0
\quad\Longleftrightarrow\quad
\sum_{n\in\rm occ}C_n=-\sum_{n\in\rm empty}C_n .
\tag{M4.6}
\]
二带时 \(C_{\rm occ}=-C_{\rm empty}\)（SC1 用 FHS 数值核对）。Hall 电导的求和规则对占据带和空带分别成立，符号相反；这解释为何“满带+空带”的总 Hall 响应为 0，而把空带视为“占据”会得到相反 Hall 系数。多带时对每个占据带的 \(\operatorname{Tr}\mathcal F\) 求和。

**有限圆周的离散性与 “little beads” 图像**：有限周长 \(L\) 上，边缘动量沿圆周量子化为 \(k_m=2\pi m/L\)（带 twist 时再平移），边缘能谱是离散的“小珠子”序列；每个珠子带一个手征性。绝热增加 \(\alpha\) 时，所有珠子在动量上滑动；每隔一个格距就有一个珠子穿过费米能级，从价带侧移动到导带侧。一个完整的 \(\alpha\to\alpha+2\pi\) 周期中，净穿过的珠子数等于 \(C\)。在热力学极限 \(L\to\infty\)，珠子变密，恢复连续的手征边缘色散；有限尺寸下边缘能隙/离散性由 \(L\) 控制，但净谱流（整数）不变。这是 (D)（由 (M4.1) 的离散动量与 (M4.4) 的谱流直接得到）；“little beads” 是 Haldane 的物理图像 **(R)**，这里用离散动量格点核对。

**整数与分数量子霍尔的区别**：整数 QH 的 \(\widehat k'=C\in\mathbb Z\)，\(\alpha\to\alpha+2\pi\) 后多体态回到自身（相差一个相位），泵出 \(C\) 个电子。FQH 的有效 \(\nu_{\rm eff}=1/r\)，\(\alpha\to\alpha+2\pi\) 时泵出 \(1/r\) 个电子（分数），多体态不回到原态而进入同一简并空间的另一态；需 \(r\) 个周期（\(\alpha\to\alpha+2\pi r\)）才回到原态（详见 M5 的 \(\hat\alpha\) 分析）。V5 取 \(r=8\)，泵出 \(1/8\) 个电子每周期。

#### M4.5 完整逻辑链

把 M1–M5 接起来：
\[
\underbrace{C\in\mathbb Z}_{\text{能带 Chern 数}}
\ \overset{\text{M4.2}}{=}\ 
\underbrace{\widehat k'\in\mathbb Z}_{\text{twist 空间}}
\ \overset{\text{M4.3}}{=}\ 
\underbrace{\sigma_{xy}/(e^2/h)}_{\text{Hall 系数}}
\ \overset{\text{M3.3}}{=}\ 
\underbrace{k}_{\text{CS level}}
\ \overset{\text{M3.5}}{=}\ 
\underbrace{n_+-n_-}_{\text{边缘手征模}}
\ \overset{\text{charge pump}}{=}\ 
\underbrace{\Delta Q(\Delta\alpha=2\pi)}_{\text{泵出电荷}} .
\]
对 FQH，\(\nu_{\rm eff}=1/r\)，\(\hat\alpha\) 在 \(\alpha\to\alpha+2\pi\) 时变 \(2\pi/r\)，最小周期为 \(2\pi r\)，泵出 \(1/r\) 电荷；这与 M5 的准粒子电荷和单极子电荷使用同一组 \(r,q\)。这是 (D)。

### (c) 中间结果

- 动量格点 \(k_j=2\pi m_j/L_j-\alpha_j/L_j\)；谱在 \(\alpha_j\to\alpha_j+2\pi\) 下周期。
- \(\widehat k'=\frac1{2\pi}\int_{\widehat B}\widehat{\mathcal F}=C\)（(M4.2)）。
- TKNN：\(\widehat k'=C=k'=\sigma_{xy}/(e^2/h)=\nu\)。
- 边缘谱流：\(\Delta Q(\Delta\alpha=2\pi)=C\)；\(n_+-n_-=-C\)（本文边界符号）；\(|n_+-n_-|=|C|\)。
- 占据+空带 Chern 数之和为零。
- FQH：每周期泵出 \(1/r\) 电子，最小周期 \(2\pi r\)。

### (d) 独立验证

1. **动量重排**：在 1D 中 \(\int_0^{2\pi}d\alpha\sum_{m=0}^{n-1}f(2\pi m/L-\alpha/L)=L\int_0^{2\pi}f(k)dk\)；二维乘积给出 (M4.2)。每个原始动量点恰好出现在一个小胞中，没有重复/漏算。
2. **数值核对**：QWZ 的 \(C(-1)=+1,C(+1)=-1\) 与 Haldane 的 \(C(M=1)=1,C(M=4)=0\) 由 FHS 和临界 Dirac 锥两路得到（SC1、SC3）；\(C_{\rm occ}+C_{\rm empty}=0\) 也由 FHS 上能带核对。
3. **电荷泵**：\(\Delta Q=C\) 与 M3.5 的 \(n_+-n_-=-k\) 在整数 QH 下给出 \(|n_+-n_-|=|C|\)；V1 的 \(C=+1\) 对应一个边缘模，电荷泵一个电子。
4. **FQH 分数周期**：V5 的 \(r=8\) 给出每周期 \(1/8\) 电荷、最小周期 \(2\pi r\)，与 M5 的 \(\hat\alpha\to\hat\alpha+2\pi/r\) 一致（SC5）。
5. **占据/空带**：对二带 \(P_{\rm occ}+P_{\rm empty}=1\)，\(\operatorname{Tr}\mathcal F_{\rm occ}+\operatorname{Tr}\mathcal F_{\rm empty}=0\)，与 FHS 上能带数值一致。

---

## 6. M5｜分数量子霍尔：涌现规范场、准粒子、环面简并度与单极子

### (a) 出发点

1. **模型输入**：
   \[
   I=\frac1{2\pi}\int\epsilon^{ijk}A_i\partial_ja_k-\frac r{4\pi}\int\epsilon^{ijk}a_i\partial_ja_k,
   \]
   \(a\) 是样品内紧致 U(1) 场，磁通量子 \(2\pi\)；准粒子源 \(q\int dx^0a_0(x_0,x^0)\)；球面样品可包围单位 Dirac 单极；环面取 \(T^2\) 并量子化 \(a\)；圆柱通量 \(\alpha=\oint A\)，\(\hat\alpha=\oint a\)。
2. **标准结果 (R)**：紧致 U(1) 磁通量子化；Dirac 单极通量量子化；环面 CS 正则量子化与 Wilson 环代数（题面明确要求引用时标 R）；有限尺寸拓扑简并的指数分裂。下面从作用量 (M3.7) 逐项核对。
3. **目标**：准粒子电荷、环面简并度、\(\nu_{\rm eff}\)、单极子电荷、最小准粒子数、Wilson 代数不可约表示维数。

### (b) 计算

#### M5.1 准粒子的场方程与普通电荷

在 \(x^0\) 处放一个 \(a\)-荷为 \(q\) 的准粒子，作用量增加
\[
I_{\rm qp}=q\int dx^0\,a_0(x_0,x^0).
\]
对 \(a_0\) 变分（把 (M3.7) 的 \(a_0\) 项与源一起）：
\[
\frac{\delta I_{\rm tot}}{\delta a_0}
=\frac1{2\pi}F_{12}-\frac r{2\pi}f_{12}+q\,\delta^2(\mathbf x-\mathbf x_0)=0 .
\]
因此
\[
f_{12}=\frac1rF_{12}+\frac{2\pi q}{r}\delta^2(\mathbf x-\mathbf x_0).
\tag{M5.1}
\]
在无外场 \(F=0\) 时，准粒子是 \(a\)-通量为
\[
\oint f=2\pi\frac qr
\tag{M5.2}
\]
的磁通管（注意是 \(f\) 的分数磁通管，不是 \(F\) 的磁通管；源只耦合 \(a\)，不直接耦合 \(A\)）。由 \(J_0=\delta I/\delta A_0\)：
\[
J_0=\frac1{2\pi}f_{12}
=\frac1{2\pi}\left(\frac1rF_{12}+\frac{2\pi q}{r}\delta^2\right)
\ \Longrightarrow\ 
Q_{\rm qp}=\int J_0\,d^2x=\frac qr .
\tag{M5.3}
\]
所以准粒子普通电荷为 \(q/r\)（以电子电荷为单位）。这是 (D)；若用 \(J_i=-\delta I/\delta A_i\) 的“空间分量”约定，\(J_0\) 取题面 O5(i) 指定的 \(+\delta I/\delta A_0\)，符号给出正电荷 \(q/r\)（电子电荷单位下，\(q>0\) 对应正电荷准粒子；若定义电子电荷为负，整体符号按电子约定翻转，但大小 \(q/r\) 不变）。

#### M5.2 局域积分掉 \(a\)、单极子电荷与总电荷整数条件

- 局域方程仍为 \(F=rf\)，局部解 \(a=A/r\)，代入得 \(\nu_{\rm eff}=1/r\)（M3.4）。但如 M3.4 所述，全局上 \(\oint f=2\pi n/r\) 不一定是 \(2\pi\) 整数倍，故 \(a=A/r\) 不能全局拼接；必须保留 \(a\) 的拓扑扇区。
- **球面样品与单位 Dirac 单极**：空间 \(M_2=S^2\)，单位单极满足
  \[
  \int_{S^2}\frac{F}{2\pi}=1,\qquad \int_{S^2}F=2\pi .
  \]
  局域有效作用量 \(I_{\rm eff}=\frac1r\mathrm{CS}(A)\) 在 \(S^2\times S^1\) 上的常 \(A_0=\theta/\beta\) 场给出（M3.3）
  \[
  I_{\rm eff}=\frac1r\cdot\frac{\theta}{2}\Big|_{n=1}
  =\frac{\theta}{2r},
  \]
  或直接由 \(J_0=\frac1{2\pi r}F_{12}\) 积分：
  \[
  Q_{\rm mono}=\int_{S^2}J_0\,d^2x
  =\frac1{2\pi r}\int_{S^2}F_{12}
  =\frac1r .
  \tag{M5.4}
  \]
  这就是题面定义的“由体态 CS 项贡献的诱导电荷”：
  \[
  \boxed{\ Q_{\rm mono}=\frac1r\ } .
  \]
  它不是整数（\(r>1\)）。但一个由电子/质子/中子构成的有限样品的**总电荷必须是电子电荷的整数倍**（电荷量子化/样品整体由整数个带电粒子组成）。体态 CS 项单独给出 \(1/r\)，与整数总电荷矛盾；必须存在携带分数电荷 \(q/r\) 的准粒子（或准空穴）来补足，使
  \[
  Q_{\rm mono}+n\cdot\frac qr\in\mathbb Z .
  \tag{M5.5}
  \]
  这正是分数量子霍尔多体态必须含分数电荷激发/拓扑序的“单极子论证”。这是 (D)；Dirac 单极通量量子化和电荷量子化是标准输入 **(R)**，这里用 (M5.4) 和 (M5.5) 核对。

- **V5 的最小准粒子数**：\(r=8,q=3\)，\(Q_{\rm mono}=1/8\)，准粒子电荷 \(q/r=3/8\)。要求
  \[
  \frac{1+3n}{8}\in\mathbb Z .
  \]
  逐一代入 \(n=0,1,2,\dots\)：
  \[
  \begin{array}{c|cccccc}
  n&0&1&2&3&4&5\\\hline
  (1+3n)/8&1/8&4/8=1/2&7/8&10/8&13/8&16/8=2
  \end{array}
  \]
  故 \(n_{\min}=5\)，此时总电荷 \(2\) 为整数。\(n=0,1,2,3,4\) 均非整数，所以确实是最小非负整数。这是 (D)。

#### M5.3 圆柱上的 \(\alpha\) 与 \(\hat\alpha\)

在圆柱样品上，孔内穿外磁通 \(\alpha=\oint A\)，样品内 \(F=0\)；定义
\[
\hat\alpha=\oint a .
\]
由 \(a\) 的场方程 \(dA=r\,da\)，即
\[
d(A-r\,a)=0
\]
在样品内处处成立；故 \(A-r a\) 是闭 1-形式，其沿孔的 holonomy
\[
\oint(A-r a)=\alpha-r\hat\alpha
\]
在局部是常数/拓扑量（平坦联络的 holonomy）。当 \(\alpha\to\alpha+2\pi\) 时，为保持 \(A-r a\) 的物理平坦联络一致（等价地，由 \(a\) 的规范不变性和大规范变换），\(\hat\alpha\) 必须改变
\[
\boxed{\ \alpha\to\alpha+2\pi:\qquad \hat\alpha\to\hat\alpha+\frac{2\pi}{r}\ } .
\tag{M5.6}
\]
因为 \(a\) 是紧致的，\(\hat\alpha\) 只在模 \(2\pi\) 下有意义；\(\alpha\to\alpha+2\pi\) 不能使 \(\hat\alpha\) 回到原值，而是移动 \(2\pi/r\)。因此：
- 最小 \(\alpha\) 周期为 \(\alpha\to\alpha+2\pi r\)（\(r\) 个外磁通量子），此时 \(\hat\alpha\to\hat\alpha+2\pi\) 回到原物理态。
- 每个 \(\alpha\to\alpha+2\pi\) 周期，系统泵出 \(1/r\) 个电子电荷（M4.4 的 FQH 情形）；经过 \(r\) 个周期泵出 1 个电子，回到原态。边缘激发带分数电荷 \(1/r\)（更一般地 \(q/r\) 准粒子）。
- 这与 \(\nu_{\rm eff}=1/r\) 的 Hall 响应完全自洽：\(\Delta Q=\nu_{\rm eff}\Delta\alpha/(2\pi)=1/r\)。

这是 (D)；\(\hat\alpha\) 的周期性和分数泵浦是标准 FQH 物理 **(R)**，上面用 \(d(A-ra)=0\) 和模 \(2\pi\) 的紧致性核对。**符号约定**：若把 \(\hat\alpha\) 定义成 \(\oint a\) 而 \(a\to a+\partial\lambda\) 的大规范变换反向，则 (M5.6) 可能是 \(-2\pi/r\)；物理结论（最小周期 \(2\pi r\)、分数泵浦 \(1/r\)）不变。

#### M5.4 环面上的正则量子化与 Wilson 代数

在 \(T^2\) 上，\(a\) 的局域曲率 \(f\) 不是规范不变的观测量（\(a\) 是规范场，纯规范部分无物理意义）；规范不变观测量是非收缩闭环的 holonomy/Wilson 环：
\[
W_s(\ell)=\exp\left(is\oint_\ell a\right),\qquad s\in\mathbb Z .
\]
两个基本闭环记 \(\ell_1,\ell_2\)，对应 holonomy
\[
\hat\alpha_1=\oint_{\ell_1}a,\qquad \hat\alpha_2=\oint_{\ell_2}a .
\]
取时间规范 \(a_0=0\)，把 \(a\) 的常数模（零动量）代入作用量：
\[
S_a=-\frac r{4\pi}\int d^3x\,\epsilon^{ijk}a_i\partial_ja_k
=\int dt\,L_a,\qquad
L_a=\frac r{4\pi}\left(\hat\alpha_1\dot{\hat\alpha}_2-\hat\alpha_2\dot{\hat\alpha}_1\right)
\]
（符号/总时间导数不影响正则括号）。这是标准的一阶（Berry/CS）作用量。为避免“把拉氏量写成 \(\frac12\omega q\dot q\) 还是 \(\omega q\dot q\)”的总导数歧义，直接从辛形式读：令 \(L_a dt=\theta\) 的边界为
\[
\theta=\frac r{4\pi}\left(\hat\alpha_1d\hat\alpha_2-\hat\alpha_2d\hat\alpha_1\right)\Big|_{\text{空间积分}},
\]
则辛形式为
\[
\omega=d\theta=\frac r{2\pi}\,d\hat\alpha_1\wedge d\hat\alpha_2 .
\]
量子化条件 \([\hat\alpha_1,\hat\alpha_2]=i(\omega^{-1})_{12}\)（符号约定）给出
\[
[\hat\alpha_1,\hat\alpha_2]=-\frac{2\pi i}{r}
\quad\Longleftrightarrow\quad
\hat\alpha_1\hat\alpha_2-\hat\alpha_2\hat\alpha_1=-\frac{2\pi i}{r}.
\tag{M5.7}
\]
（这是标准结果 **(R)**；上面用辛形式/总导数检查了系数为 \(2\pi/r\) 而不是 \(4\pi/r\)：若把 \(L_a\) 误当成 \(\frac12\omega q\dot q\)，会得到 \(4\pi/r\)，与环面简并度 \(r\) 矛盾。正确的辛形式是 \(\omega=(r/2\pi)d\hat\alpha_1\wedge d\hat\alpha_2\)，因为 \(L_a\) 与标准形式差一个全导数。）

由 (M5.7)，Wilson 环的交换关系为
\[
W_s(\ell_1)W_{s'}(\ell_2)
=\exp\left(i ss'[\hat\alpha_1,\hat\alpha_2]\right)W_{s'}(\ell_2)W_s(\ell_1)
=\exp\left(-\frac{2\pi i ss'}r\right)W_{s'}(\ell_2)W_s(\ell_1).
\tag{M5.8}
\]
（\(\ell_1,\ell_2\) 的取向/相交数约定会给整体复共轭，维数不变。）这也可由 Aharonov–Bohm/任意子统计核对：\(a\)-电荷 \(q\) 绕 \(a\)-磁通 \(2\pi s/r\) 一周得相位 \(e^{2\pi i qs/r}\)，与 (M5.8) 的相位结构一致（取 \(s'\) 与磁通相应）。这是 (D)；环面 CS 正则量子化和 Wilson 代数系数是题面要求标 **(R)** 的标准结果，上面给出作用量/辛形式核对。

**不可约表示维数 \(d(s,s')\)**：设 \(\omega_{ss'}=e^{-2\pi i ss'/r}\)。令 \(U=W_s(\ell_1)\)、\(V=W_{s'}(\ell_2)\)，则
\[
UV=\omega_{ss'}\,VU .
\]
设 \(\omega_{ss'}\) 的阶为
\[
m=\operatorname{ord}(\omega_{ss'})=\frac{r}{\gcd(r,ss')}
\tag{M5.9}
\]
（\(\gcd\) 取绝对值；若 \(ss'=0\)，\(m=1\)）。\(\omega_{ss'}\) 是 \(m\) 次本原单位根。在 \(V\) 的对角基中，\(U\) 把 \(V\) 的一个本征值移到 \(V\) 的另一个本征值（乘 \(\omega_{ss'}\) 或其逆）；因为 \(\omega_{ss'}\) 有 \(m\) 个不同幂次，任何不可约表示必须至少含 \(m\) 个不同的 \(V\) 本征值，故 \(\dim\ge m\)。另一方面，\(U^m\) 与 \(V\) 对易、也与 \(U\) 对易，由 Schur 引理在不可约表示中为标量；因此 \(m\) 维循环表示（例如 \(V=\operatorname{diag}(1,\omega,\dots,\omega^{m-1})\)，\(U\) 为循环移位）是不可约的，维数为 \(m\)。故
\[
\boxed{\ d(s,s')=\frac{r}{\gcd(r,ss')}\ } .
\tag{M5.10}
\]
特别地 \(s=s'=1\)：\(d(1,1)=r\)，即环面基态简并度。\(r=8\)：
\[
d(2,1)=\frac8{\gcd(8,2)}=4,\qquad
d(2,2)=\frac8{\gcd(8,4)}=2,\qquad
d(1,1)=8.
\]
**环面基态简并度**：Wilson 环代数 \(W_s(\ell_1),W_{s'}(\ell_2)\)（\(s,s'\in\mathbb Z\)）的不可约表示中，基本一对 \(s=s'=1\) 的维数为 \(r\)，故基态简并度
\[
\boxed{\ \text{deg}_{T^2}=r\ } .
\tag{M5.11}
\]
对一般 \((s,s')\)，其生成的子代数维数为 \(r/\gcd(r,ss')\)，与总 Hilbert 空间维数 \(r\) 不矛盾：\((s,s')\) 生成的代数只是总代数的一个子代数，其不可约表示在总 \(r\) 维空间中可约化为若干块，每块维数 \(m\)；整个 \(W_s,W_{s'}\) 代数的不可约表示维数仍是 \(m\)，而总拓扑 Hilbert 空间的维数由基本 \(s=s'=1\) 的代数给出 \(r\)。**有限尺寸指数分裂**：在有限环面上，不同拓扑扇区可通过准粒子绕环面隧穿而混合，分裂能 \(\sim e^{-L/\xi}\)（\(L\) 为环面周长，\(\xi\) 为相关长度）；热力学极限下简并度精确为 \(r\)，受拓扑保护。这是 (D)；有限尺寸分裂是标准结果 **(R)**，这里给出指数形式。

### (c) 中间结果

- 准粒子：\(f\) 通量 \(2\pi q/r\)；普通电荷 \(q/r\)。
- 局部积分 \(a\)：\(\nu_{\rm eff}=1/r\)；全局不能 \(a=A/r\)（\(\oint f=2\pi n/r\notin2\pi\mathbb Z\) 一般）。
- 单位单极子：\(Q_{\rm mono}=1/r\)；总电荷整数条件 \(1/r+nq/r\in\mathbb Z\)；V5 \(r=8,q=3\) 给 \(n_{\min}=5\)。
- 圆柱：\(\alpha\to\alpha+2\pi\Rightarrow\hat\alpha\to\hat\alpha+2\pi/r\)；最小周期 \(2\pi r\)；每周期泵出 \(1/r\) 电子。
- 环面：\(W_s(\ell_1)W_{s'}(\ell_2)=e^{-2\pi iss'/r}W_{s'}(\ell_2)W_s(\ell_1)\)；\(d(s,s')=r/\gcd(r,ss')\)；基态简并度 \(r\)。
- V5：\(r=8,q=3\)：电荷 \(3/8\)，简并度 \(8\)，\(\nu_{\rm eff}=1/8\)，\(Q_{\rm mono}=1/8\)，\(n_{\min}=5\)，\(d(2,1)=4,d(2,2)=2\)。

### (d) 独立验证

1. **准粒子电荷两路**：一路由 \(f\) 磁通管 (M5.1)–(M5.2) 得 \(2\pi q/r\)，再由 \(J_0=f_{12}/(2\pi)\) 得 \(q/r\)；另一路由局部 \(a=A/r\) 和 \(J_0=F_{12}/(2\pi r)\) 得同样结果。V5 的 \(3/8\) 与 \(r,q\) 自洽（SC5）。
2. **单极子/最小 \(n\)**：\(Q_{\rm mono}=1/r\) 由 \(J_0=\frac1{2\pi r}F_{12}\) 和 \(\int F/(2\pi)=1\) 得；逐一代入 \(n=0,\dots,5\)，只有 \(n=5\) 使总电荷为整数（SC5）。
3. **Wilson 代数系数**：直接用 \(L_a\) 的辛形式核对 (M5.7) 的 \(2\pi/r\)（不是 \(4\pi/r\)）；\(s=s'=1\) 给 \(d=r=8\)，与环面简并度一致；\(d(2,1)=4,d(2,2)=2\) 是整数且与 (M5.10) 一致。
4. **圆柱周期/分数泵浦**：由 \(d(A-ra)=0\) 得 (M5.6)；\(r\) 个周期回到原态；每周期泵出 \(1/r\)，与 \(\nu_{\rm eff}=1/r\) 和 M4.4 的 FQH 描述一致。
5. **全局漏洞的定量说明**：若 \(a=A/r\) 全局成立，则绕任意闭环 \(\oint f=\frac1r\oint F\)；取 \(S^2\) 上单位单极 \(\oint F=2\pi\)，得 \(\oint f=2\pi/r\)，当 \(r>1\) 不是 \(2\pi\) 整数倍，与紧致 \(a\) 的磁通量子化冲突；因此必须保留 \(a\) 的拓扑扇区（正好给出 \(r\) 重简并和分数准粒子）。

---

## 7. M6｜2+1 维有质量 Dirac、畴壁、Haldane 模型与自旋计数

### (a) 出发点

1. **模型输入**：2+1 维有质量 Dirac
   \[
   H_{\rm D}=\sigma_1k_1+\sigma_2k_2+m\sigma_3
   \]
   或拉氏量 \(\bar\psi(i\gamma^\mu D_\mu-m)\psi\)；电荷 1；\(D_\mu=\partial_\mu-iA_\mu\)。
2. **标准结果 (R)**：2+1 维 Dirac 费米子的视差反常（单味诱导 CS 系数 \(\frac12\operatorname{sign}m\)）；Dirac 单极/规范不变性对 CS 系数的约束；Haldane 模型的物理背景（Chern 绝缘体、Kane–Mele 自旋量子霍尔）；三维 TI。下面用动量空间绕数/一圈图核对 \(\frac12\operatorname{sign}m\)，用显式畴壁核对边缘模，用格点 Bloch 哈密顿量核对 Haldane。
3. **Haldane 输入**：第 1.4 节的实空间跃迁、几何与参数；V2/V4 数值。

### (b) 计算

#### M6.1 动量空间绕数：单味 Dirac 的 CS 系数

对 \(H_{\rm D}=\sigma_1k_1+\sigma_2k_2+m\sigma_3\)，\(\mathbf h=(k_1,k_2,m)\)。把二维动量平面紧致化：\(k=|\mathbf k|\to\infty\) 时 \(\hat{\mathbf h}\to(0,0,\operatorname{sign}m)\)，故 \(\hat{\mathbf h}:\mathbb R^2\cup\{\infty\}\cong S^2\to S^2\) 是良定义映射，映像覆盖北半球（\(m>0\)）或南半球（\(m<0\)）一次。由 (M1.1)，
\[
\mathcal F_{12}^{(-)}=\frac12\,\hat{\mathbf h}\cdot(\partial_1\hat{\mathbf h}\times\partial_2\hat{\mathbf h})
=\frac{m}{2(k_1^2+k_2^2+m^2)^{3/2}} .
\]
积分：
\[
\int_{\mathbb R^2}\mathcal F_{12}^{(-)}\,dk_1dk_2
=\frac m2\cdot2\pi\int_0^\infty\frac{k\,dk}{(k^2+m^2)^{3/2}}
=\pi\,\frac{m}{|m|}=\pi\,\operatorname{sign}m .
\]
因此下能带的 Chern 数（一个 Dirac 锥的局部贡献）为
\[
\boxed{\ C_{\rm Dirac}=\frac1{2\pi}\int\mathcal F=\frac12\operatorname{sign}m\ } .
\tag{M6.1}
\]
把有质量 Dirac 费米子积分掉，低能有效作用量为
\[
I_{\rm eff}=\nu_{\rm Dirac}\,\mathrm{CS}(A),\qquad
\boxed{\ \nu_{\rm Dirac}=\frac12\operatorname{sign}m\ } .
\tag{M6.2}
\]
这是 (D)（由动量空间绕数/Berry 通量算出）。验算：改变 \(m\) 的大小不改变 \(|\nu|=1/2\)；\(m\to-m\) 只翻符号；\(m\to0\) 能隙闭合。**单味 \(\frac12\operatorname{sign}m\) 是标准视差反常结果 **(R)**；上面用绕数独立核对，且与一圈图的标准结果一致（下面 M6.3 的规范变分给出符号/因子检查）。

**一圈图核对（标准结果 R 的独立检查）**：对单个二维 Dirac 费米子，一圈真空极化图在 \(q\to0\) 时给
\[
\Pi^{\mu\nu}(q)=\frac{\operatorname{sign}m}{8\pi}\,\epsilon^{\mu\nu\rho}q_\rho
\]
（在 \(\hbar=c=1\)、\(e\) 已吸收的约定下）；对应的二次有效作用量系数为 \(\frac12\operatorname{sign}m\,\mathrm{CS}(A)\)。这里我们不把一圈图当作本题第一性原理推导（题面要求标 R），但用动量绕数 (M6.1) 独立核对：二者给出相同的 \(\frac12\) 和相同的符号。若采用 \(A\) 的相反符号约定，二者会同时翻号；本文以 \(\mathcal A=i\langle u|\partial u\rangle\)、\(J_i=-\delta I/\delta A_i\) 固定为 (M6.2)。

**单味为何与规范不变性冲突**：由 M3.2，在 \(S^2\times S^1\) 上大规范变换 \(\theta\to\theta+2\pi\) 使 \(\mathrm{CS}\to\mathrm{CS}+\pi\)。若 \(\nu=\frac12\operatorname{sign}m\)，则单味有效作用量在 \(\theta\to\theta+2\pi\) 下改变
\[
\Delta I=\frac12\operatorname{sign}m\cdot\pi=\pm\frac\pi2\notin2\pi\mathbb Z,
\]
路径积分权重 \(e^{iI}\) 改变（甚至不是 \(\pm1\)，取决于半整数）。因此单味有质量 Dirac 的视差反常项单独存在于闭流形上时不是规范不变的。标准处理：(i) 加上一个半整数 counterterm/引力项并按自旋结构定义（标准 **(R)**）；或 (ii) 用偶数个 Dirac 费米子——两个同号质量给
\[
\nu_{\rm pair}=\frac12\operatorname{sign}m+\frac12\operatorname{sign}m=\pm1\in\mathbb Z,
\]
规范不变；两个反号质量给 \(0\)。V4 的六个费米子总符号和为偶数，故每个区域的总 CS 系数都是整数（见下），恰好满足闭流形规范不变性。这是 (D)；单味半整数/整数的约束用 M3.2 的大规范变分核对。

**\(\operatorname{sign}(m)\) 的对称性/量纲来源**：二维 Dirac 的 CS 系数无量纲；唯一可用的有质量参数是 \(m\)。在 \(m\to-m\) 变换下（等价于反射/宇称或改变手征表示），\(\operatorname{sign}m\to-\operatorname{sign}m\)，而 CS 项在宇称下变号；因此 \(\nu_{\rm Dirac}\) 必须是 \(m\) 的奇函数。由于 \(m\to0\) 时无能隙、\(\nu\) 只能取离散值，且无量纲，唯一可能是 \(\pm1/2\)；即 \(\nu_{\rm Dirac}\propto\operatorname{sign}m\)。积分 (M6.1) 给出系数恰为 \(1/2\)（不是 1 或 1/4）。这是 (D)。

#### M6.2 畴壁与边缘模

取质量 \(m(x^1)\) 在 \(x^1=0\) 两侧符号相反：
\[
m(x^1)\to m_L\ (x^1\to-\infty),\qquad m(x^1)\to m_R\ (x^1\to+\infty),\qquad \operatorname{sign}m_L\ne\operatorname{sign}m_R .
\]
半空间哈密顿量
\[
H=-i\sigma_1\partial_1+k_2\sigma_2+m(x^1)\sigma_3 .
\]
找 \(k_2=0\) 的零能解：与 M2.2 相同的计算给出
\[
\partial_{x^1}\psi=-m(x^1)\sigma_2\psi
\quad\Longrightarrow\quad
\psi(x^1)=\exp\left(-\sigma_2\int_0^{x^1}m(x')dx'\right)\phi,
\]
其中 \(\phi\) 是 \(\sigma_2=-1\) 本征态时，两侧均衰减（若 \(m_L>0,m_R<0\)，检查 \(x^1\to-\infty\))：
\[
\psi\propto \exp\left(-\int_0^{x^1}m(x')dx'\right)\phi_{\sigma_2=-1}.
\]
加回 \(k_2\sigma_2\)：
\[
E_{\rm edge}(k_2)=k_2\langle\sigma_2\rangle=-k_2 .
\tag{M6.3}
\]
这是一个手征边缘模（\(dE/dk_2=-1\)）。若把两侧质量同时反号，\(\sigma_2\to-\sigma_2\) 本征态换成 \(+1\)，色散变 \(+k_2\)；若只改变质量大小不改变符号，局域波函数的衰减长度改变但手征性/模数不变。

**边缘手征模数等于两侧 CS 系数之差**：每个 Dirac 费米子对区域 \(L,R\) 的 CS 系数贡献分别为 \(\nu_i^L=\frac12\operatorname{sign}m_i^L\)、\(\nu_i^R=\frac12\operatorname{sign}m_i^R\)。由 anomaly inflow (M3.13)：
\[
n_+-n_-=\nu_R-\nu_L=-\sum_i\left(\nu_i^L-\nu_i^R\right)
\]
（符号依边界法向；对单个 \(m_L>0,m_R<0\)，\(\nu_L-\nu_R=\frac12-(-\frac12)=1\)，\(n_+-n_-=-1\)，与 (M6.3) 的左行模一致）。因此
\[
\boxed{\ N_{\rm edge}=|\nu_L-\nu_R|=\left|\sum_i(\nu_i^L-\nu_i^R)\right|\ } .
\tag{M6.4}
\]
这也可由 M4 的 charge pump 核对：畴壁两侧的 Hall 系数差产生净边缘手征模；在长圆柱上插入 \(2\pi\) 磁通，泵出电荷 \(|\nu_L-\nu_R|\)。推广到 \(k\) 对费米子（即 \(2k\) 个 Dirac 费米子，或 \(k\) 个“对”）：每对的质量符号差贡献一个整数 CS 系数差；总边缘模数为 (M6.4) 的绝对值。若所有质量都反号，\(\nu_L\to-\nu_L,\nu_R\to-\nu_R\)，差变号但模数不变；若只反号一侧，模数变为 \(|\nu_L+\nu_R|\)（V4 的对照）。这是 (D)；anomaly inflow 标准关系是 **(R)**，这里用显式零模和 Laughlin 泵核对。

#### M6.3 石墨烯/Haldane 的 Bloch 哈密顿量

**最近邻项**：A 位点在 \(\mathbf R\)，B 位点在 \(\mathbf R+\boldsymbol\delta_\iota\)。取
\[
c_{A,\mathbf R}=\frac1{\sqrt N}\sum_{\mathbf k}e^{i\mathbf k\cdot\mathbf R}c_{A,\mathbf k},\qquad
c_{B,\mathbf R+\delta}=\frac1{\sqrt N}\sum_{\mathbf k}e^{i\mathbf k\cdot(\mathbf R+\delta)}c_{B,\mathbf k}.
\]
则 \(H_{\rm NN}\) 的 \((A,B)\) 矩阵元为
\[
t\sum_{\iota=1}^3 e^{i\mathbf k\cdot\boldsymbol\delta_\iota}
\equiv t f(\mathbf k),
\]
所以
\[
H_{\rm NN}=h_x\sigma_1+h_y\sigma_2,\qquad
h_x=t\operatorname{Re}f,\quad h_y=-t\operatorname{Im}f .
\]
显式地
\[
f(\mathbf k)=e^{ik_y}+2e^{-ik_y/2}\cos\frac{\sqrt3k_x}{2},
\]
\[
h_x=t\left[\cos k_y+2\cos\frac{\sqrt3k_x}{2}\cos\frac{k_y}{2}\right],\qquad
h_y=t\left[-\sin k_y+2\cos\frac{\sqrt3k_x}{2}\sin\frac{k_y}{2}\right].
\tag{M6.5}
\]
**Dirac 点**：解 \(f(\mathbf k)=0\)。令 \(f=0\) 取模/相位：乘以 \(e^{ik_y/2}\)，
\[
2\cos\frac{\sqrt3k_x}{2}+e^{i3k_y/2}=0 .
\]
故 \(3k_y/2=n\pi\)，\(k_y=2n\pi/3\)；且 \(2\cos(\sqrt3k_x/2)=-e^{i3k_y/2}=\pm1\)。在 BZ 中取两个不等价解：
\[
\mathbf K=\left(\frac{4\pi}{3\sqrt3},0\right),\qquad
\mathbf K'=\left(\frac{2\pi}{3\sqrt3},\frac{2\pi}{3}\right)
\equiv\left(-\frac{4\pi}{3\sqrt3},0\right)\pmod{\text{倒格子}}.
\tag{M6.6}
\]
（其余四个解是这两个点的倒格子等价副本；在正确的倒格子原胞中只有两个不等价 Dirac 点。）在这两点 \(f=0\)，故 \(h_x=h_y=0\)；最近邻模型能隙闭合，半满时费米能级 \(E=0\) 正好穿过 Dirac 点。

**对称性保护**：蜂窝晶格的最近邻模型是二分晶格，A/B 子晶格反幺正/手征对称性 \(\sigma_3 H_{\rm NN}(\mathbf k)\sigma_3=-H_{\rm NN}(\mathbf k)\)（无 \(h_z\)）保证半满费米能级 \(E=0\) 处的零能态（只要 \(H_{\rm NN}\) 的粒子-空穴对称性不被破坏）。\(C_3\) 旋转把三个 \(\boldsymbol\delta_\iota\) 轮换，迫使 \(f(\mathbf K)=0\)；反射/时间反演把 \(\mathbf K\) 与 \(\mathbf K'\) 联系。因此这两个 Dirac 点受晶格对称性保护，在小扰动（保持对称性）下不能单独打开能隙；要打开能隙需破坏子晶格对称性（加入 \(H_M\)）或引入复次近邻相位（Haldane \(H_{\rm NNN}\) 的 \(\sigma_3\) 质量项）。这是 (D)；石墨烯 Dirac 点的标准物理背景是 **(R)**，上面的 \(f=0\) 求解和手征对称性检查是独立核对。

**次近邻项**：对 A 子晶格
\[
H_{\rm NNN}^A=t_2\sum_{i\in A}\sum_\iota\left(e^{i\varphi}c_{i+\mathbf b_\iota}^\dagger c_i+\text{h.c.}\right).
\]
Fourier 变换后
\[
H_{\rm NNN}^A
=t_2\sum_{\mathbf k}\sum_\iota\left(e^{i\varphi}e^{-i\mathbf k\cdot\mathbf b_\iota}+e^{-i\varphi}e^{i\mathbf k\cdot\mathbf b_\iota}\right)c_{A,\mathbf k}^\dagger c_{A,\mathbf k}
=2t_2\sum_\iota\cos(\mathbf k\cdot\mathbf b_\iota-\varphi)\,c_{A,\mathbf k}^\dagger c_{A,\mathbf k}.
\]
B 子晶格的相位是 \(e^{-i\varphi}\)，同理
\[
H_{\rm NNN}^B=2t_2\sum_\iota\cos(\mathbf k\cdot\mathbf b_\iota+\varphi)\,c_{B,\mathbf k}^\dagger c_{B,\mathbf k}.
\]
交错势 \(H_M=M\sum_A c^\dagger c-M\sum_B c^\dagger c\) 给 A \(+M\)、B \(-M\)。因此
\[
E_A=2t_2\sum_\iota\cos(\mathbf k\cdot\mathbf b_\iota-\varphi)+M,\qquad
E_B=2t_2\sum_\iota\cos(\mathbf k\cdot\mathbf b_\iota+\varphi)-M .
\]
写成 \(H=h_0\sigma_0+h_x\sigma_1+h_y\sigma_2+h_z\sigma_3\)：
\[
\boxed{
\begin{aligned}
h_0&=\frac{E_A+E_B}{2}=2t_2\cos\varphi\sum_\iota\cos(\mathbf k\cdot\mathbf b_\iota),\\
h_z&=\frac{E_A-E_B}{2}=2t_2\sin\varphi\sum_\iota\sin(\mathbf k\cdot\mathbf b_\iota)+M,
\end{aligned}}
\tag{M6.7}
\]
而 \(h_x,h_y\) 由 (M6.5) 给出（与 \(t_2,M\) 无关）。注意 A/B 的相位共轭导致 \(\cos(\mathbf kb-\varphi)-\cos(\mathbf kb+\varphi)=2\sin(\mathbf kb)\sin\varphi\)，这是 \(h_z\propto\sigma_3\) 质量项的来源；若把 A/B 写成相同相位，\(h_z\) 会消失（与题面 H12 一致）。

#### M6.4 Haldane 质量、相边界、Chern 数与相图

在 Dirac 点 \(\mathbf K,\mathbf K'\)，\(h_x=h_y=0\)，故
\[
m_K=h_z(\mathbf K)=2t_2\sin\varphi\sum_\iota\sin(\mathbf K\cdot\mathbf b_\iota)+M,
\]
\[
m_{K'}=h_z(\mathbf K')=2t_2\sin\varphi\sum_\iota\sin(\mathbf K'\cdot\mathbf b_\iota)+M .
\]
对本文几何，计算 \(\sum_\iota\sin(\mathbf K\cdot\mathbf b_\iota)\)。取 \(\mathbf K=(4\pi/(3\sqrt3),0)\):
\[
\mathbf K\cdot\mathbf b_1=\frac{4\pi}{3},\quad
\mathbf K\cdot\mathbf b_2=-\frac{2\pi}{3},\quad
\mathbf K\cdot\mathbf b_3=-\frac{2\pi}{3},
\]
\[
\sum_\iota\sin(\mathbf K\cdot\mathbf b_\iota)=3\sin\frac{4\pi}{3}=-\frac{3\sqrt3}{2}.
\]
在 \(\mathbf K'=(2\pi/(3\sqrt3),2\pi/3)\)，同理（或由 \(\mathbf K'=-\mathbf K\) 模倒格子）
\[
\sum_\iota\sin(\mathbf K'\cdot\mathbf b_\iota)=+\frac{3\sqrt3}{2}.
\]
因此
\[
\boxed{\ m_K=M-3\sqrt3\,t_2\sin\varphi,\qquad
m_{K'}=M+3\sqrt3\,t_2\sin\varphi\ } .
\tag{M6.8}
\]
临界质量（带隙闭合）出现在 \(m_K=0\) 或 \(m_{K'}=0\)：
\[
M=\pm3\sqrt3\,t_2\sin\varphi .
\]
取正临界值
\[
\boxed{\ M_c=3\sqrt3\,t_2|\sin\varphi|\ } .
\tag{M6.9}
\]
对 V2 参数 \(t_2=1/\sqrt3,\varphi=-\pi/2\)：\(\sin\varphi=-1\),
\[
m_K=M+3,\qquad m_{K'}=M-3,\qquad M_c=3.
\tag{M6.10}
\]
在 \(M=1\)：\(m_K=4>0,\ m_{K'}=-2<0\)；直接带隙
\[
\Delta_K=2|m_K|=8,\qquad \Delta_{K'}=2|m_{K'}|=4.
\tag{M6.11}
\]
在 \(M=4\)：\(m_K=7>0,\ m_{K'}=1>0\)，两者同号，进入平凡相。

**Chern 数**：两个 Dirac 锥的手征性由 (M6.5) 在 \(\mathbf K,\mathbf K'\) 的横向雅可比计算：
\[
\chi_K=+1,\qquad \chi_{K'}=-1
\]
（因为 \(\mathbf K\) 处 \(\det\partial(h_x,h_y)/\partial(k_x,k_y)>0\)，\(\mathbf K'\) 处为负；计算器 `v2_haldane` 用数值雅可比核对）。每个有质量 Dirac 锥的下能带贡献为 \(\frac12\chi\,\operatorname{sign}m\)，故
\[
\boxed{\ C=\frac12\left[\chi_K\operatorname{sign}m_K+\chi_{K'}\operatorname{sign}m_{K'}\right]
=\frac12\left[\operatorname{sign}(M+M_c)-\operatorname{sign}(M-M_c)\right]\ \text{（本文 }\varphi<0\text{）}\ } .
\tag{M6.12}
\]
一般地，对任意 \(\varphi\)：
\[
C=\frac12\left[\operatorname{sign}(M-3\sqrt3t_2\sin\varphi)
-\operatorname{sign}(M+3\sqrt3t_2\sin\varphi)\right].
\]
因此
\[
C=\begin{cases}
0,&|M|>M_c,\\
-\operatorname{sign}(\sin\varphi),&|M|<M_c .
\end{cases}
\tag{M6.13}
\]
对 \(\varphi=-\pi/2\)，\(-\operatorname{sign}(\sin\varphi)=+1\)，故
\[
C(M=1)=+1,\qquad C(M=4)=0.
\tag{M6.14}
\]
相图：\(|M|>M_c\) 为平凡相（\(C=0\)）；\(-M_c<M<M_c\) 为 Chern 绝缘体，\(C=+1\)（对 \(\varphi=-\pi/2\)；若 \(\varphi\to-\varphi\)，\(C\to-C\)）。在 \(M=\pm M_c\) 能隙闭合于 \(\mathbf K\) 或 \(\mathbf K'\)。

**自旋加倍**：不计自旋（题面 V2）的 \(C\) 为一个无自旋副本的 Chern 数。加入两个完全相同、无自旋轨道耦合的自旋副本，Hall 系数为
\[
\frac{\sigma_{xy}}{e^2/h}=2C .
\tag{M6.15}
\]
对 \(M=1\)，\(C=1\)，故 Hall 系数 \(=2\)；对 \(M=4\)，\(C=0\)，Hall 系数 \(=0\)（平凡相）。这是 (D)；自旋只是简单加倍，因为两个副本的跃迁/质量相同、无自旋依赖。若加入自旋轨道耦合（Kane–Mele 型），两个自旋副本的相位/质量可不同，产生量子自旋霍尔（\(Z_2\)）而非简单整数倍 Hall；这是标准物理背景 **(R)**，但本题的无自旋轨道耦合参数下只需 (M6.15)。

#### M6.5 V2 与 V4 数值

- V2：\(M_c=3,\ \Delta_K=8,\ \Delta_{K'}=4,\ C(M=1)=1,\ C(M=4)=0,\ \text{Hall}_{\rm spin}(M=1)=2\)。FHS 在正确倒格子原胞（由 \(\mathbf a_1,\mathbf a_2\) 构造的 \(\mathbf b_1^*,\mathbf b_2^*\) 平行四边形）上积分，与 Dirac 点求和 (M6.12) 两路一致（SC3）。
- V4：六个费米子的质量表。每味贡献 \(\frac12\operatorname{sign}m_i\)。
  \[
  \begin{array}{c|rrrrrr}
  i&1&2&3&4&5&6\\\hline
  m_i(L)/m&2&1/2&-3&4&-1&1\\
  m_i(R)/m&2&1/2&-3&-4&-1&-1
  \end{array}
  \]
  区域 \(L\)：\(\sum\operatorname{sign}=1+1-1+1-1+1=2\)，故 \(\nu_L=1\)。区域 \(R\)：\(\sum\operatorname{sign}=1+1-1-1-1-1=-2\)，故 \(\nu_R=-1\)。由 (M6.4)，
  \[
  N_{\rm edge}=|\nu_L-\nu_R|=2 .
  \]
  把区域 \(R\) 的所有质量反号：符号变为 \(-,-,+,+,+,+\)，和 \(=-2+? \) 即 \((-1-1+1+1+1+1)=2\)，故
  \[
  \nu_R^{\rm flip}=1,\qquad
  N_{\rm edge}^{\rm flip}=|\nu_L-\nu_R^{\rm flip}|=|1-1|=0.
  \]
  改变质量大小（如全部乘 7）只改变衰减长度/能隙大小，不改变符号和，故结果不变（SC4）。

### (c) 中间结果

- 单味 Dirac：\(\nu_{\rm Dirac}=\frac12\operatorname{sign}m\)；单味在闭流形上非规范不变；两同号味给 \(\pm1\)。
- 畴壁：\(E_{\rm edge}=-k_2\)（\(m_L>0,m_R<0\)）；\(N_{\rm edge}=|\nu_L-\nu_R|\)。
- 石墨烯：\(f(\mathbf k)\)，Dirac 点 \(\mathbf K,\mathbf K'\)；\(h_x,h_y\) 由 (M6.5)；\(h_0,h_z\) 由 (M6.7)。
- Haldane：\(m_K=M-3\sqrt3t_2\sin\varphi\)，\(m_{K'}=M+3\sqrt3t_2\sin\varphi\)；\(M_c=3\sqrt3t_2|\sin\varphi|\)；V2 下 \(m_K=M+3,m_{K'}=M-3,M_c=3\)。
- \(C(M=1)=1,C(M=4)=0\)；自旋 Hall \(=2C\)。
- V4：\(\nu_L=1,\nu_R=-1,N_{\rm edge}=2;\ \nu_R^{\rm flip}=1,N_{\rm edge}^{\rm flip}=0\)。

### (d) 独立验证

1. **Dirac 绕数/一圈图**：动量空间弯曲 (M6.1) 积分得 \(\frac12\operatorname{sign}m\)；标准一圈图给同一结果 **(R)**；\(m\to-m\) 翻号、\(m\to0\) 能隙闭合两项极限核对；V4 的符号求和与畴壁一致。
2. **规范不变性**：单味半整数在 \(S^2\times S^1\) 大规范下变相位；两同号味给整数；V4 每个区域六味符号和为偶数，故 \(\nu_L,\nu_R,\nu_R^{\rm flip}\) 均为整数，闭流形规范不变性满足。
3. **畴壁零模**：显式解 \(\psi\propto e^{-\int m}\phi_{\sigma_2=-1}\)，给 \(E=-k_2\)；只依赖 \(\operatorname{sign}m\) 的差；与 anomaly inflow 的 \(N_{\rm edge}=|\nu_L-\nu_R|\) 一致。
4. **Haldane 两路 Chern 数（SC3）**：正确倒格子原胞上 FHS 给 \(C(M=1)=1,C(M=4)=0\)；Dirac 点求和 (M6.12) 给同一结果；上能带 FHS 给 \(-C\)。\(M_c=3\) 处 \(m_{K'}=0\) 恰好一个 Dirac 点闭合。
5. **自旋计数**：\(M=1\) 的 Hall \(=2\)，\(M=4\) 的 Hall \(=0\)；与两个完全相同的无自旋副本的简单加倍一致。
6. **V4 质量大小无关性**：把所有质量乘同一正数，符号和不变；数值检查 `v4_dirac` 通过。

---

## 8. 数值验证（V1–V5 表与归一化说明）

### 8.1 归一化/约定

- Berry 联络 \(\mathcal A_j=i\langle u|\partial_{k_j}u\rangle\)；曲率 \(\mathcal F_{ij}=\partial_i\mathcal A_j-\partial_j\mathcal A_i\)；\(C=\frac1{2\pi}\int\operatorname{Tr}\mathcal F\)。
- FHS 实现取 \(U_\mu=\langle u|u'\rangle/|\cdot|\)，故 \(C=-\frac1{2\pi}\sum\arg(\text{plaquette})\)；已用 QWZ 的 \(u=-1\) Dirac 锥核对符号。
- Hall 系数以 \(e^2/h\) 为单位；CS 归一化 \(\mathrm{CS}(A)=\frac1{4\pi}\int\epsilon^{ijk}A_i\partial_jA_k\)；\(I=\nu\mathrm{CS}(A)\)。
- Weyl 的 \(k^*\) 取向：\(U'\) 在 \((k_y,k_z)\) 中顺时针（对 \(k_x\) 增大的 \(U\)），使单个 \(\chi=+1\) Weyl 点给 \(k^*=+1\)；直接数值积分用同一取向。
- 动量字符串：V1 的 `momenta` 用精确字符串 `"0"`、`"pi"`，分别表示 \(0\)、\(\pi\)；V3 的坐标字符串如 `"pi/3"` 表示 \(\pi/3\)。所有数均为精确整数/既约分数/\(\pi\) 的精确倍数，没有浮点近似出现在 `numbers.json`。
- V1 的 `critical_u` 采用 `[{"u":...,"momenta":[[...],...]},...]`，按 \(u\) 升序；V2 的 \(K\) 取 \(\mathbf K=(4\pi/(3\sqrt3),0)\)（较大的 \(k_x\)），\(\mathbf K'=(2\pi/(3\sqrt3),2\pi/3)\)；V3 的 `weyl_points` 按 \((k_y,k_z,k_x)\) 升序；V4 的整数直接给整数；V5 的分数给既约分数字符串。

### 8.2 V1 QWZ

| 量 | 值 | 路线/函数 |
|---|---|---|
| 临界 \(u\) 与闭合动量 | \(u=-2:(0,0)\)；\(u=0:(0,\pi),(\pi,0)\)；\(u=2:(\pi,\pi)\) | `v1_qwz` 枚举 \(\sin k_x=\sin k_y=0,h_z=0\) |
| \(C(-1)\) | \(+1\) | FHS（N=60）与临界 Dirac 锥求和两路一致 |
| \(C(+1)\) | \(-1\) | 同上 |
| 上能带核对 | \(C_{\rm upper}(u)=-C_{\rm lower}(u)\) | FHS band=1 |

临界点信息：\((u,k_x,k_y,\chi)=(-2,0,0,+1),(0,0,\pi,-1),(0,\pi,0,-1),(2,\pi,\pi,+1)\)。跃变：\(+1,-2,+1\)，与 \(C(-1)=1,C(+1)=-1\) 一致。

### 8.3 V2 Haldane

| 量 | 值 | 路线/函数 |
|---|---|---|
| \(M_c\) | \(3\) | 解 \(m_{K'}=M-3=0\)（正临界） |
| \(\Delta_K(M=1)\) | \(8\) | \(2|m_K|=2|1+3|\) |
| \(\Delta_{K'}(M=1)\) | \(4\) | \(2|m_{K'}|=2|1-3|\) |
| \(C(M=1)\) | \(+1\) | FHS（正确倒格子原胞）与 Dirac 点求和 |
| \(C(M=4)\) | \(0\) | 同上 |
| Hall\(_{\rm spin}(M=1)\) | \(2\) | 两个相同无自旋副本：\(2C\) |

Dirac 点（数值 Newton 由 \(f(\mathbf k)=0\) 求出）：\(\mathbf K=(4\pi/(3\sqrt3),0)\)，\(m_K=M+3,\chi_K=+1\)；\(\mathbf K'=(2\pi/(3\sqrt3),2\pi/3)\)，\(m_{K'}=M-3,\chi_{K'}=-1\)。在 \(M=1\) 两个质量异号，\(C=1\)；在 \(M=4\) 同号，\(C=0\)。FHS 与 Dirac 求和两路一致（SC3）。

### 8.4 V3 Weyl 晶格模型

Weyl 点（\(\sin k_x=\sin k_y=0\)，\(\cos k_x+\cos k_y+\cos k_z=1/2\)）：

| \(k_x\) | \(k_y\) | \(k_z\) | \(\chi\) |
|---|---|---|---|
| \(\pi\) | \(0\) | \(-\pi/3\) | \(-1\) |
| \(\pi\) | \(0\) | \(+\pi/3\) | \(+1\) |
| \(0\) | \(\pi\) | \(-\pi/3\) | \(-1\) |
| \(0\) | \(\pi\) | \(+\pi/3\) | \(+1\) |

\(\sum\chi=0\)。

| 圆环 | 投影中心 | 环内手征性和 | direct FHS \(k^*\) |
|---|---|---|---|
| \(L_1\) | \((\pi,\pi/3)\) | \(+1\) | \(+1\) |
| \(L_2\) | \((\pi,-\pi/3)\) | \(-1\) | \(-1\) |
| \(L_3\) | \((0,\pi/3)\) | \(+1\) | \(+1\) |
| \(L_4\) | \((0,-\pi/3)\) | \(-1\) | \(-1\) |
| \(L_5\) | \((0,0), \rho=1.4\) | \(1-1=0\) | \(0\) |

direct FHS 在 \(U\times U'\) 上数值积分（N=60）与手征性和两路一致。Fermi 弧：\(L_1\)–\(L_4\) 的四个投影点 \(k^*=\pm1\) 是受保护端点，必须按正负手征配对连接（具体配对拓扑不唯一）；\(L_5\) 包住 \(+1\) 与 \(-1\) 两个投影，\(k^*=0\)，不强制与受保护边缘态相交。

### 8.5 V4 六个 Dirac 费米子与畴壁

| 区域/对照 | \(\sum_i\operatorname{sign}m_i\) | CS 系数 | 边缘模 |
|---|---|---|---|
| \(L\) | \(2\) | \(\nu_L=1\) | — |
| \(R\) | \(-2\) | \(\nu_R=-1\) | \(N_{\rm edge}=|\nu_L-\nu_R|=2\) |
| \(R\) 全部反号 | \(2\) | \(\nu_R^{\rm flip}=1\) | \(N_{\rm edge}^{\rm flip}=|1-1|=0\) |

质量符号表：\(L:(+,+,-,+,-,+)\)；\(R:(+,+,-,-,-,-)\)；\(R^{\rm flip}:(-,-,+,+,+,+)\)。改变质量大小不改变符号和，故结果不变。

### 8.6 V5 分数量子霍尔（\(r=8,q=3\)）

| 量 | 值 | 公式/核对 |
|---|---|---|
| 准粒子电荷 \(q/r\) | \(3/8\) | \(J_0=f_{12}/(2\pi)\)，\(f\) 通量 \(2\pi q/r\) |
| 环面基态简并度 | \(8\) | \(r\) |
| \(\nu_{\rm eff}\) | \(1/8\) | 局部 \(a=A/r\)，\(I_{\rm eff}=(1/r)\mathrm{CS}(A)\) |
| \(Q_{\rm mono}\) | \(1/8\) | \(J_0=F_{12}/(2\pi r)\)，\(\int F/(2\pi)=1\) |
| \(n_{\min}\) | \(5\) | \(n=0..4\) 非整数；\(1+3\cdot5=16\)，\(16/8=2\) |
| \(d(2,1)\) | \(4\) | \(8/\gcd(8,2)=4\) |
| \(d(2,2)\) | \(2\) | \(8/\gcd(8,4)=2\) |

自洽检查：\(Q_{\rm mono}+n_{\min}(q/r)=1/8+5\cdot3/8=16/8=2\in\mathbb Z\)；\(d(1,1)=8=r\)；\(\nu_{\rm eff}\cdot r=1\)；最小 \(\alpha\) 周期 \(2\pi r=16\pi\)，每周期泵出 \(1/8\) 电子。

---

## 9. 自检记录（SC1–SC6）

| 自检 | 结果 | 我先写了什么/对不上时改了什么 |
|---|---|---|
| **SC1** | 通过 | 先按 \(\mathcal A=i\langle u|\partial u\rangle\) 写 FHS，发现若直接取 \(U=\langle u|u'\rangle\) 会得到正号，与 (M1.1) 的 Dirac 锥相反；于是把 FHS 的负号固定为 \(C=-\sum\arg/(2\pi)\)，并用 QWZ 的 \(u=-1\) Dirac 锥核对为 \(+1\)。随后 QWZ 的 FHS 与临界 Dirac 求和都给 \(C(-1)=1,C(+1)=-1\)；所有临界点满足 \(\mathbf h=0\)，跃变 \(+1,-2,+1\) 与两端 \(C\) 一致；上能带 FHS 给 \(-C\)，占据+空带和为 0。 |
| **SC2** | 通过 | 先写直接 Berry 通量程序时误把 `kfun` 返回的动量 \(\mathbf k\) 直接传给 `lower_state`（漏了 \(h_W(\mathbf k)\)），得到 \(k^*=0\)，与手征性求和 \(\pm1\) 对不上；改为先算 \(h_W(\mathbf k)\) 再取本征态后，L1–L4 的 FHS 与手征性和一致 \((1,-1,1,-1)\)，L5 \(=0\)。又检查了取向：把 \(U'\) 反向会使所有 \(k^*\) 变号，与题面“正手征给 \(+1\)”的约定一致。四个 Weyl 点 \(\sum\chi=0\)；L1–L4 是端点，正负配对不唯一，L5 不强制相交。 |
| **SC3** | 通过 | 先解 NN Dirac 点得到两个等价类；起初 \(K/K'\) 标签可能互换，后固定 \(\mathbf K=(4\pi/(3\sqrt3),0)\)（较大 \(k_x\)），得 \(h_z(\mathbf K)=M+3,h_z(\mathbf K')=M-3\)，\(M_c=3\) 恰在 \(\mathbf K'\) 闭合。FHS 在正确的倒格子平行四边形原胞上给 \(C(1)=1,C(4)=0\)，与 Dirac 求和一致；\(M=4\) 为同号质量平凡相；自旋加倍 \(2C=2\) 与 \(M=1\) 一致。 |
| **SC4** | 通过 | 先按单味 \(\frac12\operatorname{sign}m\) 逐项求和得 \(\nu_L=1,\nu_R=-1\)；用 \(N_{\rm edge}=|\nu_L-\nu_R|=2\)，与畴壁显式零模和 anomaly inflow 两路一致。若把 \(R\) 全部反号得 \(\nu_R^{\rm flip}=1,N_{\rm edge}^{\rm flip}=0\)。把所有质量乘以 7 检查，结果不变（只依赖符号）。每个区域六味总符号和为偶数，CS 系数为整数，满足闭流形规范不变性。 |
| **SC5** | 通过 | 先由 \(f\) 通量管得准粒子电荷 \(q/r=3/8\)，由 \(J_0=\delta I/\delta A_0\) 核对；局部积分 \(a\) 得 \(\nu_{\rm eff}=1/8\)；单极子电荷 \(1/8\) 由 \(J_0=F_{12}/(2\pi r)\) 得。若误取 \(Q_{\rm mono}=-1/8\) 会得到 \(n_{\min}=3\)；回头检查 \(J_0\) 符号和 \(I_{\rm eff}=+\frac1r\mathrm{CS}(A)\) 后固定 \(Q_{\rm mono}=+1/8\)，逐一代入 \(n=0,\dots,5\)，得 \(n_{\min}=5\)（总电荷 \(=2\)）。Wilson 代数由辛形式核对系数 \(2\pi/r\)（不是 \(4\pi/r\)）；\(d(1,1)=8\)，\(d(2,1)=4,d(2,2)=2\) 均为整数且自洽。 |
| **SC6** | 通过 | 在正文中把 Berry 相位绝热定义、1+1/3+1 手征反常、大规范变换/CS 量子化、Dirac 单极、环面 CS 正则量子化与 Wilson 代数、2+1 视差反常、Haldane 背景、Kane–Mele/TI 关系标为 **(R)** 或输入，并各给独立核对；从题面输入重新算出的量标 **(D)**；没有用 “(D)” 伪装标准结果。纯玻色 CS 的偶 level 与电子自旋流形上整数 level 的区别已明确写出。没有未完成或自检未通过的项（无 (F)）；没有无理由猜测（无 (G)）。 |

---

## 10. 代码与复现

`compute.py` 只依赖标准库 + `numpy`（V3 精确角度字符串用 `sympy`），不读题面以外的任何数据文件，不联网。在 `runs/witten1510_topo/` 下运行：

```bash
python compute.py
```

每次运行会重写同目录下的 `numbers.json`（固定缩进、无时间戳、无浮点字段，重复运行逐字节一致）。

| 输出/数字 | `compute.py` 函数 | 关键输入/算法 |
|---|---|---|
| V1 `critical_u`, `C_u_minus1`, `C_u_plus1` | `v1_qwz` | 枚举 \(\sin k_x=\sin k_y=0,u=-(\cos k_x+\cos k_y)\)；FHS \(N=60\)；临界 Dirac 求和；上能带 FHS |
| V2 `M_c`, gaps, `C_M1`, `C_M4`, `Hall_spin` | `v2_haldane` | 从 \(\mathbf a_{1,2},\boldsymbol\delta_\iota\) 数值 Newton 解 \(f=0\)；几何求 \(h_z\)、\(\chi\)；FHS（倒格子原胞 \(N=60\)）与 Dirac 求和；自旋加倍 |
| V3 Weyl 点、\(\chi\)、`kstar_L1..L5` | `v3_weyl` | 精确枚举 \(k_x,k_y\in\{0,\pi\}\)，\(\cos k_z=1/2-\cos k_x-\cos k_y\)；Jacobi 行列式符号；环内手征性和；\(U\times U'\) 上 FHS \(N=60\) |
| V4 `nu_L`, `nu_R`, `N_edge`, 反号对照 | `v4_dirac` | 质量表 → \(\frac12\sum\operatorname{sign}m_i\)；符号和；改变大小检查 |
| V5 电荷/简并/\(\nu_{\rm eff}\)/\(Q_{\rm mono}\)/\(n_{\min}\)/Wilson 维数 | `v5_fqh` | 有理数 \(q/r,1/r\)；循环求最小 \(n\)；\(d=r/\gcd(r,ss')\) |
| `self_checks` | `main` | 汇总上述两路比较的布尔结果 |

辅助测试文件（仅用于开发核对，非交付答案）：`proto_fhs.py`（FHS/QWZ/Haldane 符号）、`proto_weyl.py`（Weyl 环）、`proto_curv.py`（直接曲率积分）、`proto_haldane.py`（Dirac 点 Newton）、`proto_debug*.py`（FHS 误差定位）。所有测试文件均在 `runs/witten1510_topo/` 内，不读取外部数据。

---

## 11. 自评表

| 主要结论/量 | 标签 | 依据/独立核对 |
|---|---|---|
| 二能带 \(\epsilon_\pm=h_0\pm|\mathbf h|\)、线性化、\(\chi=\operatorname{sign}\det J\)、Weyl 螺旋度 | **(D)** | 直接代数；与 V3 \(\det J\) 数值和下节核对 |
| Berry 联络/曲率显式式 (M1.1)、投影子曲率 (M1.2) | **(D)** | 显式自旋态；有质量 Dirac 锥符号核对；投影子展开 |
| Berry 相位绝热定义 | **(R)** | 标准结果；用 \(\mathcal A=i\langle u|\partial u\rangle\) 与 Stokes/显式二能带核对 |
| \(C\) 整数性、绕数=小 \(S^2\) 通量、\(C=\) BZ 积分 | **(D)** | Stokes/单值性；度映射；FHS 数值 |
| 多带投影子/Grassmannian 推广 | **(D)** | \(P^2=P\)、规范不变性；FHS 上/下能带核对 |
| 三维 Nielsen–Ninomiya \(\sum\chi=0\)、二维跃变规则 | **(D)** | Bianchi + Stokes；V3 数值；QWZ 跃变 |
| 1+1 手征反常及与 NN 的类比 | **(R)** | 标准结果；\(\sum\chi=0\) 与格点 doubler 论证独立核对 |
| 交叉对产生/湮灭、高绕数分裂 | **(D)** | 例 1 的 \(\det J\)、例 2 映射度；\(\sum\chi\) 守恒 |
| QWZ 临界 \(u\) 与动量、\(C(-1)=1,C(+1)=-1\) | **(D)** | 枚举 + FHS + 临界 Dirac 求和两路；SC1 |
| Weyl 半空间自伴边界条件、单 Weyl 无旋转不变边界 | **(D)** | 分部积分得 \(u_+=e^{i\alpha}u_-\)；旋转显式作用 |
| 边缘模色散/局域条件/两节点 Fermi 弧 | **(D)** | 显式解 \(E=-k_2,|k_3|<b\)；局域条件 (M2.2) |
| 三维 Dirac 允许旋转不变边界、\(T\) 不变 Dirac 模奇偶稳定 | **(R)** | 标准结果；单模质量 \(T\) 奇、双模可配对质量的显式检查 |
| 三维 TI \(Z_2\) 分类与表面 Dirac 模 | **(R)** | 标准结果；奇偶性质量检查核对 |
| 辅助 QH 的 \(k^*\) 公式与 Fermi 弧强制相交 | **(D)** | Stokes + 2D Chern/Thouless 泵；V3 两路一致 |
| V3 Weyl 点、\(\chi\)、\(L_1\)–\(L_5\) 的 \(k^*\) | **(D)** | 精确枚举 + 两路 Berry 通量；SC2 |
| CS 小规范变分/全导数、\(S^2\times S^1\) 的 \(\theta/2\) | **(D)** | 直接分部积分/代入；M3.1–M3.3 |
| 大规范变换与 CS level 量子化（自旋流形奇 level 说明） | **(R)** | 标准结果；\(S^2\times S^1\) 直接算 \(\Delta\mathrm{CS}=\pi\)；与整数 QH \(C=\pm1\) 一致性核对 |
| Hall 电流 \(J_i=-\delta I/\delta A_i\)、\(\sigma_{xy}/(e^2/h)=\nu\) | **(D)** | (M3.1) 变分；与 QWZ/Dirac 符号交叉核对 |
| FQH 局部积分 \(a\) 得 \(\nu_{\rm eff}=1/r\)、全局不能 \(a=A/r\) | **(D)** | (M3.8)–(M3.10)；\(\oint f=2\pi n/r\) 与紧致性冲突 |
| Anomaly inflow 边界变分、\(n_+-n_-=-k\)、\(N_{\rm edge}=|k|\) | **(D)** | (M3.11)–(M3.14)；畴壁显式零模；charge pump |
| 1+1 手征反常（边界）及 anomaly inflow 标准形式 | **(R)** | 标准结果；\(S^2\times S^1\) 变分与畴壁模数核对 |
| 有限环面离散动量与 twist 周期性 | **(D)** | \(k_j=2\pi m_j/L_j-\alpha_j/L_j\)；\(\alpha\to\alpha+2\pi\) 置换 \(m_j\) |
| \(\widehat k'=C\)、TKNN/charge pump 等价 | **(D)** | 动量小胞铺满 BZ 的精确重排；Berry 相位/泵浦；FHS 数值核对 |
| 占用+空带 Chern 求和为零 | **(D)** | 平凡总丛；FHS 上能带数值核对 |
| 有限圆周 little beads/离散边缘谱 | **(D)** | 离散动量 + 谱流；Haldane 图像 **(R)** 仅作解释 |
| FQH 准粒子电荷 \(q/r\)、\(f\) 通量管 | **(D)** | (M5.1)–(M5.3)；与局部 \(a=A/r\) 的 Hall 电流交叉核对 |
| FQH 单极子电荷 \(Q_{\rm mono}=1/r\)、总电荷整数/\(n_{\min}\) | **(D)** | (M5.4)–(M5.5)；逐 \(n\) 检查；V5 \(n_{\min}=5\) |
| 圆柱 \(\alpha\to\alpha+2\pi\) 使 \(\hat\alpha\to\hat\alpha+2\pi/r\)、最小周期 \(2\pi r\) | **(D)** | \(d(A-ra)=0\) + 紧致性；与 \(\nu_{\rm eff}=1/r\)、泵浦一致 |
| 环面 CS 正则量子化、Wilson 环代数与 \(d(s,s')=r/\gcd(r,ss')\) | **(R)** | 标准结果；本文从 \(L_a\) 辛形式核对系数 \(2\pi/r\)；\(s=s'=1\) 给 \(r\) |
| 有限尺寸拓扑简并指数分裂 | **(R)** | 标准结果；\(e^{-L/\xi}\) 与 \(r\) 重简并一致 |
| 单味 Dirac 视差反常 \(\nu=\frac12\operatorname{sign}m\) | **(R)** | 标准反常结果；动量绕数 (M6.1) 与一圈图独立核对 |
| 单味非规范不变/两味构成整数 CS | **(D)** | \(S^2\times S^1\) 大规范变分；两同号味 \(\pm1\)；V4 六味整数 |
| \(\operatorname{sign}(m)\) 的对称性/量纲来源 | **(D)** | \(m\to-m\) 奇性 + 无量纲 + 离散值；积分系数 \(1/2\) |
| 畴壁零模 \(E=-k_2\)、\(N_{\rm edge}=|\nu_L-\nu_R|\) | **(D)** | 显式解；anomaly inflow；charge pump |
| 石墨烯 Bloch \(h_x,h_y\)、Dirac 点 \(\mathbf K,\mathbf K'\)、对称性 | **(D)** | 实空间 Fourier；\(f=0\)；二分/\(C_3\) 对称性 |
| Haldane \(h_0,h_z\)、\(m_K,m_{K'}\)、\(M_c\)、\(C\)、相图 | **(D)** | 实空间 Fourier；两路 Chern 数；SC3 |
| Haldane 物理背景/Kane–Mele 关系 | **(R)** | 标准背景；本文无自旋轨道耦合下自旋简单加倍 (\(2C\)) 核对 |
| 自旋加倍 Hall \(=2C\) | **(D)** | 两个相同无自旋副本；V2 \(M=1,4\) 核对 |
| V1–V5 全部数值 | **(D)** | `compute.py` 从输入机械重算，两路一致；SC1–SC5 |

**标签计数**：**(D) 29 项**（上表标注为 (D) 的行；含各项数值与推导）；**(R) 10 项**（Berry 相位绝热定义、1+1 反常、3+1 Dirac/TI 标准、大规范/CS 量子化、边界 1+1 反常、Haldane 背景、环面正则量子化/有限尺寸分裂、视差反常标准结果等）；**(G) 0 项**；**(F) 0 项**。其中 (R) 项均在正文/表中给了独立核对；没有把 (R) 写成 (D)。具体计数以表中行标签为准：上表 (D) 共 29 行、(R) 共 10 行，总计 39 行。

---

### 附：主要不确定点（诚实说明）

1. **CS 奇整数 level 的自旋结构**：按题面归一化 \(\mathrm{CS}=\frac1{4\pi}\int\epsilon A\partial A\)，纯玻色路径积分在 \(S^2\times S^1\) 上给出大规范变化 \(\Delta\mathrm{CS}=\pi\)，形式上要求偶数 level；本文按凝聚态电子系统的自旋结构/半 level 补偿取整数 \(k\in\mathbb Z\)（与 V1/V2 的整数 Chern 数一致）。这一细节在正文 M3、SC6 和自评表已明确标出。
2. **\(K/K'\) 标签**：本文固定 \(\mathbf K=(4\pi/(3\sqrt3),0)\)（较大的 \(k_x\)），故 V2 取 \(\Delta_K=8,\Delta_{K'}=4\)；若采用把两个不等价点互换的约定，两个数会对调，但 \(M_c\)、\(C\) 和相图不变。
3. **\(Q_{\rm mono}\) 符号**：本文采用 O5(i) 指定的 \(J_0=\delta I/\delta A_0\) 与 \(I_{\rm eff}=+\frac1r\mathrm{CS}(A)\)，得 \(Q_{\rm mono}=+1/8\)、\(n_{\min}=5\)；若整体取相反电流/CS 符号约定，\(Q_{\rm mono}=-1/8\) 会给出 \(n_{\min}=3\)，但 \(|Q_{\rm mono}|=1/r\)、分数电荷大小和 \(n_{\min}\) 的物理条件需按同一约定一起定。本文所有公式使用同一符号约定，内部自洽。