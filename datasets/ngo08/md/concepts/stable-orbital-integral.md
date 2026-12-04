# 稳定轨道积分

> `ngo08/concept/stable-orbital-integral` · 轨道 §1.7 · 状态 dev

> **先自测**：$\kappa$-轨道积分取平凡特征时是什么，它与稳定共轭类上的求和、以及基本引理的转移等式如何对应？

## 一句话

稳定轨道积分 $SO_a$ 是 $\kappa$-轨道积分在 $\kappa=1$（平凡特征）时的特例，即在 $a$ 的稳定共轭类上对所有 $G(F_v)$-共轭类求和。它是 Langlands–Shelstad 基本引理（定理 1.11.1）的右边，也是 $\kappa$-加权点数在 $\kappa$ 平凡时的几何对应物。

## 定义

设 $\gamma\in\mathfrak g(F_v)$ 半单，$I_\gamma$ 为中心化子，$dt_v$ 为 $I_\gamma(F_v)$ 的 Haar 测度，$f$ 为 $\mathfrak g(F_v)$ 上局部常值紧支撑函数。轨道积分 $O_\gamma(f,dt_v)=\int_{I_\gamma(F_v)\backslash G(F_v)}f(\mathrm{ad}(g)^{-1}\gamma)\,dg_v/dt_v$；对 $a\in\mathfrak c(F_v)$ 正则半单，$\kappa$-轨道积分 $O^\kappa_a(f,dt_v)=\sum_\gamma\langle\mathrm{inv}(\gamma_0,\gamma),\kappa\rangle O_\gamma(f,dt_v)$（1.7.1），$\gamma$ 跑稳定类中的共轭类，$\gamma_0=\epsilon(a)$ 为 Kostant 截面。取 $\kappa=1$ 即得稳定轨道积分 $SO_a(f,dt_v)$。

**记号**：$O_\gamma$：轨道积分；$SO_a=O^{\kappa=1}_a$：稳定轨道积分；$dt_v$：$J_a(F_v)$/$I_\gamma(F_v)$ 的 Haar 测度；$1_{\mathfrak g_v}$：$\mathfrak g(\mathcal O_v)$ 的特征函数；$\Delta_G(a)=q^{-\deg(a^*D_G)/2}$

## 要点

1. 定义 1.7.1 的 $O^\kappa_a$ 是 $\kappa=1$ 时化归为 $SO_a$：特征标因子 $\langle\mathrm{inv}(\gamma_0,\gamma),\kappa\rangle$ 消失，只剩稳定类上的共轭类求和（p.17–18）。
2. 定理 1.11.1（Langlands–Shelstad，Lie 代数形式）：$O^\kappa_a(1_{\mathfrak g_v},dt_v)=q^{r^G_{H,v}(a_H)}SO_{a_H}(1_{\mathfrak h_v},dt_v)$，其中 $r^G_{H,v}(a_H)=\deg_v(a_H^*R^G_H)$；这是本文的主定理，不是假设。
3. 1.11.3 的等价改写：$\Delta_G(a)O^\kappa_a(1_{\mathfrak g_v},dt_v)=\Delta_H(a_H)SO_{a_H}(1_{\mathfrak h_v},dt_v)$，$\Delta_G(a)=q^{-\deg(a^*D_G)/2}$；这个形式的判别式因子是 $\kappa$-积分与稳定积分之间的“转移”。
4. 8.2.5 在 $\kappa=1$ 时给出几何解释：$\sharp[M_v(a)/P_v(J'_a)](k)=\mathrm{vol}(J'_a(\mathcal O_v),dt_v)SO_a(1_{\mathfrak g_v},dt_v)$；即稳定轨道积分可由仿射 Springer 纤维的商栈点数算出（p.164、p.170–171）。
5. 8.2.10 的上同调版把体积因子换成 Néron 模型单位分支 $J^{\flat,0}_a$ 的体积，得到 $\sum_n(-1)^n\mathrm{tr}(\sigma,H^n([M_v(a)/\Lambda]))_\kappa=\mathrm{vol}(J^{\flat,0}_a(\mathcal O_v),dt_v)O^\kappa_a(1_{\mathfrak g_v},dt_v)$。

## 核心公式

$$
O_\gamma(f,dt_v)=\int_{I_\gamma(F_v)\backslash G(F_v)}f(\mathrm{ad}(g)^{-1}\gamma)\,dg_v/dt_v
$$

$$
O^\kappa_a(f,dt_v)=\sum_\gamma\langle\mathrm{inv}(\gamma_0,\gamma),\kappa\rangle O_\gamma(f,dt_v)
$$

$$
SO_a(f,dt_v)=O^{\kappa=1}_a(f,dt_v)
$$

$$
\Delta_G(a)O^\kappa_a(1_{\mathfrak g_v},dt_v)=\Delta_H(a_H)SO_{a_H}(1_{\mathfrak h_v},dt_v)
$$

## 定理与证明（或缺口）

### 1.11.1

设 $a\in\mathfrak c(F_v)$ 正则半单，$H$ 为 $G$ 的内窥群，$a_H$ 为相应的稳定共轭类。则 $O^\kappa_a(1_{\mathfrak g_v},dt_v)=q^{r^G_{H,v}(a_H)}SO_{a_H}(1_{\mathfrak h_v},dt_v)$，其中 $r^G_{H,v}(a_H)=\deg_v(a_H^*R^G_H)$ 且 $R^G_H$ 为 $H$ 的 $G$-正则表示。

> 证明状态：**cited**。本文主定理；证明经 6.4.3 与 §8.5–8.6，卡内只引陈述。

出处：`§1.11 / 原书 p.23`

### 1.7.1

$\kappa$-轨道积分 $O^\kappa_a(f,dt_v)=\sum_\gamma\langle\mathrm{inv}(\gamma_0,\gamma),\kappa\rangle O_\gamma(f,dt_v)$ 与 $\gamma_0=\epsilon(a)$、$dt_v$ 的选取无关（在相应换测度下），且 $\kappa=1$ 时等于稳定轨道积分。


出处：`§1.7 / 原书 p.17–18`

## 常见误解

- $SO_a$ 不是“稳定化后的另一种积分”，它就是稳定类上的普通轨道积分和；$\kappa\neq1$ 时才有特征标权重，二者不能互称（p.17–18）。
- 归一化要一致：$G(\mathcal O_v)$ 的体积取 $1$（1.7 开头），换 $dt_v$ 会同时改变 $\mathrm{vol}$ 因子与 $O_\gamma$；8.2 的等式两边的测度必须是同一个 $dt_v$（p.164、p.170）。
- 不要把 $\Delta_G(a)$ 丢掉：1.11.1 与 1.11.3 两个形式差一个 $q^{-\deg(a^*D_G)/2}$，前者用 $\kappa$-积分、后者用判别式修正后的积分，混用会得到差一个幂次的错误等式（p.23）。
- $\kappa$ 必须 $\sigma$-不变，否则特征标因子在 $H^1$ 上的取值不一致，$O^\kappa_a$ 的共轭类求和没有良定义（p.17）。

## 相关卡

- [各向异性开集](../concepts/anisotropic-open.md)
- [κ-加权计数](../concepts/kappa-weighted-count.md)

## 出处（印刷页）

- §1.7 Intégrales orbitales / p.17（`工程文件/work/pages/p017.txt:L40-L41`）
  > Pour tout γ comme ci-dessus, pour toute fonction localement constante f à support compact sur g(Fv ), on peut alors définir l'intégrale orbitale
- §1.7 Intégrales orbitales / p.18（`工程文件/work/pages/p018.txt:L5-L6`）
  > où γ parcourt l'ensemble des classes de G(Fv )-conjugaison dans la classe stable de caractéristique a
- §1.11 Énoncé du lemme fondamental / p.23（`工程文件/work/pages/p023.txt:L21-L21`）
  > Théorème 1.11.1. — Avec les notations ci-dessus, on a l'égalité

> 说明：据原书 §1.7（p.17–18）、§1.11（p.23）与 §8.2 的 κ=1 情形重写；术语按工程 glossary.tsv（intégrale orbitale stable→稳定轨道积分，classe stable→稳定类，section de Kostant→Kostant 截面）。
