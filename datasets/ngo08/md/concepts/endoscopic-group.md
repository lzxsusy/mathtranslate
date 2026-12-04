# 内窥群

> `ngo08/concept/endoscopic-group` · 轨道 §1.8, §1.9 · 状态 dev

> **先自测**：给定内窥数据，$H$ 究竟是什么？它和 $G$ 在什么意义下「配对」，而转移 $\nu:\mathfrak{c}_H\to\mathfrak{c}$ 又是从哪里来的？

## 一句话

内窥群 $H$ 是与 $G$ 共享对偶极大环面的拟分裂约化群：它由内窥数据 $(\kappa,\rho_\kappa)$ 经 $o_H(\kappa)$ 决定。其基空间 $\mathfrak{c}_H$ 通过 $\nu:\mathfrak{c}_H\to\mathfrak{c}$ 有限 étale 地覆盖 $\mathfrak{c}^{\mathrm{rs}}$，从而把 $H$ 的正则半单稳定类「转移」为 $G$ 的稳定类。

## 定义

设 $(\kappa,\rho_\kappa)$ 为 $G$ 在 $X$ 上的内窥数据。内窥群是 $X$ 上 $H$ 的拟分裂形式，由 $\mathrm{Out}(H)$-主丛 $\rho_H$ 决定，而 $\rho_H$ 由 $\rho_\kappa$ 经 $o_H(\kappa):\pi_0(\kappa)\to\mathrm{Out}(H)$ 变换群结构得到。等价地：同时把 $\rho_G$ 与 $\rho_H$ 约化到同一个 $\rho_\kappa$，则 $\mathfrak{c}$ 与 $\mathfrak{c}_H$ 分别是 $X_{\rho_\kappa}\times\mathfrak{t}$ 对 $W\rtimes\pi_0(\kappa)$ 与 $W_H\rtimes\pi_0(\kappa)$ 的商；引理 1.9.1 给出 $W_H\rtimes\pi_0(\kappa)\to W\rtimes\pi_0(\kappa)$，于是得 $\nu:\mathfrak{c}_H\to\mathfrak{c}$。

**记号**：$H$：内窥群（$X$ 上拟分裂）；$\hat H$：其对偶；$\nu:\mathfrak{c}_H\to\mathfrak{c}$：转移态射；$W_H\subset W$：$H$ 的 Weyl 群；$\rho_H$：$H$ 的 $\mathrm{Out}(H)$-主丛。

## 要点

1. $\hat T\subset\hat H$ 且 $W_H\subset W$（因 $\kappa\in\hat T$）；这是 $\nu$ 存在的基础，也是两群可比较的原因。
2. $H$ 不必与 $G$ 同秩以外的任何东西相同：$H$ 可以远小于 $G$（如 $\mathrm{SL}_2$ 的内窥群可以是环面），也可以与 $G$ 同构（$\kappa=1$）。
3. $\nu$ 在 $\mathfrak{c}^{\mathrm{rs}}$ 上的限制 $\nu^{\mathrm{rs}}:\mathfrak{c}_H^{G-\mathrm{rs}}\to\mathfrak{c}^{\mathrm{rs}}$ 是有限 étale 的（p.20），纤维大小等于 $[W\rtimes\pi_0(\kappa):W_H\rtimes\pi_0(\kappa)]$。
4. 引理 1.9.2：对 $a_H\in\mathfrak{c}_H^{G-\mathrm{rs}}$（$a=\nu(a_H)$）有 $J_{H,a_H}\cong J_a$，因此 $dt_v$ 可以在两群间搬运。
5. 「内窥群」与「内窥数据」不同：同一 $\kappa$ 配不同 $\rho_\kappa$ 可得不同（但内窥同源）的 $H$。
6. $H$ 是 $X$ 上的群概形而不只是 $F_v$ 上的群：1.11.1 用到 $H(\mathcal{O}_v)$ 与 $1_{\mathfrak{h}_v}$。

## 核心公式

$$
\mathfrak{c}_H=X_{\rho_\kappa}\times^{W_H\rtimes\pi_0(\kappa)}\mathfrak{t},\qquad \mathfrak{c}=X_{\rho_\kappa}\times^{W\rtimes\pi_0(\kappa)}\mathfrak{t}
$$

$$
\nu:\mathfrak{c}_H\to\mathfrak{c},\qquad \nu^{\mathrm{rs}}\ \text{有限 étale}
$$

$$
J_{H,a_H}\cong J_{a}\qquad(a=\nu(a_H))
$$

## 定理与证明（或缺口）

### Lemme 1.9.1

存在典范同态 $W_H\rtimes\pi_0(\kappa)\to W\rtimes\pi_0(\kappa)$，从而有 $\nu:\mathfrak{c}_H\to\mathfrak{c}$。

> 证明状态：**cited**。原书称该引理「立即」（immédiat），未写细节（p.19）；实质是 $W_H\subset W$ 与 $\pi_0(\kappa)$ 在 $\hat T$ 上的共同作用。

出处：`§1.9 / 原书 p.19`

### Lemme 1.9.2

对 $a_H\in\mathfrak{c}_H^{G-\mathrm{rs}}$ 与 $a=\nu(a_H)$，存在典范同构 $J_{H,a_H}\cong J_a$。

> 证明状态：**cited**。原书用 $J=\varepsilon^{*}I$ 的定义与 $\nu$ 的比较给出（p.20），细节从略。

出处：`§1.9 / 原书 p.20`

## 常见误解

- 「内窥群与 $G$ 配对」指共享 $\hat T$ 与 $\nu$，不是同构或同源；$H$ 可以远小于 $G$。
- $\nu$ 只在 $\mathfrak{c}_H^{G-\mathrm{rs}}$ 上是有限 étale；在判别式除子上会分歧，不能当作整体覆盖。
- $\hat H$ 是 $\kappa$ 中心化子的单位分支，不是整个中心化子；$\kappa$ 的中心化子可能有多个分支，取错分支会得到非连通的对偶群。
- 不要把 $\nu$ 与 1.10 的 $\nu^{*}D_G=D_H+2R^G_H$ 混为两个对象：同一个 $\nu$，但前者是态射、后者是除子等式。

## 相关卡

- [内窥数据](../concepts/endoscopic-data.md)
- [转移因子](../concepts/transfer-factor.md)
- [Waldspurger 猜想](../concepts/waldspurger-conjecture.md)

## 出处（印刷页）

- §1.8 Données endoscopiques / p.18（`工程文件/work/pages/p018.txt:L36-L38`）
  > Le groupe endoscopique associé à la donnée endoscopique (κ, ρκ ) est la forme quasi-déployée H sur X de H donnée par le Out(H)-torseur ρH obtenu à partir de ρκ par le changement de groupes de structure oH (κ).

> 说明：据原书 §1.8–§1.9（p.18–20） 重写；术语按工程 glossary.tsv；引文由 pages/p018.txt 逐字抽取（NFC 规范化、换行压平）。
