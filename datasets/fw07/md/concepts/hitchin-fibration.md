# Hitchin 纤维化

> `fw07/concept/hitchin-fibration` · 轨道 §2–§3 · 状态 dev

> **先自测**：Hitchin 纤维化的纤维为什么是环面？奇异纤维长什么样？

## 一句话

Hitchin 纤维化把 Higgs 对 $(E,\varphi)$ 送到特征多项式 $a=\chi(\varphi)$；一般纤维是对偶环面，奇异纤维是内窥的舞台。

## 定义

设 $C$ 为光滑射影曲线，$\mathcal M_H(G)$ 为 $G$-Higgs 丛模空间。Hitchin 映射 $f:\mathcal M_H(G)\to\boldsymbol B$ 由 $\varphi$ 的特征多项式给出；在正则点 $b$ 上，纤维 $\mathcal M_H(G)_b$ 是 $\mathrm{Prym}$ 的 torsor，非正则点处退化。

**记号**：$\mathcal M_H(G)$：Higgs 丛模空间；$\boldsymbol B=\bigoplus H^0(C,K_C^{\otimes d})$：Hitchin 底；$f$：Hitchin 映射。

## 要点

1. 一般纤维是环面（复环面），因为 Higgs 场的本征值给出一组线丛。
2. 奇异纤维对应本征值碰撞；轨形奇点给出内窥群。
3. 亏格一例中 $SL_2$ 的奇异纤维分裂为两条 $\mathbb{CP}^1$。

## 核心公式

$$
f:\mathcal M_H(G)\to\boldsymbol B
$$

$$
\mathcal M_H(G)_b\cong \mathrm{Prym}(\Sigma_b/C)
$$

## 定理与证明（或缺口）

### 标准构造

Hitchin 映射的纤维在正则点处是环面 torsor。

> 证明状态：**cited**。标准 Hitchin 理论；本文引用并用于构造。

出处：`§2–§3 / p.13–42`

## 常见误解

- 把 Hitchin 纤维当成向量空间；它是环面 torsor，没有典范基点。

## 相关卡

- [几何 Langlands 对应的镜像对称图景](../concepts/geometric-langlands-mirror-symmetry.md)
- [谱覆盖](../concepts/spectral-cover.md)

## 出处（印刷页）

- §2 Duality, Branes, and Endoscopy / §3 Explicit Example / p.13–42（`源码/sections/s02-duality.tex:L1-L200`）

> 说明：据 §2–§3 与资料卡技术坐标重写。
