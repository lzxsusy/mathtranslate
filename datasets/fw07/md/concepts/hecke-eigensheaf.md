# Hecke 本征层

> `fw07/concept/hecke-eigensheaf` · 轨道 §5–§6 · 状态 dev

> **先自测**：Hecke 本征层的本征值到底是什么？

## 一句话

Hecke 本征层是带 Hecke 算子作用的 D-模，其本征值由一个 ${}^{L}G$-局部系统给出。

## 定义

设 $\mathcal F$ 是 $\mathrm{Bun}_G$ 上的 D-模。对每个 $V\in\mathrm{Rep}({}^{L}G)$，Hecke 算子 $H_V$ 作用在 $\mathcal F$ 上；若 $H_V(\mathcal F)\cong \mathcal V\otimes\mathcal F$，其中 $\mathcal V$ 是由局部系统 $\mathcal E$ 关联的向量丛，则称 $\mathcal F$ 是以 $\mathcal E$ 为本征值的 Hecke 本征层。

**记号**：$\mathcal F$：Hecke 本征层；$\mathcal E$：${}^{L}G$-局部系统；$H_V$：Hecke 算子。

## 要点

1. 本征值是局部系统，不是标量。
2. Hecke 本征层是几何 Langlands 对应的“函数侧”对象。
3. 内窥时本征层按 $\Gamma$ 的表示分裂，得到分数本征层。

## 核心公式

$$
H_V(\mathcal F)\cong\mathcal V\otimes\mathcal F
$$

## 定理与证明（或缺口）

### 定义

以 $\mathcal E$ 为本征值的 Hecke 本征层满足 Hecke 本征方程。

> 证明状态：**none**。定义性陈述；存在性由几何 Langlands 对应预言。

出处：`§5–§6 / p.56–87`

## 常见误解

- 把本征值当成一个数；它是局部系统，带有单值群信息。

## 相关卡

- [BAA 膜到 D-模](../concepts/baa-to-d-module.md)
- [内窥分裂](../concepts/endoscopic-splitting.md)
- [分数 Hecke 本征层](../concepts/fractional-hecke-eigensheaf.md)

## 出处（印刷页）

- §5–§6 / p.56–87（`源码/sections/s05a-spectral.tex:L1-L260`）

> 说明：据 §5–§6 与资料卡 S1/C1 重写。
