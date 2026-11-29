# 三基本界面

> `gaiotto16/concept/tri-fundamental-interface` · 轨道 §7 · 状态 dev

> **先自测**：三基本界面在 BAA/BBB 扭转下分别对应什么？$Z$ 的 8 个分量如何组成三个 Higgs 场，为何它们有相同的特征多项式？

## 一句话

三基本界面是三个四维 $\mathcal N=4$ 规范理论会合于同一个三维超曲面的三价界面；紧化到 $\Sigma\times C$ 后它是三个 Hitchin 模空间乘积中的膜，并可给出函子性的运算。对 $G=SU(2)$，边界超多重态 $Z$ 是 $E\otimes E'\otimes E''\otimes K_C^{1/2}$ 的截面，有 8 个分量 $Z_{\alpha\beta\gamma}$；三个矩映射把三个 Higgs 场写成 $Z$ 的双线性式（7.2），等价于矩阵形式（7.4），并推出三个 Higgs 场的特征多项式相同（7.5）。BBB 侧的 Dirac–Higgs 丛是 $\Phi\oplus\Phi'\oplus\Phi''$ 的 cokernel，在 $P=0$ 处秩从 8 降到 6。

## 定义

三个四维 $\mathcal N=4$ 规范理论沿同一个三维超曲面会合，形成三价界面；紧化后它给出三个 Hitchin 模空间乘积中的膜，这种三路界面可以给出函子性运算（p.25）。对 $G=SU(2)$，边界超多重态标量 $Z$ 是 $E\otimes E'\otimes E''\otimes K_C^{1/2}$ 的截面，三个 $E$ 分别对应三个 SU(2) 的二重表示，共 8 个分量 $Z_{\alpha\beta\gamma}$（p.26）。BAA 条件为 $\bar D_z Z=0$ 与 $\Phi^{(a)}=\mu^{(a)}(Z)$（7.1）；分量形式（7.2）给出三个 Higgs 场，它们是对称无迹矩阵。引入 $X,Y$ 后可写成（7.4），并推出（7.5）三个特征多项式相同。BBB 侧的三基本 Dirac–Higgs 丛是 $\Phi\oplus\Phi'\oplus\Phi''$ 在 $E\otimes E'\otimes E''$ 上的 cokernel（p.28）。

**记号**：$Z_{\alpha\beta\gamma}$：三个二重表示的三重张量箱；$\mu^{(a)}$：第 $a$ 个 SU(2) 的矩映射；$\Phi^{(a)}$：对应的 Higgs 场（也记作 $\Phi,\Phi',\Phi''$）；$X,Y$：两个 $2\times2$ 矩阵；$P$：描述秩降的四次多项式。

## 要点

1. 几何位置：三个四维理论的三价界面紧化后是 $M_H(C,G)^{\times3}$ 中的膜，对应一个函子性且结合的运算（p.25）。
2. $SU(2)$ 的 S-对偶：三基本界面 S-对偶于对三个规范群都取 Neumann、并耦合单个非反常半超多重态，后者取值在 $\mathrm{Sym}^3(\mathbb C^2)$（p.25）。
3. 出处：该 S-对偶可由 half-NS5 与 half-D5 界面或 6d $(2,0)$ 理论得到；一般 $G$ 需要非平凡界面 SCFT，超出本文范围（p.25）。
4. 建构：$Z$ 是 $E\otimes E'\otimes E''\otimes K_C^{1/2}$ 的截面，8 个分量；BAA 方程为 $\bar D_z Z=0$ 与 $\Phi^{(a)}=\mu^{(a)}(Z)$（7.1）（p.26）。
5. 分量形式（7.2）：$\Phi^{(1)}_{\alpha\alpha'}=\tfrac12 Z_{\alpha\beta\gamma}Z_{\alpha'\beta'\gamma'}\epsilon^{\beta\beta'}\epsilon^{\gamma\gamma'}$，其余两个同理轮换；$\epsilon_{+-}=1$，$\epsilon_{-+}=-1$，Higgs 场为对称矩阵（p.26）。
6. 矩阵形式（7.4）：$\Phi=XY-\tfrac12\mathrm{Tr}(XY)$，$\Phi'=-YX+\tfrac12\mathrm{Tr}(XY)$，$\Phi''=\begin{pmatrix}\tfrac12\mathrm{Tr}(XY)&\det X\\-\det Y&-\tfrac12\mathrm{Tr}(XY)\end{pmatrix}$；由此推出（7.5）$\det\Phi=\det\Phi'=\det\Phi''$，即 $u^{(a)}_i=u^{(b)}_i$（p.26–27）。
7. 交织关系（7.6）：$\Phi X+X\Phi'=0$，$Y\Phi+\Phi'Y=0$；它们控制 $Z$ 与三个 Higgs 场的代数关系（p.27）。
8. BBB 一侧：三基本表示的 Dirac–Higgs 丛一般是若干线丛之和，即 $\Phi\oplus\Phi'\oplus\Phi''$ 的 cokernel；在 $P=P_1^2+P_2^2+P_3^2-2P_1P_2-2P_1P_3-2P_2P_3=0$ 处秩从 8 降到 6，Fock 空间秩为 $2^n$，$n=8g-8$（p.28）。

## 核心公式

$\bar D_z Z=0,\qquad \Phi^{(a)}=\mu^{(a)}(Z)$（7.1）

$\Phi^{(1)}_{\alpha\alpha'}=\tfrac12 Z_{\alpha\beta\gamma}Z_{\alpha'\beta'\gamma'}\epsilon^{\beta\beta'}\epsilon^{\gamma\gamma'},\quad \epsilon_{+-}=1,\ \epsilon_{-+}=-1$（7.2）

$X^\alpha_{\ \beta'}=Z_{\alpha\beta+}\epsilon^{\beta\beta'},\qquad Y^{\alpha'}_{\ \beta}=Z_{\alpha\beta-}\epsilon^{\alpha\alpha'}$（7.3）

$\Phi=XY-\tfrac12\mathrm{Tr}(XY),\quad \Phi'=-YX+\tfrac12\mathrm{Tr}(XY),\quad \Phi''=\begin{pmatrix}\tfrac12\mathrm{Tr}(XY)&\det X\\-\det Y&-\tfrac12\mathrm{Tr}(XY)\end{pmatrix}$（7.4）

$\det\Phi=\det\Phi'=\det\Phi''\ \Longleftrightarrow\ u^{(a)}_i=u^{(b)}_i$（7.5）

$\Phi X+X\Phi'=0,\qquad Y\Phi+\Phi'Y=0$（7.6）

$$
P=P_1^2+P_2^2+P_3^2-2P_1P_2-2P_1P_3-2P_2P_3,\quad \mathrm{rank}\,\mathrm{Fock}=2^n,\ n=8g-8
$$

## 常见误解

- 三基本界面不等于 tri-transparent 界面：前者在界面处耦合半超多重态，后者只把三个 $G$ 直接认同、不加额外物质（p.25、p.28）；对 SU(2) 两者恰好 S-对偶。
- 一般 $G$ 的三基本界面需要非平凡界面 SCFT，论文只处理 SU(2) 情形（p.25）；不要把 SU(2) 结果当成任意 $G$ 的定理。
- （7.2）的 $\epsilon$ 约定为 $\epsilon_{+-}=1$、$\epsilon_{-+}=-1$，指标位置不能随意上升；否则（7.4）的系数与迹部分会错。
- “三个 Higgs 场特征多项式相同”是（7.4）的代数推论，不意味着三个 Hitchin 系统被认同；模空间仍是三重乘积（p.26–27）。
- Fock 空间秩 $2^n$ 中的 $n$，是多项式 $P$ 的零点数 $8g-8$，不是 $2g-2$（p.28）。
- 这一构造是对几何 Langlands 的物理实现/期望，不是对几何 Langlands 对应的证明；不要写成“本文证明了几何 Langlands”。

## 相关卡

- [界面与畴壁](../concepts/interface-domain-wall.md)
- [SU(2)³ 三基本界面的显式分析](../concepts/su2-cubed-interface.md)

## 出处（印刷页）

- §7 Tri-fundamental SU(2) × SU(2) × SU(2) interface / p.25（`工程文件/work/pages/p026.txt:L19-L23`）
  > In this section we look at an example of interface between three gauge theories, leading to branes in the product of three Hitchin moduli spaces. This could also be used to produce a functorial operation on the category of branes. The particular example we consider here actually gives an associative operation. It would be nice to explore it further.
- §7 Tri-fundamental SU(2) × SU(2) × SU(2) interface / p.25（`工程文件/work/pages/p026.txt:L28-L30`）
  > For G = SU(2), the interface is S-dual to a Neumann boundary condition for all three gauge groups coupled to a single non-anomalous half-hypermultiplet transforming in the product of the fundamental representations of SU(2) × SU(2) × SU(2).
- §7 Tri-fundamental SU(2) × SU(2) × SU(2) interface / p.25（`工程文件/work/pages/p026.txt:L33-L34`）
  > The generalization to other groups G involves a non-trivial interface SCFT which brings the problem out of the scope of this paper.
- §7.1 BAA twist for the tri-fundamental interface / p.26（`工程文件/work/pages/p027.txt:L5-L7`）
  > The hypermultiplet scalar ﬁeld Z is a section of E ⊗E′ ⊗E′′ ⊗K1/2, where E, E′, E′′ are the bundles associated to the irreducible doublet representations of the three SU(2) groups.
- §7.1 BAA twist for the tri-fundamental interface / p.26（`工程文件/work/pages/p027.txt:L10-L13`）
  > The corresponding Lagrangian manifold in the product of three copies of the SU(2) Hitchin system is deﬁned by the equations
- §7.1 BAA twist for the tri-fundamental interface / p.27（`工程文件/work/pages/p028.txt:L26-L28`）
  > It is easy to see that the Lagrangian includes the tri-diagonal of the Hitchin section of the integrable system, associated to the same spin bundle K1/2 used in the deﬁnition of Z:
- §7.2 BBB twist for the tri-fundamental interface / p.28（`工程文件/work/pages/p029.txt:L7-L8`）
  > The Dirac-Higgs bundle for the tri-fundamental representation is generically a sum of lines deﬁned by the cokernel of the map Φ ⊕Φ′ ⊕Φ′′ on the tri-fundamental bundle.
- §7.2 BBB twist for the tri-fundamental interface / p.28（`工程文件/work/pages/p029.txt:L16-L18`）
  > As the rank drops by 2 at the special loci, each will contribute a two-dimensional sub-bundle. Thus the rank of the Fock space should be 2n, where n = 8g −8 is the number of zeroes of P.

> 说明：中文改写自 arXiv:1609.09030v2 第 7 节（印刷页 25）、第 7.1 节（印刷页 26–27）与第 7.2 节（印刷页 28）；术语依 glossary.tsv（tri-fundamental 三基本、tri-transparent 三透明、Hitchin 模空间、矩映射）。
