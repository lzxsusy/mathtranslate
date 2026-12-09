---
id: C03
zh: KS 穿墙公式
en: Kontsevich–Soibelman wall-crossing formula
aliases: [KS 公式, 穿墙公式, WCF, KS wall-crossing]
layer: L2
prereqs: [C01, C02, C04]
sources:
  - GMN1 §2.2（4d 形式）
  - GMN2 §2.3（3d 形式与 S 矩阵）
  - GMN3 §3.4（带框/motivic 形式）
status: draft
review: 待复核
glossary_refs: [wall-crossing formula, Kontsevich–Soibelman, BPS degeneracy, KS factor]
symbols_refs: [K_γ, Ω, S, A, σ]
updated: 2026-11-28
---

# C03 KS 穿墙公式

## 1. 一句话

KS 穿墙公式说：把每个 BPS 电荷的 KS 因子 $K_\gamma$ 按中心荷相位排序乘起来，得到的辛同胚不随真空 $u$ 变化；$\Omega$ 可以跳，但乘积不跳。

## 2. 是什么（定义）

先回忆 KS 因子（详见 C04）。对电荷 $\gamma\in\Gamma$，

$$
K_\gamma\;:=\;\exp\Bigl(\sum_{n\ge1}\frac{1}{n^2}e_{n\gamma}\Bigr),
\tag{2.15}
$$

它作用在坐标 $X_{\gamma'}$ 上是

$$
K_\gamma:\;X_{\gamma'}\;\longmapsto\;X_{\gamma'}\bigl(1-\sigma(\gamma)X_\gamma\bigr)^{\langle\gamma',\gamma\rangle},
\tag{2.16}
$$

其中 $\sigma:\Gamma\to\{\pm1\}$ 是二次加细，满足 $\sigma(\gamma_1)\sigma(\gamma_2)=(-1)^{\langle\gamma_1,\gamma_2\rangle}\sigma(\gamma_1+\gamma_2)$。两式均见 GMN1，译本 p12。

**单墙形式。** 设 $u$ 穿过一条边缘稳定墙，墙上只有两个 primitive 电荷 $\gamma_1,\gamma_2$ 的 BPS 射线重合，墙上所有可能的束缚态电荷是 $\gamma=n\gamma_1+m\gamma_2$（$m,n>0$）。GMN1 (2.18)（p12）定义

$$
A(u)\;:=\;\overset{\curvearrowright}{\prod}_{\gamma=n\gamma_1+m\gamma_2,\;m,n>0}K_\gamma^{\Omega(\gamma;u)},
\tag{2.18}
$$

乘积按 BPS 射线的顺时针次序排列。**穿墙公式断言 $A(u)$ 与 $u$ 无关**：墙两侧算出来的 $A$ 是同一个辛同胚。等价地，墙两侧的 $\Omega$ 虽然不同，但代入 (2.18) 后乘积相同。

**路径形式。** 对 $B$ 中一条从 $u_-$ 到 $u_+$ 的路径，跨过的所有墙贡献一个有序乘积

$$
S(\vartheta_-,\vartheta_+;u)\;=\;\overset{\curvearrowleft}{\prod}_{\vartheta_-<\arg(-Z_\gamma)<\vartheta_+}K_\gamma^{\Omega(\gamma;u)},
\tag{2.10}
$$

按 $\arg(-Z_\gamma)$ 递增排列（GMN2 (2.10)，译本 p17；注意 GMN2 用逆时针 $\curvearrowleft$，GMN1 用顺时针 $\curvearrowright$，两者是同一约定的不同写法）。穿墙公式是

$$
S(\vartheta_-,\vartheta_+;u)\;=\;S(\vartheta_-,\vartheta_+;u').
\tag{2.11}
$$

GMN2 的 (2.5)–(2.7)（p16）给出单条 BPS 射线的版本：$S_{\vartheta_0,u_0}:=\prod_{\gamma_{\mathrm{BPS}}:\arg(-Z)=\vartheta_0}K_{\gamma_{\mathrm{BPS}}}^{\Omega}$，跨射线时 $X^+=S_{\vartheta_0,u_0}X^-$。

**带框形式。** GMN3 把 $K_\gamma$ 换成量子化的 $K_{\gamma_h}$：

$$
K_{\gamma_h}(\hat x_\gamma)\;=\;\hat x_\gamma\bigl(1-\hat x_{\gamma_h}\bigr)^{\langle\gamma,\gamma_h\rangle},
\tag{3.36}
$$

译本 p21；跨墙因子是

$$
S_{\gamma_h}\;=\;\prod_{\gamma_h}\prod_{m=-M}^{M}\Phi\bigl((-1)^m y^m X_{\gamma_h}\bigr)^{a_{m,\gamma_h}},
\tag{3.48}
$$

译本 p22。令 $y=-1$，(3.48) 退回 (2.18) 的 KS 形式；一般 $y$ 时它是「带框穿墙公式」，再进一步有 motivic 形式 (3.55)（p23）。

## 3. 为什么重要

1. **它是 GMN 系列的主定理。** GMN1 的标题就是「四维穿墙」，全文要证明的就是 (2.18)：4d $\mathcal N=2$ 的 BPS 谱满足 KS 公式。GMN2 把它翻译成 Hitchin 系统的谱网络/flip，GMN3 把它带框化。
2. **它把离散谱与连续几何连起来。** 左边是 $\Omega$（离散、跳变），右边是辛同胚（连续、可微）；公式说「跳变被乘积吸收」，于是 3d 度量可以在墙上连续。GMN1 §5.2（p36）把这一点写成「RH 解对 $u$ 连续 $\Leftrightarrow$ KS 公式」。
3. **它是计算 $\Omega$ 的算法。** GMN1 (2.19)（p13）把 (2.18) 截断到 $n+m\le L$，逐阶解出 $\Omega$；这就是「用穿墙公式算 BPS 谱」的实际用法。
4. **它是数学侧 motivic 穿墙公式的物理版。** Kontsevich–Soibelman 的 motivic DT 不变量穿墙公式与 (2.18) 同型；GMN1 的贡献是给出 4d 物理实现。此条只记线索（§8）。

## 4. 本系列里怎么用

**GMN1**

- (2.15)–(2.16) p12：$K_\gamma$ 的定义与作用；$\sigma$ 的二次加细。
- (2.17) p12：BPS 射线 $\ell_\gamma=\{\zeta:Z_\gamma/\zeta\in\mathbb R_-\}$；乘积的排序依据。
- (2.18) p12：单墙形式；乘积对 $n\gamma_1+m\gamma_2$（$m,n>0$）取。
- (2.19) p13：截断 $n+m\le L$，逐阶解 $\Omega$；KS 公式作为算法。
- (2.21) p13：五边形恒等式 $K_{1,0}K_{0,1}=K_{0,1}K_{1,1}K_{1,0}$；最小代数例子。
- (2.23) p14：$\Omega$ 的跳变量；与 (2.18) 的乘积跳变互为表里。
- §5.2 p36：KS 公式 $\Leftrightarrow$ RH 解连续；这是 GMN1 的枢纽。
- §7 p48：把 KS 公式作为可积联络的等单值形变来证明。

**GMN2**

- (2.5)–(2.7) p16：单条 BPS 射线的 $S_{\vartheta_0,u_0}$ 与跳变。
- (2.9)–(2.11) p17：路径形式与穿墙公式；乘积按 $\arg(-Z)$ 递增。
- §7.5–§7.6 p84–86：从 WKB 三角剖分比较得到 $S$；(7.33) p86 是超多重态情形，$K$ 退化为 $(1+X)^{\langle\gamma,\gamma_{\mathrm{hyper}}\rangle}$。
- (7.56) p89：矢量多重态的无穷 flip 序列给出 $(1-X)^{-2\langle\gamma,\gamma_v\rangle}$。

**GMN3**

- (3.29)–(3.36) p20–21：带框穿墙因子与 $K_{\gamma_h}$；$y=-1$ 退回 KS。
- (3.47)–(3.48) p22：$S_{\gamma_h}$ 的量子双对数形式；$\Phi$ 是量子双对数。
- (3.50)–(3.54) p23：路径有序乘积与路径无关性；需要「线算子足够多」。
- (3.55) p23：motivic 穿墙公式；$y=-1$ 退回 (3.54)。

## 5. 最小例子

**例：五边形恒等式。** 取 $\Gamma=\mathbb Z^2$，$\langle(1,0),(0,1)\rangle=1$，$\sigma=1$。GMN1 (2.21)（p13）说

$$
K_{1,0}\,K_{0,1}\;=\;K_{0,1}\,K_{1,1}\,K_{1,0}.
$$

左边是「先 $K_{1,0}$ 后 $K_{0,1}$」，右边是「先 $K_{0,1}$，再 $K_{1,1}$，最后 $K_{1,0}$」。这不是普通的交换性，而是五条射线在墙上重排的恒等式；它就是 $A_1$ 情形下的穿墙公式。逐项验证可用 (2.16) 直接算：两边作用在 $X_{1,0},X_{0,1}$ 上，利用 $X_{1,1}=X_{1,0}X_{0,1}$ 即可核对。

**例：两个超多重态的束缚态。** 设 $\Omega(1,0)=\Omega(0,1)=1$，墙上束缚态 $\Omega(1,1)=1$。墙的一侧乘积是 $K_{1,0}K_{0,1}$，另一侧是 $K_{0,1}K_{1,1}K_{1,0}$；五边形恒等式说两者相同。这是 C02 的 $U(1)$ 两超多重态例子的乘积版本。

**例：$U(1)$ 单超多重态。** $\Omega(\pm q)=1$，没有墙；KS 公式退化成恒等式。这个例子说明：公式的非平凡性来自「至少两个电荷的射线重合」，单个电荷时它什么也没说。

## 6. 常见误解

1. **「KS 公式说 $\Omega$ 不变。」** 不。$\Omega$ 在墙上跳变，公式说的是**乘积** $A$ 不变。把 $\Omega$ 当成不变量是反向理解。
2. **「乘积可以交换。」** 不。$K_\gamma$ 是辛同胚群里的元素，乘积有序；顺序由 $\arg(-Z_\gamma)$ 决定。交换两个因子一般会改变结果。
3. **「公式只对一条墙成立。」** 不。单墙形式 (2.18) 是最常用的版本，但路径形式 (2.10)–(2.11) 对任意路径、任意多条墙成立；单墙形式是路径形式在一个小回路上的特例。
4. **「墙上的电荷是所有 $\Gamma$。」** 不。对一条由 $\gamma_1,\gamma_2$ 生成的墙，只有 $n\gamma_1+m\gamma_2$（$m,n>0$）这些电荷；$\gamma_1,\gamma_2$ 本身和它们的负电荷不在乘积里（它们不跳）。
5. **「KS 公式是 RH 问题的推论。」** 不。GMN1 §5.2（p36）把它写成「RH 解连续 $\Leftrightarrow$ KS 公式」：公式是使 RH 问题两边相容的条件，不是从 RH 问题推出来的结论。
6. **「二次加细 $\sigma$ 可以随便取。」** 不。$\sigma$ 改变 $K_\gamma$ 的符号，但 (2.18) 的乘积在换 $\sigma$ 后只差一个整体平移；$\sigma$ 的选取与 $X_\gamma$ 的整体定义有关。这一点在 GMN1 译注 8（附录 E，p60）里有说明。
7. **「带框公式 (3.48) 就是 (2.18) 的 $y$ 变形，没有新内容。」** 不。$y=-1$ 才退回 (2.18)；一般 $y$ 时 $K_{\gamma_h}$ 作用在非交换环上，$\Phi$ 是量子双对数，公式编码了带框 BPS 态的自旋信息（C10）。

## 7. 与相邻概念的关系

- **BPS 简并度（C01）**：$\Omega$ 是 $K_\gamma$ 的指数；KS 公式是 $\Omega$ 的穿墙规则。
- **边缘稳定墙（C02）**：公式的几何 locus；墙上的电荷参数化决定乘积的范围。
- **KS 因子与辛同胚（C04）**：$K_\gamma$ 是公式的「字母」；公式是这些字母的有序乘积的不变性。
- **黎曼–希尔伯特问题（C08）**：KS 公式 $\Leftrightarrow$ RH 解跨墙连续；公式是 RH 问题的相容条件。
- **谱网络与 WKB 三角剖分（C09）**：几何侧的穿墙 = flip；KS 公式 = flip 的坐标变换公式。
- **簇代数（C11）**：$y=-1$ 的 KS 公式与簇变换同型；簇代数是 KS 公式在「单根」情形的组合骨架。
- **带框 BPS 态与 PSC（C10）**：带框 KS 公式 (3.48) 是 (2.18) 的量子化。

## 8. 形式化线索（只记不证）

- 数学侧：Kontsevich–Soibelman 的 motivic Hall 代数；$K_\gamma$ 对应 motivic 量子环面的一类自同构；穿墙公式是 Hall 代数同态的相容性。参考 0811.2435。
- Bridgeland–Toledano Laredo（0801.3974）把 Stokes 因子与稳定性条件的穿墙联系起来；KS 公式在 $\zeta$ 平面上就是 Stokes 因子的乘积恒等式。
- 形式化时，$K_\gamma$ 不是一个数，而是辛同胚群/量子环面自同构群里的元素；「乘积」是非交换的，顺序由相位给出。
- 收敛性：无限乘积在适当的滤过下收敛；GMN1 (2.19) 的截断展开是形式化版本。此条待核。

## 9. 来源（A/B/I 分级）

**A 级**

- GMN1, arXiv:0807.4723v3：§2.2，(2.15)–(2.18) p12、(2.19)–(2.21) p13、(2.23) p14；§5.2 p36；§7 p48。
- GMN2, arXiv:0907.3987v2：§2.3，(2.5)–(2.7) p16、(2.9)–(2.11) p17；§7.5–§7.6 p84–89。
- GMN3, arXiv:1006.0146v2：§3.4，(3.29)–(3.36) p20–21、(3.47)–(3.48) p22、(3.50)–(3.55) p23。

**B 级**

- Kontsevich–Soibelman, arXiv:0811.2435：motivic 穿墙公式的原始数学文献；本卡只把它作为 B 级背景（不是逐条对照）。
- Bridgeland–Toledano Laredo, arXiv:0801.3974：Stokes 因子与穿墙；B 级。
- nLab: `wall crossing`、`Kontsevich-Soibelman formula`（条目级索引；未逐条核对）。

**I 级**

- 无。

## 10. 待核

1. (2.18) 的乘积方向：GMN1 写 $\curvearrowright$（顺时针），GMN2 写 $\curvearrowleft$（逆时针，按 $\arg(-Z)$ 递增）。两者是否只差一个「把 $\zeta$ 换成 $-1/\bar\zeta$」的约定，需要逐字核对；本卡按原文分别引用，没有统一成一个方向。
2. (2.18) 的乘积是否包含 $\gamma_1,\gamma_2$ 本身：按「墙上电荷 $n\gamma_1+m\gamma_2$，$m,n>0$」的表述，不包含；但五边形 (2.21) 的乘积包含 $K_{1,0},K_{0,1}$，说明五边形不是 (2.18) 的字面特例，而是更一般的「绕一圈」恒等式。此条需要复核。
3. (2.19) 的截断展开是否收敛，还是只作形式幂级数；GMN1 没有给收敛半径。
4. KS 公式在 GMN1 中是「证明」还是「假设」：§7 的证明用了可积联络的等单值形变，但 §5.2 又把公式与 RH 解的存在性互相依赖；这是一个循环论证的风险，GMN1 自己也有讨论。此条待核。
5. motivic 形式 (3.55) 与 (3.48) 的精确对应（$\Phi$ 的系数 $a_{m,\gamma_h}$ 与 $\Omega$ 的关系）尚未逐项核对。

## 11. 变更记录

- 2026-11-28，v0.1：初稿。单墙/路径/带框三种形式、五边形与两超多重态例子、七个误解、跨三篇用法、来源与待核。状态 `draft`。
