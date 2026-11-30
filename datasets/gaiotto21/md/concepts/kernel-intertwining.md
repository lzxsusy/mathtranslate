# 核的交织关系

> `gaiotto21/concept/kernel-intertwining` · 轨道 §1 · 状态 dev

> **先自测**：“交织关系”具体指什么？$K_3$ 满足哪些不变性？

## 一句话

$K_3$ 被三组 Gaudin 哈密顿量以同一特征值作用，并且对三组变量的同时 $\mathfrak{sl}_2$ 旋转不变。

## 定义

交织关系为 $H_i\circ K_3=H'_i\circ K_3=H''_i\circ K_3$；同时 $K_3$ 在三组变量各自的同时 $\mathfrak{sl}_2$ 旋转下不变：$\sum_i e_i\circ K_3=\sum_i h_i\circ K_3=\sum_i f_i\circ K_3=0$，对 $x'_*,x''_*$ 同理。

**记号**：$H_i,H'_i,H''_i$ 分别为作用在 $x_*,x'_*,x''_*$ 上的 Gaudin 哈密顿量；$e_i,h_i,f_i$ 为 $\mathfrak{sl}_2$ 生成元。

## 要点

1. (1.3) 说三组 Hamilton 量在 $K_3$ 上取值相同。
2. (1.4) 是整体 $\mathfrak{sl}_2$ 单态条件，即 $K_3$ 是三重张量积中的单态。
3. (1.4) 也是分式线性协变的无穷小版本 (1.7)。
4. 证明路线：把 $K_3$ 写成 $\mathcal V_{\mathfrak{sl}_2,3}$ 的球面关联函数，再用 Ward 恒等式。

## 核心公式

$$
H_i\circ K_3=H'_i\circ K_3=H''_i\circ K_3
$$

$$
\sum_i e_i\circ K_3=\sum_i h_i\circ K_3=\sum_i f_i\circ K_3=0
$$

## 常见误解

- (1.4) 只要求“同时”旋转不变，不要求对单组变量不变。
- 把 (1.3) 与 (1.4) 混为一谈会丢掉三组变量各自独立的关键结构。

## 相关卡

- [乘法核 $K_3$](../concepts/multiplication-kernel.md)
- [$\mathfrak{sl}_2$ Gaudin 哈密顿量](../concepts/gaudin-hamiltonians.md)
- [分式线性协变](../concepts/fractional-linear-covariance.md)

## 出处（印刷页）

- §1 / p.2（`工程文件/work/pages/p003.txt:L38-L38`）
  > which is also invariant under the simultaneous sl2 rotation of all the x∗

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
