---
id: C05
zh: BPS 瞬子与 4d→3d 约化
en: BPS instantons and 4d→3d reduction
aliases: [绕 S¹ 的 BPS 粒子, 3d 瞬子, 4d/3d 约化]
layer: L1A
prereqs: [C01]
sources:
  - GMN1 §1、§2.3–§2.4、§4.1（约化与 U(1) 算例）
  - GMN2 §1.2（3d sigma 模型与 D1–D3）
  - GMN3 §6.1（线算子绕 S¹）
status: draft
review: 待复核
glossary_refs: [BPS instanton, 3d sigma model, Coulomb branch, hyperkähler]
symbols_refs: [R, Z_γ, g^sf, M]
updated: 2026-11-28
---

# C05 BPS 瞬子与 4d→3d 约化

## 1. 一句话

把 4d $\mathcal N=2$ 理论放到 $\mathbb R^3\times S^1$（半径 $R$），4d 的 BPS 粒子绕 $S^1$ 缠绕一次，在 3d 低能有效理论里就是一个作用量为 $2\pi R|Z_\gamma|$ 的「BPS 瞬子」；它的指数权重 $e^{-2\pi R|Z_\gamma|}$ 是 3d 超凯勒度量的瞬子修正。

## 2. 是什么（定义）

**约化。** 取 4d $\mathcal N=2$ 理论，紧化一个空间方向为圆 $S^1$，半径 $R$。在能标 $\ll 1/R$ 下，得到 3d $\mathcal N=4$ 的非线性 sigma 模型，靶空间是 4d 理论的库仑分支 $\mathcal M$（复维数 $r$）。$\mathcal M$ 是超凯勒流形，带一族复结构 $J(\zeta)$（C07）。

**BPS 粒子 → BPS 瞬子。** 4d 中一个电荷 $\gamma$、质量 $M_\gamma\ge|Z_\gamma|$ 的粒子，沿 $S^1$ 缠绕一次，在 3d 中看起来是一个瞬子（局域在 3d 时空中的组态），作用量

$$
S_{\mathrm{inst}}=2\pi R\,M_\gamma\;\ge\;2\pi R\,|Z_\gamma|.
$$

BPS 粒子取等号 $M_\gamma=|Z_\gamma|$，所以 BPS 瞬子的权重是

$$
e^{-S_{\mathrm{inst}}}=e^{-2\pi R|Z_\gamma|}.
$$

GMN1 §1（p5–6）把这个图像作为全文的出发点：4d 的 BPS 谱在 3d 里变成瞬子修正，瞬子修正的和给出 3d 度量；而 4d 的穿墙公式正是这个和的自洽性条件。

**3d 理论的数据。** GMN1 §2.3（p15–16）给出：

- 3d 有效理论在 $R\gg1/\Lambda$ 时由 4d 的库仑分支数据决定；$\mu\ll\Lambda,1/R$。
- 电磁 Wilson 线：$\theta_e^I=\oint_{S^1}A_4^I dx_4$，$\theta_{m,I}=\oint_{S^1}(A_{D,4})_I dx_4$（(2.31)–(2.32)，p16）。
- $\mathcal M$ 是 $B$ 上的 $2r$-环面丛；$N=4$ 超对称强制它是超凯勒的。
- $R\to\infty$ 时读出 4d 的 BPS 谱；$R\to0$ 时纯 $SU(2)$ 极限是 Atiyah–Hitchin 流形。

**GMN2 的公理版。** GMN2 §1.2（p8–9）把同一件事写成 D1–D3：

- D1：电荷格局部系统 $\hat\Gamma\to B$，带整值反对称配对；$\Gamma=\hat\Gamma/\text{根}$，$\dim B=\operatorname{rank}\Gamma$。
- D2：$Z\in\operatorname{Hom}(\hat\Gamma,\mathbb C)$，$\langle dZ,dZ\rangle=0$。
- D3：分段常值 $\Omega:\hat\Gamma\to\mathbb Z$，满足 KS 穿墙公式。

3d 度量的 semiflat 极限是 (1.5)（p8）：

$$
X^{\mathrm{sf}}_\gamma=\exp\bigl(\pi R\zeta^{-1}Z_\gamma+i\theta_\gamma+\pi R\zeta\bar Z_\gamma\bigr).
$$

这个式子把「绕 $S^1$ 的动量/ winding」写成 $\zeta$ 的指数：$\zeta^{-1}$ 项是 4d 的 BPS 粒子，$\zeta$ 项是反粒子。

## 3. 为什么重要

1. **它解释了「为什么 3d 度量会修正」。** 4d 的 BPS 粒子在 3d 里是瞬子，瞬子有 $e^{-2\pi R|Z|}$ 的权重；把这些瞬子加起来，就得到 3d 的超凯勒度量。没有这个约化，GMN1 的整套构造就没有物理来源。
2. **它把 $\Omega$ 变成度量的输入。** 瞬子修正的系数是 $\Omega(\gamma;u)$；不同的 $\Omega$ 给出不同的度量。KS 公式是「这些系数在穿墙时重排，但度量不变」的精确表达。
3. **它给出 $R$ 的两个极限。** $R\to\infty$：瞬子指数小，度量接近 $g^{\mathrm{sf}}$，可以微扰展开；$R\to0$：瞬子不可忽略，度量是强量子修正的（纯 $SU(2)$ 极限是 Atiyah–Hitchin）。GMN1 的 RH 问题只在 $R$ 大时可迭代（C08）。
4. **它是 GMN3 带框构造的几何背景。** GMN3 §6.1（p54）把线算子 $L_\zeta$ 也绕 $S^1$，其期望值 $\langle L_\zeta\rangle$ 是 3d 理论的 Wilson 线；$R\to\infty$ 时它投影到带框 BPS 态。

## 4. 本系列里怎么用

**GMN1**

- §1 p5–6：4d BPS 粒子 → 3d BPS 瞬子；瞬子修正的和；穿墙公式作为自洽性；扭量思路。
- §2.3 p15–16：(2.31)–(2.32) 电磁 Wilson 线；$\mathcal M$ 的环面丛结构；$R\to\infty$/$R\to0$ 两个极限。
- §2.4 p17：(2.35) $g^{\mathrm{sf}}=R(\operatorname{Im}\tau)|da|^2+\frac{1}{4\pi^2R}(\operatorname{Im}\tau)^{-1}|dz|^2$；$g^{\mathrm{sf}}$ 是瞬子修正的「零阶」。
- §4.1 p22–24：$U(1)$ + 电荷 $q$ 超多重态的精确解；(4.4)–(4.7) 的 $V$ 分解为 $V^{\mathrm{sf}}+V^{\mathrm{inst}}$；(4.11) $\tau=\frac{q^2}{2\pi i}\log(a/\Lambda)$。
- §4.4 p26：(4.33) 积分方程；$X_m$ 的瞬子修正由 $X_e$ 的幂给出。

**GMN2**

- §1.2 p8–9：D1–D3；$X^{\mathrm{sf}}$ (1.5) p8；3d sigma 模型靶空间 $\mathcal M$。
- §13.5 p150：(13.37) $X^\vartheta_\gamma=X^{\mathrm{sf}}_\gamma(1+O(e^{-cR}))$；$c$ 猜为 $\pi\min_\gamma|Z_\gamma|$。
- §13.7 p151：(13.43) $\omega_+=-2\pi R\langle dZ,d\theta\rangle+\omega_+^{\mathrm{horizontal}}$；$R$ 的标度。

**GMN3**

- §6.1 p54：(6.3) $\langle L_\zeta\rangle=\sum_\gamma\Omega(L_\zeta,\gamma)Y_\gamma$；(6.4) 迹公式；(6.8) $Y'_\gamma\sim Y^{\mathrm{sf}}_\gamma=\exp(\pi RZ_\gamma/\zeta+i\tilde\theta_\gamma+\pi R\zeta\bar Z_\gamma)$。
- §6.1 p55：$R\to\infty$ 时 $Y'_\gamma$ 的指数形式；$\mathcal M$ 的覆盖 $M_{\mathrm{mx}}\to M_L\to M$。

## 5. 最小例子

**例：$U(1)$ + 电荷 $q$ 超多重态。** GMN1 §4.1（p22–24）给出精确的 Gibbons–Hawking 型度量：

$$
g=V(\vec x)^{-1}\Bigl(\frac{d\theta_m}{2\pi}+A\Bigr)^2+V(\vec x)\,d\vec x^2,
\tag{4.2}
$$

其中

$$
V(\vec x)=\frac{q^2R}{4\pi}\sum_{n\in\mathbb Z}\Bigl[\frac{1}{\sqrt{q^2R^2|a|^2+(q\theta_e/2\pi+n)^2}}-\kappa_n\Bigr],
\tag{4.4}
$$

$\kappa_n$ 是使和收敛的减除项。对 $n$ 做 Poisson 重求和，得到

$$
V=V^{\mathrm{sf}}+V^{\mathrm{inst}},
\qquad
V^{\mathrm{sf}}=-\frac{q^2R}{4\pi}\Bigl(\log\frac{a}{\Lambda}+\log\frac{\bar a}{\bar\Lambda}\Bigr),
\tag{4.6}
$$

$$
V^{\mathrm{inst}}=\frac{q^2R}{2\pi}\sum_{n\ne0}e^{inq\theta_e}K_0(2\pi R|nqa|).
\tag{4.7}
$$

（均见 p23。）$K_0$ 的渐近 $K_0(x)\sim\sqrt{\pi/2x}\,e^{-x}$ 表明 $n\ne0$ 项正是 $e^{-2\pi R|nqa|}$，即电荷 $nq$ 的 BPS 粒子绕 $S^1$ 的瞬子修正；$|Z_{nq}|=|nqa|$。这精确对应 §2 的 $e^{-2\pi R|Z_\gamma|}$。

这个例子还说明：$V^{\mathrm{sf}}$ 是对数增长的（不是全局定义良好的），瞬子项 $V^{\mathrm{inst}}$ 把它光滑化；在 $a=0$ 处，$q=1$ 时奇点被完全光滑化，$q>1$ 时剩 $A_{q-1}$ 型奇点（p23–24）。

## 6. 常见误解

1. **「BPS 瞬子就是 4d 杨–米尔斯瞬子。」** 不。这里的「瞬子」是 3d 的局域组态，来自 4d 的 BPS 粒子绕 $S^1$ 缠绕；它不是 4d 的 BPST 瞬子，也没有 $\frac{8\pi^2}{g^2}$ 的作用量。
2. **「3d 理论就是 4d 的朴素 dimensional reduction。」** 不。朴素 reduction 只给 $g^{\mathrm{sf}}$；真正的 3d 度量含瞬子修正，$R\to0$ 时与朴素 reduction 完全不同（纯 $SU(2)$ 极限是 Atiyah–Hitchin，不是平坦环面）。
3. **「瞬子修正是 $e^{-2\pi R M}$，$M$ 是质量。」** 只有 BPS 态才取 $M=|Z_\gamma|$；非 BPS 态的权重是 $e^{-2\pi R M}$，被 $e^{-2\pi R|Z_\gamma|}$ 压低。GMN1 的和只对 BPS 态取，因为只有它们给出幂次受控的修正。
4. **「$R\to\infty$ 和 $R\to0$ 的展开是同一个。」** 不。$R\to\infty$ 时 $e^{-2\pi R|Z|}$ 小，可以逐阶展开；$R\to0$ 时所有瞬子都重要，必须用非微扰的方法（Hitchin 构造/RH 问题）。
5. **「3d 理论是 $\mathcal N=2$。」** 不。4d $\mathcal N=2$ 约化到 3d 给 $\mathcal N=4$；$\mathcal N=4$ 的超对称强制靶空间超凯勒，这是 GMN1 能用 HK 几何的前提。

## 7. 与相邻概念的关系

- **BPS 简并度（C01）**：瞬子修正的系数是 $\Omega(\gamma)$；不同的 $\Omega$ 给出不同的瞬子谱。
- **半平坦度量（C06）**：$g^{\mathrm{sf}}$ 是 $R\to\infty$ 的零阶；本卡的瞬子修正是 $g^{\mathrm{sf}}\to g$ 的修正。
- **超凯勒流形与扭量构造（C07）**：3d 靶空间 $\mathcal M$ 是 HK；瞬子修正保 HK。
- **黎曼–希尔伯特问题（C08）**：把所有瞬子加起来等价于解 RH 问题；RH 问题的解 $X_\gamma$ 就是瞬子和的生成函数。
- **KS 穿墙公式（C03）**：瞬子和的穿墙自洽性就是 KS 公式。
- **带框 BPS 态（C10）**：GMN3 的线算子也绕 $S^1$，其期望值是 3d 的 Wilson 线。

## 8. 形式化线索（只记不证）

- 3d $\mathcal N=4$ sigma 模型的靶空间是 HK 流形；超对称要求度量满足 HK 条件，瞬子修正自动保 HK。
- 「BPS 瞬子」可以看成 3d 中的 BPS 组态，其模空间是某个 moduli space of solutions；GMN1 没有直接构造这个模空间，而是用 4d 谱/KS 公式绕过它。
- 在数学侧，这和「Hitchin 系统的辛几何」「BPS 态的可构造层」有关；本卡只记线索。
- $R\to0$ 的 Atiyah–Hitchin 极限是 4d 纯 $SU(2)$ 的 Seiberg–Witten 曲线在强耦合点的几何；这是一个独立的几何对象，不是本卡的重点。

## 9. 来源（A/B/I 分级）

**A 级**

- GMN1, arXiv:0807.4723v3：§1 p5–6；§2.3 p15–16（(2.31)–(2.32)）；§2.4 p17（(2.35)）；§4.1 p22–24（(4.2)–(4.11)）；§4.4 p26（(4.33)）。
- GMN2, arXiv:0907.3987v2：§1.2 p8–9（D1–D3、(1.5)）；§13.5 p150（(13.37)–(13.38)）；§13.7 p151（(13.43)）。
- GMN3, arXiv:1006.0146v2：§6.1 p54–55（(6.3)–(6.8)）。

**B 级**

- Tachikawa, arXiv:1312.2684：$\mathcal N=2$ 理论在 $S^1$ 上的约化与 Coulomb 分支；具体页码待核。
- nLab: `BPS state`、`hyperkähler manifold`（条目级索引；未逐条核对）。

**I 级**

- 无。

## 10. 待核

1. 瞬子作用量的 normalization：本卡写 $2\pi R|Z_\gamma|$，与 GMN1 (4.7) 的 $e^{-2\pi R|nqa|}$ 一致；但 GMN1 正文有时写 $R|Z_\gamma|$（省略 $2\pi$），需要统一。GMN2 (1.5) 的指数是 $\pi R\zeta^{-1}Z_\gamma$，与 $2\pi R$ 的约定差一个 $2$；这可能是 $\zeta$ 的归一化不同。
2. 3d 理论的规范群/味对称性：GMN1 §2.3 只说 $\mathcal M$ 是 $B$ 上的环面丛，没有逐条写出 3d 规范场的内容；本卡按「3d $\mathcal N=4$ sigma 模型」写，未核对 3d 规范群的全局结构。
3. $R\to0$ 极限：纯 $SU(2)$ 给 Atiyah–Hitchin，但带味的情形 $R\to0$ 是什么，GMN1 没有展开；本卡只写了纯 $SU(2)$。
4. (4.4) 的减除项 $\kappa_n$ 的具体形式：GMN1 只说「使和收敛」，没有给显式；本卡按「Poisson 重求和后有限」写，未逐项核对。
5. 「BPS 瞬子」这个词在 GMN1 与 GMN3 中的用法是否完全一致：GMN3 的带框瞬子还带线算子，可能不是同一个模空间；本卡按「绕 $S^1$ 的 BPS 组态」统一，待核。

## 11. 变更记录

- 2026-11-28，v0.1：初稿。约化图像、作用量、$U(1)$ 算例、五个误解、跨三篇用法、来源与待核。状态 `draft`。
