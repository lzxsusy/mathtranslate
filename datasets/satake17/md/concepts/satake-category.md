# Satake 范畴 $\mathrm{Sat}_G$

> `satake17/concept/satake-category` · 轨道 O · 总览与主定理 · 状态 dev

> **先自测**：$\mathrm{Sat}_G$ 作为范畴由哪些对象与运算构成，为什么它恰好适合做 Tannaka 重构的输入？

## 一句话

$G(O)$-等变反常层构成的阿贝尔范畴 $\mathrm{Sat}_G$ 在卷积下对称幺半，经纤维函子 $H^\bullet$ 等价于 $G^\vee$ 的有限维表示；卷积由 Hecke 图定义，分解定理保证 $H^\bullet$ 是张量函子。

## 定义

设 $G$ 为连通约化群，$LG:R\mapsto G(R((t)))$，$L^+G:R\mapsto G(R[[t]])$，$Gr_G=LG/L^+G$。几何 Satake 范畴定义为 $\mathrm{Sat}_G:=P_{L^+G}(Gr_G)$，即 $Gr_G$ 上 $L^+G$-等变 $\ell$-进反常层（$\ell\ne\mathrm{char}\,k$）构成的范畴。由于 $(Gr_G)_{\mathrm{red}}=\varinjlim_i\overline{\mathcal O_i}$（$\mathcal O_i$ 为射流群 $G_i$ 作用的轨道空间），也有 $\mathrm{Sat}_G=\varinjlim_iP_{L^+G}(\overline{\mathcal O_i})$。

**记号**：$\mathrm{Sat}_G$：Satake 范畴；$\star$：卷积；$IC_\mu$：$Gr_\mu$ 的相交复形；$H^\bullet$：整体上同调纤维函子。

## 要点（为什么需要它）

1. $\mathrm{Sat}_G$ 是阿贝尔范畴（命题 10.3），不是整个导出范畴 $D^b_{L^+G}(Gr_G)$：反常 t-结构的心才是它，$\star$ 先在导出范畴上定义、再证明在心上封闭。
2. 卷积由 Hecke 图给出：$A_1\star A_2:=m_!(A_1\widetilde\boxtimes A_2)$，其中 $\widetilde\boxtimes$ 是 $LG\times^{L^+G}Gr_G$ 上的唯一下降；定理 10.7 断言两个反常层卷积后仍反常。
3. 分解定理给出非典范同构 $H^\bullet(A_1\star A_2)\cong H^\bullet(A_1)\otimes H^\bullet(A_2)$；这是 $H^\bullet$ 成为张量函子、从而可以跑 Tannaka 重构的关键一步。
4. 对象按 Schubert 层组织：单对象是 $IC_\mu$（$\mu$ 支配），而 $\mathrm{Sat}_G$ 的半单性等价于 $G^\vee$ 的表示范畴半单——这是轨道 D/F 的推导卡要证的内容。
5. $(Gr_G)_{\mathrm{red}}=\varinjlim_i\overline{\mathcal O_i}$ 与 $L^+G=\varprojlim_iG_i$ 把 ind-概形上的等变层化为有限维轨道空间上的层，这是 $\mathrm{Sat}_G$ 可计算的技术基础。

## 核心公式

$$
\mathrm{Sat}_G:=P_{L^+G}(Gr_G)A_1\star A_2:=m_!(A_1\widetilde\boxtimes A_2)H^\bullet(A_1\star A_2)\cong H^\bullet(A_1)\otimes H^\bullet(A_2)
$$

$$
A_1\star A_2:=m_!(A_1\widetilde\boxtimes A_2)
$$

$$
H^\bullet(A_1\star A_2)\cong H^\bullet(A_1)\otimes H^\bullet(A_2)
$$

## 定理与证明（或缺口）

### 命题 10.3（阿贝尔性）

$\mathrm{Sat}_G$ 是阿贝尔的 $\overline{\mathbb Q}_\ell$-线性范畴。

> 证明状态：**cited**。

出处：`A p.28`

### 定理 10.7（卷积保持反常性）

若 $A_1,A_2$ 是 $L^+G$-等变反常层，则 $A_1\star A_2$ 仍是反常层。

> 证明状态：**cited**。

出处：`A p.28`

## 常见误解

- $\mathrm{Sat}_G$ 与 $D^b_{L^+G}(Gr_G)$ 不同：前者只是后者的心；「卷积保持反常性」（定理 10.7）是需要证明的定理，不是定义的一部分。
- 等变性要对 $L^+G=\varprojlim_iG_i$（pro-代数群）取，不是对某个有限维商 $G_i$ 取；只在 $G_i$ 层面等变会漏掉射流层级之间的相容性。
- 底本定义 10.1 把第 $i$ 个射流群写成 $G_i:R\mapsto G(R[t]/(t^{n+1}))$，指标 $i$ 与 $n$ 混用（页图 p.28），按上下文应为 $t^{i+1}$；照抄会得到错的射流层级。
- 系数是 $\overline{\mathbb Q}_\ell$（$\ell\ne\mathrm{char}\,k$），不是 $\mathbb C$：虽然几何在 $\mathbb C$ 上做，反常层形式体系要求 $\ell$-进系数，$H^\bullet$ 也取 $\ell$-进上同调。

## 相关卡

[几何 Satake 定理](../concepts/geometric-satake.md) · [仿射 Grassmann 簇](../concepts/affine-grassmannian.md) · [Schubert 胞腔与维数公式 $\langle2\rho,\mu\rangle$](../concepts/schubert-cell.md) · [Langlands 对偶群](../concepts/langlands-dual-group.md)

## 出处（印刷页）

- A p.28–29（A p.28）
- A p.28（A p.28）

> 说明：据底本 §10（pp.28–29）与译注本 §10 改写；定义 10.1 的 $i$/$n$ 指标混用据页图 p.28 核对，未入勘误登记表。
