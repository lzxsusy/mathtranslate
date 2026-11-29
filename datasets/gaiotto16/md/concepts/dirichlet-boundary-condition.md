# Dirichlet 边界条件

> `gaiotto16/concept/dirichlet-boundary-condition` · 轨道 §D.1 · 状态 dev

> **先自测**：Dirichlet 边界条件在论文中固定哪些场、保留哪些自由度？它在 BAA 与 BBB 扭转下分别给出什么膜？它与局部系统、Nahm 极点及 S-对偶有什么关系？

## 一句话

论文中的半 BPS Dirichlet 边界条件把联络与 $SO(3)_C$ 的三个标量固定，而 $SO(3)_H$ 的三个标量取 Neumann；其边界整体对称性为 $G_H=G$。BAA 扭转下它固定丛 $E$ 为参考丛 $E_H$、让 $\Phi$ 自由，膜支撑在 $T^*\mathrm{Bun}(C,G)$ 上一点的纤维；BBB 扭转下它连 Higgs 场也固定，边界值须满足 Hitchin 方程并给出 $M_H$ 中的点 $p$，膜是 $p$ 处的 skyscraper sheaf。它对应的几何 Langlands 对象是局部系统，S-对偶像 $\vee D$ 对应 Hecke 特征层。

## 定义

半 BPS Dirichlet 边界条件对联络和 $SO(3)_C$ 旋转的三个标量施以 Dirichlet 条件；$SO(3)_H$ 旋转的其余三个标量取 Neumann 条件；Dirichlet 边界条件具有整体对称性 $G_H=G$（p.50）。在 BAA 扭转中，给出 $C$ 上 Higgs 场的两个标量取 Neumann、可在边界自由涨落，但 $C$ 上的联络被固定为某个背景联络，可视为 $G_H$ 的整体对称联络（p.50–51）。用 Higgs 丛 $(E,\Phi)$ 的语言，边界条件把 $E$ 固定为参考丛 $E_H$ 而让 $\Phi$ 不受限，故 BAA 膜支撑在 $T^*\mathrm{Bun}(C,G)$ 上一点的纤维这一复拉格朗日子流形上（p.51）。

**记号**：$D$：Dirichlet 边界条件；$E_H$：参考 $G_H$ 丛；$p\in M_H(C,G)$：边界数据给出的点；$\mathcal O_p$：$p$ 处 skyscraper sheaf。

## 要点

1. 场的内容：联络与 $SO(3)_C$ 三个标量取 Dirichlet，$SO(3)_H$ 三个标量取 Neumann；整体对称性为 $G_H=G$（p.50）。
2. BAA 扭转：两个 Higgs 标量取 Neumann、$C$ 上联络固定为背景联络；等价地 $E=E_H$ 固定而 $\Phi$ 自由，支撑为 $T^*\mathrm{Bun}(C,G)$ 上一点的纤维（p.50–51）。
3. BBB 扭转：两个 Higgs 标量也取 Dirichlet，边界值为 $G_H$ Higgs 场，且背景联络与 Higgs 场须满足 $C$ 上 Hitchin 方程，给出 $M_H(C,G)$ 的点 $p$（p.51）。
4. BBB 膜是 $p$ 处的 skyscraper sheaf，而不是结构层（p.51）。
5. 几何 Langlands：$D$ 对应 $C$ 上的 $G$ 局部系统；其 S-对偶 $\vee D$ 的像为 Hecke 特征层（p.1–2）。
6. 可推广为 $G\to G'\subset G$ 的界面，此时整体对称性为 $G'$ 在 $G$ 中的中心化子 $Z_{G'}(G)$（p.51–52）。

## 核心公式

$E=E_H\ \text{固定},\quad \Phi\ \text{自由};\qquad \mathrm{supp}=\pi^{-1}(E_H)\subset T^*\mathrm{Bun}(C,G)$（p.51）

$\text{BBB}:\ \ (E,\Phi)=(E_H,\Phi_H)\ \text{满足 Hitchin 方程}\ \Rightarrow\ p\in M_H(C,G),\quad \text{brane}=\mathcal O_p$（p.51）

$G_H=G;\qquad \text{interface}:\ G_H=Z_{G'}(G)$（p.50–51）

## 常见误解

- Dirichlet 不是“所有标量都固定”：$SO(3)_H$ 的三个标量取 Neumann（p.50）；漏掉这一半会与原文的六标量分配矛盾。
- 不要把附录 D.1 的 Dirichlet 与第 2 节 Neumann-like 边界条件中“$SO(3)_H$ 取 Dirichlet”混为一谈：后者是在边界上耦合 3d SQFT 时把 $SO(3)_H$ 标量设成矩映射算符，语境与纯 Dirichlet 不同（p.8, p.50）。
- BAA 与 BBB 中取 Dirichlet 的标量不同：BAA 中两个 Higgs 标量取 Neumann（自由），BBB 中取 Dirichlet（固定）（p.50–51）。
- BBB 的边界值必须满足 Hitchin 方程才给出 $M_H$ 的点 $p$；否则只是边界数据而非膜（p.51）。
- 纯 Dirichlet 的 S-对偶不是纯 Neumann：论文说一般情形需要非平凡边界自由度（p.52）；只有极大 Nahm 极点这一特殊情形 S-对偶才是纯 Neumann。

## 相关卡

- [半 BPS 边界条件](../concepts/half-bps-boundary-condition.md)
- [Neumann 边界条件](../concepts/neumann-boundary-condition.md)

## 出处（印刷页）

- §D.1 Dirichlet boundary conditions / p.50（`工程文件/work/pages/p051.txt:L33-L36`）
  > Half-BPS Dirichlet boundary conditions impose Dirichlet boundary conditions on both the connection and the three scalar ﬁelds rotated by SO(3)C. The remaining three scalar ﬁelds rotated by SO(3)H receive Neumann boundary conditions. Dirichlet bound- ary conditions admit a global symmetry GH = G.
- §D.1 Dirichlet boundary conditions / p.51（`工程文件/work/pages/p052.txt:L4-L7`）
  > In the language of Higgs bundles (E, Φ), the boundary conditions ﬁx the bundle E to some reference EH and let Φ unconstrained. Thus the BAA brane is supported on the complex Lagrangian submanifold in MH(C, G) given by the ﬁber over a point of the co-tangent bundle to Bun(C, G).
- §D.1 Dirichlet boundary conditions / p.51（`工程文件/work/pages/p052.txt:L8-L12`）
  > In the BBB twist, the two scalar ﬁelds which give rise to the Higgs ﬁeld on C receive Dirichlet boundary conditions and are thus ﬁxed at the boundary as well. The boundary value can be thought of as a GH Higgs ﬁeld. The background connection and Higgs ﬁeld must satisfy Hitchin equations on C and give a point p in MH(C, G). The BBB brane is a skyscraper sheaf at p.
- §1 Introduction and conclusions / p.1（`工程文件/work/pages/p002.txt:L35-L36`）
  > Dirichlet boundary conditions in the four-dimensional gauge theory map to the most basic objects on one side of the GL duality, labelled by a G local system on C.
- §D.1 Dirichlet boundary conditions / p.51（`工程文件/work/pages/p052.txt:L13-L16`）
  > Dirichlet boundary conditions can be generalized to interfaces between a G gauge theory and a G′ ⊂G gauge theory, at which the gauge group is reduced from G to G′. Such interfaces have a global symmetry group GH = ZG′(G), the commutant of G′ in
- §D.2 Nahm pole boundary conditions and interfaces / p.52（`工程文件/work/pages/p053.txt:L16-L17`）
  > The S-dual of more general Nahm pole boundary conditions or pure Dirichlet boundary conditions involves non-trivial boundary degrees of freedom.

> 说明：中文改写自 arXiv:1609.09030v2 第 1 节（印刷页 1）、附录 D.1（印刷页 50–51）与 D.2（印刷页 52）；术语依 glossary.tsv（Dirichlet 边界条件、局部系统、skyscraper sheaf 用法保留英文、$G_H$）。六标量的分配以附录 D.1 原文为准。
