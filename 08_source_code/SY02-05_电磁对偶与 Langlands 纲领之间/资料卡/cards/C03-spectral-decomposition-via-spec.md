---
id: C03
title: "谱分解的母机：函数代数、Spec 右伴随与沿底空间层化"
type: "概念"
sources:
  - "PDF pp.21–24，(2.1)–(2.2)、(2.8)–(2.11)、(2.14)–(2.17)"
  - "PDF p.27，(2.40)–(2.43)"
related: [C04, C05, C16, C17, C32, C48, C52]
status: "已核；方法性定义与定理框架；终稿对齐：旧 Gelfand 注重写+R1 N2 可见，R1 N3 见 C04"
---

# C03｜谱分解的母机：函数代数、Spec 右伴随与沿底空间层化

## 一句话

给定空间范畴及其上的函数代数函子 $\mathcal O$，其右伴随 $\operatorname{Spec}$ 把交换代数变回几何；一个模 $V\in R\text{-}\mathbf{mod}$ 沿 $\operatorname{Spec}R$ 层化为拟凝聚层 $\underline V$，这就是全书的“谱分解”。

## 精确内容

- 伴随关系把“测试空间上的点”与“环同态”对齐：
  $$\operatorname{Map}_{\mathrm{Spaces}}(X,\operatorname{Spec}R)=\operatorname{Hom}_{\mathrm{Ring}^{\mathrm{op}}}(\mathcal O(X),R).\qquad (2.1)$$
  作者提醒还需适当选范畴使 $\mathcal O(\operatorname{Spec}R)=R$（(2.2)），否则只是形式右伴随。
- 同一母题的不同字典（p.22–23）：有限集 $X\mapsto\mathcal O(X)=\prod_{x\in X}k$；局部紧 Hausdorff 空间 $X\mapsto C_v(X)=C_0(X)$（在无穷远消失，**不是紧支撑 $C_c$**）的 Gelfand–Naimark 谱 $m\text{-}\operatorname{Spec}A=\operatorname{Hom}_{C^*}(A,\mathbb C)$（非酉也不必先单位化，详见 C52/R1 C02）；交换 von Neumann 代数；仿射概形 $\mathcal O(X)=\Gamma(X,\mathcal O_X)$ 与 $\operatorname{Spec}R$；有理同伦中单连通空间↔连通 cdga。
- 层化公式：若 $R\to\operatorname{End}(V)$ 给出模结构，则对 $U\subset\operatorname{Spec}R$ 开集
  $$\underline V(U)=V\otimes_R\mathcal O(U),\qquad (2.11)$$
  并且 $\operatorname{QCoh}(\operatorname{Spec}R)=R\text{-}\mathbf{mod}$（(2.17)）。支撑 $\operatorname{Supp}(v)$ 记录 $v$ 在底空间何处“活着”（(2.12)）。
- 有限集情形就是按特征射影分解：$V=\bigoplus_{\lambda\in X}V_\lambda$，$V_\lambda=\operatorname{Hom}_{R\text{-}\mathbf{mod}}(k_\lambda,V)$（(2.14)–(2.15)；原式末尾多余 $w$ 是排印笔误）。一般把 $R$ 换成任意交换环就得到拟凝聚层。

## 为何重要

后续每一个“对偶”都是换一个谱字典：Fourier 取 $(\mathbb CG,\ast)$ 的谱（C05）；Tannakian 取张量范畴的谱（C16、C17）；四维 TFT 取局部算子代数的谱（C25、C47）。懂得“膜沿底空间铺开”比记住各版本的名字更重要。

## 前置

交换环、模、局部化与仿射概形；若只求直观，有限集/矩阵情形的特征分解就够。

## 常见混淆

- **把 $\operatorname{Spec}$ 只当作 $\operatorname{Hom}(R,k)$ 的点集。** 代数几何版必须先记录全部局部化与幂零结构；“点是极大理想”的朴素图像不够处理非既约谱。
- **把 $V$（模）与 $\underline V$（层）混同。** 层化保留作用 $R\to\operatorname{End}V$ 的位置信息；只记一个向量空间维数会丢失支撑。
- 物理上作者用“可观测量代数作用在态空间上”解释：$H$ 是 $A$-模而一般不是 $A$ 本身（p.27）；把“谱”读成某个算子的数值特征值集合会漏掉底空间。

## 讨论题

对 $R=k[x]$ 与有限维 $V$，层化 $\underline V$ 在一点 $\lambda$ 的支撑维数对应 Jordan 块的哪些数据？为什么 Gelfand–Naimark 的 $C_v$ 与代数几何的 $\mathcal O$ 可以放进同一“$\operatorname{Spec}$为右伴随”的模板，但必须改变测试范畴？

相关卡：C04、C05、C16、C17、C32、C48。
