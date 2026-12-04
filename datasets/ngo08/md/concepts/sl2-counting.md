# SL(2) 局部计算

> `ngo08/concept/sl2-counting` · 轨道 §8.3 · 状态 dev

> **先自测**：当 $d_v(a)=2$、$c_v(a)=0$ 时，仿射 Springer 纤维的商栈点数能否显式算出？

## 一句话

在 $d_v(a)=2$、$c_v(a)=0$ 的最简情形，仿射 Springer 纤维是一条 $\mathbb P^1$ 链，$P_v(J_a)$-商上的 $\kappa$-加权点数化为一维环面 $A_{\pm\alpha}$ 的点数：$\sharp[M_v(a)/P_v(J_a)](k)_\kappa=\sharp A_{\pm\alpha}(k_v)^{-1}q^{\deg v}$。这是 Labesse–Langlands 的 SL(2) 计算在本文框架中的重做，也是 §8.6 处理“简单 $\kappa$-积分”的模型。

## 定义

设 $v\in|X|$ 闭点，$a\in\mathfrak c(\mathcal O_v)$ 的一般纤维半单正则，$d_v(a)=\deg_v(a^*D_G)$，并设 $d_v(a)=2$、$c_v(a)=0$。则 $\dim M_v(a)=1$（Bezrukavnikov，3.7.5）；唯一一对根 $\pm\alpha$ 满足 $r_{\pm\alpha}(\gamma_0)=1$，其余零。令 $Z_{\pm\alpha}=\ker\alpha\subset T$，$A_{\pm\alpha}=T/Z_{\pm\alpha}$ 为一维环面，$G_{\pm\alpha}$ 为 $\{\pm\alpha\}$ 生成的子群。则 $M_v(a)$ 是以 $\varepsilon_v^\lambda$ 与 $\varepsilon_v^{\lambda-\alpha^\vee}$ 为端点的 $\mathbb P^1$ 链，$P_v(J_a)$ 经 $A_{\pm\alpha}$ 作用。

**记号**：$d_v(a)=\deg_v(a^*D_G)$：判别式次数；$c_v(a)$：分歧不变量；$\gamma_0=\epsilon(a)$：Kostant 截面；$T^\bullet=I_{\gamma_0}$：极大环面；$A_{\pm\alpha}=T/Z_{\pm\alpha}$；$\kappa\in\widehat T^\sigma$：挠特征

## 要点

1. 8.3 的假设 $d_v(a)=2$、$c_v(a)=0$ 保证 $M_v(a)$ 是一维的（3.7.5），且 $c_v(a)=0$ 使 $T^\bullet$ 不分歧；根赋值 $r_a:\Phi\to\mathbb N$ 满足 $d_v(a)=\sum_\alpha r_\alpha(\gamma_0)$，故唯一 $\pm\alpha$ 带 $r=1$。
2. 8.3.3：$\mathrm{Gal}(\bar k_v/k_v)$ 稳定 $\{\pm\alpha\}$，可下降得 $G_{\pm\alpha}$、$Z_{\pm\alpha}$、$A_{\pm\alpha}$；8.3.5 给出正合列 $1\to A_{\pm\alpha}(\bar k)\to P_{\bar v}(J_a)(\bar k)\to X_*(T)\to1$。
3. 引理 8.3.6：$M_{\bar v}(a)(\bar k)$ 的每个元素唯一写成 $g=\varepsilon_v^\lambda U_\alpha(x\varepsilon_v^{-1})$；引理 8.3.7：$A_{\pm\alpha,\bar v}$ 在轨道 $\mathcal O_\lambda$ 上单可迁，边界为 $\varepsilon_v^\lambda$ 与 $\varepsilon_v^{\lambda-\alpha^\vee}$，故纤维是 $\mathbb P^1$ 链（即 torseur 沿 $\mathbb P^1$ 的收缩）。
4. 命题 8.3.8：若 $\kappa\in\widehat T^\sigma$ 是挠元且 $\kappa(\alpha^\vee)\neq1$，则 $\sharp[M_v(a)/P_v(J_a)](k)_\kappa=\sharp A_{\pm\alpha}(k_v)^{-1}q^{\deg v}$；证明归到 $k_v=k$，用 $P$ 在 $M^{\mathrm{reg}}$ 上单可迁，回到 8.1.15 的计数。
5. 该计算是 §8.6 的局部模型：非标准基本引理的证明对每个 $v$ 把 $\kappa$-积分化为这种 $\dim=1$ 的情形（对 $\mathrm{SL}(2)$ 的 Labesse–Langlands 计算）。

## 核心公式

$$
\sharp[M_v(a)/P_v(J_a)](k)_\kappa=\sharp A_{\pm\alpha}(k_v)^{-1}q^{\deg v}
$$

$$
d_v(a)=\deg_v(a^*D_G)=\sum_{\alpha\in\Phi}r_\alpha(\gamma_0)
$$

$$
1\to A_{\pm\alpha}(\bar k)\to P_{\bar v}(J_a)(\bar k)\to X_*(T)\to1
$$

## 定理与证明（或缺口）

### 8.3.4

存在典范同态 $J_a\to T$，其在 $\bar{\mathcal O}_v$-点上的像等于复合同态 $T(\bar{\mathcal O}_v)\to T(\bar k)\xrightarrow{\alpha}\mathbb G_m(\bar k)$ 的核。


出处：`§8.3 / 原书 p.172`

### 8.3.8

在 $d_v(a)=2$、$c_v(a)=0$ 下，对挠特征 $\kappa\in\widehat T^\sigma$ 且 $\kappa(\alpha^\vee)\neq1$，有 $\sharp[M_v(a)/P_v(J_a)](k)_\kappa=\sharp A_{\pm\alpha}(k_v)^{-1}q^{\deg v}$。


出处：`§8.3 / 原书 p.174–175`

## 常见误解

- $\sharp A_{\pm\alpha}(k_v)$ 依赖于 $A_{\pm\alpha}$ 的分裂性：分裂时 $\sharp A=q-1$，非分裂（$k_v$ 上的范数一子群）时 $\sharp A=q+1$；不能一律写成 $q-1$（p.175）。
- 条件 $\kappa(\alpha^\vee)\neq1$ 不能去掉：当 $\kappa(\alpha^\vee)=1$ 时 $\kappa$ 通过 $\alpha^\vee$ 的像因子化，8.3.8 的公式不成立，计数落入 8.1.15 的另一支（p.174）。
- “SL(2)”指由 $\{\pm\alpha\}$ 生成的秩 1 子群 $G_{\pm\alpha}$ 及其环面 $A_{\pm\alpha}$，不是假设 $G=\mathrm{SL}(2)$；$G$ 仍是一般约化群（p.171–172）。
- $d_v(a)=2$ 与 $c_v(a)=0$ 是两个独立假设：前者定维数，后者定不分歧；$c_v(a)\neq0$ 时 $J_a$ 的模型与 $M_v(a)$ 的结构都要改（p.171）。

## 相关卡

- [各向异性 Hitchin 计数](../concepts/anisotropic-counting.md)
- [点数计数](../concepts/point-counting.md)

## 出处（印刷页）

- §8.3 Un cas très simple / p.171（`工程文件/work/pages/p171.txt:L25-L27`）
  > Soit a ∈ c(Ov ) dont l'image dans c(Fv ) est régulière et semi-simple. Soit dv (a) = degv (a∗ DG ) ∈ N. Nous allons supposer que dv (a) = 2 et cv (a) = 0.
- §8.3 Un cas très simple / p.171（`工程文件/work/pages/p171.txt:L28-L29`）
  > D'après la formule de Bezrukavnikov cf. 3.7.5, la dimension de la fibre de Springer affine Mv (a) est alors égale à un.
- §8.3 Un cas très simple / p.173（`工程文件/work/pages/p173.txt:L28-L29`）
  > Les points fixes du tore de dimension un A±α,v̄ dans Mv̄ sont ǫλv .

> 说明：据原书 §8.3（p.171–175）重写；术语按工程 glossary.tsv（fibre de Springer affine→仿射 Springer 纤维，groupe des composantes→分支群，torseur→挠子）。
