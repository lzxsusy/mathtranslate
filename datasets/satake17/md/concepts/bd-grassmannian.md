# Beilinson–Drinfeld Grassmann 簇

> `satake17/concept/bd-grassmannian` · 轨道 B · 仿射 Grassmann 簇 · 状态 dev

> **先自测**：为什么要把仿射 Grassmann 簇整体化成 $X$ 上的族，它比逐点取 $Gr_G$ 多出什么信息？

## 一句话

BD Grassmann 簇把一点的修改整体化：它参数化除子 $D$、$G$-丛 $F$ 与远离 $D$ 的平凡化 $\beta$；纤维在 $x\in X$ 处回到 $Gr_G$，除子空间 $\Sigma$ 的并运算给出整体卷积。

## 定义

设 $X$ 为 $k$ 上光滑几何连通曲线，$\Sigma$ 为相对有效 Cartier 除子的模空间（$\Sigma=\coprod_{n\ge1}X^n/S_n$，式 (10.9)）。BD Grassmann 簇 $\mathcal Gr(G,X)$ 表示函子 $R\mapsto\{(D,F,\beta)\}$：$D\in\Sigma(R)$，$F$ 为 $X_R$ 上的 $G$-torsor，$\beta:F|_{X_R\setminus D}\xrightarrow{\sim}F_0|_{X_R\setminus D}$ 为与平凡 torsor 的同构。

**记号**：$\Sigma$：相对有效 Cartier 除子模空间；$\mathcal LG$、$\mathcal L^+G$：整体环路群；$\widetilde{\mathcal Gr}_j$：$j$ 重卷积 Grassmann 簇。

## 要点（为什么需要它）

1. $\Sigma$ 是除子的模空间而非曲线本身：$X\hookrightarrow\Sigma$ 是连通分支（$x\mapsto D_x$），故「$\mathcal Gr(G,X)$ 是 $Gr_G$ 的整体版」严格说是在这个分支上取纤维。
2. 纤维：$\mathcal Gr(G,X)_x\cong Gr_G$，且整体环路群 $\mathcal LG_x\cong LG$、$\mathcal L^+G_x\cong L^+G$——整体对象在一点处确实退化回局部对象。
3. $\Sigma$ 在并运算 $D_1,D_2\mapsto D_1\cup D_2$ 下是幺半群（命题 10.12），由此定义 $j$ 重卷积 Grassmann 簇 $\widetilde{\mathcal Gr}_j$ 与乘法 $m_j$，得到整体卷积图 (10.14)。
4. 用它可把 $\mathrm{Sat}_G$ 实现为整体 Grassmann 簇上 $L^+G$-等变反常层范畴的全子范畴——这是 §11 证明卷积对称幺半性的舞台。
5. 取 $j=2$ 并在一点 $x$ 处取纤维，就退回 §10 开头的局部卷积图 (10.4)，故整体化是局部卷积的「相对化」。

## 核心公式

$$
\Sigma=\coprod_{n\ge1}X^n/S_n\mathcal Gr(G,X)(R)=\{(D,F,\beta)\}\mathcal Gr(G,X)_x\cong Gr_G
$$

$$
\mathcal Gr(G,X)(R)=\{(D,F,\beta)\}
$$

$$
\mathcal Gr(G,X)_x\cong Gr_G
$$

## 定理与证明（或缺口）

### 命题 10.12（$\Sigma$ 是幺半群）

赋值 $D_1,D_2\mapsto D_1\cup D_2$ 使 $\Sigma$ 成为幺半群。

> 证明状态：**cited**。

出处：`A p.29`

## 常见误解

- BD Grassmann 簇不是 $X\times Gr_G$：$D$ 可取多个点（$X^n/S_n$ 的各分支），纤维在 $D$ 有多重时是卷积 Grassmann 簇而不是单个 $Gr_G$。
- $\Sigma$ 是幺半群不是群：并运算没有逆元，故只有「卷积」没有「逆元对应的几何操作」；把它当群会误以为可以对除子作差。
- 定义用相对有效 Cartier 除子（$D\to S$ 平坦），不是任意闭子概形；平坦性保证 $D$ 在族中不跳跃，等价于 $\Sigma=\coprod X^n/S_n$ 的分层描述。
- torsor 与向量丛要分清：$G$-torsor 只在 $G\hookrightarrow GL_n$ 后才给出向量丛，$\beta$ 是 torsor 的同构而非线性同构。

## 相关卡

[仿射 Grassmann 簇](../concepts/affine-grassmannian.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [一致化定理（Beauville–Laszlo）](../concepts/uniformization.md) · [分解空间](../concepts/factorization-space.md)

## 出处（印刷页）

- A p.29–30（A p.29）
- A p.29（A p.29）

> 说明：据底本 §10（pp.29–30）与译注本 §10 改写；式 (10.9)、(10.14) 与命题 10.12 据页图 p.29 核对。
