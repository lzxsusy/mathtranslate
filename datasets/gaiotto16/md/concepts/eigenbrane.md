# 本征膜

> `gaiotto16/concept/eigenbrane` · 轨道 §1.1 · 状态 dev

> **先自测**：什么叫本征膜？为什么 Dirichlet 条件是 Wilson 线的本征膜，而它的 S-对偶像 $\vee D$ 是 't Hooft 线的本征膜？

## 一句话

本征膜（eigenbrane）指在边界线算符作用下只差一个本征值的半 BPS 边界条件。本文的例子是：Dirichlet 条件 $D$ 固定边界处的联络与标量场，从而是 Wilson 线的本征膜；S-对偶交换 Wilson 线与 't Hooft 线，于是 $\vee D$ 是 't Hooft 线的本征膜，也就是 Hecke 特征层。

## 定义

设四维 $\mathcal N=4$ 规范理论有一张半 BPS 边界条件 $B$，边界上可取 Wilson 线或 't Hooft 线等线算符 $L$。若 $L$ 从边界内侧逼近并作用于 $B$ 时，其效应等价于在 $B$ 的边界自由度上乘以一个固定的本征值（二维图像里即 Chan–Paton 丛/层上的乘法），则称 $B$ 是 $L$ 的本征膜。本文的具体情形：Wilson 线就是边界处联络与标量场的路径有序指数，Dirichlet 条件把这两个量固定，故 $D$ 是本征膜；S-对偶把 Wilson 线换成 't Hooft 线，故 $\vee D$ 是 't Hooft 线的本征膜。

**记号**：$D$：Dirichlet 边界条件；$\vee D$：其 S-对偶像；$D_\mu$：以 $\mu\in\mathcal M_H(C,G)$ 为标签的 BBB Dirichlet 条件；$F_p$：支撑在余切丛纤维上的辅助 BAA 膜；$\mu$：Hitchin 模空间中的点，也标记 $\mathrm{Loc}(C,G)$ 中的点。

## 要点

1. 原文的机制一句话讲完：Dirichlet 条件固定进入 Wilson 线路径有序指数的联络与标量场，所以它「produce “eigenbranes” for the action of Wilson lines」；S-对偶交换两种线，于是 $\vee D$ 是 't Hooft 线的本征膜，即 Hecke 特征层（p.2）。
2. 本征膜的另一侧是 BBB Dirichlet 条件 $D_\mu$：它把边界场固定在 Hitchin 模空间的特定点 $\mu$，因此以 $\mathrm{Loc}(C,G)$ 中的点 $\mu$ 为标签；其在 S-对偶下的像 $\vee D_\mu$ 就是 Hecke 特征层（p.4–5）。
3. 镜像图像里还有一个辅助角色：$F_p$ 是支撑在 $\mathrm{Bun}(C,G)$ 上点 $p$ 处余切丛纤维上的 BAA 膜，D-模的茎由 A-模型态射空间 $\mathrm{Hom}_A(F_p,B)$ 给出（p.5）。$F_p$ 不是本征膜，别与 $\vee D_\mu$ 混为一谈。
4. $\vee D$ 本身没有简单的 UV 拉氏描述：它由三维 $\mathcal N=4$ SCFT $T[G]$ 定义，而 $T[G]$ 一般没有简单 UV 拉格朗日描述；本文只处理有有效拉氏描述的那部分边界条件（p.2）。

## 核心公式

$L\triangleright B\;=\;\lambda\cdot B$（本征膜的本征条件；$\lambda$ 为本征值，二维图像里是层上的乘法）

$D\;\xrightarrow{\text{S-对偶}}\;\vee D:\quad \text{Wilson 线的本征膜}\;\longrightarrow\;\text{'t Hooft 线的本征膜}$（p.2）

## 定理与证明（或缺口）

### 原文未编号（Dirichlet 条件产生本征膜）

Dirichlet 边界条件 $D$ 固定边界处的联络与标量场，因此是 Wilson 线的本征膜；S-对偶交换 Wilson 线与 't Hooft 线，故 $\vee D$ 是 't Hooft 线的本征膜，即 Hecke 特征层。

> 证明状态：**none**。原文给的是物理论证，不是数学证明；「本征膜」也没有独立于例子的形式定义，原文只用引号标出该词（p.2）。

出处：`§1 / 原书 p.2`

## 常见误解

- 常见误读：以为本征膜是某个几何空间的本征向量。原文的「本征」是相对边界线算符的作用而言，本征值是线算符在边界自由度上的乘法系数（p.2）。
- 常见误读：把 $\vee D$（'t Hooft 线的本征膜、Hecke 特征层）与 $D_\mu$（BBB 侧的 Dirichlet 条件）当成同一对象。二者只在 S-对偶下互为像：$D_\mu$ 以 $\mathrm{Loc}(C,G)$ 的点为标签，$\vee D_\mu$ 是 Hecke 特征层（p.4–5）。
- 不要把 $F_p$ 叫成本征膜：它给出的是 D-模的茎（$\mathrm{Hom}_A(F_p,B)$），不是线算符的本征态（p.5）。
- 本文没有构造 $\vee D$ 的 UV 拉氏描述，$T[G]$ 一般也没有；因此本卡不声称本征膜已被一般地构造出来（p.2）。

## 相关卡

- [几何 Langlands 对应](../concepts/geometric-langlands-correspondence.md)
- [Hecke 特征层](../concepts/hecke-eigensheaf.md)
- [BBB 膜](../concepts/bbb-brane.md)

## 出处（印刷页）

- §1 Introduction and conclusions / p.2（`工程文件/work/pages/p003.txt:L4-L8`）
  > Dirichlet boundary conditions D produce “eigenbranes” for the action of Wilson lines, simply because they ﬁx the value at the boundary of the connection and scalar ﬁelds which enter the Wilson line path-ordered exponential. S-duality exchanges Wilson lines and ’t Hooft lines. As a consequence, the S-dual boundary condition ∨D will produce “eigenbranes” for the action of ’t Hooft lines, i.e. Hecke eigensheaves.
- §1 Introduction and conclusions / p.2（`工程文件/work/pages/p003.txt:L14-L16`）
  > One conclusion of that work was that ∨D can be deﬁned with the help of a very special three-dimensional N = 4 SCFT T[G], which unfortunately lacks a simple UV Lagrangian description.
- §1.1.2 BBB branes / p.4（`工程文件/work/pages/p005.txt:L23-L25`）
  > The basic BBB objects in Geometric Langlands are Dirichlet boundary conditions Dµ, which constrain the ﬁelds at the boundary to lie at a speciﬁc point µ in the Hitchin moduli space.
- §1.1.4 Twisted compactiﬁcation / p.5（`工程文件/work/pages/p006.txt:L2-L6`）
  > Another useful perspective based on N = 4 supersymmetric quantum mechanics (see Appendix B) can be given with the help of auxiliary BAA branes Fp supported on the ﬁber of the cotangent bundle over a point p of Bun(C, G): the stalks of the sheaf underlying the D-module consist of the spaces HomA(Fp, B) of A-model morphisms from Fp to the BAA brane B in consideration.

> 说明：据原书 §1（p.2）、§1.1.2（p.4）与 §1.1.4（p.5）重写；术语按工程 glossary.tsv（本征膜、Hecke 特征层、BBB 膜、BAA 膜）。原文用引号标出「eigenbranes」，未给形式定义。
