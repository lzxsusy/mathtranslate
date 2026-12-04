# 内窥分裂

> `fw07/concept/endoscopic-splitting` · 轨道 §1.5、§6.4 · 状态 dev

> **先自测**：内窥在 Hecke 本征层上留下什么可见痕迹？

## 一句话

内窥局部系统对应的正则 Hecke 本征层按 $\Gamma$ 的不可约表示分裂，重数为表示的维数。

## 定义

设 $\mathcal E$ 是内窥 ${}^{L}G$-局部系统，$\Gamma=\mathrm{Aut}(\mathcal E)$ 有限。对应的正则 Hecke 本征层 $\mathcal F$ 分解为 $\bigoplus_R R\otimes\mathcal F_R$，其中 $R$ 取遍 $\Gamma$ 的不可约表示；每个 $\mathcal F_R$ 是分数 Hecke 本征层。

**记号**：$\mathcal F$：正则 Hecke 本征层；$\mathcal F_R$：分数本征层；$R$：$\Gamma$ 的不可约表示。

## 要点

1. 分裂的重数等于 $\dim R$，不是 1。
2. 分裂后的层满足分数 Hecke 性质，而不是普通 Hecke 性质。
3. 在函数域情形，分裂对应 $L$-包的经典结构。

## 核心公式

$$
\mathcal F=\bigoplus_R R\otimes\mathcal F_R
$$

## 定理与证明（或缺口）

### 预言 P1

内窥本征层按 $\Gamma$ 的不可约表示分裂，重数为维数。

> 证明状态：**none**。依赖 A-膜/D-模对应；本文给几何论证与亏格一例。

出处：`§1.5 / p.8–9`

## 常见误解

- 把“分裂”理解成直和分解而忽略重数；重数 $\dim R$ 是内窥的算术内容。

## 相关卡

- [分数 Hecke 本征层](../concepts/fractional-hecke-eigensheaf.md)
- [几何内窥](../concepts/geometric-endoscopy.md)
- [Hecke 本征层](../concepts/hecke-eigensheaf.md)

## 出处（印刷页）

- §1.5 / §6.4 / p.8–83（`源码/sections/s01-intro.tex:L221-L300`）

> 说明：据 §1.5、§6.4 与资料卡 P1/C1 重写。
