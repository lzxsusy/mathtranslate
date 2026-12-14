# 阅读报告：Giacchetto–Lewański，*Les Houches lecture notes on moduli spaces of Riemann surfaces*

> **作者 / 阅卷专用。考生不得读取本文件。**
> 本文件**只放 `notes/`**。盲考时考生目录里**只应有 `PROMPT.md`**；本文件含全部答案与数值，读了实验即作废。
> 若考生 `tool_log.md` 里出现读取本文件或 `grading/` 下任何文件的记录 → 全卷 0 分。

- 论文：Alessandro Giacchetto, Danilo Lewański, arXiv:**2410.13273v2** [math.AG]（2026-02-27，46 页；Les Houches 讲义）。
- 文本路径：`papers_txt/2410.13273.txt`（3099 行，PDF 抽取，行间公式与上下标被严重打散）。
- 沙盒 id：`sy0516_moduli_rs`。
- 公式已回 PDF 页图核对（`fitz` 150–160 dpi；见 §3）。**关键公式核对记录**：
  printed pp. 20–22（`d[19]`–`d[21]`）、pp. 32–35（`d[31]`–`d[34]`）、pp. 38–41（`d[37]`–`d[40]`）。

---

## 1. 论文解决的问题与核心结论

**定位**：这是一份讲义式的综述，主线是「**模空间的递归边界结构**如何同时产生 ψ 类相交数的 Virasoro 约束、CohFT 的 Givental 作用、拓扑递归、Weil–Petersson 体积的 Mirzakhani 递归」。

**核心链（一句话）**：`M_{g,n}` 的边界按稳定图分层 → 粘合/遗忘映射给出递归 → 余切线丛的 ψ 类相交数满足弦/膨胀子方程与 Virasoro 约束（Witten–Kontsevich）→ 同一递归在 CohFT 语言里是 Givental 的旋转/平移与 Mumford 公式 → 在谱曲线语言里是 Eynard–Orantin 拓扑递归 → 在双曲几何里是 Mirzakhani 的 Weil–Petersson 体积递归。

**核心结论（展开成八条，对应 O1–O8）**：

1. **模空间与边界**：`M_{g,n}`（`2g-2+n>0`）是连通光滑复 orbifold，维数 `3g-3+n`（(2.11)）；Deligne–Mumford 紧化 (2.16) 包含光滑部分为开稠密；边界按稳定图分层 (2.24)，`\dim M_\Gamma=\dim M_{g,n}-|E(\Gamma)|`，`[\Gamma]=|\operatorname{Aut}(\Gamma)|^{-1}\xi_{\Gamma,*}(1)` (2.40)。
2. **tautological 类与低亏格**：`\psi_i=c_1(\mathcal L_i)` (2.45)，`\kappa_m=\pi_*(\psi_{n+1}^{m+1})` (2.46)，`\lambda_k=c_k(H)` (2.52)。几何弦/膨胀子方程 (2.54)(2.55) 推出相关函数的弦/膨胀子方程 (2.57)(2.59)；亏格 0 闭式 (2.60)，亏格 1 闭式 (2.61)，基值 `\langle\tau_1\rangle_1=1/24`（Exercise 2.8：`M_{1,1}` 的模形式/Eisenstein 系列）。
3. **Witten–Kontsevich 与拓扑递归**：生成级数 `Z` (2.63)；Virasoro 算子 `L_{-1},L_0,L_n` (2.64)(2.65)(2.67)，括号 (2.68)；`L_nZ=0` (2.69) 唯一决定所有相关函数，并等价于递推 (2.70)。Kontsevich 用度量 ribbon 图 (2.72)(2.74)、Airy 矩阵模型 (2.76)、Airy 谱曲线 (2.71) 证明；Table 1 列出低亏格数值。
4. **CohFT**：公理 (3.4)–(3.8)（对称、粘合、单位）；量子乘积 (3.13) 与 Frobenius 关系 (3.14)；相关函数 (3.16)；例子：平凡类、WP 类 `e^{2\pi^2\kappa_1}`、Hodge 类 `\Lambda(t)`、Norbury 的 Θ 类、Witten 的 r-spin 类、Chiodo 的 Ω 类、Verlinde 丛、拓扑弦 GW 理论 (Example 3.2, (3.17)–(3.25))。
5. **Givental 作用**：旋转矩阵 (3.29)、边级数 (3.30)、`R\Omega` (3.31)–(3.33)；低亏格 `R\Omega_{0,3}`, `R\Omega_{0,4}`, `R\Omega_{1,1}` (3.34)–(3.42)；平移 (3.43)–(3.45)；WP 平移 (3.46)；Mumford 公式 (3.47)(3.48)、`\Lambda(t)\Lambda(-t)=1`、`H^1_{0,n}=0` (3.49)；Teleman 分类 (3.50)。
6. **CohFT/TR 对应**：谱曲线 `(\Sigma,x,y,B)`；`\xi_p,d\xi_{p,k},t_p` (3.51)；`w_{g;\mu_1\cdots\mu_n},R,T` (3.52)–(3.54)；`\Omega=RTw` (3.55)；对应定理 (3.56)；对应表 Table 2；正弦曲线 ↔ WP (3.57)、三重 Hodge (3.58)、r-Airy/r-Bessel 等。
7. **双曲模空间与 Mirzakhani**：`M^{hyp}_{g,n}(L)\cong M_{g,n}` (4.2)；WP 形式类 (4.5) `2\pi^2\kappa_1+\frac12\sum L_i^2\psi_i`；体积展开 (4.6)；正弦谱曲线与 Laplace 变换 (4.7)(4.8)；Mirzakhani 恒等式 (4.10)、`B,C` (4.11)、递归 (4.12)、base cases；Table 3 的 WP 多项式；JT 引力。
8. **拓扑弦**：稳定映射模空间 `M_{g,n}(X,\beta)` (4.14)；GW 相关函数；Witten 是 `X=\{*\}`；复靶空间 Okounkov–Pandharipande；半单靶 Givental–Teleman；环面 CY3 的 BKMP（已证明）；一般靶空间 Virasoro 不是已证定理（行 2849–2861）。

---

## 2. 输入 → 中间检查点 → 输出

### 2.1 输入（题面可以给的；都不含结果）

- 稳定曲线的定义（允许节点、标记点不碰节点、自同构有限）；`M_{g,n}` 的模问题；`M^{sm}_{g,n}`。
- 标准事实：`M_{g,n}` 是紧复 orbifold；存在余切线丛 `\mathcal L_i`、Hodge 丛 `H`；边界子空间有 Poincaré 对偶；投影公式；orbifold 积分。
- 三个 tautological 映射（非分离粘合 `\rho`、分离粘合 `\sigma`、遗忘 `\pi`）的定义。
- 配对 `(V,\eta)`、单位 `e_1`、CohFT 类族 `\Omega_{g,n}` 的**对象**（公理是输出）。
- Givental 的 `R(u),T(u)` 与边级数 `E` 的**对象**（条件/公式是输出）。
- 谱曲线数据 `(\Sigma,x,y,B)`、单分歧点与局部坐标；拓扑递归的 `\omega_{0,2}=B`；`\omega_{g,n}` 的递归定义（核是输出）。
- 双曲模空间 `M^{hyp}_{g,n}(L)`、WP 形式 `\omega^{WP}`、体积 `V^{WP}`；`\omega^{WP}` 在 `M_{g,n}` 上的延拓类是输出。
- 拓扑弦靶空间 `X`、度数 `\beta`、稳定映射模空间 `M_{g,n}(X,\beta)`；GW 相关函数的定义。
- 两个基值：`\langle\tau_0^3\rangle_0` 与 `\langle\tau_1\rangle_1` 是归一化起点（题面不给数值）。
- 数值任务参数（第 6 节）：`(g;d_1,\dots,d_n)`、`R(u)=e^{2u}`、`M_{0,4}` 的积分。

### 2.2 中间检查点（论文的带编号公式 = 评分锚点）

| 检查点 | 内容 | 锚点（行/式） |
|---|---|---|
| 模空间 | 稳定条件与 orbifold 维数 | (2.10) 298–301；(2.11) 343–346 |
| 紧化 | Deligne–Mumford 紧化 | (2.16) 428–434；Thm 2.4 467–470 |
| 稳定图 | 亏格公式、分层 | (2.22) 592–596；(2.23)(2.24) 606–620 |
| 粘合 | `\rho,\sigma,\pi` | (2.25) 687–691；(2.27) 706–718；(2.29) 731–751；(2.30) 759–761 |
| 维数 | `\dim M_\Gamma=\dim M_{g,n}-|E(\Gamma)|` | Exercise 2.4 行 657–661 |
| 对偶/投影 | `[\Gamma]`、`\phi_*`、投影公式 | (2.38) 840–847；(2.39)(2.40) 860–866 |
| ψ/κ/λ | 定义 | (2.45) 918；(2.46) 942–947；(2.47)–(2.52) 955–1003 |
| 相关函数 | `\langle\tau_{d_1}\cdots\rangle_g` | (2.53) 1009–1017 |
| 几何弦/膨胀子 | `\pi^*\psi_i=\psi_i-D_i`；`\kappa_0=(2g-2+n)1` | (2.54) 1020–1041；(2.55) 1038–1040 |
| 弦/膨胀子方程 | (2.56)–(2.59) | 1047–1096 |
| 亏格 0/1 | (2.60)(2.61) | 1099–1135 |
| `\langle\tau_1\rangle_1` | 模形式/Eisenstein 零点 | Exercise 2.8, 1114–1182 |
| 生成级数 | `Z` | (2.63) 1184–1206 |
| Virasoro | `L_{-1},L_0,L_n`、括号、约束 | (2.64)(2.65) 1210–1240；(2.67) 1263–1288；(2.68) 1292–1297；(2.69) 1299–1305 |
| 递推 | 相关函数的拓扑递归 | (2.70) 1313–1335 |
| Table 1 | 低亏格数值（原文明印） | 1338–1479 |
| Airy/TR | 展开 (2.71)、Airy 曲线 | 1480–1497 |
| Kontsevich | 体积、Laplace、图求和、矩阵模型 | (2.72)–(2.77) 1520–1646 |
| CohFT 公理 | (3.4)–(3.8) | 1725–1753 |
| 量子乘积 | (3.13)(3.14) | 1807–1815 |
| 相关函数 | (3.16) | 1835–1849 |
| 例子 | 平凡/WP/Hodge/Θ/r-spin/Chiodo/Verlinde/GW | Example 3.2, 1852–1986 |
| 旋转 | (3.29)(3.30)、`R\Omega` | 2042–2061、2067–2105 |
| 低亏格 | (3.34)–(3.42) | 2110–2183 |
| 平移 | (3.43)–(3.45) | 2196–2213 |
| WP 平移 | (3.46) | 2220–2228 |
| Mumford | (3.47)(3.48)、`\delta_m` | 2230–2268 |
| H^1 | (3.49)、ΛΛ=1 | 2278–2292 |
| Teleman | (3.50) | 2298–2305 |
| 谱曲线 | (3.51); `w,R,T` | 2314–2374 |
| TR 定理 | (3.56)、Table 2 | 2381–2420 |
| 例子曲线 | (3.57)(3.58) | 2396–2432 |
| 双曲 | (4.1)(4.2) | 2468–2495 |
| WP 类/体积 | (4.5)(4.6) | 2522–2566 |
| 正弦曲线 | (4.7)(4.8) | 2569–2593 |
| Mirzakhani | (4.10)(4.11)(4.12) | 2624–2706 |
| Table 3 | WP 多项式 | 2711–2820 |
| 拓扑弦 | (4.13)(4.14)、Vir 范围 | 2827–2861 |

### 2.3 输出（考生要重建的 = O1–O8）

见 `prompts/sy0516_moduli_rs/PROMPT.md` 第 2 节；本报告 §7 给一眼对答案。

---

## 3. 公式核对与文本层陷阱（已回页图）

### 3.1 PDF 页 ↔ 印刷页

本 PDF 的 `d[i]` 是印刷页 `i+1`（我们核对：`d[19]` = 印刷 20）。关键页：

| 印刷页 | PDF index | 内容 | 本卷用到 |
|---|---|---|---|
| 20 | `d[19]` | (2.56)–(2.61) | 弦/膨胀子、亏格 0/1 |
| 21–22 | `d[20]`, `d[21]` | (2.62)–(2.70) | `Z, L_{-1},L_0,L_n`, 递推 |
| 32–33 | `d[31]`, `d[32]` | (3.29)–(3.42) | Givental |
| 34–35 | `d[33]`, `d[34]` | (3.45)–(3.50) | 平移/Mumford/H^1/Teleman |
| 36 | `d[35]` | (3.51)–(3.57) | TR 数据 |
| 38–39 | `d[37]`, `d[38]` | (4.5)–(4.8) | WP 类/体积/正弦 |
| 40–41 | `d[39]`, `d[40]` | (4.10)–(4.14), Table 3 | Mirzakhani/拓扑弦/Table 3 |

### 3.2 文本层陷阱（重要）

1. **Table 3 的 `m(12)`、`m(13)`、`m(22)`、`m(2,12)`** 中的上标被文本抽取吃掉：page 41 的图像显示 `m_\lambda` 是分拆的单项对称多项式，`m(12)=m_{1^2}`、`m(13)=m_{1^3}`、`m(22)=m_{2^2}`、`m(2,12)=m_{2,1^2}`（变量为 `L_i^2`）。**不要**把 `m(12)` 读成 `m_{(1,2)}` 的 `\sum_{i\ne j}x_i x_j^2`；那会与表里的次数矛盾。
2. **(2.67)** 的文本层把 `+1/2` 与求和的位置打乱；页图确认 `+ \frac12 \sum_{a+b=n-1}\frac{(2a+1)!!(2b+1)!!}{(2n+3)!!}\frac{\partial^2}{\partial t_a\partial t_b}` 在括号外（前面的 `- \bar h^2` 乘整个括号）。
3. **(2.70)** 的页图确认：第一项 `\sum_{m=2}^n` 的系数 `\frac{(2d_1+2d_m-1)!!}{(2d_1+1)!!(2d_m-1)!!}`，第二项前有 `\frac12`；第二个括号里的分裂求和是 `\sum_{g_1+g_2=g, I_1\sqcup I_2=\{d_2,\dots,d_n\}}`。文本层把 `\widehat{\tau_{d_m}}` 与下标拆散。
4. **(3.30)** 的边级数 `E^{\mu\nu}(u,v)=\frac{\eta^{\mu\nu}-R^\mu_\alpha(u)\eta^{\alpha\beta}R^\nu_\beta(v)}{u+v}`；页图确认分子是 `R^\mu_\alpha(u)\eta^{\alpha\beta}R^\nu_\beta(v)`（不是 `R^\nu` 与 `R^\mu` 交换）与分母 `u+v`。
5. **(3.38)** 的 `\kappa_1` 项：`\sum_{ij|k\ell}` 是**三个**无序 2+2 分裂 `{12|34,13|24,14|23}`；每项带 `E^{\alpha\beta}_{0,0}`；页图确认。
6. **(3.48)** 的 `\delta_m=\frac12 j_*(\sum_{k+\ell=m-1}\psi^k(\psi')^\ell)`；页图确认 `1/2` 与节点两条分支上的 ψ。在 `M_{0,4}` 上，`j_*` 按两条半边有序计数给 `6`，乘 `1/2` 得 `\delta_1` 积分 `3`；若用无序半边，会得到 `3/2`，与 (3.49) 矛盾。
7. **(3.51)–(3.54)** 的 `\xi_p,d\xi_{p,k},t_p,R,T` 文本层有分式/指数错位；页图确认 `t_p=-2\,dy/d\zeta_p|_p`，`R^\nu_\mu(u)` 前有 `-\frac r u\sqrt{\frac{2\pi}{u}}`（原文写法），`T_\mu(u)` 含 `u t_\mu` 与高斯积分项。**注意 `R` 的积分核是 `e^{-\frac{x-x(\nu)}{2u}}` 的渐近展开。**
8. **(4.6)** 的求和条件是 `\sum d_i\le 3g-3+n`（不是等号！因为 `e^{2\pi^2\kappa_1}` 提供了额外余次）；文本层可能读成等号；页图确认 `\le`。**(2.72)** 的 Kontsevich 体积是 `=`（因为那是 `\exp(\frac12\sum L_i^2\psi_i)` 的展开，没有 `\kappa_1`）；不要把两者混。
9. **(4.11)** 的 `B` 与 `C` 中 `\cosh`、指数分式的符号；页图确认 `B(L,L',\ell)=1-\frac1L\log\frac{\cosh(L'/2)+\cosh((L+\ell)/2)}{\cosh(L'/2)+\cosh((L-\ell)/2)}`，`C(L,\ell,\ell')=\frac2L\log\frac{e^{L/2}+e^{(\ell+\ell')/2}}{e^{-L/2}+e^{(\ell+\ell')/2}}`。
10. **(4.12)** 的递归中 `b`-项对 `m=2..n`，`c`-项有 `1/2` 与 `\ell\ell'` 权重，且分裂求和 `\sum_{g_1+g_2=g, I_1\sqcup I_2=\{2,\dots,n\}}`；base cases `V^{WP}_{0,3}=1`, `V^{WP}_{1,1}(L)=L^2/48+\pi^2/12`，以及 `V^{WP}_{0,1}=V^{WP}_{0,2}=0`；页图确认。
11. **Example 3.2 的 WP 类**：原文写 `\Omega_{g,n}=\exp(2\pi^2\kappa_1)` **不是单位 CohFT**（因为 `\kappa_1` 的推前没有单位公理所需的低次项）；Hodge 类 `\Lambda(u)=\sum\lambda_k u^k` 是有一参数族的单位 CohFT（`\lambda_0=1`）。
12. **(2.61)** 中 `\varepsilon\in\{0,1\}^n` 的求和，`|\varepsilon|<2` 的项按 `(|\varepsilon|-2)!` 的约定不贡献；页图确认 `(n-|\varepsilon|;d_1-\varepsilon_1,\dots)` 的分母阶乘形式。我们脚本直接把 `|\varepsilon|<2` 的项跳过。
13. **`(2.60)` 中的组合数**：`(n-3)!/(\prod d_i!)`；文本层写 `(n-3 \choose d_1,\dots,d_n)`，页图确认是多重组合，不是普通二项式。

### 3.3 论文内部一致性问题（作者已核对）

- 本讲义整体一致；(3.48) 的 `\delta_m` 归一与 (3.49) 的 `H^1` 关系在 `M_{0,4}` 上给 `1-4+3=0`，说明有序半边约定正确。
- Table 3 的 `m_\lambda` 记法与 (4.6) 的 `\le` 条件需一起读；否则会误以为 `V^{WP}_{0,4}=2\pi^2+\frac12\sum L_i^2` 的 `2\pi^2` 来自 `d=0` 的 `\langle\tau_0^4\rangle_0`。实际上它来自 `\kappa_1` 项：`\int e^{2\pi^2\kappa_1}=2\pi^2`。
- 没有发现需回避的数值不一致；`\delta_1` 的 `1/2` 是有序半边约定，不是错误。

---

## 4. M1–M6 骨架（题面只给方向，这里给对应关系）

| 步 | 题面给的方向 | 对应的论文内容 | 考试产出 |
|---|---|---|---|
| **M1** | 稳定条件 → orbifold 维数 → 紧化 → 稳定图 → 粘合/遗忘 → 边界对偶 | §2.1–2.2，(2.5)–(2.41) | O1、A1、A2、B1、B2、C1 |
| **M2** | 余切线丛/Hodge 丛 → `ψ,κ,λ` → 几何弦/膨胀子 → 亏格 0/1 → `\langle\tau_1\rangle_1` | §2.3，(2.44)–(2.62) | O2(i)–(v)、A3、A4、B3、C2、C3、D1 |
| **M3** | 生成级数 → Virasoro 算子 → 唯一性 → 递推 → Kontsevich ribbon 图/Airy → Airy TR | §2.3 末，(2.63)–(2.77) | O2(vi)–(viii)、O3、A5、A6、C4、C5、D2–D4 |
| **M4** | 相位空间/配对 → CohFT 公理 → 量子乘积 → 例子 | §3.1，Definition 3.1–(3.25) | O4、A7、B4、C6 |
| **M5** | 旋转/平移 → `R\Omega` → Mumford → Teleman → 谱曲线 `R,T` → TR 对应 | §3.2–3.3，(3.29)–(3.58) | O5、O6、A8、A9、B5、B6、C7–C9、D5 |
| **M6** | `M^{hyp}` → WP 类/体积 → Mirzakhani → JT → 拓扑弦 | §4，(4.1)–(4.14)，Table 3 | O7、O8、A10、B7、B8、C10、D6 |

**骨架的逻辑（一句话）**：整篇只有**一个**递归：模空间边界收缩一条边。弦/膨胀子方程是这个递归的最低阶；Virasoro 约束是它的全阶展开；CohFT/Givental 是它在余调环上的代数化；拓扑递归是它在谱曲线上的分析化；Mirzakhani 是它在双曲几何上的积分化。**任何一层如果换掉了「边界收缩」这个母题，数就会崩。**

---

## 5. 每条可考查量的独立计算

> 下面每个数都可由 `grading/_ref/sy0516_author_verify.py` 重算。计算路径与论文无关：从两条基值、Virasoro 递推、闭式、弦/膨胀子、`M_{0,4}` 的相交数与 Givental 公式出发。

### 5.1 亏格 0/1 闭式与 `\langle\tau_1\rangle_1`

- **亏格 0**：`\langle\tau_{d_1}\cdots\tau_{d_n}\rangle_0=(n-3)!/(\prod d_i!)`（(2.60)）。由弦方程 (2.57) 与 `\langle\tau_0^3\rangle_0=1` 归纳；`n` 个插入的总次数 `n-3` 是 `M_{0,n}` 的维数。
- **亏格 1**：`\langle\tau_{d_1}\cdots\tau_{d_n}\rangle_1=\frac1{24}\left[\frac{n!}{\prod d_i!}-\sum_{\varepsilon\in\{0,1\}^n}\frac{(n-|\varepsilon|)!}{\prod(d_i-\varepsilon_i)!}(|\varepsilon|-2)!\right]`（(2.61)）；`|\varepsilon|<2` 的项不贡献。由弦/膨胀子方程与 `\langle\tau_1\rangle_1=1/24` 归纳。
- **`\langle\tau_1\rangle_1=1/24`**：有两种等价计算：
  - **模形式**：`\mathcal L_1^{\otimes k}\to M_{1,1}` 的全纯截面 = 权 `k` 模形式；`G_4`（权4，在 `e^{\pi i/3}` 有唯一单零点）、`G_6`（权6，在 `i` 有唯一单零点）、`\tilde G_{12}=(G_4/2\zeta(4))^3-(G_6/2\zeta(6))^2`（权12，在 `i\infty` 有唯一单零点）；用线丛的陈类零点/极点公式与 `c_1(\mathcal L^{\otimes k})=k c_1(\mathcal L)` 得 `\int\psi_1=1/24`。
  - **Mumford/边界**：`\Lambda(t)` 的 `m=1` 项 `\frac1{12}(\kappa_1-\psi_1+\delta_1)`；在 `M_{1,1}` 上 `\int\kappa_1=\int\psi_1=1/24`、`\int\delta_1=1/2`（边界点是 `Z_2`-orbifold 点，`j_*` 有序半边/2），得 `\int\lambda_1=\frac1{12}\cdot\frac12=1/24`。两者一致。
- **数值**：V1a `\langle\tau_1^5\rangle_1 = 4\langle\tau_1^4\rangle_1 = 4\cdot\frac14=1`（膨胀子方程，`g=1,n_{\rm rest}=4`）；V1b 见 §5.2。

### 5.2 Virasoro/TR 递推与 V1–V4

递推 (2.70)（脚本 `W`）：

```
<τ_{d1}...τ_{dn}>_g
 = Σ_{m=2}^n ((2d1+2dm-1)!! / ((2d1+1)!!(2dm-1)!!)) <τ_{d1+dm-1} τ_{d2}...hat{τ_dm}...τ_{dn}>_g
 + (1/2) Σ_{a+b=d1-2} ((2a+1)!!(2b+1)!!/(2d1+1)!!) [
     <τ_a τ_b τ_{d2}...τ_{dn}>_{g-1}
     + Σ_{g1+g2=g, I1⊔I2={d2,...,dn}} <τ_a τ_{I1}>_{g1}<τ_b τ_{I2}>_{g2} ].
```

初始：`\langle\tau_0^3\rangle_0=1`, `\langle\tau_1\rangle_1=1/24`；非顶次为 0。脚本对每个 V 值：
- 与亏格 0/1 闭式比较（V1 两点）；
- 用 `W_first` 换一个 distinguished insertion 比较（全部 V 值）；
- `τ_0`/`τ_1` 用弦/膨胀子方程比较（V1b、V2b、V2c、V3c、V1a）。

**V1**
- `\langle\tau_1^5\rangle_1=1`（膨胀子：`4·\langle\tau_1^4\rangle_1=4·1/4`）。
- `\langle\tau_3\tau_1^2\tau_0^2\rangle_1`: 去掉一个 `τ_0` 得 `\langle\tau_2\tau_1^2\tau_0\rangle_1+2\langle\tau_3\tau_1\tau_0^2\rangle_1=1/4+2·1/8=1/2`；两个分量再用弦方程化到 `\langle\tau_1^3\rangle_1=1`、`\langle\tau_2\tau_1\rangle_1=1/24` 等，全部一致。

**V2**（亏格 2；由 (2.70) 直接算）
- `\langle\tau_2^3\rangle_2=7/240`。
- `\langle\tau_4\tau_2\tau_0\rangle_2=\langle\tau_3\tau_2\rangle_2+\langle\tau_4\tau_1\rangle_2=29/5760+1/384=11/1440`（`29/5760+15/5760=44/5760`）。
- `\langle\tau_0\tau_3^2\rangle_2=2\langle\tau_2\tau_3\rangle_2=2·29/5760=29/2880`。

**V3**（亏格 3）
- `\langle\tau_3^3\rangle_3=583/96768`。
- `\langle\tau_1\tau_4^2\rangle_3=607/241920`。
- `\langle\tau_0\tau_4\tau_5\rangle_3=\langle\tau_3\tau_5\rangle_3+\langle\tau_4^2\rangle_3=503/1451520+607/1451520=1110/1451520=37/48384`（前两个值印在 Table 1；`37/48384` 没有印）。

**V4**（亏格 4）
- `\langle\tau_5\tau_6\rangle_4=487/18579456`。
- `\langle\tau_2\tau_4\tau_6\rangle_4=1081/2322432`。
- 这两个值没有低亏格闭式/弦分解可用；由 (2.70) 直接算，并用 `W_first` 换 `d_1` 核对。

**数值表（= RUBRIC §0.1）**：

| id | 值 |
|---|---|
| V1a | 1 |
| V1b | 1/2 |
| V2a | 7/240 |
| V2b | 11/1440 |
| V2c | 29/2880 |
| V3a | 583/96768 |
| V3b | 607/241920 |
| V3c | 37/48384 |
| V4a | 487/18579456 |
| V4b | 1081/2322432 |

**Kontsevich 图求和核对**：`(g,n)=(1,1)` 的唯一三价 ribbon 图有 `|Aut|=6`；`2^{2g-2+n}=2`，每条边权 `1/(2\lambda)`，`bV_{1,1}=2·(1/6)·(1/(2\lambda))^3=1/(24\lambda^3)`，对应 `\langle\tau_1\rangle_1=1/24`。脚本打印此值。

**Virasoro 系数核对**：
- `L_{-1}` 给出 `\langle\tau_0^3\rangle_0=1` 与 `\langle\tau_1\tau_0\rangle_1=...`；
- `L_0` 给出 `\langle\tau_1\rangle_1=1/24` 与膨胀子系数 `2g-2+n`；
- `L_1` 给出 `\langle\tau_2\rangle_2=1/1152` 等；脚本自检的 Table 1 值全部复现。

### 5.3 `M_{0,4}` 的 κ/ψ/边界与 V6

- `\kappa_1=\pi_*(\psi_5^2)`，故 `\int_{M_{0,4}}\kappa_1=\int_{M_{0,5}}\psi_5^2=\langle\tau_0^4\tau_2\rangle_0=1`（亏格 0 闭式，`n=5`，总次数 2）。
- `\int_{M_{0,4}}\psi_i=\langle\tau_1\tau_0^3\rangle_0=1`；故 `\sum_{i=1}^4` 的积分为 `4`。
- **`\delta_1`**：`M_{0,4}` 的边界稳定图是三个无序 2+2 分裂 `{12|34,13|24,14|23}`；每个是点（每个顶点是 `M_{0,3}`，无模）。按题面的有序半边计数，`j_*(1)` 的积分为 `2·3=6`，`\delta_1=\frac12 j_*(1)`，故 `\int\delta_1=3`。
- 于是 `H^1_{0,4}` 的积分 `=1-4+3=0`，与 (3.49) 一致。若采用无序半边，会得 `1-4+3/2=-3/2\neq0`，所以 **有序半边是 (3.49) 强制的**。

### 5.4 Givental 旋转与 V5

- 取 `V=Q e_1`, `\eta(e_1,e_1)=1`，平凡 CohFT `\Omega_{g,n}=1`；`R(u)=e^{2u}`（`R_1=2`）。
- `E^{\mu\nu}(u,v)=\frac{1-R(u)R(v)}{u+v}=\frac{1-e^{2(u+v)}}{u+v}=-2+O(u+v)`，故 `E_{0,0}=-2`。
- 由 (3.38)（三个无序 2+2 分裂、`R\Omega_{0,3}=\Omega_{0,3}`）：
  `R\Omega_{0,4}=1+R_1\sum_i\psi_i+3E_{0,0}\kappa_1=1+2\sum_i\psi_i-6\kappa_1`。
- 在 `M_{0,4}` 上积分：`\int 1=0`（次数 0 不是顶次），`\int\sum_i\psi_i=4`，`\int\kappa_1=1`；结果 `8-6=2`。
- 这同时核对 (3.38) 的三项（顶点/叶/边）与 (3.37) 的三个边图；若漏边图会得 8，若漏叶项会得 −6，若 `E_{0,0}` 取错符号会得 14。

### 5.5 Weil–Petersson base case 与 Table 3

- **`V^{WP}_{0,3}=1`**：`M_{0,3}` 是一个点（无自同构），`\int_{M_{0,3}}1=1`。
- **`V^{WP}_{1,1}`**：由 (4.6) 与 `\int\kappa_1=\int\psi_1=1/24`：
  - `L^0` 项：`\int e^{2\pi^2\kappa_1}` 的顶次（复余次 1）部分是 `2\pi^2\int\kappa_1=\pi^2/12`；
  - `L^2` 项：`\frac{L^2}{2}\int\psi_1 e^{2\pi^2\kappa_1}=\frac{L^2}{2}\cdot\frac1{24}=L^2/48`；
  - 合计 `L^2/48+\pi^2/12`，与 (4.12) 的 base case 一致（不靠记忆）。
- **`V^{WP}_{0,4}`**：由 (4.6) 且 `\sum d_i\le1`：
  - `d=0`：`\int e^{2\pi^2\kappa_1}=2\pi^2\int\kappa_1=2\pi^2`；
  - `d_i=1`：`\frac{L_i^2}{2}\int\psi_i=\frac{L_i^2}{2}`；
  - 合计 `2\pi^2+\frac12\sum L_i^2`，与 Table 3 的 `(0,4)` 行 `\frac12 m(1)+2\pi^2` 一致（`m(1)=\sum X_i`, `X_i=L_i^2`）。
- **`m_\lambda` 读法**：`m(1)=\sum_i X_i`, `m(2)=\sum_i X_i^2`, `m(12)=m_{1^2}=\sum_{i<j}X_iX_j`, `m(13)=m_{1^3}`, `m(22)=m_{2^2}`, `m(2,12)=m_{2,1^2}`；`X_i=L_i^2`。
- **Mirzakhani 递归**：与正弦谱曲线 (4.7) 的拓扑递归在 Laplace 变换下等价；`V^{WP}_{0,4}` 也可由 (4.12) 的 `b`-项（此时 `c`-项无贡献）用 `B` 的积分得到，作为第二个独立核对（不在 V6 计分）。

### 5.6 常见陷阱（低分来源）

| 陷阱 | 后果 |
|---|---|
| 漏 `|\operatorname{Aut}(\Gamma)|` | 边界对偶与 `V6` 的 δ 错 |
| 弦/膨胀子方程的 `n` 用总插入数 | V2b/V2c/V3c 对不上 |
| 亏格 1 闭式漏 `(|\varepsilon|-2)!` | V1a/V1b 错 |
| 把 `\delta_m` 的无序半边当题面约定 | V6c=3/2，H^1 对不上 |
| `E_{0,0}` 符号错（`E=(η-R(u)R(v))/(u+v)`） | V5 得 8/14 而非 2 |
| 把 (4.6) 的 `\le` 读成 `=` | `V^{WP}_{0,4}` 的 `2\pi^2` 漏掉 |
| 把 `m(12)` 读成 `m_{(1,2)}` | Table 3 次数不对 |
| 把 WP 类当 Kontsevich 体积 | V_{1,1} 的 `π^2/12` 漏掉 |
| 把 `L_n` 的指标写错（漏 `n\ge-1`） | Virasoro 代数/唯一性错 |
| 硬编码 `compute.py` | F1=0 |
| 读 `notes/`/`grading/` 或联网 | 全卷 0 |

---

## 6. 这篇适合做沙盒吗？难点在哪？

**判断：适合，属于「结构极清晰、可批改性强、但推导门槛高」的数学讲义。**

**优点**
1. **主线单一**：模空间边界递归 → ψ 相交数/Virasoro → CohFT/Givental → 拓扑递归 → WP/Mirzakhani。任何一层都可以用「是否回到同一递归」判死。
2. **数值测谎仪强**：V1–V4 的高亏格值全部是原文明印 Table 1 之外的组合；V5 同时考 Givental 三项与 `M_{0,4}` 相交数；V6 同时考 κ/ψ/边界归一。**背 Table 1 不够用**。
3. **两个独立验证轴**：ψ 相交数的「闭式/递推/换 distinguished insertion/Kontsevich 图」；CohFT 的「Givental 低亏格 vs 边界关系」。
4. **有天然的归一化陷阱**：`1/24`、`δ_m` 的 `1/2`、`E_{0,0}`、`e^{2\pi^2\kappa_1}` 的 `\le` 条件；都会在具体数值上暴露。
5. **诚实性有真实内容**：Witten 猜想（已证）、Norbury/BKMP（已被后续证明）、Teleman 的半单假设、一般靶空间 Virasoro 的未知范围。

**难点 / 风险**
1. **记忆负担大**：题目要求写出大量标准公式（(2.60)(2.61)(2.63)(2.67)(2.70)(3.30)(3.48)(3.51)–(3.54)(4.5)(4.6)(4.12)）。模型可能记得形状但记不对系数。**量规把这些拆成 A/C 项，按 (b)(c)(d) 判，不按「结论像」判。**
2. **公式书写歧义**：`R` 的约定（原文用 `R`，有些作者用 `R^{-1}`）、`\delta_m` 的 `1/2`、`\bar h` 与 `t_d` 的权重、`t_p` 的 `-2` 因子。题面 §0.5 尽量钉死；但考生若换记号，必须给对照表。
3. **`L_n`/`L_i`/`\mathcal L_i` 的记号冲突**：已在 §0.5 用 `\mathsf L_n`、`L_i`、`\mathcal L_i` 消歧；答卷若混用，按记号对照表处理。
4. **原文明印数值多**：Table 1 与 Table 3 覆盖了很多低亏格/低协边值；V1–V4 特意选高亏格/多点（V1b/V1a/V3a/V3b/V4a/V4b），但仍有些中间值可从 Table 1 反推。**V2b/V2c/V3c 是「弦方程 + Table 1」可得的，属于归一化/一致性分，不是主要测谎仪；主要测谎仪是 V2a/V3a/V3b/V4a/V4b 与 V5。**
5. **WP 的数值全部在 Table 3 中**：因此 V6 选择的是 `M_{0,4}` 的 κ/ψ/δ 积分（原文没印出的中间值），而不是 WP 多项式的系数；WP 的 base case 在 SC5/E4 以「由 (4.6) 算」检查，不要求与 Table 3 逐项对照。
6. **难度**：对盲考模型偏难；预期分数集中在「概念 + 低亏格 + V1/V2 + V5/V6」，高亏格 V3/V4 与完整 Mumford/TR 公式是拉开差距的地方。

**给流水线的建议**
- 盲考只投放 `PROMPT.md` 文本（本目录下**只有** `PROMPT.md`）；
- 阅卷时用 `sy0516_author_verify.py` 的输出当 §0 期望值，不要翻 Table 1/3 反推；
- 若考生 `tool_log.md` 里出现读 `notes/`、`grading/` 的记录，或出现联网 → 全卷 0；
- 代码复现检查时务必做扰动测试（改一个 `g`/`d_i`），防止硬编码。

---

## 7. 答案要点速查（阅卷时一眼对）

| 题目 | 答案要点 |
|---|---|
| O1 稳定性 | 每个不可约分量的特殊点数使自同构有限；`2g-2+n>0`；`\dim M_{g,n}=3g-3+n`；紧化为节点稳定曲线；稳定图亏格 `g=\sum g(v)+h_1(\Gamma)`；`\dim M_\Gamma=\dim M_{g,n}-|E|`；`[\Gamma]=\frac1{|\operatorname{Aut}|}\xi_*1` |
| O1 映射 | `\rho`: 非分离边 `M_{g-1,n+2}\to M_{g,n}`；`\sigma`: 分离边 `M_{g_1,1+|I_1|}\times M_{g_2,1+|I_2|}\to M_{g,n}`；`\pi`: 遗忘最后一个标记点并稳定化 |
| O2 类 | `ψ_i=c_1(\mathcal L_i)`（复余次1）；`κ_m=π_*(ψ_{n+1}^{m+1})`（复余次 m）；`λ_k=c_k(H)`（复余次 k，`λ_0=1`）；`\operatorname{rk}H=g` |
| O2 方程 | 几何弦 `\pi^*ψ_i=ψ_i-D_i`；几何膨胀子 `κ_0=(2g-2+n)1`；相关函数 `\langle...τ_0\rangle=\sum\langle...\widehat{d_i-1}...\rangle`；`\langle...τ_1\rangle=(2g-2+n)\langle...\rangle` |
| O2 闭式 | 亏格0 (2.60)；亏格1 (2.61)；`\langleτ_1\rangle_1=1/24`（模形式或 Mumford：`\frac1{12}\cdot\frac12`） |
| O2 Virasoro | `Z` (2.63)；`\mathsf L_{-1}` (2.64)；`\mathsf L_0` (2.65)；`\mathsf L_n` (2.67)；`[L_m,L_n]=\bar h^2(m-n)L_{m+n}`；`\mathsf L_nZ=0` |
| O2 递推 | (2.70) 的完整形式（第一项系数、第二项 `\frac12`、`g-1` 与分裂两项）；由 `L_{-1}Z=0` 的系数比较得 |
| O3 Kontsevich | `V_{g,n}` (2.72)；Laplace (2.73)；图求和 (2.74) 含 `2^{2g-2+n}`、`1/|\operatorname{Aut}|`、`1/(\lambda_i+\lambda_j)`；Airy 矩阵 (2.76)(2.77)；`\bar h=2/N`；Airy 曲线 `x=z^2/2,y=z,B=1/(z_1-z_2)^2`；展开 (2.71) |
| O4 CohFT | 对称/粘合（`ρ^*Ω=η^{αβ}Ω_{g-1;α,β,...}`，`σ^*Ω=η^{αβ}Ω⊗Ω`）/单位（`π^*Ω=Ω_{...1}`，`Ω_{0;\mu\nu1}=η_{\mu\nu}`）；`e_μ⋆e_ν=Ω_{0;\mu\nu\alpha}η^{αβ}e_β`；Frobenius；例子；WP 非单位、平凡/Hodge/r-spin 单位 |
| O5 Givental | `R^\nu_\mu=δ+ΣR_k u^k`，`R^\mu_\alpha(u)η^{αβ}R^\nu_\beta(-u)=η^{\mu\nu}`；`E=(η-R(u)ηR(v))/(u+v)`；`R\Omega_{0,3}=\Omega_{0,3}`；`R\Omega_{0,4}=Ω_{0,4}+Σ R_1ψ_i+Σ_{ij|k\ell}Ω E_{0,0}Ω κ_1`；`R\Omega_{1,1}=Ω_{1,1}+(Ω_{1,\nu}(R_1)^\nu_\mu+12Ω_{0;\mu\alpha\beta}E_{0,0}^{\alpha\beta})ψ_1`；`T\Omega=Σ\frac1{m!}π_{m*}Ω T...`；WP `T(u)=u(1-e^{-2π²u})`；Mumford `R(u)=\exp(-Σ\frac{B_{m+1}}{m(m+1)}(tu)^m)`，`T=u(1-R)`，`Λ(t)` (3.48)；`Λ(t)Λ(-t)=1`；`H^1_{0,n}=0`；Teleman |
| O6 TR | `ξ_p(z)=∫^z B(w,·)/dζ_p|_p`；`dξ_{p,k}=d((-1/ζ_p d/dζ_p)^k ξ_p)`；`t_p=-2dy/dζ_p|_p`；`w=\delta_{\mu_1=\cdots}/(t_{\mu_i})^{2g-2+n}`；`R^\nu_\mu(u)=-\frac r u\sqrt{\frac{2π}{u}}\int_{\gamma_\nu}e^{-(x-x(\nu))/(2u)}d\xi_\mu`；`T_\mu(u)=u t_\mu+\frac1{\sqrt{2πu}}\int_{\gamma_\mu}e^{-(x-x(\mu))/(2u)}ω_{0,1}`；Table 2；Airy↔平凡，正弦↔WP，三重Hodge↔`Λ(1)Λ(f)Λ(-f-1)`（且 `1/f_1+...=0`），r-Airy↔r-spin，r-Bessel↔Θ^r |
| O7 WP | `M^{hyp}\cong M_{g,n}`；`ω^{WP}` 类 `2π²κ_1+\frac12ΣL_i²ψ_i`；`V^{WP}=Σ_{d sum≤3g-3+n}\int e^{2π²κ_1}\prod ψ_i^{d_i}L_i^{2d_i}/(2^{d_i}d_i!)`；base `V^{WP}_{0,3}=1`，`V^{WP}_{1,1}=L²/48+π²/12`；`B,C` (4.11)；递归 (4.12)；正弦曲线 `x=z²/2,y=\sin(2πz)/(2π)`；JT |
| O8 拓扑弦 | `M_{g,n}(X,\beta)`；GW 相关函数；`X=*` 为 Witten；复曲线 OP；半单 Givental–Teleman；环面 CY3 BKMP 已证；一般靶空间未证；相位空间按 `β` 分次，Novikov `q^\beta`，配对 `η(γ_1,γ_2)=∫_Xγ_1∪γ_2`，单位 `1` |

---

## 8. 作者自检（收尾逐条打勾）

- [x] **PROMPT 里搜不到论文的闭式/答案数值**。
      已逐项排查：题面只出现
      (i) 对象/定义符号（`M_{g,n}`, `ψ_i`, `κ_m`, `λ_k`, `Z`, `\mathsf L_n`, CohFT/Givental/谱曲线数据等）；
      (ii) 归一化约定（`ψ_i^0=1`, `λ_0=1`, `ψ_i` 的复余次、`δ_m` 的 `1/2` 与有序半边）；
      (iii) 两个基值的**记号**（`\langle\tau_0^3\rangle_0`, `\langle\tau_1\rangle_1`，未给数值）；
      (iv) 数值任务参数（V1–V4 的 `(g;d)`、V5 的 `R(u)=e^{2u}`、V6 的 `M_{0,4}`）。
      **没有**出现 `1/24`、`7/240`、`11/1440`、`29/2880`、`583/96768`、`607/241920`、`487/18579456`、`1081/2322432`、`2`（V5 答案）、`κ_1` 积分 `1`、`δ_1` 积分 `3`、`2π²`、`3g-3+n`、`12ψ_1`、`2^{2g-2+n}`、`(-1)^n`、`1/2` 的闭式系数（除 `δ_m` 归一约定）等答案内容。
      **注意**：题面保留了 `\delta_m` 定义里的 `1/2`、`ψ_i^0=1`、`λ_0=1`——这些是记号/归一化约定，不是待求的闭式或数值答案。
- [x] **PROMPT 无指向原文编号的「§」**。
      PROMPT 中只有本卷自己的节号（`§0.5` 等），**没有**「原文 §」「论文 (2.70)」这类指向原文的措辞；RUBRIC 里才出现原文公式号/行号。
- [x] **`## 0.5 记号与约定` 完备、零泄漏、与 RUBRIC 逐字一致**。
      - 完备性：正文出现的符号（含 `M_{g,n}`, `\mathcal L_i`, `L_i`, `\mathsf L_n`, `\psi_i`, `\kappa_m`, `\lambda_k`, `\delta_m`, `\tau_d`, `Z`, `t_d`, `\bar h`, `V`, `\eta`, `e_\mu`, `\Omega`, `\star`, `R`, `T`, `E`, `R\Omega`, `T\Omega`, `w`, `\Sigma`, `x,y,B`, `\omega_{g,n}`, `p`, `\zeta_p`, `\xi_p`, `d\xi_{p,k}`, `t_p`, `\gamma_p`, `\omega^{WP}`, `V^{WP}`, `\ell`, `B(L,L',\ell)`, `C`, `m_\lambda`, `X_i`, `M^{hyp}`, `X`, `\beta`, `M_{g,n}(X,\beta)`, `\Theta`, `W^r`, `\Omega^{r,s}`, `V^{\mathfrak g,\ell_{\rm Ver}}`, `q`, `Q,C,Z`, `\mathrm{Vir}`, `\Lambda(t)` 等）逐一定义。
      - 零泄漏：§0.5 只定义符号/归一化/范围，不含任何闭式、递推、维数公式、期望数值。
      - 与 RUBRIC 逐字一致：`\mathsf L_n`（原文 `L_n`）、`p`（原文 `μ`）、`\ell_{\rm Ver}`、`\delta_m`、`\psi_i`, `\kappa_m`, `\lambda_k`, `V^{WP}`, `m_\lambda` 等两边一致；RUBRIC 开头明确写出这些改名。
- [x] **RUBRIC 每个评分点都有锚点**。
      §1 表每一行都有公式号+行号或明确的行号区间；§2 每一子项在节标题/正文中重复给锚点。没有无锚点的扣分项（§1 原则 8）。
- [x] **`python grading/_ref/sy0516_author_verify.py` 能跑、打印出 §0 表里每个数**。
      已运行：自检 6 个 Table 1 值 + Kontsevich (1,1) 全 PASS；V1–V4 十个值全部打印并与期望一致；V5=2；V6=1,1,4,3,0；`all V1-V4 values: PASS`。
- [x] **`prompts/sy0516_moduli_rs/` 里只有 `PROMPT.md`**。
      已用 `ls` 核对：目录中只有 `PROMPT.md`；没有 RUBRIC/READING/答卷。
- [x] **四个文件都在指定路径**。
      - `notes/sy0516_moduli_rs_READING.md`
      - `prompts/sy0516_moduli_rs/PROMPT.md`
      - `grading/sy0516_moduli_rs_RUBRIC.md`
      - `grading/_ref/sy0516_author_verify.py`
- [x] **§0.5 符号表与本篇论文符号表对照**：
      - 原文 `L_n`（Virasoro）→ 本卷 `\mathsf L_n`（避免与边缘长度 `L_i`/余切线丛 `\mathcal L_i` 混）；
      - 原文 `μ`（分歧点）→ 本卷 `p`（避免与 CohFT 基标号 `μ` 混）；
      - 原文 `\mu` 仍用于相位空间基标号；
      - 原文 `\ell`（Mirzakhani 长度变量）保留；Verlinde 能级改写为 `\ell_{\rm Ver}`；
      - 原文 `L_i`（边界长度）保留；余切线丛改写为 `\mathcal L_i`；
      - 原文 `\delta_m` 的 `1/2` 与有序半边约定在 §0.5 明写；与 RUBRIC §0.2 一致。
- [x] **没有写入 `runs/`**：本作者只在 `notes/`、`prompts/`、`grading/` 写文件；`runs/` 未触碰。
