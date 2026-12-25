---
id: C09
title: "非分歧类域论：理想类群与角色局部系统的对偶"
type: "结果"
sources:
  - "PDF pp.61–65，(5.9)–(5.15)，定理 2/(5.27)、(5.32)"
  - "PDF p.62，Remark 21"
related: [C02, C06, C10, C14, C19, C57]
status: "已核为经典类域论核心；终稿对齐：旧注 T2 已重写、T4 整群/完备化表述未决未改（只关旧注）；Artin–Verdier 无向扭曲说明已吸收 R1 C09"
---

# C09｜非分歧类域论：理想类群与角色局部系统的对偶

## 一句话

非分歧类域论把算术的 Galois 群与理想类群对起来：$\mathcal C\ell(F)\simeq\operatorname{Gal}(F^{\mathrm{ur,ab}}/F)$；取 $\mathbb C^\times$ 值角色后，理想类群的 Pontryagin 对偶就是 $\operatorname{Loc}_1(\operatorname{Spec}\mathcal O_F)$，函数域版本即 $(\operatorname{Pic}(C))^\vee\simeq\operatorname{Loc}_1(C)$。

## 精确内容

- 数域 $F$：$\mathcal C\ell(F)=\operatorname{Pic}(\operatorname{Spec}\mathcal O_F)$ 是分式理想模主理想的有限交换群（(5.1)–(5.2)）。对素点处无分歧即 $\mathcal O_E\otimes_{\mathcal O_F}\mathcal O_F/\mathfrak p$ 为域的乘积（无幂零）(5.7)。Hilbert 类域是最大处处非分歧 Abel 扩张，非分歧 CFT 说
  $$\mathcal C\ell(F)\simeq\operatorname{Gal}(F^{\mathrm{ur,ab}}/F).\qquad (5.9)$$
  从而 $\operatorname{Loc}_{G_m}(\mathcal O_F)=\operatorname{Hom}(\operatorname{Gal}(F^{\mathrm{ur}}/F),\mathbb C^\times)=\mathcal C\ell(F)^\vee$（(5.10)–(5.15)）。
- 函数域 $C/\mathbb F_q$：定理 2（p.65）说自然映射 $\operatorname{Pic}(C)\to\pi_1^{\mathrm{et,ab}}(C)$ 在投射有限完备化上是同构；等价地 $\operatorname{Pic}\simeq W_C^{\mathrm{ur,ab}}$ 保持度数映射与每一点 $x\in C(k)$ 给出的截面（(5.27)）。因为取角色看不出是否已 Abel 化，
  $$\operatorname{Hom}(\operatorname{Pic}(C),\mathbb C^\times)\simeq\operatorname{Hom}(W_C^{\mathrm{ur}},\mathbb C^\times)\simeq\operatorname{Loc}_1(C),\qquad (5.28)\text{–}(5.32).$$
- 交换情形于是有 Fourier 型等价 $\mathbb C[\mathcal C\ell(F)]\simeq\mathbb C[\operatorname{Loc}_1(\operatorname{Spec}\mathcal O_F)]$（(5.16)）；函数域是用 $\mathbb Z$ 的度数替换 $\widehat{\mathbb Z}$、并在 $\operatorname{Pic}$ 与 Weil 群的 Abel 化之间对齐。
- **无向/ Tate 扭曲提醒**（R1 C09 吸收）：$\operatorname{Spec}\mathcal O_F$ 像的“Poincaré 对偶”是无向版本，对偶化对象不是常值 $\mathbb Z$ 而是 Tate 扭 $\mathbb Z(1)=\varprojlim\mu_n$；这解释 Chern 类/高斯定律中的 $2\pi i$ 因子（p.63–64 Remark22）。Artin–Verdier 对偶的建立依赖类域论，不能把它当证明 CFT 的反向工具（Remark21）。Hilbert 类域是最大处处非分歧 Abel 扩张（在无穷处不得有复化）；$F=\mathbb Q$ 时 $\mathcal C\ell=1$ 两侧平凡。

## 为何重要

它给第1章的 $\mathcal A\leftrightarrow\mathcal B$ 一个真正被证明的交换算术实例：A 侧理想类群上的函数，B 侧其角色/秩 1 局部系统；同时“Hilbert 类域”对应交换覆盖，预示非交换时要用主丛模空间替换 Pic（C19）。

## 前置

理想类群、局部域的基本概念；Galois 群/étale 基本群；Pontryagin 对偶 C06。

## 常见混淆

- **把 $\operatorname{Loc}_{G_m}(\mathcal O_F)$ 当成真正的点集。** 作者在 p.63 提醒这是未定向对偶对象/角色，而不是一个几何空间的 $\operatorname{Hom}(\mathbb Z,\cdot)$ 那么直白；Artin–Verdier 对偶的类比也不能反过来当作证明。
- **忘掉完备化。** $\operatorname{Pic}(C)$ 有 $\mathbb Z$ 分次，$\pi_1^{\mathrm{et}}$ 取值于 $\widehat{\mathbb Z}$；严格陈述需在 profinite 层面对齐，不能把两者当离散群逐点同构。
- **把“非分歧”推广到所有素点。** 数域有 ℓ 进/Galois 的分解群与惯性；p.62 明确说在无穷处需无复扩张等条件才能称处处非分歧。

## 讨论题

对 $F=\mathbb Q$ 为什么两边都平凡？对 $C=\mathbb P^1$ 为什么不平凡？当 $C$ 有更高亏格时，$\operatorname{Jac}(C)$ 的有限性/复点结构如何进入两边？函数域与数域版本在哪一步必须引入 Weil 群？

相关卡：C02、C06、C10、C14、C19。
