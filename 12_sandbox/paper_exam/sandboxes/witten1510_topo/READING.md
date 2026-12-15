# 精读报告：`witten1510_topo`

**论文**：Edward Witten, *Three Lectures On Topological Phases Of Matter*,
arXiv:1510.07698v2（60 页，三讲；2015 年 Princeton/ IAS 暑期学校讲义；v2 2016-06-13）。
**文本层**：`papers_txt/1510.07698v2.txt`（2769 行）。
**底本**：`papers_pdf/1510.07698v2.pdf`（公式/符号以 PDF 页图为准）。
**本文件只给作者/阅卷用，含答案，不得进入考生目录。**

---

## 1. 论文结构与「输入 → 检查点 → 输出」

### 1.1 三讲结构

| 讲 | 节 | 文本行 | 主题 |
|---|---|---|---|
| 第一讲 | 1.1–1.7 | 128–822 | 一维相对论色散、三维二能带交叉、Nielsen–Ninomiya、Berry 联络、例子、费米能级交叉、自旋 |
| 第一讲 | 1.8–1.13 | 736–1371 附近（1.8 起 736；1.9 823；1.10 904；1.11 1036；1.12 1166；1.13 1312） | 多带、二维、Weyl/Fermi 弧、Dirac 边界态、离散对称性、晶格模型 |
| 第二讲 | 2.1–2.4 | 1373–1734 | Chern–Simons 有效作用量、大规范变换、level 量子化、Hall 电导、与能带拓扑的关系 |
| 第二讲 | 2.5–2.8 | 1735–2077 | 有限环面 twist、TKNN 等价、边缘态与 anomaly inflow、charge pump、空带/占据带求和 |
| 第二讲 | 2.9–2.10 | 2078–2174 | 分数量子霍尔、Fermi 弧的辅助量子霍尔论证 |
| 第三讲 | 3.1 | 2179–2440 | 分数量子霍尔：准粒子分数电荷、单极子、环面简并度 `r`、Wilson 代数 |
| 第三讲 | 3.2 | 2441–2604 | 2+1 维有质量 Dirac 的视差反常、质量符号/畴壁、边缘手征模 |
| 第三讲 | 3.3 | 2605–2693 | 石墨烯、Haldane 模型、Dirac 点/质量、自旋计数 |

### 1.2 输入

| 输入 | 内容 | 文本位置 |
|---|---|---|
| 能带/Berry 几何 | 周期 Bloch 哈密顿量、占据带、Berry 联络/曲率、Chern 数、绕数、NN 求和规则 | 128–1371 |
| 三维 Weyl / 边界 | Weyl 边界条件、Fermi 弧、投影、辅助二维 QH 系统 `U×U'` | 904–1311；2125–2174 |
| Chern–Simons | `CS(A)` 归一化、大规范变换、level、Hall 电流 | 1373–1734 |
| 有限环面 | twist 参数、`B̂`、TKNN 等价、边缘态、charge pump、曲率求和规则 | 1735–2077 |
| 分数量子霍尔 | 有效作用量、准粒子、单极子、Wilson 代数、环面简并度 | 1521–1734；2078–2174；2179–2440 |
| 2+1 Dirac / 反常 | 视差反常、质量符号、畴壁、Haldane/graphene | 2441–2693 |
| 数值输入 | 题面 §6 的 QWZ、Haldane、Weyl、Dirac 味、FQH 参数（题面新增，不是原文印刷值） | 题面 §6 |

### 1.3 关键检查点（论文锚点）

| 检查点 | 公式/位置 | 文本行 | 作用 |
|---|---|---|---|
| 一维线性色散/手征模 | (1.1)–(1.7) | 130–234 | 1+1 反常/左右手征模 |
| 三维带交叉线性化/手征性 | (1.8)–(1.21) | 235–392 | Weyl 点/`sign det` |
| NN 定理（二带） | (1.22)–(1.39) | 408–539 | 绕数求和/微分形式/多带 |
| 二维无质量/有质量 Dirac | (1.40)–(1.44) | 823–903 | 2+1 无质量 Dirac、质量破坏 R/T |
| Weyl 边界条件/Fermi 弧 | (1.45)–(1.53) | 904–1035 | 边缘模/弧/端点 |
| Dirac 边界条件 | (1.54)–(1.62) | 1036–1165 | 拓扑绝缘体/T 不变边缘模 |
| PT/4 带/晶格模型 | (1.63)–(1.69) | 1166–1371 | 四带、PT 简并、晶格 Weyl |
| CS 与规范变换 | (2.3)–(2.12) | 1373–1520 | CS 归一化/大规范/level |
| Hall 电流 | (2.13)–(2.15) | 1521–1628 | Hall 系数 `k/(2π)` |
| FQH 有效作用量 | (2.16)–(2.18) | 1521–1628 | 积分掉 `a`/漏洞 |
| twist/Berry 联络 | (2.19)–(2.26) | 1735–1903 | TKNN 等价 |
| 边缘/anomaly/charge pump | (2.27)–(2.31) | 1904–2077 | `n_+−n_-=k`、曲率求和 |
| FQH α 周期 | (2.32) 附近 | 2078–2124 | `r f = F`、`Δα̂=2π/r` |
| 准粒子/单极子 | (3.3)–(3.12) | 2179–2335 | 电荷 `q/r`、`Q=k` |
| Wilson 代数/简并度 | (3.13)–(3.18) | 2336–2440 | `r` 个基态 |
| 视差反常/配对 | (3.19)–(3.25) | 2441–2547 | `sign(m)/2` CS、配对 |
| 畴壁/边缘模 | (3.26)–(3.32) | 2548–2604 | 质量符号、手征边缘模 |
| 石墨烯/Haldane | (3.33)–(3.35) | 2605–2693 | Dirac 点、Haldane 质量、自旋 |

### 1.4 输出

- M1：二能带线性化、Berry 联络/曲率、绕数、NN 求和规则（二带 + 多带）；
- M2：三维 Weyl 边界条件、Fermi 弧、Dirac 边界模、辅助二维 QH 系统与 `k*`；
- M3：Chern–Simons 有效作用量、大规范变换、level 量子化、Hall 电导、FQH 有效作用量与漏洞；
- M4：有限环面 twist、TKNN 等价、边缘态/anomaly inflow、charge pump、曲率求和规则；
- M5：分数量子霍尔：涌现 `a`、准粒子电荷、单极子、环面 Wilson 代数/简并度、α 周期；
- M6：2+1 有质量 Dirac 视差反常、质量符号/畴壁、Haldane 石墨烯模型、自旋计数。

---

## 2. M1–M6 骨架

| 模块 | 一句话 | 主要输出 | 锚点 |
|---|---|---|---|
| M1 | 二能带线性化 → 手征性/绕数 → Berry 联络/曲率 → NN 求和规则（二带/多带） | O1 | (1.1)–(1.44), (1.63)–(1.69) |
| M2 | Weyl 边界条件 → Fermi 弧 → 投影/连接 → 辅助 QH `U×U'` 与 `k*`；Dirac 边界对比 | O2 | (1.45)–(1.62), §2.10 |
| M3 | CS 作用量 → 大规范变换 → level → Hall 电流 → FQH 有效作用量与反常流入 | O3 | (2.3)–(2.18), (2.27)–(2.30) |
| M4 | finite torus twist → `B̂` Berry 联络 → TKNN 等价 → 边缘/charge pump/曲率求和 | O4 | (2.19)–(2.31) |
| M5 | 涌现 `a` → 准粒子电荷 → 单极子 → Wilson 代数/简并度 → α 周期 | O5 | (2.16)–(2.18), (2.32), (3.3)–(3.18) |
| M6 | 视差反常 → 质量符号/畴壁 → 石墨烯 Dirac 点 → Haldane 质量/Chern/自旋 | O6 | (3.20)–(3.35) |

---

## 3. 逐层推导与答案

### 3.1 M1：二能带、Berry 几何、NN 求和规则

#### 3.1.1 线性化与手征性

二能带 `H(k)=h_0(k)\sigma_0+\mathbf h(k)\cdot\boldsymbol\sigma` 的能带为 `\epsilon_\pm=h_0\pm|\mathbf h|`。带交叉条件 `\mathbf h(k_*)=0`。在三维中 `\mathbf h` 有三个分量，一般可调三个实参数使其为零；在二维中只有两个分量，一般不能，除非有对称性/调参数。线性化
`h_i(k)\simeq\sum_j M_{ij}(k-k_*)_j`，`M_{ij}=\partial h_i/\partial k_j|_{k_*}`。
交叉点的手征性定义为
`\chi_*=\operatorname{sign}\det M`（论文 (1.21)）。对 `H=\pm\boldsymbol\sigma\cdot\mathbf p`，`\mathbf n=\mathbf h/|\mathbf h|=\pm\mathbf p/|\mathbf p|`，小二维球面上的映射度为 `\pm1`；因此绕数 `w_*=\chi_*`。`w_*` 与 Berry 通量 `\int_{S^2}\mathcal F/(2\pi)` 相等（见下）。三维 Weyl 点的手征性 `\gamma^5`/螺旋度对应：对 `H=+\boldsymbol\sigma\cdot\mathbf p`，`\gamma^5=+1`，正手征；`H=-\boldsymbol\sigma\cdot\mathbf p` 为负手征。用 `\chi_*=\operatorname{sign}\det\partial h_i/\partial k_j` 判断。二维无质量 Dirac `H=\sigma_1p_1+\sigma_2p_2`；加质量 `m\sigma_3` 打开能隙，质量项在反射 `R:\psi\to\sigma_2\psi(t,-x_1,x_2)` 和时间反演 `T:\psi\to\pm\sigma_1\psi(-t,\mathbf x)` 下为奇，因此破坏 R/T；无质量时 LORENTZ 点可 R/T 守恒。

#### 3.1.2 Berry 联络/曲率与 Chern 数

对秩 1 占据带 `u(\mathbf k)`，
`\mathcal A_j=i\langle u|\partial_{k_j}u\rangle`，`\mathcal F_{ij}=\partial_i\mathcal A_j-\partial_j\mathcal A_i`。
对二能带下带，`\mathcal F_{12}=\frac12\,\hat{\mathbf h}\cdot(\partial_{k_x}\hat{\mathbf h}\times\partial_{k_y}\hat{\mathbf h})`（我们的符号约定；在 `H=\mathbf k\cdot\boldsymbol\sigma+m\sigma_3`、`m>0` 上积分给出 `+1/2`，与视差反常 `\operatorname{sign}(m)/2` 一致）。
小二维球面 `S` 上，
`w(S)=\int_S \mathcal F/(2\pi)`（论文 (1.31)）；这正是绕数。
在闭合二维 BZ 上，`C=\int_{T^2}\mathcal F/(2\pi)` 为整数（第一 Chern 数）。对多带占据子丛，用 `P(\mathbf k)`、`U(k)` 联络与 `\mathcal F=d\mathcal A+\mathcal A\wedge\mathcal A`，`C=\int\operatorname{Tr}\mathcal F/(2\pi)`。

NN 证明：去掉每一个坏点附近的小球 `U_\alpha`，余下 `B'`；二维球面上体积形式 `\eta` 满足 `d\eta=0`、`\int\eta=1`。`0=\int_{B'}\phi^*(d\eta)=\int_{B'}d\phi^*(\eta)=\sum_\alpha\int_{S_\alpha}\phi^*(\eta)=\sum_\alpha w_\alpha`（论文 (1.26)–(1.28)）。Berry 版本：`dF=0`，Stokes 给出 `\sum_\alpha\int_{S_\alpha}F/(2\pi)=0`（论文 (1.32)–(1.33)）。多带把 `U(1)` 换成 `U(k)`，`\operatorname{Tr}F` 的 Bianchi 恒等式给出同一结论（论文 (1.38)–(1.39)）。于是
`\sum_\alpha w_\alpha=0`（论文 (1.37)）。
多带时 `w_\alpha=\int_{S_\alpha}\operatorname{Tr}F/(2\pi)`；一般 `\pi_2(\mathrm{Gr}(k,N))\cong\mathbb Z`。

一维类比：周期 BZ 中 `\epsilon(p)` 向上穿过 Fermi 能级的次数等于向下穿过的次数，所以 `n_+=n_-`；等价于 1+1 无质量手征费米子的规范反常要求左右手征数相等。三维 NN 定理是同一拓扑事实的 3+1 版本：带交叉点的 `w_\alpha` 求和为零，所以正负手征 Weyl 点成对。

例子：
- `f(p_3)=p_3^2-a` 的 `H=\begin{pmatrix}f(p_3)&p_1-ip_2\\p_1+ip_2&-f(p_3)\end{pmatrix}`：`a>0` 时在 `p_3=\pm\sqrt a` 各有一个零，`df/dp_3=2p_3` 符号相反，因此两个 Weyl 点手征性相反；`a=0` 合并；`a<0` 消失。二维两带系统在无对称性时也能发生，因为该模型没有 Lorentz/旋转对称性。
- `g(x)=\prod_{i=1}^s(x-b_i)`，`x=p_1+ip_2`：`g` 的零给带交叉点；`b_i` 全等时单个多重交叉点，`b_i` 一般时分裂为 `s` 个简单点。绕数求和仍为零。
- 三维立方晶格 `H=\frac1a\sum_i\sigma_i\sin(p_i a)`（论文 (1.68)）：`p_i=0` 或 `\pi/a` 给出 8 个 Weyl 点，4 正 4 负；净手征性 0。`H=\frac1a\sum_i\gamma^0\gamma^i\sin(p_ia)-im\gamma^0`（论文 (1.69)）给出晶格 Dirac 模型；`m=0` 时 8 个无质量 Dirac 点。

#### 3.1.3 二维/三维、PT 与晶格（补充）

- 2+1 无质量 Dirac `H=\sigma_1p_1+\sigma_2p_2`（论文 (1.40)）；质量 `m\sigma_3`（1.41）打开能隙；质量项破坏 R/T（1.42–1.44）。三维拓扑绝缘体：4 分量 Dirac 有两个质量参数 `m,m'`；T 不变时只剩一个（1.54–1.56）；T 不变边界条件 `\gamma_1\psi=\pm\psi`（1.57）；边缘解 `\psi=e^{mx_1}\psi_\parallel`，`\gamma_1\psi_\parallel=\psi_\parallel`，`\gamma\cdot\partial_\parallel\psi_\parallel=0`（1.59–1.61）；`m<0` 可归一化，给出 2+1 无质量 Dirac 边缘模。T 不变下单个 2+1 Dirac 不能有质量，所以边缘模数稳定（0 或 1）；两个 Dirac 可配对加质量（1.62）。
- PT 对称 4 带：`H=\sum_{i=1}^5 A_i(\mathbf p)\hat\gamma_i`（1.64）；5 个函数一般不能同时为零；加 `Z_n`（n=4,6）旋转对称，`r=1` 时得到 4 带 Dirac 点（1.65–1.66）；gamma 字典（1.67）。这些不是本卷数值重点，但属于 M6/M1 的逻辑背景。

### 3.2 M2：Weyl 边界条件、Fermi 弧、辅助 QH

#### 3.2.1 Weyl 边界条件与边缘态

取正手征 Weyl `H=-i\boldsymbol\sigma\cdot\nabla`（论文 (1.45)）。边界 `x_1=0`，条件 `M\psi=\psi`，`M=\sigma_2\cos\alpha+\sigma_3\sin\alpha`（1.46–1.47）。厄米性要求边界项消失：`\{M,\sigma_1\}=0`，所以 `M` 不能是 `\sigma_1`；这正说明单个 Weyl 费米子不能有绕 `x_1` 轴的旋转不变边界条件（`\sigma_1` 是唯一旋转不变的矩阵）。`M=\sigma_2`（取 `\alpha=0`）时，`\sigma_2\psi=\psi` 且 `\partial_2\psi=0`，`H\psi=-i\sigma_1(\partial_1-i\partial_3)\psi`；取
`\psi=e^{ik_1x_3+k_1x_1}\psi_0`，`\sigma_2\psi_0=\psi_0`，`k_1<0` 可归一化（1.50–1.52）。对能量 `\epsilon`，`\psi=e^{i\epsilon x_2}e^{ik_1x_3+k_1x_1}\psi_0`（1.53），边缘态色散 `\epsilon=k_2`，局域在 `k_1<0` 的射线上，端点 `k_1=0` 处变成体平面波。这就是 Fermi 弧的局域模型。

#### 3.2.2 投影、连接与 Dirac 对比

边界法向 `x_1`，守恒动量 `k_\parallel=(k_2,k_3)`。把三维 BZ 中的 Weyl 点投影到 `(k_2,k_3)`。若投影互不相同，它们由 Fermi 弧两两连接（每个投影是弧的端点）；若两个相反手征 Weyl 点投影到同一 `k_\parallel`，边界低能理论是 2+1 Dirac 费米子，可有旋转不变边界条件并被 gapped，不必有弧。离散对称性（如绕 `x_1` 的 `Z_n` 旋转）若保持边界，会迫使投影重合/成组，因为单个 Weyl 费米子不能有保持 `J_1\bmod n` 的边界条件（footnote 6）。这正是论文 1.10 的论证。

Dirac 对比：4 分量 Dirac 有 `\gamma_1\psi=\pm\psi`（1.57），旋转不变；边缘解（1.59–1.61）给 2+1 无质量 Dirac；T 不变下单个 2+1 Dirac 无质量（1.62 的配对质量项给两个相反质量），所以边界 Dirac 模数稳定为 0 或 1。这是 3D 拓扑绝缘体的边界论证。

#### 3.2.3 辅助二维量子霍尔系统与 `k*`

对边界法向 `x_1`，取 `U` 为不守恒的 `k_1` 整圆（因晶格动量周期，`U\cong S^1`），`U'` 为 `(k_2,k_3)` 平面中绕过投影的小圆（避开 Weyl 点）。`U\times U'` 是二维环面；把三维带哈密顿量限制在上面，得到一个有能隙的二维带哈密顿量 `H^*`。定义
`k^*=\int_{U\times U'}\operatorname{Tr}\mathcal F/(2\pi)`（论文 §2.10）。
它等于环内 Weyl 点的手征性之和（正手征 +1，负手征 −1）；环内无 Weyl 点则 0。二维系统 `H^*` 有 Hall 电导 `k^*`，因而有 `k^*` 条边缘模连接填满带与空带；这些边缘模必须与 `U'` 相交。由于 `U` 是非守恒动量，边缘态在三维边界 BZ 中表现为连接投影点的 Fermi 弧。辅助二维系统只是拓扑论证，不是真实三维 WSM 的二维实现。

我们的 V3 模型把这一构造数值化。取向约定：`U×U'` 取包围环内区域的实心环面的边界取向（环境定向 `dk_x∧dk_y∧dk_z`），等价地正手征 Weyl 点贡献 +1。此时小环绕单个点给出 `k^*=\chi`。

### 3.3 M3：Chern–Simons、大规范变换、Hall 电导

#### 3.3.1 CS 作用量与规范变换

`\mathrm{CS}(A)=\frac{1}{4\pi}\int d^3x\,\epsilon^{ijk}A_i\partial_jA_k`（论文 (2.3)）；`\epsilon^{012}=+1`，`A` 使 `D_i=\partial_i-iA_i`、磁通量子 `2\pi`。小规范变换 `A_i\to A_i+\partial_i\lambda`：
`\epsilon^{ijk}A_i\partial_jA_k\to\epsilon^{ijk}A_i\partial_jA_k+\partial_i(\epsilon^{ijk}\lambda\partial_jA_k)`（论文 (2.4)），所以 `\mathrm{CS}` 在闭合流形上不变，在有边界时只差边界项。电荷量子化使 `e^{i\lambda}` 单值而 `\lambda` 可多值；大规范变换也允许。

`S^2\times S^1`：`S^2` 上放一单位磁通 `\int_{S^2}F/(2\pi)=1`，`A_0=\theta/\beta`（论文 (2.8) 用 `s`）。论文 (2.9) 得 `\mathrm{CS}=\theta`（用其归一化；注意这里有一个 Dirac string/双覆盖的微妙因子 2，直接忽略 Dirac string 的 naive 计算会差 1/2；安全做法是像 footnote 15 那样用变分 `\delta\mathrm{CS}=(1/4\pi)\int\epsilon^{ijk}\delta A_iF_{jk}`，保持空间规范场并只变分 `A_0`，或直接信任论文 (2.9)–(2.12) 的全局结果）。Holonomy `\exp(i\oint A_0dt)=\exp(i\theta)`（2.10）；大规范 `\lambda=2\pi t/\beta` 使 `\theta\to\theta+2\pi`，holonomy 不变（2.11–2.12）。路径积分因子 `e^{iI}` 只要求 `I` 模 `2\pi` 规范不变；因此 `I_{\rm eff}=k\mathrm{CS}+\dots` 中 `k` 必须为整数（level）。

#### 3.3.2 Hall 电流

`J_i=-\delta I/\delta A_i`（2.13）。对 `I=k\mathrm{CS}`，
`J_2=-\delta I/\delta A_1=\frac{k}{2\pi}F_{01}=\frac{k}{2\pi}E_1`（论文 (2.15)；指数/符号按论文约定）。Hall 系数 `k/(2\pi)`（即 `k e^2/h`，`A` 已吸收 `e`，`\hbar=1`）。level 的整数性给出 Hall 电导量子化。

#### 3.3.3 FQH 模型与「积分掉 `a`」的漏洞

模型（论文 (2.16)）：
`I_{\rm eff}=\frac{1}{2\pi}\int\epsilon^{ijk}A_i\partial_ja_k-\frac{r}{4\pi}\int\epsilon^{ijk}a_i\partial_ja_k`，
`a` 紧致 U(1)，通量量子 `2\pi`，`r` 正整数。`a` 的经典方程 `f=F/r`（2.17），局部解 `a=A/r`；代入得
`I'_{\rm eff}=\frac1r\mathrm{CS}(A)`（2.18），Hall 电导 `1/r`。但 `F` 可以有 `2\pi` 的整数磁通，`f` 也有同量子；对给定 `A`，`a=A/r` 不能全局拼接。因此不能全局积分掉 `a`；但局部上可用于确定 Hall 电流。准粒子分数电荷、拓扑简并等必须保留 `a` 才能理解。这个漏洞正是 M5 的入口。

#### 3.3.4 反常流入

`k\mathrm{CS}(A)` 在 `M_2` 有边界时，规范变换的边界项不能靠局部边界项抵消（2.27–2.28）。要恢复规范不变性，边界上必须有无能隙、手征的边缘模；`k` 条（净）手征模。`n_+-n_-=k`（2.30）。这就是 anomaly inflow。charge pump 也给出同一关系（M4）。

### 3.4 M4：有限环面 twist、TKNN、边缘态/charge pump

#### 3.4.1 Twist 参数与 `\hat k'`

取 `n_1\times n_2` 有限环面，周期边界；物理长度 `L_i`。允许动量 `p_1=2\pi s_1/L_1`、`p_2=2\pi s_2/L_2`，`0\le s_i\le n_i-1`。引入 `A_1=\alpha_1/L_1`、`A_2=\alpha_2/L_2`，`A` 无磁场但绕环面有相位 `e^{i\alpha_i}`；`\alpha_i` 模 `2\pi`。这相当于把动量平移为 `(2\pi s_i+\alpha_i)/L_i`；谱在 `\alpha_i\to\alpha_i+2\pi` 下回到自身（差整数移位）。`(\alpha_1,\alpha_2)` 参数化 twist 环面 `\widehat B`。

基态在 `\alpha` 变化下非简并（假定能隙不随 `L` 闭合），可定义 Berry 联络 `\widehat{\mathcal A}`、曲率 `\widehat{\mathcal F}`，
`\hat k'=\int_{\widehat B}d\alpha_1d\alpha_2\,\widehat{\mathcal F}/(2\pi)`。其整数性来自与能带情形相同的 Bianchi/Stokes。容量 `n_1n_2` 个动量点；原始 BZ 的每个点恰好落入一个小矩形/平移一次；因此
`\hat k'=k'`（论文 (2.26) 的重新组织）。这是 `k'` 的“多体”版本。

#### 3.4.2 与 CS 有效作用量的联系

在长圆柱上，`\alpha` 是穿过孔的磁通，`A_i` 使 `\oint A=\alpha`。对 `\alpha` 的 Berry 相位来自经典电磁作用（论文 (2.22)）；在静态/绝热极限，只有 CS 项的单一时间导数项贡献：
`I'=-\frac{k}{2\pi}\int dt\,\alpha_1\dot\alpha_2`（2.23；对两个 twist）。读出 Berry 联络 `\nabla=(\partial_{\alpha_1},\partial_{\alpha_2}+ik\alpha_1/(2\pi))`（2.24），曲率 `\widehat F_{\alpha_1\alpha_2}=k/(2\pi)`（2.25；符号按论文约定）。积分 `\hat k'=k`（2.26）。与 `\hat k'=k'` 合起来得到 TKNN 关系 `k=k'`。

（这里与 Berry 联络定义相关的符号因子需要注意；我们的数值约定 `C` 与单味 Dirac 的 `\operatorname{sign}(m)/2` 一致，本文的读数以论文 (2.15)/(2.26) 为准。）

#### 3.4.3 边缘态与 charge pump

半无限圆柱：`\alpha` 绝热增加 `2\pi`，边缘态从价带流到导带；每个右行模贡献一个电荷，左行贡献 −1，因此 `k=n_+-n_-`（2.30）。边缘模只能存在于有限动量区间，端点与体态连续（与 Fermi 弧同理）。在有限圆周上，边缘能谱离散；`\alpha\to\alpha+2\pi` 时每个允许点移到下一个（fig. 28 的 beads）。整数 QH 在 `\alpha\to\alpha+2\pi` 后回到原态；FQH 不回到原态（M5）。

占据带与空带曲率求和：
`\operatorname{Tr}\mathcal F+\operatorname{Tr}\mathcal F'=0`（2.31 附近），因为所有带一起构成平凡丛。因此价带与导带的 Hall 电导相反；charge pump 中“填满态”向左流与“空态”向右流相等，边缘态必须连接价带与导带。这就是 `k=n_+-n_-` 与 `\sum C=0` 的自洽。

### 3.5 M5：分数量子霍尔

#### 3.5.1 准粒子与分数电荷

在 `x_0` 放 `a`-荷 `q` 的准粒子：作用量加 `q\int dt\,a_0(x_0,t)`（3.3）；`a_0` 方程
`F_{12}/(2\pi)-rf_{12}/(2\pi)+q\delta(x-x_0)=0`（3.4）。`F` 不能有二维 δ（A 活在 3+1 中；小电流环的磁场在 M2 上净通量为 0）；源只能是 `f` 的磁通管：
`f_{12}/(2\pi)=\frac{q}{r}\delta(x-x_0)`（3.6）。由 `J_0=\delta I/\delta A_0=f_{12}/(2\pi)`（3.8）得普通电荷
`Q_{\rm qp}=q/r`（以电子电荷为单位）。分数电荷。

#### 3.5.2 单极子论证

整数 QH：`I=k\mathrm{CS}(A)`，`J_0=kF_{12}/(2\pi)`（3.10）；放一个单位 Dirac 磁单极 `\int F/(2\pi)=1`（3.11），球面样品诱导电荷 `Q=k`（3.12），整数，自洽。FQH：局部有效系数 `1/r`，同样磁单极给出体态电荷 `1/r`，不是整数；但球形样品由有限个整数电荷粒子构成，总电荷必须整数，因此必须存在分数电荷准粒子（其电荷由 §3.5.1 给 `q/r`）。对 `r=8`，体态 `Q_{\rm mono}=1/8`。

#### 3.5.3 圆柱上的 α 与 `\hat\alpha`

`\alpha=\oint A`，`\hat\alpha=\oint a`，两者都模 `2\pi`。经典方程 `rf=F`（2.32）；在 `A_0=a_0=0` 规范，静态/绝热下 `r\dot{\hat\alpha}=\dot\alpha`（论文 2.9 节的推导）。因此 `\alpha\to\alpha+2\pi` 时 `\hat\alpha\to\hat\alpha+2\pi/r`；`\hat\alpha` 模 `2\pi`，所以系统不回到原态，需要 `\alpha\to\alpha+2\pi r` 才回到原态；边缘态携带分数电荷。对 `r=8`，`\Delta\hat\alpha=2\pi/8=\pi/4`，最小 α 周期 `16\pi`。

#### 3.5.4 环面 Wilson 代数与简并度

环面上纯 `a` 的拓扑作用量 `-\frac{r}{4\pi}\int\epsilon a\partial a`（3.13），无度规；经典方程 `f=0`（3.14），没有局域规范不变观测量。Wilson 环
`W_s(\ell)=\exp(is\oint_\ell a)`，`s\in\mathbb Z`（3.15）。环面上两个非收缩闭环 `\ell,\ell'` 的交数 `\ell\cap\ell'=1`；由正则量子化（标准结果；从作用量可核对）得
`W_s(\ell)W_{s'}(\ell')=\exp(2\pi i ss'\ell\cap\ell'/r)W_{s'}(\ell')W_s(\ell)`（3.16）；对所有 `s,s'`，基本情形 `s=s'=1`：
`AB=\exp(2\pi i/r)BA`（3.17）。`B\to ABA^{-1}` 把 `B` 的本征值乘 `e^{2\pi i/r}`（3.18），所以不可约表示维数为 `r`；环面基态简并度 `r`。有限尺寸下准粒子绕非收缩环隧穿给出指数小分裂（3.18 之后）。一般 `(s,s')` 的不可约表示维数为
`d(s,s')=\frac{r}{\gcd(r,ss')}`（由该代数；`s=s'=1` 回到 `r`）。对 `r=8`：`d(2,1)=8/\gcd(8,2)=4`，`d(2,2)=8/\gcd(8,4)=2`。

### 3.6 M6：视差反常、畴壁、Haldane

#### 3.6.1 视差反常

2+1 有质量 Dirac `H=\sigma_xp_x+\sigma_yp_y+m\sigma_z`（3.22）。积分掉它，低能有效作用量主导项
`\frac{\operatorname{sign}m}{2}\mathrm{CS}(A)`（3.21）。`1/2` 与规范不变性冲突；但两个质量相反的费米子给出 `\frac12(\operatorname{sign}m+\operatorname{sign}(-m))=0`（3.25），可规范不变。`\operatorname{sign}m` 来自反射（`m` 与 CS 均奇）与量纲；也可从动量空间绕数得到：大 `|p|` 时 map 到赤道（3.23），完整 map 覆盖上半球或下半球（3.24），绕数为 `\frac12\operatorname{sign}m`。等价的一圈图（fig. 37）给同一结果；这是标准反常结果，引用时标 (R) 并用绕数核对。注意单味时 `1/2` 只在有边界的样本上由手征边缘模补偿；闭流形上要配对。

#### 3.6.2 畴壁与边缘模

区域 I：`\psi` 质量 `m>0`，`\psi'` 质量 `-m`，总 CS 系数 0；取边界条件 `\psi'|_{x_1=0}=\gamma_1\psi|_{x_1=0}`（3.26），合并成定义在全空间的 `\hat\psi`（3.28）满足 `(\partial\!\!\!/-m)\hat\psi=0`（3.29），无边缘模（3.27 是两区域的 Dirac 方程）。改变 `\psi'` 质量符号，让两个质量都为正：总 CS 系数 `\frac12(1+1)=1`；此时 `\hat\psi` 满足
`(\partial\!\!\!/-m\operatorname{sign}(x_1))\hat\psi=0`（3.30）。质量在 `x_1=0` 变号，Jackiw–Rebbi 型零模
`\psi=\exp(-m|x_1|)\psi_\parallel`（3.31），`\gamma_1\psi_\parallel=-\psi_\parallel`（3.32），`\partial\!\!\!/_\parallel\psi_\parallel=0`；这是手征边缘模。若初始有 `k` 对 `\psi,\psi'`，得到 `k\mathrm{CS}(A)` 和 `k` 个手征边缘模。因此
`N_{\rm edge}=|\nu_R-\nu_L|`（净数；单个质量为 `m_i` 的费米子贡献 `\frac12\operatorname{sign}m_i`）。质量大小不影响 CS 系数，只符号影响。

#### 3.6.3 石墨烯与 Haldane 模型

蜂窝晶格：A、B 子晶格，最近邻
`H_{\rm NN}=t\sum_{\langle i\in A,j\in B\rangle}(c_i^\dagger c_j+c_j^\dagger c_i)`；
用第 1.4 节（题面）的 `\boldsymbol\delta_i`，Bloch 哈密顿量
`H_0=t\sum_i\left[\cos(k\cdot\delta_i)\sigma_x-\sin(k\cdot\delta_i)\sigma_y\right]`（等价于非对角 `t\sum_i e^{i k\cdot\delta_i}`；具体符号由基选择）。
零能条件 `1+e^{i\alpha}+e^{i\beta}=0`（3.34）给出两个 Dirac 点 `K,K'`；`e^{i\alpha}=\frac12(-1\pm\sqrt{-3})`（3.35），即 `K=(2\pi/(3\sqrt3),2\pi/3)`、`K'=-K`（在本卷倒格子取法下）。反射/6 重旋转保护 Dirac 点；`2\pi/6` 旋转交换 `K,K'`，使它们同能；半满时 Fermi 能级在 Dirac 点（能带无迹、对称性）。

Haldane 项（题面第 1.4 节的实空间约定）：A 沿 `+b_i` 相位 `e^{+i\varphi}`，B 沿 `+b_i` 相位 `e^{-i\varphi}`，交错势 `±M`。Bloch 分量：
`h_0=2t_2\cos\varphi\sum_i\cos(k\cdot b_i)`；
`h_x=t\sum_i\cos(k\cdot\delta_i)`，`h_y=-t\sum_i\sin(k\cdot\delta_i)`；
`h_z=M+2t_2\sin\varphi\sum_i\sin(k\cdot b_i)`。
在 `K`：`\sum_i\sin(K\cdot b_i)=3\sqrt3/2`，`\sum_i\sin(K'\cdot b_i)=-3\sqrt3/2`；因此
`h_z(K)=M+3\sqrt3 t_2\sin\varphi`，`h_z(K')=M-3\sqrt3 t_2\sin\varphi`。
带隙闭合条件 `|M|=3\sqrt3|t_2\sin\varphi|`；正临界值 `M_c=3\sqrt3|t_2\sin\varphi|`。相边界两侧 Chern 数跃变 ±1。由 Dirac 点手征性（`\chi_K=-1,\chi_{K'}=+1`，本卷约定）：
`C=\frac12[\chi_K\operatorname{sign}h_z(K)+\chi_{K'}\operatorname{sign}h_z(K')]`。
自旋：两个相同自旋副本（无自旋轨道耦合）使 Hall 系数加倍。Haldane 原始论证：所有 Dirac 模给相同符号质量，两个模各贡献 `1/2`，共 1；自旋加倍给 `2\times(1/2+1/2)=2`（论文末段）。若 `\varphi`/`t_2` 或质量符号不同，符号会相应改变；本卷 V2 取 `\varphi=-\pi/2`，得 `C=+1`，自旋加倍 Hall 系数为 `+2`（与论文的 +2 一致）。

---

## 4. 数值检查点答案（V1–V5）

> 本节是题面 §6 的答案；全部由 `grading/_ref/witten1510_topo_author_verify.py` 独立重算，并与题面输入一致。

### 4.1 V1：QWZ 模型

`H=\sin k_x\sigma_1+\sin k_y\sigma_2+(u+\cos k_x+\cos k_y)\sigma_3`，`k_{x,y}\in[-\pi,\pi)`。

- 带隙闭合：`\sin k_x=\sin k_y=0`，即 `k_x,k_y\in\{0,\pi\}`；`u+\cos k_x+\cos k_y=0`。四个 TRIM：
  - `(0,0)`：`u=-2`；
  - `(\pi,0)`、`(0,\pi)`：`u=0`（两个点同时闭合）；
  - `(\pi,\pi)`：`u=+2`。
  所以临界 `u`：`-2,0,+2`；闭合动量如上。
- Chern 数解析：每个 TRIM 的线性化手征性 `\chi=(\cos k_x\cos k_y)`（因为 `h_x\simeq \cos k_x\,q_x`、`h_y\simeq \cos k_y\,q_y`）在 `(0,0),(\pi,0),(0,\pi),(\pi,\pi)` 分别为 `+1,-1,-1,+1`；质量 `m_i=u+\cos k_x+\cos k_y` 分别为 `u+2,u,u,u-2`。对占据（下）带，
  `C(u)=\frac12\sum_i\chi_i\operatorname{sign}m_i`（在 `u` 不等于临界值）。检验：
  - `u=-1`：`m=(1,-1,-1,-3)`，`C=\frac12(1+1+1-1)=+1`。
  - `u=+1`：`m=(3,1,1,-1)`，`C=\frac12(1-1-1-1)=-1`。
  - `u<-2`：全负，`C=0`；`-2<u<0`：`+1`；`0<u<2`：`-1`；`u>2`：`0`。
  与 Berry 曲率/FHS 数值积分一致（脚本 N=240）。
- 预期：critical 如上；`C(-1)=+1`；`C(+1)=-1`。

### 4.2 V2：Haldane 模型

题面参数 `t=1,t_2=1/\sqrt3,\varphi=-\pi/2`。实空间模型给
`h_z(K)=M+3\sqrt3 t_2\sin\varphi=M-3`，`h_z(K')=M-3\sqrt3 t_2\sin\varphi=M+3`。
带隙 `\Delta_K=2|h_z(K)|`，`\Delta_{K'}=2|h_z(K')|`。

- 相边界 `M_c=3\sqrt3|t_2\sin\varphi|=3`。
- `M=1`：`h_z(K)=-2`，`h_z(K')=+4`；`\Delta_K=4`，`\Delta_{K'}=8`（`K/K'` 标签互换时两带隙互换）。
  Dirac 手征性 `\chi_K=-1`，`\chi_{K'}=+1`；`C=\frac12[(-1)(-1)+(+1)(+1)]=+1`。
  自旋加倍 Hall 系数 `2C=+2`。
- `M=4`：`h_z(K)=1`，`h_z(K')=7`；`C=\frac12[(-1)(+1)+(+1)(+1)]=0`。平凡相。
- 数值 FHS（正确倒格子基本域，非原胞正方形）与解析一致。
- 预期：`M_c=3`；两处带隙 `{4,8}`（K/K' 标签可互换）；`C(M=1)=+1`；`C(M=4)=0`；`Hall_spin(M=1)=+2`。

### 4.3 V3：Weyl 模型

`H_W=\sin k_x\sigma_1+\sin k_y\sigma_2+(\cos k_x+\cos k_y+\cos k_z-\frac12)\sigma_3`。

- Weyl 点：`\sin k_x=\sin k_y=0`，`\cos k_z=\frac12-\cos k_x-\cos k_y`。四组：
  `k_x,k_y=(0,\pi)` 或 `(\pi,0)`，`\cos k_z=1/2`，`k_z=\pm\pi/3`。
  即 `(0,\pi,\pi/3),(0,\pi,-\pi/3),(\pi,0,\pi/3),(\pi,0,-\pi/3)`。
- 手征性：`\det\partial(h_x,h_y,h_z)/\partial(k_x,k_y,k_z)=\cos k_x\cos k_y(-\sin k_z)`。在 `(0,\pi)` 或 `(\pi,0)`，`\cos k_x\cos k_y=-1`；`k_z=+\pi/3` 时 `-\sin k_z=-\sqrt3/2`，乘积正；`k_z=-\pi/3` 时乘积负。所以 `(0,\pi,+\pi/3):+1`，`(0,\pi,-\pi/3):-1`，`(\pi,0,+\pi/3):+1`，`(\pi,0,-\pi/3):-1`。求和 0。
- 边界法向 `x`，投影 `(k_y,k_z)`：
  - `L_1` 绕过 `(k_y,k_z)=(\pi,\pi/3)`：环内只有 `(0,\pi,\pi/3)`，`k^*=+1`；
  - `L_2` 绕过 `(\pi,-\pi/3)`：`k^*=-1`；
  - `L_3` 绕过 `(0,\pi/3)`：`k^*=+1`；
  - `L_4` 绕过 `(0,-\pi/3)`：`k^*=-1`；
  - `L_5` 以 `(0,0)` 为圆心、半径 1.4，包围 `(0,\pm\pi/3)` 两个投影，`k^*=+1-1=0`。
- 两路核对：手征性求和；直接在 `U\times U'` 上做 Berry 通量数值积分（脚本给出 ±0.997 与 0，取整一致）。取向约定使正手征贡献 +1。
- Fermi 弧：四个投影 `k^*=\pm1`，都必须是端点；正负手征配对。`L_5` 的 `k^*=0` 不强制有弧穿过该圆。拓扑只固定“正—负”配对，不固定具体哪一对；具体配对需要边界哈密顿量/能量信息。
- 预期：Weyl 点/手征性如上；`k^*(L_1..L_5)=+1,-1,+1,-1,0`。

### 4.4 V4：六个有质量 Dirac 费米子与畴壁

每个味对 CS 系数贡献 `\frac12\operatorname{sign}m_i`。
- 区域 L：质量符号 `+,+,-,+,-,+`，和 `+2`，`\nu_L=+1`。
- 区域 R：`+,+,-,-,-,-`，和 `-2`，`\nu_R=-1`。
- 边缘净模数 `N_{\rm edge}=|\nu_R-\nu_L|=2`（两个质量由正变负的味：4、6）。
- 区域 R 所有质量反号：R 符号 `-,-,+,+,+,+`，和 `+2`，`\nu_R^{\rm flip}=+1`；`N_{\rm edge}^{\rm flip}=|+1-+1|=0`。
- 质量大小（2,1/2,3,4,1,1）只影响能隙，不影响 CS 系数；把大小整体乘 3 结果不变。
- 预期：`\nu_L=+1`，`\nu_R=-1`，`N_{\rm edge}=2`，`\nu_R^{\rm flip}=+1`，`N_{\rm edge}^{\rm flip}=0`。

### 4.5 V5：分数量子霍尔（`r=8,q=3`）

- 准粒子电荷 `q/r=3/8`。
- 环面简并度（level `r` 的 U(1) CS）= `r=8`。
- 局部积分掉 `a`：`\nu_{\rm eff}=1/r=1/8`（Hall 系数以 `e^2/h` 为单位）。
- 单极子体态电荷 `Q_{\rm mono}=1/r=1/8`。
- 最小准粒子数：`1/8+3n/8\in\mathbb Z`，即 `1+3n\equiv0\pmod8`。`3^{-1}\equiv3\pmod8`，`n\equiv -1\cdot3\equiv -3\equiv5\pmod8`；最小非负 `n=5`。检验 `1/8+5\cdot3/8=16/8=2`。
- Wilson 代数：`AB=e^{2\pi i ss'/r}BA`；不可约表示维数 `d(s,s')=r/\gcd(r,ss')`。`d(2,1)=8/\gcd(8,2)=4`；`d(2,2)=8/\gcd(8,4)=2`。`d(1,1)=8` 回到环面简并度。
- α 周期：`\alpha\to\alpha+2\pi` 时 `\hat\alpha` 变 `2\pi/r=\pi/4`；故系统在 `\alpha\to\alpha+2\pi r=16\pi` 后回到原态（以 `2\pi` 为单位是 8）。
- 预期：`q/r=3/8`；简并度 8；`\nu_{\rm eff}=1/8`；`Q_{\rm mono}=1/8`；`n_{\rm min}=5`；`d(2,1)=4`；`d(2,2)=2`。

---

## 5. 测谎仪与自洽关系（作者侧核对）

1. **QWZ 两路 Chern**：解析 Dirac 锥 `C=\frac12\sum\chi_i\operatorname{sign}m_i` 与 Berry 曲率/FHS 数值积分；`u=-1,+1` 分别 +1、−1。临界点处 `\mathbf h=0`；跨临界点 C 的跃变等于该点手征性（`u=0` 有两个点，总跃变 −2）。
2. **Haldane 两路 Chern**：Dirac 点贡献求和与正确倒格子基本域上的 FHS；`M=1` 得 +1，`M=4` 得 0。相边界由 `h_z(K)=0` 或 `h_z(K')=0` 给出 `M_c=3`；跨边界 C 跃变 ±1。若在 `[-\pi,\pi)^2` 正方形上积分会得到非整数（约 3），因为那不是蜂窝晶格的倒格子基本域。
3. **Weyl 两路 `k*`**：手征性求和与 `U\times U'` 上直接 Berry 通量；`L_1..L_5` 为 `+1,-1,+1,-1,0`。所有 Weyl 点手征性和为 0。`L_5` 包围相反手征对，和为 0。
4. **视差反常/畴壁**：`\nu_L,\nu_R` 由单味 `\operatorname{sign}(m_i)/2` 求和；`N_{\rm edge}=|\nu_R-\nu_L|`；质量大小不变；区域 R 反号后 `\nu_R^{\rm flip}=+1`、`N_{\rm edge}^{\rm flip}=0`。与 M4 的 anomaly inflow 一致。
5. **FQH 同一组 `r,q`**：电荷 `q/r`、简并度 `r`、有效系数 `1/r`、单极子电荷 `1/r`、最小准粒子数 `n` 满足 `1/r+n q/r\in\mathbb Z`；Wilson 维数 `d(s,s')` 由同一代数；`s=s'=1` 回到 `r`。
6. **总曲率求和**：占据带与空带 `\operatorname{Tr}\mathcal F+\operatorname{Tr}\mathcal F'=0`（平凡丛）；QWZ 的 `C` 与上带 Chern 相反；Haldane 平凡相 `C=0`。
7. **Berry 符号锚点**：单味 2+1 Dirac `H=\sigma_1k_1+\sigma_2k_2+m\sigma_3` 的下带在紧致化动量平面上给 `+\frac12\operatorname{sign}m`，与视差反常 `\frac{\operatorname{sign}m}{2}` 一致。这个锚点可检验 `\mathcal A=i\langle u|\partial u\rangle`、`\mathcal F=\partial_x\mathcal A_y-\partial_y\mathcal A_x` 的符号约定。

---

## 6. 易错点与风险（作者备注）

1. **CS 在 `S^2\times S^1` 的归一化因子**：`S^2` 上单通量时 `A` 没有全局光滑势；naive 的 `A_0F_{12}` 直接积分会差 1/2（或符号），论文用变分公式/Dirac string 处理，结果 `\mathrm{CS}=\theta`。这是本题最容易被“背结论”掩盖的技术点；阅卷时看考生是否写出变分或明确引用 (2.9)–(2.12) 并核对。
2. **Berry 联络/曲率符号**：`\mathcal A=i\langle u|\partial u\rangle` 与 `-i` 两种约定会整体翻转 `C` 与 Hall 系数。题面 §0.5 已钉死；若考生用另一种且数值全反，按约定宽容条款处理（但 QWZ/Haldane/Weyl 之间的相对符号必须自洽）。
3. **Haldane 晶格几何**：`\boldsymbol\delta_i`、`\mathbf b_i`、A/B 次近邻相位是最大的歧义源。若考生用常见的另一组 `b_i`（如 `a_1,a_2,a_1-a_2`）或把 A/B 相位写成同号，`h_z` 的符号/形式会变，`K,K'` 质量与 C 符号会变。题面 §1.4 已逐条给定；阅卷先对照模型输入，不能把“与记忆中的 Haldane 公式不同”当成错。
4. **倒格子基本域**：蜂窝晶格 BZ 是六边形；用 `[-\pi,\pi)^2` 积分会得到非整数。题面 §1.4 给的是实空间基矢，没有直接给倒格子；考生必须自己求。若数值不是整数，先查这一点。
5. **Weyl `k*` 取向**：`U\times U'` 的取向差一个符号会使 `k*` 全体反号。题面约定用“正手征贡献 +1”钉死；阅卷看相对值与约定是否一致。
6. **视差反常的单味 `1/2` 与配对**：单味不是规范不变的理论；题面 V4 的区域都是整数 CS 系数，但考生可能在推导中间出现半整数。只要最终按单味 `\operatorname{sign}(m_i)/2` 求和正确、配对/边缘模一致即可。质量大小不影响结果，若考生把大小带进 CS 系数，是推导错误。
7. **FQH 的 `n_{\rm min}`**：不是 `r` 也不是 `r-1` 的盲背；题面取 `q=3`，需要解同余。`n=5` 是最小非负解；`n=5+8k` 都对但只给最小值才得分。
8. **“背答案”风险**：M1/M3/M4/M5/M6 的许多结论是经典/论文结论，模型可能记得 `\operatorname{sign}(m)/2`、`k=k'`、`k=n_+-n_-`、`r` 个基态等。数值检查用题面新增的 QWZ、Haldane 参数、Weyl 模型和 `r=8,q=3` 来测是否真会用；但 QWZ/Haldane 的 Chern 公式仍是标准，强模型可能凭记忆猜对符号。Weyl 的 4 点模型、`L_5` 和 `d(s,s')` 一般公式是最难背的部分。
9. **标准结果 vs 推导**：视差反常、Haldane 背景、CS 正则量子化是标准结果；考生标 (R) 并核对是允许的。阅卷不要把“标 (R)”本身当扣分理由；只有“只写名字、没有方程/核对”才按 (R) 不给推导分。
10. **题面没有给原文**：考生可能不知道论文的具体公式编号；量规锚点只用于阅卷，考生答卷不需要写论文编号。

---

## 7. 收尾自检清单

- [x] 题面每个符号在 §0.5 有定义，§0.5 无未使用符号，且 §0.5 不含闭式/数值答案（除输入参数 `\mu=1/2`, `r=8`, `q=3` 与模型几何数据，这些是输入；检查见下）。
- [x] §0.5 记号与 RUBRIC 逐字一致（`\mathcal A,\mathcal F,C,\chi_\alpha,w_\alpha,\nu,\nu_{\rm eff},\nu_L,\nu_R,\nu_R^{\rm flip},N_{\rm edge},N_{\rm edge}^{\rm flip},k,k',\hat k',k^*,r,q,s,s',\alpha_1,\alpha_2,\theta,\beta,\lambda,\mathbf a_1,\mathbf a_2,\boldsymbol\delta_\iota,\mathbf b_\iota,t,t_2,\varphi,M,M_c,\mathbf K,\mathbf K',h_0,h_x,h_y,h_z,u,\mu,x^1,L,R,d(s,s'),n_{\rm min},Q_{\rm mono},H_{\rm D},H_{\rm QWZ},H_{\rm W}`）。
- [x] PROMPT 无泄漏（检查所有期望值/闭式是否出现在题面）、无“原文 §N”、无本机绝对路径。期望数值（3, 8, 4, −1, −2, π/3, 3/8, 1/8, 5, 4, 2 等）均未作为答案出现；`\mu=1/2`、`r=8`、`q=3` 是题面输入参数；`1/2` 只作为模型几何（`\delta_2` 的 `-1/2`）或输入参数 `\mu=1/2` 出现；视差反常的 `1/2` 未出现在题面（只在 RUBRIC/READING 中）。
- [x] 每评分点有锚点；`check_anchors('witten1510_topo')` 输出 RUBRIC 引用公式 56 个、文本层缺失 0。
- [x] verify 脚本 exit 0 且打印 §0 每个数（32 行；脚本同时打印标定与自洽检查，全部通过）。
- [x] `prompts/witten1510_topo/` 只剩 `PROMPT.md`。
- [x] 四文件齐全：`notes/witten1510_topo_READING.md`、`prompts/witten1510_topo/PROMPT.md`、`grading/witten1510_topo_RUBRIC.md`、`grading/_ref/witten1510_topo_author_verify.py`。

---

## 8. 交付与复核命令（作者侧）

```
python grading/_ref/witten1510_topo_author_verify.py
python -c "import sys;sys.path.insert(0,'_verify');from check_isolation import check_anchors;check_anchors('witten1510_topo')"
ls prompts/witten1510_topo/
```

**备注**：本文件含答案，绝不可复制到 `prompts/` 或 `runs/`。
