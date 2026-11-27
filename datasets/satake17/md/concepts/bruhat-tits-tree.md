# Bruhat–Tits 树

> `satake17/concept/bruhat-tits-tree` · 轨道 A · 经典 Satake 与 Bruhat–Tits 树 · 状态 dev

> **先自测**：$SL_2$ 的 Bruhat–Tits 树为什么能同时承载 Hecke 算子与仿射 Grassmann 簇的几何？

## 一句话

顶点是 $K^2$ 中格的相似类，两顶点按指数差 $1$ 连边，所得图是 $(q+1)$-正则树；$SL_2$ 在其上作用，距离 $n$ 的平均算子 $T_n$ 给出经典 Satake 定理。

## 定义

设 $K$ 为完备离散赋值域，$O_K$ 为整数环，$\pi$ 为素元，剩余域 $O_K/\mathfrak m\cong\mathbb F_q$（$q<\infty$）。格 $L\subset K^2$ 按 $L_1=\pi^\ell L_2$ 取相似类，相似类构成顶点集；对两顶点 $v,w$ 取代表格 $L_1,L_2$，由主除子定理取基 $\{e,f\}$ 与 $m,n\in\mathbb Z$ 使 $\{\pi^m e,\pi^n f\}$ 是 $L_2$ 的基，规定 $v,w$ 连边当且仅当 $|m-n|=1$。所得图 $G$ 连通（命题 2.6）且无环（命题 2.7、推论 2.8），因而是树。

**记号**：$G$：Bruhat–Tits 树；顶点集 $PGL_2(K)/PGL_2(O_K)$；$T_nf(v)=\frac1n\sum_{|w-v|=n}f(w)$，$n\in\mathbb N$。

## 要点（为什么需要它）

1. 顶点不是格本身而是格的相似类：若忘记 $L\sim\pi^\ell L$ 这一步，得到的是 $GL_2(K)/GL_2(O_K)$，那是仿射 Grassmann 簇（一个 ind-概形），不是树。
2. 边判据 $|m-n|=1$ 依赖主除子定理选出的指数对：底本专门加脚注说明定理 2.5 的唯一性足以让「加边」良定义，即使 $m,n$ 本身不唯一。
3. 命题 2.6 给连通性（任两格可用一串指数差 $1$ 的格相接），命题 2.7 把任一简单链搬到标准链 $O_Ke_1+O_Ke_2\supset O_K\pi e_1+O_K\pi e_2\supset O_K\pi^2e_1+O_K\pi^2e_2\supset\cdots$，推论 2.8 由此排除环。
4. $SL_2(K)$ 的作用保持 $m-n$ 的奇偶，故树是二分图；对应的几何事实是 $PGL_2$ 的仿射 Grassmann 簇有两个连通分支。
5. 双陪集 $PSL_2(O_K)\backslash PSL_2(K)/PSL_2(O_K)$ 与正整数一一对应，而正整数正是 $SL_2$ 的最高权；球面的 Hecke 代数因此与 $SL_2$ 的表示环同构（定理 2.9）。

## 核心公式

$$
v\sim w\iff |m-n|=1T_nf(v)=\frac{1}{n}\sum_{|w-v|=n}f(w)PSL_2(O_K)\backslash PSL_2(K)/PSL_2(O_K)\;\cong\;\mathbb Z_{\ge0}
$$

$$
T_nf(v)=\frac{1}{n}\sum_{|w-v|=n}f(w)
$$

$$
PSL_2(O_K)\backslash PSL_2(K)/PSL_2(O_K)\;\cong\;\mathbb Z_{\ge0}
$$

## 定理与证明（或缺口）

### 命题 2.6–推论 2.8（连通且为树）

图 $G$ 连通，且任一简单链都可被 $GL_2(K)$ 搬到标准链，故 $G$ 是树。

> 证明状态：**sketch**。命题 2.7 的证明底本只给 sketch：需用剩余域有限与 $\mathfrak m$-进拓扑证明无穷乘积 $\begin{pmatrix}1&\sum x_i\\0&1\end{pmatrix}$ 收敛；本卡不补细节。

出处：`A p.4`

### 定理 2.9（经典 Satake 定理）

树上的 Hecke 算子 $T_n$ 两两交换，且生成一个同构于 $SL_2$ 表示环的代数。

> 证明状态：**cited**。

出处：`A p.5`

## 常见误解

- 树是秩一的 Bruhat–Tits 大楼：一般约化群得到的是单纯复形（大楼），把「树」逐字推广成「图」会丢掉高维的公寓与胞腔结构。
- 底本命题 2.6 的证明把 $\{\pi^m e,\pi^n f\}$ 误印为 $\{\pi^m e,\pi^m f\}$（页图 p.4），按定理 2.5 应保留两个独立指数；照抄会得到一个错误的「基」。
- Hecke 算子的归一化写作 $1/n$，正文却称它是 average；在 $(q+1)$-正则树上距 $v$ 为 $n$ 的顶点有 $(q+1)q^{n-1}$ 个（$n\ge1$），真正的平均要除以这个数。$1/n$ 既非顶点数也非 $q$ 的幂，属底本约定；标量不改变 $T_n$ 的交换性与生成性。
- §1 用 $k$ 记底域（通常 $k=\mathbb C$），§2 用 $K$ 记局部域；二者只差形式 Laurent 级数，但 $k$ 没有离散赋值。把本节构造里的 $K$ 换成 $k$ 会立刻失去 $\pi$ 与 $v$，也就没有树。

## 相关卡

[$K^2$ 中的格与主除子定理](../concepts/lattice-in-k2.md) · [Hecke 算子与经典 Satake 定理](../concepts/hecke-operator.md) · [仿射 Grassmann 簇](../concepts/affine-grassmannian.md) · [几何 Satake 定理](../concepts/geometric-satake.md)

## 出处（印刷页）

- A p.2–4（A p.3）
- A p.4（A p.4）
- A p.4（A p.4）

> 说明：据底本 §2（pp.3–4）与译注本 §2 改写；Hecke 算子归一化 $1/n$、命题 2.6 的指数笔误均据页图 p.4 核对，后者未入勘误登记表。
