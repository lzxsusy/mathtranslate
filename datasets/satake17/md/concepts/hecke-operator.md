# Hecke 算子与经典 Satake 定理

> `satake17/concept/hecke-operator` · 轨道 A · 经典 Satake 与 Bruhat–Tits 树 · 状态 dev

> **先自测**：距离 $n$ 的平均算子为什么两两交换，并且恰好生成 $SL_2$ 的表示环？

## 一句话

在 Bruhat–Tits 树的顶点函数上，$T_n$ 取距离 $n$ 处的平均；诸 $T_n$ 两两交换并生成同构于 $SL_2$ 表示环的代数，这是经典 Satake 定理，也是几何 Satake 的去范畴化前身。

## 定义

设 $X$ 为 $SL_2(K)$ 的 Bruhat–Tits 树，$\mathrm{Fun}(X)$ 为顶点集上的复值函数空间。对 $n\in\mathbb N$ 定义 $T_nf(v)=\frac1n\sum_{|w-v|=n}f(w)$，其中 $|w-v|$ 为树距离。$T_n$ 是双 $K$-不变函数的树上实现，即球面 Hecke 代数的生成元。

**记号**：$T_n$：距离 $n$ 的 Hecke 算子；$|w-v|$：树距离；$K_0(\mathrm{Rep}\,SL_2)$：$SL_2$ 的表示环。

## 要点（为什么需要它）

1. $T_n$ 只依赖距离，故与 $SL_2(K)$ 的作用交换：它正是「双 $K$-不变函数在 $K$-不变向量上的卷积」在树上的几何实现。
2. 定理 2.9：诸 $T_n$ 两两交换，且生成的代数同构于 $SL_2$ 的表示环；同构把 $T_n$ 送到最高权 $n$ 的不可约表示（等价地，双陪集 $PSL_2(O_K)\backslash PSL_2(K)/PSL_2(O_K)$ 与正整数一一对应）。
3. 交换性的几何来源是 Hecke 对应：两个算子复合对应「在两点各作一次修改」，两种先后顺序给出同一个对应，故卷积可交换。
4. 几何 Satake 是它的范畴化：把 $T_n$ 换成 $IC_n$、函数空间换成反常层范畴、表示环换成 $\mathrm{Rep}\,G^\vee$；定理 2.9 于是成为定理 1.1 在 $K_0$ 层面的影子。
5. 对 $GL_n$（$n>2$）Hecke 算子是支配余权索引的一族 $T_\lambda$，不是「一个整数一个算子」；树上的 $T_n$ 只是 $SL_2$ 的幸运特例。

## 核心公式

$$
T_nf(v)=\frac{1}{n}\sum_{|w-v|=n}f(w)\mathbb C[T_0,T_1,T_2,\dots]\;\cong\;K_0(\mathrm{Rep}\,SL_2)
$$

$$
\mathbb C[T_0,T_1,T_2,\dots]\;\cong\;K_0(\mathrm{Rep}\,SL_2)
$$

## 定理与证明（或缺口）

### 定理 2.9（经典 Satake 定理）

Hecke 算子 $T_n$ 两两交换，且生成的代数同构于 $SL_2$ 的表示环。

> 证明状态：**cited**。

出处：`A p.5`

## 常见误解

- 归一化是 $1/n$ 而正文称 average：$(q+1)$-正则树上距 $v$ 为 $n$ 的顶点有 $(q+1)q^{n-1}$ 个（$n\ge1$），$1/n$ 与之不符。标量不影响 $T_n$ 的交换性与生成性，但复现时要交代这处约定。
- $T_n$ 作用在树的顶点函数上，不是作用在 $Gr_G$ 的反常层上；后者是几何 Satake 的 $IC_\mu\star-$，两者是范畴化关系而非同一构造。
- 定理 2.9 只对 $SL_2$（等价地 $PGL_2$）陈述；一般 $G$ 的球面 Hecke 代数是 $G(O)\backslash G(K)/G(O)$ 上的卷积代数，由支配余权而非单个整数索引。
- 「$T_n$ 交换」不等于「代数同构于表示环」：前者是卷积的结合性/对称性，后者还要数生成元与关系（对 $SL_2$ 是 $T_n$ 的多项式代数）。

## 相关卡

[Bruhat–Tits 树](../concepts/bruhat-tits-tree.md) · [$K^2$ 中的格与主除子定理](../concepts/lattice-in-k2.md) · [几何 Satake 定理](../concepts/geometric-satake.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md)

## 出处（印刷页）

- A p.4–5（A p.4）
- A p.5（A p.5）

> 说明：据底本 §2（pp.4–5）与译注本 §2 改写；$1/n$ 归一化与「averages」的措辞差异据页图 p.4 核对，属约定而非笔误。
