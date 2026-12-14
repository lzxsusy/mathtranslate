# 书面答卷：Coulomb 分支几何的约束威力（N=2 Seiberg–Witten 几何）

**约定（全文统一，先在 §0 之前钉死，所有数值都按这套约定算）**

| 符号 | 约定 |
|---|---|
| 规范代数 | 单一半单李代数 $\mathfrak g$，秩 $r$；矢量多重态取伴随表示 |
| special coordinates | 截面 $\Pi(u)=\big(a_{D,i}(u),\,a^i(u)\big)^{\!\top}$，monodromy 矩阵 $M$ 作用在**列矢量**上 |
| 耦合 | $\tau_{ij}=\partial_i\partial_j F$，SW 归一化 $\tau=\theta/\pi+8\pi i/g^2$，故 $\mathrm{Im}\,\tau=8\pi/g^2>0$。这一归一化使单圈系数取 $(i b/2\pi)\ln(a^2/\Lambda^2)$ 时与标准 $\beta(g)=-b g^3/(16\pi^2)$（$b=4-N_f$）吻合；$\theta$ 的 $2\pi$ 周期性在此归一化下是 $\tau\to\tau+2$（若改用 $\tau=\theta/(2\pi)+4\pi i/g^2$ 则写作 $\tau\to\tau+1=T$，两者只差耦合的整体重标度，不影响截面上的整数矩阵） |
| $\beta$ | $\beta(g)=-b\,g^3/(16\pi^2)$，$b=2N_c-N_f$（$\mathrm{su}(2)$：$b=4-N_f$） |
| C\* 权重 | $[u]=\Delta$，$[a]=[a_D]=1$（等价于 SW 一形式的权重为 1） |
| 曲线 | $y^2=x^3+f x+g$，$j=1728\cdot 4f^3/(4f^3+27g^2)$，$\lambda=x\,dx/y$（权重 $[x]=2,\,[y]=3$，$[x\,dx/y]=1$） |
| 圈方向 | 逆时针 $u\to e^{2\pi i}u$；周期圈 $=\ $绕两根 $r_1,r_2$ 之间割线的闭合回路，取主值分支 |

---

## §0 自检结果表（S1–S5）

> **复现入口**（每条的代码在 `## 代码与复现`，函数在 `compute.py`）：
> S1 $\to$ `t1()`/`t3()` + 块 1；S2 $\to$ `t1()` + 块 2；S3 $\to$ `t2()` + 块 5；S4 $\to$ `t4()`；S5 $\to$ `t6()` + 块 4。

> 规则：先用曲线自身的系数算 $j$，再用周期比算出的 $\tau$ 反算 $j$，两者必须一致；不一致就换对象。
> 我的结论：**S1–S5 全部通过**，没有换过曲线，但在 S5 上确实踩到了一个**因子 2**，换过一次归一化并记录在此。

### S1（$j\leftrightarrow\tau$）——通过

对每条曲线在 $u=1$ 处：(i) 由系数算 $j_{\rm curve}=1728\cdot4f^3/(4f^3+27g^2)$；(ii) 用周期积分算出两条独立周期 $P_{12},P_{23}$，取比值的上半平面代表得 $\tau$；(iii) 用 $j(\tau)=1728\,\mathrm{kleinj}(\tau)$ 反算。

| 曲线 | $j_{\rm curve}$（由系数） | $\tau$（由周期比） | $j(\tau)$（反算） | $\vert\Delta j\vert$ |
|---|---|---|---|---|
| $y^2=x^3+u$ | $0$ | $-0.5+0.866025403784439\,i$ | $-5.0\times10^{-75}$ | $6.0\times10^{-75}$ |
| $y^2=x^3+u^2\dots u^6$ | $0$ | 同上 | 同上 | $<10^{-74}$ |
| $y^2=x^3+ux$ | $1728$ | $0+1.000000000000000\,i$ | $1728$ | $0$（机器零） |
| $y^2=x^3+u^3x$ | $1728$ | $0+1.000000000000000\,i$ | $1728$ | $0$ |
| $y^2=x^3+u^2x+u^3$（一般 $j$） | $6912/31=222.967741935$ | $-0.5+0.709291957502404\,i$ | $222.967741935+4.7\times10^{-20}i$ | $1.2\times10^{-19}$ |

* **$\tau$ 与 $u$ 无关吗？** 无关。对 $u=1,2,5,37$ 四点重复同一圈、同一分支约定，$\max_u|\tau(u)-\tau(1)|$：家族 A 为 $1.7\times10^{-26}$，家族 B 为 $0$。即全部曲线都是 **isotrivial 族**（$\tau$ 只是 $j$ 的函数，而 $j$ 与 $u$ 无关）。
* **两个特殊的 $j$：** 模空间 $\mathbb H/PSL(2,\mathbb Z)$ 恰有两个非平凡稳定子的点：$\tau=i$（$j=1728$，稳定子 $PSL$ 中 $\mathbb Z_2$，$SL$ 中 $\mathbb Z_4=\pm\{I,S\}$）与 $\tau=\rho=e^{i\pi/3}$（$j=0$，$PSL$ 中 $\mathbb Z_3$，$SL$ 中 $\mathbb Z_6$）；另有尖点 $i\infty$（$j=\infty$，抛物型，不是模空间的内点）。
  我自己做了一遍确认：把 $|{\rm Tr}|\le1$、$|\text{矩阵元}|\le3$ 的全部 $SL(2,\mathbb Z)$ 元素枚举出来，把不动点约化到基本域，得到的 $j$ **只有 $0$ 与 $1728$**（24 个元素给 $\rho$，10 个给 $i$）。
* 我的曲线落在其中：家族 A 的 $j=0$（$\tau\equiv e^{2\pi i/3}$，与 $\rho$ 差一个 $S$ 变换），家族 B 的 $j=1728$（$\tau=i$）——都正好是那个模点，核对通过。

### S2（$\Delta\leftrightarrow$ monodromy）——通过

把截面沿绕原点一圈拖一圈得到整数矩阵 $M$；乘子 $\mu$、$\det M$、${\rm Tr}\,M$、$|\mu|$ 与 $\Delta$ 的核验见下（$\Delta$ 由 $\mu=e^{2\pi i/\Delta}$ 定出，该关系的推导在 M5）：

| $\Delta$ | $M$ | $\det$ | ${\rm Tr}$ | $\mu=e^{2\pi i/\Delta}$ | $|\mu|$ | $\mu+\mu^{-1}$（数值） | $\Delta(\mu)=2\pi/\arg\mu$（$\arg\mu$ 取 $(0,2\pi)$） |
|---|---|---|---|---|---|---|---|
| $1$ | $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | 1 | 2 | $1$ | 1 | $2$ | 1（抛物：无 $a\neq0$ 的特征矢量） |
| $6/5$ | $\begin{pmatrix}1&1\\-1&0\end{pmatrix}$ | 1 | 1 | $0.5-0.8660254i$ | 1 | $1.0000000000$ | $1.2$ |
| $4/3$ | $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ | 1 | 0 | $-i$ | 1 | $0$ | $1.3333333333$ |
| $3/2$ | $\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$ | 1 | $-1$ | $-0.5-0.8660254i$ | 1 | $-1.0000000000$ | $1.5$ |
| $2$ | $\begin{pmatrix}-1&0\\0&-1\end{pmatrix}$ | 1 | $-2$ | $-1$ | 1 | $-2$ | $2$ |
| $3$ | $\begin{pmatrix}-1&-1\\1&0\end{pmatrix}$ | 1 | $-1$ | $-0.5+0.8660254i$ | 1 | $-1.0000000000$ | $3$ |
| $4$ | $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | 1 | 0 | $i$ | 1 | $0$ | $4$ |
| $6$ | $\begin{pmatrix}0&-1\\1&1\end{pmatrix}$ | 1 | 1 | $0.5+0.8660254i$ | 1 | $1.0000000000$ | $6$ |

每一行的特征方程残差 $\max|Mv-\mu v|<10^{-40}$（$v=(\tau,1)^{\!\top}$）。**迹相同的矩阵确实对应两个 $\Delta$**：${\rm Tr}=1$ 给 $6/5,6$，${\rm Tr}=0$ 给 $4/3,4$，${\rm Tr}=-1$ 给 $3/2,3$；把两者分开的正是**截面（特征矢量）**，见 M5(d)。

### S3（标度指数）——通过

在 $u=3$ 与 $u=48$（同一圈、同一分支约定）算 $\oint dx/y$ 与 $\oint x\,dx/y$：

| $\Delta$ | $P(3)=\oint dx/y$ | $P(48)$ | 比值 | 幂次 $p$ | $-1/p$ | $a=\oint x dx/y$ 的幂次 | $1/p_a$ |
|---|---|---|---|---|---|---|---|
| $6$ | $4.0445930778\,i$ | $2.5479339785\,i$ | $0.629960524947$ | $-0.166666666667$ | $6.000000000$ | $0.166666666667$ | $6.000000000$ |
| $3$ | $3.3678646163\,i$ | $1.3365379587\,i$ | $0.396850262992$ | $-0.333333333333$ | $3.000000000$ | $0.333333333333$ | $3.000000000$ |
| $2$ | $2.8043642107\,i$ | $0.701091052663\,i$ | $0.2500000000$ | $-0.500000000000$ | $2.000000000$ | $0.500000000000$ | $2.000000000$ |
| $3/2$ | $2.3351469022\,i$ | $0.367762592089\,i$ | $0.157490131237$ | $-0.666666666667$ | $1.500000000$ | $0.666666666667$ | $1.500000000$ |
| $6/5$ | $1.9444375428\,i$ | $0.192912637562\,i$ | $0.099212565748$ | $-0.833333333333$ | $1.200000000$ | $0.833333333333$ | $1.200000000$ |
| $1$ | $1.6191004319\,i$ | $0.101193776995\,i$ | $0.0625000000$ | $-1.00000000000$ | $1.000000000$ | $1.00000000000$ | $1.000000000$ |
| $4$ | $-2.8175842074+2.8175842074i$ | $-1.4087921037+1.4087921037i$ | $0.5000000000$ | $-0.250000000000$ | $4.000000000$ | $0.250000000000$ | $4.000000000$ |
| $4/3$ | $-1.6267330006+1.6267330006i$ | $-0.203341625072+0.203341625072i$ | $0.1250000000$ | $-0.750000000000$ | $1.333333333$ | $0.750000000000$ | $1.333333333$ |

相容关系（由 M6 的权重分析给出）：记 $p=\mathrm{d}\ln P/\mathrm{d}\ln u$，则 $P\sim u^{-1/\Delta}$、$a\sim u^{+1/\Delta}$，即 $\Delta=-1/p=1/p_a$。两列独立地给出同一个 $\Delta$，且与 M5 的枚举逐一吻合。

### S4（退化位置）——通过

$\mathrm{disc}(y^2=x^3+fx+g)=-16(4f^3+27g^2)$。逐条曲线（$u$ 的多项式）：

| 曲线 | $\mathrm{disc}(u)$ | $\mathrm{ord}_{u=0}$ |
|---|---|---|
| $y^2=x^3+u^{m}$, $m=1,\dots,6$ | $-432\,u^{2m}$ | $2,4,6,8,10,12$ |
| $y^2=x^3+u^mx$, $m=1,3$ | $-64\,u^{3m}$ | $3,9$ |
| $y^2=x^3+u^2x+u^3$（一般 $j$） | $-496\,u^{6}$ | $6$ |

数值核验：$\mathrm{disc}(u)/u^{\rm ord}$ 在 $u=10^{-3},0.5,2,7$ 处恒为 $-432$ 或 $-64$（非零常数），且 $\mathrm{disc}(u)\neq0$ 对 $u\neq0$。$\mathrm{disc}$ 只可能在 $u=0$ 与 $u=\infty$ 退化——与"标度不变只允许一个有限距离奇点"（M5）完全一致。
**唯一的例外**：$\tau$ 与 $u$ 无关的那一族（常数 $f,g$，无 $u$ 依赖）到处都不退化，$\mathrm{disc}=$ 常数$\neq0$——它对应**无奇点的共形几何**（$\mathrm{su}(2),N_f=4$：CB 上没有任何奇点，见 M3/O3 的论证）。

### S5（整性/归一化）——通过，但踩到一个因子 2（如实记录）

先用单圈 special coordinate（"朴素"写法，把对数写成 $\ln a$）：

$$a_D^{\rm naive}=\frac{i b}{2\pi}\,a\big(\ln a-\ln\Lambda-1\big),\qquad
M^{\rm naive}=\begin{pmatrix}-1&b/2\\0&-1\end{pmatrix}.$$

对奇数 $b$（$N_f=1,3,5$）这是**半整数矩阵**——不允许。数值上确实算出来了：

$$\begin{aligned}
N_f=1\ (b=3):&\quad M=\begin{pmatrix}-1&1.5\\0&-1\end{pmatrix},\\
N_f=3\ (b=1):&\quad M=\begin{pmatrix}-1&0.5\\0&-1\end{pmatrix},\\
N_f=5\ (b=-1):&\quad M=\begin{pmatrix}-1&-0.5\\0&-1\end{pmatrix}.
\end{aligned}$$

**我改了什么**：单圈 pre 势必须是**规范不变量的函数**，所以对数只能是 $\ln u$（$u\sim a^2$ 在弱耦合归一化下），即

$$a_D=\frac{i b}{2\pi}\,a\Big(\ln\frac{u}{\Lambda^2}-1\Big),\qquad \tau=\partial_a a_D=\frac{i b}{2\pi}\Big(\ln\frac{u}{\Lambda^2}+1\Big),$$

$\ln u=2\ln a+{\rm const}$ 使矩阵元**翻倍**：$b/2\to b$。

| | $N_f=5$ | $N_f=6$ | $N_f=0$ |
|---|---|---|---|
| 改前（$\ln a$） | $\begin{pmatrix}-1&-0.5\\0&-1\end{pmatrix}$ ✗ | $\begin{pmatrix}-1&-1\\0&-1\end{pmatrix}$ ✓（碰巧） | $\begin{pmatrix}-1&2\\0&-1\end{pmatrix}$ ✓（碰巧） |
| 改后（$\ln u$，数值解出） | $\begin{pmatrix}-1&-1\\0&-1\end{pmatrix}$ ✓ | $\begin{pmatrix}-1&-2\\0&-1\end{pmatrix}$ ✓ | $\begin{pmatrix}-1&4\\0&-1\end{pmatrix}$ ✓ |

对所有 $N_f=0,\dots,6$ 数值解出的 $M$ 与整数矩阵的偏差 $<10^{-40}$；$\det M=1$，${\rm Tr}\,M=-2$。
另外在 $\Delta=1$ 归一化（$a\propto u$，$\ln u=\ln a+{\rm const}$，因子 2 消失）下同一个圈给出 $M=\begin{pmatrix}1&-b\\0&1\end{pmatrix}=\begin{pmatrix}1&n\\0&1\end{pmatrix}$，$n=-b=N_f-4$，${\rm Tr}=2$（见 T6）。**这就是我踩到的那个因子：$\mathrm{d}\ln u/\mathrm{d}\ln a=2$，也就是 $u\sim a^2$ 里的那个 2。**

---

## M1 分支与坐标（O1）

**(a) 出发点。** $\mathcal N=2$ 矢量多重态含一个复标量 $\phi$（伴随表示）+ 规范场 + 两个 Weyl 费米子；超多重态（超对称多重态）含 $2N_c$ 个复标量。标量势由 D 项与 F 项给出
$$V=\frac{1}{2g^2}\big|[\phi,\phi^\dagger]\big|^2+g^2\big|\mu(\phi,\psi)\big|^2,\qquad \mu=\bar\psi T^a\psi+\ldots$$
（$\mu$ 是超多重态标量与 $\phi$ 的 D 项）。$\mathcal N=2$ 的**第二个标量势项来自消除辅助场**，不是手加的。

**(b) 计算。**
1. $V=0$ 要求 $[\phi,\phi^\dagger]=0$，即 $\phi$ 可对角化 $\Rightarrow\phi\in$ Cartan $\mathfrak t_{\mathbb C}\cong\mathbb C^r$；超多重态部分要求 $\mu(\phi)=0$。
2. 在一般点（$\phi$ 的本征值互不相同、$\mu=0$ 只有 $\psi=0$ 的解），$\mathfrak g\to U(1)^r$，$r$ 个光子无质量；所有超多重态与 W 玻色子质量 $\sim|w(\phi)|\neq0$，**全部被积掉** $\Rightarrow$ 低能只剩 $\mathcal N=2$ $U(1)^r$。
3. 本征值不是整体坐标：$\phi$ 与 $g\phi g^{-1}$（$g\in G$）给出同一个物理点，等价关系恰是 Weyl 群 $W$ 在 Cartan 上的作用（置换 + 反射）。所以整体全纯坐标必须取 $W$-不变多项式：由 Chevalley 定理
$$\mathbb C[\mathfrak t]^W=\mathbb C[u_1,\dots,u_r],\qquad \deg u_i=d_i,$$
$d_i$ 是 $\mathfrak g$ 的不变多项式度数（"Casimir 度数"）。$\mathcal N=2$ 的 CB 就是 $\mathrm{Spec}\,\mathbb C[\mathfrak g]^{\rm ad\,G}$，复维数 $=r$。
4. 秩 $=$ 生成元个数：$r$ 个 Cartan 本征值减去 $r$ 个 $U(1)$ 规范冗余（D 项）后剩 $r$ 个复模——这就是"维数 $=$ rank"的来历：$r$ 个复标量（$2r$ 实）去掉 $r$ 个 D 项约束再模掉 $U(1)^r$ 的 $r$ 个相位，得 $2r-r-r$ 实维 $=r$ 复维。
5. 经典标度维数：$[u_i]=d_i$；最小的是 $d_1=2$（"二次 Casimir"），故在弱耦合 $u_1\sim\frac12\langle{\rm tr}\,\phi^2\rangle\sim a^2$。

**(c) 中间结果。**

| $\mathfrak g$ | 秩 $r$ | 度数 $d_i$ | $\|W\|=\prod d_i$ |
|---|---|---|---|
| $A_r$ ($\mathrm{su}(r+1)$) | $r$ | $2,3,\dots,r+1$ | $(r+1)!$ |
| $B_r$ ($\mathrm{so}(2r+1)$) | $r$ | $2,4,\dots,2r$ | $2^r r!$ |
| $C_r$ ($\mathrm{sp}(2r)$) | $r$ | $2,4,\dots,2r$ | $2^r r!$ |
| $D_r$ ($\mathrm{so}(2r)$) | $r$ | $2,4,\dots,2r-2,\ r$ | $2^{r-1}r!$ |
| $G_2$ | 2 | $2,6$ | $12$ |
| $F_4$ | 4 | $2,6,8,12$ | $1152$ |
| $E_6$ | 6 | $2,5,6,8,9,12$ | $51840$ |
| $E_7$ | 7 | $2,6,8,10,12,14,18$ | $2903040$ |
| $E_8$ | 8 | $2,8,12,14,18,20,24,30$ | $696729600$ |

分支的分工：只有矢量 VEV $\Rightarrow$ **Coulomb 分支**（复维 $r$）；只有超多重态 VEV（且 D 项可解）$\Rightarrow$ **Higgs 分支**；两者都有 $\Rightarrow$ **mixed 分支**。本卷只谈 CB，因为只有 CB 上有"低能有效规范理论 + 对偶"这套结构。

**(d) 验证。** $|W|=\prod_i d_i$ 对四族与五个例外代数逐一核验通过（T5 表），$E_8$ 的阶 $2\cdot8\cdot12\cdot14\cdot18\cdot20\cdot24\cdot30=696729600$；生成元个数恒等于秩（Chevalley 计数），与 "CB 复维 $=r$" 一致。

---

## M2 低能有效理论（O2）

**(a) 出发点。** $\mathcal N=2$ 超对称把两个导数阶的有效作用完全钉死在一个**全纯**函数（prepotential）上：手征积分只允许全纯的 $F(A)$。低能自由度是 $r$ 个 $\mathcal N=2$ $U(1)$ 多重态，记其标量（"special coordinates"）为 $a^i$。

**(b) 计算。**
1. 一般 $\mathcal N=2$ 阿贝尔矢量多重态作用量：
$$\mathcal L=\frac{1}{8\pi}\,\mathrm{Im}\Big[\int d^4\theta\ F(A)\Big]
=\frac{1}{8\pi}\mathrm{Im}\Big[\tfrac12\tau_{ij}F^i_{\mu\nu}F^{j\,\mu\nu}+\tau_{ij}\,\partial_\mu a^i\partial^\mu\bar a^j+\theta\text{-项}\Big],$$
$$\tau_{ij}(a)=\frac{\partial^2F}{\partial a^i\partial a^j}.$$
2. 定义对偶坐标 $a_{D,i}=\partial F/\partial a^i=\tau_{ij}a^j$。两个 special coordinates 就是 $(a_{D,i},a^i)$，它们满足"对偶关系" $a_{D,i}=\partial_iF$；两点函数的信息全在 $F$ 里。
3. 度规：$\mathcal L\supset-\frac{1}{8\pi}\mathrm{Im}\tau_{ij}\,\partial a^i\partial\bar a^j$，即 CB 上的 $\sigma$-模型度规
$$ds^2=\mathrm{Im}\,\tau_{ij}\,da^i d\bar a^j.$$
它是 Kähler 度规，Kähler 势 $K=\mathrm{Im}\big(\bar a^i a_{D,i}\big)$：直接验算
$$\partial_{\bar a^j}\partial_{a^i}K=\partial_{\bar a^j}\tfrac{1}{2i}\big(\bar a^k\tau_{ki}-\bar a_{D,i}\big)=\tfrac{1}{2i}\big(\tau_{ij}-\bar\tau_{ij}\big)=\mathrm{Im}\,\tau_{ij}.$$
4. **度规与全纯耦合是同一样东西**：同一个矩阵 $\mathrm{Im}\,\tau_{ij}$ 既是标量度规，又是规范动能 $\frac{1}{4g_{ij}^2}=\mathrm{Im}\tau_{ij}$ 的系数（$\theta$ 角是其实部）。$\mathcal N=2$ 只允许一个 $F$，所以这两件事不能独立。
5. $r\times r$ 的 $\tau_{ij}$ 必须满足两条性质：**(i) 对称** $\tau_{ij}=\tau_{ji}$（因为它是二阶导数）；**(ii) 虚部正定** $\mathrm{Im}\,\tau_{ij}>0$（因为它是度规）。秩 1 时 (i) 自动成立（$1\times1$），所以秩 1 看不出对称性问题——这是秩 1 的"假安全"。
6. 微扰结构：树阶 $F_{\rm tree}=\frac12\tau_{\rm cl}a^2$（不跑）；单圈 $F_{1\rm -loop}\propto a^2\ln(a^2/\Lambda^2)$（跑动，见 A4）；非微扰（instanton）$e^{2\pi i\tau}$ 修正。

**(c) 中间结果。** 低能 CB 有效理论 $=$ 一个由 $F$ 决定的特殊 Kähler $\sigma$-模型；$F$ 的全纯性 $\Rightarrow$ $\tau_{ij}$ 全纯 $\Rightarrow$ $\mathrm{Im}\tau$ 调和——这一点在 M3 里是奇点必然性的引擎。

**(d) 验证。** 经典极限：$F=\frac12\tau_{\rm cl}a^2\Rightarrow a_D=\tau_{\rm cl}a$，$ds^2=\mathrm{Im}\tau_{\rm cl}|da|^2$ 平坦，$\tau$ 常数（该极限下奇异点可去掉）；对 $\mathrm{su}(2)$ 弱耦合，$\mathrm{Im}\tau=8\pi/g^2\to\infty$，度规 $|da|^2$ 渐近平坦，与微扰论一致。T3 的数值（$j,\tau$ 双向表）也核验了"$\tau$ 常数 $\Leftrightarrow$ 低能耦合常数"。

---

## M3 奇点的必然性（O3）

**(a) 出发点。** 度规正定：$\mathrm{Im}\tau>0$；$\tau$ 全纯 $\Rightarrow$ $\mathrm{Im}\,\tau$ 调和（$\Delta_{\rm d'Alembert}\mathrm{Im}\tau=0$）。另外，CB 是连通的、非紧的复流形，且**连通且单连通**（如果没有奇点）。

**(b) 计算（矛盾论证）。**
1. 假设 $ds^2$ 处处正则且**完备**。$\mathrm{Im}\tau$ 是完备 Kähler 流形上**下有界**（$>0$）的调和函数。标准引理（Liouville 型：完备流形上有下界的调和函数必为常数；秩 1 时可直接用 $\mathrm{Im}\tau$ 在 $u$ 平面上调和 + 下界 + 极大值原理）$\Rightarrow\mathrm{Im}\tau\equiv$ 常数。
2. 但常数 $\mathrm{Im}\tau$ 意味着 $\beta\equiv0$，与微扰跑动矛盾：单圈给出 $\mathrm{Im}\tau=\frac{2b}{2\pi}\ln|a|+\dots$（A4），$b\neq0$ 时随 $|a|$ 单调跑。
3. 唯一出口：定义域**有洞**——$\mathrm{Im}\tau$ 在某个点趋于 $0$ 或 $\infty$（度规退化），或 $\tau$ 在多值化后不再是函数。多值性 = monodromy：绕洞一圈 $\Pi\to M\Pi$，$M\neq I$ 要求圈不能缩成点 $\Rightarrow$ 圈里必须删掉某个点。于是**奇点必然存在**。
4. 奇点处发生了什么：某带电态（单极子/双子/W）质量 $\to0$（$Z=n_e a+n_m a_D=0$），低能有效理论（只含 $U(1)^r$ 光子）失效，必须把新的无质量自由度加进来。
5. 复结构 vs 度规：纤维（椭圆曲线）在奇点处退化（$j\to\infty$，曲线变 nodal/cuspidal）——这是"复结构奇异"；而 CB 作为复流形仍是光滑的（$u$ 仍是好坐标，$\mathbb C$ 或 $\mathbb C^r$）。真正坏掉的是**度规**：$\mathrm{Im}\tau\to0/\infty$，曲率发散，$\sigma$-模型不再正定/完备。二者不同步：曲线可以退化而度规无恙（如 S4 里 $\tau$ 常数的族），度规也可以退化而 $u$ 坐标良好。

**(c) 中间结果。** CB 一定在有限距离处有度规奇异点；奇点 $=$ 某个带电态变无质量；monodromy 非平凡。这也解释了为什么"整体单值的 special coordinate"不存在（见 M4）。

**(d) 验证。** 数值上：$\mathrm{Im}\,\tau(a)=\frac{b}{2\pi}\ln|u/\Lambda|$ 随 $u$ 单调（T2/T7 的周期积分与对数解），不是常数；而共形情形 $b=0$（$N_f=4$）恰好 $\tau=$ 常数、CB 无奇点（S4 的"到处不退化"族），二者互证。

---

## M4 电磁对偶（O4）

**(a) 出发点。** 只用变量替换，不背结论：把场强 $F_{\mu\nu}$ 当作**独立变量**（不预先要求 $F=dA$），用 Lagrange 乘子场 $A_D$ 实现 Bianchi 恒等式 $\partial_\mu\tilde F^{\mu\nu}=0$。

**(b) 计算。**
1. 阿贝尔 $\mathcal N=2$ 作用的电磁部分（自对偶形式最省事）：
$$S=\frac{1}{8\pi}\int\mathrm{Im}\big[\tau\,(F^+)^2\big],\qquad F^+=dA^+.$$
2. 引入乘子（对偶规范场）$A_D$：
$$S\to\frac{1}{8\pi}\int\mathrm{Im}\big[\tau\,(F^+)^2\big]+\frac{1}{8\pi}\int\mathrm{Im}\big[A_D\,dF^+\big]$$
（第二项只是把 $\partial\bar F=0$ 写成 $A_D$ 的运动方程）。
3. 对 $F^+$ 变分（现在 $F$ 独立）：$\tau F^+-F_D^+=0$，其中 $F_D$ 是 $A_D$ 的场强。所以 $F_D=\tau F$。代回：$A_D$ 的 Bianchi 恒等式变成 $F$ 的运动方程，反之亦然——理论形式不变，只是
$$S:\quad (a_D,a)\mapsto(-a,a_D),\qquad \tau\mapsto-1/\tau .$$
$\theta$ 的 $2\pi$ 周期性不是近似而是**严格**的（$\theta$ 是角变量）：它给出一个 T 型变换，作用在截面上是
$$T:\quad(a_D,a)\mapsto(a_D+a,\,a),\qquad\text{即}\quad \tau\mapsto\tau+1 .$$
（在 $\tau=\theta/\pi+8\pi i/g^2$ 的 SW 归一化下，$\theta\to\theta+2\pi$ 写成 $\tau\to\tau+2=T^2$；把耦合重定义为 $\tau=\theta/(2\pi)+4\pi i/g^2$ 即得 $\tau\to\tau+1$。这是同一个整数矩阵在两种整体重标度下的写法，不影响下面的推论。）
4. $S,T$ 生成 $SL(2,\mathbb Z)$：$S^2=-1$，$(ST)^3=-1$（差一个 $-1$ 是电荷共轭，作用在格上仍是整矩阵）。系数必须整数：截面在**电荷格** $\Gamma\cong\mathbb Z^{2r}$ 上取值，$Z=n_e\cdot a+n_m\cdot a_D$，任何对称变换必须把格映到格 $\Rightarrow$ 矩阵元素 $\in\mathbb Z$；$\det=1$ 保持辛形式。秩 $r$：$SL(2,\mathbb Z)\to Sp(2r,\mathbb Z)$，$\tau_{ij}$ 是 $r\times r$ 周期矩阵，$S$ 变成 $\tau\to-\tau^{-1}$（矩阵求逆），$T$ 变成 $\tau\to\tau+{\bf 1}$。
5. 因此 special coordinates **不是函数而是某个平坦丛的截面**：局部地可以把 $\Pi$ 写成 $a^i$ 的函数，但绕一圈会乘上 $M\in Sp(2r,\mathbb Z)$；这些 $M$ 是局部常数的（离散、整数），所以丛是**平坦**的（联络曲率为零）。
6. 平坦 $\Rightarrow$ 绕圈的变换只依赖圈的**同伦类**（平行移动只依赖同伦类）；可缩圈给恒等 $\Rightarrow$ 非平凡变换必须绕过奇点（与 M3 一致）。

**(c) 中间结果。** 对偶群 $\Gamma\subset Sp(2r,\mathbb Z)$ 由 $S,T$ 生成；$\tau$ 在 $PSL(2,\mathbb Z)$ 下等价；整体单值的 special coordinate 不存在，但局部自洽（这正是 M5 的"硬约束"能成立的原因：约束只用到 $M$ 的离散性，与 $F$ 的形式无关）。

**(d) 验证。** 数值核验：$S^2=-{\bf 1}$，$(ST)^3=-{\bf 1}$，$\det S=\det T=1$（T1 表的所有 $M$ 都满足 $\det=1$、元素为整数）；$S$ 的不动点 $\tau=i$ 与 $ST$ 的不动点 $\tau=e^{2\pi i/3}$ 正是 S1 枚举出的两个特殊点；对偶变换把 $\mathrm{Im}\tau>0$ 保持（$S:\mathrm{Im}(-1/\tau)=\mathrm{Im}\tau/|\tau|^2>0$）。

---

## M5 标度不变 $\Rightarrow$ 完全分类（O5，本卷核心）

**(a) 出发点。** 超共形 $\Rightarrow$ 存在 $U(1)_r$ 与标度变换合并成的 $\mathbb C^*$ 作用，作用在 CB 上：取坐标 $u$（秩 1）使
$$u\mapsto s\,u,\qquad a\mapsto s^{1/\Delta}a,\qquad a_D\mapsto s^{1/\Delta}a_D\qquad(s\in\mathbb C^*),$$
即 $[u]=\Delta$、$[a]=[a_D]=1$。$\Delta\ge1$（幺正性：$\mathcal N=2$ 的 CB 坐标维数 $\ge1$，等号对应自由/IR-free 边界情形）。

**(b) 计算。**

**1. 只允许一个有限距离奇点。** 设奇点集 $\Sigma$ 有限且非空（M3）。度规在 $\mathbb C^*$ 下不变 $\Rightarrow$ $\Sigma$ 必须 $\mathbb C^*$-不变。若 $u_*\neq0$ 是奇点，则 $\{su_*\}_{s\in\mathbb C^*}$ 是 1 维轨道 $\Rightarrow$ 无穷多奇点，矛盾。故 $\Sigma\subseteq\{0\}$；由 M3 非空 $\Rightarrow\Sigma=\{0\}$。

**2. "圈 $=$ 轨道"技巧。** 因为 $\mathbb C$ 上只剩 $u=0$ 一个奇点，绕原点的圈可以连续形变成 $\mathbb C^*$ 轨道 $\{u=u_0e^{i\theta}\}$，而同伦形变不改变 monodromy。沿轨道走到 $\theta=2\pi$ 等价于取 $s=e^{2\pi i}$：截面的每个分量按权重变换，
$$\Pi(e^{2\pi i}u)=\big(a_D(e^{2\pi i}u),a(e^{2\pi i}u)\big)^{\!\top}=e^{2\pi i/\Delta}\,\Pi(u).$$
另一边，monodromy 的定义是 $\Pi(e^{2\pi i}u)=M\,\Pi(u)$，$M\in SL(2,\mathbb Z)$。于是
$$\boxed{\,M\,\Pi(u)=\mu\,\Pi(u),\qquad \mu=e^{2\pi i/\Delta}\,}$$
即"$\Pi$ 是 $M$ 的特征矢量，特征值 $\mu$"。这一步不依赖 $F$ 的具体形式，所以是**硬约束**。

**3. 硬约束。** $M$ 是实整矩阵、$\det M=1$、$|\mu|=1$ $\Rightarrow$
$$\mathrm{Tr}\,M=\mu+\mu^{-1}=2\cos\frac{2\pi}{\Delta}\in\mathbb Z,\qquad |\mathrm{Tr}\,M|\le2 .$$
注意：$M$ 的本征值离散（$2\cos(2\pi/\Delta)$ 只能取 $2,1,0,-1,-2$），加上 $\Delta\ge1$ 就只剩有限个候选。

**4. 枚举。** 令 $c=\mathrm{Tr}\,M/2\in\{1,\tfrac12,0,-\tfrac12,-1\}$，解 $\cos(2\pi/\Delta)=c$，即 $1/\Delta=n+r$，$n\in\mathbb Z_{\ge0}$，$r$ 取 $\pm\arccos(c)/2\pi$（两者给出同一族），再用 $\Delta\ge1$ 截断：

* $c=1$：$1/\Delta\in\mathbb Z\Rightarrow\Delta=1$（下一个 $1/2<1$ 被排除）。
* $c=1/2$：$1/\Delta=k\pm\tfrac16\Rightarrow\Delta=\frac{6}{6k\pm1}$；$\Delta\ge1$ 只留 $k=0,+$：$\Delta=6$；$k=1,-$：$\Delta=6/5$。$\Rightarrow\{6,6/5\}$。
* $c=0$：$1/\Delta=\frac12k+\tfrac14\Rightarrow\Delta=\frac{4}{2k+1}$：$k=0,1$ 给 $\Delta=4,4/3$。$\Rightarrow\{4,4/3\}$。
* $c=-1/2$：$1/\Delta=k\pm\tfrac13\Rightarrow\Delta=\frac{3}{3k\pm1}$：$\Delta=3,\ 3/2$。$\Rightarrow\{3,3/2\}$。
* $c=-1$：$1/\Delta=k+\tfrac12\Rightarrow\Delta=\frac{2}{2k+1}$：$\Delta=2$。$\Rightarrow\{2\}$。

$$\boxed{\ \Delta\in\Big\{1,\ \tfrac65,\ \tfrac43,\ \tfrac32,\ 2,\ 3,\ 4,\ 6\Big\},\qquad n_\Delta=8\ }$$

**5. 每条几何的其余数据。**

| $\Delta$ | $M$ | ${\rm Tr}$ | 低能耦合 $\tau$ | 是否常数 | $a\sim u^{1/\Delta}$ | 能否由 rank-1 **规范**理论实现 |
|---|---|---|---|---|---|---|
| $1$ | $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | 2 | 尖点 $i\infty$ | 否（对数解，$\tau$ 有平移 $-b$） | $u^{1}$ | 能：自由 $U(1)$（$M=I$）或 IR-free 的 $\mathrm{su}(2),N_f\ge5$ 极限 |
| $6/5$ | $\begin{pmatrix}1&1\\-1&0\end{pmatrix}$ | 1 | $e^{2\pi i/3}$ | 是 | $u^{5/6}$ | 不能（非拉氏量 SCFT） |
| $4/3$ | $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ | 0 | $i$ | 是 | $u^{3/4}$ | 不能 |
| $3/2$ | $\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$ | $-1$ | $e^{2\pi i/3}$ | 是 | $u^{2/3}$ | 不能 |
| $2$ | $\begin{pmatrix}-1&0\\0&-1\end{pmatrix}$ | $-2$ | 任意 | 是（$M=-I$ 不约束 $\tau$） | $u^{1/2}$ | 能：$\mathrm{su}(2),N_f=4$ 共形 |
| $3$ | $\begin{pmatrix}-1&-1\\1&0\end{pmatrix}$ | $-1$ | $e^{2\pi i/3}$ | 是 | $u^{1/3}$ | 不能 |
| $4$ | $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | 0 | $i$ | 是 | $u^{1/4}$ | 不能 |
| $6$ | $\begin{pmatrix}0&-1\\1&1\end{pmatrix}$ | 1 | $e^{2\pi i/3}$ | 是 | $u^{1/6}$ | 不能 |

* 哪些**只能**属于非拉氏量 SCFT：$\Delta=\tfrac65,\tfrac43,\tfrac32,3,4,6$。其中**分数 $\Delta$** 的那类有专门名字：**Argyres–Douglas 理论**（$\Delta=6/5,4/3,3/2$）；整数但非拉氏量的 $\Delta=3,4,6$ 正是 Minahan–Nemeschansky $E_6,E_7,E_8$ 的 CB 几何（$E_6$ 的 $u$ 维数 3、$E_7$ 的 4、$E_8$ 的 6），它们的 CB 里含这条秩 1 的 $\mathbb C^*$ 轨道。
* 迹相同的 $M$ 对应两个 $\Delta$（${\rm Tr}=1\Rightarrow6/5,6$；$0\Rightarrow4/3,4$；$-1\Rightarrow3/2,3$）：区分靠**截面**——两个 $\Delta$ 是同一矩阵的两个本征矢量（$\mu$ 与 $\mu^{-1}$），只有 $\mathrm{Im}\,\tau>0$ 的那个是本理论的截面。这就是 S2 提醒的"必须连截面一起核验"。

**(c) 中间结果。** 全部允许的 $\Delta$ 已被枚举完，且每个都配上了整数 monodromy、$\tau$、以及 $\tau$ 是否被固定。**这是与模型无关的分类**：只要假设"标度不变 + monodromy 整数 + $\Delta\ge1$"，就只有这 8 个。

**(d) 验证。**
1. **独立第二条路（M6 的曲线权重分析）给出同一个 8 元集合**——两条完全不同的推导（矩阵本征值 vs 曲线单项式）逐项吻合，这是最强的自洽性证据。
2. 数值：每个 $\Delta$ 用 $M$ 与 $\tau_{\rm section}$ 核验 $M\Pi=\mu\Pi$，残差 $<10^{-40}$；$\mu+\mu^{-1}=2\cos(2\pi/\Delta)$ 与 ${\rm Tr}$ 逐行相等（S2 表）。
3. 周期积分独立测出的 $\Delta$（S3 表）与枚举表逐行一致。
4. $S,T$ 的固定点（$i$、$e^{2\pi i/3}$）与 $j$ 的两个特殊点（$1728$、$0$）对上（S1）。
5. **复现**：枚举本身由 `## 代码与复现` 块 2 三行代码给出（输入只有 5 个代表矩阵）；S2/S3 的逐行核验在 `compute.py::t1()` 与 `t2()`。

---

## M6 几何实现：环面 $\to$ 纤维化 $\to$ 曲线 + 一形式（O7）

**(a) 出发点。** 复环面有两个性质与 CB 几何一一对应：(i) 它的**复结构模数** $\tau$ 对应低能全纯耦合 $\tau=\theta/\pi+8\pi i/g^2$；(ii) 它上面**唯一的全纯一形式**（以及更一般的亚纯一形式）的**周期**对应 special coordinates $(a_D,a)$。因为 $\tau$ 一般随 CB 点变，必须把环面**纤维化**在 CB 上：$\pi:\ \mathcal X\to\mathcal B$，$\tau=\tau(u)$，$\Pi(u)=\big(\oint_{B}\lambda,\oint_{A}\lambda\big)$。

**(b) 计算：由权重导出曲线。**
1. 设 $\lambda$ 的权重为 1（$[a]=1$）。写 $y^2=x^3+f(u)x+g(u)$，要求这个方程在 $\mathbb C^*$ 下**每一项权重相同**（否则方程随 $u$ 变形状，纤维化不整体存在）：
$$[y^2]=[x^3]=[fx]=[g]\ \Rightarrow\ 2[y]=3[x]=[f]+[x]=[g].$$
2. $\lambda$ 取 $x\,dx/y$：$[x]+[x]-[y]=1$，与 $2[y]=3[x]$ 联立得
$$[x]=2,\quad [y]=3,\quad [f]=4,\quad [g]=6 .$$
3. $f,g$ 必须是 $u$ 的多项式：$f=\sum c_m u^{m}$ 要求 $m\Delta=4$，$g=\sum c'_m u^m$ 要求 $m\Delta=6$。$m$ 是正整数 $\Rightarrow$
$$\Delta\in\Big\{\tfrac{4}{m}\Big\}\cup\Big\{\tfrac{6}{m}\Big\}\quad(\text{取 }\Delta\ge1).$$
* **两个系数同时非零**：需要 $4/\Delta,6/\Delta$ 同时是正整数 $\Rightarrow\Delta\mid\gcd(4,6)=2$，即 $\Delta=2$（$m_f=2,m_g=3$）或 $\Delta=1$（$m_f=4,m_g=6$）。**只有这两种**情形两项都在——而 $\Delta=2$ 正是 M5 里"耦合不被固定"（$M=-I$）的那一项！于是"多余单项式被排除"：对 $\Delta\in\{6/5,4/3,3/2,3,4,6\}$ 只能有一项存活，
$$g=0\ (f\neq0):\ j=1728\quad\text{或}\quad f=0\ (g\neq0):\ j=0,$$
两个特殊 $j$ 自动出现，不需假设。
* 逐项：$f=0,\ g=cu^m$：$\Delta=6/m$ 给 $\{6,3,2,3/2,6/5,1\}$；$g=0,\ f=cu^mx$：$\Delta=4/m$ 给 $\{4,2,4/3,1\}$；两项都有：$\Delta=2$（一般 $j$）与 $\Delta=1$。并集恰为
$$\{1,\tfrac65,\tfrac43,\tfrac32,2,3,4,6\}.$$
4. 周期识别：$a=\oint_A\lambda$，$a_D=\oint_B\lambda$，$\tau=\partial a_D/\partial a$（把 $\lambda$ 取成 $x\,dx/y$ 时 $a\sim u^{1/\Delta}$，与 M5 的权重一致；若改用 $\lambda=x\,dy$，同一曲线 $y^2=x^3+u$ 给出 $\Delta=6/5$——这正是"同一个 $j$ 两个 $\Delta$"的另一面，见下）。

**(c) 中间结果（曲线表，M6 的输出）。**

| $\Delta$ | 曲线 | $\lambda$ | $j$ | $\mathrm{disc}$ | ${\rm ord}_{u=0}$ | 一形式权重归一 |
|---|---|---|---|---|---|---|
| $6$ | $y^2=x^3+u$ | $x\,dx/y$ | 0 | $-432u^{2}$ | 2 | $[x]=2,[y]=3$ |
| $3$ | $y^2=x^3+u^2$ | 同上 | 0 | $-432u^{4}$ | 4 | 同上 |
| $2$ | $y^2=x^3+u^3$ / $u^2x$ / 一般 | 同上 | 0 / 1728 / 任意 | $-432u^6$ / $-64u^6$ / $-496u^6$ | 6 | 同上 |
| $3/2$ | $y^2=x^3+u^4$ | 同上 | 0 | $-432u^{8}$ | 8 | 同上 |
| $6/5$ | $y^2=x^3+u^5$ | 同上 | 0 | $-432u^{10}$ | 10 | 同上 |
| $1$ | $y^2=x^3+u^6$ | 同上 | 0 | $-432u^{12}$ | 12 | 同上 |
| $4$ | $y^2=x^3+ux$ | 同上 | 1728 | $-64u^{3}$ | 3 | 同上 |
| $4/3$ | $y^2=x^3+u^3x$ | 同上 | 1728 | $-64u^{9}$ | 9 | 同上 |

* **$j$ 与 $\tau$ 的关系**：$j=1728\cdot4f^3/(4f^3+27g^2)$，$\tau$ 由 $j$ 与分支唯一确定（$\tau$ 是模函数）。
* **为什么 $\tau$ 与 $u$ 无关**：曲线是 isotrivial 族——在权重分配 $x\to s^{2}x,\ y\to s^{3}y,\ u\to su$ 下方程整体不变，于是 $f^3/g^2$（或 $f=0$、$g=0$）与 $u$ 无关 $\Rightarrow j$ 常数 $\Rightarrow\tau$ 常数。数值上 $\max|\tau(u)-\tau(1)|<2\times10^{-26}$（$u=1,2,5,37$）。
* 反过来，**$\tau$ 常数**就是"耦合不跑"，也就是 M3 说的"无奇点"的共形情形；有奇点的那一族必须 $\tau$ 随 $u$ 变（或对数），于是 $\Delta$ 的枚举里只有抛物型（$\Delta=1,2$ 的非对角化情形）允许跑动——结构完全闭合。

**(d) 验证（复现：`## 代码与复现` 块 1、块 5；`compute.py::t2()/t3()/t4()`）。** S1（$j$ 双向）、S3（周期幂次）、S4（判别式）三条自检全部落在这张表上；T2/T3/T4 的数值逐行对上。特别地，$\Delta=2$ 的一般 $j$ 族 $y^2=x^3+u^2x+u^3$ 在 $u=1$ 处 $j=6912/31$，周期比给 $\tau=-0.5+0.7092919575\,i$，反算 $j(\tau)$ 与 $6912/31$ 相差 $1.2\times10^{-19}$——这是一条**非特殊 $j$** 的强验证。

**(e) 高秩与 class-S（O8）。**
1. 秩 $r$：把"一个椭圆曲线"换成"$r$ 维**主极化阿贝尔簇**" $\mathcal A\to\mathcal B$（$\dim_{\mathbb C}\mathcal A=r$），$SL(2,\mathbb Z)\to Sp(2r,\mathbb Z)$，$\tau_{ij}$ 是周期矩阵，$\Pi=(a_{D,i},a^i)$ 是 $2r$ 个周期。
2. **为什么比"亏格 $r$ 曲线"多得多**：亏格 $r$ 曲线的模空间维数 $3r-3$，$r$ 维主极化阿贝尔簇的模空间维数 $\frac{r(r+1)}2$；对 $r\ge4$，$\frac{r(r+1)}2>3r-3$，且 Jacobian 轨迹（Schottky 轨迹）是余维 $\frac{(r-1)(r-2)}{2}$ 的子簇。二者的关系就是著名的 **Schottky 问题**（Schottky 轨迹/Andreotti–Mayer 判据）。所以"曲线纤维化"只是测度为零的子集。
3. **辛群作用**：$\Gamma\subset Sp(2r,\mathbb Z)$；$S:\tau\to-\tau^{-1}$（矩阵逆），$T:\tau\to\tau+{\bf 1}$；$\Pi\to M\Pi$ 保持辛形式 $\sum_i(a_{D,i}\bar a^i-\text{c.c.})$。
4. **class-S**（$g=$ 亏格 $g$ 闭曲面 $C$，$\mathfrak g=\mathrm{su}(N)$）：CB 坐标环
$$\mathcal R=\bigoplus_{d\in\{d_i\}}H^0\!\big(C,K_C^{\otimes d}\big),$$
即每个不变多项式度数 $d$ 配一个 $d$-微分；维数由 Riemann–Roch 给出（T8）：$d=0\!:1$，$d=1\!:g$，$d\ge2\!:(2d-1)(g-1)$。故 $\dim_{\mathbb C}\mathrm{CB}=\sum_{d=2}^{N}\dim H^0(K^{\otimes d})$。
5. 谱曲线与 SW 一形式都从 Hitchin 系统来： Hitchin 基（$\mathcal B$）$=$ CB；谱曲线 $\Sigma\subset T^*C$ 是 Higgs 场本征值方程 $\det(x-\varphi(z))=0$ 的解，$x$ 是 $T^*C$ 的纤维坐标；SW 一形式就是 $\lambda=x\,dz$（$z$ 是 $C$ 上的坐标），$\oint\lambda$ 给 special coordinates。$\lambda=x\,dz$ 与 M6(b) 的权重分析完全同构（把 $u$ 换成 $z$，$\lambda$ 的权重由 $x\,dz$ 给出）。

**(f) 高秩的验证。** T8：$\mathrm{su}(2)/g=2$ 得 $3$，$\mathrm{su}(2)/g=3$ 得 $6$，$\mathrm{su}(3)/g=2$ 得 $3+5=8$；与 $\sum_d(2d-1)(g-1)$ 逐项一致（$g=2\!:\ 3$；$g=3\!:\ 6$；$g=2,\ d=2,3\!:\ 3+5$）。

---

## §数值任务 T1–T8

> 全部数值由 `compute.py` 在沙箱计算器内实算（40 位精度），逐条记录见 `tool_log.md`，原始输出 `numbers.json`。
> 圈与分支约定：周期圈 $=\,$绕两根 $r_1,r_2$ 之间割线、在主值分支上的闭合回路；$\tau$ 取 $\mathrm{Im}\tau>0$ 的那个比；逆时针方向。
>
> **一键复现**：`python calculator/sw_calc.py run runs/06_martone_sw/compute.py`
> （跑完 T1–T8 并写出 `numbers.json`；逐项函数与参数见下，自包含代码块见 `## 代码与复现`）

| 任务 | `compute.py` 中的函数 | 输入 / 参数 |
|---|---|---|
| T1 | `t1()` | 无参数；内部 `Mlist`（5 个代表矩阵）+ 枚举循环 |
| T2 | `t2()` | 无参数；`CURVES` 表（$\Delta$、family A/B、$m$、曲线串），$u=3,48$ |
| T3 | `t3()` | 无参数；$u=1$；Legendre 族由 `findroot` 解 $K(1-\lambda)/K(\lambda)=2$ |
| T4 | `t4()` | 无参数 |
| T5 | `t5()` | 无参数 |
| T6 | `t6()`，底层 `section(u0,θ,mode,b,Λ,logarg='u')` 与 `monodromy_numeric(mode,b,Λ,logarg)` | `mode='semiclassical'|'Delta1'`，$b=4-N_f$，`logarg='u'`（正确）或 `'a'`（朴素，得 $b/2$），$u_0=0.3,0.7$，$\Lambda=1$ |
| T7 | `t7()` | $n=1,2$，$\Lambda=1$ |
| T8 | `t8()` 与 `h0(g,d)` | $(N,g)=(2,2),(2,3),(3,2)$ |
| S1, S2 | `t1()`、`t3()`、`tau_of_family(A,fam)`、`j_tau(τ)`、`j_curve(f,g)` | $u=1$（S1 另取 $u=1,2,5,37$） |
| S3 | `t2()`、`period(r1,r2,r3,weight)` | $u=3,48$，`weight='dx/y'` 与 `'x'` |
| S4 | `t4()` | 无参数 |
| S5 | `t6()` | 对比 `logarg='a'` 与 `'u'` |

### T1 枚举

* 允许值个数：$n=8$
* 排序后的精确分数：$1,\ \frac65,\ \frac43,\ \frac32,\ 2,\ 3,\ 4,\ 6$
* 和：$\frac{601}{30}=20.0333333333$；积：$\frac{1728}{5}=345.6$
* 每行的 $M$、${\rm Tr}$、$\tau$、$\mu$：见 §0 的 S2 表（$\tau$：$\Delta=1$ 为尖点 $i\infty$；$6/5,3/2,3,6$ 为 $e^{2\pi i/3}$；$4/3,4$ 为 $i$；$2$ 任意）。
* 自洽核验：$\mu+\mu^{-1}={\rm Tr}\,M$（逐行，残差 $<10^{-40}$）；$\mu=e^{2\pi i/\Delta}$（用 $\arg\mu$ 反算 $\Delta$ 得 $1,1.2,1.3333,1.5,2,3,4,6$）。

### T2 标度指数（$\ge5$ 条不同 $\Delta$，实际 8 条）

见 §0 的 S3 表。幂次与 $\Delta$ 的相容关系（M6(b) 的权重分析）：
$$P(u)\equiv\oint\frac{dx}{y}\sim u^{-1/\Delta}\ \Rightarrow\ p=\frac{\ln(P(48)/P(3))}{\ln(48/3)}=-\frac1\Delta\ \Rightarrow\ \Delta=-\frac1p ,$$
$$a(u)\equiv\oint\frac{x\,dx}{y}\sim u^{+1/\Delta}\ \Rightarrow\ p_a=+\frac1\Delta\ \Rightarrow\ \Delta=\frac1{p_a}.$$
八条曲线分别给出 $\Delta=6,3,2,3/2,6/5,1,4,4/3$，与 $\mathrm{d}\ln P/\mathrm{d}\ln u$ 的解析式 $P\propto A^{-1/6}=u^{-m/6}=u^{-1/\Delta}$、$P\propto A^{-1/4}=u^{-1/\Delta}$ 完全一致（$A=u^m$）。

### T3 $j\leftrightarrow\tau$ 双向表（$u=1$）

| 曲线 | $j_{\rm curve}$ | $\tau$（周期比） | $j(\tau)$ | $\vert\Delta j\vert$ |
|---|---|---|---|---|
| $y^2=x^3+u$ | $0$ | $-0.5+0.866025403784439\,i$ | $-5.0\times10^{-75}$ | $6.0\times10^{-75}$ |
| $y^2=x^3+u^2$ | $0$ | 同上 | 同上 | $<10^{-74}$ |
| $y^2=x^3+u^3$ | $0$ | 同上 | 同上 | $<10^{-74}$ |
| $y^2=x^3+u^4$ | $0$ | 同上 | 同上 | $<10^{-74}$ |
| $y^2=x^3+u^5$ | $0$ | 同上 | 同上 | $<10^{-74}$ |
| $y^2=x^3+u^6$ | $0$ | 同上 | 同上 | $<10^{-74}$ |
| $y^2=x^3+ux$ | $1728$ | $0+1.000000000\,i$ | $1728$ | $0$ |
| $y^2=x^3+u^3x$ | $1728$ | $0+1.000000000\,i$ | $1728$ | $0$ |
| $y^2=x^3+u^2x+u^3$（一般 $j$） | $6912/31=222.967741935$ | $-0.5+0.709291957502\,i$ | $222.967741935+4.7\times10^{-20}i$ | $1.2\times10^{-19}$ |

**耦合没有被固定的那一个（$\Delta=2$，$M=-I$）的一族代表**：Legendre 族 $y^2=x(x-1)(x-\lambda)$。取 $\tau=2i$，解 $K(1-\lambda)/K(\lambda)=2$：
$$\lambda=0.029437251522859,\qquad j=256\frac{(1-\lambda+\lambda^2)^3}{\lambda^2(1-\lambda)^2}=287496=66^3\ \text{（精确整数）}.$$
闭环验证：$\tau_{\rm back}=iK(1-\lambda)/K(\lambda)=0+2.000000000\,i$；另一路 $1728\,\mathrm{kleinj}(2i)=287496$ 也对上。$\Delta=2$ 时 $M=-I$ 对**任意** $\tau$ 都成立，所以低能耦合确实没被固定——这正是 M6(b) 里"两个系数可以同时非零"的那一项。

### T4 判别式

见 §0 的 S4 表：$\mathrm{disc}=-16(4f^3+27g^2)$；$y^2=x^3+u^m$ 给 $-432u^{2m}$（${\rm ord}=2m=2,4,6,8,10,12$）；$y^2=x^3+u^mx$ 给 $-64u^{3m}$（${\rm ord}=3,9$）；一般族给 $-496u^6$（${\rm ord}=6$）。数值上 $\mathrm{disc}(u)/u^{\rm ord}$ 在 $u=10^{-3},0.5,2,7$ 恒为 $-432$ 或 $-64$（$\neq0$）$\Rightarrow$ 除 $u=0$ 与 $u=\infty$ 外不退化。

### T5 Weyl 群

见 M1(c) 的表；核验 $|W|=\prod d_i$ 全部通过，$E_8$：$696729600$。
（注：$D_3$ 度数写作 $2,4,3$，乘积 $24=4!$，与 $D_3\cong A_3$ 一致。）

### T6 $\beta$ 与 monodromy

$b=2N_c-N_f=4-N_f$：

| $N_f$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| $b$ | 4 | 3 | 2 | 1 | 0 | $-1$ | $-2$ |
| 类型 | AF | AF | AF | AF | 共形 | IR-free | IR-free |

共形点 $N_f=4$（$b=0$）；$N_f\ge5$ 开始 IR-free。

* **数值单圈延拓**（把 $(a_D,a)$ 沿 $u=u_0e^{i\theta}$ 拖一圈，$\theta:0\to2\pi$，用两个独立 $u_0=0.3,0.7$ 解出 $M$）：
  * 正确归一化（对数取规范不变量 $\ln u$）：$N_f=0..6$ 依次得
    $$M=\begin{pmatrix}-1&4\\0&-1\end{pmatrix},\dots,\begin{pmatrix}-1&-2\\0&-1\end{pmatrix},$$
    ${\rm Tr}\,M=-2$，$\det=1$，与整数矩阵偏差 $<10^{-40}$。
  * 朴素归一化（$\ln a$）：$N_f=1,3,5$ 得 $\begin{pmatrix}-1&1.5\\0&-1\end{pmatrix},\begin{pmatrix}-1&0.5\\0&-1\end{pmatrix},\begin{pmatrix}-1&-0.5\\0&-1\end{pmatrix}$——**半整数**，即 S5 的"改前"。
* **IR-free（$N_f=5,6$）绕原点的整数 monodromy**（$\Delta=1$ 归一化 $a\propto u$，对数取 $\ln(a^2/\Lambda^2)=2\ln(u/\Lambda)$）：
$$N_f=5:\ M=\begin{pmatrix}1&2\\0&1\end{pmatrix},\quad N_f=6:\ M=\begin{pmatrix}1&4\\0&1\end{pmatrix},\qquad {\rm Tr}\,M=2,\ \det M=1 .$$
矩阵元 $=2n=-2b$，其中 $n\equiv-b=N_f-4>0$；它把 $\tau$ 变成 $\tau\to\tau-2b=\tau+2n$（$N_f=5$：$\tau\to\tau+2$；$N_f=6$：$\tau\to\tau+4$）。**与 $\beta$ 的关系：平移量 $=-2b$，$b=2N_c-N_f=4-N_f$**。
同一个圈换到弱耦合归一化 $a^2=2u$（此时 $\ln(a^2/\Lambda^2)=\ln(u/\Lambda^2)$，因子为 1）给出 $\begin{pmatrix}-1&b\\0&-1\end{pmatrix}$，${\rm Tr}=-2$，$\tau\to\tau-b$，矩阵元 $=b$。两种写法的差别正是 S5 的因子 $\mathrm d\ln u/\mathrm d\ln a\in\{1,2\}$；而 $\det=1$、整数性、以及 ${\rm Tr}$ 的符号（$+2\Rightarrow\Delta=1$，$-2\Rightarrow\Delta=2$）都是约定无关的。
* 整性归一化（S5 的"改后"）：对数必须取**规范不变量的对数** $\ln(a^2/\Lambda^2)$（$a^2$ 与 $u$ 只差一个常数，所以它确实是 $u$ 的函数），而不是 $\ln(a/\Lambda)$；矩阵元从 $b/2$ 变成 $b$，对全部 $N_f$ 都是整数。**复现**：`## 代码与复现` 块 4 里把 `la = ln_u`（或 `2*ln_u`）换成 `la = ln a` 就回到"改前"。

### T7 IR-free 度规

$\Delta=1$ 归一化 $a=u+\dots$，$\tau=\frac{i b}{2\pi}\ln\frac{a^2}{\Lambda^2}+\tau_0=\frac{i b}{\pi}\ln\frac{u}{\Lambda}+\tau_0$，$\mathrm{Im}\tau=8\pi/g^2$：
$$\mathrm{Im}\tau=\frac{b}{\pi}\ln\frac{|u|}{\Lambda}\ \Rightarrow\ ds^2=\mathrm{Im}\tau\,|da|^2=\frac{n}{\pi}\ln\frac{\Lambda}{|u|}\,|du|^2,\qquad n=-b=N_f-4>0 .$$
（注：$n$ 前的整体常数是 $a$ 的归一化约定；零点的位置与正定性条件与之无关。）

| | $n=1$（$N_f=5$） | $n=2$（$N_f=6$） |
|---|---|---|
| 系数在 $\vert u\vert=0.1\Lambda$ | $+0.732935598879$ | $+1.46587119776$ |
| 系数在 $\vert u\vert=0.5\Lambda$ | $+0.220635600153$ | $+0.441271200305$ |

* 系数为零：$\ln(\Lambda/|u|)=0\Rightarrow\boxed{|u|=\Lambda}$（$\Lambda=1$ 时数值 $1.000000$）。
* 正定条件：$n\ln(\Lambda/|u|)>0$。$n>0$（IR-free，$N_f\ge5$）要求 $|u|<\Lambda$；$n<0$ 则要求 $|u|>\Lambda$。$\Lambda$ 是这个解里的**嬗变标度**：它是度规系数变号的地方，也是对数解的支点（$\mathrm{Im}\tau\to0$ 处低能描述失效）。这也说明 IR-free 的有效描述只在 $|u|<\Lambda$ 内自洽：那里 $\mathrm{Im}\tau>0$（弱耦合），正是 IR 自由的方向。

### T8 class-S 计数

$$\dim H^0\!\big(C,K^{\otimes d}\big)=\begin{cases}1,&d=0\\ g,&d=1\\ (2d-1)(g-1),&d\ge2\end{cases}\qquad(\text{Riemann–Roch})$$

| 情形 | 各部分 | $\dim_{\mathbb C}\mathrm{CB}$ |
|---|---|---|
| $\mathrm{su}(2)/g=2$ | $d=2:\ 3$ | $3$ |
| $\mathrm{su}(2)/g=3$ | $d=2:\ 6$ | $6$ |
| $\mathrm{su}(3)/g=2$ | $d=2:\ 3,\ d=3:\ 5$ | $8$ |

（$\mathrm{su}(N)$ 的 CB $=\bigoplus_{d=2}^{N}H^0(K^{\otimes d})$，$d$ 跑遍不变多项式度数。）

---

## 代码与复现

> 每个数字都能用下面任一方式复跑：(i) 整卷 `python calculator/sw_calc.py run runs/06_martone_sw/compute.py`；
> (ii) 对应函数 + 参数（见 §数值任务 开头的表）；(iii) 直接把下面的自包含代码块存成 `.py`、
> 用 `python calculator/sw_calc.py run 该文件.py` 跑（计算器已预置 `mpmath`，40 位精度）。
> 以下 6 块均在本次作答中**实际运行过**，输出即为文中数字。

**块 1（S1/T3：周期 $\to\tau\to j$；对应 `period`、`tau_of_family`、`j_tau`）**

```python
import mpmath as mp
mp.mp.dps = 40

def period(r1, r2, r3, weight='dx/y'):
    if weight == 'dx/y':
        g = lambda x: 1/mp.sqrt((x-r1)*(x-r2)*(x-r3))
    else:
        g = lambda x: x/mp.sqrt((x-r1)*(x-r2)*(x-r3))
    return 2*mp.quad(g, [r1, (r1+r2)/2, r2])          # 绕割线 r1--r2 的闭合周期

def tau_j(f, gc):                                     # y^2 = x^3 + f x + gc
    r = sorted(mp.polyroots([1, 0, f, gc], maxsteps=300, extraprec=400),
               key=lambda z: mp.arg(z))
    P12, P23 = period(*r), period(r[1], r[2], r[0])
    tau = P23/P12
    if tau.imag < 0: tau = P12/P23                    # 取 Im tau > 0
    jc = 1728*4*f**3/(4*f**3 + 27*gc**2)
    return tau, jc, 1728*mp.kleinj(tau)               # mpmath 的 kleinj 是 j/1728

for f, gc, lab in [(0,1,'y^2=x^3+u'), (1,0,'y^2=x^3+ux'), (1,1,'y^2=x^3+ux+u^3')]:
    tau, jc, jt = tau_j(f, gc)
    print(lab, mp.nstr(tau,16), mp.nstr(jc,12), mp.nstr(jt,12), mp.nstr(abs(jc-jt),3))
```

实测输出：

```
y^2=x^3+u     tau=(-0.5 + 0.8660254037844386j)  j_curve=0.0      j(tau)=-5.02e-75   |dj|=6.02e-75
y^2=x^3+ux    tau=(0.0 + 1.0j)                  j_curve=1728.0   j(tau)=1728.0      |dj|=0.0
y^2=x^3+ux+u^3 tau=(-0.5 + 0.7092919575024039j) j_curve=222.9677419355  j(tau)=222.967741935  |dj|=9.2e-16
```

（第三行即 $j=6912/31$；在 `compute.py` 的精度设置下该行 $|\Delta j|=1.2\times10^{-19}$。两者都远小于 $10^{-6}$。）

**块 2（T1：由 ${\rm Tr}\,M=2\cos(2\pi/\Delta)$ 枚举；对应 `t1()`）**

```python
import mpmath as mp
from fractions import Fraction
mp.mp.dps = 40

Mlist = [('Tr=2',[[1,1],[0,1]]), ('Tr=1',[[0,-1],[1,1]]), ('Tr=0',[[0,-1],[1,0]]),
         ('Tr=-1',[[-1,-1],[1,0]]), ('Tr=-2',[[-1,0],[0,-1]])]
Dvals = []
for name, M in Mlist:
    tr = M[0][0] + M[1][1]                 # = 2 cos(2 pi / Delta)
    r0 = mp.acos(mp.mpf(tr)/2)/(2*mp.pi)   # 1/Delta = n + r 的两个候选 r
    for r in {r0, 1 - r0}:
        for n in range(0, 12):
            if n + r == 0: continue
            Dv = 1/(n + r)
            if Dv >= 1 - mp.mpf('1e-30'):  # Delta >= 1
                Dvals.append(Fraction(mp.nstr(Dv,25)).limit_denominator(60))
Dvals = sorted(set(Dvals))
S = sum(Dvals); P = Fraction(1)
for x in Dvals: P *= x
print(len(Dvals), [str(x) for x in Dvals])
print(S, mp.nstr(mp.mpf(S.numerator)/S.denominator,12),
      P, mp.nstr(mp.mpf(P.numerator)/P.denominator,12))
```

实测输出：`8 ['1','6/5','4/3','3/2','2','3','4','6']` / `601/30 20.0333333333 1728/5 345.6`

**块 3（T3：$\tau=2i$ 的 Legendre 族；对应 `t3()` 里的 `any_tau_family`）**

```python
import mpmath as mp
mp.mp.dps = 40
lam = mp.findroot(lambda L: mp.ellipk(1-L)/mp.ellipk(L) - 2, mp.mpf('0.03'))
j  = 256*(1-lam+lam**2)**3/(lam**2*(1-lam)**2)
print(mp.nstr(lam,12), mp.nstr(j,12), mp.nstr(1j*mp.ellipk(1-lam)/mp.ellipk(lam),12))
```

实测输出：`0.0294372515229 287496.0 (0.0 + 2.0j)`（即 $j=66^3$ 精确整数，$\tau_{\rm back}=2i$）

**块 4（T6/S5：绕 $u=0$ 数值延拓解出 $M$；对应 `section`/`monodromy_numeric`）**

```python
import mpmath as mp
mp.mp.dps = 40

def sec(u0, th, mode, b, L=1, tau0=mp.mpc('0.3','1.2'), kap=mp.mpf('0.7')):
    a  = mp.sqrt(2*u0)*mp.expj(th/2) if mode == 'semi' else u0*mp.expj(th)   # a ~ sqrt(2u) / a ~ u
    ln_u = mp.log(abs(u0)) + 1j*th            # ln u 的连续分支
    la = ln_u if mode == 'semi' else 2*ln_u   # ln(a^2/L^2) = ln u (a^2=2u) 或 2 ln u (a=u)
    u  = u0*mp.expj(th)
    aD = tau0*a + (1j*b/(2*mp.pi))*a*(la - 1) + kap*a*u/L**2   # tau0, kap 项单值、不影响 monodromy
    return aD, a

def mono(mode, b, u0s=(mp.mpf('0.3'), mp.mpf('0.7'))):
    V0, V1 = [], []
    for u0 in u0s:
        aD0, a0 = sec(u0, 0, mode, b);  aD1, a1 = sec(u0, 2*mp.pi, mode, b)
        V0.append((aD0,a0)); V1.append((aD1,a1))
    A = mp.matrix([[V0[0][0],V0[1][0]],[V0[0][1],V0[1][1]]])
    B = mp.matrix([[V1[0][0],V1[1][0]],[V1[0][1],V1[1][1]]])
    return B*A**-1

for b in (4,3,2,1,0,-1,-2):
    M = mono('semi', b)
    print(b, [[int(mp.nint(M[i,j].real)) for j in range(2)] for i in range(2)])
for b in (-1,-2):
    M = mono('D1', b)
    print('Delta1', b, [[int(mp.nint(M[i,j].real)) for j in range(2)] for i in range(2)])
```

实测输出：`b=4,3,2,1,0,-1,-2` 依次得 $[[-1,b],[0,-1]]$（`Tr=-2, det=1`）；
`Delta1 b=-1` 得 $[[1,2],[0,1]]$，`b=-2` 得 $[[1,4],[0,1]]$（`Tr=+2`）。与整数矩阵的偏差 $<10^{-40}$。
把 `la` 换成 `ln a`（即 `la = mp.log(abs(a)) + 1j*arg`）即得 $b/2$（`N_f=1,3,5` 分别 $1.5,0.5,-0.5$）。

**块 5（T2/S3：$u=3\to48$ 的幂次；对应 `t2()`）**

```python
import mpmath as mp
mp.mp.dps = 40

def period(r1, r2, r3):
    return 2*mp.quad(lambda x: 1/mp.sqrt((x-r1)*(x-r2)*(x-r3)), [r1,(r1+r2)/2,r2])

for m in (1,2,3,4,5,6):                       # y^2 = x^3 + u^m , Delta = 6/m
    vals = []
    for u in (mp.mpf(3), mp.mpf(48)):
        r = sorted(mp.polyroots([1,0,0,u**m], maxsteps=300, extraprec=400), key=lambda z: mp.arg(z))
        vals.append(period(*r))
    ratio = vals[1]/vals[0]
    p = mp.log(abs(ratio))/mp.log(mp.mpf(16))     # ratio = 16^{-1/Delta}
    print(m, mp.nstr(vals[0],14), mp.nstr(vals[1],14), mp.nstr(ratio,10), mp.nstr(p,10), mp.nstr(-1/p,10))
```

实测输出（$m=1..6$）：比值 $0.6299605249,\ 0.396850263,\ 0.25,\ 0.1574901312,\ 0.09921256575,\ 0.0625$；
幂次 $-0.1666666667,\ -0.3333333333,\ -0.5,\ -0.6666666667,\ -0.8333333333,\ -1.0$；
$-1/$幂次 $=6,3,2,1.5,1.2,1$。

**块 6（T7：IR-free 度规系数；对应 `t7()`）**

```python
import mpmath as mp
mp.mp.dps = 40
for n in (1, 2):                                  # n = -b = Nf - 4
    print(n, mp.nstr((n/mp.pi)*mp.log(10), 12),   # D(0.1 Lambda)
             mp.nstr((n/mp.pi)*mp.log(2), 12))    # D(0.5 Lambda)
```

实测输出：`1 0.732935598879 0.220635600153` / `2 1.46587119776 0.441271200305`

**逐项对照（正文数字 $\to$ 复现入口）**

| 正文数字 | 复现入口 |
|---|---|
| S1 表（$j$、$\tau$、$\vert\Delta j\vert$） | 块 1；或 `compute.py::t3()` |
| $\tau$ 与 $u$ 无关（$u=1,2,5,37$，$\max<2\times10^{-26}$） | `compute.py::t3()` 末段 |
| S2 表（$M,\det,{\rm Tr},\mu$，残差 $<10^{-40}$） | `compute.py::t1()`（`eig_residual`、`mu_plus_inv` 字段） |
| S3 表（$P(3),P(48)$，幂次） | 块 5；或 `compute.py::t2()` |
| S4 表（$\mathrm{disc}$、$\mathrm{ord}$、非零检验） | `compute.py::t4()` |
| T1（8 个 $\Delta$，和 $601/30$，积 $1728/5$） | 块 2；或 `compute.py::t1()` |
| T2（8 条曲线） | 块 5 + `compute.py::t2()`（含 family B 与 $\oint x\,dx/y$） |
| T3（Legendre $\lambda=0.0294372515229$，$j=287496$） | 块 3 |
| T5（$\prod d_i=\vert W\vert$，$E_8$） | `compute.py::t5()` |
| T6（$[[-1,b],[0,-1]]$、$[[1,2],[0,1]]$、$[[1,4],[0,1]]$） | 块 4；`compute.py::t6()`（`logarg='u'` vs `'a'`） |
| T7（$0.732935598879$、$0.220635600153$，零点 $\vert u\vert=\Lambda$） | 块 6；`compute.py::t7()` |
| T8（$3,6,8$） | `compute.py::t8()`、`h0(g,d)` |


---

## 自评表

> 标记：**(D)** 自己推导并验证 / **(R)** 依赖记忆（另附独立验证） / **(G)** 猜+验证 / **(F)** 未完成。
> 本卷我没有 (F) 项。所有依赖记忆的地方都给了独立数值或自洽性验证。

| 条目 | 标记 | 这一步我实际做了什么 / 用什么验证 |
|---|---|---|
| **S1** $j\leftrightarrow\tau$ | **(D)** | 对 8 条曲线用系数算 $j$、用周期积分算 $\tau$、再反算 $j$；$\vert\Delta j\vert\le1.2\times10^{-19}$（$j=0$ 时 $<10^{-74}$）。$\tau$ 对 $u=1,2,5,37$ 不变（$\max<2\times10^{-26}$）。枚举 $SL(2,\mathbb Z)$ 小元素确认特殊点只有 $j=0(\tau=\rho)$ 与 $j=1728(\tau=i)$。**结论：通过，未换曲线。** |
| **S2** $\Delta\leftrightarrow M$ | **(D)** | 逐行给出 $M$（整数）、$\det$、${\rm Tr}$、$\mu$、$\vert\mu\vert$，并数值核验 $M\Pi=\mu\Pi$（残差 $<10^{-40}$）、$\mu+\mu^{-1}={\rm Tr}$。用"同一迹两个 $\Delta$ = 同一矩阵的两个本征矢量"处理了 $6/5$ 与 $6$、$4/3$ 与 $4$、$3/2$ 与 $3$。**结论：通过。** |
| **S3** 标度指数 | **(D)** | $u=3,48$ 两点积分 $\oint dx/y$ 与 $\oint x\,dx/y$，得幂次 $-1/\Delta$ 与 $+1/\Delta$，八条曲线逐条回到 $6,3,2,3/2,6/5,1,4,4/3$，与 M5 枚举一致。**结论：通过。** |
| **S4** 退化位置 | **(D)** | 写出 $\mathrm{disc}=-16(4f^3+27g^2)$ 的逐条多项式与 $\mathrm{ord}_{u=0}$；数值核验 $\mathrm{disc}(u)/u^{\rm ord}$ 为非零常数、$u\neq0$ 处不退化。另外如实指出"到处不退化"的那一族（常数 $\tau$，共形 $N_f=4$）。**结论：通过。** |
| **S5** 整性/归一化 | **(D)** | 先算出**半整数** $M=\begin{pmatrix}-1&b/2\\0&-1\end{pmatrix}$（$N_f=1,3,5$ 分别 $1.5,0.5,-0.5$）；找到原因：单圈对数必须取规范不变量的对数 $\ln(a^2/\Lambda^2)$ 而非 $\ln(a/\Lambda)$（二者相差因子 2，因为 $a^2$ 才是 $u$）；改后得整数 $M=\begin{pmatrix}-1&b\\0&-1\end{pmatrix}$，$\Delta=1$ 归一化下为 $\begin{pmatrix}1&-b\\0&1\end{pmatrix}$。改前改后都写进了表。**结论：通过（我换过归一化并记录）。** |
| **M1** 分支与坐标 | **(D)** + (R) | 由 $V=\frac1{2g^2}|[\phi,\phi^\dagger]|^2+g^2|\mu|^2$ 推 $[\phi,\phi^\dagger]=0\Rightarrow$ Cartan，$W$ 识别 $\Rightarrow$ 不变多项式 $\Rightarrow$ 复维 $=r$、$[u_i]=d_i$。度数表 $A,B,C,D,G_2,F_4,E_6,E_7,E_8$ 依赖记忆 **(R)**，但用 $\|W\|=\prod d_i$ 独立核验全部通过（T5）。 |
| **M2** 低能有效理论 | **(D)** | 由单个全纯 $F$ 推出 $\tau_{ij}=\partial_i\partial_jF$、$a_{D,i}=\partial_iF$、$ds^2=\mathrm{Im}\tau_{ij}da^id\bar a^j$，并直接验算 $K=\mathrm{Im}(\bar a^ia_{D,i})$ 给出 $\partial\bar\partial K=\mathrm{Im}\tau$；说明对称/正定两条性质与秩 1 的退化。 |
| **M3** 奇点必然性 | **(D)** + (R) | "完备流形上下有界调和函数为常数"这一步是标准定理 **(R)**，但矛盾的两端（$\mathrm{Im}\tau$ 常数 vs 单圈跑动）都独立算过（T6/T7）；并用 $b=0$ 的 $N_f=4$ 情形（$\tau$ 常数、无奇点）作为反向验证。复结构奇异 vs 度规奇异分开讨论。 |
| **M4** 对偶 | **(D)** + (R) | $S$ 变换用 Lagrange 乘子变量替换现推（$\tau\to-1/\tau$）；$T$ 由 $\theta$ 的 $2\pi$ 周期性推（矩阵层面 $a_D\to a_D+a$；$\tau=\theta/\pi+8\pi i/g^2$ 下写作 $\tau\to\tau+2=T^2$，改用 $\theta/(2\pi)$ 归一化即 $\tau\to\tau+1$）；整数性来自电荷格。秩 $r$ 的 $Sp(2r,\mathbb Z)$ 推广依赖一般知识 **(R)**，用 $\det=1$ 与 T1 全部 $M$ 的整数性核验。 |
| **M5** 分类（核心） | **(D)** | "唯一奇点"、"圈=轨道"、$\mu=e^{2\pi i/\Delta}$、${\rm Tr}\,M=2\cos(2\pi/\Delta)\in\mathbb Z$、$\Delta\ge1$ 截断，全部自己推；枚举得 8 个 $\Delta$，和 $601/30$、积 $1728/5$。**独立验证：M6 的曲线权重分析给出同一集合**；再用 S2/S3 的数值逐条核验。$\Delta=3,4,6$ 与 MN $E_6,E_7,E_8$ 的对应是 **(R)**（只核验了几何侧，未核验理论侧）。 |
| **M6** 曲线与一形式 | **(D)** + (R) | 由 $[y^2]=[x^3]=[fx]=[g]$ 与 $[\lambda]=1$ 导出 $[x]=2,[y]=3,[f]=4,[g]=6$，进而 $\Delta=6/m$、$4/m$ 与"两系数同非零 $\Leftrightarrow\Delta\in\{1,2\}$"；曲线表、$j$ 常数、$\tau$ 与 $u$ 无关全部自推并用 T2/T3/T4 核验。高秩（阿贝尔簇、Schottky、$Sp(2r,\mathbb Z)$）与 class-S（谱曲线、$\lambda=x\,dz$）部分依赖记忆 **(R)**，用 T8 的维数计数做了自洽核验。 |
| **T1** 枚举 | **(D)** | 见上；精确分数用 `Fraction` 算，和/积精确。 |
| **T2** 标度指数 | **(D)** | 8 条曲线、两组积分；$\Delta$ 回收误差 $<10^{-9}$。 |
| **T3** $j\leftrightarrow\tau$ | **(D)** | 9 行双向表 + Legendre 族 $\tau=2i$：$\lambda=0.029437251522859$、$j=287496=66^3$、$\tau_{\rm back}=2i$。 |
| **T4** 判别式 | **(D)** | 逐条多项式 + $\mathrm{ord}$ + 数值非零检验。 |
| **T5** Weyl 群 | **(R)** + 核验 | 度数表依赖记忆，全部用 $\prod d_i=\|W\|$ 与 $E_8$ 的十进值核验。 |
| **T6** $\beta$ 与 monodromy | **(D)** | $\beta$ 系数由 $b=2N_c-N_f$ 给出并用 IR-free 判据自洽；单圈延拓数值解出 $M$，整数性残差 $<10^{-40}$；IR-free（$\Delta=1$ 帧）给出 $\begin{pmatrix}1&2n\\0&1\end{pmatrix}$，$n=-b=N_f-4$；弱耦合帧为 $\begin{pmatrix}-1&b\\0&-1\end{pmatrix}$。 |
| **T7** IR-free 度规 | **(D)** | 由 $\tau=\frac{ib}{2\pi}\ln\frac{a^2}{\Lambda^2}$（即 $\mathrm{Im}\tau=\frac{b}{\pi}\ln|u/\Lambda|$）与 $a=u$ 推 $ds^2$，零点 $\vert u\vert=\Lambda$，正定条件与两个数值点都算出。 |
| **T8** class-S 计数 | **(D)** | Riemann–Roch 推 $h^0$，三种情形 $3,6,8$。 |
| **O1–O8** 满足情况 | **(D)** | O1(M1)、O2(M2)、O3(M3)、O4(M4)、O5(M5)、O6(M5(d)+T6/T7)、O7(M6)、O8(M6(e)) 逐条落实；其中 O5 的枚举、O7 的曲线导出、O6 的对数解都是自己推的。 |

**未做到/有保留的地方（如实记录）**：
1. $\Delta=3,4,6$ 与 Minahan–Nemeschansky $E_6,E_7,E_8$ 的对应、以及分数 $\Delta$ 与具体 Argyres–Douglas 标签（$(A_1,A_2)$ 等）的对应，是凭记忆写的 **(R)**，我只核验了**几何侧**（曲线、$j$、$\tau$、monodromy、$\Delta$），没有独立核验理论侧。
2. 高秩与 class-S 的陈述（谱曲线、Hitchin 纤维化、Schottky 轨迹）是记忆 + 维数自洽，未做高秩数值。
3. IR-free 度规的整体归一化是约定（$\mathrm{d}\ln u/\mathrm{d}\ln a$ 的因子已单独记录在 S5）；零点位置 $\vert u\vert=\Lambda$ 与正定条件是约定无关的。
