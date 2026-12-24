---
id: C07
title: "量子 Maxwell 的电磁对偶：在场群上做 Fourier 变换"
type: "论证桥"
sources:
  - "PDF pp.51–54，(4.41)–(4.54)，表4.1（p.59）"
  - "PDF pp.58–59，(4.75)–(4.76)"
related: [C04, C06, C08, C09, C14, C54, C56, C57]
status: "已核为作者形式物理图像；终稿对齐：§4.2 旧概括已改正+R1 N6 可见；非严格分析定理"
---

# C07｜量子 Maxwell 的电磁对偶：在场群上做 Fourier 变换

## 一句话

四维 $U(1)$ 理论的场空间 $\mathcal C(M^3)$ 是非典范分裂为磁通格 $\Lambda\times$ 电平坦环面 $T\times$ 向量空间 $V$ 的交换群；Fourier 变换交换 $\Lambda$ 与 $T$ 的角色，从而把“磁通分次＋’t Hooft 移位”与“电通分次＋Wilson 对角化”互换。

## 精确内容

- 作者写下 $U(1)$ 作用量
  $$S=\int_M\left(\frac{g}{2\pi i}F\wedge\star F+\frac{\theta}{2\pi i}F\wedge F\right)\qquad (4.40)$$
  （原书 $g$ 的归一化只作形式说明），并以 $M^4=M^3\times\mathbb R$、Hilbert 空间 $\mathcal H=L^2(\mathcal C(M^3))$ 为出发点（(4.41)）。
- 场空间映射到可能线丛的同构类：$c_1:\mathcal C(M^3)\to\Lambda=H^2(M^3,\mathbb Z)$（(4.42)）；核附近含平坦联络环面 $T\simeq H^1(M^3,\mathbb R/\mathbb Z)$（(4.43) 印刷有误但数学对象是 $H^1(M^3,U(1))$）；余下为无穷维向量空间 $V$，故（非典范）分裂 $\mathcal C\simeq\Lambda\times T\times V$。
- **’t Hooft 线算子**按磁通分类作用：沿 $\gamma$ 的算子把 Chern 类平移 $[\gamma]\in H^2(M^3,\mathbb Z)$（(4.44)–(4.48)）。**Wilson 线算子**为 holonomy $W_\gamma(L,\nabla)=\operatorname{hol}_\gamma(\nabla)$（(4.49)），是平坦环面 $T$ 的特征，因此在 $\mathcal H$ 上对角化，得到电通分次
  $$\mathcal H=\bigoplus_{e\in H^2(M^3,\mathbb Z)}\mathcal H_e.\qquad (4.52)$$
- 主要口号是
  $$L^2(\mathcal C_{U(1)}(M))\simeq L^2(\mathcal C_{U(1)^\vee}(M)),\qquad (4.53)$$
  其中 $F$ 侧分裂写作 $\Lambda_B\times T_E\times V$，$\star F$ 侧写作 $\Lambda_E\times T_B\times V$（(4.54)）：磁格/电环互换，Wilson 与 ’t Hooft 互换。p.59 表4.1 把 A 侧记作“Pic 的拓扑、磁、’t Hooft 造磁单极”，B 侧记作“Loc 的代数、电、Wilson 造电粒子”。

## 为何重要

这把“$E\leftrightarrow B$、$F\leftrightarrow\star F$”的经典对称提升为可操作的算子字典，是几何 Langlands 的 Hecke（’t Hooft）↔Wilson 类比的直接祖先：第11章中 $G$ 侧球面 Hecke 线算子应匹配 $G^\vee$ 侧的 Wilson 线（C27、C50）。

## 前置

Maxwell 方程、主丛联络与 Chern 类、Fourier 级数；对无穷维路径积分只需操作层面的理解。

## 常见混淆

- **把 $\mathcal C\simeq\Lambda\times T\times V$ 当作典范同构。** 作者明说是非典范分裂；不同分裂对应不同相位/对偶坐标，算子定义物理上应独立于此选择。
- **把 A 侧等同“电”。** 在本课程固定约定中，F/’t Hooft/磁对应 A，$\star F$/Wilson/电对应 B；与电磁字母的直觉相反时要以表4.1和“$G\leftrightarrow G^\vee$”为准。
- **把它当作严格数学定理。** 这是由 Witten、Freed 等启发的形式量子场论论证；原文随后主动做拓扑扭转以摆脱困难分析，见 C08。

## 讨论题

当 $M^3$ 的 $H^2$ 有 $N$ 个生成元时，$\mathcal H$ 的磁分次与电分次各由什么标号？Fourier 变换为什么把移位算子变成乘子？若 $\theta$ 项非零，$F\leftrightarrow\star F$ 是否仍逐字成立，还是要把 $\theta$ 一起变换？

相关卡：C04、C06、C08、C09、C14。
