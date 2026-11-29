# Neumann 边界条件

> `gaiotto16/concept/neumann-boundary-condition` · 轨道 §2.1 · 状态 dev

> **先自测**：论文所谓 Neumann 边界条件指什么？它保留了什么对称性、对标量场施加什么条件？纯 Neumann 在 BAA/BBB 扭转下分别对应什么膜，S-对偶像又是什么？

## 一句话

论文中的 Neumann-like 半 BPS 边界条件指在边界上保留完整规范对称性的边界条件：4d 规范场可以与任意带 $G$ 整体对称的 3d $\mathcal N=4$ SQFT 耦合。六个标量中，$SO(3)_H$ 的三个取 Dirichlet（等于边界理论的矩映射算符），$SO(3)_C$ 的三个取 Neumann 并充当质量参数。纯 Neumann 的 BAA 像是 Hitchin 纤维化在参考一形式 $t$ 上的整条纤维 $L_t$，BBB 像则是整个 $M_H(C,G)$ 上的结构层；其 S-对偶是正则 Nahm 极点边界条件。

## 定义

Neumann-like 半 BPS 边界条件是在边界上保留完整规范对称性的边界条件；4d 的 $G$ 规范场在边界上可以与任意具有 $G$（Higgs 分支）整体对称性的 3d $\mathcal N=4$ SQFT 耦合（p.8）。六个 SYM 标量的边界条件由规范场的边界条件决定：$SO(3)_H$ 旋转的三个标量取 Dirichlet 边界条件，被设成与 3d 理论的三个 hyper-Kähler 矩映射算符相等；$SO(3)_C$ 旋转的三个标量取 Neumann 边界条件，并充当 3d 理论的质量参数（p.8）。纯 Neumann 是不加任何额外边界自由度的特例（p.8）；一般 Neumann-like 条件可写成“matter interface 与纯 Neumann 的复合”（p.9）。

**记号**：$G_H$：Higgs 分支整体对称群；$G_C$：Coulomb 分支整体对称群；$t\in\mathfrak g_A$：Abelian 部分中的参考一形式；$L_t$：Hitchin 纤维化在 $t$ 上的纤维。

## 要点

1. 定义性特征：边界上保留完整规范对称性，4d 规范场可与任意带 $G$ 整体对称的 3d $\mathcal N=4$ SQFT 耦合（p.8）。
2. 标量条件不是“所有法向导数为零”：$SO(3)_H$ 三个标量取 Dirichlet（=矩映射算符），$SO(3)_C$ 三个取 Neumann（=质量参数）（p.8）。
3. Abelian 因子带来额外的边界 Coulomb 分支整体对称性 $G_C=U(1)^{n_C}$，其流是 Abelian 场强的边界值；度 $d$ 的规范丛给出 $G_C$ 荷 $d$（p.8）。
4. 纯 Neumann 的 BAA 像：Higgs 场取零或 $\mathfrak g_A$ 中参考一形式 $t$，联络不受限，膜支撑在整条 Hitchin 纤维 $L_t$ 上；穿过奇异轨迹时 sigma 模型描述可能不完整（p.9）。
5. 纯 Neumann 的 BBB 像：联络与 Higgs 场均自由，膜支撑在整个 $M_H(C,G)$ 上，本质上是结构层，至多 twist 一个 $\mathrm{Bun}(C,G_C)$ 的点（p.9）。
6. S-对偶像：正则（regular）Nahm 极点边界条件；其 BAA 像是 Hitchin 截面，BBB 像超出 sigma 模型描述范围（p.9）。

## 核心公式

$G_C=U(1)^{n_C}$（$n_C$ 为规范群的 Abelian 因子数，p.8）

$\Phi=0\ \text{或}\ \Phi=t\in\mathfrak g_A,\qquad \mathrm{supp}=\pi^{-1}(t)=L_t\subset M_H(C,G)$（p.9）

$\text{pure Neumann}\ \xrightarrow{\ \text{S-dual}\ }\ \text{regular Nahm pole}$（p.9）

## 常见误解

- 本文的“Neumann”不是 PDE 意义下的 $\partial_n=0$：它指保留完整边界规范对称性，且 $SO(3)_H$ 标量反而取 Dirichlet（p.8）。按字面把六个标量都写成 Neumann 会与原文矛盾。
- 纯 Neumann 的 BAA 像并非总是 $\Phi=0$：可以取 $\Phi=t\in\mathfrak g_A$，膜支撑在 $L_t$；只在 $t=0$ 或非 Abel 部分才写成零（p.9）。
- “pure Neumann”与带边界超多重态的 Neumann-like 条件是两回事：后者是 matter interface 与纯 Neumann 的复合（p.9）。
- S-对偶像为正则 Nahm 极点，而 Nahm 极点是 Dirichlet 的奇异修改——不要反过来说“Neumann 的对偶是 Dirichlet”（p.9）。
- 穿过 Hitchin 模空间奇异轨迹时，BAA 的 sigma 模型描述可能失效，论文明确保留这一点（p.9）。

## 相关卡

- [半 BPS 边界条件](../concepts/half-bps-boundary-condition.md)
- [Wilson 线](../concepts/wilson-line.md)
- [Dirichlet 边界条件](../concepts/dirichlet-boundary-condition.md)
- [Nahm 极点](../concepts/nahm-pole.md)

## 出处（印刷页）

- §2 Neumann-like boundary conditions and matter interfaces / p.8（`工程文件/work/pages/p009.txt:L4-L5`）
  > Neumann-like half-BPS boundary conditions preserve the full gauge symmetry at the boundary.
- §2 Neumann-like boundary conditions and matter interfaces / p.8（`工程文件/work/pages/p009.txt:L7-L12`）
  > The boundary conditions for the six scalar ﬁelds of SYM gauge theory follow from the boundary conditions on the gauge ﬁelds. The three scalar ﬁelds rotated by SO(3)H receive Dirichlet boundary conditions: they are set to equal the three hyper- K¨ahler moment map operators of the N = 4 SQFT. The three scalar ﬁelds rotated by SO(3)C receive Neumann boundary conditions and act as mass parameters for the three-dimensional N = 4 SQFT.
- §2.1 Pure Neumann boundary conditions / p.9（`工程文件/work/pages/p010.txt:L4-L8`）
  > The BAA image of pure Neumann boundary condition sets the Higgs ﬁeld to zero or, more generally, to equal some reference one-form t valued in the Abelian part gA of the gauge Lie algebra. The gauge connection on C is unconstrained and thus the BAA brane is supported on the full ﬁber Lt of the complex integrable system over t in the Hitchin ﬁbration.
- §2.1 Pure Neumann boundary conditions / p.9（`工程文件/work/pages/p010.txt:L15-L19`）
  > The BBB twist of pure Neumann boundary conditions leaves both the connection and the Higgs ﬁeld free to ﬂuctuate. The corresponding BBB brane is thus supported on the whole of MH(C, G). It should be essentially the same as the structure sheaf on MH(C, G), up to the possible twist by a point in Bun(C, GC), interpreted as a choice of line bundle on the torus ﬁbers of the Abelian factors of the Hitchin moduli space.
- §2.1 Pure Neumann boundary conditions / p.8（`工程文件/work/pages/p009.txt:L30-L36`）
  > The main subtlety we need to keep track of occurs if the gauge group contains Abelian factors: the Neumann boundary condition has a dual Abelian boundary Coulomb branch global symmetry GC whose currents are simply the boundary values of the Abelian bulk ﬁeld strengths. Concretely, if the gauge group has nC Abelian factors then GC = U(1)nC. In particular, upon compactiﬁcation on C, conﬁgurations involving a gauge bun- dle of degree d give rise to states or Chan-Paton bundles which carry GC charge d.
- §2.1 Pure Neumann boundary conditions / p.9（`工程文件/work/pages/p010.txt:L27-L28`）
  > Notice that a Neumann-like boundary condition can be realized as the concatena- tion of a matter interface and a pure Neumann boundary condition.

> 说明：中文改写自 arXiv:1609.09030v2 第 2 节与第 2.1 节（印刷页 8–9）；术语依 glossary.tsv（Neumann 边界条件、$G_H/G_C$、Hitchin 模空间、Nahm 极点）。glossary 特别提示本文 Neumann 不是 PDE 意义，已写入 pitfalls。
