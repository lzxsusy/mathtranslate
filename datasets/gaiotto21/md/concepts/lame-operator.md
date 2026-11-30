# Lamé 算子

> `gaiotto21/concept/lame-operator` · 轨道 §3.4 · 状态 dev

> **先自测**：四点 Gaudin 系统为什么化成 Lamé 方程？

## 一句话

四点时四个 Gaudin 哈密顿量坍缩为 Lamé 算子 $L=\partial_x\,x(x-1)(x-z)\partial_x+x$，且 $K_3$ 同时被 $L,L',L''$ 湮灭 (3.26)。

## 定义

在四点、$z_0=x_0=0$、$z_1=x_1=1$ 的规范下，四个 Gaudin 哈密顿量的独立组合只剩一个，即 $L=\partial_x\,x(x-1)(x-z)\partial_x+x$。直接计算可验证 $L\circ K_3(x,x',x'';z)=L'\circ K_3=L''\circ K_3$，并有相应的反全纯关系。

**记号**：$x$：$\mathbb{CP}^1$ 上的仿射坐标；$z$：交叉比；$L'$、$L''$ 为对 $x'$、$x''$ 的同形算子。

## 要点

1. $L$ 是椭圆曲线 $y^2=x(x-1)(x-z)$ 上的 Lamé 算子。
2. Hecke 算子的作用化为 $\mu$ 平面上四次多项式 $P_4(\mu)$ 的积分，答案是椭圆曲线 $\nu^2=P_4(\mu)$ 上 $d\mu/\nu$ 周期的双线性型 (3.28)。
3. 该双线性型在 $x_i\leftrightarrow x'_i$ 下不变，正好给出交织关系。
4. 此显式策略可推广到任意点数，甚至其他域。

## 核心公式

$$
L=\partial_x\,x(x-1)(x-z)\partial_x+x
$$

$$
\nu^2=P_4(\mu)
$$

## 常见误解

- $L$ 不是通常的 Lamé 算子 $\partial_x^2+\wp(x)$，而是带一阶项的规范形式。
- 原文写作 “Lame’”，带重音符号 é；排版时不要丢。

## 相关卡

- [$\mathfrak{sl}_2$ Gaudin 哈密顿量](../concepts/gaudin-hamiltonians.md)
- [四点核的显式公式](../concepts/four-point-explicit.md)
- [Gaudin 哈密顿量与量子 Hitchin 哈密顿量](../concepts/hitchin-hamiltonians.md)

## 出处（印刷页）

- §3.4 / p.26（`工程文件/work/pages/p027.txt:L53-L53`）
  > The four Gaudin Hamiltonians collapse to the Lame’ operator

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
