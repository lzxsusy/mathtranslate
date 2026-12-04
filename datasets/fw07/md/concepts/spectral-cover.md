# 谱覆盖

> `fw07/concept/spectral-cover` · 轨道 §5.1–§5.2 · 状态 dev

> **先自测**：为什么 Hitchin 纤维可以换成谱覆盖上的线丛？

## 一句话

谱覆盖把 Hitchin 纤维写成覆盖曲线上的线丛/无挠层；$SL_2$ 情形是二重覆盖 $z^2+\det\varphi=0$。

## 定义

对 $G=SL_2$，Higgs 场 $\varphi$ 的特征方程给出二重覆盖 $\Sigma\to C$；每个 Higgs 丛对应 $\Sigma$ 上一个满足次数条件的线丛 $L$。对一般 $G$，用 cameral cover 代替。

**记号**：$\Sigma$：谱曲线；$L$：$\Sigma$ 上的线丛；$\mathrm{Prym}(\Sigma/C)$：Hitchin 纤维。

## 要点

1. 谱覆盖把非线性 Hitchin 方程变成线上的线性数据。
2. $L$ 的次数对应 't Hooft 电荷；这是后文 Hecke 对偶的关键。
3. 谱覆盖的分支数在奇异纤维处下降，产生分数膜。

## 核心公式

$$
z^2+\det\varphi=0
$$

$$
\mathcal M_H(SL_2)_b\cong\mathrm{Prym}(\Sigma/C)
$$

## 定理与证明（或缺口）

### 构造 S1

Hitchin 纤维可实现为谱覆盖上满足次数条件的线丛模空间。

> 证明状态：**cited**。标准谱覆盖构造；本文引用。

出处：`§5.1–§5.2 / p.56–64`

## 常见误解

- 把谱覆盖当成无分歧覆盖；分歧点正是奇异纤维与分数膜出现的地方。

## 相关卡

- [Hitchin 纤维化](../concepts/hitchin-fibration.md)
- ['t Hooft 算子与 Hecke 算子的对偶](../concepts/t-hooft-hecke-duality.md)

## 出处（印刷页）

- §5.1–§5.2 / p.56–64（`源码/sections/s05a-spectral.tex:L1-L260`）

> 说明：据 §5.1–§5.2 与资料卡 S1/S2 重写。
