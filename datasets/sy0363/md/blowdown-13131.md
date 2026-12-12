# 13131 的吹落复算与不正定

- **id**：`sy0363/deriv/blowdown-13131`
- **类型**：derivation
- **节**：§3
- **问题**：为什么构型 13131 不能作为 F-理论的端点？

> 逐次吹落 13131 得到自交数 0 的曲线，故其邻接矩阵不正定、不能同时收缩。

## 目标

证明 $\mathcal{C}=13131$ 的邻接矩阵 $A$ 不正定（$\det A=0$），并用吹落链说明其几何含义。

## 出发点

构型串 $x_{1}\cdots x_{r}$ 表示一条 $\mathbb{P}^{1}$ 链，$x_{i}$ 表示自交数取负；邻接矩阵 $A_{ij}=-(\Sigma_{i}\cdot\Sigma_{j})$，对链即对角元 $x_{i}$、次对角元 $-1$。吹落规则由 (4.1)(4.2)：删去一条 $-1$ 曲线 $E$ 后，与它相交的曲线自交数 $n\to n-1$。

## 步骤

1. 写出 $A$：对角 $(1,3,1,3,1)$，次对角全为 $-1$。（邻接矩阵定义 $A_{ij}=-(\Sigma_{i}\cap\Sigma_{j})$；相邻曲线交数 1，故次对角 $-1$。）
2. 计算得 $\det A=0$，特征值为 $0,\ 2-\sqrt{2},\ 1,\ 2+\sqrt{2},\ 4$，零向量 $\propto(1,1,2,1,1)$。（直接代入行列式/特征多项式；零特征值给出 $Av=0$，故 $A$ 半正定而非正定。）
3. 吹落中间的 $-1$ 曲线：两条邻线自交数 $3\to2$，得 $1221$。（(4.1)(4.2)：吹落 $-1$ 使相邻曲线自交数减 1。）
4. 再吹落左端 $-1$：邻线 $2\to1$，得 $121$；继续吹落得 $11$，最后得 $0$。（每步删去一条 $-1$、邻线减 1；$11$ 中两条 $-1$ 相交时 $A=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ 已不正定。）
5. 终点是自交数 $0$ 的单曲线，$A=(0)$ 不正定；与原构型 $\det A=0$ 一致。（自交数 0 的曲线不能收缩为负定构型；这与 (3.12)(3.13) 的“矛盾”一致。）

## 结论

$\det A=0$，$A$ 不正定；吹落链 $13131\to1221\to121\to11\to0$ 每步行列式均为 0，终点是自交数 $0$ 的曲线。因此 $13131$ 不能同时收缩，不能作为 F-理论端点。

## 缺口

- 原文 (3.13) 把 $1221\to121\to11$ 压成 $1221\to11$ 一步；本卡按 (4.1)(4.2) 补出 $121$ 一步，结论不变（疑点清单 E4）。
- 吹落链只给几何直观；“不能同时收缩”的严格判据仍是附录 B 的邻接矩阵正定，本卡用 $\det A=0$ 补上这一步。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §3.4 繁多的底，(3.12)(3.13)（印刷页 12；PDF 页 13）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_04.tex:44-58`
  - 引文：However, the seemingly rather similar configuration: C = 13131 (3.12) does not have a positive definite adjacency matrix.
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §4 极小模型的分类，(4.1)(4.2)（印刷页 12；PDF 页 13）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_04.tex:71-79`
  - 引文：For a −n curve that abuts a −1 curve, a blowdown of the −1 curve shifts the self-intersection as n →(n −1).

加工说明：按 (4.1)(4.2)(3.13) 逐步复算并补出原文省略的 121 一步；数值由 numpy 独立核验（见工程文件/入库报告.md）。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。
