# gerbe 扭转

> `fw07/concept/gerbe-twisting` · 轨道 §10 · 状态 dev

> **先自测**：为什么需要 gerbe，而不是普通线丛？

## 一句话

Hitchin 纤维只是 torsor，没有典范基点；B-模型必须用 $\mathbb C^\times$-gerbe 扭转，才能把两张分数膜区分开。

## 定义

设 $\mathcal M_H({}^{L}G)$ 是 B-模型模空间。它没有典范基点，B-场给出一个 $\mathbb C^\times$-gerbe $\mathcal G$；B-膜是 $\mathcal G$-twisted 相干层。gerbe 的类在 $H^2$ 中，不是线丛的 $H^1$。

**记号**：$\mathcal G$：$\mathbb C^\times$-gerbe；$[\mathcal G]\in H^2(\mathcal M,\mathbb C^\times)$；twisted sheaf。

## 要点

1. gerbe 不是“带群作用的层”；它局部是一叠。
2. gerbe 扭转吸收两张分数膜的配对歧义。
3. 只有 gerbe 类为零时，twisted D-模才等同普通 D-模。

## 核心公式

$$
[\mathcal G]\in H^2(\mathcal M,\mathbb C^\times)
$$

## 定理与证明（或缺口）

### 解释 G6

B-模型需用 gerbe 扭转，分数膜在普通 B-模型中不可区分。

> 证明状态：**none**。解释性/一致性论证，不是定理。

出处：`§10 / p.119–124`

## 常见误解

- 把 gerbe 当成线丛；线丛的类在 $H^1$，gerbe 在 $H^2$。

## 相关卡

- [分数膜](../concepts/fractional-brane.md)

## 出处（印刷页）

- §10 Gerbes / p.119–124（`源码/sections/s10-gerbes.tex:L1-L220`）

> 说明：据 §10 与资料卡 G6/G7 重写。
