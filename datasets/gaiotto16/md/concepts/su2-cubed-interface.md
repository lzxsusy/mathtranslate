# SU(2)³ 三基本界面的显式分析

> `gaiotto16/concept/su2-cubed-interface` · 轨道 §7.1 · 状态 dev

> **先自测**：当 $G=SU(2)$ 时，三基本界面的 $Z$、三个 Higgs 场与典范截面如何用 $2\times2$ 矩阵显式写出？tri-transparent 极限在 BAA 与 BBB 两侧分别对应什么方程？

## 一句话

本卡是 tri-fundamental 界面卡在 $G=SU(2)$ 时的显式版本：$Z$ 的 8 个分量可打包成两个 $2\times2$ 矩阵 $X,Y$，三个 Higgs 场写成 $\Phi=XY-\tfrac12\mathrm{Tr}(XY)$ 等（7.4），并满足同一特征多项式（7.5）与交织关系（7.6）。取三个 SU(2) 丛都为 $K_C^{1/2}\oplus K_C^{-1/2}$ 时，$Z$ 的 8 个分量取特别值（7.7），给出 $\Phi=\Phi'=\Phi''$ 的典范 Hitchin 截面（7.8）–（7.9），以及 $u^{(1)}=u^{(2)}=u^{(3)}$、$\theta^{(1)}+\theta^{(2)}+\theta^{(3)}=0$（7.10）。tri-transparent 情形则对应 $E=E'=E''$ 与 $\Phi+\Phi'+\Phi''=0$（7.11）–（7.12），其 BBB 界面应为三个 Hitchin 系统乘积中 tri-diagonal 的结构层。

## 定义

对 $G=SU(2)$，三个 SU(2) 规范理论的三价界面可由 half-NS5 界面构造：它 S-对偶于 half-D5 界面，后者把三个 SU(2) 规范群相互认同（p.25）。显式地，$Z$ 的 8 个分量 $Z_{\alpha\beta\gamma}$ 可打包成 $X^\alpha_{\ \beta'}=Z_{\alpha\beta+}\epsilon^{\beta\beta'}$ 与 $Y^{\alpha'}_{\ \beta}=Z_{\alpha\beta-}\epsilon^{\alpha\alpha'}$，三个 Higgs 场由（7.4）给出，是 $2\times2$ 无迹矩阵（p.26）。它们满足（7.5）$\det\Phi=\det\Phi'=\det\Phi''$ 与（7.6）的交织关系（p.27）。若三个 SU(2) 丛都取 $K_C^{1/2}\oplus K_C^{-1/2}$，则 $Z$ 的分量取（7.7）的值，$X,Y$ 取（7.8），三个 Higgs 场相等并给出典范 Hitchin 截面（7.9），参数满足（7.10）（p.27）。tri-transparent 界面对应（7.11）$E=E'=E''$ 与（7.12）$\Phi+\Phi'+\Phi''=0$（p.28）。

**记号**：$X,Y$：$Z$ 打包成的两个 $2\times2$ 矩阵；$\Phi,\Phi',\Phi''$：三个 SU(2) 的 Higgs 场；$u^{(a)}_i$：Hitchin 基上的坐标；$\theta^{(a)}$：纤维坐标；$P_i$：第 $i$ 个 Higgs 场的平方长度。

## 要点

1. 几何来源：$SO(4)/USp(2)$ 的 half-NS5 界面就是三个 SU(2) 的三价界面，S-对偶于 $SO(4)/SO(3)$ 的 half-D5 界面，后者把三个 SU(2) 相互认同（p.25）。
2. 矩阵打包：$X^\alpha_{\ \beta'}=Z_{\alpha\beta+}\epsilon^{\beta\beta'}$、$Y^{\alpha'}_{\ \beta}=Z_{\alpha\beta-}\epsilon^{\alpha\alpha'}$；三个 Higgs 场由 $\Phi=XY-\tfrac12\mathrm{Tr}(XY)$、$\Phi'=-YX+\tfrac12\mathrm{Tr}(XY)$ 与 $\Phi''$ 的矩阵形式给出，均为无迹矩阵（p.26）。
3. 代数推论：（7.5）$\det\Phi=\det\Phi'=\det\Phi''$ 即 $u^{(a)}_i=u^{(b)}_i$；（7.6）给出 $\Phi X+X\Phi'=0$、$Y\Phi+\Phi'Y=0$ 的交织关系（p.27）。
4. 典范截面：取 $E=E'=E''=K_C^{1/2}\oplus K_C^{-1/2}$，则（7.7）$Z_{+++}=\varphi$、$Z_{+--}=Z_{-+-}=Z_{--+}=1$，对应（7.8）$X=\begin{pmatrix}0&-1\\\varphi&0\end{pmatrix}$、$Y=\begin{pmatrix}-1&0\\0&1\end{pmatrix}$，从而（7.9）$\Phi=\Phi'=\Phi''=\begin{pmatrix}0&1\\\varphi&0\end{pmatrix}$（p.27）。
5. （7.10）：在上述截面上 $u^{(1)}=u^{(2)}=u^{(3)}$ 且 $\theta^{(1)}+\theta^{(2)}+\theta^{(3)}=0$（p.27）。
6. tri-transparent 的 BAA：（7.11）$E=E'=E''$ 与（7.12）$\Phi+\Phi'+\Phi''=0$；三个 Higgs 场可看成 $C$ 上每点的三个向量，其平方长度 $P_i$ 满足 $P=0$ 时几何退化（p.28）。
7. BBB 一侧：tri-transparent 界面应为三个 Hitchin 系统乘积中 tri-diagonal 的结构层，且与对偶界面的 BAA 分析相容（p.28）。

## 核心公式

$X^\alpha_{\ \beta'}=Z_{\alpha\beta+}\epsilon^{\beta\beta'},\qquad Y^{\alpha'}_{\ \beta}=Z_{\alpha\beta-}\epsilon^{\alpha\alpha'}$（7.3）

$\Phi=\begin{pmatrix}\varphi&0\\0&-\varphi\end{pmatrix},\quad \Phi'=\begin{pmatrix}-\varphi&0\\0&\varphi\end{pmatrix},\quad \Phi''=\begin{pmatrix}0&\varphi\\\varphi&0\end{pmatrix}$（由 7.2 推出，p.26）

$Z_{+++}=\varphi,\qquad Z_{+--}=Z_{-+-}=Z_{--+}=1$（7.7）

$X=\begin{pmatrix}0&-1\\\varphi&0\end{pmatrix},\qquad Y=\begin{pmatrix}-1&0\\0&1\end{pmatrix}$（7.8）

$\Phi=\Phi'=\Phi''=\begin{pmatrix}0&1\\\varphi&0\end{pmatrix}$（7.9）

$u^{(1)}=u^{(2)}=u^{(3)},\qquad \theta^{(1)}+\theta^{(2)}+\theta^{(3)}=0$（7.10）

$E=E'=E'',\qquad \Phi+\Phi'+\Phi''=0$（7.11）–（7.12）

## 常见误解

- 三基本界面与 tri-transparent 界面不是同一个界面：前者在界面处耦合半超多重态，后者只把三个 $G$ 认同；对 SU(2) 二者互为 S-对偶（p.25、p.28）。
- （7.9）$\Phi=\Phi'=\Phi''$ 只在三个丛都取 $K_C^{1/2}\oplus K_C^{-1/2}$、且 $Z$ 取（7.7）特别值时才成立，不是任意三基本解的性质（p.27）。
- （7.12）$\Phi+\Phi'+\Phi''=0$ 是 tri-transparent 的 BAA 条件，不是三基本表示的一般约束；不要把它套到（7.2）的一般解上（p.28）。
- 三个 Higgs 场的三角形几何在 $P=P_1^2+P_2^2+P_3^2-2P_1P_2-2P_1P_3-2P_2P_3=0$ 处退化，不能假设 $P_i$ 全正而把三角形图像当成全局描述（p.28）。
- “$2n$ 种丛 $E$ 的选择”原文写作 It should be possible to show … We leave this for future work，是未完成的期望而非已证结论（p.28）。
- §7.4 的 “The interface should be the structure sheaf …” 也是预期（should be），不能写成已证明的定理（p.28）。

## 相关卡

- [三基本界面](../concepts/tri-fundamental-interface.md)
- [U(1) 粒子–涡旋例子](../concepts/u1-particle-vortex.md)

## 出处（印刷页）

- §6 Ortho-symplectic and SU(2) examples / p.25（`工程文件/work/pages/p026.txt:L9-L12`）
  > Finally, the half-NS5 interface between SO(4) and USp(2) is really a tri-valent interface between three SU(2) gauge groups with very nice properties, S-dual to the half-D5 interface between SO(4) and SO(3), which identiﬁes the three SU(2) gauge groups with each other.
- §7.1 BAA twist for the tri-fundamental interface / p.26（`工程文件/work/pages/p027.txt:L29-L30`）
  > It is also often useful to represent Z as a pair of 2 × 2 matrices X and Y and the Higgs ﬁelds as traceless matrices by raising some indices:
- §7.1 BAA twist for the tri-fundamental interface / p.27（`工程文件/work/pages/p028.txt:L13-L13`）
  > Furthermore, we have intertwining relations such as
- §7.1 BAA twist for the tri-fundamental interface / p.27（`工程文件/work/pages/p028.txt:L26-L28`）
  > It is easy to see that the Lagrangian includes the tri-diagonal of the Hitchin section of the integrable system, associated to the same spin bundle K1/2 used in the deﬁnition of Z:
- §7.3 The tri-transparent interface / p.28（`工程文件/work/pages/p029.txt:L26-L27`）
  > As the gauge ﬁelds for the three theories are identiﬁed, we must have
- §7.4 BBB twist for the tri-transparent interface / p.28（`工程文件/work/pages/p029.txt:L43-L44`）
  > The interface should be the structure sheaf of the tri-diagonal in the product of the three Hitchin systems. This is compatible with the BAA analysis of the dual interface.
- §7.3 The tri-transparent interface / p.27（`工程文件/work/pages/p028.txt:L51-L53`）
  > Following the analysis of [14] or proceeding analogously to our previous examples, one may conclude that at above a generic point in the bases of the Hitchin system, the complex Lagrangian is deﬁned by the equations

> 说明：中文改写自 arXiv:1609.09030v2 第 6 节（印刷页 25）、第 7.1 节（印刷页 26–27）、第 7.3–7.4 节（印刷页 28）；矩阵形式由 p.27 的（7.8）–（7.9）与 p.26 的（7.4）对照写出。
