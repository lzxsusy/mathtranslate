---
id: C04
zh: 辛同胚与 KS 因子
en: symplectomorphism and KS factor
aliases: [KS 因子, Kontsevich–Soibelman 变换, 辛自同构]
layer: L2
prereqs: [C01, C02]
sources:
  - GMN1 §2.1–§2.2、§3.1（辛形式与 K 的生成元）
  - GMN2 §2.2、§7.6（K 的几何作用）
  - GMN3 §3.4、§5.2（量子化 K 与簇变换）
status: draft
review: 待复核
glossary_refs: [KS factor, symplectomorphism, Darboux coordinates, quadratic refinement]
symbols_refs: [K_γ, ϖ_T, σ, e_γ]
updated: 2026-11-28
---

# C04 辛同胚与 KS 因子

## 1. 一句话

KS 因子 $K_\gamma$ 是复环面（或它的量子化）上的一个辛自同构；它把 $X_{\gamma'}$ 乘上 $(1-\sigma(\gamma)X_\gamma)^{\langle\gamma',\gamma\rangle}$，是穿墙公式的「字母」。

## 2. 是什么（定义）

设 $\Gamma\simeq\mathbb Z^{2r}$ 带整值反对称配对 $\langle\cdot,\cdot\rangle$，$T=\Gamma^*\otimes\mathbb C^*$ 是复环面，坐标 $X_\gamma$ 满足

$$
X_\gamma X_{\gamma'}=X_{\gamma+\gamma'},\qquad
\{X_\gamma,X_{\gamma'}\}=\langle\gamma,\gamma'\rangle\,X_\gamma X_{\gamma'}.
\tag{2.3}
$$

（GMN2 (2.3)，译本 p15；GMN1 (3.6) p18 只写乘法。）环面上的全纯辛形式是

$$
\varpi_T=\frac12\,\varepsilon^{ij}\,\frac{dX_i}{X_i}\wedge\frac{dX_j}{X_j},
\tag{2.12}
$$

GMN1 译本 p11。$\{X_\gamma,X_{\gamma'}\}=\langle\gamma,\gamma'\rangle X_\gamma X_{\gamma'}$ 与 $\varpi_T$ 相容：$\varpi_T$ 的泊松括号正是 $\{X_\gamma,X_{\gamma'}\}=\langle\gamma,\gamma'\rangle X_\gamma X_{\gamma'}$。

**KS 因子。** 对 $\gamma\in\Gamma$，定义

$$
K_\gamma\;:=\;\exp\Bigl(\sum_{n\ge1}\frac{1}{n^2}e_{n\gamma}\Bigr),
\tag{2.15}
$$

其中 $e_\gamma$ 是李代数元素，满足

$$
[e_{\gamma_1},e_{\gamma_2}]=(-1)^{\langle\gamma_1,\gamma_2\rangle}\langle\gamma_1,\gamma_2\rangle\,e_{\gamma_1+\gamma_2}.
\tag{2.11}
$$

（GMN1 p11。）$K_\gamma$ 通过指数作用在坐标上，等价地写成显式公式

$$
K_\gamma:\;X_{\gamma'}\;\longmapsto\;X_{\gamma'}\bigl(1-\sigma(\gamma)X_\gamma\bigr)^{\langle\gamma',\gamma\rangle},
\tag{2.16}
$$

GMN1 p12。这里 $\sigma:\Gamma\to\{\pm1\}$ 是二次加细：

$$
\sigma(\gamma_1)\sigma(\gamma_2)=(-1)^{\langle\gamma_1,\gamma_2\rangle}\sigma(\gamma_1+\gamma_2).
\tag{2.13}
$$

**为什么它是辛同胚。** 记 $Y_{\gamma'}=X_{\gamma'}(1-\sigma(\gamma)X_\gamma)^{\langle\gamma',\gamma\rangle}$。则

$$
\frac{dY_{\gamma'}}{Y_{\gamma'}}
=\frac{dX_{\gamma'}}{X_{\gamma'}}
+\langle\gamma',\gamma\rangle\frac{-\sigma(\gamma)dX_\gamma}{1-\sigma(\gamma)X_\gamma}.
$$

把 $\varpi_T$ 写成 $\frac12\varepsilon^{ij}d\log X_i\wedge d\log X_j$，代入可见含 $d\log X_\gamma$ 的项因 $\langle\gamma,\gamma\rangle=0$ 而抵消，故 $K_\gamma^*\varpi_T=\varpi_T$。所以 $K_\gamma$ 是辛同胚，不是等距同胚：它保持 $\varpi_T$，不保持 HK 度量。

**量子化版本。** GMN3 把 $X_\gamma$ 换成非交换变量 $\hat x_\gamma$，乘法是

$$
\hat x_\gamma\hat x_{\gamma'}=(-1)^{\langle\gamma,\gamma'\rangle}\hat x_{\gamma+\gamma'},
\tag{3.32}
$$

译本 p20；KS 因子变成

$$
K_{\gamma_h}(\hat x_\gamma)=\hat x_\gamma(1-\hat x_{\gamma_h})^{\langle\gamma,\gamma_h\rangle}.
\tag{3.36}
$$

p21。在簇坐标下，带 $\Omega$ 的版本是

$$
K_{\gamma_0}^{-\Omega(\gamma_0)}\,x_\gamma
=x_\gamma\bigl(1-\sigma(\gamma_0)x_{\gamma_0}\bigr)^{-\langle\gamma,\gamma_0\rangle\Omega(\gamma_0)},
\tag{5.9}
$$

GMN3 p47；取 $\sigma=-1$ 时它与簇变换 (5.5) 相合。

## 3. 为什么重要

1. **它是穿墙公式的「字母」。** C03 的公式 (2.18) 就是这些 $K_\gamma$ 的有序乘积；不理解 $K_\gamma$ 的群结构，就无法理解为什么乘积可以重排。
2. **它是「跳变」的局部模型。** 跨一条 BPS 射线时，$X_\gamma$ 的跳变恰好是 $X^+=K_{\gamma_0}^{\Omega}X^-$；$K_\gamma$ 就是单粒子跳变的精确形式。
3. **它把 4d 物理与簇代数连起来。** (2.16) 与簇变换 (5.5) 同型；$\Omega(\gamma_i)>0$ 且变异保持 $\Omega$ 时，KS 因子就是簇变异。这是 GMN3 §5 的出发点。
4. **它是辛几何的对象。** $K_\gamma$ 是 $\varpi_T$ 的辛同胚，因此可以作用在 HK 度量的 twistor 数据上；GMN1 的 $X_\gamma$ 就是在这个群作用下从 $X^{\mathrm{sf}}$ 生成的。

## 4. 本系列里怎么用

**GMN1**

- (2.11) p11：李代数括号；$K_\gamma$ 的指数定义。
- (2.12) p11：$\varpi_T$；辛形式。
- (2.13)–(2.14) p11：二次加细 $\sigma$；$K_\gamma$ 的符号。
- (2.15)–(2.16) p12：$K_\gamma$ 的定义与显式作用。
- (2.18) p12：穿墙公式的乘积；每个因子是 $K_\gamma^{\Omega}$。
- (2.21) p13：五边形恒等式；$K$ 的群关系。
- (3.10) p19：$\varpi(\zeta)=\frac{1}{8\pi^2R}\varepsilon^{ij}\frac{dX_{\gamma_i}}{X_{\gamma_i}}\wedge\frac{dX_{\gamma_j}}{X_{\gamma_j}}$；$\varpi_T$ 在 twistor 空间的推广。

**GMN2**

- (1.6) p9：$K_{\gamma_0}:X_\gamma\mapsto X_\gamma(1\pm X_{\gamma_0})^{\langle\gamma,\gamma_0\rangle}$；跨 BPS 射线的跳变。
- (2.6) p16：$K_{\gamma_{\mathrm{BPS}}}:X_\gamma\mapsto X_\gamma(1-\sigma(\gamma_{\mathrm{BPS}})X_{\gamma_{\mathrm{BPS}}})^{\langle\gamma,\gamma_{\mathrm{BPS}}\rangle}$；与 (2.16) 同。
- (7.33) p86：$X^+_\gamma=X^-_\gamma(1+X^-_{\gamma_{\mathrm{hyper}}})^{\langle\gamma,\gamma_{\mathrm{hyper}}\rangle}$；取 $\Omega=1,\sigma=-1$ 的超多重态情形。
- (7.56) p89：矢量多重态的无穷 flip 序列给出 $(1-X)^{-2\langle\gamma,\gamma_v\rangle}$；这是 $K$ 的「重复作用」极限。

**GMN3**

- (3.32) p20：非交换乘法；量子化。
- (3.36) p21：$K_{\gamma_h}$ 的量子化形式。
- (5.5) p46：簇变换 $x'_i=x_k^{-1}$（$i=k$），$x_i(1+x_k^{-\operatorname{sgn}(B_{ik})})^{-B_{ik}}$（$i\ne k$）。
- (5.9) p47：$K_{\gamma_0}^{-\Omega(\gamma_0)}$ 与簇变换的对应；$\sigma=-1$ 时相合。

## 5. 最小例子

**例：$\Gamma=\mathbb Z^2$，$\langle\gamma_1,\gamma_2\rangle=1$，$\sigma=1$。** 取 $X_1=X_{\gamma_1}$，$X_2=X_{\gamma_2}$。则

$$
K_{\gamma_1}:\;X_1\mapsto X_1,\qquad X_2\mapsto X_2(1-X_1),
$$

因为 $\langle\gamma_1,\gamma_1\rangle=0$，$\langle\gamma_2,\gamma_1\rangle=-1$？——注意符号：若 $\langle\gamma_1,\gamma_2\rangle=1$，则 $\langle\gamma_2,\gamma_1\rangle=-1$，所以 $K_{\gamma_1}:X_2\mapsto X_2(1-X_1)^{-1}$。本卡约定 $\langle\gamma_1,\gamma_2\rangle=1$，故

$$
K_{\gamma_1}:\;X_1\mapsto X_1,\qquad X_2\mapsto X_2(1-X_1)^{-1}.
$$

（若取 $\langle\gamma_2,\gamma_1\rangle=1$ 的相反约定，指数符号相反；这是本卡最容易出错的地方，§10 待核第 1 条。）

验证辛性：令 $Y_2=X_2(1-X_1)^{-1}$。则

$$
\frac{dY_2}{Y_2}=\frac{dX_2}{X_2}+\frac{dX_1}{1-X_1},
$$

于是

$$
\frac{dX_1}{X_1}\wedge\frac{dY_2}{Y_2}
=\frac{dX_1}{X_1}\wedge\frac{dX_2}{X_2}
+\frac{dX_1}{X_1}\wedge\frac{dX_1}{1-X_1}
=\frac{dX_1}{X_1}\wedge\frac{dX_2}{X_2}.
$$

所以 $\varpi_T=\frac12\varepsilon^{ij}d\log X_i\wedge d\log X_j$ 不变（差一个整体符号，取决于 $\varepsilon$ 的约定）。$K_{\gamma_1}$ 确实是辛同胚。

**例：两个 $K$ 不交换。** 同样取 $\langle\gamma_1,\gamma_2\rangle=1$。$K_{\gamma_1}$ 改变 $X_2$，$K_{\gamma_2}$ 改变 $X_1$；由于 $(1-X_1)$ 与 $(1-X_2)$ 相互嵌套，两个复合一般不相同。最小证据是五边形恒等式 (2.21)：

$$
K_{1,0}K_{0,1}=K_{0,1}K_{1,1}K_{1,0},
$$

左边两项交换后右边多出 $K_{1,1}$；若 $K$ 可交换，$K_{1,1}$ 必须为恒等，这与 (2.16) 不符。所以 $K$ 的群是非交换的，穿墙公式的「有序乘积」不是多余的修饰。

（本卡不在这里展开两个复合的逐项公式；那需要同时跟踪 $X_1,X_2$ 的替换，容易把「先作用」与「后作用」的约定写反。五边形已足够说明非交换性。）

## 6. 常见误解

1. **「$K_\gamma$ 是线性变换。」** 不。它是 $X_{\gamma'}$ 的有理变换，含 $(1-\sigma X_\gamma)$ 的幂；在 $X_\gamma=1/\sigma$ 处有极点。
2. **「$K_\gamma$ 改变 $X_\gamma$。」** 不。$\langle\gamma,\gamma\rangle=0$，所以 $K_\gamma:X_\gamma\mapsto X_\gamma$；它只改变与 $\gamma$ 配对的其它坐标。
3. **「$K_\gamma$ 是规范变换/等距。」** 不。它是辛同胚（保 $\varpi_T$），不是 HK 等距；它不保度量 $g$。
4. **「$K_\gamma$ 与 $K_{\gamma'}$ 可交换。」** 不。$\langle\gamma,\gamma'\rangle\ne0$ 时它们不交换；五边形恒等式 (2.21) 就是补偿。
5. **「$\sigma$ 只是符号，不重要。」** 不。$\sigma$ 改变 $K_\gamma$ 的符号，也改变 $X_\gamma$ 的整体定义；换 $\sigma$ 后 (2.18) 的乘积只差一个整体平移，但 (2.16) 的逐项形式会变。
6. **「量子化 $K_{\gamma_h}$ (3.36) 与经典 $K_\gamma$ (2.16) 是同一个公式。」** 不。经典版作用在交换环上，量子版作用在 $\hat x_\gamma\hat x_{\gamma'}=(-1)^{\langle\gamma,\gamma'\rangle}\hat x_{\gamma+\gamma'}$ 的非交换环上；$y=-1$ 才退回经典形式。

## 7. 与相邻概念的关系

- **BPS 简并度（C01）**：$K_\gamma$ 的指数是 $\Omega(\gamma)$；$K$ 是「单粒子」的，$\Omega$ 是「多重数」。
- **边缘稳定墙（C02）**：$K_\gamma$ 的相位排序由墙决定；墙上的乘积是 $K$ 的有序乘积。
- **KS 穿墙公式（C03）**：$K_\gamma$ 是公式的字母；公式说这些字母的有序乘积不随 $u$ 变。
- **辛形式 $\varpi_T$ / $\varpi(\zeta)$**：$K_\gamma$ 保 $\varpi_T$；在 twistor 空间里保 $\varpi(\zeta)$（GMN1 (3.10) p19）。
- **簇代数（C11）**：$K_\gamma$ 与簇变换 (5.5) 同型；$\Omega=1$ 时 $K$ 就是簇变异。
- **黎曼–希尔伯特问题（C08）**：$X_\gamma$ 的跳变由 $K_\gamma$ 给出；RH 问题的跳跃矩阵就是 $K$ 的乘积。

## 8. 形式化线索（只记不证）

- $K_\gamma$ 是复环面 $T$ 的双有理自同构，保 $\varpi_T$；在数学侧它是「KS 变换」或「cluster transformation」的模型。
- $K_\gamma$ 可以看作量子环面 $\mathbb C[\Gamma]$ 的自同构；$\hat x_\gamma$ 是量子环面的生成元，$\hat x_\gamma\hat x_{\gamma'}=(-1)^{\langle\gamma,\gamma'\rangle}\hat x_{\gamma+\gamma'}$。
- $K_\gamma$ 的群由所有 $K_\gamma$ 生成；穿墙公式是这个群里的一个关系。这个群有时叫「KS 群」或「cluster modular group」的一个子群。
- 形式化时要注意：$K_\gamma$ 不是 $T$ 的平移/线性变换，而是「扭化」（twist）；它的名字「Kontsevich–Soibelman 变换」就来自这种扭化。

## 9. 来源（A/B/I 分级）

**A 级**

- GMN1, arXiv:0807.4723v3：§2.1–§2.2，(2.11)–(2.16) p11–12、(2.18) p12、(2.21) p13；§3.1 (3.10) p19。
- GMN2, arXiv:0907.3987v2：§2.2 (1.6) p9、(2.6) p16；§7.6 (7.33) p86、(7.56) p89。
- GMN3, arXiv:1006.0146v2：§3.4 (3.32) p20、(3.36) p21；§5.2 (5.5) p46、(5.9) p47。

**B 级**

- nLab: `cluster algebra`、`wall crossing`（条目级索引；未逐条核对）。
- Kontsevich–Soibelman, arXiv:0811.2435：KS 变换的数学来源；B 级背景。

**I 级**

- 无。

## 10. 待核

1. 符号约定：本卡取 $\langle\gamma_1,\gamma_2\rangle=1$，于是 $K_{\gamma_1}:X_2\mapsto X_2(1-X_1)^{-1}$。但 GMN1 (2.16) 写的是 $(1-\sigma(\gamma)X_\gamma)^{\langle\gamma',\gamma\rangle}$；若 $\langle\gamma_2,\gamma_1\rangle=-1$，指数就是 $-1$。本卡的算例与原文的符号需要逐字核对；这可能只是配对顺序的约定，不影响辛性。
2. (2.15) 的 $e_{n\gamma}$ 与 (2.11) 的李代数括号是否自洽：$e_\gamma$ 的指数作用为何给出 (2.16) 的分式幂，GMN1 没有逐项推导；本卡按 (2.16) 作为定义，把 (2.15) 当作生成元的记号。
3. $K_\gamma$ 的「辛同胚」是相对于 $\varpi_T$ 还是 $\varpi(\zeta)$：GMN1 (3.10) p19 的 $\varpi(\zeta)$ 是 $\varpi_T$ 的 twistor 推广；$K_\gamma$ 保 $\varpi_T$，但保不保 $\varpi(\zeta)$ 需要看 $\zeta$ 依赖。本卡只断言 $\varpi_T$。
4. 量子化 $K_{\gamma_h}$ (3.36) 与经典 (2.16) 的 $y\to-1$ 极限：$y=-1$ 时 $\hat x_\gamma\hat x_{\gamma'}=(-1)^{\langle\gamma,\gamma'\rangle}\hat x_{\gamma+\gamma'}$ 退化为交换/反交换环；这个极限是否就是 (2.16)，需要逐项核对。
5. 五边形 (2.21) 的符号：本卡的 $K_{\gamma_1}K_{\gamma_2}$ 与 $K_{\gamma_2}K_{\gamma_1}$ 计算没有用到 $\sigma$；若 $\sigma=-1$，五边形的形式会变。需要对照 GMN1 §2.2 的原文。

## 11. 变更记录

- 2026-11-28，v0.1：初稿。辛形式、$K_\gamma$ 的定义与辛性验证、非交换例子、量子化版本、六个误解、跨三篇用法、来源与待核。状态 `draft`。
