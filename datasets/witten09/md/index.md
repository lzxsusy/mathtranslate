# witten09 资料卡索引

共 30 张：概念卡 30 张、例子卡 0 张、推导卡 0 张。

## 轨道 §1

**概念卡**

- [电磁对偶（S-对偶）作为几何 Langlands 的物理来源](concepts/electric-magnetic-duality.md) —— 几何 Langlands 通常表述为 Riemann 面上的范畴等价；维滕把它看成四维 $\mathcal N=4$ 超杨–Mills 电磁对偶的推论，再把四维对偶看成六维 $(0,2)$ 理论存在的推论。本文的主线就是这条“降维解释链”。
- [量子场论的三层输出：配分函数、态空间、态向量](concepts/qft-three-layers.md) —— 维滕把 $d$ 维量子场论的输出分成三层：闭 $d$ 流形上的配分函数（一个数）、闭 $(d-1)$ 流形上的态空间（一个向量空间）、以及带边流形给出的态向量。全文用它当坐标系；六维理论之所以“微妙”，正因它的配分函数不再是数，而是一个向量空间（共形块空间）。

## 轨道 §1.2

**概念卡**

- [几何 Langlands 对应：两个范畴的等价](concepts/geometric-langlands-correspondence.md) —— 对 Riemann 面 $C$ 与单链复约化群 $G$，几何 Langlands 说 $\mathrm{Coh}(Y_{G^\vee}(C))$ 与 $Z_G(C)$ 上的 D 模范畴等价；Hecke 算子作用对应点支撑凝聚层，Hecke 特征层是“本征”对象。维滕用四维对偶解释这一等价，而不证明它。

## 轨道 §2

**概念卡**

- [不同维数的缺陷算子](concepts/defects-of-various-dimension.md) —— §2 按支撑维数组织缺陷：一维线算子（Wilson/'t Hooft）、二维面算子（$d-2$ 维流形算子，$d=4$ 时为曲面）、三维流形算子（余维 1，把 $M$ 分成两块）。维滕说，四维里“沿子流形修改理论”到三维为止。
- [面算子与几何 Langlands 的分歧](concepts/surface-operators.md) —— 面算子是 $d$ 维规范理论中支撑在余维 2 子流形 $L$ 上的缺陷：挖去 $L$，要求绕 $L$ 的和乐落在固定共轭类。$d=4$ 时 $L$ 是曲面。几何 Langlands 中它对应“分歧”，但要得到电磁对偶不变的类，还须加入量子参数。
- [三维流形算子与 functoriality](concepts/three-dimensional-operators.md) —— 三维流形算子是支撑在余维 1 子流形 $W\subset M$ 上的缺陷，局部把 $M$ 分成两块。跨过 $W$ 规范群可以从 $G$ 跳到子群 $H$，这种构造与 Langlands 的 functoriality 相关；几何 Langlands 的“万有核”也属于这类构造。
- [Wilson 算子与 't Hooft 算子](concepts/wilson-t-hooft-operators.md) —— Wilson 算子沿环路插入表示 $R$ 的和乐；'t Hooft 算子规定绕环路的奇性落在给定共轭类。四维电磁对偶交换二者，从而把“点支撑凝聚层”与“Hecke 特征层”对应起来。

## 轨道 §3

**概念卡**

- [六维自对偶 gerbe 理论](concepts/selfdual-gerbe.md) —— 六维中三形式 $H$ 可满足自对偶条件 $H=\star H$ 与 $dH=0$；它可看成某种 $U(1)$ gerbe 的曲率。自对偶使作用量 $\int H\wedge\star H$ 恒为零，因此这个“线性但微妙”的理论没有普通的作用量描述。
- [六维实自对偶三形式理论的量子化](concepts/selfdual-threeform-qft.md) —— 实自对偶三形式理论在六维的量子化不能靠路径积分写作用量：自对偶约束把场的一半自由度去掉，配分函数依赖于 $M_6$ 上 gerbe 的拓扑类。解析延拓到欧氏号差后 $H$ 仍自对偶但复化，这是构造该理论的标准工具。

## 轨道 §4

**概念卡**

- [$M_5\times S^1$ 约化与四维 $\mathcal N=4$ 的来源](concepts/m5-reduction.md) —— 六维理论放在 $M_5\times S^1$ 上，沿圆约化得到五维 $G$ 规范理论，作用量 $\propto 1/R$；再把五维理论沿另一个圆约化到四维，得到 $\mathcal N=4$ 超杨–Mills，其复耦合 $\tau=iR/S$ 或 $iS/R$。S-对偶于是等价于交换两个圆。
- [六维 (0,2) 型超共形理论](concepts/six-dimensional-theory.md) —— 对每个单链李群 $G$，存在一个六维共形场论，其 gerbe 的“类型”是 $G$。它是 M5 膜的世界体理论，没有已知拉氏量；紧化到五维给 $G$ 的 5d 规范理论，紧化到四维给 $\mathcal N=4$ 超杨–Mills。这是全文“六维来源”的基石。

## 轨道 §4.1

**概念卡**

- [共形块空间：六维理论的“配分函数”](concepts/conformal-blocks.md) —— 六维 $(0,2)$ 理论没有单一的配分函数：给定 $M_6$ 上的共形结构，得到的是共形块空间中的一个向量。空间的维数依赖 $M_6$ 的拓扑，粘合对应张量积与缩并；S-对偶交换两组循环，作用为 Fourier 变换。
- [Heisenberg 群扩张与共形块的自由度](concepts/heisenberg-extension.md) —— 六维理论的共形块空间上有一个 Heisenberg 群扩张 $1\to U(1)\to F\to H^3(M_6,\mathbb Z)\to 0$ 作用；$H^3$ 的元素标记“插入一个二维曲面算子”，$U(1)$ 中心来自 Poincaré 对偶配对。物理态就是该 Heisenberg 群的表示。

## 轨道 §5.1

**概念卡**

- [圆丛：从乘积到一般纤维化](concepts/circle-fibration.md) —— 最基本的推广是不取乘积 $M_5\times S^1$，而取以 $S^1$ 为纤维的圆丛 $S^1\to M_6\to M_5$。纤维化的扭化由第一 Chern 类（或等价的 $f\in H^2(M_5)$）刻画，它给作用量增加一项 $\Delta I=\frac{i}{2\pi}\int f\wedge\mathrm{CS}(A)$。

## 轨道 §5.2

**概念卡**

- [允许奇性：$U(1)$ 作用不自由时的商](concepts/allowing-singularities.md) —— 圆丛的 $U(1)$ 作用未必自由：可以有固定点，也可以有稳定子为有限子群的非自由轨道。商 $M_5=M_6/U(1)$ 因此可能有奇性。维滕的做法不是避开奇性，而是把它们纳入几何 Langlands 的框架：奇性对应分歧与带重数的点。

## 轨道 §5.2.1

**概念卡**

- [规范反常与 $W$ 上的 WZW 项](concepts/anomaly-cancellation.md) —— 把 $W$ 挖去后，作用量改变 $\Delta I$ 在规范变换下不正定：$\mathrm{CS}(A)\to\mathrm{CS}(A)+dX_2$，故 $\Delta I\to\Delta I-i\int_W X_2$，$X_2=\frac{1}{4\pi}\mathrm{Tr}\,\epsilon\,dA$ 是反常二形式。这个反常由 $W$ 上级 1 的全纯 WZW 模型抵消，于是 $\exp(-\Delta I)$ 是行列式线丛的截面。
- [固定点集 $W$ 与余维计数](concepts/fixed-point-set-w.md) —— 在余维 4 的固定点集上，法空间是 $\mathbb C^2$，$U(1)$ 以 $(z_1,z_2)\mapsto(e^{i\theta}z_1,e^{i\theta}z_2)$ 作用，商 $\mathbb C^2/U(1)\cong\mathbb R^3$；固定点集 $W$ 在 $M_5$ 中是余维 3。链接球面上第一 Chern 类为 1，故 $df=2\pi\delta_W$。

## 轨道 §5.2.2

**概念卡**

- [具体论证：M 理论、D4 膜与级 1 流代数](concepts/concrete-argument.md) —— 把六维理论实现为 M 理论在 $\mathbb R^7\times\mathrm{TN}$ 上、$n$ 个 M5 膜在 $\mathbb R^2\times\mathrm{TN}$ 上；沿 TN 的圆约化得 IIA 理论带 $n$ 个 D4 膜，D4 与 D6 的交点给出 $W=\mathbb R^2\times\{0\}$，其上出现级 1 的 $U(n)$ 流代数。

## 轨道 §5.3

**概念卡**

- [BPS 态与椭圆亏格](concepts/bps-states.md) —— BPS 态是被 $H-P$ 湮灭的态；它们在一族形变下不变，因此可用椭圆亏格 $F(q)=\mathrm{Tr}_V(-1)^F q^P$ 计数。$F(q)$ 只依赖 $q=e^{-2\pi R/S}$（或 $R/S$ 比），是几何 Langlands 两侧比较的桥梁。
- [超凯勒紧化 $M_6=\mathbb R\times S^1\times X$](concepts/hyperkahler-compactification.md) —— 取 $M_6=\mathbb R\times S^1\times X$，$X$ 为超凯勒四流形；因 $\mathbb R\times S^1$ 平坦、$X$ 超凯勒，$M_6$ 有协变常旋量，保留超对称。约化到三维（或二维）后，BPS 态由 $H-P$ 的零模刻画，其计数由椭圆亏格 $F(q)=\mathrm{Tr}_V(-1)^F q^P$ 给出。

## 轨道 §5.4

**概念卡**

- [多 Taub-NUT 空间 $\mathrm{TN}_k$](concepts/multi-taub-nut.md) —— $\mathrm{TN}_k$ 是 $k$ 个中心的 Taub-NUT 空间：$U=1/R^2+\sum_j 1/(2|\vec x-\vec x_j|)$，是 $A_{k-1}$ 奇性的超凯勒消解，拓扑上为 $\mathbb R^4$ 加 $k-1$ 个 2-圈。$k$ 个中心重合时退化为轨形 $\mathbb R^4/\mathbb Z_k$。
- [Taub-NUT 空间：超凯勒度规与三全纯 $U(1)$](concepts/taub-nut.md) —— Taub-NUT 是一个拓扑为 $\mathbb R^4$ 的超凯勒四流形，带一个三全纯 $U(1)$ 等距；度规在无穷远不是平坦 $\mathbb R^4$ 的度规，而是以周长 $2\pi R$ 的圆为纤维的 Hopf 纤维化。它是 §5 全部构造的几何基座。

## 轨道 §5.4.1

**概念卡**

- [$\Gamma_k$：二阶上同调的替代物](concepts/gamma-k.md) —— $\Gamma_k$ 是 $\mathrm{TN}_k$ 上“在无穷远平凡”的线丛类组成的离散群，代替通常的 $H^2(\mathrm{TN}_k,\mathbb Z)$；它带整值二次型 $(L,L)=-\int F\wedge F/4\pi^2$，同构于 $\mathbb Z^k$，对应 $U(k)$ 的权格。$\tilde H^3(W\times\mathrm{TN}_k,\mathbb Z)=H^1(W,\mathbb Z)\otimes\Gamma_k$。

## 轨道 §5.4.2

**概念卡**

- [$\Gamma_k$ 的基与对偶非紧 2-圈](concepts/dual-cycles.md) —— $\Gamma_k$ 有自然基，对应 $\mathrm{TN}_k$ 的 $k$ 个 $U(1)$ 固定点 $\vec x_j$。构造对偶基：取从 $\vec x_j$ 到无穷远的路径 $\ell_j$，令 $C_j=\mu^{-1}(\ell_j)$，这是拓扑为 $\mathbb R^2$ 的非紧 2-圈；线丛 $L_r$ 满足 $\int_{C_j}c_1(L_r)=\delta_{jr}$。

## 轨道 §5.5

**概念卡**

- [两种方法计算 BPS 态空间](concepts/two-ways-bps.md) —— 取 $M_6=\mathbb R\times S^1\times\mathrm{TN}_k$，用两种极限计算 BPS 态空间：$S\to0$（描述 I，四维规范理论侧）与 $R\to0$（描述 II，二维 WZW 侧）。由于共形不变性只依赖 $R/S$，两种结果必须等价；这个等价就是几何 Langlands 在曲面情形的主张。

## 轨道 §5.5.1

**概念卡**

- [描述 I：瞬子模空间的 $L^2$ 调和形式](concepts/description-i.md) —— 在 $S\to0$ 极限，BPS 态由 $\mathbb R\times\mathrm{TN}_k$ 上 $G$ 规范理论的瞬子给出：瞬子是时间无关、在 $\mathrm{TN}_k$ 上反自对偶的联络。其模空间 $M_n$ 的 $L^2$ 调和形式给出 BPS 态：$V=\bigoplus_n H^*_{L^2\mathrm{harm}}(M_n)$（5.16），$P$ 作用为瞬子数。

## 轨道 §5.5.2

**概念卡**

- [两套计算的相等：(5.17) 与几何 Langlands](concepts/bps-algebra-isomorphism.md) —— 两种描述给出同一 BPS 态空间：$\bigotimes_{j=1}^k W_j\cong\bigoplus_n H^*_{L^2\mathrm{harm}}(M_n)$（5.17）。右边按瞬子数与磁荷分次，左边按 $L_0$ 与电荷分次；这个等价与 [24,25,26] 的核心主张平行，是本文对“曲面上的几何 Langlands”的物理论证。
- [描述 II：级 1 仿射 Kac–Moody 模](concepts/description-ii.md) —— 在 $R\to0$ 极限，$\mathrm{TN}_k\to\mathbb R^3$，每个固定点 $\vec x_j$ 上出现级 1 全纯 WZW 模型。BPS 态由仿射 Kac–Moody 代数（在 $U$ 扭化下）的级 1 可积表示给出；$P$ 作用为 $L_0$，其本征值在真空表示中为整数，一般表示则模 $\mathbb Z$ 同余于常数 $r$。

## 轨道 §5.5.3

**概念卡**

- [对偶群：单链假设与非单链的 $\lambda$ 扭化](concepts/dual-group.md) —— 前面的比较默认 $G$ 单链，此时 $G$ 与 $G^\vee$ 同 Lie 代数。对非单链群 $H$，取单链 $G$ 与其外自同构 $\lambda$，使 $H$ 由 $(G,\lambda)$ 描述；六维理论绕 $S^1$ 用 $\lambda$ 扭化，低能给出 $H$ 规范理论，对偶侧是 $\lambda$-扭化的 Kac–Moody。

## 轨道 §5.5.4

**概念卡**

- [带重数的点：$A_{r-1}$ 轨形与级 $r$ WZW](concepts/points-with-multiplicity.md) —— 若 $\mathrm{TN}_k$ 的 $r$ 个中心重合，出现 $A_{r-1}$ 轨形奇性 $\mathbb R^4/\mathbb Z_r$；在描述 I 中 BPS 态按同态 $\varphi:\mathbb Z_r\to G$ 分次，在描述 II 中 $r$ 个级 1 WZW 合并为级 $r$ 的 WZW，其可积模按 $\varphi$ 分解。$E_8$ 的例子给出与三维 Chern–Simons 的对应。

