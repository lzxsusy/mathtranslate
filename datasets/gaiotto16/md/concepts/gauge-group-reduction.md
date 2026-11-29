# 规范群约化

> `gaiotto16/concept/gauge-group-reduction` · 轨道 §D · 状态 dev

> **先自测**：Dirichlet 型边界条件与 Nahm pole 如何把规范群约化？在 BAA 与 BBB 两种扭化下，这些边界条件分别给出什么样的膜，又为什么与 S-对偶的陈述相容？

## 一句话

规范群约化指用 Dirichlet 型边界条件或界面把规范群 $G$ 压到子群 $G'$（或 Levi、或 $Z_\rho(G)$），与全文以 Neumann 型边界条件为主线的做法互补。BAA 扭化下，这类边界条件的膜支撑在 $T^*\mathrm{Bun}(C,G)$ 的纤维上（复拉格朗日子流形）；BBB 扭化下则是点上的 skyscraper sheaf。Nahm pole 情形把 Higgs 场逼进 Slodowy slice，极大嵌入时支撑退化为 Hitchin 纤维化的典范截面——原文用 S-对偶加沿纤维的 T-对偶来陈述这一点。

## 定义

半 BPS Dirichlet 边界条件对联络以及被 $SO(3)_C$ 旋转的三个标量场取 Dirichlet 条件，对被 $SO(3)_H$ 旋转的其余三个标量场取 Neumann 条件（p.50）。在 Higgs 丛语言 $(E,\Phi)$ 里，这类边界条件把丛 $E$ 固定到某个参考 $E_H$、让 $\Phi$ 自由；于是 BAA 膜支撑在 $M_H(C,G)$ 中 $T^*\mathrm{Bun}(C,G)$ 上某点纤维所给出的复拉格朗日子流形上（p.51）。Dirichlet 条件可推广为 $G$ 规范理论与 $G'\subset G$ 规范理论之间的界面，在界面上规范群从 $G$ 约化到 $G'$（p.51）。更强的版本是 Nahm pole：对 $SO(3)_H$ 的三个标量取奇异常条件，用一个嵌入 $\rho:\mathfrak{su}(2)\to\mathfrak g$ 标记；BAA 扭化下这把 Higgs 场逼进 Slodowy slice $S_\rho$，写成 $\Phi=t_+ + \Phi_-$（式 (D.1)）并满足 $[t_-,\Phi_-]=0$（p.51–52）。奇异边界条件把边界整体对称性破到 $G_H=Z_\rho(G)$，即 $\rho$ 在 $G$ 中的中心化子（p.51）。

**记号**：$G$：规范群；$G'\subset G$：约化后的子群；$E_H$：参考丛；$\Phi$：Higgs 场；$M_H(C,G)$：Hitchin 模空间；$\mathrm{Bun}(C,G)$：$G$-丛模空间；$\rho:\mathfrak{su}(2)\to\mathfrak g$：嵌入；$t_\pm,t_0$：$\mathfrak{su}(2)$ 生成元的像；$S_\rho$：Slodowy slice；$Z_\rho(G)$：$\rho$ 的中心化子。

## 要点

1. Dirichlet 型半 BPS 条件：联络与 $SO(3)_C$ 三个标量取 Dirichlet，$SO(3)_H$ 三个标量取 Neumann（p.50）。
2. BAA 扭化：丛固定为 $E_H$、$\Phi$ 自由，膜支撑是 $T^*\mathrm{Bun}(C,G)$ 上点纤维给出的复拉格朗日子流形（p.51）。
3. BBB 扭化：标量取 Dirichlet、固定为 $G_H$ 的 Higgs 场，膜是点 $p$ 处的 skyscraper sheaf（p.51）。
4. 界面版本：$G$ 与 $G'\subset G$ 之间的界面把规范群约化，边界整体对称群是 $G_H=Z_{G'}(G)$；BBB 侧 sheaf 支撑在 $M_H(C,G')$ 嵌入 $M_H(C,G)$ 的图上（p.51）。
5. Nahm pole：嵌入 $\rho$ 标记奇异条件，$\Phi\in S_\rho$，$G_H=Z_\rho(G)$；$\rho$ 为极大嵌入时 BAA 支撑是 Hitchin 纤维化的典范截面，S-对偶一侧是纯 Neumann（BBB 像为整个 Hitchin 模空间的 $\mathcal O$），沿纤维 T-对偶把 $\mathcal O$ 映到该截面（p.52）。

## 核心公式

$$
\Phi=t_+ + \Phi_-,\qquad [t_-,\Phi_-]=0\qquad(\text{D.1, Slodowy slice }S_\rho)
$$

$$
G_H=Z_\rho(G)\quad(\text{边界整体对称群，Nahm pole})
$$

$$
E=E_H\otimes t_0(K_C^{1/2}),\qquad \partial\ \text{与}\ \Phi\ \text{的限制相容}
$$

## 定理与证明（或缺口）

### 原文未编号（极大 Nahm pole 的 S-对偶与典范截面）

若 $\rho$ 为极大嵌入，Nahm pole 的 BAA 膜支撑就是 Hitchin 纤维化的典范截面；S-对偶的极大 Nahm pole 边界条件对偶于纯 Neumann 边界条件，其 BBB 像是整个 Hitchin 模空间的结构层 $\mathcal O$，而沿 Hitchin 纤维的 T-对偶把 $\mathcal O$ 映到典范截面。

> 证明状态：**sketch**。原文以物理的 S-对偶与 T-对偶图像陈述该结论，未给出数学证明；本卡保留其「compatible with S-duality」的语气，不写成已证定理。

出处：`§D.2 Nahm pole boundary conditions and interfaces / 原书 p.52`

## 常见误解

- 不要把规范群约化当成全文主线：原文明确说 Dirichlet-like 条件与 Neumann-like 主线正交，且任何 Dirichlet-like 条件都可改写成 Neumann-like 条件加特定边界自由度（p.50）。
- BAA 与 BBB 的膜图像不同：BAA 是 $T^*\mathrm{Bun}$ 纤维上的复拉格朗日子流形，BBB 是点上的 skyscraper sheaf；不要把一个扭化下的结论搬到另一个（p.51）。
- Nahm pole 一般情形下 BBB 像不是普通的 skyscraper sheaf，而是 Hitchin 模空间奇异轨迹上 skyscraper sheaf 的变体；只有极大嵌入等特殊情形才简化成典范截面（p.52）。
- $G_H=Z_\rho(G)$ 是 Nahm pole 的中心化子；界面情形是 $G_H=Z_{G'}(G)$，两者定义不同，不可混用（p.51–52）。
- S-对偶陈述的方向：极大 Nahm pole 的 S-对偶是纯 Neumann，其 BBB 像是 $\mathcal O$；是 T-对偶沿纤维把 $\mathcal O$ 送到典范截面，顺序与对象都不能对调（p.52）。

## 相关卡

- [U(1) 粒子–涡旋例子](../concepts/u1-particle-vortex.md)

## 出处（印刷页）

- §D.1 Dirichlet boundary conditions / p.50（`工程文件/work/pages/p051.txt:L33-L35`）
  > Half-BPS Dirichlet boundary conditions impose Dirichlet boundary conditions on both the connection and the three scalar ﬁelds rotated by SO(3)C. The remaining three scalar ﬁelds rotated by SO(3)H receive Neumann boundary conditions.
- §D.1 Dirichlet boundary conditions / p.51（`工程文件/work/pages/p052.txt:L4-L7`）
  > In the language of Higgs bundles (E, Φ), the boundary conditions ﬁx the bundle E to some reference EH and let Φ unconstrained. Thus the BAA brane is supported on the complex Lagrangian submanifold in MH(C, G) given by the ﬁber over a point of the co-tangent bundle to Bun(C, G).
- §D.1 Dirichlet boundary conditions / p.51（`工程文件/work/pages/p052.txt:L13-L14`）
  > Dirichlet boundary conditions can be generalized to interfaces between a G gauge theory and a G′ ⊂G gauge theory, at which the gauge group is reduced from G to G′.
- §D.2 Nahm pole boundary conditions and interfaces / p.51（`工程文件/work/pages/p052.txt:L30-L31`）
  > The singular boundary condition breaks the boundary global symmetry to GH = Zρ(G), the commutant of ρ in G.
- §D.2 Nahm pole boundary conditions and interfaces / p.51（`工程文件/work/pages/p052.txt:L33-L34`）
  > In the BAA twist, the singular boundary conditions force the Higgs ﬁeld to lie in a Slodowy slice Sρ.
- §D.2 Nahm pole boundary conditions and interfaces / p.52（`工程文件/work/pages/p053.txt:L11-L15`）
  > This statement is compatible with S-duality: the S-dual of the maximal Nahm pole boundary condition is a pure Neumann boundary condition, whose BBB image is the structure sheaf O of the whole Hitchin moduli space. T-duality along the ﬁbers of the Hitchin ﬁbration indeed maps O to the canonical section of the Hitchin ﬁbration.

> 说明：据原书附录 D（p.50–52）重写，含 §D.1 Dirichlet、§D.2 Nahm pole 与 (D.1)；术语按工程 glossary.tsv（规范群约化、复拉格朗日子流形、Hitchin 纤维化、Slodowy slice）。原文的 S-对偶/T-对偶陈述是物理图像，本卡未升级为定理。
