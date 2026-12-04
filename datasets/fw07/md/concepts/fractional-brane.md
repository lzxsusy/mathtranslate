# 分数膜

> `fw07/concept/fractional-brane` · 轨道 §1.5、§9.3 · 状态 dev

> **先自测**：为什么奇异纤维上的膜要按 $\Gamma$ 的表示分裂？

## 一句话

在奇异 Hitchin 纤维上，$\Gamma$ 的每个不可约表示对应一个分数膜；正则膜是这些分数膜的直和。

## 定义

设 $\mathcal M_H(G)_b$ 带 $\Gamma$-作用。A-模型一侧的膜范畴分解为 $\mathrm{Rep}(\Gamma)$ 的直和项；对应每个不可约表示 $R$ 的对象称为分数膜 $\mathcal A_R$。正则膜是 $\bigoplus_R R^*\otimes\mathcal A_R$。

**记号**：$R\in\mathrm{Irrep}(\Gamma)$；$\mathcal A_R$：分数膜；$\mathcal A_{\mathrm{Reg}}$：正则膜。

## 要点

1. 分数膜不是“部分定义的膜”，而是按表示标签的不可约对象。
2. 只有分数膜的和才满足 't Hooft 算子的本征方程。
3. 亏格一例中 $\Gamma=\mathbb Z_2$，两个分数膜无法在普通 B-模型中区分。

## 核心公式

$$
\mathcal A_{\mathrm{Reg}(\Gamma)}=\bigoplus_R R^*\otimes\mathcal A_R
$$

## 定理与证明（或缺口）

### 总纲 G3

$\Gamma$ 的不可约表示对应分数膜，正则膜是直和。

> 证明状态：**sketch**。核心机制；亏格一例显式验证。

出处：`§1.1、§2.2、§9.3 / p.4–15、111–115`

## 常见误解

- 把分数膜当成普通膜的直和项而忽略 $\Gamma$-作用；标签 $R$ 是数据的一部分。

## 相关卡

- [本征膜](../concepts/eigenbrane.md)
- [几何内窥](../concepts/geometric-endoscopy.md)
- [gerbe 扭转](../concepts/gerbe-twisting.md)

## 出处（印刷页）

- §1.5 / §9.3 / p.8–115（`源码/sections/s01-intro.tex:L221-L300`）

> 说明：据 §1.5、§9.3 与资料卡 G3/G4 重写。
