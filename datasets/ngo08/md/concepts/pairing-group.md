# 配对群

> `ngo08/concept/pairing-group` · 轨道 §4.16 · 状态 dev

> **先自测**：根数据同源的两个群如何共享 Hitchin 底空间，其 Picard 叠之间有什么关系？

## 一句话

配对群是根数据同源的两个约化群 $G_1$、$G_2$（1.12.5）：它们共享 Hitchin 底空间 $\mathcal A$，而其 Picard 叠之间存在诱导单位分支同源的 $\mathcal A$-叠同态 $\mathcal P_1\to\mathcal P_2$（4.16.1）。这是 Waldspurger 非标准基本引理把两个群的 Hitchin 纤维化放在一起比较的几何基础。

## 定义

设 $G_1,G_2$ 为 $X$ 上分裂约化群，根数据 $(T_1,\Phi_1,\Delta_1)$ 与 $(T_2,\Phi_2,\Delta_2)$ 同源。令 $\mathrm{Out}_{12}$ 为同时稳定 $\Phi_1,\Delta_1$ 与 $X_*(T_2),\Phi_2,\Delta_2$ 的自同构群；对 $\mathrm{Out}_{12}$-主丛 $\rho_{12}$ 作扭转，得到拟分裂形式 $G_1,G_2$，这样的对 $(G_1,G_2)$ 称为配对群（1.12.5）。1.12.6 给出 $\mathfrak t_1\cong\mathfrak t_2$ 与 $\mathfrak c_{G_1}\cong\mathfrak c_{G_2}$，故 $\mathcal A_1=\mathcal A_2$。

**记号**：$G_1,G_2$：配对的两个群；$\mathrm{Out}_{12}$：同时稳定两套根数据的自同构群；$\rho_{12}$：$\mathrm{Out}_{12}$-主丛；$\mathcal P_i=P(J_{G_i})$：Picard 叠；$J^0_{G_i}$：单位分支

## 要点

1. 1.12.5 定义配对：$G_1,G_2$ 分裂、根数据同源，经 $\mathrm{Out}_{12}$-扭转得拟分裂形式；1.12.6 断言 $\mathfrak t_1\cong\mathfrak t_2$、$\mathfrak c_{G_1}\cong\mathfrak c_{G_2}$（好剩余特征下），于是 Hitchin 底空间相同。
2. 4.16：$f_1,f_2:\mathcal M_i\to\mathcal A$ 之间没有直接态射，关系发生在 Picard 叠层面：$\mathcal P_1\to\mathcal P_2$ 的单位分支同源。
3. 命题 4.16.1：存在 $\mathcal A$-叠同态 $\mathcal P_1\to\mathcal P_2$，诱导单位分支之间的同源。证明用 $J^0_{G_1}\cong J^0_{G_2}$（2.4.7），乘以足够大的可除整数 $N$ 把 $J_{G_1}\to J_{G_2}$ 延拓为 $\mathcal P_1\to\mathcal P_2$，核与余核有限。
4. 用途：§8.8 中把 $G_1$、$G_2$ 的 Hitchin 纤维化比较化为 $\mathcal P_1$、$\mathcal P_2$ 单位分支的同源比较；阿贝尔簇同源给出同点数，从而 $\sharp P_1^0(k)=\sharp P_2^0(k)$（8.8.5）。

## 核心公式

$$
\mathfrak t_1\cong\mathfrak t_2,\qquad \mathfrak c_{G_1}\cong\mathfrak c_{G_2}
$$

$$
\mathcal P_1\longrightarrow\mathcal P_2\quad(\text{单位分支上是同源})
$$

$$
\sharp P_1^0(k)=\sharp P_2^0(k)\quad(\text{同源阿贝尔簇在有限域上点数相同})
$$

## 定理与证明（或缺口）

### 1.12.5–1.12.6

$G_1,G_2$ 分裂且根数据同源时，经 $\mathrm{Out}_{12}$-主丛扭转得到的拟分裂对称为配对；此时 $\mathfrak t_1\cong\mathfrak t_2$ 且 $\nu:\mathfrak c_{G_1}\cong\mathfrak c_{G_2}$ 在好剩余特征下成立。


出处：`§1.12 / 原书 p.25–26`

### 4.16.1

设 $G_1,G_2$ 配对。则存在 $\mathcal A$-叠同态 $\mathcal P_1\to\mathcal P_2$，它在单位分支上诱导同源 $\mathcal P^0_1\to\mathcal P^0_2$。


出处：`§4.16 / 原书 p.90–91`

## 常见误解

- “配对”不是“对偶”：Langlands 对偶群是 $\widehat G$（1.12.3 的根数据对偶），配对群是两个根数据同源的群，二者是不同概念，术语不能互换（p.24–25）。
- $\mathcal P_1\to\mathcal P_2$ 只是叠同态，在单位分支上是同源，一般不是同构；$f_1,f_2$ 的纤维本身并不同构（p.90）。
- 4.16.1 的构造需先固定同源 $\psi_*:X_*(T_1)\to X_*(T_2)$，否则 $\mathfrak t_1\cong\mathfrak t_2$ 无规范选择；换 $\psi_*$ 会改 $\mathrm{Out}_{12}$-扭转（p.25、p.90）。
- 1.12.6 的 $\mathfrak c_{G_1}\cong\mathfrak c_{G_2}$ 只在好剩余特征下成立；一般特征下的 fppf 商版本需另引（p.26）。

## 相关卡

- [Waldspurger 猜想](../concepts/waldspurger-conjecture.md)

## 出处（印刷页）

- §4.16 Le cas des groupes appariés / p.90（`工程文件/work/pages/p090.txt:L38-L40`）
  > Soient G1 et G2 deux X-schémas en groupes appariés au sens de 1.12.5. On a alors un isomorphisme cG1 = cG2 cf. 1.12.6.
- §4.16 Le cas des groupes appariés / p.90（`工程文件/work/pages/p090.txt:L46-L49`）
  > Proposition 4.16.1. — Il existe un homomorphisme entre A-champs de Picard P1 → P2 qui induit une isogénie entre leurs composantes neutres.
- §1.12 Le lemme fondamental non standard / p.25（`工程文件/work/pages/p025.txt:L38-L39`）
  > Les couples des formes quasi-déployées obtenus par ce procédé sont appelés appariés.

> 说明：据原书 §1.12（p.24–27）与 §4.16（p.90–91）重写；术语按工程 glossary.tsv（groupes appariés→配对群，isogénie→同源，composante neutre→单位分支）。
