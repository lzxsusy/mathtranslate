# BAA 膜到 D-模

> `fw07/concept/baa-to-d-module` · 轨道 §4.1–§4.3 · 状态 dev

> **先自测**：为什么 BAA 膜给出 D-模而不是普通层？扭化从哪里来？

## 一句话

BAA 扭化把边界条件送到 $\mathrm{Bun}_G$ 上的 D-模；由于 $K^{1/2}$ 没有典范选择，典范对象是扭 D-模。

## 定义

A-膜沿 $\mathrm{Bun}_G$ 的余切方向局部化，半无限上同调给出 D-模。$K^{1/2}$ 的选择不是典范的，因此只能得到 $K^{1/2}\otimes E$ 型的扭 D-模；只有在该扭化为零时才得到普通 D-模。

**记号**：$\mathrm{Bun}_G$：$G$-丛模空间；$K$：典范线丛；$E$：扭化线丛。

## 要点

1. D-模的平坦截面是局部系统，对应 BAA 膜的边界自由度。
2. 扭化不是技术装饰；它决定分数膜能否被普通 D-模看见。
3. Hecke 本征层是带 Hecke 作用的 D-模，不是任意 D-模。

## 核心公式

$$
\mathcal D^{\mathrm{tw}}\text{-mod}(\mathrm{Bun}_G)
$$

## 定理与证明（或缺口）

### 构造 D1

A-膜典范地给出扭 D-模，而非通常 D-模。

> 证明状态：**sketch**。半无限上同调构造；本文给论证，未逐式复述。

出处：`§4.1–§4.3 / p.42–46`

## 常见误解

- 把 BAA 膜等同于任意 D-模；只有带特定奇点与特征簇的 D-模才来自边界条件。

## 相关卡

- [几何 Langlands 对应的镜像对称图景](../concepts/geometric-langlands-mirror-symmetry.md)
- [Hecke 本征层](../concepts/hecke-eigensheaf.md)

## 出处（印刷页）

- §4.1–§4.3 / p.42–46（`源码/sections/s04a-branes.tex:L1-L220`）

> 说明：据 §4.1–§4.3 与资料卡 D1 重写。
