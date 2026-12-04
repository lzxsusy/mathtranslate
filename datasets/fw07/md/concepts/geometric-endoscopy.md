# 几何内窥

> `fw07/concept/geometric-endoscopy` · 轨道 §1.5 · 状态 dev

> **先自测**：内窥在 Hitchin 纤维化的哪一侧出现？它和经典内窥是什么关系？

## 一句话

当 Hitchin 纤维出现轨形奇点时，对应的局部系统有有限自同构群 $\Gamma$；B-模型一侧的膜范畴按 $\mathrm{Rep}(\Gamma)$ 分裂，这就是几何内窥。

## 定义

设 $b\in\boldsymbol B$ 是 Hitchin 底的点，$\mathcal E$ 是对应的 ${}^{L}G$-局部系统。若 $\mathcal E$ 的自同构群 $\Gamma$ 有限，则 $\mathcal M_H(G)_b$ 是带 $\Gamma$-作用的轨形；其 B-膜范畴等价于 $\mathrm{Rep}(\Gamma)$，A-模型一侧分解为分数膜。

**记号**：$\Gamma=\mathrm{Aut}(\mathcal E)$；$\mathrm{Rep}(\Gamma)$：有限群表示范畴；$\mathcal M_H(G)_b$：Hitchin 纤维。

## 要点

1. 几何内窥是 Hitchin 纤维的轨形现象，不是另起一套对应。
2. 经典内窥的稳定化与 $L$-包，是同一现象的算术影子。
3. Ngô 基本引理中的支撑定理与 $\kappa$-分解，是几何内窥的算术对应物。

## 核心公式

$$
\mathcal M_H(G)_b/\Gamma
$$

$$
\mathrm{Coh}(\mathcal M_H(G)_b)^\Gamma\simeq\mathrm{Rep}(\Gamma)
$$

## 定理与证明（或缺口）

### 总纲 G2

轨形奇点的 B-膜范畴等价于 $\mathrm{Rep}(\Gamma)$。

> 证明状态：**sketch**。标准轨形图像；本文在亏格一例中显式验证。

出处：`§1.1、§2.2、§9.1 / p.4–15、111–113`

## 常见误解

- 把 $\Gamma$ 当成全局自同构群；它只是该纤维上的自同构群，随 $b$ 变化。

## 相关卡

- [内窥分裂](../concepts/endoscopic-splitting.md)
- [分数膜](../concepts/fractional-brane.md)
- [几何 Langlands 对应的镜像对称图景](../concepts/geometric-langlands-mirror-symmetry.md)

## 出处（印刷页）

- §1.5 Geometric Endoscopy / p.8–9（`源码/sections/s01-intro.tex:L221-L300`）

> 说明：据 §1.5 与资料卡 G2 重写；经典内窥的对照见卡 classical-endoscopy。
