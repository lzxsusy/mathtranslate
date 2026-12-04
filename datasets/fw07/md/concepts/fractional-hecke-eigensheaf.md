# 分数 Hecke 本征层

> `fw07/concept/fractional-hecke-eigensheaf` · 轨道 §6.5、§8.6 · 状态 dev

> **先自测**：分数 Hecke 的“分数”从哪里来？

## 一句话

分数 Hecke 本征层满足带分数平移的 Hecke 方程；它是内窥分裂后得到的对象，本征值不再是单个局部系统。

## 定义

当谱覆盖有分歧时，Hecke 算子的平移只能按分支的分数次幂定义；对应的本征层 $\mathcal F_R$ 满足 $H_V(\mathcal F_R)\cong\mathcal V_R\otimes\mathcal F_R$，其中 $\mathcal V_R$ 是 $\Gamma$ 的表示 $R$ 关联的扭化局部系统。

**记号**：$R\in\mathrm{Irrep}(\Gamma)$；$\mathcal F_R$：分数本征层；$\mathcal V_R$：扭化局部系统。

## 要点

1. 分数不是“部分定义的算子”，而是谱覆盖分支的分数平移。
2. 分数本征层的直和才是正则 Hecke 本征层。
3. 在函数域情形，分数本征函数对应 $L$-包。

## 核心公式

$$
H_V(\mathcal F_R)\cong\mathcal V_R\otimes\mathcal F_R
$$

## 定理与证明（或缺口）

### 定义 C2

分数 Hecke 本征层满足 (6.11) 型的分数 Hecke 方程。

> 证明状态：**sketch**。定义加论证；存在性在亏格一与函数域情形验证。

出处：`§6.5 / p.84–87`

## 常见误解

- 把分数本征层与普通本征层混为一谈；它们的本征值扭化不同。

## 相关卡

- [内窥分裂](../concepts/endoscopic-splitting.md)
- [Hecke 本征层](../concepts/hecke-eigensheaf.md)
- [SL2 的 L-包](../concepts/sl2-l-packets.md)

## 出处（印刷页）

- §6.5 / §8.6 / p.84–108（`源码/sections/s06-categories.tex:L1-L180`）

> 说明：据 §6.5、§8.6 与资料卡 C2/F1 重写。
