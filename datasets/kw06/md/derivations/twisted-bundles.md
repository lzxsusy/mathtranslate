# universal bundle 的障碍与 twisted 丛

> `kw/deriv/twisted-bundles` · 轨道 E · Langlands 与翻译器 · 状态 dev · 6 步

> **要回答的问题**：universal bundle 为什么不能整体存在，其障碍如何把膜的数据分解为电、磁两部分，$S$-对偶又怎样交换它们？

## 一句话

universal bundle 的粘接障碍由 $\zeta=\xi(E_{ad})\in H^2(M_H(G_{ad},C),Z)$ 度量；$\xi(E)=(\Phi\times1)^*\zeta$ 按 Künneth 分解为三部分，$m_0$ 决定 $M_H(G_{ad})$ 的分支、$e_0$ 给出平坦 $B$-场与 twisted Chan-Paton 丛，$S$ 交换 $(e_0,m_0)$。

## 目标

从粘接障碍得到 $\zeta$ 的三分量分解，说明 $m_0$、$e_0$ 如何标分支并在 $S$ 下互换。

## 前提

- B p.107 eq (7.12)：粘接三重积 $\Theta_{ki}\Theta_{jk}\Theta_{ij}=f_{ijk}\in Z$ 是 universal bundle 的障碍。
- B p.108 eq (7.13)：$f_{ijk}$ 合成二维闭链，给出 $\zeta=\xi(E_{ad})$；p.109 明写 $\zeta\in H^2(M_H(G_{ad},C),\mathbb Z)$。

## 推导链

| # | 步骤 | 为什么 | 出处 | 可信度 |
|---|---|---|---|---|
| 1 | universal bundle 的局部粘接函数 $\Theta_{ij}$ 在三重交上乘积为 $f_{ijk}\in Z$，给出上链；对伴随丛 $E_{ad}$ 该上链自动消失，所以障碍只在表示非平凡时出现。 | 伴随表示的中心作用是平凡的，这解释了为什么 $G_{ad}$ 情形无障碍而一般表示会被阻。 | `B p.107 eq (7.12)` | A·原文明确写了 |
| 2 | 障碍由 $\zeta=\xi(E_{ad})\in H^2(M_H(G_{ad},C),\mathbb Z)$ 刻画；对表示 $\rho$，粘接函数变为 $\rho(f_{ijk})$，构成元素 $\rho(\zeta)\in H^2(M_H(G_{ad},C),U(1))$，得到的丛 $E_\rho$ 是 twisted 丛。 | 把障碍通过 $\rho$ 送到 $U(1)$ 才能把「不能整体粘接」表现为一个可计算的 twist 类。 | `B p.109 eq (7.17)` | A·原文明确写了 |
| 3 | 按 $M=\Sigma\times C$ 的 Künneth 分解，$\xi(E)=\xi_{2,0}+\xi_{1,1}+\xi_{0,2}$，三个分量分别在 $H^2(\Sigma)$、$H^1(\Sigma,H^1(C))$、$H^2(C)$ 中。 | 只有这个分解才能把四维的 twist 翻译成二维理论里的电、磁数据。 | `B p.110 eq (7.18)` | A·原文明确写了 |
| 4 | 由于 $\xi(E)=(\Phi\times1)^*\zeta$，可写 $a=a_0+a_1$、$m=m_0+m_1$ 并有 $\xi_{2,0}=a_0$、$\xi_{0,2}=m_0$；$m_0$ 标出 $M_H(G_{ad})$ 的连通分支。 | $\xi_{0,2}$ 是唯一只依赖 $C$ 的分量，故它必须承担「区分分支」的角色。 | `B p.110 eq (7.22)` | A·原文明确写了 |
| 5 | 其余数据：$e_0\in Z$、$e_1\in H^1(C,Z)$；$e_0$ 给出平坦 $B$-场 $b_{e_0}=e_0(\zeta)$，有 $B$-场时 Chan-Paton 丛变为 twisted 丛。 | $e_0$ 是磁分支上的电相位，它只能以平坦 $B$-场的方式进入膜的世界 volume 理论。 | `B p.111 eq (7.23)` | A·原文明确写了 |
| 6 | $S$ 交换这两个标签：$(e_0,m_0)\mapsto(-m_0,e_0)$；同时把 Hitchin 纤维 $F$ 上的膜送到对偶纤维 ${}^L\tilde F$ 上的 twisted 膜。 | 这正是 Hausel–Thaddeus 的 twisted 对偶在本文语言中的形式。 | `B p.111 eq (7.24)` | A·原文明确写了 |

## 结论

universal bundle 的粘接障碍是 $\zeta=\xi(E_{ad})\in H^2(M_H(G_{ad},C),Z)$，经表示 $\rho$ 得 twisted 丛。按 Künneth 分解 $\xi(E)=\xi_{2,0}+\xi_{1,1}+\xi_{0,2}$，$m_0$ 标出 $M_H(G_{ad})$ 的分支，$e_0$ 给出平坦 $B$-场与 twisted Chan-Paton 丛。$S$ 交换 $(e_0,m_0)$，并把 $F$ 上的膜送到 ${}^L\tilde F$ 上的 twisted 膜，即 twisted 对偶。

## 缺口

- 本文对 twisted 对偶的陈述依赖 Hausel–Thaddeus 的定理，未在正文证明（B p.113）。
- $e_0$ 相位等于 $\Phi^*(b_{e_0})$ 的论证在原文中较简略（B p.112）。

## 最容易讲错的地方

- $\xi(E)$ 的三个分量按 (7.22) 分配：$\xi_{2,0}=a_0$、$\xi_{0,2}=m_0$，不要随意对调。
- 有 $B$-场时 Chan-Paton 丛是 twisted 丛，不能再按普通丛的粘接函数处理。

## 相关卡

[中心 Z、离散 flux 与 S-对偶的作用](../derivations/center-and-flux.md) · [电特征膜 = 平坦 ^LG_C 联络](../derivations/electric-eigenbranes.md) · [局部系统](../concepts/local-system.md) · [希格斯丛](../concepts/higgs-bundle.md)

## 出处（印刷页）

- B p.107–114（B p.110 eq (7.18)）

> 说明：steps 的 provenance 分布：A×6（共 6 步）；gaps 2 条、pitfalls 2 条。
