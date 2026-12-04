# 各向异性开集

> `ngo08/concept/anisotropic-open` · 轨道 §6.1 · 状态 dev

> **先自测**：在 Hitchin 底空间的哪个开集上，Picard 叠的分支群有限、从而 Hitchin 态射固有且纤维的栈是 DM 栈？

## 一句话

$\mathcal A^{\mathrm{ani}}$ 是 Hitchin 底空间 $\mathcal A$ 中使 $\pi_0(\mathcal P_a)$ 有限的点组成的开集，等价于 $X_*$ 的 $W_\psi$-余不变量有限。在其上 Hitchin 态射变为固有、$\mathcal M^{\mathrm{ani}}$ 成为分离光滑有限型的 Deligne–Mumford 栈——这是第 6 章纯性、$\kappa$-分解与稳定化定理的舞台。

## 定义

设 $\Psi$ 为 $\mathcal A$ 的支撑集（5.5），对 $\psi\in\Psi$ 记 $W_\psi$ 为 $I_\psi$ 的 Weyl 群。令 $\Psi^{\mathrm{ani}}=\{\psi\in\Psi: (X_*)^{W_\psi}=0\}$（等价于 $W_\psi$-余不变量 $X_*/(\cdot)$ 有限），$\mathcal A^{\mathrm{ani}}=\bigsqcup_{\psi\in\Psi^{\mathrm{ani}}}\mathcal A_\psi$。它由 5.6.2 是 $\mathcal A$ 的开子集；记 $\mathcal M^{\mathrm{ani}}$、$\mathcal P^{\mathrm{ani}}$ 为相应的限制，$f^{\mathrm{ani}}:\mathcal M^{\mathrm{ani}}\to\mathcal A^{\mathrm{ani}}$ 为 Hitchin 态射的限制。

**记号**：$\mathcal A$：Hitchin 底空间；$\Psi$：$\mathcal A$ 的支撑集；$W_\psi$：$I_\psi$ 的 Weyl 群；$X_*$：$T$ 的余特征标群；$\mathcal P_a=J_a$ 为 Picard 叠的纤维；$f^{\mathrm{ani}}$：限制后的 Hitchin 态射

## 要点

1. 定义 6.1：$\Psi^{\mathrm{ani}}$ 是使 $W_\psi$-余不变量 $X_*/(X_*)^{W_\psi}$ 有限的 $\psi$；由 5.6.2 对应 $\mathcal A$ 的开子集 $\mathcal A^{\mathrm{ani}}$，且它包含 $\mathcal A^\diamondsuit$（4.6.1：中心无分裂环面且 $\deg D>2g$ 时非空）。
2. 引理 6.1.1：$\mathcal A^{\mathrm{ani}}(\bar k)=\{a\in\mathcal A^\heartsuit(\bar k):\pi_0(\mathcal P_a)\text{ 有限}\}$；等价地 $W_\psi$-不变量 $(X_*)^{W_\psi}=0$。
3. 引理 6.1.2：若 $a\in\mathcal A^{\mathrm{ani}}(\bar k)$ 且 $(E,\varphi)$ 为其上的 Higgs 丛，则 $\mathrm{Aut}(E,\varphi)$ 有限且既约（Faltings 的半稳定约化论证）。
4. 命题 6.1.5：$f^{\mathrm{ani}}:\mathcal M^{\mathrm{ani}}\to\mathcal A^{\mathrm{ani}}$ 固有；$\mathcal M^{\mathrm{ani}}$ 与 $\mathcal P^{\mathrm{ani}}$ 是分离、光滑、有限型的 Deligne–Mumford 栈，$\mathcal P^{\mathrm{ani}}\to\mathcal A^{\mathrm{ani}}$ 是相对 Picard 叠。
5. 命题 6.1.4（Faltings）：$\mathcal A^{\mathrm{ani}}$ 上的全部 Higgs 丛 $(E,\varphi)$ 都稳定；这是 6.1.5 中可应用 Faltings 的 valuative criterion 的稳定性前提。

## 核心公式

$$
\Psi^{\mathrm{ani}}=\{\psi\in\Psi:\ (X_*)^{W_\psi}=0\}
$$

$$
\mathcal A^{\mathrm{ani}}=\bigsqcup_{\psi\in\Psi^{\mathrm{ani}}}\mathcal A_\psi
$$

$$
\mathcal A^{\mathrm{ani}}(\bar k)=\{a\in\mathcal A^\heartsuit(\bar k):\ \pi_0(\mathcal P_a)\ \text{有限}\}
$$

## 定理与证明（或缺口）

### 6.1.1

对 $a\in\mathcal A^\heartsuit(\bar k)$，$a\in\mathcal A^{\mathrm{ani}}(\bar k)$ 当且仅当 $\pi_0(\mathcal P_a)$ 有限，当且仅当 $(X_*)^{W_\psi}=0$（$\psi$ 为 $a$ 的支撑）。


出处：`§6.1 / 原书 p.112`

### 6.1.5

限制后的 Hitchin 态射 $f^{\mathrm{ani}}$ 固有；$\mathcal M^{\mathrm{ani}}$、$\mathcal P^{\mathrm{ani}}$ 为分离光滑有限型 DM 栈，$\mathcal P^{\mathrm{ani}}$ 在 $\mathcal A^{\mathrm{ani}}$ 上是相对 Picard 叠。


出处：`§6.1 / 原书 p.113`

### 6.1.4

在 $\mathcal A^{\mathrm{ani}}$ 上，任一 Higgs 丛 $(E,\varphi)$ 都是稳定的。

> 证明状态：**cited**。作者称由 Faltings 的论证得到，本文只述结论（p.113）。

出处：`§6.1 / 原书 p.113`

## 常见误解

- 这里的“各向异性”指 $\pi_0(\mathcal P_a)$ 有限 / 环面部分不分裂，不是某个二次型或环面在实数域上的各向异性；不要与“各向同性”（isotrope）混用（p.112）。
- $\mathcal A^{\mathrm{ani}}$ 是开集但通常不是全部 $\mathcal A$：只在 $\deg D>2g$ 且中心无分裂环面时才有 $\mathcal A^\diamondsuit\subset\mathcal A^{\mathrm{ani}}$；一般 $\deg D$ 下它可能空（4.6.1）。
- 6.1.5 的固有性不能只由 $\mathcal A^{\mathrm{ani}}$ 的定义得到，必须用 6.1.4（稳定性）+ Faltings 的半稳定约化 valuative criterion（p.113）。
- $\mathcal P^{\mathrm{ani}}\to\mathcal A^{\mathrm{ani}}$ 是 DM 栈而不是概形；把 $\pi_0(\mathcal P_a)$ 当成概形的连通分支会忽略商栈的稳定化子（p.112–113）。

## 相关卡

- [各向异性 Hitchin 计数](../concepts/anisotropic-counting.md)
- [连通分支群](../concepts/component-group.md)
- [几何稳定化（stabilisation géométrique）](../concepts/geometric-stabilization.md)
- [稳定轨道积分](../concepts/stable-orbital-integral.md)

## 出处（印刷页）

- §6.1 L'ouvert anisotrope / p.111（`工程文件/work/pages/p111.txt:L41-L43`）
  > Considérons le sous-ensemble Ψani de Ψ des éléments ψ ∈ Ψ tels que le groupe des Wψ -coinvariants de X∗ est un groupe fini.
- §6.1 L'ouvert anisotrope / p.112（`工程文件/work/pages/p112.txt:L14-L15`）
  > Lemme 6.1.1. — Aani (k̄) est le sous-ensemble de A♥ (k̄) formés des points a ∈ A♥ (k̄) tels que π0 (Pa ) est fini.
- §6.1 L'ouvert anisotrope / p.113（`工程文件/work/pages/p113.txt:L5-L7`）
  > La restriction Pani du champ de Picard P à Aani est un champ de Deligne-Mumford séparé lisse de type fini au-dessus de Aani.

> 说明：据原书 §6.1（p.111–113）与第 6 章导言重写；术语按工程 glossary.tsv（ouvert anisotrope→各向异性开集，champ de Deligne-Mumford→Deligne–Mumford 叠，coinvariants→余不变量）。
