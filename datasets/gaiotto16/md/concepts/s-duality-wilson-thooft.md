# S-对偶交换 Wilson 线与 't Hooft 线

> `gaiotto16/concept/s-duality-wilson-thooft` · 轨道 §1 · 状态 dev

> **先自测**：S-对偶在论文中如何交换 Wilson 线与 't Hooft 线？这一交换在 2d 膜图像与边界条件层面分别表现为什么？论文对它证明了多少、又假设了多少？

## 一句话

4d $\mathcal N=4$ 规范理论的 S-对偶（$G\leftrightarrow\vee G$）交换 Wilson 线与 't Hooft 线；论文把这一点用作边界条件层面“角色交换”的出发点。在紧化到 $\Sigma\times C$ 后，两类线缺陷分别实现为对角 BBB 膜与 BAA 界面，于是 S-对偶成为两种膜构造之间的对应。边界条件的对应是 $D\leftrightarrow\vee D$：$D$ 是 Wilson 线的本征膜，$\vee D$ 是 't Hooft 线的本征膜。$U(1)$ 情形下磁/电荷 $d,q$ 只是“粗略地”互换。

## 定义

论文的出发陈述是：S-对偶交换 Wilson 线与 't Hooft 线（p.2）。在 4d 理论紧化到 $\Sigma\times C$ 后，插在 $C$ 上点的线缺陷对应 2d 系统中的界面与函子（p.1），于是“交换”具体化为两类几何对象的互换：'t Hooft 线对应 BAA 界面，该界面识别两侧的 $\Phi,\Phi'$ 但把 $E,E'$ 在一点处用 Hecke 修改相联系；Wilson 线对应两个 Hitchin 模空间对角上的 BBB 膜，其 Chan-Paton 丛为线丛在插入点的限制 $E_z$（p.15）。在边界条件层面，S-对偶把 $D$ 送到 $\vee D$：$D$ 固定进入 Wilson 线路径排序指数的边界场值，故为 Wilson 线的本征膜；$\vee D$ 则为 't Hooft 线的本征膜，即 Hecke 特征层（p.2）。论文没有证明 S-对偶本身，只把它当作 $\mathcal N=4$ 理论的已知对偶使用。

**记号**：$G\leftrightarrow\vee G$：S-对偶的规范群配对；$D\leftrightarrow\vee D$：边界条件的配对；$d$：磁荷；$q$：电荷（未破缺 2d 规范对称性的表示数据）。

## 要点

1. 4d 层面：S-对偶交换 Wilson 线与 't Hooft 线，两者是不同的线缺陷（电侧与磁侧），不是同一对象（p.2）。
2. 边界条件层面：$D$ 是 Wilson 线的本征膜，$\vee D$ 是 't Hooft 线的本征膜，后者即 Hecke 特征层（p.2）。
3. $U(1)$ 的几何实现并不对称：'t Hooft 线给 BAA 界面（Hecke 修改线丛），Wilson 线给对角 BBB 膜（张量积 $E_z$）（p.15）。
4. $U(1)$ 中边界条件可带磁荷 $d$ 与电荷 $q$，二者被 S-对偶“roughly exchanged”；论文指出这受未破缺 4d 规范对称性的两个 subtlety 影响（p.15）。
5. 边界条件的显式例子：纯 Neumann 的 S-对偶像是正则 Nahm 极点边界条件（p.9）；反过来极大 Nahm 极点（即纯 Neumann 的 S-对偶）的 BAA 支撑是 Hitchin 截面，而纯 Neumann 的 BBB 像是结构层 $\mathcal O$，二者由沿 Hitchin 纤维的 T-对偶相联系（p.52）。
6. 非阿贝尔一般情形：$\vee D$ 的实现需要 3d $\mathcal N=4$ SCFT $T[G]$ 作为边界自由度（p.2）。

## 核心公式

$G\ \longleftrightarrow\ \vee G,\qquad W\ \longleftrightarrow\ \text{'t Hooft}$（p.2）

$\Phi=\Phi',\quad E'=E\ \text{经}\ z\ \text{处 Hecke 修改}\qquad\text{vs.}\qquad E\mapsto E\otimes E_z$（p.15）

$d\ \longleftrightarrow\ q\quad(\text{roughly exchanged})$（p.15）

## 常见误解

- “交换”不是“等同”：Wilson 线与 't Hooft 线在 4d 中是两类不同的线缺陷，S-对偶把一类映成另一类；写成“两者是同一个对象”会失真（p.2）。
- “roughly exchanged”（p.15）不是精确的 $d\leftrightarrow q$ 互换；论文明确说有未破缺规范对称性带来的两个 subtlety。
- 一般 $G$ 的边界 S-对偶不是逐点公式，而需要边界 SCFT $T[G]$（p.2）；把它写成“$D$ 与 $\vee D$ 简单互换”只对特定情形成立。
- 论文没有证明 S-对偶，也没有证明几何 Langlands；p.52 的 T-对偶陈述原文是 “compatible with S-duality”，是相容性检验而非证明。
- 纯 Dirichlet 的 S-对偶并不就是纯 Neumann：论文说一般情形需要非平凡边界自由度（p.52）。

## 相关卡

- [Wilson 线](../concepts/wilson-line.md)
- ['t Hooft 线](../concepts/thooft-line.md)

## 出处（印刷页）

- §1 Introduction and conclusions / p.2（`工程文件/work/pages/p003.txt:L6-L7`）
  > S-duality exchanges Wilson lines and ’t Hooft lines.
- §1 Introduction and conclusions / p.2（`工程文件/work/pages/p003.txt:L7-L8`）
  > As a consequence, the S-dual boundary condition ∨D will produce “eigenbranes” for the action of ’t Hooft lines, i.e. Hecke eigensheaves.
- §3 A rich example: particle-vortex duality in U(1) gauge theory / p.15（`工程文件/work/pages/p016.txt:L28-L32`）
  > A ’t Hooft line maps to a BAA interface which identiﬁes the Higgs ﬁelds Φ and Φ′ on the two sides, but relates the line bundles E and E′ by a Hecke modiﬁcation at a point, which shifts the degree of the bundle. A Wilson line maps to a BBB brane on the diagonal of the two Hitchin moduli spaces, whose Chan-Paton bundle Ez is given by the line bundle restricted to a point z on C.
- §3 A rich example: particle-vortex duality in U(1) gauge theory / p.15（`工程文件/work/pages/p016.txt:L12-L14`）
  > There are two mirror subtleties which are related to the existence of an unbroken four-dimensional gauge symmetry. Boundary conditions can carry magnetic and electric charges d and q which are roughly exchanged by S-duality.
- §2.1 Pure Neumann boundary conditions / p.9（`工程文件/work/pages/p010.txt:L20-L22`）
  > The S-dual image of pure Neumann boundary conditions is known in general: it is a modiﬁcation of Dirichlet boundary conditions known as a regular Nahm pole boundary condition.
- §D.2 Nahm pole boundary conditions and interfaces / p.52（`工程文件/work/pages/p053.txt:L10-L13`）
  > If ρ is a maximal embedding, then the support of the BAA brane is simply the canonical section of the Hitchin ﬁbration. This statement is compatible with S-duality: the S-dual of the maximal Nahm pole boundary condition is a pure Neumann boundary condition, whose BBB image is the structure sheaf O of the whole Hitchin moduli space.

> 说明：中文改写自 arXiv:1609.09030v2 第 1 节（印刷页 2）、第 2.1 节（印刷页 9）、第 3 节（印刷页 15）与附录 D.2（印刷页 52）；术语依 glossary.tsv（S-对偶、本征膜、Hecke 特征层、Nahm 极点、Hitchin 截面）。论文未证明 S-对偶，卡中已注明其物理陈述地位。
