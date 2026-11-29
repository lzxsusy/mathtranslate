# 固定点集 $W$ 与余维计数

> `witten09/concept/fixed-point-set-w` · 轨道 §5.2.1 · 状态 dev

> **先自测**：$W$ 的余维为什么是 3，$\mathbb C^2/U(1)\cong\mathbb R^3$ 这个同构怎样用 Hopf 纤维化看出？

## 一句话

在余维 4 的固定点集上，法空间是 $\mathbb C^2$，$U(1)$ 以 $(z_1,z_2)\mapsto(e^{i\theta}z_1,e^{i\theta}z_2)$ 作用，商 $\mathbb C^2/U(1)\cong\mathbb R^3$；固定点集 $W$ 在 $M_5$ 中是余维 3。链接球面上第一 Chern 类为 1，故 $df=2\pi\delta_W$。

## 定义

考虑余维 4 的固定点集 $\widetilde W\subset M_6$，其法空间为 $\mathbb C^2$，$U(1)$ 作用为 $(z_1,z_2)\mapsto(e^{i\theta}z_1,e^{i\theta}z_2)$。商 $\mathbb C^2/U(1)$ 同构于 $\mathbb R^3$（5.3）：用 Hopf 纤维化 $S^3\to S^2$ 把 $S^3$ 上的 $U(1)$ 作用商掉，再加半径方向，即得 $\mathbb R^3$。因此 $W=\widetilde W/U(1)$ 在 $M_5$ 中是余维 $4-1=3$。链接球面 $S$ 上第一 Chern 类为 1，给出 $df=2\pi\delta_W$（5.4），即 $f$ 的曲率在 $W$ 上有 δ 型源。

**记号**：$\widetilde W\subset M_6$：固定点集；$W\subset M_5$：其商；$\mathbb C^2/U(1)\cong\mathbb R^3$；$f$：圆丛曲率；$\delta_W$：$W$ 上的 δ 函数。

## 要点

1. 余维 4 固定点：法空间 $\mathbb C^2$，$U(1)$ 同权作用。
2. $\mathbb C^2/U(1)\cong\mathbb R^3$（5.3），用 Hopf 纤维化看。
3. 故 $W$ 在 $M_5$ 中余维 3，不是 4。
4. 链接球面 $c_1=1$，得 $df=2\pi\delta_W$（5.4）。

## 核心公式

$$
(z_1,z_2)\mapsto(e^{i\theta}z_1,e^{i\theta}z_2),\qquad \mathbb C^2/U(1)\cong\mathbb R^3
$$

$$
df=2\pi\,\delta_W
$$

## 常见误解

- 余维 4 的固定点集商掉 $U(1)$ 后余维变 3；不要直接把余维照搬。
- 同权作用 $(e^{i\theta},e^{i\theta})$ 与反权作用 $(e^{i\theta},e^{-i\theta})$ 给出不同商，原文此处用同权。

## 相关卡

- [允许奇性：$U(1)$ 作用不自由时的商](../concepts/allowing-singularities.md)
- [规范反常与 $W$ 上的 WZW 项](../concepts/anomaly-cancellation.md)
- [具体论证：M 理论、D4 膜与级 1 流代数](../concepts/concrete-argument.md)

## 出处（印刷页）

- §5.2.1 W 的角色（p.16） / p.17（`工程文件/work/pages/p017.txt:L10-L12`）
  > In light of this information, let us consider now the (0, 2) theory of type G formulated on M6, and its reduction to an eﬀective description on M5.

> 说明：据 §5.2.1（p.16–17）重写；术语按工程 glossary.tsv（固定点集、法空间、Hopf 纤维化）。
