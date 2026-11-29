# Wilson 线

> `gaiotto16/concept/wilson-line` · 轨道 §1 · 状态 dev

> **先自测**：Wilson 线在论文的 4d/2d 对应中如何定义，它在 2d 一侧对应什么膜、如何作用于 Chan-Paton 丛？为什么 Dirichlet 边界条件是它的本征膜？

## 一句话

在 4d $\mathcal N=4$ 规范理论放到 $\Sigma\times C$ 的框架里，Wilson 线是插在 $C$ 上一点、由沿 $\Sigma$ 方向取规范联络与标量场路径排序指数给出的半 BPS 线缺陷。论文用它解释 Dirichlet 边界条件为何是 Wilson 线的本征膜：Dirichlet 恰好固定了进入路径排序指数的边界场值。S-对偶把 Wilson 线与 't Hooft 线互换；在 $U(1)$ Hitchin 系统中，Wilson 线具体化为两个 Hitchin 模空间对角上的 BBB 膜，其 Chan-Paton 丛是线丛在插入点的限制。

## 定义

论文没有重述 Wilson 线的标准定义，只在论证中调用其定义性特征：它是插在 $C$ 上一点 $z$ 处的半 BPS 线缺陷（p.1），其算符由沿 $\Sigma$ 中曲线的规范联络与标量场的路径排序指数给出（p.2）。一个 Wilson 线因此由插入点 $z\in C$、表示 $R$ 以及沿 $\Sigma$ 的闭合曲线 $\gamma$ 刻画；取迹 $\mathrm{Tr}_R$ 是标准定义的组成部分，论文只用其“路径排序指数”这一特征。在 2d 约化图像中，插在 $z$ 的线缺陷对应 2d 系统中的界面/函子，而 Wilson 线的作用是“把膜的 Chan-Paton 丛与某个固定参考丛做张量积”（p.1–2）。

**记号**：$W_R(\gamma,z)$：$z\in C$ 为插入点，$\gamma\subset\Sigma$ 为闭合曲线，$R$ 为规范群 $G$ 的表示；$\mathcal P\exp\oint_\gamma$ 为路径排序指数；2d 侧写作 $E\mapsto E\otimes E_z$。

## 要点

1. Wilson 线是半 BPS 线缺陷，插在 $C$ 的点上；论文在引言中把这类线缺陷作为 4d 理论映射到 2d 界面/函子的信息来源（p.1）。
2. Wilson 线的算符含规范联络与标量场的路径排序指数；Dirichlet 边界条件给出它的本征膜，理由是 $D$ 固定了这些场在边界的值（p.2）。
3. 由于 $D$ 的边界数据本身标记 $C$ 上的一个 $G$ 局部系统（p.1），Wilson 线的本征膜正是局部系统一侧的对象：论文用这一点解释 S-对偶边界条件 $\vee D$ 给出 't Hooft 线的本征膜、即 Hecke 特征层（p.2）。
4. 在 2d 一侧，Wilson 线通过“与固定参考丛张量积”作用于膜的 Chan-Paton 丛，而不是作为独立的膜出现（p.1–2）。
5. 在 $U(1)$ Hitchin 系统中，Wilson 线对应两个 Hitchin 模空间对角上的 BBB 膜，Chan-Paton 丛为线丛在 $z$ 点的限制 $E_z$（p.15）。
6. 在 $U(1)$ 情形，边界条件还可携带未破缺 2d 规范对称性的表示数据 $q$，论文把它等同于整体对称 $U(1)_b$ 的荷（p.15–16）。

## 核心公式

$W_R(\gamma,z)=\mathrm{Tr}_R\,\mathcal P\exp\oint_{\gamma\subset\Sigma}\bigl(A_\mu\dot x^\mu+\Phi_i\,n^i|\dot x|\bigr)\,dt$（半 BPS Wilson 线的一般写法；论文只引用其中的路径排序指数，p.2）

$E\ \longmapsto\ E\otimes E_z$（2d 侧：与固定参考丛张量积，p.1–2）

$E_z=E|_z$（$U(1)$ 例中对角 BBB 膜的 Chan-Paton 丛，p.15）

## 常见误解

- 论文正文没有给出 Wilson 线的标准定义（表示 $R$、取迹、闭合曲线），只提到“路径排序指数”；定义段中的表示与取迹是补全的标准内容，不能当作论文原文引用。
- 印刷页 1 末行的句子在页末截断为 “... in a simple”，续文在印刷页 2 首行 “manner, by tensor product ...”；只引一页会得到不完整的句子，必须跨页引用并注明两个锚点。
- “Wilson 线作用在 Chan-Paton 丛上”是 2d 约化后膜/界面层面的陈述，不是 4d 理论中 Wilson 线期望值的定义；两者不可倒置。
- S-对偶交换 Wilson 线与 't Hooft 线是论文的物理陈述（p.2），不是已证的数学定理；论文只在半 BPS 边界条件与 $U(1)$ 例子中实际使用它。

## 相关卡

- ['t Hooft 线](../concepts/thooft-line.md)
- [S-对偶交换 Wilson 线与 't Hooft 线](../concepts/s-duality-wilson-thooft.md)
- [Neumann 边界条件](../concepts/neumann-boundary-condition.md)

## 出处（印刷页）

- §1 Introduction and conclusions / p.1（`工程文件/work/pages/p002.txt:L35-L36`）
  > Dirichlet boundary conditions in the four-dimensional gauge theory map to the most basic objects on one side of the GL duality, labelled by a G local system on C.
- §1 Introduction and conclusions / p.1–2（`工程文件/work/pages/p002.txt:L45-L45; 工程文件/work/pages/p003.txt:L2-L2`）
  > Wilson lines act on the Chan-Paton bundle of branes in a simple manner, by tensor product with a certain reference bundle.
- §1 Introduction and conclusions / p.2（`工程文件/work/pages/p003.txt:L4-L7`）
  > Dirichlet boundary conditions D produce “eigenbranes” for the action of Wilson lines, simply because they ﬁx the value at the boundary of the connection and scalar ﬁelds which enter the Wilson line path-ordered exponential. S-duality exchanges Wilson lines and ’t Hooft lines.
- §3 A rich example: particle-vortex duality in U(1) gauge theory / p.15（`工程文件/work/pages/p016.txt:L30-L32`）
  > A Wilson line maps to a BBB brane on the diagonal of the two Hitchin moduli spaces, whose Chan-Paton bundle Ez is given by the line bundle restricted to a point z on C.

> 说明：中文改写自 arXiv:1609.09030v2 第 1 节（印刷页 1–2）与第 3 节（印刷页 15）的相关段落；术语依 glossary.tsv（Wilson line / Wilson operator、本征膜、局部系统、Chan-Paton 丛）。论文未重述 Wilson 线的标准定义，定义段中的表示与取迹属补全说明。
