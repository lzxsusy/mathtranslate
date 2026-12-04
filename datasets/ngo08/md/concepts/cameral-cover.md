# cameral 覆盖（revêtement caméral）

> `ngo08/concept/cameral-cover` · 轨道 §4.5 · 状态 dev

> **先自测**：Hitchin 底空间上一点 $a$ 只记得「每条纤维的特征多项式」，为什么把它提升成 $\bar X$ 上一条带 $W$ 作用的曲线，就能同时控制 $J_a$ 的模型、$\mathcal P_a$ 的连通性与 $\delta_a$？

## 一句话

cameral 覆盖 $\widetilde X_a\to\bar X$ 由 $a\in\mathcal A=H^0(\bar X,\mathfrak c_D)$ 与 $\mathfrak t_D\to\mathfrak c_D$ 的纤维积给出：在每一点 $x$ 取环面 $\mathfrak t$ 中「特征多项式为 $a(x)$」的点。它是一般地为 $W$-主丛的有限平坦覆盖，$a$ 落在开集 $\mathcal A^{\heartsuit}$ 时是既约曲线；Néron 模型的显式公式与 $\delta_a$ 的闭式都必须经它读出，故它是 §4 全部几何的骨架。

## 定义

设 $D=D'^{\otimes2}$ 为偶数次除子且 $\deg D>2g$，记 $\mathfrak t_D=\mathfrak t\otimes D$、$\mathfrak c_D=\mathfrak c\otimes D$，$\mathcal A=H^0(\bar X,\mathfrak c_D)$，$\mathcal D_{G,D}\subset\mathfrak c_D$ 为判别式除子。对 $a\in\mathcal A(\bar k)$ 定义 cameral 覆盖 $\widetilde X_a=\bar X\times_{\mathfrak c_D,a}\mathfrak t_D$（等价地，它是 $\widetilde X=\bar X\times_{\mathcal A}\mathfrak t_D$ 沿 $a$ 的纤维，其中 $\bar X\times\mathcal A\to\mathfrak c_D$ 为 $(x,a)\mapsto a(x)$）。令 $\mathcal A^{\heartsuit}(\bar k)=\{a: a(\bar X)\not\subset\mathcal D_{G,D}\}$；对 $a\in\mathcal A^{\heartsuit}(\bar k)$，Lemme 4.5.1 断言 $\pi_a:\widetilde X_a\to\bar X$ 是有限平坦、一般地 $W$-主丛的覆盖，且 $\widetilde X_a$ 是既约曲线。给定 $\rho:\pi_1(\bar X)\to W$，Galois 版本 $\widetilde X_{\rho,a}\to\widetilde X_a$ 的群是 $\Theta_\rho=\operatorname{Im}\rho$。

**记号**：$\mathfrak t\subset\mathfrak g$ 为极大环面 $T$ 的李代数，$W=N_G(T)/T$；$D$ 为偶数次除子，$D'$ 为其平方根；$\widetilde X_a^{\flat}$ 为 $\widetilde X_a$ 的正规化；$\pi_a^{\flat}:\widetilde X_a^{\flat}\to\bar X$；$\mathcal A^{\diamondsuit}\subset\mathcal A$ 为 cameral 曲线光滑的点（§4.6）。

## 要点

1. 两层纤维积的含义：$\bar X\times\mathcal A\to\mathfrak c_D,\ (x,a)\mapsto a(x)$ 与 $\mathfrak t_D\to\mathfrak c_D$ 拉回，得到「在 $x$ 处取 $a(x)$ 的特征多项式根」。$\widetilde X_a$ 是曲线（$\dim=1$），不是 $\mathcal A$ 上的向量丛。
2. $\mathcal A^{\heartsuit}$ 的条件 $a(\bar X)\not\subset\mathcal D_{G,D}$ 只保证既约（Lemme 4.5.1）；光滑性要更强的 $\mathcal A^{\diamondsuit}$（§4.6），连通性要 Galois 版加 $\deg D>2g$（Prop 4.5.4）。
3. 一般纤维上 $\pi_a$ 是 $W$-主丛；分歧点 $x$ 处的稳定化子是 $W$ 的反射子群（由 $a(x)$ 的局部单值决定），不是整个 $W$——这正是「一般地」三个字的含义。
4. 用途一（Néron 模型）：$J_a^{\flat}=\big(\prod_{\widetilde X_a^{\flat}/\bar X}T\times\widetilde X_a^{\flat}\big)^{W}$（Prop 3.8.2 局部、4.8.1 整体），即 $\widetilde X_a$ 上环面丛的 $W$-不变部分。
5. 用途二（$\delta$ 不变量）：$\delta_a=\dim H^0(\bar X,\mathfrak t\otimes(\pi^{\flat}_{a*}\mathcal O_{\widetilde X_a^{\flat}}/\pi_{a*}\mathcal O_{\widetilde X_a}))^{W}$（Prop 4.9.2），度量的是 cameral 覆盖与其正规化之差。
6. $\widetilde X_a$ 对任意约化群 $G$ 都有定义；谱曲线 $Y_a$（§4.7）是它在线性情形（$G=GL_r$，$\mathfrak t\to\mathfrak t/W$ 为商）下的显式版本，二者不可混同。

## 核心公式

\widetilde X_a=\bar X\times_{\mathfrak c_D,a}\mathfrak t_D

\mathcal A^{\heartsuit}(\bar k)=\{a\in\mathcal A(\bar k)\mid a(\bar X)\not\subset\mathcal D_{G,D}\}

J_a^{\flat}=\Big(\prod_{\widetilde X_a^{\flat}/\bar X}T\times\widetilde X_a^{\flat}\Big)^{W}

\delta_a=\dim H^0\big(\bar X,\ \mathfrak t\otimes(\pi^{\flat}_{a*}\mathcal O_{\widetilde X_a^{\flat}}/\pi_{a*}\mathcal O_{\widetilde X_a})\big)^{W}

## 定理与证明（或缺口）

### Lemme 4.5.1

若 $a\in\mathcal A^{\heartsuit}(\bar k)$，则 $\pi_a:\widetilde X_a\to\bar X$ 是有限平坦态射，一般纤维上是 $W$-主丛，且 $\widetilde X_a$ 是既约曲线。

> 证明状态：**sketch**。原文由 $\mathfrak t_D\to\mathfrak c_D$ 的有限平坦性、$W$ 在正则点上的自由作用与判别式的定义直接推出；此处只记结论与所用条件。

出处：`§4.5，原书 p.67`

### Proposition 4.5.4

设 $\bar\rho:\bar X_{\bar\rho}\to\bar X$ 是有限 étale Galois 连通覆盖，且 $\deg D>2g$。则对任意 $a\in\mathcal A^{\heartsuit}(\bar k)$，曲线 $\widetilde X_{\bar\rho,a}$ 连通。

> 证明状态：**sketch**。证明用 Fulton–Hansen 定理 4.5.5（$\deg D>2g$ 时 $\widetilde X_{\bar\rho,a}$ 的连通性），本卡不重述。

出处：`§4.5，原书 p.68`

### Théorème 4.5.5（Fulton–Hansen）

设 $M,N$ 是 $\bar k$ 上不可约概形，$f:M\to\mathbf P^h$、$g:N\to\mathbf P^h$ 固有，且 $\dim f(M)+\dim g(N)>h$。则纤维积 $M\times_{\mathbf P^h}N$ 连通。

> 证明状态：**cited**。引自 Fulton–Hansen [22, théorème 4.1]，原书只引用不重证；4.5.4 的证明把它用于 $M\to\mathbf P^h$ 的像维数估计。

出处：`§4.5，原书 p.68`

## 常见误解

- cameral 覆盖 $\neq$ 谱曲线：$Y_a$ 只在线性情形（$GL_r$）由 $\mathfrak t\to\mathfrak t/W$ 直接给出；对一般 $G$ 必须走 $\mathfrak t_D\to\mathfrak c_D$ 的 cameral 构造。
- $\mathcal A^{\heartsuit}$ 不保证 $\widetilde X_a$ 光滑，也不保证连通；把「既约」当成「光滑曲线」会让 4.8 的 Néron 模型公式在分歧点失效。
- $W$-主丛只在 $a^*\mathcal D_{G,D}$ 之外成立；在分歧点处 $\pi_a$ 的纤维是 $W$ 的反射子群的轨道，把 $\pi_a$ 当成处处 $W$-主丛是常见错误。
- $D$ 的平方根 $D'$ 不进入 cameral 覆盖（$\mathfrak t_D$ 只用 $D$），它只用于 Kostant–Hitchin 截面 $\epsilon_{D'}$；混淆二者会误以为 $\widetilde X_a$ 依赖 $D'$。
- $\pi_a$ 的分歧除子是 $a^*\mathcal D_{G,D}$，不是 $\mathcal D_{G,D}$ 本身：底空间上 $\mathcal D_{G,D}$ 的像只说明 $a$ 落在判别式轨迹里。

## 相关卡

- [δ 不变量（invariant δ）](../concepts/delta-invariant.md)
- [Hitchin 纤维化（fibration de Hitchin）](../concepts/hitchin-fibration.md)

## 出处（印刷页）

- §4.5 cameral 覆盖的定义与基本性质 / p.67（`工程文件/work/pages/p067.txt:L26-L27`）
  > Le morphisme de gauche qui se déduit de π par changement de base est un morphisme fini et plat avec une action de W .
- §4.5 引理 4.5.1 的证明 / p.68（`工程文件/work/pages/p068.txt:L5-L9`）
  > Démonstration. — Par définition de A♥ , l’intersection Ua de U avec la fibre X × {a} est un ouvert non vide de X̄. Par construction, πa est un W -torseur au-dessus de cet ouvert dense. Puisque πa est un morphisme fini plat, πa∗ OXea est un OX̄ -module sans torsion. S’il est génériquement réduit, il est partout réduit.

> 说明：依据工程 pages/p067.txt–p068.txt（BOOK PAGE 67–68）与 §4.5–§4.9 译文；页码取 pages 文件的 BOOK PAGE，与 SCHEMA §3 B 表所列 48–52 属不同版次编页。
