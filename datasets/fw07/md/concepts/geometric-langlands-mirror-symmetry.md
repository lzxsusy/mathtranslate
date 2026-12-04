# 几何 Langlands 对应的镜像对称图景

> `fw07/concept/geometric-langlands-mirror-symmetry` · 轨道 §1–§2 · 状态 dev

> **先自测**：为什么 Hitchin 纤维化能承载几何 Langlands 对应？

## 一句话

几何 Langlands 对应被解释为两个对偶约化群的 Hitchin 纤维化之间的镜像对称；一般纤维上的 T-对偶给出 B-膜与 A-膜范畴的等价。

## 定义

设 $G$ 为约化群，${}^{L}G$ 为其 Langlands 对偶。Hitchin 纤维化 $\mathcal M_H(G)\to\boldsymbol B$ 与 $\mathcal M_H({}^{L}G)\to\boldsymbol B$ 的纤维在正则点处是对偶环面；镜像对称把这些环面上的 T-对偶整体化为 B-膜范畴与 A-膜范畴的等价。

**记号**：$\mathcal M_H(G)$：$G$-Higgs 丛的模空间；$\boldsymbol B$：Hitchin 底；${}^{L}G$：Langlands 对偶群。

## 要点

1. 一般纤维是环面，T-对偶逐纤维成立；奇异纤维才是内窥发生的地方。
2. B-模型一侧看 $\mathrm{Bun}_G$ 上的 D-模，A-模型一侧看 Hitchin 纤维上的膜。
3. 镜像对称不是把两个模空间逐点等同，而是把两个范畴配对。

## 核心公式

$$
\mathcal M_H(G)\to\boldsymbol B
$$

$$
\mathcal M_H(G)_b\cong T^\vee
$$

## 定理与证明（或缺口）

### 总纲 G1

几何 Langlands 对应可解释为 Hitchin 纤维化的镜像对称。

> 证明状态：**none**。纲领性框架，依赖 SYZ 与 KW/GW 的物理图景。

出处：`§1–§2 / p.3–15`

## 常见误解

- 把镜像对称当成逐点同构；它只在一般纤维上给 T-对偶，整体还要处理单值群与 gerbe。

## 相关卡

- [BAA 膜到 D-模](../concepts/baa-to-d-module.md)
- [几何内窥](../concepts/geometric-endoscopy.md)
- [Hitchin 纤维化](../concepts/hitchin-fibration.md)

## 出处（印刷页）

- §1 Introduction / §2 Duality, Branes, and Endoscopy / p.3–15（`源码/sections/s01-intro.tex:L1-L220`）

> 说明：据 §1–§2 与资料卡 G1 重写；术语按工程 GLOSSARY（endoscopy=内窥、Hitchin fibration=Hitchin 纤维化）。
