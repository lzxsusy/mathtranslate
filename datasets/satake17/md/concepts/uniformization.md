# 一致化定理（Beauville–Laszlo）

> `satake17/concept/uniformization` · 轨道 B · 仿射 Grassmann 簇 · 状态 dev

> **先自测**：为什么 $G$-丛在曲线上的整体模空间可以由一个点的局部修改数据（双陪集）完全描述？

## 一句话

$L_XG\backslash LG/L^+G\cong\mathrm{Bun}_G(X)$：曲线上的 $G$-丛由远离一点的平凡化与该点附近的修改唯一决定。它把局部数据 $Gr_G$ 与整体模叠接起来，是几何 Satake 作用于几何 Langlands 的通道。

## 定义

设 $X$ 为 $\mathbb C$ 上光滑连通射影曲线，$G$ 半单，$x\in X$，$D_x=\mathrm{Spec}\,\mathbb C[[t]]$，$D_x^\circ=\mathrm{Spec}\,\mathbb C((t))$。记 $L_XG=\{f:X\setminus x\to G\}$、$LG=G(\mathbb C((t)))$、$L^+G=G(\mathbb C[[t]])$。Beauville–Laszlo 定理断言有叠的等价 $L_XG\backslash LG/L^+G\cong\mathrm{Bun}_G(X)$。

**记号**：$\mathrm{Bun}_G(X)$：$X$ 上 $G$-丛的模叠；$L_XG$：支集在 $X\setminus x$ 上的环路群；双商 $L_XG\backslash LG/L^+G$。

## 要点（为什么需要它）

1. 拓扑版（命题 3.2）：$L_X(G)\backslash L^{\mathrm{top}}(G)/L^{\mathrm{top},+}(G)\cong\mathrm{Bun}_G(X)$ 是集合的双射；代数版（定理 3.4）升级为叠的等价，证明难得多。
2. 机制：$X\setminus x$ 同伦于一图，$BG$ 单连通故 $X\setminus x$ 上的 $G$-丛都平凡；信息全在「如何把 $x$ 放回去」，再商掉冗余的平凡化数据。
3. 半单性是本质的：底本明说「you can't apply this to $GL_1$」；$GL_1$ 时 $\mathrm{Pic}(X)\ne0$ 使双商与 $\mathrm{Bun}$ 不等价。
4. 与仿射 Grassmann 簇的关系：$Gr_G=LG/L^+G$ 是「一个点的修改」，$L_XG$ 记录远离该点的平凡化，双商把两者粘成整体模叠。
5. 这是几何 Satake 作用于几何 Langlands 的入口：$Gr_G$ 上的反常层经 Hecke 对应作用在 $\mathrm{Bun}_G$ 上（底本 p.8 的 Hecke 对应）。

## 核心公式

$$
L_XG\backslash LG/L^+G\cong\mathrm{Bun}_G(X)L_X(G)\backslash L^{\mathrm{top}}(G)/L^{\mathrm{top},+}(G)\cong\mathrm{Bun}_G(X)
$$

$$
L_X(G)\backslash L^{\mathrm{top}}(G)/L^{\mathrm{top},+}(G)\cong\mathrm{Bun}_G(X)
$$

## 定理与证明（或缺口）

### 定理 3.4（Beauville–Laszlo）

存在叠的等价 $L_XG\backslash LG/L^+G\cong\mathrm{Bun}_G(X)$。

> 证明状态：**cited**。

出处：`A p.6`

## 常见误解

- 要求 $G$ 半单：$GL_1$ 是反例（底本明说定理对它不成立），根源是 $\mathrm{Pic}(X)\ne0$ 使双商丢掉整体不变量。
- 定理给的是叠的等价，不只是集合的双射；把它当集合等式会丢掉平凡化的自同构（即 $L_XG$ 与 $L^+G$ 的作用）。
- $L_XG$ 是「$X\setminus x$ 上的 $G$-值函数」，不是 $X$ 上的；下标 $X$ 指支集在 $X$ 上，容易看错成「$X$ 上的环路群」。
- $D_x=\mathrm{Spec}\,\mathbb C[[t]]$ 是形式圆盘，$D_x^\circ=\mathrm{Spec}\,\mathbb C((t))$ 是穿孔圆盘；两者一个是形式概形、一个是 ind-概形，不要当成 $\mathbb C$ 的开圆盘。

## 相关卡

[仿射 Grassmann 簇](../concepts/affine-grassmannian.md) · [Beilinson–Drinfeld Grassmann 簇](../concepts/bd-grassmannian.md) · [ind-射影 ind-概形](../concepts/ind-projective.md) · [几何 Satake 定理](../concepts/geometric-satake.md)

## 出处（印刷页）

- A p.5–6（A p.6）
- A p.6（A p.6）

> 说明：据底本 §3（pp.5–6）与译注本 §3 改写；半单性限制与 $GL_1$ 反例据页图 p.6 核对。
