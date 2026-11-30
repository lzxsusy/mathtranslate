# Oper 方程与极小 Hecke 算子

> `gaiotto21/concept/oper-equation` · 轨道 §3.3 · 状态 dev

> **先自测**：$M(z)$ 为什么满足二阶微分方程？这与 Hecke 算子有什么关系？

## 一句话

中心 Ramond 算子 $M(z)$ 与三套 $\mathfrak{sl}(2)_{-2}$ 流 OPE 正则；level 2 处两个 $SL(2)^3$ 不变向量只有一个非中心，故 $M(z)$ 满足 oper 方程 $\partial_z^2M+S(z)M=0$，$S$ 为经典应力张量。

## 定义

$M(z)$ 由循环向量 $|M\rangle$ 对应的 Ramond 顶点算子给出，与三套 $\mathfrak{sl}(2)_{-2}$ 流的 OPE 无奇异项，即为中心元。对 $M(z)$ 取 $z$ 导数并用 Sugawara 模式作用，可得一整塔中心 Ramond 算子；但 level 2 处只有两个 $SL(2)^3$ 不变向量，其中 $L_{-2}M(z)$ 非中心，故 $\partial^2M(z)$ 与 $S_{-2}M(z)$ 必线性相关，即 $\partial_z^2M(z)+S(z)M(z)=0$，$S(z)$ 为 Sugawara 应力张量。

**记号**：$S(z)$：Sugawara 应力张量；$M(z)$：中心 Ramond 算子；$L_{-2}$：Virasoro 降算子。

## 要点

1. 这是 BPZ 微分方程的经典极限（$c\to\infty$ 型）。
2. $M(z)$ 的 Ward 恒等式对应极小 Hecke 算子的作用（[5]）。
3. $M(z)$ 可写成谱流算子的平均 (3.21)–(3.23)。
4. 极小 Hecke 算子满足同一 oper 方程，$S$ 由 Hitchin 哈密顿量构造。

## 核心公式

$$
\partial_z^2M(z)+S(z)M(z)=0
$$

$$
M(z)=\int d\mu\,d\bar\mu\,S_\mu(z)
$$

## 常见误解

- 原文 (3.20) 漏写右端 $=0$，引用时须补。
- oper 是射影结构/二阶微分算子，不是群元素；不要与“oper 丛”混为一谈。

## 相关卡

- [Tri-fundamental 的 Ramond 模](../concepts/ramond-modules.md)
- [Hecke 算子与谱流 Ward 恒等式](../concepts/hecke-operators.md)
- [谱流](../concepts/spectral-flow.md)
- [Ramond 顶点算子](../concepts/ramond-vertex-operators.md)

## 出处（印刷页）

- §3.3 / p.24（`工程文件/work/pages/p025.txt:L68-L69`）
  > The only possibility is that M(z) satisfies the classical limit of the BPZ differential equations, i.e. the oper equation:

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
