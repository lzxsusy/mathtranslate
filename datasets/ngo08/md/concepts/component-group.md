# 连通分支群

> `ngo08/concept/component-group` · 轨道 §3.9 · 状态 dev

> **先自测**：Hitchin 纤维的 Picard 叠 $\mathcal P_a$ 有多少连通分支，它们的对偶群如何用环面与 Weyl 群描述？

## 一句话

$\pi_0(\mathcal P_a)$ 是 Hitchin 纤维的 Picard 叠 $\mathcal P_a$ 的分支群：在 $\mathcal A^{\mathrm{ani}}$ 上它有限，其对偶可显式写成 $\widehat T$ 的 $(I_a,W_a)$-不变子群。它把 Hitchin 纤维的连通性、$\kappa$ 的可下降性与内窥分层联系起来。

## 定义

对 $a\in\mathcal A^\heartsuit(\bar k)$，$\mathcal P_a=J_a$ 为 $a$ 处的 Picard 叠；$\pi_0(\mathcal P_a)$ 为其连通分支群。局部地，$\pi_0(J_{a,\bar v})=J_a(\bar{\mathcal O}_v)/J^0_a(\bar{\mathcal O}_v)$，有正合列 $1\to\pi_0(J_{a,v})\to P_{\bar v}(J^0_a)\to P_{\bar v}(J_a)\to1$（3.9.1）。整体地，4.10.2 给出 $\pi_0(\mathcal P'_a)^*\cong\widehat T^{W_a}$、$\pi_0(\mathcal P_a)^*\cong\widehat T^{(I_a,W_a)}$，其中 $(\cdot)^*$ 为“有限生成阿贝尔群 $\leftrightarrow$ 对角化群”的对偶。

**记号**：$\mathcal P_a=J_a$：Picard 叠；$J^0_a$：单位分支；$P_{\bar v}(J_a)=J_a(\bar F_v)/J_a(\bar{\mathcal O}_v)$；$I_a$：$a$ 的支撑（$I$ 的像）；$W_a$：$a$ 处的 Weyl 群；$\widehat T$：对偶环面

## 要点

1. 局部（3.9）：$\pi_0(J_{a,\bar v})=J_a(\bar{\mathcal O}_v)/J^0_a(\bar{\mathcal O}_v)$，且 $1\to\pi_0(J_{a,v})\to P_{\bar v}(J^0_a)\to P_{\bar v}(J_a)\to1$ 正合，故 $\pi_0(J_{a,v})$ 是 $P_{\bar v}(J^0_a)\to P_{\bar v}(J_a)$ 的核，有限。
2. 命题 3.9.2：取定 $\widetilde X_{a,\bar v}$ 在 $\bar\eta_v$ 上的几何点，有典范同构 $\pi_0(P_{\bar v}(J^0_a))^*\cong\widehat T^{\pi_a^\bullet(I_v)}$ 与 $\pi_0(P_{\bar v}(J_a))^*\cong\widehat T^{(\pi_a^\bullet(I_v))}$；第二个对偶只取那些使 $\pi_0(P_{\bar v}(J^0_a))$ 落在 $\widehat H$ 单位分支 Weyl 群中的特征。
3. 整体（4.10.2）：$\pi_0(\mathcal P'_a)^*\cong\widehat T^{W_a}$，$\pi_0(\mathcal P_a)^*\cong\widehat T^{(I_a,W_a)}$；$I_a$ 是 $a$ 的支撑，$W_a$ 为其 Weyl 群，故分支群只依赖于 $(I_a,W_a)$。
4. §5.7：$\pi_0(\mathcal P)$ 沿 5.6.4 的 $(I^*,W^*)$-分层是局部常值的；在 cameral 覆盖 $\widetilde{\mathcal A}$ 上，常值层 $X_*$ 到 $\pi_0(\mathcal P')$ 有典范满射（命题 5.7.1），其核由 $(I^*,W^*)$ 决定。
5. 与 6.1 的关系：$\mathcal A^{\mathrm{ani}}$ 正是 $\pi_0(\mathcal P_a)$ 有限的开集（6.1.1），因此分支群是“各向异性”的定义性对象；在 $\mathcal A^{\mathrm{ani}}$ 外它可能无限。

## 核心公式

$$
1\to\pi_0(J_{a,v})\to P_{\bar v}(J^0_a)\to P_{\bar v}(J_a)\to1
$$

$$
\pi_0(P_{\bar v}(J^0_a))^*\cong\widehat T^{\pi_a^\bullet(I_v)}
$$

$$
\pi_0(\mathcal P'_a)^*\cong\widehat T^{W_a},\qquad \pi_0(\mathcal P_a)^*\cong\widehat T^{(I_a,W_a)}
$$

## 定理与证明（或缺口）

### 3.9.2

在 $\widetilde X_{a,\bar v}$ 于 $\bar\eta_v$ 上取定几何点的前提下，有典范同构 $\pi_0(P_{\bar v}(J^0_a))^*\cong\widehat T^{\pi_a^\bullet(I_v)}$，以及 $\pi_0(P_{\bar v}(J_a))^*\cong\widehat T^{(\pi_a^\bullet(I_v))}$（后者为前者中使 $\pi_0(P_{\bar v}(J^0_a))$ 落入 $\widehat H$ 单位分支 Weyl 群的那些特征）。


出处：`§3.9 / 原书 p.55`

### 4.10.2

对 $a\in\mathcal A^\heartsuit(\bar k)$，$\pi_0(\mathcal P'_a)^*\cong\widehat T^{W_a}$，$\pi_0(\mathcal P_a)^*\cong\widehat T^{(I_a,W_a)}$。


出处：`§4.10 / 原书 p.78–79`

### 5.7.1

在 $\widetilde{\mathcal A}$ 上存在典范满射 $X_*\to\pi_0(\mathcal P')$（常值层），其纤维沿 5.6.4 的分层由 $(I^*,W^*)$ 决定；在 $\mathcal A^{\mathrm{ani}}$ 上该满射的像有限。


出处：`§5.7 / 原书 p.108`

## 常见误解

- $\pi_0(\mathcal P_a)$（整体、$X$ 上）与 $\pi_0(J_{a,v})$（局部、$v$ 处纤维）是不同层次的对象：3.9.1 的正合列把它们连起来，但不能互换或把 $\pi_0(J_{a,v})$ 当成整体分支群（p.54–55）。
- 对偶 $(\cdot)^*$ 是“有限生成阿贝尔群 $\leftrightarrow$ 对角化群”的范畴对偶，不是 Pontryagin 对偶；$\pi_0(\mathcal P_a)^*$ 是 $\widehat T$ 的子群而非商群（p.55）。
- 5.7.1 的描述在 cameral 覆盖 $\widetilde{\mathcal A}$ 上成立，下降到 $\mathcal A$ 需要处理 $\infty_\rho$ 的选择（Remarque 5.7.2），不能直接在 $\mathcal A$ 上写常值层（p.109）。
- $\pi_0(\mathcal P_a)$ 在 $\mathcal A^{\mathrm{ani}}$ 外可能无限，此时 6.1.5 的固有性与 4.10.2 的有限性论证都不适用（p.112）。

## 相关卡

- [仿射 Springer 纤维（fibre de Springer affine）](../concepts/affine-springer-fiber.md)
- [各向异性开集](../concepts/anisotropic-open.md)

## 出处（印刷页）

- §3.9 Composantes connexes de P_v̄(a) / p.54（`工程文件/work/pages/p054.txt:L29-L30`）
  > Dans ce paragraphe, nous allons décrire le groupe des composantes connexes π0 (Pv̄ (a)).
- §3.9 Composantes connexes de P_v̄(a) / p.55（`工程文件/work/pages/p055.txt:L22-L24`）
  > Proposition 3.9.2. — Avec le choix d'un point géométrique de Xea,v̄ au-dessus du point géométrique η̄v de X̄v̄, on a un isomorphisme canonique entre groupes diagonalisables
- §5.7 Description de π0(P) / p.107（`工程文件/work/pages/p107.txt:L31-L32`）
  > Dans ce paragraphe, on va décrire le faisceau π0 (P) le long des strates AI∗ ,W∗ de la stratification 5.6.4.

> 说明：据原书 §3.9（p.54–56）、§4.10（p.78–79）、§5.7（p.107–109）重写；术语按工程 glossary.tsv（groupe des composantes→分支群，composante neutre→单位分支，strates→分层）。
