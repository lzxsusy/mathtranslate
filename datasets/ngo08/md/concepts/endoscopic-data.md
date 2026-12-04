# 内窥数据

> `ngo08/concept/endoscopic-data` · 轨道 §1.8 · 状态 dev

> **先自测**：给定约化群 $G$，怎样用对偶群 $\hat G$ 中的一个元素 $\kappa$ 和一点上同调数据，指定一个内窥群 $H$ 以及 $H$ 到 $G$ 的转移？

## 一句话

内窥数据是一个二元组 $(\kappa,\rho_\kappa)$：$\kappa$ 是对偶极大环面 $\hat T$ 中的半单元，$\rho_\kappa$ 是 $\pi_0(\kappa)$-主丛，把 $G$ 的 $\mathrm{Out}(G)$-主丛提升到 $\kappa$ 的中心化子上。它编码了「哪个内窥群 $H$ 与 $G$ 的稳定类对应」。

## 定义

设 $\hat G$ 取钉住 $(\hat T,\hat B,\hat x_+)$，$\kappa\in\hat T$。令 $\hat H$ 为 $\kappa$ 在 $\hat G$ 中中心化子的单位分支；$\hat G$ 的钉住诱导 $\hat H$ 的钉住并保持极大环面 $\hat T$。取 $k$ 上分裂约化群 $H$ 使其对偶为 $\hat H$（于是 $\mathrm{Out}(H)=\mathrm{Out}(\hat H)$）。有正合列 $1\to\hat H\to(\hat G\rtimes\mathrm{Out}(G))_\kappa\to\pi_0(\kappa)\to1$，并得同态 $o_H(\kappa):\pi_0(\kappa)\to\mathrm{Out}(H)$、$o_G(\kappa):\pi_0(\kappa)\to\mathrm{Out}(G)$。内窥数据是 $(\kappa,\rho_\kappa)$，其中 $\rho_\kappa$ 是 $\pi_0(\kappa)$-主丛，经 $o_G(\kappa)$ 诱导出 $G$ 的 $\mathrm{Out}(G)$-主丛 $\rho_G$；带点内窥数据还要求 $\rho^{\bullet}_\kappa:\pi_1(X,x)\to\pi_0(\kappa)$ 提升 $\rho^{\bullet}_G$。

**记号**：$\hat G$：对偶群；$\hat T$：$\hat G$ 的极大环面；$\kappa\in\hat T$；$\hat H=(\hat G^{\kappa})^{\circ}$；$\pi_0(\kappa)=(\hat G\rtimes\mathrm{Out}(G))_\kappa/\hat H$；$\rho_\kappa$：$\pi_0(\kappa)$-主丛；$\rho_G$：$G$ 的 $\mathrm{Out}(G)$-主丛。

## 要点

1. $\kappa$ 取在 $\hat T$ 中（不只是 $\hat G$），这保证 $\hat T\subset\hat H$，从而 $H$ 与 $G$ 共享极大环面，$\nu:\mathfrak{c}_H\to\mathfrak{c}$ 才能定义。
2. 内窥群由 $\rho_\kappa$ 经 $o_H(\kappa)$ 得到的 $\mathrm{Out}(H)$-主丛 $\rho_H$ 决定：$H$ 是 $X$ 上某个分裂群的拟分裂形式。
3. $\kappa=1$ 时 $\hat H=\hat G$、$\pi_0(\kappa)=\mathrm{Out}(G)$，内窥数据退化为 $G$ 自身（主内窥数据），对应恒等转移。
4. $\pi_0(\kappa)$ 可能严格小于 $\mathrm{Out}(G)$：$\kappa$ 只保留 $\mathrm{Out}(G)$ 中稳定化 $\kappa$ 的部分。
5. 带点版本 $(\kappa,\rho^{\bullet}_\kappa)$ 是 1.11.1 所需的：没有 $\rho^{\bullet}_\kappa$ 就无法把 $H^1(F_v,J_a)$ 与 $\hat T$ 联系起来（p.18 的警告）。
6. 1.8 的两条定义（1.8.1 与带点 1.8.2）只差 $\rho^{\bullet}_\kappa$ 这一层提升；正合列是二者共同的基础。

## 核心公式

$$
1\to\hat H\to(\hat G\rtimes\mathrm{Out}(G))_\kappa\to\pi_0(\kappa)\to 1
$$

$$
\hat H=(\hat G^{\kappa})^{\circ},\qquad \hat T\subset\hat H
$$

$$
\rho_\kappa\ \rightsquigarrow\ \rho_H\ \text{（经 } o_H(\kappa)\text{）},\qquad H\ \text{由}\ \rho_H\ \text{决定}
$$

## 定理与证明（或缺口）

### Définition 1.8.1

$G$ 在 $X$ 上的内窥数据是二元组 $(\kappa,\rho_\kappa)$，$\kappa\in\hat T$，$\rho_\kappa$ 是 $\pi_0(\kappa)$-主丛，经 $o_G(\kappa)$ 诱导出 $G$ 的 $\mathrm{Out}(G)$-主丛 $\rho_G$。

> 证明状态：**none**。这是定义，无证明。

出处：`§1.8 / 原书 p.18`

### Définition 1.8.2

带点内窥数据是 $(\kappa,\rho^{\bullet}_\kappa)$，其中 $(\kappa,\rho_\kappa)$ 是内窥数据，$\rho^{\bullet}_\kappa:\pi_1(X,x)\to\pi_0(\kappa)$ 是 $\rho^{\bullet}_G$ 在 $o_G(\kappa)$ 之上的提升。

> 证明状态：**none**。这是定义，无证明。

出处：`§1.8 / 原书 p.19`

## 常见误解

- 内窥数据不是「$\kappa$ 的共轭类」：$\kappa$ 固定才使 $\hat H$、$\hat T$ 固定；换 $\kappa$ 的 $\hat G$-共轭会得到同构但不同的数据。
- $\rho_\kappa$ 是 $\pi_0(\kappa)$-主丛而不是 $\pi_0(\hat G)$-主丛；用错群会得到错误的内窥群（见 1.8 的正合列）。
- $H$ 只在 $X$ 上拟分裂、由 $\rho_H$ 决定，不一定是 $k$ 上分裂；说「$H$ 是分裂群」是常见错误。
- $\pi_0(\kappa)$ 依赖于 $\kappa$ 在 $\hat T$ 中的位置：$\kappa$ 越正则，$\pi_0(\kappa)$ 越小，内窥群越大。

## 相关卡

- [内窥群](../concepts/endoscopic-group.md)
- [转移因子](../concepts/transfer-factor.md)

## 出处（印刷页）

- §1.8 Données endoscopiques / p.18（`工程文件/work/pages/p018.txt:L32-L35`）
  > Définition 1.8.1. — Soit G une forme quasi-déployée de G sur X donnée par un Out(G)-torseur ρG . Une donnée endoscopique de G sur X est un couple (κ, ρκ ) avec κ comme ci-dessus et où ρκ est un π0 (κ)-torseur qui induit ρG par le changement de groupes de structure oG (κ).
- §1.8 Données endoscopiques / p.19（`工程文件/work/pages/p019.txt:L5-L8`）
  > Définition 1.8.2. — On appelle donnée endoscopique pointée de G sur X un couple (κ, ρ•κ ) où κ ∈ T̂ et ρ•κ est un homomorphisme ρ•κ : π1 (X, x) → π0 (κ) au-dessus de ρ•G .

> 说明：据原书 §1.8（p.18–19） 重写；术语按工程 glossary.tsv；引文由 pages/p018.txt 逐字抽取（NFC 规范化、换行压平）。
