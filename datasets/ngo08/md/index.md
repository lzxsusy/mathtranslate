# ngo08 资料卡索引

共 30 张：概念卡 30 张、例子卡 0 张、推导卡 0 张。

## 轨道 §1.1

**概念卡**

- [Chevalley 态射](concepts/chevalley-morphism.md) —— Chevalley 态射 $\chi:\mathfrak{g}\to\mathfrak{c}$ 把每个李代数元素送到其不变多项式（特征多项式系数）的取值。它把 $G$-轨道、进而把稳定共轭类压成 $\mathfrak{c}$ 的点，是全文几何化的起点。

## 轨道 §1.10

**概念卡**

- [判别式](concepts/discriminant.md) —— 判别式 $D_G=\prod_{\alpha\in\Phi}d\alpha$ 是 $\mathfrak{c}$ 上既约的、$\mathrm{Out}(G)$-稳定的除子，其补集正是正则半单开集 $\mathfrak{c}^{\mathrm{rs}}$。两个群之间由 $\nu^{*}D_G=D_H+2R^G_H$ 定义分歧除子 $R^G_H$，转移因子与 1.11.1 的指数都来自它。

## 轨道 §1.11

**概念卡**

- [Langlands–Shelstad 猜想](concepts/langlands-shelstad-conjecture.md) —— Langlands–Shelstad 猜想（李代数版基本引理）断言：对匹配的稳定类 $a\leftrightarrow a_H$，$G$ 上的 $\kappa$-轨道积分等于 $H$ 上的稳定轨道积分乘以 $q^{\deg_v(a_H^{*}R^G_H)}$。Ngô 在本文中证明它，这是文章的主定理之一。

## 轨道 §1.12

**概念卡**

- [非标准基本引理](concepts/nonstandard-fundamental-lemma.md) —— 非标准基本引理断言：若两个分裂约化群的根数据在 $\mathbb{Q}$ 上同源（配对群），则在好素数处它们单位球特征函数的稳定轨道积分相等。Waldspurger 猜想它，并证明「普通基本引理 $+$ 非标准引理 $\Rightarrow$ 扭基本引理」。

## 轨道 §1.2, §2.1

**概念卡**

- [Kostant 截面](concepts/kostant-section.md) —— Kostant 截面 $\varepsilon:\mathfrak{c}\to\mathfrak{g}$ 是 Chevalley 态射的整体截面：它为每个特征多项式典范地选出一个正则半单代表元。沿它拉回中心化子群概形得到的 $J=\varepsilon^{*}I$ 是全文的「正则中心化子」，把 $\mathfrak{c}$ 上的每一点变成一个交换群。

## 轨道 §1.4

**概念卡**

- [正则半单](concepts/regular-semisimple.md) —— $\mathfrak g^{\mathrm{rs}}$ 是 Chevalley 态射 $\chi:\mathfrak g\to\mathfrak c$ 在正则半单轨迹 $\mathfrak c^{\mathrm{rs}}$ 上的原像：每个纤维是单个 $G$-轨道，中心化子是极大环面。由此得到只依赖 $a$ 的正则中心化子 $J_a$，它是 §1.7 轨道积分与 §8 全部局部计算的出发点。

## 轨道 §1.5

**概念卡**

- [稳定共轭](concepts/stable-conjugacy.md) —— 在 Ngô 的用法里，「正则半单稳定共轭类」就是基空间 $\mathfrak{c}^{\mathrm{rs}}$ 的一个点 $a$。同一稳定类中的各个 $G(F)$-共轭类由 $H^1(F,I_{\gamma_0})$ 的核（群胚版本中则是整个 $H^1$）参数化，这把李代数的共轭问题翻译成 $\mathfrak{c}$ 上的几何。

## 轨道 §1.7

**概念卡**

- [κ-轨道积分](concepts/kappa-orbital-integral.md) —— $\kappa$-轨道积分是普通轨道积分沿稳定类内各共轭类按 $\langle\mathrm{inv}(\gamma_0,\gamma),\kappa\rangle$ 加权后的和。它是基本引理左边的对象，右边是内窥群上的稳定轨道积分。
- [稳定轨道积分](concepts/stable-orbital-integral.md) —— 稳定轨道积分 $SO_a$ 是 $\kappa$-轨道积分在 $\kappa=1$（平凡特征）时的特例，即在 $a$ 的稳定共轭类上对所有 $G(F_v)$-共轭类求和。它是 Langlands–Shelstad 基本引理（定理 1.11.1）的右边，也是 $\kappa$-加权点数在 $\kappa$ 平凡时的几何对应物。

## 轨道 §1.8

**概念卡**

- [内窥数据](concepts/endoscopic-data.md) —— 内窥数据是一个二元组 $(\kappa,\rho_\kappa)$：$\kappa$ 是对偶极大环面 $\hat T$ 中的半单元，$\rho_\kappa$ 是 $\pi_0(\kappa)$-主丛，把 $G$ 的 $\mathrm{Out}(G)$-主丛提升到 $\kappa$ 的中心化子上。它编码了「哪个内窥群 $H$ 与 $G$ 的稳定类对应」。

## 轨道 §1.8, §1.9

**概念卡**

- [内窥群](concepts/endoscopic-group.md) —— 内窥群 $H$ 是与 $G$ 共享对偶极大环面的拟分裂约化群：它由内窥数据 $(\kappa,\rho_\kappa)$ 经 $o_H(\kappa)$ 决定。其基空间 $\mathfrak{c}_H$ 通过 $\nu:\mathfrak{c}_H\to\mathfrak{c}$ 有限 étale 地覆盖 $\mathfrak{c}^{\mathrm{rs}}$，从而把 $H$ 的正则半单稳定类「转移」为 $G$ 的稳定类。

## 轨道 §1.9–§1.11

**概念卡**

- [转移因子](concepts/transfer-factor.md) —— 转移因子是基本引理两边的比例因子 $\Delta_G(a)$、$\Delta_H(a_H)$：它们由判别式除子 $D_G,D_H$ 与分歧除子 $R^G_H$ 的次数定义，使 $\kappa$-轨道积分与稳定轨道积分在整模型上恰好相等。

## 轨道 §2.1

**概念卡**

- [正则中心化子（centralisateur régulier $J$）](concepts/regular-centralizer.md) —— 正则中心化子 $J$ 是 $\mathfrak c$ 上唯一的光滑交换群概形，把「特征多项式相同的正则点有共轭的中心化子」这一现象族化：$(\chi^*J)|_{\mathfrak g^{reg}}\cong I|_{\mathfrak g^{reg}}$ 且该同构延拓为 $\chi^*J\to I$；等价地 $J=\epsilon^*I$，即 Kostant 截面的拉回。它是 Hitchin 纤维对称群 $J_a=h_a^*J$ 的来源。

## 轨道 §3.1

**概念卡**

- [仿射 Grassmann 形（grassmannienne affine）](concepts/affine-grassmannian.md) —— 仿射 Grassmann 形 $\mathcal G_v$ 是 $v$-进圆盘上 $G$-挠子的模空间：它把 $X_v\times\hat S$ 上的 $G$-挠子连同去心圆盘 $X_v^\bullet\times\hat S$ 上的平凡化放在一起，是被 ind-概形严格表示、甚至是 ind-射影的 ind-对象；$G$ 纤维连通时 $\mathcal G_v(k)=G(F_v)/G(\mathcal O_v)$，$G=GL_r$ 时就是 $\mathcal O_v$-格的空间。

## 轨道 §3.2

**概念卡**

- [仿射 Springer 纤维（fibre de Springer affine）](concepts/affine-springer-fiber.md) —— 仿射 Springer 纤维 $\mathcal M_v(a)$ 是 Hitchin 纤维在闭点 $v$ 处的局部模型：它参数化圆盘上的 $G$-挠子 $E$ 连同 $\operatorname{ad}(E)$ 的截面 $\varphi$，要求 $\varphi$ 的特征多项式等于给定的 $a\in\mathfrak c^\heartsuit(\mathcal O_v)$；遗忘 $E$ 把它闭浸入 $\mathcal G_v$，故仍是 ind-概形，其约化是局部有限型概形。

## 轨道 §3.6, §4.9, §7.1

**概念卡**

- [δ 不变量（invariant δ）](concepts/delta-invariant.md) —— $\delta_a$ 度量 Hitchin 纤维的对称群 $\mathcal P_a$ 中「仿射部分」的维数：局部 $\delta_{\bar v}(a)=\dim P_{\bar v}(J_a)=\dim(B^{\flat}/B)$，整体 $\delta_a=\dim\mathcal R_a=\sum_v\delta_v(a)$。它不是 $\mathcal M_a$ 的维数，而是 $\mathcal M_a$ 的整点计数中多余参数的维数；闭式 $2\delta_a=\sharp\Phi\deg(D)-\sum_i c_i$ 与 cameral 覆盖的正规化公式使它在支撑定理（§7.1）中成为「支集大小」的度量。

## 轨道 §3.8, §4.8

**概念卡**

- [Néron 模型（modèle de Néron）](concepts/neron-model.md) —— $J_a$ 是 $X$ 上一般纤维为环面（$T$ 的扭化）的交换群概形，在坏纤维处退化。Néron 模型 $J_a^{\flat}$ 是 $\bar X$ 上唯一的光滑有限型群概形，与 $J_a$ 同一般纤维且极大；它把 $J_a(F)$ 中「有界」的整点挑出来：$J_a(\mathcal O)\subset J_a^{\flat}(\mathcal O)\subset J_a(F)$。局部由 BLB 的存在唯一性给出，整体由 4.8 的显式公式 $(\prod T\times\widetilde X_a^{\flat})^{W}$ 给出；$\delta_a$ 与 $\mathcal P_a$ 的各向异性都靠它度量。

## 轨道 §3.9

**概念卡**

- [连通分支群](concepts/component-group.md) —— $\pi_0(\mathcal P_a)$ 是 Hitchin 纤维的 Picard 叠 $\mathcal P_a$ 的分支群：在 $\mathcal A^{\mathrm{ani}}$ 上它有限，其对偶可显式写成 $\widehat T$ 的 $(I_a,W_a)$-不变子群。它把 Hitchin 纤维的连通性、$\kappa$ 的可下降性与内窥分层联系起来。

## 轨道 §4.1–§4.3

**概念卡**

- [Hitchin 纤维化（fibration de Hitchin）](concepts/hitchin-fibration.md) —— Hitchin 纤维化 $f:\mathcal M\to\mathcal A$ 是 Hitchin 可积系统的模空间版本：$\mathcal M$ 的对象是 $(E,\varphi)$，$\varphi\in H^0(X\times S,\operatorname{ad}(E)\otimes D)$；Chevalley 特征映射给出 $a=\chi(\varphi)\in\mathcal A=H^0(X,\mathfrak c_D)$，纤维 $\mathcal M_a$ 在正则部分是以 $\mathcal P_a$ 为结构的 torsor。Kostant–Hitchin 截面 $\epsilon_{D'}$ 为每个 $a$ 给出一个典范对象。

## 轨道 §4.13

**概念卡**

- [乘积公式（formule produit）](concepts/product-formula.md) —— 乘积公式把整体 Hitchin 纤维写成局部仿射 Springer 纤维的扭积：$\zeta:\prod_{v\notin U}\mathcal M_v(a)\wedge^{\prod_v\mathcal P_v(J_a)}\mathcal P_a\to\mathcal M_a$。据 [55, thm 4.6]，它在 $\bar k$-点范畴上是等价：局部 Higgs 对加上整体 $\mathcal P_a$-torsor（即胶合数据）拼出整体 Higgs 对。$a$ 各向异性时，商掉 $\prod_v\mathcal P_v^{\mathrm{red}}(J_a)$ 得到固有 Deligne–Mumford 叠，且 $\zeta$ 是同胚——这是第 7 章支撑定理把整体问题化到局部的桥。

## 轨道 §4.16

**概念卡**

- [配对群](concepts/pairing-group.md) —— 配对群是根数据同源的两个约化群 $G_1$、$G_2$（1.12.5）：它们共享 Hitchin 底空间 $\mathcal A$，而其 Picard 叠之间存在诱导单位分支同源的 $\mathcal A$-叠同态 $\mathcal P_1\to\mathcal P_2$（4.16.1）。这是 Waldspurger 非标准基本引理把两个群的 Hitchin 纤维化放在一起比较的几何基础。

## 轨道 §4.5

**概念卡**

- [cameral 覆盖（revêtement caméral）](concepts/cameral-cover.md) —— cameral 覆盖 $\widetilde X_a\to\bar X$ 由 $a\in\mathcal A=H^0(\bar X,\mathfrak c_D)$ 与 $\mathfrak t_D\to\mathfrak c_D$ 的纤维积给出：在每一点 $x$ 取环面 $\mathfrak t$ 中「特征多项式为 $a(x)$」的点。它是一般地为 $W$-主丛的有限平坦覆盖，$a$ 落在开集 $\mathcal A^{\heartsuit}$ 时是既约曲线；Néron 模型的显式公式与 $\delta_a$ 的闭式都必须经它读出，故它是 §4 全部几何的骨架。

## 轨道 §6.1

**概念卡**

- [各向异性开集](concepts/anisotropic-open.md) —— $\mathcal A^{\mathrm{ani}}$ 是 Hitchin 底空间 $\mathcal A$ 中使 $\pi_0(\mathcal P_a)$ 有限的点组成的开集，等价于 $X_*$ 的 $W_\psi$-余不变量有限。在其上 Hitchin 态射变为固有、$\mathcal M^{\mathrm{ani}}$ 成为分离光滑有限型的 Deligne–Mumford 栈——这是第 6 章纯性、$\kappa$-分解与稳定化定理的舞台。

## 轨道 §6.4

**概念卡**

- [几何稳定化（stabilisation géométrique）](concepts/geometric-stabilization.md) —— 几何稳定化定理是全文的主定理：内窥数据 $(\kappa,\rho^\bullet_\kappa)$ 给出闭浸入 $\tilde\nu:\widetilde{\mathcal A}_H\to\widetilde{\mathcal A}_G$，其余维为 $r^G_H(D)=(\sharp\Phi-\sharp\Phi_H)\deg(D)/2$；定理 6.4.3 断言 $\tilde\nu^*$ 把 $\kappa$-等特征的各向异性 Hitchin 复形（移位 $2r^G_H(D)$、扭 $r^G_H(D)$）送到内窥群 $H$ 侧的复形，且两侧半单化后同构。它是「几何」的稳定化：不是把轨道稳定化，而是把 Hitchin 纤维化的复形沿内窥闭浸入作移位分解。

## 轨道 §7.1, §7.6

**概念卡**

- [支撑定理（théorème du support）](concepts/support-theorem.md) —— 支撑定理是全文的核心技术陈述：设 $f:M\to S$ 满足 §7.1 的假设（光滑有限型、固有平坦、几何纤维既约，光滑交换连通群 $P$ 作用且稳定化子仿射，$T_{Q_\ell}(P)$ 可极化），$\delta_Z$ 为支集 $Z$ 上 $\delta$ 的最小值。若几何单反常层 $K$ 的支集满足 $\delta_Z\ge\operatorname{codim}Z$，则 $Z$ 必是某个层片 $S_\sigma$ 的闭包（7.1.5）。在 Hitchin 情形取 $S=\mathcal A^{\mathrm{ani}}$、$Z=\widetilde{\mathcal A}_H$，得到 7.6.6：支集一旦落在 $\widetilde{\mathcal A}_H$ 内、又不落在其坏轨迹内，就只能等于 $\widetilde{\mathcal A}_H$ 本身。

## 轨道 §8.1

**概念卡**

- [点数计数](concepts/point-counting.md) —— 用 Grothendieck–Lefschetz 迹公式把有限域上栈 $[M/P]$ 的 $k$-点数写成 Frobenius 在支撑上同调上的交错迹，并给出带 $\kappa$ 权重的版本。这是第 8 章全部计数论证的语言框架，把 Hitchin 纤维的几何与局部轨道积分接起来。

## 轨道 §8.2

**概念卡**

- [κ-加权计数](concepts/kappa-weighted-count.md) —— 在仿射 Springer 纤维的商 $[M_v(a)/P_v(J'_a)]$ 上，$\kappa$-加权点数等于体积因子乘 $\kappa$-轨道积分。这是第 8 章的核心恒等式：它把“数点”与“算轨道积分”等同起来，从而把基本引理的两边放进同一个计数框架。

## 轨道 §8.3

**概念卡**

- [SL(2) 局部计算](concepts/sl2-counting.md) —— 在 $d_v(a)=2$、$c_v(a)=0$ 的最简情形，仿射 Springer 纤维是一条 $\mathbb P^1$ 链，$P_v(J_a)$-商上的 $\kappa$-加权点数化为一维环面 $A_{\pm\alpha}$ 的点数：$\sharp[M_v(a)/P_v(J_a)](k)_\kappa=\sharp A_{\pm\alpha}(k_v)^{-1}q^{\deg v}$。这是 Labesse–Langlands 的 SL(2) 计算在本文框架中的重做，也是 §8.6 处理“简单 $\kappa$-积分”的模型。

## 轨道 §8.4

**概念卡**

- [各向异性 Hitchin 计数](concepts/anisotropic-counting.md) —— 在 $a\in\mathcal A^{\mathrm{ani}}(k)$ 处，商栈 $[\mathcal M_a/\mathcal P'_a]$ 的 $\kappa$-加权点数分解为有限多个局部因子 $[M_v(a)/P_v(J'_a)]$ 的乘积。与 8.1.6 合并即得 Hitchin 纤维上同调迹的乘积公式，是“整体计数 → 局部轨道积分”的关键一步。

## 轨道 §8.8

**概念卡**

- [Waldspurger 猜想](concepts/waldspurger-conjecture.md) —— Waldspurger 的非标准基本引理（原文编号 1.12.7）：配对群 $G_1$、$G_2$ 在对应点 $a_1$、$a_2$ 处的稳定轨道积分相等。这是 Waldspurger 提出的猜想。本文在 §8.8 中由“两个分次反常层的简化在 $\mathcal A^{\mathrm{ani}}$ 上同构”（定理 8.8.2）把它作为推论导出（8.8.7）；卡片仍按猜想处理，推导路径与条件见 theorems 的 gap_note。

