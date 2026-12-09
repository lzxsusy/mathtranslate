---
id: C01
zh: BPS 简并度
en: BPS degeneracy
aliases: [BPS 指数, 第二螺旋度超迹, Ω(γ;u)]
layer: L1A
prereqs: []
sources:
  - GMN1 §1–§2（定义与公理）
  - GMN2 §1–§2（几何侧的公理）
  - GMN3 §3.2（带框版本与 PSC）
status: draft
review: 待复核
glossary_refs: [BPS degeneracy, BPS state, wall-crossing, charge lattice]
symbols_refs: [Ω, Z_γ, Γ, J_3]
updated: 2026-11-28
---

# C01 BPS 简并度 Ω

## 1. 一句话

$\Omega(\gamma;u)$ 是 4d $\mathcal N=2$ 理论在真空 $u$、电荷 $\gamma$ 扇区里 BPS 态的数，但它不是朴素计数，而是一个带符号、带自旋权重的指标；它对 $u$ 分段常值，只在边缘稳定墙上跳变。

## 2. 是什么（定义）

GMN1 的定义是第二螺旋度超迹（second helicity supertrace）：

$$
\Omega(\gamma;u) \;=\; -\frac12\,\operatorname{Tr}_{H_{\mathrm{BPS},\gamma}}\Big[(-1)^{2J_3}(2J_3)^2\Big],
\tag{1.1}
$$

见 GMN1 (1.1)，译本 p4。这里 $H_{\mathrm{BPS},\gamma}$ 是电荷 $\gamma$ 的 BPS 态空间，$J_3$ 是空间转动 $so(3)$ 的生成元。定义里的 $-1/2$ 与 $(2J_3)^2$ 是 normalization，目的是让最轻的超多重态给出整数：

- 超多重态（hypermultiplet）的短表示是 $[0]\otimes([1/2]+2[0])$，代入得 $\Omega=+1$；
- 矢量多重态（vector multiplet）的短表示是 $[1/2]\otimes([1/2]+2[0])$，代入得 $\Omega=-2$。

这两条就是 GMN1 (2.9)，译本 p10。

指标的关键性质是：在长表示（long multiplet）上 $\operatorname{Tr}(-1)^{2J_3}=0$，而 $(2J_3)^2$ 版本同样把长表示消掉。因此 $\Omega$ 只数短表示，且在 BPS 态配对成非保护长表示时不变。这就是它能作为「不变量」的原因。

$\Omega$ 对 $u$ 分段常值；跳变发生在边缘稳定墙（marginal stability wall，见 C02）上。在墙上两个 BPS 电荷的中心荷同相位，$\gamma=\gamma_1+\gamma_2$，跳变量由 GMN1 (2.23)（译本 p14）给出：

$$
\Delta\Omega(\gamma;u)\;=\;(-1)^{\langle\gamma_1,\gamma_2\rangle-1}\,\langle\gamma_1,\gamma_2\rangle\,\Omega(\gamma_1;u)\,\Omega(\gamma_2;u).
\tag{2.23}
$$

在带框情形（线算子 $L_\zeta$ 存在时），GMN3 把指标推广为

$$
\Omega(u,L_\zeta,\gamma)\;=\;\operatorname{Tr}_{H^{\mathrm{BPS}}_{u,L,\zeta,\gamma}}(-1)^{2J_3},
\tag{3.10}
$$

译本 p14；更精细的保护自旋特征标（PSC）见 C10。

## 3. 为什么重要

$\Omega(\gamma;u)$ 是整个 GMN 系列的**离散输入数据**：

1. 它是 KS 穿墙公式（C03）里唯一出现在指数上的量。GMN1 (2.18) 的乘积 $\prod K_\gamma^{\Omega(\gamma;u)}$ 以 $\Omega$ 为指数；没有 $\Omega$，公式只剩一个空的辛同胚。
2. 它决定 3d 超凯勒度量 $g$ 的瞬子修正。GMN1 的整个构造可以概括为：给定 $\Omega$，解一个黎曼–希尔伯特问题（C08），得到 $X_\gamma$，再由 $X_\gamma$ 读出 $g$；度量的连续性等价于 $\Omega$ 服从 KS 公式。
3. 它是 GMN1→GMN2→GMN3 三篇共同的「不变量」。GMN2 把它放进 Hitchin 系统的谱网络（C09），GMN3 把它带框化（C10），但定义与跳变规则不变。
4. 在数学侧，$\Omega$ 是 Donaldson–Thomas 型 BPS 不变量在 4d $\mathcal N=2$ 情形下的物理化身；KS 公式就是 motivic Donaldson–Thomas 不变量的穿墙公式。这一点只记线索，本卡不证（见 §8）。

## 4. 本系列里怎么用

**GMN1（定义与公理）**

- (1.1) p4：$\Omega$ 的定义；同页说明它在边缘稳定墙上跳变，并预告 KS 公式 (2.18)。
- (2.8) p10：BPS 界 $M\ge |Z_\gamma|$；BPS 态是取等号的态。
- (2.9) p10：短多重态 $[j]\otimes([1/2]+2[0])$ 的 $\Omega$ 值；超多重态 $+1$，矢量多重态 $-2$。
- (2.18) p12：$A:=\overset{\curvearrowright}{\prod}_{\gamma=n\gamma_1+m\gamma_2,\,m,n>0}K_\gamma^{\Omega(\gamma;u)}$，穿墙公式断言 $A$ 与 $u$ 无关。
- (2.19) p13：把乘积截断到 $n+m\le L$，逐阶解出 $\Omega$；这是 KS 公式作为「计算 $\Omega$ 的算法」的用法。
- (2.23) p14：墙上跳变量，见上式。
- (2.27)–(2.30) p15：加味荷 $\gamma_f$ 与质量 $m_a$ 的加细，$\Omega(\gamma,\gamma_f;u)$ 随之加细。

**GMN2（几何侧）**

- (1.6) p9：$X_\gamma$ 穿过 BPS 射线时的跳变由 $K_{\gamma_0}^{\Omega(\gamma_0;u)}$ 给出；$\Omega$ 是跳变的指数。
- (2.5)–(2.7) p16：斯托克斯因子 $S_{\vartheta_0,u_0}:=\prod_{\gamma_{\mathrm{BPS}}:\arg(-Z)=\vartheta_0}K_{\gamma_{\mathrm{BPS}}}^{\Omega}$，以及跳变条件。
- (2.10)–(2.11) p17：$S(\vartheta_-,\vartheta_+;u)=\overset{\curvearrowleft}{\prod}K_\gamma^{\Omega}$，穿墙公式即 $S(u)=S(u')$。
- (7.33) p86：在 WKB 三角剖分中，$\Omega(\gamma_{\mathrm{hyper}})=1$、$\sigma=-1$ 时 $K$ 退化为 $X^+_\gamma=X^-_\gamma(1+X^-_{\gamma_{\mathrm{hyper}}})^{\langle\gamma,\gamma_{\mathrm{hyper}}\rangle}$。

**GMN3（带框与 PSC）**

- (3.10) p14：带框指标 $\Omega(u,L_\zeta,\gamma)$，是 (1.1) 的带框类比。
- (3.12)–(3.13) p16：PSC $\Omega(u,L_\zeta,\gamma;y)=\operatorname{Tr}(-1)^{2J_3}(-y)^{2\mathcal J_3}=\operatorname{Tr}y^{2J_3}(-y)^{2I_3}$，$\mathcal J_3=J_3+I_3$；$y=-1$ 退化为 (3.10)。
- (3.20)–(3.21) p17：原味 PSC $(y-y^{-1})\Omega(u,\gamma;y)=\operatorname{Tr}(2J_3)(-1)^F(-y)^{2J_3}$；超多重态 $\Omega=1$，矢量多重态 $\Omega=y+1/y$。
- (3.48) p22：带框穿墙因子 $S_{\gamma_h}=\prod\prod\Phi((-1)^m y^m X_{\gamma_h})^{a_{m,\gamma_h}}$，$y=-1$ 时退回 KS。

## 5. 最小例子

**例：超多重态与矢量多重态的指标。** 取一个短表示 $[j]\otimes([1/2]+2[0])$，只算 $so(3)$ 部分。

超多重态（$j=0$）：$[0]\otimes([1/2]+2[0])=[1/2]+2[0]$。$[1/2]$ 有两个态 $J_3=\pm1/2$，$(-1)^{2J_3}=-1$，$(2J_3)^2=1$；$[0]$ 贡献 $0$。于是

$$
\operatorname{Tr}\big[(-1)^{2J_3}(2J_3)^2\big]=2\cdot(-1)\cdot 1=-2,
\qquad
\Omega=-\frac12\cdot(-2)=+1.
$$

矢量多重态（$j=1/2$）：$[1/2]\otimes([1/2]+2[0])=[1]+2[1/2]+[0]$。$[1]$ 的三个态 $J_3=1,0,-1$，$(-1)^{2J_3}=+1,-1,+1$，$(2J_3)^2=4,0,4$，贡献 $4-0+4=8$；两个 $[1/2]$ 各贡献 $-2$，共 $-4$；$[0]$ 贡献 $0$。于是

$$
\operatorname{Tr}\big[(-1)^{2J_3}(2J_3)^2\big]=8-4=4,
\qquad
\Omega=-\frac12\cdot 4=-2.
$$

这与 (2.9) 的 $+1/-2$ 一致。注意这里的负号不是「负的态数」，而是指标权重：矢量多重态对指标贡献 $-2$。

**例：U(1) 耦合单个电荷 $q$ 的超多重态。** 在 GMN1 §4.1（p22–24）中，BPS 谱只有 $\gamma=\pm q$ 的超多重态，$\Omega(\pm q)=1$，其余为 $0$。这个例子在 (4.4)–(4.11)（p23）里被精确解出，是后面 C05、C06 的算例基础。

## 6. 常见误解

1. **「$\Omega$ 是 BPS 态的数目。」** 不是。它是带符号的指标；矢量多重态贡献 $-2$，长表示贡献 $0$。$\Omega$ 可以是负的，也可以因为短表示配对成长表示而「凭空」抵消。
2. **「$\Omega=0$ 表示没有 BPS 态。」** 不。$\Omega=0$ 只表示该电荷上的 BPS 态在指标里抵消了；可能仍有成对的长表示，或有多个短表示以相反符号出现。
3. **「$\Omega$ 随 $u$ 连续变化。」** 不。它是分段常值函数，只在边缘稳定墙上跳变；墙上的值没有定义，只有两侧的极限。
4. **「带框指标就是原味指标。」** 不。带框情形下 BPS 界被修改为 $E+\operatorname{Re}(Z_\gamma/\zeta)\ge0$（GMN3 (3.6) p14），带框 BPS 态可以低于 $|Z_\gamma|$；带框指标还依赖线算子 $L_\zeta$ 与 $\zeta$。
5. **「$\Omega$ 的定义 (1.1) 与 PSC 的 $y=-1$  specialization 是同一个东西。」** 在超对称短表示上它们一致，但 PSC 记录自旋信息，$y=-1$ 只是它的一个 specialization；对异类 BPS 态（exotic BPS state），两者可能不同（GMN3 §3.2 p17）。

## 7. 与相邻概念的关系

- **中心荷 $Z_\gamma$（C01 的前置）**：BPS 界 $M\ge|Z_\gamma|$；$\Omega$ 只在 $M=|Z_\gamma|$ 的态上非零。
- **电荷格 $\Gamma$**：$\Omega$ 是 $\Gamma$ 上的整值函数；$\Gamma$ 带整值辛配对 $\langle\cdot,\cdot\rangle$，这个配对同时出现在 KS 因子 (2.16) 与跳变 (2.23) 里。
- **边缘稳定墙（C02）**：$\Omega$ 的跳变 locus；墙上 $\gamma=\gamma_1+\gamma_2$，$Z_{\gamma_1}/Z_{\gamma_2}\in\mathbb R_+$。
- **KS 穿墙公式（C03）**：以 $\Omega$ 为指数的有序乘积；公式的两侧是同一个 $\Omega$ 在不同腔里的值。
- **KS 因子（C04）**：$K_\gamma$ 的指数就是 $\Omega$；$\Omega$ 是「跳变的量子数」。
- **带框 BPS 态与 PSC（C10）**：$\Omega$ 的带框推广；$y=-1$ 退回本卡。
- **簇代数（C11）**：当 $\Omega(\gamma_i)>0$ 且变异保持 $\Omega$ 时，KS 因子变成簇变换；$\Omega$ 是交换矩阵 $B_{ij}=\langle\gamma_i,\gamma_j\rangle\Omega(\gamma_j)$ 的权重。

## 8. 形式化线索（只记不证）

- $\Omega$ 可以看作库仑分支 $B$ 上的**可构造函数**（constructible function），取值在 $\mathbb Z$，其跳变沿实余维 1 的墙。
- 在数学侧，$\Omega$ 对应 motivic Donaldson–Thomas 不变量 / BPS 不变量；KS 公式对应 motivic 穿墙公式。参考 Kontsevich–Soibelman 0811.2435、Joyce hep-th/0607039；本卡只记这条线索，不展开。
- $\Omega$ 的整性（$\Omega\in\mathbb Z$）在 GMN1 里是 KS 公式的推论/猜想（§2.2 p13），不是先验的。
- 与 Bridgeland 稳定性条件的关系：$\Omega$ 是稳定性条件空间上的一条「墙」的跳变；GMN1 §5.3 的 RH 问题在数学侧的原型是 Bridgeland 的 Stab 复流形。此条待核（见 §10）。

## 9. 来源（A/B/I 分级）

**A 级（原始文献，定位到式号/页码）**

- GMN1, *Four-dimensional wall-crossing via three-dimensional field theory*, arXiv:0807.4723v3：§1–§2，(1.1) p4、(2.8)–(2.9) p10、(2.16)–(2.18) p12、(2.19)–(2.21) p13、(2.23) p14、(2.27)–(2.30) p15。
- GMN2, *Wall-crossing, Hitchin systems, and the WKB approximation*, arXiv:0907.3987v2：§1–§2，(1.6) p9、(2.5)–(2.7) p16、(2.10)–(2.11) p17、(7.33) p86。
- GMN3, *Framed BPS states*, arXiv:1006.0146v2：§3.2，(3.10) p14、(3.12)–(3.13) p16、(3.20)–(3.21) p17、(3.48) p22。

**B 级（综述/讲义/nLab，仅索引级）**

- Tachikawa, *N=2 supersymmetric dynamics for pedestrians*, arXiv:1312.2684：BPS 谱与 SW 曲线的入门背景；具体页码待核。
- nLab: `BPS state`（条目级索引，未逐条核对页码；B 级只作索引用）。
- nLab: `wall crossing`（同上）。

**I 级（二手）**

- 无。本卡不引任何知乎/公众号/百科；不确定的内容写进 §10。

## 10. 待核

1. (1.1) 的 normalization 与 Cecotti–Fendley–Intriligator–Vafa（hep-th/9204102）的「新超对称指数」是否逐字一致；本卡按 GMN1 的 (1.1) 与 (2.9) 自洽计算，但未对照 CFIV 原文的符号约定。
2. $\Omega$ 的整性在 GMN1 中是「KS 公式推出」还是「独立公理」；(2.19) 附近的措辞（p13）说「逐阶解出 $\Omega$，KS 猜想整数」，需要复核这是猜想还是定理。
3. 带框指标 (3.10) 与 PSC (3.12) 在 $y=-1$ 时的符号约定；GMN3 的 (3.12) 第一个等号写作 $\operatorname{Tr}(-1)^{2J_3}(-y)^{2\mathcal J_3}$，第二个等号写作 $\operatorname{Tr}y^{2J_3}(-y)^{2I_3}$，两者相差 $(-1)^{2J_3}$ 的重新分配，需逐项核对。
4. $\Omega$ 与数学侧「BPS 不变量」的精确对应（Joyce–Song 的广义 DT 不变量）尚未逐条对照；本卡只记线索。
5. 本卡没有引用 GMN1 附录 A 的纯 $SU(2)$ 逐项验证；若要把「$\Omega$ 的整性」写成例子，应补附录 A（p49–51）的核对。

## 11. 变更记录

- 2026-11-28，v0.1：初稿。定义、短多重态算例、跨三篇的用法、五个常见误解、来源分级与待核。状态 `draft`，待复核。
