# 't Hooft 线

> `gaiotto16/concept/thooft-line` · 轨道 §1 · 状态 dev

> **先自测**：论文如何刻画 't Hooft 线？它在 2d Hitchin 系统一侧对应什么对象，为什么它的本征膜是 Hecke 特征层，磁荷 $d$ 又体现在哪里？

## 一句话

论文中的 't Hooft 线是与 Wilson 线相对的磁侧半 BPS 线缺陷：S-对偶把它与 Wilson 线互换（p.2）。它在 2d 一侧不是张量积作用，而是通过 Hecke 对应作用（p.2）；在 $U(1)$ Hitchin 系统中它实现为 BAA 界面，识别两侧 Higgs 场 $\Phi,\Phi'$ 但在插入点对线丛作一次 Hecke 修改、从而平移次数（p.15）。因此它的本征膜是 $\vee D$，对应 Hecke 特征层。

## 定义

论文没有重述 't Hooft 线的标准定义，只在两处使用其性质。第一，它是与 Wilson 线相对的线缺陷：S-对偶交换 Wilson 线与 't Hooft 线（p.2）。第二，它通过 Hecke 对应作用：'T Hooft 算符作用为 Hecke 对应，是几何 Langlands 的关键函子（p.2）。在 $G=U(1)$ 的具体分析中，'t Hooft 线对应 BAA 界面，该界面识别两侧的 Higgs 场 $\Phi$ 与 $\Phi'$，但把两侧线丛 $E,E'$ 在一点处相差一次 Hecke 修改，使线丛次数平移（p.15）；磁荷 $d$ 就是这次平移后的次数，$d$ 也是拓扑 $U(1)_t$ 的荷（p.15–16）。

**记号**：$d$：磁荷（Hitchin 线丛的次数）；$\mathrm{Pic}^d(C)$：次数 $d$ 的线丛纤维；$\mu(Z)$：矩映射；$\vee D$：$D$ 的 S-对偶边界条件。

## 要点

1. 作用方式：'T Hooft 算符通过 Hecke 对应作用，论文称这是几何 Langlands 的关键函子（p.2）。
2. 本征膜：$D$ 给出 Wilson 线的本征膜，于是 $\vee D$ 给出 't Hooft 线的本征膜，即 Hecke 特征层（p.2）。
3. 与 Wilson 线的关系：S-对偶交换两类线缺陷（p.2）；论文只把它作为 $\mathcal N=4$ 的已知物理对偶使用，未加证明。
4. $U(1)$ 几何：'t Hooft 线对应 BAA 界面，$\Phi=\Phi'$ 但 $E,E'$ 相差一次 Hecke 修改，次数被平移（p.15）。
5. 磁荷的几何体现：磁荷把 Hitchin 线丛的次数从 $0$ 变为 $d$，纤维成为 $\mathrm{Pic}^d(C)$，于是有模空间族 $M_d$ 与膜 $B_d$（p.15）。
6. 荷的识别：在 Neumann 边界条件上存在由电流 $*F$ 生成的拓扑 $U(1)_t$ 因子，$d$ 可等同于该荷（p.15–16）。

## 核心公式

$\Phi=\Phi',\qquad E'\ \text{与}\ E\ \text{在}\ z\in C\ \text{处相差一次 Hecke 修改}$（p.15）

$\deg E:\ 0\ \longrightarrow\ d,\qquad \text{fiber}=\mathrm{Pic}^d(C)$（p.15）

$d=Q_{U(1)_t}$（p.15–16）

## 常见误解

- 论文没有给出 't Hooft 线的标准定义（磁荷、Dirac 量子化、作为磁单极世界线）；它只使用 S-对偶像与 Hecke 作用。把这些标准内容写成论文原文会失真。
- 论文只说 Hecke 修改“shifts the degree of the bundle”，没有给出 $\pm$ 号约定；不要替它补一个确定的符号。
- “S-对偶交换 Wilson 线与 't Hooft 线”是物理陈述，不是定理；在非阿贝尔情形对偶边界条件还需要边界 SCFT $T[G]$（p.2）。
- 磁荷 $d$ 与电荷 $q$ 在论文中是“roughly exchanged”（p.15），不是严格的整数互换；$q$ 还依赖线丛代表元的选取。

## 相关卡

- [Wilson 线](../concepts/wilson-line.md)
- [S-对偶交换 Wilson 线与 't Hooft 线](../concepts/s-duality-wilson-thooft.md)
- [Hecke 特征层](../concepts/hecke-eigensheaf.md)

## 出处（印刷页）

- §1 Introduction and conclusions / p.2（`工程文件/work/pages/p003.txt:L2-L3`）
  > ’T Hooft operators act by Hecke correspondences, functors which play a key role in Geometric Langlands.
- §1 Introduction and conclusions / p.2（`工程文件/work/pages/p003.txt:L7-L8`）
  > As a consequence, the S-dual boundary condition ∨D will produce “eigenbranes” for the action of ’t Hooft lines, i.e. Hecke eigensheaves.
- §3 A rich example: particle-vortex duality in U(1) gauge theory / p.15（`工程文件/work/pages/p016.txt:L28-L30`）
  > A ’t Hooft line maps to a BAA interface which identiﬁes the Higgs ﬁelds Φ and Φ′ on the two sides, but relates the line bundles E and E′ by a Hecke modiﬁcation at a point, which shifts the degree of the bundle.
- §3 A rich example: particle-vortex duality in U(1) gauge theory / p.15（`工程文件/work/pages/p016.txt:L15-L16`）
  > The magnetic charge modiﬁes the Hitchin moduli space by shifting the degree of the line bundle from 0 to d so that the ﬁber of the Hitchin ﬁbration is Picd(C)
- §3 A rich example: particle-vortex duality in U(1) gauge theory / p.15–16（`工程文件/work/pages/p016.txt:L36-L36; 工程文件/work/pages/p017.txt:L2-L2`）
  > The degree d can be identiﬁed with the U(1)t charge of the state.

> 说明：中文改写自 arXiv:1609.09030v2 第 1 节（印刷页 2）与第 3 节（印刷页 15–16）；术语依 glossary.tsv（'t Hooft line / 'T Hooft、磁荷、Hecke 修改、局部系统、本征膜）。标准定义部分为补全说明，正文未给出。
