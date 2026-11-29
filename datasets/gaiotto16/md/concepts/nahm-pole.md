# Nahm 极点

> `gaiotto16/concept/nahm-pole` · 轨道 §D.2 · 状态 dev

> **先自测**：Nahm 极点相对 Dirichlet 边界条件修改了什么？嵌入 $\rho$ 如何进入 BAA 支撑与边界整体对称性？何时它的 S-对偶是纯 Neumann？

## 一句话

Nahm 极点是 Dirichlet 边界条件的一种奇异修改：把 $SO(3)_H$ 的三个标量在边界处的行为改成由 $su(2)\hookrightarrow\mathfrak g$ 的嵌入 $\rho$ 标记的奇异条件，边界整体对称性随之破缺为 $Z_\rho(G)$。BAA 扭转下 Higgs 场被限制在 Slodowy 切片 $S_\rho$ 上（$\Phi=t_++\Phi_-$，$[t_-,\Phi_-]=0$），丛取 $E_H\otimes t_0(K_C^{1/2})$；当 $\rho$ 是极大嵌入时，支撑退化为 Hitchin 纤维化的典范截面。极大 Nahm 极点的 S-对偶是纯 Neumann 边界条件。

## 定义

半 BPS Dirichlet 边界条件对联络与 $SO(3)_C$ 三个标量取 Dirichlet、对 $SO(3)_H$ 三个标量取 Neumann（p.50）。Nahm 极点是 Dirichlet 条件的一个“surprising modification”：它对 $SO(3)_H$ 的三个标量施加奇异边界条件（p.51）。该条件由 $su(2)$ 到规范李代数 $\mathfrak g$ 的嵌入 $\rho$ 标记，并把边界整体对称性破缺为 $\rho$ 在 $G$ 中的中心化子 $G_H=Z_\rho(G)$（p.51）。$\rho$ 为极大嵌入时称极大（maximal）Nahm 极点；此时 BAA 膜的支撑就是 Hitchin 纤维化的典范截面（p.52）。

**记号**：$\rho:\ su(2)\hookrightarrow\mathfrak g$：标记嵌入；$Z_\rho(G)$：$\rho$ 在 $G$ 中的中心化子；$S_\rho$：Slodowy 切片；$t_\pm,t_0$：$su(2)$ 的升、降与 Cartan 生成元的像。

## 要点

1. 修改的对象：Nahm 极点只改变 $SO(3)_H$ 三个标量的边界行为，是在 Dirichlet 条件上添加奇异项（p.51）。
2. 标记与对称性：条件由 $\rho:su(2)\hookrightarrow\mathfrak g$ 标记，边界整体对称性为 $Z_\rho(G)$；$\rho$ 极大时称极大/正则 Nahm 极点（p.51–52）。
3. BAA 支撑：奇异条件迫使 $\Phi$ 落在 Slodowy 切片 $S_\rho$ 上，即 $\Phi=t_++\Phi_-$ 且 $[t_-,\Phi_-]=0$（D.1）；丛被固定为 $E=E_H\otimes t_0(K_C^{1/2})$（p.51–52）。
4. 极大嵌入：BAA 支撑不再是整个纤维而是 Hitchin 纤维化的典范截面（Hitchin 截面）（p.52）。
5. S-对偶：纯 Neumann 的 S-对偶像是正则 Nahm 极点（p.9）；反过来极大 Nahm 极点的 S-对偶是纯 Neumann，其 BBB 像是结构层 $\mathcal O$，沿 Hitchin 纤维的 T-对偶把 $\mathcal O$ 送到典范截面（p.52）。
6. 一般情形：非极大 $\rho$ 的 Nahm 极点（以及纯 Dirichlet）的 S-对偶需要非平凡边界自由度（p.52）。
7. 几何解释：线段上一端 Dirichlet、另一端 Nahm 极点的 Nahm 方程解空间是光滑 hyper-Kähler 流形，带 $G\times Z_\rho$ 等距作用（p.14）。

## 核心公式

$\Phi=t_++\Phi_-,\qquad [t_-,\Phi_-]=0$（D.1，p.51）

$E=E_H\otimes t_0\bigl(K_C^{1/2}\bigr),\qquad \mathrm{supp}\subset S_\rho$（p.51–52）

$G_H=Z_\rho(G);\qquad \rho\ \text{极大}\ \Rightarrow\ \mathrm{supp}=\text{Hitchin 截面}$（p.51–52）

## 常见误解

- Nahm 极点不是与 Neumann、Dirichlet 并列的独立第三类边界条件，而是 Dirichlet 条件的奇异修改（p.51）；把它当成“另一种 Neumann”会错。
- 奇异的是 $SO(3)_H$ 标量场，不是规范场：不要写成“规范场在边界有极点”。$SO(3)_C$ 标量仍取 Dirichlet（p.50–51）。
- 只有极大嵌入 $\rho$ 的 Nahm 极点，S-对偶才是纯 Neumann；一般 $\rho$ 情形论文明确说需要额外边界自由度（p.52）。
- 论文 p.9 的 “regular Nahm pole” 与 p.52 的 “maximal embedding” 指同一极端情形（极大/正则），不要当作两个不同边界条件。
- p.52 的 T-对偶陈述原文是 “compatible with S-duality”，是相容性检验而非 S-对偶的证明；也不要据此声称证明了几何 Langlands。

## 相关卡

- [Neumann 边界条件](../concepts/neumann-boundary-condition.md)

## 出处（印刷页）

- §D.2 Nahm pole boundary conditions and interfaces / p.51（`工程文件/work/pages/p052.txt:L27-L32`）
  > Dirichlet boundary conditions admit a surprising modiﬁcation, which imposes a sin- gular boundary condition on the three scalar ﬁelds rotated by SO(3)H. The modiﬁed boundary condition is labelled by an embedding ρ of su(2) into the Lie algebra g of the gauge group. The singular boundary condition breaks the boundary global symmetry to GH = Zρ(G), the commutant of ρ in G.
- §D.2 Nahm pole boundary conditions and interfaces / p.51（`工程文件/work/pages/p052.txt:L33-L36`）
  > In the BAA twist, the singular boundary conditions force the Higgs ﬁeld to lie in a Slodowy slice Sρ.
- §D.2 Nahm pole boundary conditions and interfaces / p.52（`工程文件/work/pages/p053.txt:L10-L13`）
  > If ρ is a maximal embedding, then the support of the BAA brane is simply the canonical section of the Hitchin ﬁbration. This statement is compatible with S-duality: the S-dual of the maximal Nahm pole boundary condition is a pure Neumann boundary condition, whose BBB image is the structure sheaf O of the whole Hitchin moduli space.
- §2.1 Pure Neumann boundary conditions / p.9（`工程文件/work/pages/p010.txt:L20-L22`）
  > The S-dual image of pure Neumann boundary conditions is known in general: it is a modiﬁcation of Dirichlet boundary conditions known as a regular Nahm pole boundary condition.
- §2.4 Generalization to smooth sigma models / p.14（`工程文件/work/pages/p015.txt:L31-L33`）
  > When the boundary conditions are selected to be Dirichlet at one end of the segment, a Nahm pole on the other end, the result is a smooth hyper-K¨ahler manifold with G × Zρ

> 说明：中文改写自 arXiv:1609.09030v2 附录 D.2（印刷页 50–52）、第 2.1 节（印刷页 9）与第 2.4 节（印刷页 14）；术语依 glossary.tsv（Nahm pole、Slodowy slice 保留英文、正则 Nahm 极点、规范群约化）。
