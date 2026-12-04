# κ-加权计数

> `ngo08/concept/kappa-weighted-count` · 轨道 §8.2 · 状态 dev

> **先自测**：仿射 Springer 纤维的商栈上的 $\kappa$-加权点数，如何用局部 $\kappa$-轨道积分表示？

## 一句话

在仿射 Springer 纤维的商 $[M_v(a)/P_v(J'_a)]$ 上，$\kappa$-加权点数等于体积因子乘 $\kappa$-轨道积分。这是第 8 章的核心恒等式：它把“数点”与“算轨道积分”等同起来，从而把基本引理的两边放进同一个计数框架。

## 定义

设 $v\in|X|$，$a\in\mathfrak c^\heartsuit(\mathcal O_v)$ 的一般纤维半单正则，$\gamma_0=\epsilon(a)$ 为 Kostant 截面，$M_v(a)=\{g\in G(\bar F_v)/G(\bar{\mathcal O}_v):\mathrm{ad}(g)^{-1}\gamma_0\in\mathfrak g(\bar{\mathcal O}_v)\}$。取 $J'_a\to J_a$ 在一般纤维上同构、特殊纤维连通的模型，$P_v(J'_a)=J'_a(\bar F_v)/J'_a(\bar{\mathcal O}_v)$。则 $\sharp[M_v(a)/P_v(J'_a)](k)_\kappa=\mathrm{vol}(J'_a(\mathcal O_v),dt_v)\,O^\kappa_a(1_{\mathfrak g_v},dt_v)$。

**记号**：$M_v(a)$：仿射 Springer 纤维；$J_a=a^*J$：正则中心化子；$J'_a$：其连通模型；$P_v(J'_a)$：$J'_a(\bar F_v)/J'_a(\bar{\mathcal O}_v)$；$O^\kappa_a$：$\kappa$-轨道积分；$1_{\mathfrak g_v}$：$\mathfrak g(\mathcal O_v)$ 的特征函数

## 要点

1. 引理 8.2.4：若 $J'_a$ 特殊纤维连通，则 $H^1(F_v,J_a)=H^1(k,P_v(J'_a))$；证明用 Steinberg 的 $H^1(\bar F_v,J_a)=0$ 与 Lang 的 $H^1(k,J'_a(\bar{\mathcal O}_v))=0$。
2. 引理 8.2.6：每个对象的类 $\mathrm{cl}(x)$ 落在 $H^1(F_v,I_{\gamma_0})\to H^1(F_v,G)$ 的核中——这是 8.2.5 证明里把 $\xi$ 参数化的关键。
3. 命题 8.2.5（连通情形）：$\sharp[M_v(a)/P_v(J'_a)](k)_\kappa=\mathrm{vol}(J'_a(\mathcal O_v),dt_v)O^\kappa_a(1_{\mathfrak g_v},dt_v)$；证明把 $[M_v(a)/P_v(J'_a)]_\xi(k)$ 化成双陪集 $I_{\gamma_\xi}(F_v)\backslash G(F_v)/G(\mathcal O_v)$ 上的体积和。
4. 命题 8.2.7（$J_a$ 本身）：$\sharp[M_v(a)/P_v(J_a)](k)_\kappa=\mathrm{vol}(J^0_a(\mathcal O_v),dt_v)O^\kappa_a(1_{\mathfrak g_v},dt_v)$；若 $\kappa$ 不来自 $H^1(k,P_v(J_a))$，则 $O^\kappa_a=0$。证明用 $1\to\pi_0(J_{a,v})\to P_v(J^0_a)\to P_v(J_a)\to1$ 与 8.1.7 同型的群论计数。
5. 推论 8.2.10：$\sum_n(-1)^n\mathrm{tr}(\sigma,H^n([M_v(a)/\Lambda])_\kappa)=\mathrm{vol}(J^{\flat,0}_a(\mathcal O_v),dt_v)O^\kappa_a(1_{\mathfrak g_v},dt_v)$，其中 $J^{\flat,0}_a$ 是 Néron 模型的单位分支——这是 8.1.13 与 8.2.5 的合并。

## 核心公式

$$
\sharp[M_v(a)/P_v(J'_a)](k)_\kappa=\mathrm{vol}(J'_a(\mathcal O_v),dt_v)\,O^\kappa_a(1_{\mathfrak g_v},dt_v)
$$

$$
\sharp[M_v(a)/P_v(J_a)](k)_\kappa=\mathrm{vol}(J^0_a(\mathcal O_v),dt_v)\,O^\kappa_a(1_{\mathfrak g_v},dt_v)
$$

$$
\sum_n(-1)^n\mathrm{tr}(\sigma,H^n([M_v(a)/\Lambda])_\kappa)=\mathrm{vol}(J^{\flat,0}_a(\mathcal O_v),dt_v)\,O^\kappa_a(1_{\mathfrak g_v},dt_v)
$$

## 定理与证明（或缺口）

### 8.2.5

设 $J'_a$ 特殊纤维连通，$\kappa:H^1(F_v,J_a)\to\overline{\mathbb Q}_\ell^\times$，$\kappa$ 也记其在 $H^1(k,P_v(J'_a))$ 上的对应。则加权点数等于 $\mathrm{vol}(J'_a(\mathcal O_v),dt_v)O^\kappa_a(1_{\mathfrak g_v},dt_v)$，$dt_v$ 为 $J_a(F_v)$ 的任一 Haar 测度。


出处：`§8.2 / 原书 p.164–167`

### 8.2.7

对 $\kappa:H^1(k,P_v(J_a))\to\overline{\mathbb Q}_\ell^\times$ 及其诱导的 $H^1(F_v,J_a)$ 上的特征，$\sharp[M_v(a)/P_v(J_a)](k)_\kappa=\mathrm{vol}(J^0_a(\mathcal O_v),dt_v)O^\kappa_a(1_{\mathfrak g_v},dt_v)$；若 $\kappa$ 不来自 $H^1(k,P_v(J_a))$，则 $O^\kappa_a(1_{\mathfrak g_v},dt_v)=0$。


出处：`§8.2 / 原书 p.167–170`

### 8.2.10

对 $\kappa:H^1(F_v,J_a)\to\overline{\mathbb Q}_\ell^\times$ 与 8.1.9 型的无挠 $\sigma$-稳定 $\Lambda\subset P_v(J^0_a)$，有 $\sum_n(-1)^n\mathrm{tr}(\sigma,H^n([M_v(a)/\Lambda])_\kappa)=\mathrm{vol}(J^{\flat,0}_a(\mathcal O_v),dt_v)O^\kappa_a(1_{\mathfrak g_v},dt_v)$。


出处：`§8.2 / 原书 p.170–171`

## 常见误解

- $\kappa$ 有两个层次：$H^1(k,P_v(J_a))$ 上的与 $H^1(F_v,J_a)$ 上的；后者经前者的像得到。若 $\kappa$ 不在像中，$\kappa$-轨道积分为 $0$，但这不意味着加权点数为 $0$ 的论证可以反过来用（p.167）。
- 体积因子随所用模型而变：用 $J'_a$ 时是 $\mathrm{vol}(J'_a(\mathcal O_v))$，用 $J_a$ 时是 $\mathrm{vol}(J^0_a(\mathcal O_v))$；两者相差 $\sharp P^0_v(J^0_a)(k)$，不能混用（8.2.5 与 8.2.7，p.167、p.171）。
- 8.2.5 需要“$J'_a$ 特殊纤维连通”；对 $J_a$ 本身该假设一般不成立，必须走 8.2.7 的比较论证，不能直接套 8.2.5（p.167）。

## 相关卡

- [点数计数](../concepts/point-counting.md)
- [稳定轨道积分](../concepts/stable-orbital-integral.md)

## 出处（印刷页）

- §8.2 Comptage dans une fibre de Springer affine / p.164（`工程文件/work/pages/p164.txt:L24-L25`）
  > Le nombre de k-points avec la κ-pondération de [Mv (a)/Pv (Ja′ )] peut alors s'exprimer comme suit
- §8.2 Comptage dans une fibre de Springer affine / p.167（`工程文件/work/pages/p167.txt:L14-L16`）
  > Le comptage direct du nombre de k-points du quotient [Mv (a)/Pv (Ja )] s'avère très pénible. Il est plus économique de passer par la comparaison avec le cas connexe.
- §8.2 Comptage dans une fibre de Springer affine / p.170（`工程文件/work/pages/p170.txt:L23-L25`）
  > En appliquant les résultats généraux de 8.1 à la situation présente, on obtient une interprétation cohomologique des intégrales orbitales stables et des κ-intégrales orbitales.

> 说明：据原书 §8.2（p.163–171）重写；术语按工程 glossary.tsv（κ-intégrale orbitale→κ-轨道积分，modèle de Néron→Néron 模型，composante neutre→单位分支）。
