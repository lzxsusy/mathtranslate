# $\mathfrak{sl}_2$ Gaudin 哈密顿量

> `gaiotto21/concept/gaudin-hamiltonians` · 轨道 §1 · 状态 dev

> **先自测**：Gaudin 哈密顿量 $H_i$ 的定义与生成元是什么？

## 一句话

由 $n$ 个位置上的 $\mathfrak{sl}_2$ 生成元 $e_i,f_i,h_i$ 两两耦合而成的哈密顿量 $H_i$，是解析 GL 微分方程的核心对象。

## 定义

取 $n>2$ 个互异复参数 $z_1,\dots,z_n$，在每个位置放一份 $\mathfrak{sl}_2$ 生成元：$f_i=\partial_{x_i}$，$h_i=x_i\partial_{x_i}+\tfrac12$，$e_i=-x_i^2\partial_{x_i}-x_i$。Gaudin 哈密顿量为 $H_i=\sum_{j\ne i}\dfrac{e_i f_j+f_i e_j+2h_i h_j}{z_i-z_j}$。

**记号**：$x_i$ 为第 $i$ 个位置的变量；$z_i$ 为标记点；$H_i$ 作用于 $x_*$，$H'_i$ 作用于 $x'_*$，$H''_i$ 作用于 $x''_*$。

## 要点

1. $f_i,h_i,e_i$ 满足 $\mathfrak{sl}_2$ 对易关系。
2. $H_i$ 是两体耦合，分母 $z_i-z_j$ 给出长程相互作用。
3. 论文取三份 $H_i,H'_i,H''_i$，作用在三组变量上但用同一组 $z$。
4. 在 §3.2 中 $H_i$ 被翻译成 Hitchin 哈密顿量。

## 核心公式

$$
H_i=\sum_{j\ne i}\dfrac{e_i f_j+f_i e_j+2h_i h_j}{z_i-z_j}
$$

$$
f_i=\partial_{x_i},\quad h_i=x_i\partial_{x_i}+\tfrac12,\quad e_i=-x_i^2\partial_{x_i}-x_i
$$

## 常见误解

- 原文 (1.1) 的求和下标写作 $j=0,\dots,n$，而变量指标为 $1,\dots,n$；译文照原文。
- $h_i$ 的常数项 $\tfrac12$ 是自旋 $\tfrac12$ 的取值，改成一般 $j_i$ 见一般权构造。

## 相关卡

- [乘法核 $K_3$](../concepts/multiplication-kernel.md)
- [核的交织关系](../concepts/kernel-intertwining.md)
- [Gaudin 哈密顿量与量子 Hitchin 哈密顿量](../concepts/hitchin-hamiltonians.md)

## 出处（印刷页）

- §1 / p.2（`工程文件/work/pages/p003.txt:L7-L8`）
  > The differential equations involve the sl2 Gaudin Hamiltonians

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
