# 正则半单

> `ngo08/concept/regular-semisimple` · 轨道 §1.4 · 状态 dev

> **先自测**：在 $\mathfrak g$ 的哪些点上中心化子是极大环面？$J_a$ 如何规范地构造？

## 一句话

$\mathfrak g^{\mathrm{rs}}$ 是 Chevalley 态射 $\chi:\mathfrak g\to\mathfrak c$ 在正则半单轨迹 $\mathfrak c^{\mathrm{rs}}$ 上的原像：每个纤维是单个 $G$-轨道，中心化子是极大环面。由此得到只依赖 $a$ 的正则中心化子 $J_a$，它是 §1.7 轨道积分与 §8 全部局部计算的出发点。

## 定义

设 $\chi:\mathfrak g\to\mathfrak c$ 为 Chevalley 态射，$D_G$ 为判别式，$\mathfrak c^{\mathrm{rs}}=\mathfrak c\setminus D_G$ 为正则半单轨迹，$\mathfrak g^{\mathrm{rs}}=\chi^{-1}(\mathfrak c^{\mathrm{rs}})$。对 $\gamma\in\mathfrak g^{\mathrm{rs}}(\bar k)$，中心化子 $I_\gamma$ 是 $G\otimes_k\bar k$ 的极大环面；对 $a\in\mathfrak c^{\mathrm{rs}}(\bar k)$，$\chi^{-1}(a)$ 是单个伴随轨道（1.4）。定义 $J_a=\pi_a\wedge^W T$（1.4.2），其中 $\pi_a:\widetilde S_a\to S=\mathrm{Spec}(\bar k)$ 为 $a$ 处的 cameral 覆盖。

**记号**：$\chi$：Chevalley 态射；$D_G$：判别式；$\mathfrak c^{\mathrm{rs}}$：正则半单轨迹；$I_\gamma$：中心化子；$\pi_a$：$a$ 的 cameral 覆盖；$J_a$：正则中心化子；$W$：Weyl 群

## 要点

1. 1.4：$\gamma\in\mathfrak g^{\mathrm{rs}}(\bar k)$ 时 $I_\gamma$ 是 $G\otimes_k\bar k$ 的极大环面；$a\in\mathfrak c^{\mathrm{rs}}(\bar k)$ 时 $\chi^{-1}(a)$ 是单个伴随轨道（Jordan–Chevalley 分解 + 正则性）。
2. 1.4.1：$I_\gamma$（$\gamma\in\chi^{-1}(a)$）与 $\gamma$ 的选取无关，故得到只依赖 $a$ 的环面；记其模型为 $J_a$。
3. 1.4.2–1.4.3：$J_a=\pi_a\wedge^W T$ 且 $J_a\cong I_x$（引理 1.4.3），$x$ 为 $a$ 的任何正则半单提升；这是 Donagi–Gaitsgory 型“正则中心化子”的规范构造。
4. 1.4.4–1.4.5：有外扭转（$\Theta_\rho$）时改用 $J_a=\pi_{\rho,a}\wedge^{W\rtimes\Theta_\rho}T$，即 cameral 覆盖取 $\rho$-扭转版本。
5. 用途：$a\in\mathfrak c^{\mathrm{rs}}(F_v)$ 才有 $J_a(F_v)$ 与 Haar 测度 $dt_v$，才能定义 $O^\kappa_a$、$SO_a$（§1.7）与 §8.2 的局部计数。

## 核心公式

$$
\mathfrak g^{\mathrm{rs}}=\chi^{-1}(\mathfrak c^{\mathrm{rs}}),\qquad \mathfrak c^{\mathrm{rs}}=\mathfrak c\setminus D_G
$$

$$
J_a=\pi_a\wedge^{W}T
$$

$$
J_a\cong I_x\quad(x\in\chi^{-1}(a)\ \text{正则半单})
$$

## 定理与证明（或缺口）

### 1.4

对 $a\in\mathfrak c^{\mathrm{rs}}(\bar k)$，$\chi^{-1}(a)$ 是单个伴随轨道；对 $\gamma\in\mathfrak g^{\mathrm{rs}}(\bar k)$，$I_\gamma$ 是极大环面。

> 证明状态：**cited**。经典结论（Springer–Steinberg），文中作为已知事实引用，未重复证明。

出处：`§1.4 / 原书 p.13`

### 1.4.3

设 $S$ 为 $X$-概形，$a\in\mathfrak c^{\mathrm{rs}}(S)$，$x\in\mathfrak g^{\mathrm{rs}}(S)$ 为 $a$ 的提升。则 $J_a=\pi_a\wedge^W T$ 与 $I_x$ 有典范同构。


出处：`§1.4 / 原书 p.14`

## 常见误解

- 正则半单（régulier semi-simple）不等于正则（régulier）：$\mathfrak g^{\mathrm{reg}}$ 含正则幂零等非半单元素，$\mathfrak g^{\mathrm{rs}}=\chi^{-1}(\mathfrak c^{\mathrm{rs}})$ 是“正则 $\cap$ 半单”，两者不能混（p.13）。
- $\mathfrak c^{\mathrm{rs}}$ 是 $\mathfrak c$ 中判别式 $D_G$ 的补集，不是 $\mathfrak g$ 中的补集；必须经 $\chi^{-1}$ 才到 $\mathfrak g^{\mathrm{rs}}$（p.13）。
- $J_a\cong I_x$ 只在 $a\in\mathfrak c^{\mathrm{rs}}$ 时成立；$a$ 落到判别式上时 $J_a$ 只是极限对象，与任何单个 $I_x$ 都不同构（p.14）。
- 有外扭转时必须用 1.4.5 的 $\pi_{\rho,a}\wedge^{W\rtimes\Theta_\rho}T$，不能沿用 1.4.2 的 $\pi_a\wedge^W T$（p.14）。

## 相关卡

- [稳定共轭](../concepts/stable-conjugacy.md)

## 出处（印刷页）

- §1.4 Centralisateur régulier semi-simple / p.13（`工程文件/work/pages/p013.txt:L32-L33`）
  > Notons grs l'image réciproque de l'ouvert crs par le morphisme χ : g → c.
- §1.4 Centralisateur régulier semi-simple / p.13（`工程文件/work/pages/p013.txt:L35-L36`）
  > Pour tout γ ∈ grs (k̄), le centralisateur Iγ de γ est un tore maximal de G ⊗k k̄.
- §1.4 Centralisateur régulier semi-simple / p.14（`工程文件/work/pages/p014.txt:L25-L26`）
  > Lemme 1.4.3. — Soient S un X-schéma et a ∈ crs (S) un S-point de crs.

> 说明：据原书 §1.4（p.13–14）重写；术语按工程 glossary.tsv（centralisateur régulier→正则中心化子，tores maximaux→极大环面，morphisme de Chevalley→Chevalley 态射）。
