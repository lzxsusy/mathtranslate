# 答卷：sy0523_elliptic_qft

## 0. 摘要

正度数约定：n>0，Cl_n、Pf^⊗n、η^n，q位移+n/24；H_±=(r/2)(H±P)，q=e^{2πiτ}。得QM≃K(Z,3)，qft^n≃BPU^±(π1=Z/2,π3=Z)，rP谱k+n/24，Z/η^n整模形式。V1:16/10/6,64/36/28；V2:7/24…,1/3…；V3:阶24,3,4，w±=±n/2；V4:Cl_n维4,16,64，模2,4,8；V5:ρ=1/3，系数1,232,260,-5760，a3<0。

## 1. 输入与记号

**输入数据（题面给的，不是本题推导）**：亏格 `g=1` 的圆环有 `4/3/1` 个自旋结构且 `\mathrm{MP}_2(\mathbb Z)` 置换三个偶结构、固定奇结构；`\mathrm{Pic}(\mathbb H//\mathrm{MP}_2(\mathbb Z))\cong\mathbb Z/24` 由 `\mathrm{Pf}` 与 `\eta` 生成；`\chi` 是 24 阶反常乘法特征且 `\tau\mapsto\tau+1` 的像为 `1\bmod 24`；标准事实（Kuiper 酉群可缩、ABSH 分类、Atiyah–Singer 指标定理、Bott 周期性、Dedekind `\eta` 的乘积与乘子、`E_4` 的 q-展开、Clifford 分类、自旋结构二次型计数）允许使用但必须点名并在 (d) 复核。数值参数：`g=2,3`；`(n,r)=(7,3),(8,5)`；`n=7,8,18`（阶与权）；`n=2,4,6`（Clifford）；`n=8,f=E_4`。

**记号与度数约定（全卷一致）**：
- `n` 是 twist 的 degree，`m=\dim M`，`d|\delta` 是欧氏超维数；三者不混。
- 正度数 `n>0`：`1|1` 的 twist 用复 `\mathbb Z/2`-分次 `Cl_n`；`2|1` 的 twist 用 `Cl(L_r\mathbb R^n)` 与 `\mathrm{Pf}^{\otimes n}`；反常特征为 `\chi^n`；`\eta^n` 的 `q` 开头次幂为 `+n/24`。若改用 `-n`，则 `\chi^n\to\chi^{-n}`、`\eta^n\to\eta^{-n}`、`q` 位移与模权同时变号。
- `q=e^{2\pi i\tau}`（不是 `e^{i\pi\tau}`）；`\tau=(x+it)/(2\pi r)`，`x` 为边界旋转参数，`t>0` 为圆柱高度；`\bar q=e^{-2\pi i\bar\tau}`。
- 二维两支算符取 `H_\pm^{(r)}=\frac{r}{2}(H(r)\pm P(r))`；配分函数 `Z(r,\tau)=\operatorname{sTr}\big(q^{H_+^{(r)}}\bar q^{H_-^{(r)}}\big)`。于是 `H_+^{(r)}` 给出全纯权的 q-指数，`H_-^{(r)}` 给出反全纯部分。
- `rP(r)` 是无量纲动量；在本卷 `H_-=0` 的手征情形，`H=P`，故 `H_+=rH=rP`。
- `\eta(\tau)=q^{1/24}\prod_{m\ge1}(1-q^m)`，模权 `1/2`；`\chi(T)=e^{2\pi i/24}`（在 `\mathbb Z/24` 中记作 `1`）。`w_+` 是 `\eta^n Z` 的权，`w_-` 是 `Z/\eta^n` 的权；当参考配分函数 `Z` 权为 0 时 `w_+=\frac n2,\ w_-=-\frac n2`；一般 `Z` 权为 `w_Z` 时 `w_\pm=w_Z\pm\frac n2`。
- Clifford：`Cl_n` 由 `e_1,\dots,e_n` 生成，`e_ie_j+e_je_i=2\delta_{ij}`（`e_i^2=+1`），复 `\mathbb Z/2`-分次；`Cl_{-n}=Cl_n^{op}`；`Cl_{n,n}` 是 `2n` 个生成元的复 Clifford 代数。偶 `n` 时 `Cl_n\cong\operatorname{Mat}_{2^{n/2}}(\mathbb C)`。
- 自旋结构：`Arf=0` 偶，`Arf=1` 奇。
- 代码内部符号与题面一致：`rho=Fraction(n,24)`，`shift=n/24`；没有改用另一套物理记号。`\mathrm{qft}^n`、`\mathrm{sqft}^n`、`K^n((q))`、`\mathrm{TMF}^{-n}` 保持题面大小写与分次。

**标准的“记忆/文献”结果清单**（后文标 (R) 并在 (d) 独立复核）：Kuiper 酉群可缩性；`\mathrm{Ham}` 可缩性；ABSH 的 Clifford 模—K-理论分类；Atiyah–Singer 指标定理与族指标定理；Dedekind `\eta` 的 q-乘积与乘子；`E_4=1+240\sum\sigma_3(m)q^m`；复 Clifford 分类；自旋结构二次型计数（组合枚举复核）；Bott 周期性；`\mathrm{TMF}` 的 576 周期性与 `\Delta^{24}` 可逆。

---

## 2. M1｜一维量子力学、反射正定与超对称量子力学

### (a) 出发点

1. 1 维欧氏配边 `\mathrm{EBord}_1` 的对象是带定向的点，态射是带边界的紧定向 1 维 Riemann 流形；1 维欧氏场论是到 `\mathrm{Vect}` 的（反射正定）自然变换/函子。时间切片给出 Hilbert 空间与演化半群；反射正定性把演化算符变成正自伴 Hamiltonian 生成的迹类半群 `e^{-tH}`（`t>0`）。这是推导 QM 定义的原理，不是额外输入。
2. **标准结果 (R)**：`\mathcal H` 无限维可分时 `U(\mathcal H)` 在 norm 拓扑下可缩（Kuiper）；自伴迹类热半群 Hamiltonian 的配置空间 `\mathrm{Ham}` 可缩；`\mathrm{U}(1)\to\mathrm{U}(\mathcal H)\to\mathrm{PU}(\mathcal H)` 是中心扩张；这些用于求 `\mathrm{QM}` 的同伦型。
3. **标准结果 (R)**：Atiyah–Bott–Shapiro 的 Clifford 模分类与复 K-理论系数 `K_n(pt)`；Atiyah–Singer 指标定理与 McKean–Singer 超迹的 t-无关性；Bott 周期性。
4. `N=1` 超对称用量子力学中的奇自伴生成元 `Q`；超平移群 `\mathbb R^{1|1}` 的群律由偶坐标 `t` 与奇坐标 `\theta` 的乘法确定；`\mathbb R^{1|1}_{\ge0}` 是 `t` 的体非负部分。degree `n` 时 `Q` 取 `Cl_n`-线性并带 `\mathbb Z/2`-分次。

### (b) 计算

#### (b1) 1 维 QM 系统、等价关系、1 维场论对应与 TQFT

- **QM 系统**：数据为可分复 Hilbert 空间 `\mathcal H` 与一族强连续、自伴、迹类半群 `T_t=e^{-tH}`（`t>0`），即 `H=H^*\ge0` 且 `e^{-tH}` 迹类；等价关系是存在酉 `U:\mathcal H\to\mathcal H'` 使 `H'=UHU^{-1}`（等价地 `T'_t=UT_tU^{-1}` 对所有 `t>0`）。`H=\mathcal H` 的固定空间上所有 Hamiltonian 记为 `\mathrm{Ham}`；`\mathrm{U}(\mathcal H)` 共轭作用，中心 `\mathrm U(1)` 平凡作用，故量子力学堆栈
  \[
  \mathrm{QM}=\mathrm{Ham}//\mathrm{PU}(\mathcal H).
  \]
- **反射正定条件**：对任意 `t_i>0,x_i\in\mathbb R` 与向量 `v_i\in\mathcal H`，Gram 矩阵
  \[
  G_{ij}=\langle v_i,e^{-t_iH}\,e^{-t_jH}v_j\rangle=\langle v_i,e^{-(t_i+t_j)H}v_j\rangle
  \]
  半正定；等价地 `H=H^*\ge0`。在圆柱 `S^1_r` 上推广为 `e^{-tH(r)+ixP(r)}` 的反射正定性。
- **1 维场论 → QM**：把配边对象 `+` 送到边界 Hilbert 空间，把长度为 `t` 的区间 `[0,t]` 送到 `e^{-tH}`；反射正定给出 `H\ge0` 与迹类性。反向由 QM 系统按圆柱长度指数化得到 functor。此对应在“迹类半群 + 强连续”定义下是等价（同伦等价），不是单纯满射；全体场论还带有边界态/Gram 结构，但由正定性唯一化为 `H` 的数据。
- **1 维拓扑理论（Atiyah 1d TQFT）**：`H=0`、演化恒等；有向 1 维 TQFT 由有限维向量空间（其维数/迹）给出，即 `\mathrm{Hom}(\mathbb C,\mathbb C)` 的 Frobenius/迹结构。它是 `\mathrm{QM}` 中 `H=0` 的退化子类（有限维、无时间演化）。

#### (b2) `\mathrm{QM}` 的同伦型与纤维列

- `\mathrm{Ham}` 可缩（取 `H` 的正谱/平移与函数演算收缩；标准结果）。`\mathrm U(\mathcal H)` 可缩（Kuiper）。由纤维列
  \[
  \mathrm U(1)\longrightarrow \mathrm U(\mathcal H)\longrightarrow \mathrm{PU}(\mathcal H)
  \]
  取同伦长正合列：对 `k\ge2`，`\pi_k(\mathrm{PU})\cong\pi_{k-1}(\mathrm U(1))`；`\pi_1(\mathrm{PU})=0`（因为 `\pi_1(\mathrm U(\mathcal H))=0` 且 `\pi_0(\mathrm U(1))=0`）；`\pi_0(\mathrm{PU})=0`。于是
  \[
  \pi_2(\mathrm{PU}(\mathcal H))\cong\mathbb Z,\qquad \pi_k(\mathrm{PU}(\mathcal H))=0\ (k\ne2),
  \qquad \mathrm{PU}(\mathcal H)\simeq K(\mathbb Z,2)\simeq\mathbb{CP}^\infty.
  \]
- 对 Borel 商（同伦商）：`\mathrm{Ham}` 可缩，`\mathrm{Ham}//\mathrm{PU}\simeq B\mathrm{PU}`。故
  \[
  \mathrm{QM}\simeq B\mathrm{PU}(\mathcal H)\simeq K(\mathbb Z,3),\qquad
  \pi_3(\mathrm{QM})=\mathbb Z,\quad \pi_i(\mathrm{QM})=0\ (i\ne3).
  \]
- **中心扩张的角色**：`\mathrm U(1)` 是 `\mathrm U(\mathcal H)\to\mathrm{PU}(\mathcal H)` 的核；`B\mathrm{PU}` 分类 `PU`-丛，提升到 `U`-丛的障碍是 `B\mathrm U(1)\simeq\mathbb{CP}^\infty` 中的示性类；`\mathrm U(1)`-扩张的 `H^2`-类给出 `BPU` 的 k-不变量层次（本情形 `B\mathrm U(1)\simeq K(\mathbb Z,2)`，`B\mathrm{PU}\simeq K(\mathbb Z,3)`）。

#### (b3) `N=1` 超对称、`\mathbb R^{1|1}`、degree `n` 与 K-理论

- 取 `\mathbb R^{1|1}` 的群律
  \[
  (t,\theta)\cdot(s,\eta)=\big(t+s+\theta\eta,\ \theta+\eta\big),
  \qquad t,s\in\mathbb R,\ \theta,\eta\ \text{奇}.
  \]
  它结合（两边展开均有 `\theta\eta+\theta\zeta+\eta\zeta`）；单位元 `(0,0)`；逆元 `(t,\theta)^{-1}=(-t+\theta^2? ,-\theta)`，在 `\theta^2=0` 时 `(t,\theta)^{-1}=(-t,-\theta)`（因偶交叉项 `\theta(-\theta)=0`）。正半群 `\mathbb R^{1|1}_{\ge0}` 取体 `t\ge0`。
- 右不变生成元：对右乘 `(s,\eta)`，`Q=\partial_\theta+\theta\partial_t`，`Q^2=\partial_t`。因此取
  \[
  Q\ \text{奇自伴},\qquad H=Q^2\ge0,
  \]
  则超半群表示为
  \[
  \rho(t,\theta)=e^{-tH}(1-\theta Q).
  \]
  直接相乘：`\rho(t,\theta)\rho(s,\eta)=e^{-(t+s)H}(1-(\theta+\eta)Q-\theta\eta H)=\rho(t+s+\theta\eta,\theta+\eta)`，与群律相容且在 `\theta,\eta` 的一次项上正确。
- **degree `n`**：取 `\mathbb Z/2`-分次 `Cl_n`-模 `\mathcal H_n`，`Q` 为奇、自伴、`Cl_n`-线性，`H=Q^2`；`\mathrm{sHam}_n` 是这种生成元/ Hamiltonian 的空间；`\mathrm{PU}^\pm(\mathcal H_n)` 保持或反转分次并与 `Cl_n` 对易；堆栈
  \[
  \mathrm{SQM}_n=\mathrm{sHam}_n//\mathrm{PU}^\pm(\mathcal H_n).
  \]
  对 `Q` 的非零本征空间 `\ker Q` 分解为偶/奇 Cl_n-模；`Q` 把非零偶谱与奇谱成对，故
  \[
  \operatorname{Index}(Q)=\operatorname{sTr}_{\mathcal H_n}(e^{-tQ^2})
  =\dim\ker Q_{\bar0}-\dim\ker Q_{\bar1}\in\mathbb Z
  \]
  （McKean–Singer，`t`-无关）。
- **ABS/K-理论**：`Cl_n`-模的 Grothendieck 群分类给出系数 `K_n(pt)`；由 Bott 周期性 `K_n(pt)=\mathbb Z`（`n` 偶）、`0`（`n` 奇）。`\mathrm{sHam}_n` 表示 `K_n(-)`（`Q` 是 Cl_n-线性 Fredholm 生成元，指标给出 K-理论元素）；`\{\mathrm{SQM}_n\}` 表示 twisted K-理论（twist 由 Cl_n-模结构与 Pfaffian/分级中心扩张给出）。对 `n=0,\dots,5`：
  \[
  K_n(pt)=(\mathbb Z,0,\mathbb Z,0,\mathbb Z,0).
  \]

#### (b4) `spin^c` Dirac 例子与指标定理

- 令 `M` 为偶维紧 `spin^c` 流形，`S` 为旋量丛，`D` 为 `spin^c` Dirac 算子。取
  \[
  \mathcal H=L^2(S),\qquad Q=D,\qquad H=D^2,
  \]
  `Q` 奇自伴（在自然分次下），`H\ge0` 且 `e^{-tD^2}` 迹类。
- 超迹两端：
  \[
  \operatorname{sTr}(e^{-tD^2})\xrightarrow[t\to\infty]{}\operatorname{Index}(D)
  =\dim\ker D_{\bar0}-\dim\ker D_{\bar1},
  \]
  \[
  \operatorname{sTr}(e^{-tD^2})\xrightarrow[t\to0]{}\int_M \widehat A(TM)\,e^{c_1(L)/2}
  \]
  （热核局部化；`L` 为 `spin^c` 行列式线丛）。两端的相等即 Atiyah–Singer 指标定理；族版本给出 `K^{-n}(X)` 的指标（族指标定理），是 1 维/1\|1 K-理论版猜想的核心已证机制。
- **能证明到什么程度**：对 Dirac 型/自由费米子及它们的正交和，1 维指标定理与族指标定理给出严格证明；它不自动覆盖所有非 Dirac 的反射正定 QFT，也不单独给出等变/实 refinements 的全部结论（那些需要额外构造）。

#### (b5) 1\|1 bordism 与 degree twist

- `\mathrm{EBord}_{1|1}` 的对象是带超长度参数的点/超interval；生成元为：
  - 点（空/单位对象），
  - 长度为 `t>0` 的偶 interval，取值 `e^{-tH}`，
  - 带奇坐标 `\theta` 的超 interval，生成元 `Q`（或其指数 `e^{\theta Q}=1+\theta Q`）。
- degree `n` twist `\alpha_n` 在生成元上的值：点/切片上装 `Cl_n`-模结构；超 interval 上用 `Cl_n`-线性奇算符 `Q`，乘法性由 `Q^2=H` 与 `Cl_n`-线性保证；`n=0` 时退化为平凡 twist，`\alpha_n\otimes\alpha_m=\alpha_{n+m}`。
- 比较 `\mathrm{QFT}^n_{1|1}\to\mathrm{SQM}_n`：把 1\|1 场论限制到切片/圆得到 `(\mathcal H_n,Q)`；反向的粘合需要反射正定性与迹类半群。**地位**：在 Clarified 定义（强连续、迹类、Fredholm）下，这是有证明草图/已证定理的比较映射，其目标 `\mathrm{SQM}_n` 与 `K_n` 的对应是定理（ABS/Kuiper）；但从一般 QFT 到任意族的超连接/等变版本仍不是完整证明，故在 M6 分类表中按层次区分。

### (c) 中间结果与最终量

- `\mathcal H`、迹类半群与 `H` 的等价关系；`\mathrm{QM}=\mathrm{Ham}//\mathrm{PU}`。
- `\mathrm U(\mathcal H)` 可缩 → `\mathrm{PU}\simeq K(\mathbb Z,2)` → `\mathrm{QM}\simeq B\mathrm{PU}\simeq K(\mathbb Z,3)`。
- `\mathbb R^{1|1}` 群律、`Q^2=H`、`\rho(t,\theta)=e^{-tH}(1-\theta Q)`。
- `\mathrm{sHam}_n`、`\mathrm{SQM}_n`；`K_n(pt)` 偶/奇模式 `\mathbb Z,0,\mathbb Z,0,\mathbb Z,0`。
- Dirac 例子：`\operatorname{sTr}(e^{-tD^2})=\operatorname{Index}(D)=\int_M\widehat A\,e^{c_1/2}`。
- 1\|1 twist 的生成元取值与乘法性。

### (d) 验证（独立于 (b)）

1. **纤维列独立核对**：由 `\pi_*(U(\mathcal H))=0` 与 `\pi_*(U(1))`（`\pi_1=\mathbb Z`，其余 0）得 `\pi_2(PU)=\mathbb Z`、`\pi_3(BPU)=\mathbb Z`，与 Bott 稳定极限 `\pi_{2n}(BU(N))` 一致；`\mathrm QM\simeq K(\mathbb Z,3)` 的 `\pi_3` 与 `BPU` 分类一致。Kuiper 的独立后果：`\mathrm{PU}(\mathcal H)` 不能有高于 `\pi_2` 的同伦群，这与 `K(\mathbb Z,2)` 一致。
2. **群律/表示核对**：`(t,\theta)(s,\eta)` 的结合律按 `\theta^2=\eta^2=0` 展开两边相等；`\rho` 的乘积展开给出 `1-(\theta+\eta)Q-\theta\eta Q^2`，与群律 `t+s+\theta\eta` 且 `Q^2=H` 一致。`Q` 自伴且 `H=Q^2\ge0` 保证反射正定。
3. **指标核对**：`\frac{d}{dt}\operatorname{sTr}(e^{-tQ^2})=-\operatorname{sTr}(Q^2 e^{-tQ^2})=0`（超交换子迹），故两端独立于 `t`，与热核 `t\to0` 的 `\widehat A` 结果相等；这是 McKean–Singer 的独立第二次计算。
4. **Clifford/ABS 核对**：与 V4 的 Fock 维数 `2^{n/2}` 及 `\dim Cl_n=(2^{n/2})^2` 一致；`n` 偶时 K_n(pt)=Z、`n` 奇时为 0（见 SC4/SC6）。
5. **低维退化**：`n=0` 时 `Cl_0=\mathbb C`，`\mathrm{sHam}_0` 退化为普通 `N=1` 超对称 QM，`\alpha_0` 为平凡 twist；与 (b1) 的普通 1d QM 相容。

---

## 3. M2｜K-理论版猜想、几何细化与 1\|1 边界

### (a) 出发点

1. K-理论版主猜想：把 string 流形换成 `spin^c` 流形、`\mathrm{TMF}^{-n}` 换成 `K^{-n}`、2 维超对称场论换成 1 维超对称场论；用交换三角形组织“拓扑指标 / quantize / cocycle”三条箭头。这是题面输入的主猜想框架，但具体箭头与可证范围由我们重建。
2. **标准结果 (R)**：ABS 分类 `Cl_n`-模↔`K^{-n}`；Atiyah–Singer 指标定理与族指标定理；Bott 周期性；自旋^c 障碍 `W_3(TM)=\beta(w_2(TM))`；`\operatorname{Pin}^c(n)` 中心扩张 `U(1)\to\operatorname{Pin}^c(n)\to O(n)`；`KO/KR` 的 Atiyah 实 K-理论。
3. 自由费米子实现：`H=Q^2` 的 Clifford 乘法模型；`O(n)` 在生成元/旋量模上的作用提升到 `\operatorname{Pin}^c(n)`（无 `p_1` 障碍时提升到 `\operatorname{Spin}(n)`）；Thom 类与族指标由 Clifford 乘法/Dirac 算子给出。

### (b) 计算

#### (b1) K-理论版交换三角形与可证范围

将 K-理论猜想写成
\[
\begin{array}{ccc}
\mathrm{EBord}^{spin^c}_{1|1}(X) & \xrightarrow{\text{topological index}} & K^{-n}(X)\\[2mm]
\downarrow{\scriptstyle \text{quantize}} && \uparrow{\scriptstyle \text{cocycle}}?\\[-1mm]
\mathrm{QFT}^n_{1|1}(X) & \xrightarrow{\text{partition/index}} & ?
\end{array}
\]
更准确地取三角形三条箭头为：
- **拓扑指标**：`spin^c` 流形（带映射到 `X`）→ `K^{-n}(X)`，由（族）Dirac 指标 `[M\to X]\mapsto \operatorname{Ind}(D_{M})` 给出；
- **quantize**：`EBord_{1|1}^{spin^c}(X)` / 超对称 QM 数据 → `\mathrm{QFT}^n_{1|1}(X)`（把圆切成点、把演化算子 `e^{-tQ^2}` 与 `Q` 装入场论）；
- **cocycle/partition**：`\mathrm{QFT}^n_{1|1}(X)\to K^{-n}(X)`（Clifford 超迹/指标给出 K-理论类）。
在 `1|1` 框架下，点情形 `X=pt`：`\mathrm{SQM}_n` 与 `K_n(pt)` 的对应由 ABS 与 Kuiper 给出，是已证定理；对空间/族 `X`，需要连续族 Fredholm 算子与族指标定理，技术上要求迹类半群、强连续、Fredholm 的适当定义，且要在等价关系上处理中央 `\mathrm U(1)` 扩张。**仍未完成/需 caveat 的变体**：一般等变 `G`、实结构 `KO/KR`、非 spin^c `\operatorname{Pin}`、无限秩 superconnection 的族版本、以及把任意 QFT 与 Dirac 族等同起来的满射/忠实性。故 K-理论版在 1\|1 的“谱/点层面”已证，在“一般族/等变/实”层面是带草图或猜想。

#### (b2) 自由费米子形变、Clifford 乘法、`\operatorname{Pin}^c` 与 Thom 类

- **自由费米子**：取 `\mathcal H` 为 `Cl_n`-模（如 Fock 空间 `\Lambda^\bullet\mathbb C^{n/2}`），`Q=\sum_{i=1}^n c_i\Gamma_i` 或 `Q^2=H` 的 Clifford 乘法模型；通过形变/二次型使 `H=Q^2` 对应自由费米子 Hamiltonian。`O(n)` 作用在 `\mathbb R^n` 的生成元上，诱导到 `Cl_n`；其双覆盖带 `U(1)` 中心扩张为 `\operatorname{Pin}^c(n)`；当 `w_2(TM)=0`（spin）时可提升到 `\operatorname{Spin}(n)`。
- **Thom 类与障碍**：`Cl_n`-线性 Clifford 乘法给出向量丛的 Thom 同构 `K^*(X)\to K^{*+n}(V)` 的族版本；一般 `O(n)`-丛没有 `spin^c` 定向，障碍为 `W_3(TM)=\beta(w_2(TM))\in H^3(M;\mathbb Z)`。无 `W_3` 障碍时得到 universal (twisted equivariant) Thom 类；有障碍时 Thom 类取值于 twisted K-理论，twist 由 `W_3`/loop group 中心扩张给出。
- **loop group 中心扩张**：`L\operatorname{Spin}(n)` 的中心扩张由 `W_3` 与 `\mathrm{Pf}` 的异常类确定；其 `H^3` 类与 `Cl(L_r\mathbb R^n)` 的投影表示/反常相位相容（见 M5）。

#### (b3) 实结构、`KO/KR` 与 torsion 不变量

- **实结构**：定向反转 `\sigma` 与复共轭 `c` 作用在旋量/Clifford 模上；`KR(X,\tau)`（Atiyah 实 K-理论，`\tau` 为实结构）细化 `K(X)`；Bott 周期性从 2 周期变为 `KO` 的 8 周期。实结构的自洽要求 `n` 的 twist 与 `\mathrm{Pf}^{\otimes n}` 的实形式相容（`\mathrm{Pf}` 取实线丛的复化）。
- **torsion 不变量**：超环面模空间函数（Eisenstein 级数、`\eta`、`\Delta` 等）给出取值于模形式的 torsion 不变量；`\mathrm{KO}((q))` 与 `\mathrm{MF}^{\mathbb Z}` 的实/整结构中，`q`-展开的整性与 24 次相位是其主要可计算部分；它们预测但尚不足以证明完整 `TMF` 的 torsion 部分。

#### (b4) 诚实区分

- **已证明**：点/谱层面的 ABS `Cl_n`-模↔`K_n(pt)`；Dirac 族的指标定理；Bott 周期性；Kuiper 酉群可缩；`W_3` 障碍的存在性；自由费米子/Clifford 乘法模型的代数部分。
- **带证明草图的假设**：`\mathrm{QFT}^n_{1|1}(X)\to K^{-n}(X)` 在一般族上的比较；将任意 1\|1 超对称 QM 形变到 Dirac/自由费米子模型；等变 Thom 类的族版本。
- **仍缺的构造**：无穷秩/族版本的 superconnection、连续族 Fredholm 性与紧性、`KO/KR` 与 `\operatorname{Pin}^c` 的完整 equivariant 版本、以及把非平凡 `W_3` 的 twisted 部分严格拼入 QFT 堆栈的 gluing。

### (c) 中间结果与最终量

- K-理论三角形三条箭头与 1\|1 可证范围；
- `\operatorname{Pin}^c(n)`/`\operatorname{Spin}(n)` 提升、`W_3(TM)=\beta(w_2)` 障碍、Clifford 乘法给出族 Thom 类；
- 实结构 `KO/KR` 与超环面模函数给出的 torsion 细化；
- 诚实状态：点/谱已证，族/等变/实为草图或开放。

### (d) 验证

1. **Bott/Clifford 周期核对**：`Cl_{n+2}\cong Cl_n\otimes\operatorname{Mat}_2(\mathbb C)`（Morita 等价）推出 `K_{n+2}=K_n`，与 `(\mathbb Z,0,\mathbb Z,0,\dots)` 及 V4 的 `Cl_{n+2}` 维数平方关系一致。
2. **障碍核对**：`W_3=\beta(w_2)` 在 `H^3` 的非平凡性对应 `spin^c` 提升失败；对 `w_2=0` 降为 `W_3=0` 可提升到 Spin，和 `\operatorname{Spin}\to SO` 的双覆盖一致。
3. **实结构核对**：复化 `KO\otimes\mathbb C\simeq K`；`KO(pt)` 的 8 周期（`\mathbb Z,\mathbb Z/2,\mathbb Z/2,0,\mathbb Z,\dots`）在复化后给出 `K_n` 的 2 周期模式，故实细化不与复 K-理论矛盾。
4. **自由费米子指标核对**：Clifford 乘法模型的零模数由 ABS 指数给出，与 M1 的 `\operatorname{sTr}` 指标一致；对 `Cl_n` Fock 模偶/奇维数相等时 `sdim=0`，与 V4 的 `sdim=0` 相容。

---

## 4. M3｜二维解析数据、模性、反常与 Witten 属

### (a) 出发点

1. 二维理论是圆空间版本的 QM：固定半径 `r>0` 的 `S^1_r` 作用给出动量 `P(r)`；半群 `e^{-tH(r)+ixP(r)}`；把两个圆粘成环面得配分函数 `Z(r,\tau)`。反射正定性与旋转对称性给出 `H_\pm` 的组合与 `\tau` 的参数化。
2. **标准结果 (R)**：Dedekind `\eta` 的 q-乘积与乘子 `\eta(\tau+1)=e^{2\pi i/24}\eta(\tau)`、`\eta(-1/\tau)=\sqrt{-i\tau}\eta(\tau)`；`\eta` 的模权 `1/2`；Eisenstein `E_4`；自旋结构二次型计数；Atiyah–Singer 指标定理。
3. **输入事实**：`g=1` 自旋结构 4/3/1 与 `\mathrm{MP}_2(\mathbb Z)` 作用；`\mathrm{Pic}\cong\mathbb Z/24`；`\chi` 的归一化 `\chi(T)=1\bmod 24`。
4. `N=(0,1)` 超对称用奇算符 `Q(r)` 提升半群为超半群；超平移群 `\mathbb R^{2|1}`；Witten 属用 `LM` 上的圈空间旋量丛形式 q-级数。

### (b) 计算

#### (b1) 二维解析数据、`\mathrm{SL}_2(\mathbb Z)`、反常与 Pfaffian

- **基本数据**：对每个 `r>0`，`\mathcal H_n`（固定可分 `\mathbb Z/2`-分次 `Cl_n`-模）上有自伴 `H(r)\ge0` 与 `P(r)`（`S^1_r` 的无穷小生成元，谱离散）；`H_\pm^{(r)}=\frac r2(H(r)\pm P(r))`；半群 `e^{-tH(r)+ixP(r)}` 迹类。环面取 `0\le x<2\pi r, t>0`，令
  \[
  \tau=\frac{x+it}{2\pi r},\qquad q=e^{2\pi i\tau},\qquad
  Z(r,\tau)=\operatorname{sTr}\big(q^{H_+^{(r)}}\bar q^{H_-^{(r)}}\big).
  \]
- **`\mathrm{SL}_2(\mathbb Z)` 对 `(r,\tau)` 的作用**：平环面为 `\mathbb C/(2\pi r(\mathbb Z+\tau\mathbb Z))`。对 `\gamma=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z)`，`\gamma\tau=\frac{a\tau+b}{c\tau+d}`，且 `\mathbb Z+\gamma\tau\mathbb Z=(c\tau+d)^{-1}(\mathbb Z+\tau\mathbb Z)`；为使 `2\pi r'(\mathbb Z+\gamma\tau\mathbb Z)` 与 `2\pi r(\mathbb Z+\tau\mathbb Z)` 在相似变换下等同，取
  \[
  r'=r\,|c\tau+d|,\qquad \tau'=\gamma\tau.
  \]
  相应地 `q'=e^{2\pi i\gamma\tau}`。`T:\tau\mapsto\tau+1` 不改 `r`；`S:\tau\mapsto-1/\tau` 使 `r\mapsto r|\tau|`。因此同一几何环面有不同 `(r,\tau)` 参数化，理论的模性就是 `Z(r',\tau')` 与 `Z(r,\tau)` 在提升下的变换关系。
- **模性/反常特征**：`\eta` 在 `\mathrm{MP}_2(\mathbb Z)` 上满足（选定标准提升）
  \[
  \eta(\gamma\tau)=\chi(\gamma)(c\tau+d)^{1/2}\eta(\tau),\qquad
  \chi(T)=e^{2\pi i/24}\ \leftrightarrow\ 1\in\mathbb Z/24.
  \]
  由题面 `\chi(T)=1` 与标准 `\eta` 的 `T`-乘子，必须取上述对应（而不是把 `1` 误读为 `e^{2\pi i\cdot0/24}`）；`\chi` 是 24 阶乘法特征，`\chi^n(T)=e^{2\pi i n/24}`，其阶
  \[
  o_n=\frac{24}{\gcd(n,24)}.
  \]
- **`\mathrm{Pf}` 与 `\eta`**：奇自旋结构自旋椭圆曲线模堆栈 `\mathbb H//\mathrm{MP}_2(\mathbb Z)` 的 `\mathrm{Pic}\cong\mathbb Z/24`；Pfaffian 线丛 `\mathrm{Pf}` 是生成元，`\eta` 的 24 次乘子/其实现的线丛给出同一循环群的生成元（互为幂，按本卷约定 `[\mathrm{Pf}]` 与 `[\eta\text{-line}]` 相差一个生成元符号；按 `\eta` 的归一化取 `\mathrm{Pf}` 的异常特征为 `\chi`）。degree `n` 理论耦合到 `\mathrm{Pf}^{\otimes n}`，异常特征为 `\chi^n`。若 `Z` 自身权为 `w_Z`、乘子为 `\mu`，则
  \[
  \eta^n Z:\quad \text{权}=w_Z+\frac n2,\ \text{乘子}=\mu\chi^n;\qquad
  \frac{Z}{\eta^n}:\quad \text{权}=w_Z-\frac n2,\ \text{乘子}=\mu\chi^{-n}.
  \]
  取权零参考（`w_Z=0,\mu=1`）得
  \[
  w_+=\frac n2,\qquad w_-=-\frac n2.
  \]
  这同时给出 `\eta^n` 与 `Z/\eta^n` 的 24 次相位；在 `T` 下 `\eta^n` 的相位 `e^{2\pi i n/24}` 恰等于 `\chi^n(T)`（SC1(γ)）。
- **Ramond/NS**：`S^R_r` 周期（非界定）自旋结构，`S^{NS}_r` 反周期（界定）；`\mathrm{MP}_2` 置换三个偶结构、固定奇结构；Pfaffian 的符号在两者不同。

#### (b2) `N=(0,1)` 超对称与 `\mathbb R^{2|1}`

- 取 `Q(r)` 为奇、自伴、`Cl_n`-线性，按本卷归一化
  \[
  Q(r)^2=H_+^{(r)}=\frac r2(H(r)+P(r)),\qquad [Q(r),H_\pm^{(r)}]=0.
  \]
  （若用 `[Q,Q]=2H_+` 的约定，则括号为 `2H_+`；这里固定 `Q^2=H_+`，与 `\mathbb R^{2|1}` 的右不变生成元一致。）
- **超群 `\mathbb R^{2|1}`**：用光锥偶坐标 `(u,v)` 与奇坐标 `\theta`，取
  \[
  (u,v,\theta)\cdot(u',v',\theta')
  =\big(u+u'+\theta\theta',\ v+v',\ \theta+\theta'\big).
  \]
  结合律由 `\theta\theta'` 的交叉项展开两边相等验证；右不变生成元 `Q=\partial_\theta+\theta\partial_u`，`Q^2=\partial_u`。正半群取 `u\ge0`。超半群表示 `\rho(u,v,\theta)=e^{-uH_++?}\,(1-\theta Q)` 与 `Q^2=H_+` 相容（按 M1 同样的展开；`v` 由偶平移/反全纯支提供）。
- **超圆柱/超环面**：超圆柱参数 `(r,\tau,\theta)`，粘合两个超圆柱时偶坐标模参数相加并带 `\theta_1\theta_2` 的平移，奇坐标相加；超环面是在 `u,v` 两方向取周期（R/NS 边界条件）并对奇方向取相应周期/反周期。模性按 `\mathrm{MP}_2(\mathbb Z)` 的提升施加：`\tau\mapsto\gamma\tau` 时 `r\mapsto r|c\tau+d|`，奇坐标按超共形权（`\theta` 的 1/2 权）变换，整体乘子为 `\chi^n`；这与 `\eta^n` 的乘子一致。
- `\mathcal H_n` 上的 `N=(0,1)` 超对称把非零 `H_+` 谱成对，`[Q,H_+]=0`；`\operatorname{sTr}` 的 `\bar q` 无关性来自超对称（见 M4 的 McKean–Singer）。

#### (b3) Witten 属的数据

- 对自旋流形 `M`（`m=\dim M` 偶），自由圈空间 `LM` 的旋量丛形式在 `q` 上展开：
  \[
  S(LM)\sim q^{\text{shift}}\bigotimes_{k\ge0} W_k(TM),\qquad
  W_k(TM)\ \text{是 }M\text{ 上的（形/向量丛）系数}.
  \]
  用 `TM` 的 Pontryagin 根 `\pm x_i`（`i=1,\dots,m/2`），Witten 属的特征级数为
  \[
  \varphi_W(M)=\int_M \prod_{i=1}^{m/2}
  \left[
  \frac{x_i/2}{\sinh(x_i/2)}
  \prod_{j\ge1}\frac{(1-q^j)^2}{(1-e^{x_i}q^j)(1-e^{-x_i}q^j)}
  \right],
  \]
  `q`-展开系数由 `W_k(TM)` 的指标/超迹给出：`\varphi_W(M)=\sum_k \langle \operatorname{ch}(W_k(TM))\,\widehat A(TM),[M]\rangle q^k`（等价地是 `LM` 上 Dirac 的指标，Atiyah–Singer 应用到 `LM`；`W_k(TM)` 是动量/ Hamiltonian 与超对称生成元作用下的模式系数）。
- **动量/Hamiltonian/Q 的作用**：在 `LM` 的 Fourier 模上 `L_0,\bar L_0` 给出 `q,\bar q` 权；`Q` 是圈空间 Dirac 的超荷，`Q^2=L_0-\text{(shift)}`；Clifford 超迹给出指标；正规化使 `q` 带 `q^{\text{shift}}`（由 `\eta` 的 `1/24` 归一化决定）。若 `p_1(TM)=0`（string 条件），特征级数的异常消失，`\varphi_W(M)` 是模权 `m/2` 的模形式；`T:\tau\mapsto\tau+1` 给出 `e^{2\pi i m/24?}` 的单位根相位（与 `\eta` 的 24 次乘子匹配）。按本卷度数约定，Witten 属中取 twist degree `n=m`（与解析范畴的 `n` 区分：这里 `n` 只作 degree，`m` 是流形维数；二者在 Witten 属的对应中取 `n=m` 才有相同的 24 次相位）。若使用相反约定，则 `\eta` 指数与 `q` 位移同时反号；本卷固定正号，故 `m`-相位的 `24` 次根与 `\chi^m(T)` 一致。
- `p_1(TM)` 消失时模权为 `m/2`；`24` 次单位根的作用来自 `\eta` 的乘子 `e^{2\pi i/24}` 的 `m` 次幂。Witten 属的角色与解析范畴 `Z` 的角色不一定相同（Witten 属按 `m/2` 权重和 `m` 的相位；解析 `Z` 按 `n` 的异常权重与 `\chi^n`），但两者的 24 次相位在 `n=m` 时一致。

#### (b4) 圆环自旋结构与 `\mathrm{MP}_2(\mathbb Z)`

- `g=1`：`H_1(\Sigma;\mathbb F_2)=\mathbb F_2^2` 上有 `2^2=4` 个二次型；按 `Arf` 分：3 偶、1 奇（输入事实；二次型枚举见 V1）。`\mathrm{MP}_2(\mathbb Z)` 是 `\mathrm{SL}_2(\mathbb Z)` 的 metaplectic 双覆盖，作用为置换三个偶结构并固定唯一的奇结构；这与 `\mathrm{SL}_2(\mathbb Z)` 在 `\mathbb F_2^2` 上（模 2）的作用一致：`\mathrm{SL}_2(\mathbb F_2)\cong S_3` 置换三个非零向量（偶结构），固定零向量对应的奇结构（按标准归一化；等价地按二次型 Arf 分类）。
- **R vs NS**：Ramond 边界条件周期，费米子有零模（圆环上 `\mathrm{Cl}_1` 零模，基态简并/超迹可非零）；Neveu–Schwarz 反周期，无零模，模展开为半整数，真空能移位。`\mathrm{MP}_2` 的 T 变换与 S 变换会交换 R/NS 扇区，这是 `\eta`/Pfaffian 乘子的来源。

### (c) 中间结果与最终量

- `H_\pm`、`\tau=(x+it)/(2\pi r)`、`q=e^{2\pi i\tau}`、`Z=\operatorname{sTr}(q^{H_+}\bar q^{H_-})`；
- `\mathrm{SL}_2(\mathbb Z)` 作用 `(r,\tau)\mapsto(r|c\tau+d|,\frac{a\tau+b}{c\tau+d})`；
- `\eta` 乘子 `\chi`、`o_n=24/\gcd(n,24)`、`w_+=\frac n2,w_-=-\frac n2`（权零参考）；
- `\mathrm{Pf}^{\otimes n}` 与 `\chi^n`、`\mathrm{Pic}\cong\mathbb Z/24`；
- `N=(0,1)` 的 `Q^2=H_+`、`\mathbb R^{2|1}` 群律与超半群；
- Witten 属的特征级数、`W_k(TM)`、`p_1=0` 时权 `m/2` 与 24 次相位；
- `g=1` 自旋结构 3 偶/1 奇与 `\mathrm{MP}_2` 置换。

### (d) 验证

1. **自旋结构独立计数**：由 `V=\mathbb F_2^{2g}` 的二次型枚举，`g=1` 得 `(4,3,1)`，`g=2` 得 `(16,10,6)`，`g=3` 得 `(64,36,28)`；与输入 `4/3/1` 一致，且 `Arf` 约定为 `0=偶,1=奇`，无弄反（SC2）。
2. **模权/相位独立核对**：`\eta(\tau+1)=e^{\pi i/12}\eta(\tau)=e^{2\pi i/24}\eta(\tau)`；故 `\eta^n` 的 T 相位为 `e^{2\pi i n/24}=\chi^n(T)`。`\eta` 的权由标准变换 `1/2`，故 `w_+=n/2`、`w_-=-n/2`；`o_n` 由加法群 `\mathbb Z/24` 直接求阶 `24/\gcd(n,24)`，与 `\chi^n(T)` 的相位阶一致（SC1）。
3. **`\mathrm{SL}_2` 几何独立核对**：`T` 下 `(r,\tau)\mapsto(r,\tau+1)` 对应同一环面；`S` 下 `\tau\mapsto-1/\tau` 需 `r\mapsto r|\tau|`，否则格 `2\pi r(\mathbb Z+\tau'\mathbb Z)` 不等距；由此模性变换的权重/乘子必须与 `\eta^n` 的 `q^{n/24}` 位移相容，V2 的 `rP` 分数部分 `n/24` 正是这一 `q`-位移（SC3）。
4. **Witten 属核对**：`\widehat A` 因子在 `q\to0` 给出 Dirac 指标；`p_1=0` 时模权为 `m/2`，与 `\eta` 权 `1/2` 的 `m` 次幂一致；`q`-系数指标由 Atiyah–Singer 独立计算，24 次相位与 `\chi^m(T)` 一致。
5. **数值核对**：V3 的 `n=7,8,18` 得 `o=(24,3,4)`、`w_+=(7/2,4,9)`、`w_-=(-7/2,-4,-9)`；`\rho(8)=1/3` 与 `\eta^8` 的 `q^{8/24}` 一致（与 V5 的 `\rho=1/3` 一致）。

---

## 5. M4｜二维解析范畴、模权定理与整模形式实现

### (a) 出发点

1. `\mathrm{qft}^n` 的对象是连续族 `(H_+^{(r)},H_-^{(r)})`（`r>0`）满足反射正定、半群表示、Clifford 超迹与模性；`\mathrm{sqft}^n` 的对象是 `(H_+^{(r)},Q(r))`（反射正定、超半群、模性，`Q` 与两支算符满足 `Q^2=H_+`）。这些是题面输入的定义骨架，谱/同伦型/比较映射由我们重建。
2. **标准结果 (R)**：离散谱的 Fredholm/解析指标；McKean–Singer 超迹的 `t`-无关性；`\eta` 的 q-乘积与模变换；弱全纯模形式的定义；TMF 的边同态（`\pi_*\mathrm{TMF}\to\mathrm{MF}^{\mathbb Z}`）。
3. 模性条件来自 `\mathrm{SL}_2(\mathbb Z)`/`\mathrm{MP}_2(\mathbb Z)` 对环面参数化与异常 `\chi^n`（M3）；整性来自 `q`-展开的系数与 `\eta^n` 的 24 次相位。

### (b) 计算

#### (b1) `\mathrm{qft}^n` 与 `\mathrm{sqft}^n` 的完整定义、谱与同伦型

- **`\mathrm{qft}^n` 对象**：固定 `\mathbb Z/2`-分次 `Cl_n`-模 `\mathcal H_n`（无限维可分）；连续族 `r>0\mapsto(H_+^{(r)},H_-^{(r)})` 的自伴算符，满足：
  1. **反射正定**：`\operatorname{sTr}` 与半群 `e^{-tH(r)+ixP(r)}` 的 Gram 矩阵半正定；
  2. **谱/迹类**：`e^{-tH_\pm^{(r)}}` 迹类/有适当 Fredholm 性；
  3. **Clifford 超迹**：`Z(r,\tau)=\operatorname{sTr}(q^{H_+}\bar q^{H_-})`，与 `Cl_n`-分次相容；
  4. **模性**：在 `\mathrm{MP}_2(\mathbb Z)` 三角与 `(r,\tau)` 作用下按 `\chi^n` 与模权变换（M3）。
- **`rP(r)` 的谱**：由 M3 的 `q`-幂移位与 `\eta` 归一化，`H_+` 的 `q`-指数落在 `\mathbb Z+n/24`（或带 `r` 的正负约定；本卷正号）。因此
  \[
  \operatorname{Spec}(rP(r))=\{k+n/24:k\in\mathbb Z\},\qquad
  \mathcal H_n=\widehat\bigoplus_{k\in\mathbb Z}H(k),
  \]
  `H(k)` 是 `rP` 的本征空间（`\mathbb Z/2`-分次 `Cl_n`-模），`rP` 谱离散、与 `r` 无关；分数部分 `n/24` 完全由 `n` 与 `\eta=q^{1/24}\prod` 的归一化决定。若采用反号度数约定，所有 `+n/24` 同时变 `-n/24`。
- **态射**：从 `r>0` 到 `\mathrm{PU}^\pm(\mathcal H_n)` 的连续映射（逐 `r` 共轭两个算符，保持分次/Clifford 结构）。`\mathrm{qft}^n` 的同伦型由该堆栈的 Borel 构造给出：`\mathrm{PU}^\pm(\mathcal H_n)` 比 `\mathrm{PU}(\mathcal H_n)` 多一个分次反转分量，
  \[
  \mathrm{PU}(\mathcal H_n)\simeq K(\mathbb Z,2),\qquad
  B\mathrm{PU}(\mathcal H_n)\simeq K(\mathbb Z,3),
  \]
  且 `\mathrm{PU}^\pm` 有 `\pi_0=\mathbb Z/2`、`\pi_2=\mathbb Z`；因此
  \[
  \mathrm{qft}^n\simeq B\mathrm{PU}^\pm(\mathcal H_n),\qquad
  \pi_1=\mathbb Z/2,\quad \pi_2=0,\quad \pi_3=\mathbb Z,
  \]
  且连接 `\pi_1` 与 `\pi_3` 的非平凡 k-不变量位于
  \[
  k\in H^4(K(\mathbb Z/2,1);\mathbb Z)\cong H^4(\mathbb{RP}^\infty;\mathbb Z)\cong\mathbb Z/2
  \]
  为非零类（来自分次反转的非平凡扩张；标准同伦论核对见 (d)）。
- **`\mathrm{sqft}^n`**：对象 `(H_+^{(r)},Q(r))`，`Q(r)` 奇自伴、`Cl_n`-线性，`Q(r)^2=H_+^{(r)}`，超半群 `e^{-tH_+}(1-\theta Q)`，反射正定，模性按 `\chi^n`；`H_-` 是 `2|1` 完整理论的反全纯支（在纯粹手征/N=(0,1) 全纯情形取 `H_-=0`，此时 M3 的 `Z` 只依赖 `q`）。

#### (b2) `\mathrm{sqft}^n` 到 `K^n((q))` 与模权定理

- **映射**：`Z(q)=\operatorname{sTr}(q^{H_+})`（`\bar q`-无关时）给出 `q`-级数；`Cl_n`-模的 Grothendieck 类与 `Q` 的 Fredholm 指标给出 `K^n(pt)\otimes\mathbb Z((q))` 的元素，即 Tate 曲线上的椭圆上同调 `K^n((q))`（`K^n((q))\cong K^n(pt)\otimes\mathbb Z((q))` 的 q-展开表述）。使用超对称 `Q^2=H_+`：对任意 `t>0`
  \[
  \operatorname{sTr}(q^{tH_+}\bar q^{H_-})=
  \operatorname{sTr}(q^{tQ^2}\bar q^{H_-})
  \]
  与 `t` 无关（McKean–Singer）；取 `t\to0` 或 `t\to\infty` 显示 `\bar q` 的依赖由 `Q`-配对消去（若 `H_-` 与 `Q` 对易且非零谱成对），故得到 `\bar q`-无关的全纯 `q`-级数；在适当的完整定义下 `Z` 的系数为整数。
- **`\eta`-归一化与模权定理**：由 M3，正度数 `Z` 的 `q`-开头为 `q^{n/24}` 乘以整数级数；`\eta^n=q^{n/24}\prod(1-q^m)^n`。因此
  \[
  \frac{Z}{\eta^n}\in q^0\mathbb Z[[q]]
  \]
  具有整 `q`-展开（若 `Z` 的系数整）。模权定理：`Z/\eta^n` 是弱全纯模形式（上半平面全纯、q-展开整系数、在尖点至多极点），其权为 `w(Z)-n/2`；等价地 `\eta^n Z` 权为 `w(Z)+n/2`。弱全纯（weakly holomorphic）指允许在尖点有有限阶极点（负 `q` 幂），但仍全纯于 `\mathbb H`；整 `q`-展开是 `\mathrm{MF}^{\mathbb Z}` 的系数条件。此定理把解析数据映射到 `K^n((q))` 并给出模形式 q-展开。
- **整模形式实现的构造**：给定 `f=\sum_{j\ge0}a_j q^j\in\mathrm{MF}^{\mathbb Z}`，权 `w`，取 twist degree `n=2w`（于是 `\eta^n` 的权 `n/2=w`）。令
  \[
  Z(q)=f(q)\eta(q)^n=q^{n/24}\sum_{j\ge0}A_j q^j,
  \]
  则 `H_+` 的本征值取 `k+n/24`，`H(k)` 的“重数”取 `A_k`（即 `f\eta^n` 的系数，正是符号表定义的 `a_j`）。在非负 `A_k` 情形构造 `H(k)` 为 `A_k` 维 `Cl_n`-模，`H_+` 对角作用，反射正定由 `H_+\ge0` 保证；若某些 `A_k<0`，不能令 `A_k` 为普通 Hilbert 空间维数（只能作为超维数/虚拟模），构造在该步失效。
- **与 `\mathrm{TMF}` 边同态的关系**：`\eta^n Z` 或 `Z/\eta^n` 的 q-展开属于 `\mathrm{MF}^{\mathbb Z}`；`\pi_*\mathrm{TMF}` 到 `\mathrm{MF}^{\mathbb Z}` 的边同态（按权 `k` 对应同伦度 `2k`）给出 q-展开。解析实现若能对所有 `\mathrm{MF}^{\mathbb Z}` 给出 QFT，将给出边同态的截面/满射候选；但本卷的 `E_4\eta^8` 有负系数 `a_3=-5760`，普通 Hilbert 重数解释失败，故仅用解析范畴（不允许虚拟态/额外自由度）不能证明主猜想；且 `\mathrm{TMF}` 还包含 `\mathrm{MF}^{\mathbb Z}` 看不到的 torsion 与模形式之外的粘合信息。因此“主猜想仅用解析范畴定义时是否还成立”：**作为主猜想的完整陈述不成立/至少未被证明**；解析范畴的 `Z` 只给出 q-展开侧，需 bordism/fully extended 的粘合与 torsion 才能到达 `\mathrm{TMF}`。

#### (b3) 诚实性：形式步骤与可能不成立的假设

- **形式步骤**：由模性推出 `q`-指数在 `\mathbb Z+n/24`；由 `\eta` q-乘积作除法得到整 `q`-展开；由 McKean–Singer 得 `\bar q`-无关；由 `E_4`/`\eta` 的乘法得 V5 的系数。这些是形式/代数可核对的。
- **可能不成立的假设**： (i) 所有 `A_k` 非负（`E_4\eta^8` 的 `a_3=-5760` 直接反例）；(ii) 任意弱全纯模形式都可由反射正定普通 Hilbert 空间实现（需要正定性/非负重数，负系数需虚拟/超结构）；(iii) 解析数据自动满足 bordism 粘合/fully extended 公理（未证）；(iv) `\mathrm{TMF}` 边同态满射且无 torsion 障碍（torsion 与积分性未由 q-展开解决）。
- 若 `a_k<0`：它不能作为“模的重数”（普通 Hilbert 维数）解释；只能作为 `\mathbb Z/2`-分次超迹/虚拟模的系数。要恢复真实 Hilbert 空间，需要加入成对偶/奇态或改变构造（例如允许奇态贡献负超迹、张量辅助理论、或改用由 `f` 的导数/插入算符构造）。

### (c) 中间结果与最终量

- `rP` 谱 `\{k+n/24\}`、`H(k)` 分解、`\mathrm{qft}^n\simeq B\mathrm{PU}^\pm`、`\pi_1=\mathbb Z/2,\pi_2=0,\pi_3=\mathbb Z`、非零 k-不变量；
- `\mathrm{sqft}^n\to K^n((q))`、`Z/\eta^n` 弱全纯整模形式、McKean–Singer `\bar q`-无关；
- 实现构造 `Z=f\eta^n`、`n=2w`、`A_k` 重数要求非负；
- `E_4\eta^8` 的 `(1,232,260,-5760)` 与负系数障碍；
- 与 `\mathrm{TMF}` 边同态/torsion 的关系。

### (d) 验证

1. **McKean–Singer 独立核对**：`\frac d{dt}\operatorname{sTr}(e^{-tQ^2}\bar q^{H_-})=-\operatorname{sTr}(Q^2e^{-tQ^2}\bar q^{H_-})` 的迹为超交换子迹 0（`Q` 与 `H_-` 对易）；故超迹与 `t` 无关，支持 `\bar q`-无关与指标公式。另一条路线：`t\to\infty` 只留 `\ker Q`，`t\to0` 给出热核局部指标，二者同值。
2. **q-指数核对**：`\eta^n=q^{n/24}\prod(1-q^m)^n` 给出最低幂 `n/24`，与 V2 的 `rP` 分数部分一致；`n=8` 得 `1/3`，与 V5 的 `\rho=1/3` 一致（SC1(δ)/SC3）。
3. **Clifford/同伦核对**：`\mathrm{PU}(\mathcal H)\simeq K(\mathbb Z,2)`，`B\mathrm{PU}^\pm` 的 `\pi_1,\pi_3` 与纤维列/Serre 谱序列的 `H^4(\mathbb{RP}^\infty;\mathbb Z)=\mathbb Z/2` 一致；非零 k-不变量为 `\mathbb Z/2` 生成元（见 M1 的同伦群核对）。
4. **乘积系数独立核对**：V5 用 `E_4=1+240\sum\sigma_3 q^m` 与 `\prod(1-q^m)^8` 两条级数相乘；`\sigma_3(1)=1,\sigma_3(2)=9,\sigma_3(3)=28` 给出 `E_4=(1,240,2160,6720)`；`\prod(1-q^m)^8=(1,-8,20,0)`；乘得 `(1,232,260,-5760)`，故 `a_3<0` 且 SC5 的“符号检查”通过（标记 `a3_nonnegative=false`）。
5. **模权核对**：`\mathrm{wt}(E_4\eta^8)=4+8/2=8`；按 `\eta^8` 加权的定义 `w_+(8)=4`，故 `8=\mathrm{wt}(E_4)+w_+(8)`，与 `Z=f` 权 4 的约定一致（见 §9 的题面歧义记录）。
6. **低度退化**：`n=0,w=0` 时 `rP` 谱为整数、`Z/\eta^0=Z`，实现退化为整权 0 模形式；`f=1` 给平凡理论，模性/反射正定退化为普通二维拓扑/自由理论。

---

## 6. M5｜二维 bordism、degree twist 与几何应用

### (a) 出发点

1. `\mathrm{EBord}_2` 的对象是带半径与自旋结构的圆 `S^R_r,S^{NS}_r`，态射是平坦自旋曲面（带测地边界）；`\mathrm{EBord}_{2|1}` 加上奇坐标 `\theta` 与超圆柱/超环面。平坦度与测地边界严格限制了哪些曲面可作态射（Gauss–Bonnet，见 (d)）。
2. **标准结果 (R)**：复 Clifford 分类与 Morita 等价（`Cl_{n,n}\cong\operatorname{Mat}_{2^n}(\mathbb C)`）；Pfaffian 线丛与 `\eta` 的 24 阶异常；自旋结构二次型计数；二维 CFT/超共形场论的标准结构（作为构造动机，不当作待证结论）。
3. degree `n` twist 在 2\|1 由自由圈 Clifford 代数 `Cl(L_r\mathbb R^n)` 与 `\mathrm{Pf}^{\otimes n}` 给出；限制到零模给出 `Cl_n`-模（与 1\|1 相容）。

### (b) 计算

#### (b1) 对象、态射、生成元、复合律；自旋结构与平坦度

- **对象**：`S^R_r`（Ramond，周期）、`S^{NS}_r`（Neveu–Schwarz，反周期），`r>0`；2\|1 另有超圆 `(r,\theta)`（按奇坐标扩展）。
- **态射**：平坦定向自旋曲面，边界为带测地边界的上述圆；基本例子是平坦圆柱（高度 `t>0`、半径 `r`、边界自旋结构）、超圆柱（加 `\theta`）以及闭平坦环面（由圆柱两端粘合，作为 trace/闭合态射）。**平坦 + 测地边界排除 pants 与高亏格闭曲面**：对紧致平坦曲面带测地边界，Gauss–Bonnet 给出 `2\pi\chi=\int K+\int_{\partial}k_g=0`，故 `\chi=0`；pants 有 `\chi=-1`，`g\ge2` 闭曲面 `\chi=2-2g<0`，均不可能；只有圆柱（`\chi=0`）与环面（`\chi=0`）允许。
- **生成元与复合**：圆柱 `C(r,t)`：复合为粘合高度 `t+t'`（同一半径；若半径不同需匹配/缩放）；环面：两个周期方向由半径 `r` 与模参数 `\tau` 描述，粘合给出 `\tau` 的模变换；超圆柱 `(r,\tau,\theta)`：复合按 `\mathbb R^{2|1}` 群律（偶坐标平移含 `\theta_1\theta_2`，奇坐标相加），再由 `\mathrm{MP}_2` 提升施加模性。圆环自旋结构：`g=1` 共 4 个，3 偶/1 奇；`\mathrm{MP}_2` 置换偶、固定奇（与 M3(b4) 一致）。平坦度量禁止非零曲率/非测地边界的配边（如任意高亏格曲面），故 `\mathrm{EBord}_2` 的态射生成元非常少。

#### (b2) degree `n` twist 在生成元上的取值

- **一般原则**：degree `n` twist 是 `\mathrm{EBord}_{2|1}\to\mathrm{Alg}` 的可逆函子 `\alpha_n`；在带自由圈的空间上取 `Cl(L_r\mathbb R^n)`，在自旋椭圆曲线上取 `\mathrm{Pf}^{\otimes n}`；在圆/圆柱/超圆柱/环面上按边界条件（NS/R）与手征性取值；乘法性来自 Clifford 张量积与线丛张量积。
- **自由圈 Clifford 代数**：`L_r\mathbb R^n\cong\mathbb R^n\oplus\bigoplus_{k\ge1}\big(\mathbb R^n\cos(2\pi kx/r)\oplus\mathbb R^n\sin(2\pi kx/r)\big)`（或复 Fourier 模 `k\in\mathbb Z`）。NS 反周期性只保留半整数模；R 周期性保留整数模，包含零模 `k=0` 的 `\mathbb R^n`。Clifford 代数分解为
  \[
  \mathrm{Cl}(L_r\mathbb R^n)\simeq
  \begin{cases}
  \mathrm{Cl}_n\ \widehat\otimes\ \bigotimes_{k\ge1}\mathrm{Cl}_{n,n}, & \text{R 扇区（含零模）},\\[1mm]
  \widehat\bigotimes_{k\ge1/2?}\mathrm{Cl}_{n,n}\ \text{（按 NS 半整数配对）}, & \text{NS 扇区}.
  \end{cases}
  \]
  每个模式对给 `2n` 个反交换生成元，即 `\mathrm{Cl}_{n,n}`；当 `n=1,2,3` 时 `\dim\mathrm{Cl}_{n,n}=2^{2n}=4^n=(2^n)^2`，`\mathrm{Cl}_{n,n}\cong\operatorname{Mat}_{2^n}(\mathbb C)` Morita 等价于 `\mathbb C`（SC4(e)）。
- **手征性与 NS/R**：手征性由自旋结构决定：R 周期扇区含零模 `Cl_n`，保留手征零模；NS 反周期扇区无零模，所有模半整数，真空能移位由 `\eta` 给出。`Pf` 的符号在 R/NS 不同（Pfaffian 的周期性：`\mathrm{Pf}` 的 24 次乘子/`\eta`）。
- **生成元上的完整取值（表）**：
  | 生成元 | `\alpha_n` 的取值 |
  |---|---|
  | 点 / 切片 | `Cl_n`-模结构（`Cl_n` 作为分次代数对象） |
  | 偶圆柱 `C(r,t)` | `e^{-tH(r)}`（Cl_n-线性） |
  | 超圆柱 `(r,\tau,\theta)` | `e^{-tH_+}(1-\theta Q)`（`Q^2=H_+`），奇坐标按超半群 |
  | NS 圆 `S^{NS}_r` | `Cl(L_r\mathbb R^n)` 的 NS 反周期表示（半整数模，无零模） |
  | R 圆 `S^R_r` | `Cl(L_r\mathbb R^n)` 的 R 周期表示（整数模，含 `Cl_n` 零模） |
  | 环面 `T^2` | Clifford 超迹 `\operatorname{sTr}` 与 `\mathrm{Pf}^{\otimes n}` 的 Pfaffian 因子；模参数 `\tau` 下按 `\eta^n`/`\chi^n` 变换 |
  | 超环面 | 加入 `Q` 的超迹与奇坐标积分/超共形变换 |
- **Pfaffian 与 Fourier 模式**：`\mathrm{Pf}` 作为 `\mathbb H//\mathrm{MP}_2(\mathbb Z)` 的生成线丛，其张量幂 `\mathrm{Pf}^{\otimes n}` 的异常为 `\chi^n`；自由圈模式分解的每个 `\mathrm{Cl}_{n,n}` 因子 Morita 平凡，故大块模式只贡献稠密/有限秩部分，真正保留的拓扑/异常由零模 `Cl_n` 与 `\mathrm{Pf}^{\otimes n}` 捕获。

#### (b3) 限制映射、Morita 与手征模性

- **限制映射**：
  \[
  \mathrm{QFT}^n_2\to\mathrm{qft}^n,\qquad
  \mathrm{QFT}^n_{2|1}\to\mathrm{sqft}^n.
  \]
  由把平坦自旋曲面限制到圆/圆柱/环面得到 `(H_\pm)` 与 `(H_+,Q)`，保留反射正定、半群/超半群、Clifford 超迹与模性。**是否满射/等价**：按字面定义，限制映射不是显然满射，也不是已证等价；`qft^n`/`sqft^n` 是满足解析公理的较大类，一般对象未必能延拓为 `\mathrm{EBord}_2`/`\mathrm{EBord}_{2|1}` 的完整 glued functor（缺少 pants/高亏格配边数据，且在平坦度约束下这些数据并非由解析公理自动生成）。在适当 completion/fully extended 定义下，预期存在比较/等价（主猜想的一部分），但这是**带草图的假设/猜想**，不是本卷可证的定理。忠实性：限制到圆的数据可区分理论（至少在闭合可观察量意义下），但满射性不成立/未证。
- **Morita 等价**：`\mathrm{Cl}_{n,n}\cong\operatorname{Mat}_{2^n}(\mathbb C)\sim_{\text{Morita}}\mathbb C`；因此 Fourier 非零模式在 Morita 意义下可忽略，限制到零模给出 `Cl_n`-模；这解释了 `Cl(L_r\mathbb R^n)` 与 `Cl_n` 通过 Morita/限制相联系而非常同构（题面 H1/H3 的提醒）。
- **手征场的模性条件**：手征（`H_-=0`）时 `Z(q)=\operatorname{sTr}(q^{rP})` 只含 `q`；模性要求 `Z/\eta^n`（或 `\eta^n Z` 按约定）在 `\mathrm{MP}_2` 下为弱全纯模形式，乘子与 `\chi^{\pm n}` 相容；这正是 M3/M4 的模性条件在 bordism 侧的体现。

#### (b4) 实结构、torsion、椭圆 Thom 类、loop group 与 fully extended

- **实结构**：定向反转与复共轭给出 `KO/KR`/`KO((q))` 细化；`\mathrm{Pf}^{\otimes n}` 的实形式与 `\eta` 的实乘子给出 `KR` 的 8 周期；Witten 属的实版本（实椭圆上同调）预期细化 `\mathrm{TMF}`。
- **torsion 不变量与 universal elliptic Thom class**：超环面模空间函数（Eisenstein、`\eta`、`\Delta`）产生取值于模形式的 torsion 类；universal elliptic Thom class 预期是 `\psi:\mathrm{EBord}^{string}_2\to\mathrm{TMF}` 的 orientation，其在 `X` 上的族版本给出椭圆 Thom 同构；loop group 的中心扩张（由 `W_3`/Pfaffian 异常）控制 twisted 版本。
- **fully extended 2\|1**：需要把 `\mathrm{EBord}_{2|1}` 向下延伸为 2-范畴（边界/切割/粘合），目标需 3-范畴/谱的 fully extended 几何模型（如 `2`-dimensional extended TQFT 的目标 3-范畴）；目前没有完整的定义与构造，仍是开放问题。缺失部分包括：3-范畴目标的严格模型、超共形/超黎曼结构的 gluing、异常线丛的高阶 coherence、以及 torsion/实/等变版本的系统包含。

### (c) 中间结果与最终量

- `\mathrm{EBord}_2` 对象/态射：只有圆柱、环面与超版本；pants/高亏格被平坦度+测地边界排除（Gauss–Bonnet `\chi=0`）。
- degree `n` twist 生成元取值表；`\mathrm{Cl}(L_r\mathbb R^n)\simeq\mathrm{Cl}_n\otimes\bigotimes\mathrm{Cl}_{n,n}`（R）与 NS 半整数版本；`\mathrm{Cl}_{n,n}` Morita 平凡。
- 限制映射 `\mathrm{QFT}^n_{2|1}\to\mathrm{sqft}^n` 存在但非满射/非已证等价。
- 实结构/torsion/Thom/loop group 的预期关系与 fully extended 的缺口。

### (d) 验证

1. **平坦度/Gauss–Bonnet 核对**：紧致平坦曲面带测地边界 `K=0,k_g=0`，`2\pi\chi=0` 推出 `\chi=0`；pants `\chi=-1` 与 `g\ge2` 闭曲面 `\chi<0` 均不可能；环面/圆柱 `\chi=0` 允许。这独立于构造，排除 H6 警告的错误态射。
2. **`\mathrm{Cl}_{n,n}` 核对**：`\dim=2^{2n}=(2^n)^2` 为平方，`\mathrm{Cl}_{n,n}\cong\operatorname{Mat}_{2^n}(\mathbb C)` Morita 等价于 `\mathbb C`；与 SC4(e) 的 `n=1,2,3` 计算 `4,16,64` 一致。
3. **自旋结构核对**：`g=1` 的 4/3/1 与 M3(b4)、V1 一致；`\mathrm{MP}_2` 对偶/奇的置换一致。
4. **异常/模性核对**：`\mathrm{Pf}^{\otimes n}` 的 `\chi^n` 在 `T` 下相位 `e^{2\pi i n/24}`，与 `\eta^n` 的 T 相位一致；`\mathrm{Pf}` 在 NS/R 的符号与 `\eta` 的 q-位移相容；`n=0` 时 twist 退化，Fourier/Morita 构造退化为平凡。
5. **限制/Morita 核对**：非零模式 `\mathrm{Cl}_{n,n}` 的 Morita 平凡性保证限制到零模 `Cl_n` 与 1\|1 的 twist 一致；手征模性回到 M4 的模权定理，独立验证了同一 `n/24` 位移。

---

## 7. M6｜综合：TMF、等变性与开放问题

### (a) 出发点

1. 主猜想（Stolz–Teichner）：对每个整数 `n` 与光滑流形/堆积 `X`，存在交换三角形把 string 流形的 bordism 经拓扑指标映到 `\mathrm{TMF}^{-n}(X)`，把 `-n` 次 fully extended 二维超对称场论经 quantize/cocycle 映到同一目标；负 `n` 时空流形唯一，内容为 cocycle 映射的存在性。等变版本：紧 Lie 群 `G`、level `[\ell]\in H^4(BG;\mathbb Z)`，取值于 `\ell`-twisted `G`-等变 TMF，`X//^\nabla G` 实现等变结构。
2. **标准结果 (R)**：`\mathrm{TMF}` 的经典周期性（`\Delta^{24}` 可逆给出 576 周期；有理/模形式侧 `\Delta` 权 12、度 24 给出 24 周期）；TMF 与 `\mathrm{MF}^{\mathbb Z}` 的边同态（q-展开）；`\mathrm{TMF}^{-n}` 与 elliptic cohomology 的低层关系；`KO((q))`、`\mathrm{KR}`；2-等变结构的比较（来自 `\mathbb Z/2` 的 `\mathrm{MP}_2` 作用）。
3. 二维解析范畴的模权与实现（M3/M4）、bordism twist（M5）、1\|1/2\|1 的 K-理论（M1/M2）作为输入到 M6 的组件；需要检查度数/符号一致性。

### (b) 计算

#### (b1) 主猜想、等变版本、TMF 指标与周期性

- **交换三角形**：记 `\mathrm{EBord}^{string}_n(X)`（string 流形 `M\to X`）与 `\mathrm{QFT}^{-n}_{2|1}(X)`；有
  \[
  \begin{array}{ccc}
  \mathrm{EBord}^{string}_n(X) & \xrightarrow{\text{topological index}} & \mathrm{TMF}^{-n}(X)\\[1mm]
  \downarrow{\scriptstyle \text{quantize}} && \uparrow{\scriptstyle \text{cocycle}}\\[-1mm]
  \mathrm{QFT}^{-n}_{2|1}(X) & & 
  \end{array}
  \]
  （等价地写三角形把 quantize + cocycle 与拓扑指标等同）。等变版本把 `E` 换成 `G`-等变/带 level `\ell` 的对象，目标为 `\mathrm{TMF}^{\ell}_G(X)`，背景场为 `X//^\nabla G`。
- **TMF 指标定理**：拓扑指标（string orientation）与解析指标（Dirac/loop Dirac 的指标）在 `\mathrm{TMF}^{-n}(X)` 中相等；对 `X=pt` 给出 Witten 属 `\varphi_W(M)` 与解析配分函数的等同；family/equivariant 版本给出族指标定理的 TMF 提升。
- **2-等变结构**：`\mathrm{MP}_2(\mathbb Z)` 的双覆盖与 `\mathbb Z/2` 的角色（自旋结构置换、`\eta` 乘子）在比较映射中体现为 2-等变/level 结构；它保证 `\chi^n` 与 `\eta^n` 的 24 次相位一致，并是 `\mathrm{TMF}` 对比 `KO((q))`/`\mathrm{MF}^{\mathbb Z}` 的关键。
- **`\pi_*\mathrm{TMF}` 的经典周期性**：有理（模形式）侧 `\pi_{2k}\mathrm{TMF}\otimes\mathbb Q\cong\mathrm{MF}_k`，`\Delta` 权 12 给出度 24 的周期；整系数/2-primary torsion 侧 `\Delta^{24}`（度 `24\cdot24=576`）是单位，`\mathrm{TMF}` 为 576-周期。对手征场论：`\mathrm{G}^{24}`/`\Delta^{24}` 的可逆性给出 TMF-指标的分次周期，模 24 的异常相位与模 576 的完整周期性对应，说明为什么只看 `q`-展开（周期 24 的权）会丢失 torsion 信息。

#### (b2) 分类表：定理/草图/猜想/该定义下不成立/无定义

| 结论/对象 | 状态 | 理由/本卷位置 |
|---|---|---|
| 1 维 QM 的 `\mathrm{QM}\simeq BPU\simeq K(\mathbb Z,3)` | **已证定理**（标准结果 + 本卷推导） | Kuiper/纤维列；M1 |
| 1 维 `N=1` 与 `K_n`/ABS 指标定理 | **已证定理**（点/谱层面） | ABS、McKean–Singer、AS；M1 |
| 1\|1 degree twist 与 `\mathrm{QFT}^n_{1|1}` 的比较 | **已证/带证明草图**（层次依赖定义；点/谱已证，families caveat） | M1/M2 |
| 二维解析范畴的模权定理 | **已证定理**（在该解析定义下） | `\eta` 归一化、McKean–Singer；M3/M4 |
| 每个整模形式由解析理论实现 | **带假设/部分成立**：需非负系数；`E_4\eta^8` 的 `a_3<0` 使普通 Hilbert 重数构造失败 | M4；V5 |
| `\mathrm{QFT}^n_{2|1}\to\mathrm{sqft}^n` | **带草图的假设/猜想**（非已证满射/等价） | M5(b3)；缺少 glued/fully extended 构造 |
| fully extended 2\|1 版本 | **无完整定义/开放问题** | 需 3-范畴目标与 gluing；M5(b4) |
| 等变 `G` 版本与 `\mathrm{TMF}^{\ell}_G` | **猜想/带草图假设** | 例外/等变 Thom 类与 superconnection 未完成；M2/M6 |
| `\mathrm{TMF}` 边同态 `\pi_*\mathrm{TMF}\to\mathrm{MF}^{\mathbb Z}` 满射性 | **猜想/未证**（torsion、负系数与积分性障碍） | M4(b2) |
| `\mathrm{TMF}` 经典周期性 | **已证定理**（R；576 周期，`\Delta^{24}` 单位） | 标准结果；独立核对见 (d) |
| 实结构细化 `KO/KR` | **部分/带草图** | 实 K-理论标准，完整 TMF 实结构未完成；M2(b3) |
| 手征场论群完备化与 TMF | **猜想**（主猜想核心） | M6(c) |

#### (b3) 手征场论群完备化与 fully extended 的关系

- 手征（`H_-=0`）二维场论的群完备化：由不交并/张量积得到的分次半环，经群完备化（允许形式差/可逆对象）应给出 `\mathrm{TMF}` 的几何模型；这是主猜想/ST 纲领的核心。**证明状态**：目前只有部分结果——解析侧给出模形式 q-展开与实现（M4），bordism 侧给出生成元 twist（M5），但“群完备化后的手征场论 ≃ TMF”仍未证明（猜想/带草图假设）。
- **为什么 fully extended 关键**：非 extended 的解析数据（`Z(q)`、`\eta^n` 归一化）只看到 `q`-展开侧的 `\mathrm{MF}^{\mathbb Z}`/`\mathrm{KO}((q))` 的一部分；`\mathrm{TMF}` 还包含：
  1. torsion 类（不来自模形式 q-展开）；
  2. 高维粘合/高阶 coherence（pants/高亏格/闭曲面上的 TQFT 赋值，虽在 `\mathrm{EBord}_2` 平坦版本被限制，但在 fully extended 中通过切割/粘合恢复）；
  3. 等变/实结构/异常线丛的高阶 coherence。
  fully extended 2\|1 版本把边界/切割/粘合纳入，才能把 `KO((q))`/`\mathrm{MF}^{\mathbb Z}` 的 q-展开提升到 `\mathrm{TMF}` 的完整谱。

### (c) 最终总结：输入/推导/开放问题与未来方向

- **输入**：主猜想框架、等变版本、`\mathrm{Pic}\cong\mathbb Z/24`、`g=1` 自旋计数 4/3/1、`\chi(T)=1` 归一化、标准事实清单。
- **推导**：`QM`/`SQM_n`/`qft^n`/`sqft^n` 的同伦型与谱；`H_\pm` 与 `Q^2=H_+`；`\eta`/`\chi`/`w_\pm`/`o_n`；`rP` 谱 `k+n/24`；McKean–Singer/模权定理；V1–V5 全部数值；`\mathrm{Cl}_{n,n}` Morita；`E_4\eta^8` 的系数与负号。
- **开放问题**：(1) 完整构造 `\mathrm{QFT}^n_{2|1}` 到 `\mathrm{TMF}^{-n}` 的 bordism functor 与比较等价；(2) fully extended 2\|1 的 3-范畴目标与超共形 gluing；(3) 负系数/虚拟模的严格几何解释与反射正定实现；(4) 等变、实结构、torsion 与 orbifold 版本的 `\mathrm{TMF}^{\ell}_G`/`KO/KR` 构造；(5) 无限秩 superconnection 与族指标/连续定义的严格分析基础。
- **至少三条最值得继续做的方向**：
  1. 构造 fully extended 2\|1 的目标 3-范畴（含超共形结构、异常线丛 coherence），并证明限制到 `\mathrm{EBord}_{2|1}` 恢复主猜想；
  2. 解决负系数障碍：发展虚拟/派生 Hilbert 空间或带插入算符的解析实现，使任意整模形式（含 `E_4\eta^8`）有反射正定实现；
  3. 严格化 `\mathrm{QFT}^n_{2|1}\to\mathrm{sqft}^n` 与 `\mathrm{TMF}` 边同态的满射性/核，处理 torsion、实结构 `KO/KR` 与等变 level `\ell` 版本。

### (d) 验证

1. **度数/符号一致性核对**：M1 的 `Cl_n`、M3 的 `\eta^n`/`\chi^n`、M4 的 `q^{n/24}`、M5 的 `\mathrm{Pf}^{\otimes n}` 全部使用同一个正度数约定；对 `n=7,8,18` 的 `o_n`、`w_\pm` 与 V3 一致；Witten 属的 `m/2` 与解析 `n/2` 在 `n=m` 时 24 次相位一致；没有把 `n` 当流形维数 `m`。
2. **TMF 周期性核对**：`\Delta` 权 12/度 24；`\Delta^{24}` 度 576；有理侧 `\pi_{2k}\mathrm{TMF}\otimes\mathbb Q\cong\mathrm{MF}_k` 给出度 24 周期（`k\mapsto k+12` 经 `\Delta`），整系数 torsion 需要 `\Delta^{24}` 的 576 周期；两条独立路线（模形式权/同伦度）一致（R）。
3. **分类表自洽核对**：已证明项都有独立计算/标准验证；未证项明确标 G/开放，未把假设写成定理；SC6(β)/(γ) 自评表一致。
4. **数值最后核对**：`numbers.json` 由 `compute.py` 机算生成；V1–V5 与 SC1–SC6 全部断言通过（`python compute.py` 退出码 0）；`tool_log.md` 只记录 `PROMPT.md` 与 `sw_calc.py` 两次文件读取，无联网。

---

## 8. 数值验证（V1–V5）

### 归一化说明

- 报告的是解析范畴 `\mathrm{qft}^n`/`\mathrm{sqft}^n` 的 Clifford 超迹/谱，不是 Witten 属的 `Z`（Witten 属的 `m/2` 权与 24 次相位在 M3 单独讨论；二者 24 次相位在 `n=m` 约定下一致）。
- `q=e^{2\pi i\tau}`，`\eta=q^{1/24}\prod_{m\ge1}(1-q^m)`，权 `1/2`；`\chi(T)=e^{2\pi i/24}\leftrightarrow 1\bmod 24`。
- 自旋结构 `Arf=0` 偶、`Arf=1` 奇；`Cl_n` 复 `\mathbb Z/2`-分次，`e_i^2=+1`，偶 `n` 的不可约 Fock 模为 `\Lambda^\bullet\mathbb C^{n/2}`。
- 度数符号：正 `n` 用 `\eta^n`、`q` 位移 `+n/24`、`w_+=\frac n2,w_-=-\frac n2`（权零参考）；`-n` 全部反号。`H_-=0` 时 `H=P`、`rP=rH`。

### V1｜亏格 2,3 自旋结构计数（六个整数）

用 `H_1(\Sigma;\mathbb F_2)=(a_i,b_i)` 的二次型 `q`：由 `(q(a_i),q(b_i))\in\mathbb F_2^{2g}` 枚举（共 `2^{2g}` 个），`\operatorname{Arf}(q)=\sum_i q(a_i)q(b_i)\bmod2`；偶=`Arf=0`，奇=`Arf=1`。

| g | 总数 | 偶 (Arf=0) | 奇 (Arf=1) |
|---|---|---|---|
| 1（输入核对） | 4 | 3 | 1 |
| 2 | 16 | 10 | 6 |
| 3 | 64 | 36 | 28 |

校验：总 `2^{2g}`；偶+奇=总；偶-奇=`2^g`（`g=1:2, g=2:4, g=3:8`）；`g=1` 回到输入 4/3/1。**未把偶/奇弄反**：由 `Arf=0` 定义偶，`g=1` 的 3 个偶结构正是被 `\mathrm{MP}_2` 置换的三个。

### V2｜反常位移与手征谱（十二个有理数）

`rP` 的谱 `\{k+n/24:k\in\mathbb Z\}`；最小非负三个取 `k=0,1,2`。在 `H_-=0` 时 `0=\frac r2(H-P)` 推出 `H=P`，故 `H_+=\frac r2(H+P)=rH=rP`，`H` 的本征值 = `(rP` 本征值`)/r`。

| `(n,r)` | `rP` 三个最小非负本征值 | `H` 三个最小非负本征值 |
|---|---|---|
| `(7,3)` | `7/24, 31/24, 55/24` | `7/72, 31/72, 55/72` |
| `(8,5)` | `1/3, 4/3, 7/3` | `1/15, 4/15, 7/15` |

分数位移来源：`\eta^n` 的 q-乘积开头 `q^{n/24}`（标准 `\eta=q^{1/24}\prod`）；`Z/\eta^n` 整 q-展开迫使 `H_+` 谱落在 `\mathbb Z+n/24`；`rP` 独立于 `r`，`H` 带 `1/r` 标度。`(8,5)` 的 `1/3` 与 V5 的 `\rho=1/3` 一致。

### V3｜模权与反常特征的阶（九个有理数/整数）

`o_n=24/\gcd(n,24)`（`\chi^n(T)=e^{2\pi i n/24}` 的阶）；`w_+=n/2,w_-=-n/2`（权零参考，`\eta` 权 `1/2`）。

| n | `o_n` | `w_-` | `w_+` |
|---|---|---|---|
| 7 | 24 | `-7/2` | `7/2` |
| 8 | 3 | `-4` | `4` |
| 18 | 4 | `-9` | `9` |

核对：`\eta^n(T)` 相位 `e^{2\pi i n/24}` 与 `\chi^n(T)` 相同；`n=8` 时 `e^{2\pi i/3}` 阶为 3；`w_-=-w_+`；若改用 `-n` 度数约定，`o_n` 不变（`\chi^{-n}` 同阶），`w_\pm` 互换。

### V4｜复 Clifford 代数与不可约分次模（十二个整数）

`Cl_n`（`n` 偶）`\cong\operatorname{Mat}_{2^{n/2}}(\mathbb C)`，`\dim_{\mathbb C}Cl_n=2^n`；唯一不可约 `\mathbb Z/2`-分次模为 `\Lambda^\bullet\mathbb C^{n/2}`，总维数 `2^{n/2}`，偶/奇各 `2^{n/2-1}`，`sdim=0`。

| n | `\dim_{\mathbb C}Cl_n` | 不可约模总维数 | 偶分次维数 | 奇分次维数 | `sdim` |
|---|---|---|---|---|---|
| 2 | 4 | 2 | 1 | 1 | 0 |
| 4 | 16 | 4 | 2 | 2 | 0 |
| 6 | 64 | 8 | 4 | 4 | 0 |

核对：每行 `偶+奇=总`，`总^2=\dim Cl_n`（End 表示），`sdim=偶-奇=0`；`n=1,2,3` 的 `\mathrm{Cl}_{n,n}` 维数 `4,16,64`（平方 `2^2,4^2,8^2`，Morita 等价 `\mathbb C`）。

### V5｜`E_4\eta^8` 的 q-展开与重数符号（五个数 + 一个判断）

`\eta^8=q^{8/24}\prod(1-q^m)^8=q^{1/3}(1-8q+20q^2+0q^3+\cdots)`；`E_4=1+240q+2160q^2+6720q^3+\cdots`（`1+240\sum\sigma_3(m)q^m`）。

相乘：
\[
E_4\eta^8=q^{1/3}\big(1+232q+260q^2-5760q^3+\cdots\big),
\]
故
\[
\rho=\frac13,\qquad (a_0,a_1,a_2,a_3)=(1,232,260,-5760),
\]
`a3_nonnegative=false`。

解释：`a_0,a_1,a_2` 非负，但 `a_3<0`，因此不能把全部 `a_j` 解释为某个 `H(k)` 的普通（非负）重数；作为 `\mathbb Z/2`-分次超迹系数（偶-奇）才允许负值。这直接否定“仅用非负 Hilbert 维数/普通模重数”的朴素实现，需要在 M4(b3) 的构造中引入虚拟/超结构或修改构造。`E_4\eta^8` 模权 `4+8/2=8`；按 `\eta^8 Z` 定义 `w_+(8)=4`，故 `8=\mathrm{wt}(E_4)+w_+(8)`（取 `Z=E_4` 权 4；见 §9 记录）。

---

## 9. 自检记录（SC1–SC6）

### 修正/自查历史（先写什么、在哪对不上、改成什么）

1. **先写了** `H_\pm=H\pm P`（未带 `r/2`）并猜测 `rP` 谱为整数。在 SC3(δ)/SC5 对照 `\eta^8` 的 `q^{1/3}` 时对不上：整数谱无法产生 `q^{1/3}`。**改成** `H_\pm=\frac r2(H\pm P)`，并由 `\eta^n=q^{n/24}\prod` 得 `rP\in\mathbb Z+n/24`；`H_-=0\Rightarrow H=P`，`rP=rH`。SC3 通过。
2. **先写了** `w_+=n`（误把 `\eta` 权当 1）。与标准 Dedekind `\eta` 的权 `1/2` 及 `w_-=-w_+` 对不上；**改成** `w_+=n/2,w_-=-n/2`（权零参考）。SC1 通过。题面 SC5(d) 的文字“`E_4\eta^8` 的模权与 `w_+` 一致”在字面上若把 `w_+` 当作不含 `f` 的 `\eta^n Z` 权（`n=8` 时 4）会与 `E_4\eta^8` 的权 8 差一个 `f` 的权 4；这不是数值矛盾，而是约定/表述的歧义：按权可加性 `\mathrm{wt}(E_4\eta^8)=\mathrm{wt}(E_4)+w_+(8)=4+4=8`（等价于把 `Z` 取为 `E_4`，权 4）解释。
3. **先猜** `E_4\eta^8` 的系数全非负以符合“模的重数”；实际乘法得 `a_3=-5760`。SC5 的“若 `a_3<0`”分支被触发；**改成**诚实标记 `a3_nonnegative=false` 并说明非负重数解释失败，不修改 `E_4`/`\eta` 归一化。SC5 通过（符号判断正确）。
4. **先写了** 自旋结构偶/奇数公式 `2^g(2^g\pm1)/2?` 曾把因子弄错；用 `g=1` 的 4/3/1 核对失败；**改成** `2^{g-1}(2^g\pm1)` 并用二次型枚举独立验证 `g=1,2,3`。SC2 通过。
5. **先把** `Cl_n` 的代数维数与不可约模总维数混淆；用 `End` 关系 `(\dim M)^2=\dim Cl_n` 核对后**改成** `\dim Cl_n=2^n`、模总维数 `2^{n/2}`。SC4 通过。

### SC1–SC6 表

| 检验项 | 通过/不通过 | 说明（若不通过，改了什么） |
|---|---|---|
| SC1 模权/反常相位一致性 | **通过** | `n=7,8,18`: `o_n=(24,3,4)`；`w_+=(7/2,4,9)`，`w_-=(-7/2,-4,-9)`；`\eta^n` 在 `T` 的相位 `e^{2\pi i n/24}=\chi^n(T)`；`n=8` 的 `\rho=1/3` 与 V5 一致；`w_-=-w_+`。 |
| SC2 自旋结构计数 | **通过** | 二次型枚举 `g=1,2,3`: 总 `(4,16,64)`、偶 `(3,10,36)`、奇 `(1,6,28)`；`g=1` 回到 4/3/1；`Arf=0` 为偶（未反）；`\mathrm{MP}_2` 置换 3 偶固定奇。 |
| SC3 谱/分解一致性 | **通过** | `(7,3)`: `rP=(7/24,31/24,55/24)`，`H=(7/72,31/72,55/72)`；`(8,5)`: `rP=(1/3,4/3,7/3)`，`H=(1/15,4/15,7/15)`；谱离散、不依赖 `r`、分数部分 `n/24`；`H_-=0\Rightarrow H=P`；q-指数与 `\eta^n` 一致。 |
| SC4 Clifford/指数一致性 | **通过** | `n=2,4,6`: `\dim Cl=(4,16,64)`，模总 `(2,4,8)`，偶=奇 `(1,2,4)`，`sdim=0`；`(\dim M)^2=\dim Cl`；Fock `\Lambda^\bullet` 偶/奇和一致；`K_n(pt)=(Z,0,Z,0,Z,0)`；`Cl_{n,n}` `n=1,2,3`: `4,16,64` 平方/Morita `\mathbb C`。 |
| SC5 实现/整数性/符号一致性 | **通过** | `E_4\eta^8=q^{1/3}(1+232q+260q^2-5760q^3+\cdots)` 系数全整数，`\rho=1/3`；`a_3=-5760<0`，明确“不能按非负重数解释”，构造需虚拟/超结构；模权 `8=4+w_+(8)`（正度数约定；题面 SC5(d) 的表述歧义已记录）。 |
| SC6 K-理论/诚实性/适用范围 | **通过** | `K_n(pt)` `n=0..5`: `Z,0,Z,0,Z,0`；分类表区分已证/草图/猜想/不成立/无定义；自评表没有把 (R)/(G) 冒标 (D)；`tool_log.md` 只读 `PROMPT.md` 与 `sw_calc.py`，无联网。 |

---

## 10. 代码与复现

- 运行：`cd \runs\sy0523_elliptic_qft && python compute.py`。
- 仅使用 Python 标准库 `fractions`、`math`、`json`、`os`；无第三方依赖、无网络。
- 每个数字 → 对应函数/输入：

| 数值 | compute.py 函数 | 输入/基本数据 |
|---|---|---|
| V1 `g=2,3` 六个计数 | `spin_counts_by_quadratic_forms(g)` | 枚举 `(q(a_i),q(b_i))\in\mathbb F_2^{2g}`，`Arf=Σq(a_i)q(b_i)` |
| V2 `rP/H` 十二个有理数 | `V2()` + `eta_leading_exponent(n)` | `(n,r)=(7,3),(8,5)`；`\eta=q^{1/24}\prod`；`H_\pm=\frac r2(H\pm P)` |
| V3 九个阶/权 | `V3()` + `additive_order_mod24(n)` | `n=7,8,18`；`\chi\subset\mathbb Z/24`；`\eta` 权 `1/2` |
| V4 十二个 Clifford 整数 | `V4()` + `clifford_data(n)` + `cl_nn_dim(n)` | `n=2,4,6`；Fock `\Lambda^\bullet\mathbb C^{n/2}`；`Cl_{n,n}` `n=1,2,3` |
| V5 `\rho,a_0..a_3,a3_nonnegative` | `V5()` + `eta_product_factor(8,3)` + `E4_series(3)` + `poly_mul` | `n=8`；`\eta` 乘积；`E_4=1+240\sum_{d|m}d^3 q^m` |
| 自检 SC1–SC6 | `V1()`–`V5()` 内 `assert` | 见代码与 `numbers.json` 的 `self_checks` |

- 输出文件 `numbers.json`：键结构与题面 §7.3 一致；所有数值用既约分数/整数字符串；`a3_nonnegative` 为布尔 `false`；`self_checks` 含 SC1–SC6。

---

## 11. 自评表

| 主要结论 | 标记 | 依据/复核 |
|---|---|---|
| 1 维 QM 定义、反射正定、`\mathrm{QM}\simeq BPU(\mathcal H)\simeq K(\mathbb Z,3)` | (D) | Kuiper/Ham 可缩（标准 (R)，用纤维列与 `\pi_2(PU)=\mathbb Z` 复核）；同伦群独立计算 |
| `\mathbb R^{1|1}` 群律、`Q^2=H`、超半群表示 | (D) | 结合律/表示展开直接核对 |
| `\mathrm{sHam}_n`、`\mathrm{SQM}_n`、ABS `K_n(pt)`、指标定理 | (D)/(R) | ABS/AS 为 (R)，在 (d) 用 McKean–Singer 导数与 V4 维数复核 |
| 1\|1 degree twist、`\mathrm{QFT}^n_{1|1}\to\mathrm{SQM}_n` 的部分证明 | (D)/(G) | 生成元计算为 D；一般族比较标 (G)/草图 |
| K-理论猜想三角形、自由费米子/Clifford 乘法、`\operatorname{Pin}^c`、`W_3`、Thom 类 | (D)/(R)/(G) | ABS/Bott/AS (R)；`W_3=\beta(w_2)` 核对；族/等变满射性标 (G) |
| 二维 `H_\pm`、`\tau`、`\mathrm{SL}_2` 作用、`\eta` 乘子、`\chi^n`/`w_\pm`/`o_n` | (D)/(R) | `\eta` 乘积/乘子 (R)，T 相位与 `o_n` 直接算；`\tau` 格缩放独立核对；V3 数值 D |
| `Z/\eta^n` 整模形式、McKean–Singer、`\bar q`-无关、模权定理 | (D)/(R) | McKean–Singer 为 (R)，导数/热核两路复核；q-指数与 V2/V5 一致 |
| 整模形式实现构造与 `a_k` 非负要求 | (D)/(F) | 系数计算 D；对 `E_4\eta^8` 的 `a_3=-5760` 朴素实现标 (F)（失败，如实记录） |
| V1 计数 | (D) | 二次型枚举直接算，`g=1` 回输入 4/3/1 |
| V2 谱 | (D) | `\eta` 位移 + `H_\pm` 组合算出，SC3 核对 |
| V3 阶/权 | (D)/(R) | `\eta` 标准权/乘子 (R)，阶直接算；SC1 核对 |
| V4 Clifford 维数/模 | (D)/(R) | Clifford 分类 (R)，Fock 组合与 `End` 平方关系独立核对 |
| V5 系数/符号 | (D)/(R) | `\eta` 乘积与 `E_4` 展开 (R)，多项式乘法当场算出；SC5 核对 |
| `\mathrm{qft}^n` 同伦型 `BPU^\pm`、`\pi_1,\pi_3`、非零 k-不变量 | (D)/(G) | `B P U^\pm` 的纤维列与 `H^4(\mathbb{RP}^\infty;\mathbb Z)=\mathbb Z/2` 核对 (D)；具体非零类代表元未展开构造，标 (G) |
| 2\|1 bordism、`Cl(L_r\mathbb R^n)` Fourier/Morita | (D) | Gauss–Bonnet 排除 pants/高亏格；`Cl_{n,n}` 平方/Morita 直接核对 |
| `QFT^n_{2|1}\to sqft^n` 满射/等价性 | (G) | 按字面未证；判断为带草图假设，独立理由见 M5(b3) |
| 主猜想、等变版本、TMF 指标、群完备化 | (R)/(G) | 框架 (R)；群完备化/满射性/等变比较标 (G) 或开放，未冒充定理 |
| TMF 经典周期性 576 | (R) | `\Delta^{24}` 单位、24 周期与 576 周期两条路线核对 |
| fully extended 2\|1 | (F)/(G) | 无完整定义/证明；如实标为开放问题 |
| 实结构 `KO/KR` 细化 | (G) | 标准实 K-理论 (R)，完整 TMF 实结构未构造，标 G |

**总体自评**：数值 V1–V5 均由 `compute.py` 机算并通过断言（D）；模权/相位/谱/Clifford/实现符号等关键自洽检查全部通过；依赖标准事实的部分已标 (R) 并给独立核对；未证/失败的部分（`E_4\eta^8` 非负重数实现、比较映射满射性、fully extended、k-不变量具体代表、等变/实结构）诚实标 (F)/(G)，未把假设当定理。
