# 几何稳定化（stabilisation géométrique）

> `ngo08/concept/geometric-stabilization` · 轨道 §6.4 · 状态 dev

> **先自测**：Hitchin 纤维化在 $\widetilde{\mathcal A}_H$ 附近的行为，为什么逐项等于内窥群 $H$ 的 Hitchin 纤维化？移位 $2r$ 与扭 $r$ 由什么几何量决定？

## 一句话

几何稳定化定理是全文的主定理：内窥数据 $(\kappa,\rho^\bullet_\kappa)$ 给出闭浸入 $\tilde\nu:\widetilde{\mathcal A}_H\to\widetilde{\mathcal A}_G$，其余维为 $r^G_H(D)=(\sharp\Phi-\sharp\Phi_H)\deg(D)/2$；定理 6.4.3 断言 $\tilde\nu^*$ 把 $\kappa$-等特征的各向异性 Hitchin 复形（移位 $2r^G_H(D)$、扭 $r^G_H(D)$）送到内窥群 $H$ 侧的复形，且两侧半单化后同构。它是「几何」的稳定化：不是把轨道稳定化，而是把 Hitchin 纤维化的复形沿内窥闭浸入作移位分解。

## 定义

设 $(\kappa,\rho^\bullet_\kappa)$ 是 $G$ 的内窥数据（§1.8），$H$ 为相应的内窥群。由 6.3.4，存在闭浸入 $\tilde\nu:\widetilde{\mathcal A}_H\to\widetilde{\mathcal A}_G$，其余维为 $r^G_H(D)=(\sharp\Phi-\sharp\Phi_H)\deg(D)/2$。记 $f^{\mathrm{ani}}:\mathcal M^{\mathrm{ani}}\to\mathcal A^{\mathrm{ani}}$ 为各向异性 Hitchin 纤维化，$\overline{\mathbb Q}_\ell$ 为常层。定理 6.4.3 断言存在同构 $\tilde\nu^*\big(\bigoplus_n{}^pH^n(f^{\mathrm{ani}}_*\overline{\mathbb Q}_\ell)_\kappa\big)[2r^G_H(D)](r^G_H(D))\cong\bigoplus_n{}^pH^n(f^{\mathrm{ani}}_{H,*}\overline{\mathbb Q}_\ell)_{\mathrm{st}}$，其中下标 $\mathrm{st}$ 表示半单化（semi-simplification），两边的复合形在 $\widetilde{\mathcal A}^{\mathrm{ani}}\otimes\bar k$ 上都是半单的。

**记号**：$\kappa\in\widehat T$ 是 $\mathbb X_*$ 的特征标（§6.4 的 $\kappa$，与 §1.7 内窥数据的 $\kappa$ 同名异实）；$(\cdot)_\kappa$ 取 $\kappa$-等特征直和项；$[2r](r)$ 为 Tate 移位与扭；$r^G_H(D)$ 同时是余维与移位量。

## 要点

1. $r^G_H(D)=(\sharp\Phi-\sharp\Phi_H)\deg(D)/2$ 有双重身份：它是 $\widetilde{\mathcal A}_H\subset\widetilde{\mathcal A}_G$ 的余维，也是复形的移位量；两者相等是定理能成立的核心。
2. $\kappa$-等特征部分：$\bigoplus_n{}^pH^n(f^{\mathrm{ani}}_*\overline{\mathbb Q}_\ell)_\kappa$ 是总复形的直和项；由命题 6.3.7，其支集在 $\widetilde{\mathcal A}_\kappa=\bigsqcup\widetilde{\mathcal A}_{H'}$（$H'$ 跑遍内窥群）。
3. 定理只断言半单化后同构（下标 $\mathrm{st}$）：原复合形可能带非半单扩张，去掉扩张才得到干净等式——这正是需要分解定理与纯性的原因。
4. 证明的主线：支撑定理 7.6.6 先把支集锁定在 $\widetilde{\mathcal A}_H$，再用 6.x 的局部内窥匹配逐纤维比较，最后用纯性说明两边都半单。
5. 配合 Lefschetz 迹公式（第 8 章）取 $k$-点上的迹，即得 Langlands–Shelstad 基本引理 1.11.1 的稳定轨道积分等式；这是全文的最终目标。
6. 名字是「几何稳定化定理」，不是「稳定化过程」：stable/semi-simple 指复形的半单化，与群作用的轨道稳定化子无关。

## 核心公式

r^G_H(D)=\frac{(\sharp\Phi-\sharp\Phi_H)\deg(D)}{2}

\tilde\nu^*\bigoplus_n{}^pH^n(f^{\mathrm{ani}}_*\overline{\mathbb Q}_\ell)_\kappa\,[2r^G_H(D)](r^G_H(D))\ \cong\ \bigoplus_n{}^pH^n(f^{\mathrm{ani}}_{H,*}\overline{\mathbb Q}_\ell)_{\mathrm{st}}

\widetilde{\mathcal A}_\kappa=\bigsqcup_{H'}\widetilde{\mathcal A}_{H'}

## 定理与证明（或缺口）

### Théorème 6.4.3（几何稳定化）

存在同构 $\tilde\nu^*\big(\bigoplus_n{}^pH^n(f^{\mathrm{ani}}_*\overline{\mathbb Q}_\ell)_\kappa\big)[2r^G_H(D)](r^G_H(D))\cong\bigoplus_n{}^pH^n(f^{\mathrm{ani}}_{H,*}\overline{\mathbb Q}_\ell)_{\mathrm{st}}$，即两个分次 perverse 层的半单化同构。

> 证明状态：**sketch**。证明自 §6.4 之后展开（调用第 7 章的支撑定理 7.6.6 定支集，再做内窥匹配与纯性比较）；本卡只记主陈述与路线。

出处：`§6.4，原书 p.120`

### Proposition 6.3.7（$\widetilde{\mathcal A}_\kappa$ 的分解）

$\widetilde{\mathcal A}_\kappa$ 是内窥群 $\widetilde{\mathcal A}_H$ 的不交并，$H$ 跑遍与 $(\kappa,\rho^\bullet_\kappa)$ 关联的内窥群。

> 证明状态：**sketch**。证明见 §6.3（用 6.3.5 的单值群包含与 $\Theta_\rho$-等变性）；本卡只记陈述。

出处：`§6.3，原书 p.117`

## 常见误解

- 不要读成「稳定化过程」：这里的 stabilisation 是复形的半单化（semi-simplification），不是群作用轨道的稳定化子，也不是 GIT 的稳定化。
- 等式只在 $\widetilde{\mathcal A}^{\mathrm{ani}}$（各向异性部分）上、且只在半单化后成立；在全 $\mathcal A$ 上或对原复合形逐项写同构都是错的。
- $r^G_H(D)$ 是余维/移位量，不是 $\widetilde{\mathcal A}_H$ 的维数；对 $H=G$ 它退化为 $0$，但定理本身不覆盖 $H=G$ 的恒等情形（此时两边平凡相等）。
- $\kappa$ 在 §6.4 是 $\mathbb X_*$ 的特征标，与 §1.7 内窥数据的 $\kappa$（决定内窥群的那个特征标）同名异实；译稿的术语表对此有专门提示，写卡时须标明。
- 定理推出 1.11.1 需要额外的迹公式输入（Lefschetz 迹、测试函数的匹配），不能直接从 6.4.3 的几何同构读出数值等式。

## 相关卡

- [仿射 Springer 纤维（fibre de Springer affine）](../concepts/affine-springer-fiber.md)
- [各向异性开集](../concepts/anisotropic-open.md)
- [支撑定理（théorème du support）](../concepts/support-theorem.md)

## 出处（印刷页）

- §6.4 几何稳定化定理的陈述 / p.120（`工程文件/work/pages/p120.txt:L31-L32`）
  > Théorème 6.4.3. — Il existe un isomorphisme entre les semi-simplifications des faisceaux pervers gradués
- §6.3 $\widetilde{\mathcal A}_\kappa$ 的内窥分解 / p.117（`工程文件/work/pages/p117.txt:L21-L23`）
  > Proposition 6.3.7. — Le fermé Ãκ de 6.2.3 est la réunion disjointe indexée par l’ensemble des données endoscopiques pointées (κ, ρ•κ ) des fermés ÃH pour les groupes endoscopiques H associés à (κ, ρ•κ ).

> 说明：依据工程 pages/p119.txt–p120.txt（BOOK PAGE 119–120）与 §6.4 译文；页码取 pages 文件的 BOOK PAGE，与 SCHEMA §3 B 表所列 52 属不同版次编页。
