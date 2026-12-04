# 支撑定理（théorème du support）

> `ngo08/concept/support-theorem` · 轨道 §7.1, §7.6 · 状态 dev

> **先自测**：Hitchin 纤维上支持层的支集为什么被「$\delta$ 与余维的比较」完全锁定？这个不等式从哪里来，又为什么恰好够用来证明基本引理？

## 一句话

支撑定理是全文的核心技术陈述：设 $f:M\to S$ 满足 §7.1 的假设（光滑有限型、固有平坦、几何纤维既约，光滑交换连通群 $P$ 作用且稳定化子仿射，$T_{Q_\ell}(P)$ 可极化），$\delta_Z$ 为支集 $Z$ 上 $\delta$ 的最小值。若几何单反常层 $K$ 的支集满足 $\delta_Z\ge\operatorname{codim}Z$，则 $Z$ 必是某个层片 $S_\sigma$ 的闭包（7.1.5）。在 Hitchin 情形取 $S=\mathcal A^{\mathrm{ani}}$、$Z=\widetilde{\mathcal A}_H$，得到 7.6.6：支集一旦落在 $\widetilde{\mathcal A}_H$ 内、又不落在其坏轨迹内，就只能等于 $\widetilde{\mathcal A}_H$ 本身。

## 定义

§7.1 的假设（7.1.1–7.1.4）：$S,M$ 是 $\bar k$ 上有限型光滑概形，$f:M\to S$ 固有、平坦、几何纤维既约；光滑交换连通群概形 $P$ 作用在 $M$ 上、稳定化子仿射；Tate 模 $T_{Q_\ell}(P)=H^{2d-1}(g_!Q_\ell)(d)$ 可极化。记 $\operatorname{Irr}(M/S)$ 为纤维不可约分支构成的构造性层，$\pi_0(U/S)$ 为开子集 $U\subset M$ 上的连通分支层。$S\otimes\bar k=\bigsqcup_\sigma S_\sigma$ 是使 $\operatorname{Irr}$ 与 $\pi_0(U/S)$ 都局部常的层片分解；$\delta_s=\dim R_s$ 由 Chevalley 分解 $1\to R_s\to P_s\to A_s\to1$ 给出。对闭子概形 $Z\subset S$，$\delta_Z=\min_{z\in Z}\delta_z$（在 $Z$ 的某个非空开集上取到）。定理 7.1.5 与推论 7.1.6 是主陈述；7.6.6 是 Hitchin 各向异性情形的版本。

**记号**：$K=i_*j_{!*}L[\dim Z]$：支集为 $Z$ 的几何单反常层（$j$ 为 $Z$ 的开密集合入，$i$ 为闭入）；$\delta$-正则：对一切 $\delta$ 有 $\operatorname{codim}_S(S_\delta)\ge\delta$；$Q_\ell^{Irr}(-d)$ 为 $Irr$ 对应的 $\ell$-进层。

## 要点

1. $\operatorname{Irr}(M/S)$ 与 $\pi_0(U/S)$ 是构造层片的两个基本层：前者记录纤维的不可约分支，后者记录连通分支；层片 $S_\sigma$ 就是使两者同时局部常的局部闭子集。
2. $\delta_Z$ 在 $Z$ 的某个非空开集上取到（$\delta$ 上半连续），故 $\delta_Z$ 是「支集上最正则处」的 $\delta$，而不是最大值——这使不等式 $\delta_Z\ge\operatorname{codim}Z$ 可判。
3. 7.1.5 的证明路线：$f$ 的纯性 + 分解定理把 $K$ 写成 $Rf_*\bar Q_\ell$ 的直和项，再用 $\delta$ 的上半连续性与支集的余维比较；关键是 $\delta$ 沿 $S_\delta$ 的跳跃被 $f$ 的纤维维数控制。
4. 推论 7.1.6：若 $S$ 是 $\delta$-正则的（所有 $\delta$ 层满足 $\operatorname{codim}\ge\delta$），则每个几何单反常层的支集都是层片闭包——Hitchin 的 $\mathcal A^{\mathrm{ani}}$ 正是这种情形，这是第 6 章能应用支撑定理的前提。
5. 7.6.6（Hitchin 版）：$K$ 是 $\bigoplus_n{}^pH^n(f^{\mathrm{ani}}_*\bar Q_\ell)_\kappa$ 的几何单因子；若 $\operatorname{supp}K\subset\widetilde{\mathcal A}_H$ 但 $\operatorname{supp}K\not\subset\widetilde{\mathcal A}_H^{\mathrm{bad}}$，则 $\operatorname{supp}K=\widetilde{\mathcal A}_H$。这把「支集识别」化为「避开坏轨迹」这一局部条件。
6. 定理的中文名按 glossary 用「支撑定理」，但 support 一词在层论语境译「支集」：正文写「$K$ 的支集」，不写「支持」。

## 核心公式

\delta_Z=\min_{z\in Z}\delta_z

\delta_Z\ge\operatorname{codim}Z\ \Longrightarrow\ Z=\overline{S_\sigma}\ \text{（某层片）}

K=i_*j_{!*}L[\dim Z],\qquad \operatorname{supp}K=Z

Q_\ell^{Irr(M/S)}(-d)\cong R^{2d}f_!Q_\ell(d)

S\ \text{是}\ \delta\text{-正则的}\iff \forall\delta:\ \operatorname{codim}_S(S_\delta)\ge\delta

## 定理与证明（或缺口）

### Théorème 7.1.5（支撑定理）

在 §7.1 的假设下（$P$ 作用于 $M$ 且稳定化子仿射，$T_{Q_\ell}(P)$ 可极化），设 $K$ 是支集为 $Z$ 的几何单反常层。若 $\delta_Z\ge\operatorname{codim}_S Z$，则 $Z=\overline{S_\sigma}$ 是某层片的闭包。

> 证明状态：**sketch**。证明用 $f$ 的纯性、分解定理与 $\delta$ 的上半连续性把支集的余维与 $\delta$ 的跳跃比较，细节自 §7.2 起；本卡只记主陈述与路线。

出处：`§7.1，原书 p.124`

### Corollaire 7.1.6

若 $S$ 是 $\delta$-正则的，则任一几何单反常层的支集都是层片闭包。

> 证明状态：**sketch**。由 7.1.5 直接推出：$\delta$-正则性给出 $\delta_Z\ge\operatorname{codim}Z$ 对一切 $Z$ 成立。

出处：`§7.1，原书 p.125`

### Théorème 7.6.6（Hitchin 情形）

设 $K$ 是 $\bigoplus_n{}^pH^n(f^{\mathrm{ani}}_*\bar Q_\ell)_\kappa$ 的几何单因子。若 $\widetilde{\mathcal A}_H\supset\operatorname{supp}K\not\subset\widetilde{\mathcal A}_H^{\mathrm{bad}}$，则 $\operatorname{supp}K=\widetilde{\mathcal A}_H$。

> 证明状态：**sketch**。由 7.1.5 应用于 $S=\mathcal A^{\mathrm{ani}}$、$Z=\widetilde{\mathcal A}_H$，并用 6.3.4 的闭浸入与 $\delta$ 的显式计算；本卡不重述。

出处：`§7.6，原书 p.153`

## 常见误解

- 方向不能反：条件是 $\delta_Z\ge\operatorname{codim}Z$（支集足够「正则」），不是 $\le$；反向不等式对任意子概形都平凡，不能推出层片性。
- $\delta_Z$ 是支集上 $\delta$ 的最小值，不是 $\delta(\eta_Z)$ 之外的某个平均值；用错会得到过强的结论。
- $\delta_a$（Hitchin 纤维的不变量，§4.9）与 $\delta_s$（稳定化子仿射部分的维数，§7.1）是同一记号家族的不同对象；写卡与讲解时必须指明是哪一个。
- 支撑定理是 perverse 层的陈述；对普通（非 perverse）层只有 7.1.7 的类比，条件与结论都不同。
- 7.6.6 的 $\widetilde{\mathcal A}_H^{\mathrm{bad}}$ 不能省：只假设 $\operatorname{supp}K\subset\widetilde{\mathcal A}_H$ 时，支集可能是 $\widetilde{\mathcal A}_H$ 的某个真子层片。

## 相关卡

- [几何稳定化（stabilisation géométrique）](../concepts/geometric-stabilization.md)

## 出处（印刷页）

- §7.1 支撑定理的假设（7.1.1–7.1.4） / p.122（`工程文件/work/pages/p122.txt:L5-L7`）
  > Soient S et M deux k-schémas de type fini lisses et f : M → S un morphisme propre, plat et à fibres géométriques réduites.
- §7.1 局部 δ 与层片 / p.123（`工程文件/work/pages/p123.txt:L26-L27`）
  > Pour tout point géométrique s ∈ S, notons δs = dim(Rs ) la dimension de la partie affine de Ps .
- §7.6.6 Hitchin 情形（支集识别） / p.153（`工程文件/work/pages/p153.txt:L45-L47`）
  > Supposons que le support de K est contenu dans ÃH mais n’est pas contenu dans Ãbad H . Alors il est égal à ÃH .

> 说明：依据工程 pages/p122.txt–p125.txt、p129.txt、p153.txt（BOOK PAGE 122–125、129、153）与 §7.1、§7.6 译文；页码取 pages 文件的 BOOK PAGE，与 SCHEMA §3 B 表所列 96–102、117–119 属不同版次编页。
