# Heisenberg 群扩张与共形块的自由度

> `witten09/concept/heisenberg-extension` · 轨道 §4.1 · 状态 dev

> **先自测**：Heisenberg 扩张从哪里来，为什么 $H^3(M_6,\mathbb Z)$ 标记曲面算子？

## 一句话

六维理论的共形块空间上有一个 Heisenberg 群扩张 $1\to U(1)\to F\to H^3(M_6,\mathbb Z)\to 0$ 作用；$H^3$ 的元素标记“插入一个二维曲面算子”，$U(1)$ 中心来自 Poincaré 对偶配对。物理态就是该 Heisenberg 群的表示。

## 定义

在六维理论中，二维曲面算子由 $H^3(M_6,\mathbb Z)$ 中的类标记；Poincaré 对偶给出完美配对 $H^3(M_6,\mathbb Z)\times H^3(M_6,\mathbb Z)\to U(1)$，于是有 Heisenberg 群扩张 $1\to U(1)\to F\to H^3(M_6,\mathbb Z)\to 0$（4.9）。其 Lie 代数版本是 Heisenberg 代数（4.8）：$[J_a,J_b]=\omega(a,b)$，$\omega$ 为辛形式。共形块空间是 $F$ 的表示空间，物理态即其中的向量。$M_6$ 换成带边流形时，$H^3$ 相应换成相对上同调，得到（4.10）的版本。

**记号**：$H^3(M_6,\mathbb Z)$：三阶整上同调；$F$：Heisenberg 群扩张；$\omega$：$H^3$ 上的辛配对；$J_a$：生成元。

## 要点

1. 曲面算子由 $H^3(M_6,\mathbb Z)$ 标记，$U(1)$ 中心来自 Poincar\'e 配对。
2. 扩张 $1\to U(1)\to F\to H^3\to 0$（4.9）是共形块上的对称群。
3. Lie 代数形式：$[J_a,J_b]=\omega(a,b)$，$\omega$ 为辛形式（4.8）。
4. 带边版本用相对上同调（4.10）。

## 核心公式

$$
1\to U(1)\to F\to H^3(M_6,\mathbb Z)\to 0
$$

$$
[J_a,J_b]=\omega(a,b),\qquad \omega:H^3\times H^3\to\mathbb R
$$

## 常见误解

- 这是群扩张而不是普通直积：中心 $U(1)$ 与 $H^3$ 的截面有相位。
- 不要把 $H^3(M_6,\mathbb Z)$ 与 $H^3(M_6,\mathbb R)$ 混用；整数类是拓扑荷。

## 相关卡

- [共形块空间：六维理论的“配分函数”](../concepts/conformal-blocks.md)
- [$M_5\times S^1$ 约化与四维 $\mathcal N=4$ 的来源](../concepts/m5-reduction.md)

## 出处（印刷页）

- §4.1 Heisenberg 扩张（p.12） / p.13（`工程文件/work/pages/p013.txt:L4-L7`）
  > Poincar´e duality, we again have a perfect pairing H3(M6, Z)×H3(M6, Z) →U(1), leading to a Heisenberg group extension (4.9) 1 →U(1) →F →H3(M6, Z) →0.

> 说明：据 §4.1（p.12–13）重写；术语按工程 glossary.tsv（Heisenberg 代数、中心扩张、上同调）。
