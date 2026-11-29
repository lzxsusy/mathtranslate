# $\Gamma_k$ 的基与对偶非紧 2-圈

> `witten09/concept/dual-cycles` · 轨道 §5.4.2 · 状态 dev

> **先自测**：非紧 2-圈 $C_j$ 怎样定义，为什么 $\int_{C_j}c_1$ 能给出 $\Gamma_k$ 的基？

## 一句话

$\Gamma_k$ 有自然基，对应 $\mathrm{TN}_k$ 的 $k$ 个 $U(1)$ 固定点 $\vec x_j$。构造对偶基：取从 $\vec x_j$ 到无穷远的路径 $\ell_j$，令 $C_j=\mu^{-1}(\ell_j)$，这是拓扑为 $\mathbb R^2$ 的非紧 2-圈；线丛 $L_r$ 满足 $\int_{C_j}c_1(L_r)=\delta_{jr}$。

## 定义

对每个 $j=1,\dots,k$，取 $\mathbb R^3$ 中从 $\vec x_j$ 到无穷远、避开其它中心的路径 $\ell_j$，令 $C_j=\mu^{-1}(\ell_j)$。由于 $L\in\Gamma_k$ 在无穷远平凡，$C_j$ 上的和乐/曲率可积，$\int_{C_j}c_1(L)$ 是整数。可以选线丛 $L_r$（$r=1,\dots,k$）使 $\int_{C_j}c_1(L_r)=\delta_{jr}$，它们构成 $\\Gamma_k$ 的基（显式构造见 [36]）。于是 $H^1(W,\mathbb Z)\otimes\Gamma_k$ 分解为 $\\bigoplus_j H^1_{(j)}(W,\mathbb Z)$（5.13），每个固定点贡献一个拷贝。

**记号**：$\ell_j$：$\vec x_j\to\infty$ 的路径；$C_j=\mu^{-1}(\ell_j)$：非紧 2-圈；$L_r$：基线丛；$c_1$：第一 Chern 类。

## 要点

1. $C_j=\mu^{-1}(\ell_j)$ 拓扑为 $\mathbb R^2$，非紧但在无穷远可积。
2. $\int_{C_j}c_1(L_r)=\delta_{jr}$ 定义对偶基 $L_r$。
3. (5.13)：$\tilde H^3=\bigoplus_j H^1_{(j)}(W,\mathbb Z)$。
4. 每个固定点 $\vec x_j$ 贡献一个 $H^1(W)$ 拷贝，对应一个级 1 WZW 因子。

## 核心公式

$$
C_j=\mu^{-1}(\ell_j)\cong\mathbb R^2,\qquad \int_{C_j}c_1(L_r)=\delta_{jr}
$$

$$
\tilde H^3(W\times\mathrm{TN}_k,\mathbb Z)=\bigoplus_{j=1}^{k}H^1_{(j)}(W,\mathbb Z)
$$

## 常见误解

- $C_j$ 非紧，$\int_{C_j}c_1$ 仍为整数是因为 $L$ 在无穷远平凡；换别的线丛可能不整。
- 路径 $\ell_j$ 的选择改变 $C_j$，但不改变配对（同调类固定）。

## 相关卡

- [$\Gamma_k$：二阶上同调的替代物](../concepts/gamma-k.md)
- [多 Taub-NUT 空间 $\mathrm{TN}_k$](../concepts/multi-taub-nut.md)
- [描述 II：级 1 仿射 Kac–Moody 模](../concepts/description-ii.md)

## 出处（印刷页）

- §5.4.2 基（p.21） / p.22（`工程文件/work/pages/p022.txt:L27-L28`）
  > Cj is a noncompact two-cycle that is topologically R2.

> 说明：据 §5.4.2（p.21–22）重写；术语按工程 glossary.tsv（非紧 2-圈、Chern 类、对偶基）。
