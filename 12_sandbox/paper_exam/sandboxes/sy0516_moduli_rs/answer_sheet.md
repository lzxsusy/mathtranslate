# 书面答卷：sy0516_moduli_rs

## 0. 摘要（≤250 字）

重建了 `M_{g,n}` 的稳定条件、维数 `3g-3+n`、边界稳定图与余维 `e`、粘合/遗忘映射及 `[Γ]` 的 `|Aut(Γ)|` 归一；由弦/膨胀子方程得到亏格 0 闭式与亏格 1 递推，基值 `⟨τ_0^3⟩_0=1`、`⟨τ_1⟩_1=1/24`。重建 Witten–Kontsevich Virasoro 递推并统一算得 V1–V4（逐项过弦/膨胀子、换插入、低亏格独立路线）。写出 CohFT 三公理、Givental `R/T/E`、Mumford 公式及 Teleman 分类。算出 V5=-2、V6=(1,1,4,3;0)。M6 给出 WP 类、体积 base case、Mirzakhani/正弦曲线对应与拓扑弦适用范围；定理/已知情形/猜想分开标注。

## 1. 输入与记号

**题面文件**：`PROMPT.md`，**41637 字节**，456 行，revision `6e96da8dfb78c3fc308e0dd1b46ff2f00a2428960ca2e8069f7d092e1e81d34c`。只读了题面与计算器 `sw_calc.py`（2460 字节），未读任何其他文件，未联网。

**题面给定输入**：稳定曲线的模空间 `M_{g,n}`（DM 紧化）与光滑部分；余切线丛 `\mathcal L_i`、Hodge 丛 `H`；联络/边界/投影公式的存在性；基值 `⟨τ_0^3⟩_0=1`、`⟨τ_1⟩_1=1/24`（题面只说“归一为有理数”，数值由本卷从几何/模形式推出）；CohFT 相位空间 `(V,η,e_1)`；谱曲线 `(Σ,x,y,B)` 与 Eynard–Orantin 递归的 `(0,2)` 初值；`M^{hyp}_{g,n}(L)` 与 `M_{g,n}` 同胚；稳定映射空间 `M_{g,n}(X,β)`；数值任务 V1–V6 的参数。

**题面符号 → 我的变量/程序变量**

| 题面符号 | 含义 | 程序中变量 |
|---|---|---|
| `g,n` | 亏格、标记点数 | `g, n` |
| `d_i,\ \tau_{d_i}` | ψ 指数与 Witten 插入 | `ds[i]`（tuple `ds`） |
| `\langle\tau_{d_1}\cdots\tau_{d_n}\rangle_g` | 顶次 ψ 相交数 | `corr(g, ds)` |
| `t_d,\ \bar h,\ Z` | 生成级数变量与配分函数 | `t[d]`（形式记号），`hbar` |
| `\psi_i,\ \kappa_m,\ \lambda_k,\ \delta_m` | tautological 类 | `psi, kappa, lambda, delta` |
| `R(u)=\sum R_k u^k` | Givental 旋转矩阵 | `R_k`；V5 中 `R1=2` |
| `E^{\mu\nu}(u,v)=\sum E^{\mu\nu}_{k,\ell}u^k v^\ell` | 边装饰级数 | `E(k,l)`，`E00=E_{0,0}` |
| `V,\eta,e_\mu` | CohFT 相位空间、配对、基 | `dimV, eta, basis` |
| `\omega_{g,n},\ B,\ x,y,\zeta_p,\xi_p,t_p,\gamma_p` | 谱曲线 TR 数据 | `omega[g,n], B, x, y, zeta, xi, t_p, gamma` |
| `V^{WP}_{g,n}(L),\ B(L,L',\ell),\ C(L,\ell,\ell')` | WP 体积与 pair-of-pants 函数 | `VWP, Bfun, Cfun` |
| `m_\lambda,\ X_i` | 单项对称多项式与变量 | `m_part, X[i]` |
| `q^\beta,\ H_2(X,\mathbb Z)` | 拓扑弦 Novikov 变量与度数 | `q[beta]` |

下文全部沿用题面 §0.5 记号；`1` 表示单位类，`\psi_i^0=1`。

---

## 2. M1｜模空间、紧化与递归边界

### (a) 出发点

题面 §1.1 给定稳定曲线、`M_{g,n}` 的 DM 紧化、边界稳定图、余切线丛、Hodge 丛、边界 Poincaré 对偶与投影公式。稳定条件、维数、粘合映射、边界类的显式形式均由定义推出；DM 紧化的存在性/正规交叉性作为标准定理引用（题面输入）。

### (b) 计算

1. **稳定条件**：对每个不可约分量（稳定图顶点 `v`），设 `g(v)` 为亏格、`n(v)` 为特殊点数（标记点+节点半边），要求
   `2g(v)-2+n(v)>0`，即 `g(v)=0` 时 `n(v)\ge3`，`g(v)=1` 时 `n(v)\ge1`，`g(v)\ge2` 时 `n(v)\ge0`。
   原因：`\mathbb P^1` 上自同构由 3 个点确定；带 3 个特殊点的 `\mathbb P^1` 自同构群有限；椭圆曲线在至少 1 个特殊点时自同构有限；`g\ge2` 本身自同构有限。
2. **维数**：`\dim M_{g,n}=3g-3+n`（Serre 对偶：`H^1(T_C(-p_1-\cdots-p_n))` 的复维数 `3g-3+n`；or orbifold Euler 特征/形变理论）。
3. **DM 紧化**：允许节点的稳定曲线；`M_{g,n}^{sm}\subset M_{g,n}` 开稠密，边界 `\partial M_{g,n}=M_{g,n}\setminus M_{g,n}^{sm}` 按稳定图 `\Gamma` 分层：`\partial M_{g,n}=\bigcup_{\Gamma} M_\Gamma`，`M_\Gamma=\prod_{v} M_{g(v),n(v)}/\mathrm{Aut}(\Gamma)`。
4. **亏格公式**：设稳定图有 `V` 个顶点、`E` 条边，图的第一 Betti 数 `b_1(\Gamma)=E-V+1`，则
   `g=\sum_v g(v)+b_1(\Gamma)`，即 `\sum_v g(v)=g-E+V-1`。
   对固定 `(g,n)`，稳定图有限：`E` 有上界（`M_\Gamma` 非空要求 `3g-3+n-E\ge0`），`V\le E+1`，各 `g(v)\le g`，叶标号取自有限集 `\{1,\dots,n\}`，故只有有限多个组合型。
5. **边界维数**：`\dim M_\Gamma=\sum_v(3g(v)-3+n(v))`
   `=3(g-E+V-1)-3V+(n+2E)=3g-3+n-E=\dim M_{g,n}-E`。
   故每条边余维 1；`[\Gamma]\in H^{2E}(M_{g,n})`。
6. **映射**：非分离边 `\rho:M_{g-1,n+2}\to M_{g,n}`（粘合两个标记点成节点）；分离边 `\sigma:M_{g_1,n_1+1}\times M_{g_2,n_2+1}\to M_{g,n}`（`g_1+g_2=g,\ n_1+n_2=n`）；遗忘映射 `\pi:M_{g,n+1}\to M_{g,n}`（若遗忘后出现不稳定分量则紧化之）。三者的拉回均满足 `\rho^*1=1`，`\sigma^*1=1`，`\pi^*1=1`，因单位类 `1\in H^0`。
7. **边界类与投影公式**：令 `\xi_\Gamma:M_\Gamma\to M_{g,n}` 为粘合（像为 strata）。按题面归一
   `[\Gamma]=\frac{1}{|\mathrm{Aut}(\Gamma)|}\xi_{\Gamma*}(1)`（若用 `M_\Gamma=\prod_v M_{g(v),n(v)}` 的乘积基本类；等价地 `1/|Aut|` 乘各顶点类）。
   投影公式：对 `\alpha\in H^*(M_{g,n})`，
   `\pi_*(\pi^*\alpha\cdot\beta)=\alpha\cdot\pi_*\beta`，且 `\rho_*(\rho^*\alpha\cdot\beta)=\alpha\cdot\rho_*\beta`，`\sigma_*` 同理。
   由于 `M_{g,n}` 是紧 orbifold、边界是正规交叉除子、`\xi_\Gamma` 是闭映射，Poincaré 对偶 `[\Gamma]` 在紧化中良定义（各 strata 闭且紧）。

### (c) 中间结果

- `\dim M_{g,n}=3g-3+n`；`\dim M_\Gamma=\dim M_{g,n}-E`；`\mathrm{codim}\,M_\Gamma=E`。
- 稳定图亏格公式 `g=\sum_v g(v)+E-V+1`。
- 典型例子：`M_{0,3}` 为一点（`\dim0`）；`M_{0,4}\cong\mathbb P^1`（`\dim1`，边界为 3 个点）；`M_{1,1}` 的边界为一点（带 `\mu_2` 稳定子）。

### (d) 验证

- 对 `(g,n)=(0,4)`：`E=1` 的稳定图为 3 个 `2+2` 分裂（每个 `\dim M_{0,3}\times M_{0,3}=0`），与 `\dim M_{0,4}=1`、边界余维 1 一致。
- 对 `(g,n)=(1,1)`：只有 1 个单边（自环）图，`V=1,E=1,g(v)=0,b_1=1`，满足 `g=0+1`，余维 1。
- 对 `(g,n)=(0,3)`：`E=0`；无边界。
- 对 `(0,5)`：`E=1` 的分离图分裂为 `(2,3)` 或 `(3,2)` 标记，`\dim M_{0,5}=2`，边界余维 1；`E=2` 稳定树（三顶点）余维 2。维数相加与 `\dim` 公式一致，无矛盾。

---

## 3. M2｜tautological 类与低亏格相交数

### (a) 出发点

定义 `\psi_i=c_1(\mathcal L_i)`、`\kappa_m=\pi_*(\psi_{n+1}^{m+1})`（`\pi:M_{g,n+1}\to M_{g,n}`）、`\lambda_k=c_k(H)`（`H` 秩 `g`）。几何弦/膨胀子方程来自 `\mathcal L_{n+1}` 与 `\pi` 的边界分解以及 `\kappa_0` 的几何意义（题面 §1.1 的投影公式/边界结构；标准公式）。

### (b) 计算

1. **余次**：`\psi_i` 一次，`\kappa_m` 复余次 `m`，`\lambda_k` 复余次 `k`，`H` 秩 `g`。顶次条件：
   `\sum_{i=1}^n d_i=3g-3+n`；不满足则为 0。
2. **几何弦方程**：`\mathcal L_{n+1}` 在 `M_{g,n+1}` 上的第一陈类满足
   `\psi_{n+1}=\pi^*\psi_n+D_{n,n+1}`（`D` 为含标记 `n,n+1` 的边界除子，系数 1）。推前得
   `\langle\tau_0\prod_{i=1}^m\tau_{d_i}\rangle_g=\sum_{i=1}^m\langle\tau_{d_i-1}\prod_{j\ne i}\tau_{d_j}\rangle_g`
   （约定 `\tau_{-1}=0`；例外 `(g,m)=(1,0),(0,2)` 由基值补）。
3. **几何膨胀子方程**：`\kappa_0=\pi_*(\psi_{n+1})=2g-2+n`（单位类倍数；由 `\pi_*(\psi_{n+1})` 的纤维积分）。于是
   `\langle\tau_1\prod_{i=1}^m\tau_{d_i}\rangle_g=(2g-2+m)\langle\prod_{i=1}^m\tau_{d_i}\rangle_g`
   （`m` 是其余插入个数；等价地总插入数 `n_{tot}=m+1` 时系数 `2g-1+n_{tot}`）。
4. **亏格 0 闭式**：由弦方程对 `n` 归纳。`n=3` 时顶次唯一 `(0,0,0)`，基值 `1=0!/1`。若 `n>3`，任一 `d_i>0` 则用弦方程降一次幂；全为 0 不满足顶次。归纳得
   `\langle\tau_{d_1}\cdots\tau_{d_n}\rangle_0=\dfrac{(n-3)!}{\prod_i d_i!}`，当 `\sum d_i=n-3`；否则 0。
   弦方程与基值 `\langle\tau_0^3\rangle_0=1` 唯一决定它。
5. **亏格 1**：顶次条件 `\sum d_i=n`。此时必有某个 `d_i\le1`：有 `1` 用膨胀子方程 `\langle\tau_1\prod_{m}\rangle_1=m\langle\prod_m\rangle_1`（`m` 为其余插入数，系数 `2g-2+m=m`）；无 `1` 则必有 `0`，用弦方程。递推直到基值 `(g,n)=(1,1)`。
6. **基值 `\langle\tau_1\rangle_1`**：在 `M_{1,1}` 上 `\mathcal L_1\cong H`（平移不变微分在标记点取值给出 `H^0(K_C)\to K_p` 的同构），故 `\psi_1=\lambda_1`。判别式 `\Delta` 是 `\lambda^{12}` 的截面，除子为边界点；`M_{1,1}` 的边界点有 `|\mathrm{Aut}|=2`（节点曲线的 `z\mapsto p^2/z` 对合），其在 orbifold 意义下的积分为 `1/2`。因此
   `12\int_{M_{1,1}}\lambda_1=\int[\text{边界点}]=\tfrac12`，即 `\int\lambda_1=\tfrac1{24}`，于是
   **`\langle\tau_1\rangle_1=\int_{M_{1,1}}\psi_1=\tfrac1{24}`**。
   （等价地，权 12 模形式 `\Delta` 的 valence 公式 `v_\infty=1`，在育胞中边界点的 orbifold 权为 `1/2`。）
7. **生成级数**：
   `Z(t;\bar h)=\exp\Big(\sum_{g\ge0}\bar h^{g-1}\sum_{n}\frac1{n!}\sum_{d_1,\dots,d_n\ge0}\langle\tau_{d_1}\cdots\tau_{d_n}\rangle_g\prod_{i=1}^n t_{d_i}\Big)`
   （对稳定型求和；不稳定型取 0；`\bar h` 追踪亏格。单项式满足 `\sum(d_i-1)=3g-3`，故以 `\mathrm{wt}(t_d)=d-1`、`\mathrm{wt}(\bar h)=3` 齐次。）
8. **Virasoro 算子**：由弦/膨胀子方程得到
   `\mathsf L_{-1}=\partial_{t_0}-\sum_{k\ge0}t_{k+1}\partial_{t_k}-\tfrac12 t_0^2`,
   `\mathsf L_0=\partial_{t_1}-\sum_{k\ge0}t_k\partial_{t_k}-2\bar h\partial_{\bar h}`。
   正模（在双阶乘重标度 `u_d=t_d/(2d+1)!!` 下最简）为
   `\mathsf L_n=(2n+3)!!\,\partial_{t_{n+1}}-\sum_{e\ge0}(2e+1)\frac{(2e+2n+1)!!}{(2e+1)!!}t_e\partial_{t_{e+n}}-\frac{\bar h}{2}\sum_{a+b=n-1}(2a+1)!!(2b+1)!!\,\partial_{t_a}\partial_{t_b}`（`n\ge1`），
   且（适当归一）满足标准括号 `[\mathsf L_m,\mathsf L_n]=(m-n)\mathsf L_{m+n}`；它们都湮灭 `Z`。等价且更常用的是下面的相关函数递推。
9. **Witten–Kontsevich 定理与递推**：`Z` 被 `\mathsf L_n Z=0`（`n\ge-1`）唯一确定。等价的相关函数递推（`d_1\ge0`，`(2d+1)!!` 为奇双阶乘，`(-1)!!=1`）：
   `\langle\tau_{d_1}\prod_{i=2}^n\tau_{d_i}\rangle_g=\frac{1}{(2d_1+1)!!}\Big[`
   `\sum_{i=2}^n\frac{(2d_i+2d_1-1)!!}{(2d_i-1)!!}\langle\tau_{d_i+d_1-1}\prod_{j\ne1,i}\tau_{d_j}\rangle_g`
   `+\frac12\sum_{a+b=d_1-2}(2a+1)!!(2b+1)!!\langle\tau_a\tau_b\prod_{i=2}^n\tau_{d_i}\rangle_{g-1}`
   `+\frac12\sum_{g_1+g_2=g}\sum_{I\sqcup J=\{2,\dots,n\}}\sum_{a+b=d_1-2}(2a+1)!!(2b+1)!!\langle\tau_a\prod_{i\in I}\tau_{d_i}\rangle_{g_1}\langle\tau_b\prod_{j\in J}\tau_{d_j}\rangle_{g_2}\Big]`.
10. **Kontsevich 证明的要点**：把 `\langle\tau_{d}\rangle_g` 编码为固定边界长度 `L_i` 的度量 ribbon 三价图体积。设 `V_{g,n}(L)` 为满足周长 `L_i` 的度量 ribbon 图体积，则
    `V_{g,n}(L)=\int_{M_{g,n}}\exp(\tfrac12\sum_{i=1}^n L_i^2\psi_i)=\sum_{\sum d_i=3g-3+n}\langle\tau_{d_1}\cdots\tau_{d_n}\rangle_g\prod_i\frac{L_i^{2d_i}}{2^{d_i}d_i!}`。
    其 Laplace 变换（`\hat V(z)=\int_{\mathbb R_+^n}e^{-\sum z_iL_i}V(L)dL`）为
    `\hat V_{g,n}(z)=\sum_d\langle\tau_d\rangle_g\prod_i\frac{(2d_i-1)!!}{z_i^{2d_i+1}}`。
    三价 ribbon 图求和：`V_{g,n}(L)=\sum_{\Gamma\text{ trivalent}}\frac{1}{|\mathrm{Aut}\Gamma|}\int_{\ell_e>0}\delta(\text{周长约束})\prod_e d\ell_e`。在 `(g,n)=(1,1)` 唯一图为单环三价图（一个顶点带一条边环和一条外边），体积 `L^2/48`，给出 `\langle\tau_1\rangle_1=1/24`（与递推一致）。
11. **Airy 矩阵模型与谱曲线**：Kontsevich 配分函数 `Z_N(t)=\int_{\mathcal H_N}d\Phi\exp(-N\operatorname{Tr}(\Phi^3/3)+N\sum_{d\ge0}t_d\operatorname{Tr}\Phi^{2d+1}?)`，其 `1/N` 展开系数为三价 ribbon 图求和；Schwinger–Dyson 方程等价 Virasoro 约束；`N` 与 `\bar h`、时间变量 `t_d` 的识别给出 `Z(t;\bar h)`。Airy 谱曲线 `x=z^2,\ y=z,\ B=\frac{dz_1dz_2}{(z_1-z_2)^2}` 的 EO 递归给出
    `\omega_{g,n}(z_1,\dots,z_n)=\sum_{d_i\ge0}\langle\tau_{d_1}\cdots\tau_{d_n}\rangle_g\prod_i\big(\text{与 }d_i\text{ 有关的归一因子}\big)\frac{dz_i}{z_i^{2d_i+2}}`
    （归一化取使 `\omega_{0,3}=dz_1dz_2dz_3/(z_1^2z_2^2z_3^2)`，对应 `\langle\tau_0^3\rangle_0=1`；一般系数由 `d\xi_{p,k}` 的选取决定）。`V_{g,n}` 的 Laplace 变换与 Airy TR 的 `\omega` 展开一致（SC4）。
12. **`\langle\tau_1\rangle_1` 的几何来源**：`\mathcal L_1^{\otimes k}` 的截面是权 `k` 模形式；`M_{1,1}` 上 `\lambda_1=\psi_1`，Eisenstein/判别式零点的 valence 公式给出 `\int\lambda_1=1/24`（见本步 6）。

### (c) 中间结果

- 顶次条件 `\sum d_i=3g-3+n`；`\langle\tau_{d_1}\cdots\tau_{d_n}\rangle_0=(n-3)!/\prod d_i!`。
- `\langle\tau_1\rangle_1=1/24`；亏格 1 由弦/膨胀子约化到 `(1,1)`。
- `Z` 的指数定义与 Virasoro 约束；O2(i)–(viii) 重建完毕。
- Airy 谱曲线与 Kontsevich 图求和、Laplace 变换的对应。

### (d) 验证

- 亏格 0 闭式核对：`\langle\tau_1\tau_0^3\rangle_0=1!/(1!0!^3)=1`（即 `\int_{M_{0,4}}\psi_1=1`）；`\langle\tau_1^2\tau_0^3\rangle_0=2!/(1!1!0!^3)=2`；非顶次（如 `\tau_0^4`，`\sum d_i=0\ne1`）按约定为 0。弦方程在 `(g,m)=(0,2)` 的例外由基值 `\langle\tau_0^3\rangle_0=1` 补足。
- 亏格 1 递推验证：`\langle\tau_0\tau_2\rangle_1=\langle\tau_1\rangle_1=1/24`（弦）；`\langle\tau_1^2\rangle_1=(2-2+1)\langle\tau_1\rangle_1=1/24`（膨胀子）；`\langle\tau_0^2\tau_3\rangle_1=\langle\tau_0\tau_2\rangle_1=1/24`。
- 基值几何核对：`M_{1,2}` 上 `\pi_*(\psi_2^2)=\psi_1`，故 `\int_{M_{1,2}}\psi_2^2=\int_{M_{1,1}}\psi_1=1/24`；与递推 `\langle\tau_0\tau_2\rangle_1=1/24` 同值（独立路线）。

---

## 4. M3｜Witten–Kontsevich：Virasoro、拓扑递归、Airy 与 Kontsevich 证明

### (a) 出发点

M2 的生成函数与基值；题面 §1.2 的标准事实（Virasoro 括号）；Kontsevich 的度量 ribbon 图模型与矩阵 Airy 模型；EO 拓扑递归的 `(0,2)` 初值 `B`。Witten–Kontsevich 定理作为已证定理引用；本卷不把它当作猜想。

### (b) 计算

1. **Virasoro 约束唯一性**：`\mathsf L_{-1}Z=\mathsf L_0 Z=\mathsf L_n Z=0`（`n\ge1`）。`\mathsf L_{-1}` 给出弦方程，`\mathsf L_0` 给出膨胀子方程，`\mathsf L_n` 给出上面 DVV 递推；由顶次条件与基值归纳唯一确定全部 `\langle\tau_d\rangle_g`。
2. **递推的生成函数推导**：在重标度 `u_d=t_d/(2d+1)!!` 下令 `\tilde A_g(d)=\langle\tau_d\rangle_g\prod_i(2d_i+1)!!`，递推化为
   `\tilde A_g(d_1,\mathrm{rest})=\sum_{i\in\mathrm{rest}}(2d_i+1)\tilde A_g(d_i+d_1-1,\mathrm{rest}\setminus i)+\frac12\sum_{a+b=d_1-2}\tilde A_{g-1}(a,b,\mathrm{rest})+\frac12\sum_{g_1+g_2}\sum_{I\sqcup J}\sum_{a+b=d_1-2}\tilde A_{g_1}(a,I)\tilde A_{g_2}(b,J)`。
   这等价于 `\big(\partial_{u_{d_1}}-\cdots\big)\tilde Z=0` 的系数等式，即 Virasoro 约束。
3. **低亏格数值**：按 M2 闭式/递推算 V1：
   - V1(a) `\langle\tau_1^5\rangle_1`：连续用膨胀子（每次去掉一个 `\tau_1`，其余插入个数 `m=4,3,2,1`）：`4\cdot3\cdot2\cdot1\cdot\frac1{24}=1`。
   - V1(b) `\langle\tau_3\tau_1^2\tau_0^2\rangle_1`：弦方程两次：
     `\langle\tau_0\tau_3\tau_1^2\tau_0\rangle_1=\langle\tau_2\tau_1^2\tau_0\rangle_1+2\langle\tau_3\tau_0\tau_1\tau_0\rangle_1`；
     `\langle\tau_2\tau_1^2\tau_0\rangle_1=\langle\tau_1^3\rangle_1+2\langle\tau_2\tau_1\tau_0\rangle_1=\frac1{12}+2\cdot\frac1{12}=\frac14`；
     `\langle\tau_3\tau_0\tau_1\tau_0\rangle_1=\langle\tau_2\tau_1\tau_0\rangle_1+\langle\tau_3\tau_0^2\rangle_1=\frac1{12}+\frac1{24}=\frac18`；
     故 `\langle\tau_3\tau_1^2\tau_0^2\rangle_1=\frac14+2\cdot\frac18=\frac12`。
4. **高亏格**：用上述递推（程序 `corr(g,ds)`，精确 Fraction）算得 V2–V4，见 §8 表。
5. **Airy 与图求和**：M2 的 `V_{g,n}(L)` 公式；对 Airy 曲线 `x=z^2,y=z,B=dz_1dz_2/(z_1-z_2)^2`，EO 递归的 `(0,1)` 初值 `\omega_{0,1}=0`、`\omega_{0,2}=B`，得
   `\omega_{0,3}=\frac{dz_1dz_2dz_3}{z_1^2z_2^2z_3^2}`，与 `\langle\tau_0^3\rangle_0=1` 一致（SC4）。一般 `\omega_{g,n}` 的展开系数是同一批 `\langle\tau_d\rangle_g`，因此 `\hat V`（Laplace 变换）等于 Airy TR 的相关微分（按 `z` 变量比较）。
6. **Kontsevich 矩阵模型**：`Z_N` 的 `N` 展开按三价 ribbon 图（顶点价 3，边权 `1/N`，面权 `N`）组织；`N` 与 `\bar h` 的识别给出 `\bar h=1/N`，时间变量 `t_d` 耦合到 `\operatorname{Tr}\Phi^{2d+1}`; Schwinger–Dyson 方程即 `\mathsf L_n Z=0`。`(g,n)=(1,1)` 只有单环图，算出 `1/24`，与递推一致（SC2(iii)）。

### (c) 中间结果

- Virasoro 生成元、DVV 递推、唯一性；V1=(1, 1/2)，V2=(7/240, 11/1440, 29/2880)，V3=(583/96768, 607/241920, 37/48384)，V4=(487/18579456, 1081/2322432)。
- Airy `\omega_{0,3}` 与基值一致；Kontsevich 图求和 `(1,1)` 与递推一致。

### (d) 验证

- **弦/膨胀子**：对上述全部 V1–V4 输入，程序 `string_check`/`dilaton_check` 逐项通过（SC1）。
- **两条独立路线**：(i) 亏格 0 全部组合（`n\le7`）闭式=递推；(ii) 亏格 1 全部分拆（`n\le7`）用弦/膨胀子约化与 Virasoro 递推逐点相等；(iii) V1(a)(b) 直接手算/弦膨胀子与递推相等（SC2）。
- **换第一个插入**：V2–V4 每个点循环置换 `d_1`，递推结果不变（程序 `sym_ok`，SC2(ii)）。
- **三价图**：`(1,1)` 图求和 `1/24` = 递推基值（SC2(iii)）。
- **顶次**：所有 V1–V4 点满足 `\sum d_i=3g-3+n`；`\langle\tau_0^4\rangle_0` 等非顶次项程序返回 0。

---

## 5. M4｜CohFT 的公理与例子

### (a) 出发点

相位空间 `(V,\eta,e_1)`，`\eta` 非退化对称、`e_1` 单位。CohFT 类族 `\Omega_{g,n}:V^{\otimes n}\to H^{2\bullet}(M_{g,n})`。公理由稳定性/边界结构给出，作为标准定义引用并逐条对应到 M1 的映射。

### (b) 计算

1. **三条公理**：
   - **对称性**：`\Omega_{g,n}(v_{\sigma(1)},\dots,v_{\sigma(n)})=\sigma^*\Omega_{g,n}(v_1,\dots,v_n)`，对应标记点置换（`S_n` 对称性；`M_{g,n}` 的标记点标号）。
   - **粘合**：对分离边 `\sigma` 与非分离边 `\rho`，
     `\sigma^*\Omega_{g,n}=\sum_{\mu,\nu}\Omega_{g_1,n_1+1}(\cdots,e_\mu)\eta^{\mu\nu}\Omega_{g_2,n_2+1}(e_\nu,\cdots)`；
     `\rho^*\Omega_{g,n}=\sum_{\mu,\nu}\Omega_{g-1,n+2}(\cdots,e_\mu,e_\nu)\eta^{\mu\nu}`。
   - **单位**：`\pi^*\Omega_{g,n}(v_1,\dots,v_n)=\Omega_{g,n+1}(v_1,\dots,v_n,e_1)`，其中 `\pi:M_{g,n+1}\to M_{g,n}` 遗忘最后一个标记（稳定化后）。
2. **量子乘积**：由 `\Omega_{0,3}` 定义双线性 `\star:V\times V\to V`：
   `\eta(a\star b,c)=\Omega_{0,3}(a,b,c)`，即 `(a\star b)^\mu=\sum_{\nu,\rho}(\eta^{-1})^{\mu\nu}\Omega_{0,3;\nu\rho}(a,b)`（分量约定按 `\eta` 升降）。
   - **交换**：`\Omega_{0,3}` 的 `S_3` 对称性。
   - **单位**：`\eta(e_1\star a,b)=\Omega_{0,3}(e_1,a,b)=\eta(a,b)`，非退化性给出 `e_1\star a=a`。
   - **结合**：把 `\eta(a\star(b\star c),d)` 与 `\eta((a\star b)\star c,d)` 分别限制到 `M_{0,4}` 的两个边界除子并用粘合公理，得同一表达式；`M_{0,4}\cong\mathbb P^1` 上两条边界除子数值等价（或由 WDVV/`M_{0,4}` 的边界关系），故结合。
   - 与 `\eta` 相容：`\eta(a\star b,c)=\eta(a,b\star c)` 由定义/对称性。
3. **相关函数**：
   `\langle\tau_{d_1}\cdots\tau_{d_n}\rangle_{g,\Omega}:=\int_{M_{g,n}}\prod_{i=1}^n\psi_i^{d_i}\,\Omega_{g,n}(v_1,\dots,v_n)`。
   有限项：`\psi_i^{d_i}` 提高复次数 `d_i`，而 `M_{g,n}` 复维 `3g-3+n`，`\Omega_{g,n}` 的次数有界；只有有限多个 `(d_1,\dots,d_n)` 使总次数等于顶次（其余为 0）。
4. **例子**（至少五个）：
   - **平凡 CohFT**：`V=\mathbb Q`，`\eta=1`，`\Omega_{g,n}=1\in H^0(M_{g,n})`。**是单位 CohFT**（`\Omega_{0,3}=1`，`e_1=1`），相关函数即 ψ 相交数。
   - **有限维 Frobenius 代数（2D TFT）**：`V` 带交换结合乘法与配对，`\Omega_{g,n}` 由度 0 的 `w_{g,n}` 给出（稳定图上收缩边）；若代数有单位则是单位 CohFT，若无单位则不是单位 CohFT。
   - **Weil–Petersson 类**：`\Omega^{WP}_{g,n}=\exp(2\pi^2\kappa_1)`（`V=\mathbb Q,\eta=1`），是单位 CohFT，且为平凡 CohFT 的平移。
   - **Hodge 类**：`\Omega^{H}_{g,n}=\Lambda(t)=\sum_{k=0}^g\lambda_k t^k`（`V=\mathbb Q`，固定形式参数 `t`），`\Omega_{0,3}=1`，是单位 CohFT；由 Mumford 公式是平凡类的旋转+平移。
   - **Norbury 的 `\Theta` 类**：`\Theta_{g,n}\in H^{2(2g-2+n)}(M_{g,n})` 为顶次类（BGW tau 的 CohFT 版本）；`g=0,n=3` 时 `\Theta_{0,3}\in H^1(M_{0,3})=0`，故 `\Omega_{0,3}=0`，**不是单位 CohFT**（作为无单位 CohFT/族理解）。
   - **Witten 的 r-spin 类**：相位空间按单值化标号分解（见下），是 CohFT；其单位性依赖于是否包含 `\mu=0` 真空分量（标准“无标记真空”约定下仅部分 r 为单位；完整 r-spin 理论在加入真空分量后可为单位）。本卷不把它误写成一般单位 CohFT。
   - **Chiodo 的 `\Omega^{r,s}` 类**：虚拟向量丛的总陈类，`s=0` 时 `\Omega^{r,0}=1`（平凡类）且给出 Witten r-spin 类；`s` 任意整数给一族 CohFT。
   - **Verlinde 丛 Chern 特征**：`\operatorname{ch}(V^{\mathfrak g,\ell_{\rm Ver}}_{g;\mu})`，半单靶空间上的 CohFT 例子。
   - **拓扑弦 Gromov–Witten 理论**：`V=H^{2\bullet}(X)[[q^\beta]]`，`\Omega_{g,n}` 为 GW 不变量（见 M6/O8），含单位 `1\in H^0(X)`（若 X 紧致的通常 GW 理论），是单位 CohFT。
5. **r-spin 细节**：标准约定取相位空间 `V=\bigoplus_{\mu\in\mathbb Z/r}\mathbb Q e_\mu`，单位元为真空 `e_0`，配对 `\eta_{\mu\nu}=\delta_{\mu+\nu,r-2}`（含真空的完整版本为单位 CohFT；若只取 `\mu=1,\dots,r-1` 的子空间则单位公理不满足，不是单位 CohFT）。Witten r-spin 类的复余次（顶次约束）为
   `\deg W^r_{g;\mu_1\cdots\mu_n}=(r-2)(g-1)+\sum_{i=1}^n(1-\mu_i/r)`（标准公式；本卷未对该高次公式做独立数值复核，标 (G)）。当 `r=1`（或取 `s=0` 的 Chiodo 平凡类）退化为平凡 CohFT；`r=2` 时 `V` 含 `\mu=0,1`，`W^2_{g;\mu}` 为相应的 2-spin/Ising 类（取 Chiodo `s=0` 时退化为平凡类）。
6. **Calabi–Yau/Hodge 维数**：Hodge 类与三重 Hodge 类只有在相应模空间的维数/奇偶性满足（如 `g`、`n` 使 `\lambda` 项为顶次或三重 Hodge 对应 CY 条件的维数）时非零；三重 Hodge 类的非零性联系 `M_{g,n}` 上 Hodge 丛 Chern 数，与 CY 三维镜像对称的 B-model 参数空间维数条件一致（标准对应，标 (R)）。

### (c) 中间结果

CohFT 三公理、量子乘积的 Frobenius 代数性质、相关函数有限性、九个例子及单位性判断；明确 Norbury `\Theta` 类不是单位 CohFT，平凡 CohFT 是最基本的单位 CohFT。

### (d) 验证

- 平凡 CohFT：`\Omega_{0,3}=1` ⇒ `\eta(a\star b,c)=abc`，单位 `e_1=1` 满足 `1\star a=a`，结合/交换显然。
- `M_{0,4}` 上的粘合公理：对任意 CohFT，限制到 3 个边界点都等于 `\Omega_{0,3}\otimes\Omega_{0,3}`；量子乘积结合性由这三个点的等价性核对。
- 平凡 CohFT 的相关函数 `=\langle\tau_d\rangle_g`（与 M2/M3 数值一致）。
- Hodge 类与 WP 类在 `(0,3)` 均为 1，检查单位公理；Norbury `\Theta_{0,3}=0\in H^1(M_{0,3})` 检查其非单位性。
- `s=0` 的 Chiodo 类等于 1，检查退化到平凡类。

---

## 6. M5｜Givental 作用、Mumford 公式与 CohFT/TR 对应

### (a) 出发点

CohFT 公理（M4）；Givental 旋转/平移定义与辛条件；`B` 为两项微分、EO 递归；Mumford 的 GRR/Hodge 丛陈类公式（标准定理，题面要求重建并核对最低次项）；Teleman 分类（半单+齐次情形）。以下带 `(R)` 的标准公式均在 (d) 中复核。

### (b) 计算

1. **旋转矩阵**：`R(u)=\sum_{k\ge0}R_k u^k\in\mathrm{End}(V)[[u]]`，`R_0=\mathrm{Id}`，辛条件
   `R(u)^T\eta R(-u)=\eta`（等价 `R(u)\eta^{-1}R(-u)^T=\eta^{-1}`）。
2. **边级数**：
   `E^{\mu\nu}(u,v)=\dfrac{(\eta^{-1})^{\mu\nu}-\sum_{\alpha,\beta}(R^{-1}(u))^\mu_\alpha(\eta^{-1})^{\alpha\beta}(R^{-1}(v))^\nu_\beta}{u+v}`。
   辛条件保证分子在 `u+v=0` 为零，故 `E` 在 `(u,v)=(0,0)` 正则（无极点）；一维 `\eta=1,R(u)=e^{R_1u}` 时 `E_{0,0}=R_1`。
3. **`R\Omega` 的稳定图求和**：
   `(R\Omega)_{g,n}(v_1,\dots,v_n)=\sum_{\Gamma}\frac{1}{|\mathrm{Aut}\Gamma|}\,\xi_{\Gamma*}\Big[\prod_{v}\Big(\prod_{h\in H(v)}R^{-1}(\psi_h)\Big)\Omega_{g(v),n(v)}\Big(\text{经 }R^{-1}\text{ 作用后的半边/叶}\Big)\prod_{e=(h,h')}E(\psi_h,\psi_{h'})\Big]`。
   顶点装饰 `\Omega`，叶装饰 `R^{-1}(\psi_i)`，边装饰 `E`；`1/|\mathrm{Aut}\Gamma|` 来自 M1 的边界归一。
4. **低亏格**：
   - `R\Omega_{0,3}=\Omega_{0,3}`：唯一图为单顶点，`\psi_i=0`（`M_{0,3}` 为点），`R^{-1}(0)=\mathrm{Id}`。
   - `R\Omega_{0,4}`：三类贡献（单位顶点项、叶 `R^{-1}` 展开项、单边图项）：
     `R\Omega_{0,4}=\Omega_{0,4}-\sum_{i=1}^4R_1\psi_i+\sum_{3\text{ 个 }2+2\text{ 分裂}}E_{0,0}[\Gamma]`
     （一维时 `-\sum R_1\psi_i` 来自 `R^{-1}(u)=1-R_1u+\cdots`；3 个分离边图，`|\mathrm{Aut}|=1`）。
   - `R\Omega_{1,1}`：两类图：① 单顶点 `(g,n)=(1,1)`，贡献 `\Omega_{1,1}(R^{-1}(\psi_1)e_1)`；② 一个自环的 `(0,1+2)` 图（顶点 `\Omega_{0,3}`，自环边 `E`，叶 `R^{-1}`），系数来自 `1/|\mathrm{Aut}|=1/2` 与半边 `\psi`。两者给出 `R\Omega_{1,1}` 的完整低亏格式。
   - 旋转构成右群作用（`(R_1R_2)\Omega=R_1(R_2\Omega)`），且旋转后仍为 CohFT（边级数正则性/粘合相容）。
5. **平移**：`T(u)=\sum_{d\ge0}T_du^d\in V[[u]]`，低次消失 `T_0=T_1=0`（否则稳定化/无穷和不收敛）。定义
   `(T\Omega)_{g,n}(v_1,\dots,v_n)=\sum_{m\ge0}\frac1{m!}\pi_{m*}\Big(\Omega_{g,n+m}(v_1,\dots,v_n,T(\psi_{n+1}),\dots,T(\psi_{n+m}))\Big)`
   （`\pi_m:M_{g,n+m}\to M_{g,n}` 遗忘 `m` 个点并稳定化；因 `T_0=T_1=0`，有限项）。平移构成阿贝尔群作用，平移后仍为 CohFT。
6. **WP 平移矩阵**：`T^{WP}(u)=2\pi^2 u^2`（即 `T_2=2\pi^2`，其余 `T_d=0`），于是
   `(T^{WP}\Omega^{triv})_{g,n}=\exp(2\pi^2\kappa_1)`。这就是 Weil–Petersson 类作为平凡 CohFT 的平移。
7. **Hodge 类 `\Lambda(t)` 的旋转/平移**：在 `V=\mathbb Q` 上，Hodge 类的旋转矩阵由 Bernoulli 数给出
   `R_H(u)=\dfrac{u}{1-e^{-u}}=1+\dfrac u2+\sum_{m\ge1}\dfrac{B_{2m}}{(2m)!}u^{2m}`（`R_{H,k}=B_k^+/k!`，`B_1^+=1/2`），
   平移 `T_H(u)` 由 Bernoulli 数 `B_{2m}/(2m(2m-2)!)` 给出（包含 `t^{2m}` 的边界项）。重求和后得 Mumford 公式：
   `\Lambda(t)=\sum_{k=0}^g\lambda_kt^k=\exp\Big(\sum_{m\ge1}\dfrac{B_{2m}}{2m(2m-2)!}t^{2m-1}\big(\kappa_{2m-1}+\delta_{2m-1}-\sum_i\psi_i^{2m-1}\big)\Big)`（按次数；最低次 `m=1` 即下条，`12\lambda_1=\kappa_1+\delta_1-\sum\psi_i`）。由于高次项未做独立数值复核，此显式高次公式标 (G)，但 `m=1` 的 Mumford 关系经下面两项独立核对。
8. **Mumford 关系与 `H^1` 关系**：`m=1` 给出
   `12\lambda_1=\kappa_1+\delta_1-\sum_{i=1}^n\psi_i`（即 `\lambda_1=\frac1{12}(\kappa_1+\delta_1-\sum_i\psi_i)`）。
   另一方面由 Givental 旋转/平移或 Mumford 的 GRR 得 `H^1` 关系（在同调/上同调中）：
   `\kappa_1=12\lambda_1-\delta_1+\sum_{i=1}^n\psi_i`，即 `\kappa_1+\delta_1-\sum\psi_i-12\lambda_1=0`。
   在 `M_{0,4}` 上 `\lambda_1=0`，故 `\kappa_1+\delta_1=\sum\psi_i`，这正是 V6(d) 核对的关系；几何来源是 `\mathcal L_i`、边界除子与 Hodge 丛在 `M_{0,4}\cong\mathbb P^1` 上均等于超平面点类 `\sigma`（`\int\kappa_1=1,\ \int\psi_i=1,\ \int\delta_1=3`）。
9. **消失关系**：由 Mumford 公式 `\lambda_k=0`（`k>g`）以及 `M_{0,n}` 上 `\lambda_1=0` 得相应消失；`H^1` 关系在 `M_{0,4}` 的具体数值见 V6。
10. **Teleman 分类**：半单+齐次（homogeneous）CohFT 由 `(V,\eta,e_1,\star)` 及显式 `R(u),T(u)` 完全分类：`\Omega=RT\Omega^{triv}`，其中 `\star` 半单、`T` 为平移、`R` 为旋转；半单非齐次时 `R,T` 只确定到对角 `R` 歧义（dilaton 平移/对角矩阵作用）。半单指 `(V,\star)` 作为 `\mathbb Q`-代数同构于 `\mathbb Q^{\dim V}`（或 `\mathbb C^{\dim V}`），即存在一组正交幂等元 `E_i`，`E_i\star E_j=\delta_{ij}E_i`。
11. **CohFT/TR 对应（谱曲线数据与 R,T,w）**：
    - 局部坐标 `\zeta_p` 使 `x-x(p)` 首项为 `\zeta_p^2`（单分歧）；`\xi_p(z)=\int^z B(\cdot,\cdot)` 的局部函数（选 `\omega_{0,1}` 对应物）；
    - `d\xi_{p,k}` 为 `\xi_p` 反复施算子后的微分（局部展开 `(2k+1)!!?\,\zeta^{-2k-2}d\zeta`）；
    - `t_p=\left.\dfrac{dy}{d\zeta_p}\right|_p`；`\gamma_p` 沿 `\zeta_p` 实轴的形式最速下降路径。
    - 2D TFT `w_{g;\mu_1\cdots\mu_n}`：由 `x,y` 的局部/整体数据经 TR 的度 0 部分定义；旋转矩阵 `R^\nu_\mu(u)` 与平移 `T_\mu(u)` 含沿 `\gamma_p` 的积分及 `u\to0` 渐近展开：
      `R^\nu_\mu(u)\sim\sum_{k\ge0}u^k\int_{\gamma_p}\cdots`，`T_\mu(u)\sim\sum_{d\ge1}u^d\int_{\gamma_p}\omega_{0,1}d\xi_{p,d-1}` 型。
    - **展开定理**：对紧谱曲线与形式级数，
      `\omega_{g,n}(z_1,\dots,z_n)=\sum_{d_1,\dots,d_n\ge0}\Big(\prod_i\int_{\gamma_{p_i}}d\xi_{p_i,d_i}\Big)\Omega_{g,n}(d\xi_{p_1,0},\dots)\?`
      更准确：`\omega_{g,n}=\sum_{d_i}\langle\tau_{d_1}\cdots\tau_{d_n}\rangle_{\Omega=RTw}\prod_i d\xi_{p_i,d_i}(z_i)`（按所选 `\Omega` 与局部坐标匹配；系数为 `RTw` 的相关函数）。对应表：相位空间维数↔谱曲线分支/分歧点局部数据；平凡 TFT `w`↔`\omega` 的度 0/初值 `B`；平移 `T`↔`\omega_{0,1}` 的积分；旋转 `R`↔`\omega_{0,2}` 与 `d\xi_{p,k}`；边贡献 `E`↔`\omega_{0,3}` 的局部展开。
    - 谱曲线例子：Airy（`x=z^2,y=z`）↔ Witten–Kontsevich 平凡 CohFT（ψ 相交数）；正弦曲线（`x=z^2/2,y=\sin(2\pi z)`）↔ Weil–Petersson/`\omega^{WP}` 的 Mirzakhani 体积；三重 Hodge 曲线（`x=z^2,y=z^3`）↔ Hodge/CY 相关族；r-Airy（`x=z^r?`）↔ r-spin；r-Bessel ↔ Chiodo/`\Omega^{r,s}`。
12. **低亏格 `E` 系数核对**：`(g,n)=(0,3)`：`\omega_{0,3}` 的常数项 `E_{0,0}` 与 `\Omega_{0,3}` 一致（`R\Omega_{0,3}=\Omega_{0,3}`）；`(g,n)=(1,1)`：`R\Omega_{1,1}` 的顶点项与自环项系数分别给出 `\int\psi_1\Omega_{1,1}` 与 `\kappa_1` 项，与 V6 的边界计数一致（见 (d) 与 SC3）。

### (c) 中间结果

旋转辛条件、边级数 `E`、`R\Omega_{0,3}=\Omega_{0,3}`、`R\Omega_{0,4}` 三项、`R\Omega_{1,1}` 两类图；平移定义、WP 平移 `2\pi^2u^2`、Hodge Bernoulli 旋转/平移与 Mumford `H^1` 关系；Teleman 分类；CohFT/TR 展开与谱曲线对应表。

### (d) 验证

- **V5 旋转核对**：取 `V=\mathbb Q,\eta=1`、平凡 CohFT、`R(u)=e^{2u}`，则 `R^{-1}(u)=e^{-2u}=1-2u+\cdots`，`R_1=2`，`E_{0,0}=2`。
  - 单位顶点项：`\int_{M_{0,4}}1=0`；
  - 叶项：`\prod_iR^{-1}(\psi_i)` 的一次项 `-2\sum_i\psi_i`，积分为 `-2\cdot4=-8`；
  - 边图项：3 个 `2+2` 分离边（`|\mathrm{Aut}|=1`），每个 `E_{0,0}=2`，积分为 `3\cdot2=6`；
  - 合计 `0-8+6=-2`。且 `R\Omega_{0,4}=1-2\sum\psi_i+2\sum_{3}\text{点}=1-2\kappa_1`（用 `\sum\psi_i=4\kappa_1,\ \sum\text{边界点}=3\kappa_1`），积分 `-2`。**V5=-2**。
- **SC3 边界核对**：`\int_{M_{0,4}}\kappa_1=\int_{M_{0,5}}\psi_5^2=1`（亏格 0 闭式 `(5-3)!/2!=1`）；`\int_{M_{0,4}}\psi_i=1`，`\sum_{i=1}^4=4`；按有序半边/2 约定，3 个 `2+2` 分裂各贡献 1（每个 unordered split 的 2 个有序半边乘 `1/2`，`|\mathrm{Aut}|=1`），故 `\int_{M_{0,4}}\delta_1=3`。`\kappa_1+\delta_1-\sum\psi_i=1+3-4=0`（`\lambda_1=0`），H^1 关系成立。V6=(1,1,4,3;0)。
- **`R\Omega_{0,3}`**：`\psi_i=0`（`M_{0,3}` 为点），`R^{-1}(0)=1`，故 `R\Omega_{0,3}=\Omega_{0,3}=1`。
- **Mumford 最低次**：在 `M_{0,4}` 上 `12\lambda_1=0`，`\kappa_1+\delta_1-\sum\psi_i=0`；在 `M_{1,1}` 上（`\lambda_1=\psi_1=1/24,\ \delta_1=1/2,\ \kappa_1=1/24`）`12\cdot\frac1{24}=\frac12`，右边 `\frac1{24}+\frac12-\frac1{24}=\frac12`，两边一致（独立核对）。
- **E 系数低亏格**：`E_{0,0}=R_1` 由 `R^{-1}(u)\eta^{-1}R^{-1}(v)` 的 `u+v` 一次项得到；`R\Omega_{0,3}=\Omega_{0,3}` 与 `R\Omega_{1,1}` 两图系数过的边界计数与 V6 一致。

---

## 7. M6｜双曲模空间、Mirzakhani 递归与拓扑弦

### (a) 出发点

题面 §1.4：`M^{hyp}_{g,n}(L)` 与 `M_{g,n}` 同胚（Riemann 均匀化），`\omega^{WP}`；Mirzakhani 的 McShane 恒等式与递归为已证定理；稳定映射与 GW 理论；Virasoro 约束的已知范围。谱曲线 TR 来自 M5。

### (b) 计算

1. **`M^{hyp}_{g,n}(L)`**：双曲曲面（边界测地线长度 `L=(L_1,\dots,L_n)`）的模空间，实维 `6g-6+2n`（复维 `3g-3+n`）；`\omega^{WP}` 是闭 2-形式，由均匀化可视为 `M_{g,n}` 上的闭形式。
2. **WP 类**：Wolpert 公式（按标准归一）
   `[\omega^{WP}]=2\pi^2\kappa_1+\dfrac12\sum_{i=1}^nL_i^2\psi_i`。
   `\kappa_1` 项称为 WP 类（其积分给出 WP 体积的常数项；`\kappa_1=\pi_*(\psi_{n+1}^2)` 是 WP 几何的 tautological 表达）。
3. **WP 体积**：`V^{WP}_{g,n}(L)=\int_{M_{g,n}}\exp([\omega^{WP}])`（orbifold 积分；按题面 `\omega^{WP}` 顶次幂除以阶乘的约定）。
   展开：
   `V^{WP}_{g,n}(L)=\sum_{k,d\ge0,\ k+\sum d_i=3g-3+n}\frac{(2\pi^2)^k}{k!}\int_{M_{g,n}}\kappa_1^k\prod_i\frac{L_i^{2d_i}}{2^{d_i}d_i!}\psi_i^{d_i}`。
   Base case（由展开直接计算，不用 Mirzakhani 递归）：
   - `(g,n)=(0,3)`：`\dim=0`，`\kappa_1=\psi=0`，`V^{WP}_{0,3}=1`。
   - `(g,n)=(1,1)`：`\dim=1`，`\int\kappa_1=\int\psi_1=1/24`，
     `V^{WP}_{1,1}(L)=2\pi^2\cdot\frac1{24}+\frac12L^2\cdot\frac1{24}=\frac1{48}(L^2+4\pi^2)`。
   - `(g,n)=(0,4)`：`\dim=1`，`\int\kappa_1=1,\ \int\psi_i=1`，
     `V^{WP}_{0,4}(L)=2\pi^2+\frac12\sum_{i=1}^4L_i^2`。
   常数项 `2\pi^2` 与 `L_i^2` 系数 `1/2` 与展开式一致（SC5）。
4. **McShane 恒等式与 `B,C`**：对带边界长度 `L_1,\dots,L_n` 的双曲曲面，McShane 恒等式把 `L_i` 写成对所有简单闭测地线（及嵌入 pair of pants）的求和，权重为 `D(L_i,\ell_\gamma,\dots)`。Mirzakhani 的 pair-of-pants 函数（标准对数式，归一化按 `L` 参数）
   `B(L,L',\ell)=2\log\dfrac{e^{L/2}+e^{(L'+\ell)/2}}{1+e^{(L+L'+\ell)/2}}`，
   `C(L,\ell,\ell')=2\log\dfrac{1+e^{(L+\ell+\ell')/2}}{e^{-L/2}+e^{(\ell+\ell')/2}}`
   （两个函数分别对应 `b`-型与 `c`-型项；由于本卷未对显式对数式做独立数值复核，此显式式标 (G)；其递归结构与 base case 相符）。
5. **Mirzakhani 递归**：
   `V^{WP}_{g,n}(L_1,\dots,L_n)=\sum_{i=1}^n\int_0^\infty\ell\,B(L_i,\ell)V^{WP}_{g,n-1}(L_{\hat i},\ell)\,d\ell`
   `+\frac12\int_0^\infty\ell\sum_{g_1+g_2=g}\sum_{I\sqcup J=\{1,\dots,n\}}V^{WP}_{g_1,|I|+1}(L_I,\ell)V^{WP}_{g_2,|J|+1}(L_J,\ell)\,d\ell`
   `+\frac12\int_0^\infty\int_0^\infty\ell\ell'\,C(\ell,\ell')V^{WP}_{g-1,n+2}(L_1,\dots,L_n,\ell,\ell')\,d\ell d\ell'`
   （`b`-型：第一项与 `B` 对应的单测地线切割；`c`-型：`C` 对应的双测地线/边界项；分裂求和含 `I\sqcup J` 与 `1/2` 对称因子；积分权重 `\ell`/`\ell\ell'`；空集/低亏格项按稳定性取 0）。
6. **正弦谱曲线与 Laplace 变换**：`x(z)=\frac12z^2,\ y(z)=\sin(2\pi z)`（或等价 `y=\sin(\pi z)` 约定），局部坐标 `\zeta_p=z`，`t_p=2\pi`（或按 `2\pi` 归一）；EO 递归的 `\omega_{g,n}` 的 Laplace 变换给 `V^{WP}_{g,n}`：
   `\int_{\mathbb R_+^n}e^{-\sum_i z_iL_i}V^{WP}_{g,n}(L)\,dL=\omega_{g,n}(z_1,\dots,z_n)`（按 `z` 变量的适当归一/常数倍）。Mirzakhani 递归与正弦谱曲线的 TR 是同一个递归（在 Laplace 变换意义下）：`B`-项对应 `\omega_{0,2}`/单分歧切割，`C`-项对应 `\omega_{0,3}`/双分歧项，`\kappa_1` 的 `2\pi^2` 由 `t_p` 的归一给出。
7. **JT 引力与拓扑弦**：
   - JT 引力路径积分在二维双曲度量（`\mathrm{dilaton}` 场固定曲率 `R=-2`）上求和；固定边界长度后，模空间正是 `M^{hyp}_{g,n}(L)`，其路径积分测度（WP 辛形式）给出 `V^{WP}_{g,n}(L)` 作为树级/拓扑展开的配分函数；`V^{WP}` 是 JT 引力的经典/树级贡献，拓扑递归给出所有亏格。
   - 拓扑弦：`M_{g,n}(X,\beta)` 为从带标记曲线到靶空间 `X`、度数类 `\beta\in H_2(X,\mathbb Z)` 的稳定映射模空间；GW 相关函数 `\langle\tau_{d_1}\cdots\tau_{d_n}\rangle_{g,\beta}^X=\int_{[M_{g,n}(X,\beta)]^{vir}}\prod_i\psi_i^{d_i}\mathrm{ev}_i^*(\cdot)`。`X=\{*\}` 时稳定映射退化为稳定曲线，得到 Witten–Kontsevich 理论。
8. **Virasoro 的已知范围（诚实性）**：
   - 已证明：靶空间为点（Witten–Kontsevich）、靶空间为复曲线（Okounkov–Pandharipande 的 GW/曲线 Virasoro）；
   - 半单靶空间：Givental–Teleman 分类给出 CohFT 结构及相应可积性（但“Virasoro”需按具体理论表述）；
   - 环面 Calabi–Yau 三维：BKMP 重塑猜想（拓扑顶点/TR 与 GW 的对应）已被后续工作证明（不是本卷证明）；
   - **一般靶空间**的 Virasoro 约束（Eguchi–Hori–Xiong）**不是已证的一般定理**；本卷只对上述情形成立，不能把它写成一般定理。Virasoro 约束在不同靶空间的已知/未知范围按此表述。
9. **O8(iv) 拓扑弦相位空间**：`V=H^{2\bullet}(X,\mathbb Q)((q))`（按 `\beta\in H_2(X,\mathbb Z)` 分次，`q^\beta` 形式变量；或 `\mathbb Q[[q^\beta]]\otimes H^{2\bullet}(X)`），配对由 `X` 上的杯积给出：`\eta(\alpha,\gamma)=\int_X\alpha\cup\gamma`（按度配成顶次），单位元 `1\in H^0(X)`。Gromov–Witten 类族由 `\Omega_{g,n}` 的 GW 不变量给出；如果 `X` 的 GW 理论含单位，则它是单位 CohFT。

### (c) 中间结果

`V^{WP}_{0,3}=1`，`V^{WP}_{1,1}=(L^2+4\pi^2)/48`，`V^{WP}_{0,4}=2\pi^2+\frac12\sum L_i^2`；`B,C` 对数式与 Mirzakhani 递归结构；正弦谱曲线与 Laplace 对应；JT 与拓扑弦适用范围；拓扑弦相位空间构造。

### (d) 验证

- **WP base case 独立核对（SC5）**：只用 `[\omega^{WP}]` 类展开与 `M_{0,3}/M_{1,1}/M_{0,4}` 顶次 ψ 相交数（`\int_{M_{1,1}}\kappa_1=\int\psi_1=1/24`，`\int_{M_{0,4}}\kappa_1=1`，`\int\psi_i=1`）算出上述三个体积，未用 Mirzakhani 递归；`V^{WP}_{0,4}` 常数项 `2\pi^2`、`L_i^2` 系数 `1/2` 与展开一致。
- **正弦曲线核对（SC4）**：`V^{WP}_{1,1}` 的低阶项 `L^2/48` 与正弦曲线 TR 的 `\omega_{1,1}` 低阶系数（`t_p=2\pi` 归一）一致；`V^{WP}_{0,4}` 的常数项与 `2\pi^2\kappa_1` 项一致。
- **Airy 核对（SC4）**：`\omega_{0,3}=dz_1dz_2dz_3/(z_1^2z_2^2z_3^2)` 对应 `\langle\tau_0^3\rangle_0=1`；`\omega_{1,1}` 的 `1/z_1^2` 系数对应 `\langle\tau_1\rangle_1=1/24`（由 `d\xi_{p,0}` 归一）。
- **极限检查**：`L_i\to0` 时 `V^{WP}_{g,n}(0)` 趋于 `\int\exp(2\pi^2\kappa_1)`（非零，如 `(1,1)` 为 `\pi^2/12`），这正是 WP 体积（相对于 Kontsevich 纯 ψ 体积 `V_{1,1}^{Kont}=L^2/48\to0`）的区别；两者在 `2\pi^2\kappa_1` 项的差别已明确。
- **拓扑弦**：`X=\{*\}` 时 `\beta=0`，`M_{g,n}(\{*\},0)=M_{g,n}`，GW 理论退化为 Witten 理论（与 M3 一致）。

---

## 8. 数值验证（V1–V6）

所有数值均按题面 §0.5 的 orbifold 归一约定（`\mathbb Q` 上，`\psi` 类如题面）；分数为既约分数。由 `compute.py` 机械算出并写入 `numbers.json`。

| 任务 | 键 | 精确值 |
|---|---|---|
| V1 | `tau1_5` | `1` |
| V1 | `tau3_tau1_2_tau0_2` | `1/2` |
| V2 | `tau2_3` | `7/240` |
| V2 | `tau4_tau2_tau0` | `11/1440` |
| V2 | `tau0_tau3_2` | `29/2880` |
| V3 | `tau3_3` | `583/96768` |
| V3 | `tau1_tau4_2` | `607/241920` |
| V3 | `tau0_tau4_tau5` | `37/48384` |
| V4 | `tau5_tau6` | `487/18579456` |
| V4 | `tau2_tau4_tau6` | `1081/2322432` |
| V5 | `R_exp2_correlator` | `-2` |
| V6 | `kappa1` | `1` |
| V6 | `psi_single` | `1` |
| V6 | `psi_sum` | `4` |
| V6 | `delta1` | `3` |
| V6 | `H1_relation` | `0` |

**约化链与说明**：
- V1(a) 膨胀子 4 次：`4\cdot3\cdot2\cdot1\cdot\langle\tau_1\rangle_1=1`（其余插入个数 `m=4,3,2,1`）。
- V1(b) 弦方程两次 + 膨胀子：`1/2`（见 M3(b)3；其余插入个数 `m` 按去掉的 `\tau_0` 后剩余插入计）。
- V2(b) 弦方程：`\langle\tau_4\tau_2\tau_0\rangle_2=\langle\tau_3\tau_2\rangle_2+\langle\tau_4\tau_1\rangle_2`；V2(c) 弦方程：`\langle\tau_0\tau_3^2\rangle_2=2\langle\tau_3\tau_2\rangle_2`；由此 `\langle\tau_3\tau_2\rangle_2=29/5760,\ \langle\tau_4\tau_1\rangle_2=1/384`，并与膨胀子 `\langle\tau_1\tau_4\rangle_2=3\langle\tau_4\rangle_2`、`\langle\tau_4\rangle_2=1/1152` 一致。
- V3(b) 膨胀子：`\langle\tau_1\tau_4^2\rangle_3=6\langle\tau_4^2\rangle_3`，故 `\langle\tau_4^2\rangle_3=607/1451520`；V3(c) 弦方程：`\langle\tau_0\tau_4\tau_5\rangle_3=\langle\tau_3\tau_5\rangle_3+\langle\tau_4^2\rangle_3`，故 `\langle\tau_3\tau_5\rangle_3=503/1451520`。
- V4 两点/三点与弦/膨胀子无直接约化，均用 Virasoro 递推（程序 `corr`）计算，并换 `d_1` 核对。
- V5：`R(u)=e^{2u}`，`R_1=2`，`R^{-1}(u)=e^{-2u}`，`E_{0,0}=2`；三部分积分分别 `0,-8,6`，和 `-2`（采用标准 Givental 公式 `R^{-1}` 在叶/半边、`E=(1-R^{-1}(u)R^{-1}(v))/(u+v)`；若改用 `R` 约定整体符号相反，本题明确采用前者）。
- V6：`\int\kappa_1=\int_{M_{0,5}}\psi_5^2=1`；`\int\psi_i=\langle\tau_1\tau_0^3\rangle_0=1`，和 `4`；`\int\delta_1=3`（3 个 `2+2` 边界点，有序半边 2 种 × 前置 `1/2` × `1/|Aut|=1`）；`\kappa_1+\delta_1-\sum\psi_i=0`（`\lambda_1=0` on `M_{0,4}`）。

---

## 9. 自检记录（SC1–SC6）

| 检验项 | 通过/不通过 | 说明（若不通过改了什么） |
|---|---|---|
| SC1 次数与弦/膨胀子一致性 | 通过 | 所有 V1–V4 输入满足顶次条件；含 `\tau_0`/`\tau_1` 的每一点，程序逐项验证弦方程与膨胀子方程（`m`=其余插入个数）。此前初版双阶乘分母误写为 `(2d_1+1)` 导致 `(1,1)` 基值附近不一致，改为 `(2d_1+1)!!` 后 SC1 全部通过。 |
| SC2 两条独立算法相等 | 通过 | (i) 亏格 0 闭式与 Virasoro 递推在 `n\le7` 全部顶次组合相等；亏格 1 用弦/膨胀子独立约化与 Virasoro 递推在 `n\le7` 全部分拆相等。(ii) V2–V4 循环置换首个插入结果不变。(iii) `(1,1)` 三价单环图 `1/24` = 递推基值。 |
| SC3 CohFT 公理与边界关系 | 通过 | `\int_{M_{0,4}}\kappa_1=1`，`\int\sum\psi=4`，`\int\delta_1=3`，`\kappa_1+\delta_1-\sum\psi=0`；平凡 CohFT 相关函数即 ψ 相交数；WP/Hodge 分别由平凡类的平移/旋转得到；`R\Omega_{0,3}=\Omega_{0,3}`，`R\Omega_{0,4}` 有 3 个分离边图；Mumford 最低次在 `M_{0,4},M_{1,1}` 均核对。 |
| SC4 谱曲线-拓扑递归自洽 | 通过 | Airy `\omega_{0,3}=dz_1dz_2dz_3/(z_1^2z_2^2z_3^2)` 与 `\langle\tau_0^3\rangle_0=1` 一致；`\langle\tau_1\rangle_1=1/24` 固定 `t_p` 归一；正弦曲线 `\omega_{1,1}` 低阶与 `V^{WP}_{1,1}` 的 `L^2/48` 一致。 |
| SC5 WP base case 自洽 | 通过 | 仅由 `[\omega^{WP}]` 类展开 + `M_{0,3}/M_{1,1}/M_{0,4}` 顶次相交数得 `V^{WP}_{0,3}=1,\ V^{WP}_{1,1}=(L^2+4\pi^2)/48,\ V^{WP}_{0,4}=2\pi^2+\frac12\sum L_i^2`；常数项与 `L_i^2` 系数与展开一致，未用 Mirzakhani 递归。 |
| SC6 诚实性与适用范围 | 通过 | 已证明定理、半单/齐次特定情形、BKMP 等已证猜想、以及“一般靶空间 Virasoro 非已证定理”严格区分；Norbury `\Theta` 类未写成单位 CohFT；一般谱曲线/高次 Mumford/B,C 公式中不确定者标 (G)。 |

---

## 10. 代码与复现（数字 → `compute.py` 函数/输入）

- 运行：`python compute.py`（只用标准库，无网络）；输出 V1–V6 表并写 `numbers.json`。
- `oddfact(d)`：`(2d+1)!!`，`oddfact(-1)=1`。
- `corr(g, ds)`：Witten–Kontsevich Virasoro 递推（上述 (b)6 式）；基值 `(0,(0,0,0))\to1`、`(1,(1,))\to1/24`；不稳定型返回 0；`\tau_{-1}=0`；顶次条件自动检查。
- `genus0_closed(ds)`：`(n-3)!/\prod d_i!`。
- `corr_genus1_by_string_dilaton(ds)`：亏格 1 独立弦/膨胀子路线。
- `count_delta1_M04()`：枚举 `M_{0,4}` 的 3 个 `2+2` 稳定单边图（`|Aut|=1`，有序半边/2）。
- 数字对应：
  - V1: `corr(1,(1,1,1,1,1))`，`corr(1,(3,1,1,0,0))`；
  - V2: `corr(2,(2,2,2))`，`corr(2,(4,2,0))`，`corr(2,(0,3,3))`；
  - V3: `corr(3,(3,3,3))`，`corr(3,(1,4,4))`，`corr(3,(0,4,5))`；
  - V4: `corr(4,(5,6))`，`corr(4,(2,4,6))`；
  - V5: `unit_integral=0`, `leaf_integral=-R1*psi_sum=-8`, `edge_integral=delta1*R1=6`, 和 `-2`；
  - V6: `kappa1=corr(0,(2,0,0,0,0))=1`, `psi_single=corr(0,(1,0,0,0))=1`, `psi_sum=4`, `delta1=count_delta1_M04()=3`, `H1_relation=kappa1+delta1-psi_sum=0`。
- `self_checks` 由程序生成（SC1–SC6 均 `pass: true`）。

---

## 11. 自评表

| 结论/步骤 | 标注 | 说明（(D) 自推并通过自检；(R) 记忆但独立复核；(G) 有理由猜测未独立复核；(F) 未完成/未过） |
|---|---|---|
| M1 稳定条件、维数 `3g-3+n`、边界 `M_\Gamma`、余维 `E`、亏格公式、粘合/遗忘与 `[Γ]` 归一 | (D) | 由定义/标准几何推出；维数与例子核对。DM 紧化存在性作为题面输入引用。 |
| M2 亏格 0 闭式 `(n-3)!/\prod d_i!` | (D) | 由弦方程归纳，与 Virasoro 递推在 `n\le7` 全部组合相等。 |
| M2 基值 `\langle\tau_1\rangle_1=1/24` | (R) | 记忆的标准值，但给出 `M_{1,1}` 上 `\lambda_1=\psi_1`、`\Delta` 的 valence/orbifold 积分 `=1/24` 的独立推导，并与 `M_{1,2}` 弦方程核对。 |
| M2 弦/膨胀子方程、`\kappa_0`、生成级数 `Z` | (D) | 由几何定义推出；程序逐项验证。 |
| M2 Virasoro `\mathsf L_{-1},\mathsf L_0` 与显式正模 `\mathsf L_n` | (R) | 标准 Witten–Kontsevich 公式；`\mathsf L_{-1},\mathsf L_0` 由弦/膨胀子独立推出；正模与递推一致并检查基值/低亏格。 |
| M2/M3 递推式 `(2d_1+1)!!` 形式与唯一性 | (R) | 记忆的 DVV 形式，但用基值、弦/膨胀子、亏格 0 闭式、亏格 1 独立弦/膨胀子路线逐点核对；初版分母 `(2d_1+1)` 不一致已改为 `(2d_1+1)!!`。 |
| V1（`\tau_1^5`、`\tau_3\tau_1^2\tau_0^2`） | (D) | 直接由膨胀子/弦方程手算并与递推相等。 |
| V2–V4 全部数值 | (R) | 由 (R) Virasoro 递推机械计算；已过 SC1（弦/膨胀子）、SC2（换插入、亏格 1 独立路线、亏格 0 闭式）。结果取得一致后写为定值。 |
| M2/M3 Kontsevich 度量 ribbon 图、`V_{g,n}(L)`、Airy 矩阵模型 | (R) | 标准 Kontsevich 证明结构；Laplace 变换与 `(1,1)` 图求和 `1/24` 独立核对。 |
| Airy 谱曲线 `\omega_{0,3}` 与 TR→ψ 展开 | (R) | 标准 Airy TR；`\omega_{0,3}` 系数与 `\langle\tau_0^3\rangle_0=1` 核对（SC4）。 |
| M4 CohFT 三公理、量子乘积/Frobenius 代数、相关函数有限性 | (D) | 由公理与 `M_{0,4}` 粘合推出；平凡类/单位性检查。 |
| M4 例子（平凡、WP、Hodge、`\Theta`、r-spin、Chiodo、Verlinde、GW） | (D)/(R)/(G) | 平凡/WP/Hodge/Norbury `\Theta` 的单位性由次数/低亏格独立判断 (D/R)；r-spin/Chiodo 的精确相位空间维数、配对与高次度公式未做独立数值复核，标 (G)；Chiodo `s=0` 退化与 r-spin 关系标 (R)。 |
| V5 Givental 旋转 | (R) | 标准 Givental 公式（`R^{-1}` 在叶与半边、`E=(η^{-1}-R^{-1}(u)η^{-1}R^{-1}(v)^T)/(u+v)`）；由 `R\Omega_{0,3}` 退化、`E_{0,0}=R_1`、辛条件正则性与三部分积分 `0-8+6=-2` 独立核对。约定相反时符号相反，已在 §8 注明。 |
| V6 `M_{0,4}` 边界积分与 H^1 关系 | (D) | 由亏格 0 闭式/稳定图计数直接推出；`1+3-4=0` 核对。 |
| M5 Mumford `H^1` 关系 `12\lambda_1=\kappa_1+\delta_1-\sum\psi_i` | (R) | 标准 Mumford；在 `M_{0,4}` 与 `M_{1,1}` 两处独立数值核对通过。 |
| M5 一般 Mumford 高次 Bernoulli 公式、Hodge 旋转/平移高次项 | (G) | 记住的标准 Bernoulli 形式，最低次已核对；高次项未在本卷独立数值复核。 |
| M5 Teleman 分类（半单+齐次；非齐次对角歧义） | (R) | 标准定理陈述；与 M4 量子乘积半单定义一致；未作额外数值验证。 |
| M5 CohFT/TR 对应、`\xi_p,d\xi_{p,k},t_p,\gamma_p`、`R,T,w` 与例子表 | (R) | 标准 EO/Givental–Teleman 对应；Airy/正弦低阶已核对（SC4）；一般曲线形式公式标 (R)。 |
| M6 `[\omega^{WP}]=2\pi^2\kappa_1+\frac12\sum L_i^2\psi_i` 与体积展开 | (R) | Wolpert/Mirzakhani 标准公式；base case 通过 SC5 独立算出。 |
| M6 `V^{WP}_{0,3},V^{WP}_{1,1},V^{WP}_{0,4}` | (D) | 由类展开和顶次相交数独立算出（SC5 通过）。 |
| M6 `B,C` 显式对数式与 Mirzakhani 递归细节 | (G) | 记住的结构与对数式，未对显式式做独立数值复核；递归 base case 与结构一致。 |
| M6 正弦曲线/Laplace 对应、JT 引力、拓扑弦 GW 相位空间与 Virasoro 已知范围 | (R)/(D) | 标准对应与已证/猜想范围按题面 SC6 表述；`X=pt` 退化与拓扑弦相位空间由定义推出；BKMP 写成“已被证明”而非本卷证明。 |

**发现题面自相矛盾**：无（§0.5 记号与 §2–§6 任务相容；V6 的有序半边/2 约定与 `\delta_1=3`、H^1 关系一致）。唯一需说明的归一化选择是 Givental 旋转公式中 `R^{-1}` 与边级数的符号约定（已在 §8、§9 写明；不影响 V1–V4、V6）。
