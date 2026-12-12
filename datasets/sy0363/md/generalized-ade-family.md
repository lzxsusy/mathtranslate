# 广义 ADE：刚性族 αA_Nβ 与 D_Nγ

- **id**：`sy0363/concept/generalized-ade-family`
- **类型**：concept
- **节**：§5
- **问题**：非 SU(2) 的 U(2) 轨形给出哪些极小 6D SCFT 族，族参数受什么限制？

> 非 SU(2) 的 U(2) 轨形只给广义 A/D 型；极小理论由此得到无穷刚性族 αA_Nβ、D_Nγ 加 18 个 A 型例外。

## 定义

对广义 A 型与 D 型端点，作者定义“刚性”极小理论族：$\mathcal{C}_{\text{rigid}}^{(A)}=\alpha A_{N}\beta$（$N\ge 0$）与 $\mathcal{C}_{\text{rigid}}^{(D)}=D_{N}\gamma$（$N\ge 2$），其中 $A_{N}$、$D_{N}$ 指每节点标 2 的 Dynkin 图，$\gamma$ 接在 $D_{N}$ 线性部分的末端；$\alpha,\beta,\gamma$ 是至多五个节点的广义 A 型子图。每个数字表示自交数取负号（“7”即自交数 $-7$ 的 $\mathbb{P}^{1}$）。刚性指把任一节点的整数调大就不相容；把标号调小（只要 $\ge 2$）总能得到另一个极小理论，因此刚性理论是理论集合的凸包顶点。

**记号**：$\alpha A_{N}\beta$：左端子图 $\alpha$ + $A_{N}$ 链 + 右端子图 $\beta$；$D_{N}\gamma$：$D_{N}$ 线性部分末端接 $\gamma$；数字 = 自交数取负。

## 关键点

- $\alpha\in\{7,33,24,223,2223,22223\}$、$\beta\in\{7,33,42,322,3222,32222\}$、$\gamma\in\{24,32\}$；引言 (1.3)–(1.5) 与 §5 的 (5.9)–(5.11) 两处逐字一致（p.3、p.23）。
- 18 个 A 型例外列于 (5.12)（不超过 9 条曲线）：$(12),92,83,822,8222,82222,352,343,262,2522,25222,252222,22422,224222,2242222,2224222,22242222,222242222$（p.24）。
- D 型刚性族 $D_{N}\gamma$ 没有例外；四曲线只有两个刚性 D 型构型（(5.17)），一般形为 (5.20) 的三价顶点加一条链（p.26）。
- 表 1（$\le10$ 曲线）的十曲线列有 20 条，表 2 在 $N=0$ 给 21 个物理不同的刚性族，只差 $2223223222$（该串是回文，不能用镜像去重解释；原文如此，疑点 D2/F4）。

## 公式

```latex
\mathcal{C}_{\text{rigid}}^{(A)}=\alpha A_{N}\beta\quad(N\ge 0),\qquad \mathcal{C}_{\text{rigid}}^{(D)}=D_{N}\gamma\quad(N\ge 2)
\alpha\in\{7,33,24,223,2223,22223\},\quad \beta\in\{7,33,42,322,3222,32222\},\quad \gamma\in\{24,32\}
(12),92,83,822,8222,82222,352,343,262,2522,25222,252222,22422,224222,2242222,2224222,22242222,222242222
```

## 常见错误

- 构型串里的数字是自交数取负，不是长度或重数：$7A_{N}7$ 是两端各一条 $-7$ 曲线，中间 $N$ 条 $-2$（疑点清单 A1、A3）。
- $(12)$ 指单条自交数 $-12$ 的曲线，不是“两条曲线 1、2”；括号正是为了防这种误读（表 1 题注 p.25；疑点 A2）。
- 18 个例外只出现在 A 型且不超过 9 条曲线；但表 1 十曲线列与表 2 相差的一条是表 1 漏列，不能自行补行改数（p.25–27；疑点 D2/F4）。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §1 引言，(1.1)–(1.5)（印刷页 3；PDF 页 4）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_01.tex:35-44`
  - 引文：where each label denotes the self-intersection with signs reversed. The rigid theories have the property that increasing the integer at any node would lead to an inconsistent F-theory model.
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §5 端点的分类（刚性与凸包）（印刷页 23；PDF 页 24）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_07.tex:44-62`
  - 引文：Since decreasing the value of x also produces a consistent endpoint (provided the new value is greater than or equal to two), this collection of theories forms a convex hull, and our task is to determine its shape.
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §5.1 广义 A 型理论（表 1）（印刷页 25；PDF 页 26）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_07.tex:110-138`
  - 引文：Table 1: Table of rigid theories for A-type graphs for up to ten curves.

加工说明：据底本 §1、§5 重写；族与例外逐项对照 PDF p.4、p.24，表 1/表 2 差异取疑点清单 D2/F4 的复核结论。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。
