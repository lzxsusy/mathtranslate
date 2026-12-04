# 各向异性 Hitchin 计数

> `ngo08/concept/anisotropic-counting` · 轨道 §8.4 · 状态 dev

> **先自测**：整体 Hitchin 纤维的商栈点数，如何分解为各闭点处的局部因子之积？

## 一句话

在 $a\in\mathcal A^{\mathrm{ani}}(k)$ 处，商栈 $[\mathcal M_a/\mathcal P'_a]$ 的 $\kappa$-加权点数分解为有限多个局部因子 $[M_v(a)/P_v(J'_a)]$ 的乘积。与 8.1.6 合并即得 Hitchin 纤维上同调迹的乘积公式，是“整体计数 → 局部轨道积分”的关键一步。

## 定义

取 $J'_a\to J_a$ 在非空开集 $U\subset X$ 上同构（其余闭点处取特殊的可除模型），$\mathcal P'_a=P(J'_a)$，$\mathcal M_a$ 为相应 Hitchin 纤维。设 $a\in\mathcal A^{\mathrm{ani}}(k)$、$U=a^{-1}(\mathfrak c^{\mathrm{rs}}_D)$。则 8.4.2 给出 $\sigma$-等变的范畴等价 $[\mathcal M_a/\mathcal P'_a]\simeq\prod_{v\in|X-U|}[M_v(a)/P_v(J'_a)]$，从而加权点数乘开（8.4.3）。

**记号**：$U$：使 $J'_a\simeq J_a$ 的开集；$|X-U|$：补集闭点；$\mathcal P'_a$：$J'_a$ 的 Picard 叠；$(\mathcal P'_a)^0$：单位分支；$\kappa$：$H^1(k,P_v(J'_a))$ 上的特征；$dt_v$：$J'_a(F_v)$ 的 Haar 测度

## 要点

1. 8.4.2：$[\mathcal M_a/\mathcal P'_a]\simeq\prod_{v\in|X-U|}[M_v(a)/P_v(J'_a)]$，与 $\sigma$ 作用相容（作者引 [55, théorème 4.6]，即 4.13.1 的乘积公式）。
2. 8.4.3：若 $J'_a$ 的纤维连通、$\kappa:\pi_0(\mathcal P_a)_\sigma\to\overline{\mathbb Q}_\ell^\times$，则 $\sharp[\mathcal M_a/\mathcal P'_a](k)_\kappa=\prod_{v}\sharp[M_v(a)/P_v(J'_a)](k)_\kappa$。
3. 8.4.4（上同调版）：$\sum_n(-1)^n\mathrm{tr}(\sigma,H^n(\mathcal M_a)_\kappa)=\sharp(\mathcal P'_a)^0(k)\prod_v\sum_n(-1)^n\mathrm{tr}(\sigma,H^n(M_v(a))_{\kappa_v})$，由 8.1.6 与 Künneth 得到。
4. 8.4.5：选 $D|_{X_v}$ 的平凡化与各 $dt_v$ 后，由 8.2.5 得 $\sharp[\mathcal M_v(a)/\mathcal P_v(J'_a)](k)_\kappa=\mathrm{vol}(J'_a(\mathcal O_v),dt_v)O^\kappa_{a_v}(1_{\mathfrak g_v},dt_v)$；与 8.4.4 合并即得 p.177 的公式（原文未编号）。
5. 关键前提是 $a\in\mathcal A^{\mathrm{ani}}$：它保证 $\pi_0(\mathcal P_a)$ 有限、$(\mathcal P'_a)^0$ 为阿贝尔簇，且乘积中只有有限多个因子非平凡（6.1.1、p.175）。

## 核心公式

$$
[\mathcal M_a/\mathcal P'_a]\simeq\prod_{v\in|X-U|}[M_v(a)/P_v(J'_a)]
$$

$$
\sharp[\mathcal M_a/\mathcal P'_a](k)_\kappa=\prod_{v}\sharp[M_v(a)/P_v(J'_a)](k)_\kappa
$$

$$
\sum_n(-1)^n\mathrm{tr}(\sigma,H^n(\mathcal M_a)_\kappa)=\sharp(\mathcal P'_a)^0(k)\prod_v\mathrm{vol}(J'_a(\mathcal O_v),dt_v)O^\kappa_{a_v}(1_{\mathfrak g_v},dt_v)
$$

## 定理与证明（或缺口）

### 8.4.2

设 $U=a^{-1}(\mathfrak c^{\mathrm{rs}}_D)$，则 $[\mathcal M_a/\mathcal P'_a]$ 与 $\prod_{v\in|X-U|}[M_v(a)/P_v(J'_a)]$ 有 $\sigma$-等变的范畴等价。

> 证明状态：**cited**。作者引 [55, théorème 4.6]（4.13.1 乘积公式）并说明等变性的验证。

出处：`§8.4 / 原书 p.175`

### 8.4.3

在 8.4.2 与 $J'_a$ 纤维连通、$\kappa:\pi_0(\mathcal P_a)_\sigma\to\overline{\mathbb Q}_\ell^\times$ 的假设下，$\sharp[\mathcal M_a/\mathcal P'_a](k)_\kappa=\prod_{v}\sharp[M_v(a)/P_v(J'_a)](k)_\kappa$。


出处：`§8.4 / 原书 p.176`

### 8.4.5（p.177 未编号公式）

选 $D$ 的平凡化与 Haar 测度后，$\sum_n(-1)^n\mathrm{tr}(\sigma,H^n(\mathcal M_a)_\kappa)=\sharp(\mathcal P'_a)^0(k)\prod_{v\in|X-U|}\mathrm{vol}(J'_a(\mathcal O_v),dt_v)O^\kappa_{a_v}(1_{\mathfrak g_v},dt_v)$。


出处：`§8.4 / 原书 p.177`

## 常见误解

- 乘积只对 $v\in|X-U|$（$a$ 非正则半单的坏点）取；$U$ 上的局部因子平凡或已吸收进 $(\mathcal P'_a)^0$，把 $|X|$ 全部乘一遍会重复计数（p.175–176）。
- $a$ 必须各向异性（$\pi_0(\mathcal P_a)$ 有限）：否则 $(\mathcal P'_a)^0$ 不再是阿贝尔簇、8.4.4 的迹分解与“有限多个非平凡因子”都要改（p.175、6.1.1）。
- 8.4.3 需要“$J'_a$ 纤维连通”；对 $J_a$ 本身要用 8.2.7 的变体，否则左边应换成 $\mathrm{vol}(J^0_a)$ 且 $\kappa$ 的可下降性条件不同（p.176）。
- 8.4.4 中 $\mathrm{tr}(\sigma,H^n(\mathcal M_a)_\kappa)$ 与 $\sharp(\mathcal P'_a)^0(k)$ 的因子不能吸收进局部因子：$(\mathcal P'_a)^0$ 是整体对象，不是某个 $v$ 的局部体积（p.176）。

## 相关卡

- [各向异性开集](../concepts/anisotropic-open.md)
- [SL(2) 局部计算](../concepts/sl2-counting.md)

## 出处（印刷页）

- §8.4 Comptage dans une fibre de Hitchin anisotrope / p.175（`工程文件/work/pages/p175.txt:L31-L32`）
  > Soit U = a−1 (crs D ) l'image inverse du lieu semi-simple régulier de cD .
- §8.4 Comptage dans une fibre de Hitchin anisotrope / p.176（`工程文件/work/pages/p176.txt:L8-L9`）
  > Supposons que les fibres de Ja′ sont connexes. Pour tout caractère σ-invariant de π0 (Pa )
- §8.4 Comptage dans une fibre de Hitchin anisotrope / p.177（`工程文件/work/pages/p177.txt:L22-L22`）
  > On obtient alors la formule

> 说明：据原书 §8.4（p.175–177）重写；术语按工程 glossary.tsv（comptage→计数，composante neutre→单位分支，groupe des composantes→分支群）。
