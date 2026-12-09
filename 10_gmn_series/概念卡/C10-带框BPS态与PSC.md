---
id: C10
zh: 带框 BPS 态与 PSC
en: framed BPS states and protected spin character
aliases: [framed BPS, 带框 BPS 指标, PSC, 保护自旋特征标]
layer: L1A
prereqs: [C01, C02, C03]
sources:
  - GMN3 §3（带框 BPS、PSC、halo、带框穿墙）
  - GMN3 §6.1、§10（迹公式与算例）
  - GMN2 §1.2、§2.2（线算子与 X_γ）
status: draft
review: 待复核
glossary_refs: [framed BPS state, protected spin character, line operator, halo, exotic BPS state]
symbols_refs: [L_ζ, Ω(u,L_ζ,γ;y), J_3, I_3, 𝒥_3]
updated: 2026-11-28
---

# C10 带框 BPS 态与 PSC

## 1. 一句话

在一条线算子 $L_\zeta$ 存在时，BPS 界被修改为 $E+\operatorname{Re}(Z_\gamma/\zeta)\ge0$；取等号的态叫带框 BPS 态，它们的指标（带自旋信息）叫保护自旋特征标 PSC，$y=-1$ 退回普通的带框 BPS 指标。

## 2. 是什么（定义）

**带框 BPS 界。** 取 4d $\mathcal N=2$ 理论，加一条沿时间方向的线算子 $L_\zeta$（$\zeta\in\mathbb C^*$ 是 R-对称性/相位参数）。带框 BPS 态的能量满足

$$
E+\operatorname{Re}\Bigl(\frac{Z_\gamma}{\zeta}\Bigr)\;\ge\;0,
\tag{3.6}
$$

GMN3 译本 p14；取等号的态是带框 BPS 态。普通 BPS 界是 $E\ge|Z_\gamma|$；带框界把 $|Z_\gamma|$ 换成了 $-\operatorname{Re}(Z_\gamma/\zeta)$，所以带框 BPS 态可以低于 $|Z_\gamma|$。

**带框指标。** 固定真空 $u$、线算子 $L_\zeta$、电荷 $\gamma$，定义

$$
\Omega(u,L_\zeta,\gamma)=\operatorname{Tr}_{H^{\mathrm{BPS}}_{u,L,\zeta,\gamma}}(-1)^{2J_3},
\tag{3.10}
$$

p14。这是 C01 的 $\Omega$ 的带框版本。

**PSC。** 更精细的指标记录自旋：

$$
\Omega(u,L_\zeta,\gamma;y)
=\operatorname{Tr}_{H^{\mathrm{BPS}}}\bigl[(-1)^{2J_3}(-y)^{2\mathcal J_3}\bigr]
=\operatorname{Tr}\bigl[y^{2J_3}(-y)^{2I_3}\bigr],
\tag{3.12}
$$

其中

$$
\mathcal J_3:=J_3+I_3,
\tag{3.13}
$$

$J_3$ 是空间转动 $so(3)$ 的生成元，$I_3$ 是 $su(2)_R$ 的生成元。两个等号用到了 $(-1)^{2J_3}(-y)^{2J_3}=y^{2J_3}$（因为 $(-1)^{2J_3}=(-1)^{2J_3}$，$(-y)^{2J_3}=(-1)^{2J_3}y^{2J_3}$，相乘得 $y^{2J_3}$）。均见 p16。

**原味 PSC。** 对原味 BPS 态（vanilla，没有线算子），PSC 是

$$
(y-y^{-1})\,\Omega(u,\gamma;y)
:=\operatorname{Tr}(2J_3)(-1)^F(-y)^{2J_3},
\tag{3.20}
$$

等价地

$$
\Omega(u,\gamma;y)=\operatorname{Tr}_{h_s}\bigl[y^{2J_3}(-y)^{2I_3}\bigr],
\tag{3.21}
$$

p17。这里 $h_s$ 是短表示。对超多重态 $h_s=(0;0)$，$\Omega=1$；对矢量多重态 $h_s=(1/2;0)$，$\Omega=y+1/y$。

**带框墙与 halo。** 带框 BPS 态的墙是

$$
\widehat{\mathcal W}(\gamma)=\{(u,\zeta):Z_\gamma(u)/\zeta\in\mathbb R_-\}\subset\widehat B\times\widehat{\mathbb C}^*,
\tag{3.9}
$$

p14（注意：这是复余维 1 的 BPS 墙，不是 C02 的边缘稳定墙）。跨墙时，带框 BPS 态可以捕获「halo」：线上束缚的激发，其能量与半径是

$$
E_{\mathrm{halo}}=|Z_{\gamma_h}(u(r))|(1+\cos(\alpha_h-\alpha_\zeta))
-\operatorname{Re}\bigl(Z_{\gamma_h}(u)/\zeta\bigr),
\tag{3.22}
$$

$$
r_{\mathrm{halo}}=\frac{\langle\gamma_h,\gamma_c\rangle}
{2\operatorname{Im}(Z_{\gamma_h}(u)/\zeta)},
\tag{3.23}
$$

p18。$J_{\gamma_c,\gamma_h}=\frac12(|\langle\gamma_c,\gamma_h\rangle|-1)$，表示维数 $|\langle\gamma_c,\gamma_h\rangle|$。halo 谱是带框穿墙因子的指数 $a_{m,\gamma_h}$。

**带框穿墙。** 生成函数

$$
F(u,L,\zeta,\{X_\gamma\};y):=\sum_\gamma\Omega(u,L,\zeta,\gamma;y)X_\gamma,
\tag{3.26}
$$

p19；跨墙时

$$
F^+(X_\gamma)=S_{\gamma_h}F^-(X_\gamma)S_{\gamma_h}^{-1},
\tag{3.47}
$$

$$
S_{\gamma_h}=\prod_{\gamma_h}\prod_{m=-M}^{M}
\Phi\bigl((-1)^m y^m X_{\gamma_h}\bigr)^{a_{m,\gamma_h}},
\tag{3.48}
$$

p22；$\Phi(X)=\prod_{k\ge1}(1+y^{2k-1}X)^{-1}$（(3.46) p22）。$y=-1$ 时退回 C03 的 KS 公式 (2.18)。

## 3. 为什么重要

1. **它把「线算子」变成可观测量。** 在 4d $\mathcal N=2$ 中，线算子（Wilson/'t Hooft 线）的期望值 $\langle L_\zeta\rangle$ 是 BPS 谱的生成函数；带框 BPS 态就是这个生成函数的系数。
2. **它给出 PSC，比 $\Omega$ 更细。** $\Omega$ 只数 BPS 态；PSC 还记录自旋 $J_3$ 与 $I_3$，因此能区分超多重态、矢量多重态、异类 BPS 态。$y=-1$ 退回 $\Omega$，$y=1$ 给出「原味」特征标。
3. **它是 GMN3 的主结果。** GMN3 的第一/第二主结果就是 $\langle L_\zeta\rangle=\sum\Omega Y_\gamma$（(6.3) p54）与生成函数 $F=\sum\Omega X_\gamma$（(3.38) p21）；带框穿墙 (3.48) 是第三主结果。
4. **它是簇代数/叶层的物理来源。** GMN3 §5 的簇代数、§9.4 的叶层，都是带框 BPS 态的几何翻译；PSC 的 $y$ 变形就是量子化参数。

## 4. 本系列里怎么用

**GMN3**

- (3.6) p14：带框 BPS 界；取等号定义带框 BPS 态。
- (3.7) p14：$H^{\mathrm{BPS}}_{u,L,\zeta}=\oplus_\gamma H^{\mathrm{BPS}}_{u,L,\zeta,\gamma}$ 的电荷分级。
- (3.9) p14：带框墙 $\widehat{\mathcal W}(\gamma)$。
- (3.10) p14：带框指标 $\Omega(u,L_\zeta,\gamma)$。
- (3.12)–(3.13) p16：PSC 的定义；$\mathcal J_3=J_3+I_3$。
- (3.14)–(3.18) p16：原味 PSC 的迹；(3.19)–(3.21) p17：短表示上的值；超多重态 $\Omega=1$、矢量 $\Omega=y+1/y$。
- (3.22)–(3.23) p18：halo 能量与半径。
- (3.24) p19：$\Omega(u,\gamma_h;-z)=\sum a_{m,\gamma_h}z^m$；halo 谱的系数。
- (3.26)–(3.29) p19–20：生成函数与跨墙因子。
- (3.32)–(3.36) p20–21：扭乘法、$K_{\gamma_h}$；$y=-1$ 退回 KS。
- (3.43)–(3.48) p22：$\Phi_n$、$S_{\gamma_h}$、量子双对数。
- (3.50)–(3.55) p23：路径有序乘积、motivic 形式。
- (6.3)–(6.8) p54–55：$\langle L_\zeta\rangle=\sum\Omega Y_\gamma$；迹公式；$Y^{\mathrm{sf}}$ 的指数形式。
- (10.33) p91：$\langle L_*\rangle'=1/\sqrt{XY}+\sqrt{Y/X}+\sqrt{XY}$；三个带框 BPS 态。
- (10.44) p94：$N_f=4$ 的七项式，支持 7 个 BPS 态。

**GMN2**

- §1.2 p9：$X^{\mathrm{RH}}$ 是线算子的期望值；$X_\gamma$ 是 3d 的 Wilson 线。
- §2.2 p15：$X_\gamma$ 是 HK 流形上的全纯达布坐标；线算子的期望值满足与 $X_\gamma$ 相同的公理。

**GMN1**

- (1.1) p4：$\Omega$ 的定义；带框版本 (3.10) 是它的推广。
- (2.18) p12：KS 公式；$y=-1$ 的带框公式退回它。

## 5. 最小例子

**例：超多重态与矢量多重态的 PSC。** 取短表示 $h_s$。超多重态 $h_s=(0;0)$：

$$
\Omega(u,\gamma;y)=\operatorname{Tr}_{(0;0)}\bigl[y^{2J_3}(-y)^{2I_3}\bigr]=1.
$$

矢量多重态 $h_s=(1/2;0)$：$J_3=\pm1/2$，$I_3=0$，所以

$$
\Omega(u,\gamma;y)=y^{1}+y^{-1}=y+y^{-1}.
$$

这两个值与 (3.21) p17 一致；$y=-1$ 时分别给 $1$ 与 $-2$，正好是 C01 的 $\Omega$ 值。这个例子说明 PSC 是 $\Omega$ 的「自旋分辨」版本。

**例：$N_f=4$ 的三个带框态。** GMN3 (10.33) p91：

$$
\langle L_*\rangle'=\frac{1}{\sqrt{XY}}+\sqrt{\frac{Y}{X}}+\sqrt{XY}.
$$

三项对应三个带框 BPS 态：$\pm1$ 电荷项与一个不带电的 $\sqrt{X/Y}$ 项；磁荷由边 $X/Y$ 的缠绕差给出。这个例子说明：带框 BPS 态不一定是「一个粒子」，可以是线上的不同激发；PSC 的 $y$ 依赖把这些激发组织成一个生成函数。

## 6. 常见误解

1. **「带框 BPS 态就是普通 BPS 态。」** 不。带框界 (3.6) 是 $E+\operatorname{Re}(Z_\gamma/\zeta)\ge0$，不是 $E\ge|Z_\gamma|$；带框态可以低于 $|Z_\gamma|$，且依赖 $L_\zeta$ 与 $\zeta$。
2. **「PSC 就是 $\Omega$。」** 不。PSC 记录 $J_3$ 与 $I_3$；$y=-1$ 才退回 $\Omega$。对异类 BPS 态（$h_s$ 含 $su(2)_R$ 非平凡表示），两者可能不同。
3. **「$y=1$ 与 $y=-1$ 是同一个。」** 不。$y=1$ 给「原味」特征标（(3.30) p20），$y=-1$ 给指标；两者相差 $(-1)^{2J_3}$ 的权重。
4. **「halo 是普通束缚态。」** 不。halo 是带框态在线上捕获的激发；它的能量/半径 (3.22)–(3.23) 依赖线算子与 $\zeta$，不是普通的兩粒子束缚态。
5. **「带框墙就是边缘稳定墙。」** 不。带框墙 $\widehat{\mathcal W}(\gamma)$ 是 $B\times\mathbb C^*$ 中的复余维 1 locus（(3.9) p14）；边缘稳定墙是 $B$ 中的实余维 1 locus（C02）。两者是不同空间里的不同对象。
6. **「线算子只能是 Wilson 线。」** 不。GMN3 的线算子可以是 Wilson/'t Hooft/'t Hooft–Wilson 线；不同的线算子给出不同的带框谱。GMN2 的 $X_\gamma$ 对应一类特殊的线算子。

## 7. 与相邻概念的关系

- **BPS 简并度（C01）**：$\Omega$ 是 PSC 的 $y=-1$ 特化；带框指标 (3.10) 是 $\Omega$ 的带框版本。
- **边缘稳定墙（C02）**：带框墙是它的「带框类比」，但在不同的空间里；不要混淆。
- **KS 穿墙公式（C03）**：$y=-1$ 时带框公式 (3.48) 退回 KS；一般 $y$ 时是「量子化 KS」。
- **KS 因子（C04）**：$K_{\gamma_h}$ (3.36) 是 $K_\gamma$ 的量子化；作用在非交换环上。
- **簇代数（C11）**：带框谱的生成函数满足簇变换；GMN3 §5 的簇代数性质就是带框谱的组合骨架。
- **叶层（C12）**：叶层是带框 BPS 态的几何对应；GMN3 §9.4 的猜想「叶层 ↔ 单线算子」就是「几何对象 ↔ 带框谱」。
- **TBA/tt*（C08）**：带框谱的迹公式 (6.4) p54 是 TBA 的带框版本。

## 8. 形式化线索（只记不证）

- 线算子 $L_\zeta$ 可以看成 4d 理论的一个对象（Wilson/'t Hooft 线的边界条件）；带框 BPS 态是「在 $L_\zeta$ 存在时的 BPS 谱」，可以组织成一个分次向量空间。
- PSC 是这个分次向量空间上的一个特征标（character）；$y$ 是形式变量，$y=-1$ 是指标。
- 带框穿墙公式 (3.48) 是量子环面自同构的乘积；$\Phi$ 是量子双对数，$S_{\gamma_h}$ 是「量子 KS 因子」。
- 形式化时要注意：带框谱的生成函数 $F$ 不是普通的幂级数，而是非交换环里的元素；$X_\gamma X_{\gamma'}=y^{\langle\gamma,\gamma'\rangle}X_{\gamma+\gamma'}$（(3.37) p21）。

## 9. 来源（A/B/I 分级）

**A 级**

- GMN3, arXiv:1006.0146v2：§3.2 p14（(3.6)–(3.10)）；§3.3 p16–18（(3.11)–(3.23)）；§3.4 p19–23（(3.26)–(3.55)）；§6.1 p54–55（(6.3)–(6.8)）；§10 p91（(10.33)）、p94（(10.44)）。
- GMN2, arXiv:0907.3987v2：§1.2 p9；§2.2 p15。
- GMN1, arXiv:0807.4723v3：(1.1) p4；(2.18) p12。

**B 级**

- Tachikawa, arXiv:1312.2684：线算子与带框 BPS 态的入门；具体页码待核。
- nLab: `BPS state`、`line operator`（条目级索引；未逐条核对）。

**I 级**

- 无。

## 10. 待核

1. (3.12) 的两个等号：本卡按「$(-1)^{2J_3}(-y)^{2\mathcal J_3}=y^{2J_3}(-y)^{2I_3}$」写；这需要 $(-1)^{2J_3}(-y)^{2J_3}=y^{2J_3}$，即 $(-1)^{2J_3}(-1)^{2J_3}=1$，成立。但原文的第二个等号可能还有 $(-1)^F$ 的因子；需要逐字核对。
2. (3.20)–(3.21) 的 $y-y^{-1}$ 因子：本卡按原文写；它与 (3.14) 的 $\operatorname{Tr}(2J_3)(-1)^{2J_3}(-y)^{2J_3}$ 的关系需要逐项验证。
3. 异类 BPS 态（exotic）的定义：GMN3 p17 说 $h_s$ 含 $su(2)_R$ 非平凡表示；本卡按这个写，但没有给出具体例子。
4. (10.33) 的 $L_*$ 是哪个线算子/哪个理论：本卡只写「$N_f=4$ 的三个带框态」，没有核对 $L_*$ 的精确构造；需要回到 GMN3 §10 的上下文。
5. 带框谱的「线算子足够多」缺口（GMN3 p55）：本卡按原文引用，但没有说明这个缺口对 (6.3) 的证明影响多大；这是 GMN3 自陈的主要未完成部分。
6. PSC 的 $y$ 与 GMN2 的 $\zeta$ 是否有关：本卡把 $y$ 当作独立形式变量；GMN3 的 $y$ 是 R-对称性参数，与 $\zeta$ 不同。需要确认两者没有隐含的等同。

## 11. 变更记录

- 2026-11-28，v0.1：初稿。带框界、带框指标、PSC、halo、带框穿墙、两个例子、六个误解、跨三篇用法、来源与待核。状态 `draft`。
