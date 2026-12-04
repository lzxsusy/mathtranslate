# 点数计数

> `ngo08/concept/point-counting` · 轨道 §8.1 · 状态 dev

> **先自测**：怎样数一个商栈 $[M/P]$ 的 $k$-点，并在加权的版本里仍然得到可用上同调计算的公式？

## 一句话

用 Grothendieck–Lefschetz 迹公式把有限域上栈 $[M/P]$ 的 $k$-点数写成 Frobenius 在支撑上同调上的交错迹，并给出带 $\kappa$ 权重的版本。这是第 8 章全部计数论证的语言框架，把 Hitchin 纤维的几何与局部轨道积分接起来。

## 定义

设 $k=\mathbb F_q$，$M$ 是 $k$ 上有限型概形（或有限型 Deligne–Mumford 叠），$P$ 是有限型交换 $k$-群作用于 $M$，$X=[M/P]$。对 $\sigma$-不变特征 $\kappa:\pi_0(P)\to\overline{\mathbb Q}_\ell^{\times}$，定义 $\kappa$-加权点数 $\sharp X(k)_\kappa=\sum_{x\in X(k)/\sim}\langle \mathrm{cl}(x),\kappa\rangle/\sharp\mathrm{Aut}(x)$，其中 $\mathrm{cl}(x)\in H^1(k,P)$ 是 $\sigma$-共轭类。

**记号**：$M$：被作用的对象；$P$：交换群；$X=[M/P]$：商栈；$\kappa$：$\pi_0(P)$ 的特征；$\sigma$：Frobenius；$q=\sharp k$；$H^n_c$：紧支撑上同调

## 要点

1. 8.1.1：若 $M$ 是 $k$ 上有限型概形，则 $\sharp M(k)=\sum_n(-1)^n\mathrm{tr}(\sigma,H^n_c(M))$（Grothendieck–Lefschetz 迹公式）。
2. 命题 8.1.6（引自 [52, A.3]）：$\sharp P^0(k)\,\sharp X(k)_\kappa=\sum_n(-1)^n\mathrm{tr}(\sigma,H^n_c(M)_\kappa)$，其中 $H^n_c(M)_\kappa$ 是 $\pi_0(P)$ 通过 $\kappa$ 作用的特征子空间。
3. $P^0$ 与 $\pi_0(P)$ 的角色必须分开：例 8.1.7 中 $M=\mathrm{Spec}(k)$、$P$ 有限，得 $\sharp X(k)=1$ 而 $\sharp X(k)_\kappa=0$（非平凡 $\kappa$）；例 8.1.8 中 $P=\mathbb G_m$ 得 $\sharp X(k)=(q-1)^{-1}$。
4. 命题 8.1.13：把 $P$ 换成 $P/\Lambda$（$\Lambda$ 无挠离散、$\sigma$-稳定、使 $M/\Lambda$、$P/\Lambda$ 有限型）后公式不变，且 $H^n_c(M/\Lambda')_{\tilde\kappa}\cong H^n_c(M/\Lambda)_{\tilde\kappa}$；这是把局部有限型情形归到有限型的技术。
5. 推论 8.1.14：若存在 $m$，使一切次数 $m'\ge m$ 的有限扩张 $k'/k$ 上都有 $\sharp P^0(k')\sharp X(k')_\kappa=\sharp P'^0(k')\sharp X'(k')_{\kappa'}$，则在 $k$ 上同样成立；这是“整体等式推出局部等式”的依据。

## 核心公式

$$
\sharp M(k)=\sum_n(-1)^n\mathrm{tr}(\sigma,H^n_c(M))
$$

$$
\sharp X(k)_\kappa=\sum_{x\in X(k)/\sim}\frac{\langle\mathrm{cl}(x),\kappa\rangle}{\sharp\mathrm{Aut}(x)}
$$

$$
\sharp P^0(k)\,\sharp X(k)_\kappa=\sum_n(-1)^n\mathrm{tr}(\sigma,H^n_c(M)_\kappa)
$$

## 定理与证明（或缺口）

### 8.1.6

设 $M$ 为 $k$ 上有限型概形，$P$ 为有限型 $k$-群作用于 $M$，$X=[M/P]$。则 $X(k)$ 只有有限多个同构类、每个对象只有有限个自同构；对任意 $\sigma$-不变特征 $\kappa:\pi_0(P)\to\overline{\mathbb Q}_\ell^{\times}$，有 $\sharp P^0(k)\sharp X(k)_\kappa=\sum_n(-1)^n\mathrm{tr}(\sigma,H^n_c(M)_\kappa)$。

> 证明状态：**cited**。作者引 [52, A.3.1]，本文未重复证明。

出处：`§8.1 / 原书 p.157`

### 8.1.13

在 8.1.9 的有限性假设下，$\sharp P^0(k)\sharp X(k)_\kappa=\sum_n(-1)^n\mathrm{tr}(\sigma,H^n_c(M/\Lambda)_{\tilde\kappa})$，且 $\Lambda'\subset\Lambda$ 取到最大秩时两个特征子空间典范同构。


出处：`§8.1 / 原书 p.160`

### 8.1.14

若两个商栈 $X=[M/P]$、$X'=[M'/P']$ 的加权点数在一切充分大的有限扩张 $k'/k$ 上相等，则在 $k$ 上也相等。

> 证明状态：**cited**。由 8.1.13 与特征子空间在扩域下的稳定性得到，文中未展开。

出处：`§8.1 / 原书 p.161`

## 常见误解

- 不要把 $\sharp X(k)$ 当成 $\sharp(M/P)(k)$：栈的点要按 groupoid 数（除以 $\sharp\mathrm{Aut}(x)$），否则 $P$ 有非平凡稳定化子时会算错；例 8.1.7 给出 $\sharp P/\sharp P=1$ 而不是 $\sharp P$（p.157–158）。
- 命题 8.1.6 左边有因子 $\sharp P^0(k)$，不能漏；把 $\sharp X(k)_\kappa$ 单独写成迹是和式错误（p.157）。
- 只有 $\sigma$-不变的 $\kappa$ 才能定义特征子空间 $H^n_c(M)_\kappa$ 并使 $\sigma$ 作用其上；不 $\sigma$-不变时加权点数的定义仍可写，但上同调解释失效（p.157）。

## 相关卡

- [κ-加权计数](../concepts/kappa-weighted-count.md)
- [乘积公式（formule produit）](../concepts/product-formula.md)
- [SL(2) 局部计算](../concepts/sl2-counting.md)

## 出处（印刷页）

- §8.1 Remarques générales sur le comptage / p.155（`工程文件/work/pages/p155.txt:L33-L36`）
  > D'après la formule de traces de Grothendieck-Lefschetz, le nombre de k-points de M peut être calculé comme une somme alternée de traces de l'élément de Frobenius σ ∈ Gal(k̄/k)
- §8.1 Remarques générales sur le comptage / p.157（`工程文件/work/pages/p157.txt:L34-L36`）
  > Alors la catégorie X(k) a un nombre fini de classes d'isomorphisme d'objets et chaque objet a un nombre fini d'automorphismes.
- §8.1 Remarques générales sur le comptage / p.161（`工程文件/work/pages/p161.txt:L9-L10`）
  > Supposons qu'il existe un entier m tel que pour toute extension k′/k de degré m′ ≥ m, on a

> 说明：据原书 §8.1（p.155–162）重写；术语按工程 glossary.tsv（comptage de points→点数计数，caractère→特征标，champ→叠）。
