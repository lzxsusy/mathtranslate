# 邻接矩阵正定与同时收缩

- **id**：`sy0363/concept/contraction-criterion`
- **类型**：concept
- **节**：§3
- **问题**：怎样判断一个曲线构型能否同时收缩成一个六维 SCFT 的奇异点？

> 一组负自交曲线能同时缩到一点，当且仅当邻接矩阵 A_ij=−(Σi·Σj) 正定（Mumford–Grauert–Artin）。

## 定义

设 $\Sigma_{1},\dots,\Sigma_{r}$ 是复曲面 $B$ 上的紧复曲线。定义邻接矩阵 $A_{ij}=-(\Sigma_{i}\cap\Sigma_{j})$，其中交数按交点重数计。Mumford 证明：若这些曲线能收缩到一点（光滑或奇异），则 $-("相交矩阵")$ 正定；Grauert 证明反之：$A$ 正定则可收缩到解析奇点；Artin 补充 rationality 条件。因此在本文中，“能同时收缩”与“$A$ 正定”是同一件事，这也是 §4 全部排除论证的判据。

**记号**：$\Sigma_{i}$：紧复曲线；$(\Sigma_{i}\cap\Sigma_{j})$：交数；$A$：邻接矩阵；$\alpha_{n}=(n-2)/n$：$-n$ 曲线在 Zariski 分解中的系数。

## 关键点

- 式 (3.1) 与附录 B 的 (B.1) 是同一个矩阵，只是分别用 $\cap$ 与 $\cdot$ 写交数（p.8 脚注；疑点清单 A7）。
- 反例：两条 $-1$ 曲线相交时 $A=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$，行列式为 0，不正定，故不能同时收缩（p.8）。
- $A$ 正定蕴涵构型无闭环、成树、正常交叉、曲线都是有理曲线；反之，环或三线共点都会让 $f,g$ 沿曲线消失阶过高（附录 B，p.39）。
- 若 $-K_{B}$ 的 Zariski 分解负部有系数 $>5/6$，则不存在非奇异 F-理论模型；对 $-n$ 曲线这等价于 $n>12$（p.37–39）。

## 公式

```latex
A_{ij}=-(\Sigma_{i}\cap\Sigma_{j}),\qquad A\ \text{正定}
\alpha_{n}=\frac{n-2}{n},\qquad \alpha_{n}>\frac{5}{6}\iff n>12
```

## 常见错误

- $A$ 的定义带负号：相交矩阵负定才等价于 $A$ 正定；把 $A$ 当成相交矩阵会得到相反的判据（p.8、p.37）。
- “正定”是整族曲线能否同时收缩的判据，不是单条曲线能否吹落的判据；单条 $-1$ 曲线总可以吹落，哪怕整族不能同时收缩（p.12–13）。
- ADE 的 $-2$ 链本身正定，但仿射 D 型图不正定，因此不能作为端点；这是 §4.3 排除两个三价顶点的最后一步（p.22）。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §3 6D SCFT 的构造单元，(3.1)（印刷页 8；PDF 页 9）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_03.tex:14-16`
  - 引文：Introducing the adjacency matrix: Aij = −(Σi ∩Σj), this requires Aij to be positive definite, i.e., all eigenvalues must be positive [31–33].
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） 附录 B 可收缩曲线构型的约束，(B.1)（印刷页 37；PDF 页 38）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_11.tex:27-41`
  - 引文：Mumford [31] showed that if those curves can contract to a point (smooth or singular), then the negative of the intersection matrix Aij = −(Σi · Σj) is positive definite.

加工说明：据底本 §3 与附录 B 重写；(3.1)(B.1) 对照 PDF p.9、p.38，正定判据与 12 上限的关系取附录 B。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。
