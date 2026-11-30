# 谱流

> `gaiotto21/concept/spectral-flow` · 轨道 §2.7 · 状态 dev

> **先自测**：谱流自同构怎样定义？它为什么能把 NS 与 Ramond 扇区互换？

## 一句话

谱流是辛玻色子 VOA 的一族手征代数自同构，由位置相关的全纯 $Sp(2n)$ 旋转 $g(z)$ 实现；它把 NS 与 Ramond 模联系起来，并给出谱流 Ward 恒等式。

## 定义

取局部全纯的 $g(z)$，辛玻色子 OPE 的奇异部分在 $Z^a(z)\to g^a{}_b(z)Z^b(z)$ 下不变 (2.37)–(2.38)。谱流自同构把模式映为 $Z^a_n\to\oint\dfrac{dw}{2\pi i}w^{n-\frac12}g^a{}_b(w)Z^b(w)$，并保持模式代数。它只依赖 $g$ 在 $Sp(2n)[K]/Sp(2n)[O]\cong\mathrm{Gr}_{Sp(2n)}$ 中的类。若 $g(e^{2\pi i}z)=-g(z)$，则把 NS 模映到 Ramond 模。

**记号**：$g(z)$ 为位置相关 $Sp(2n)$ 元素；$\mathrm{Gr}_{Sp(2n)}$ 为仿射 Grassmann 流形；多值 $g$ 联系 NS/R。

## 要点

1. 谱流是自同构，不是对称变换；它把解映成新解。
2. 全局亚纯 $g(z)$ 给出谱流 Ward 恒等式：变换后场的关联函数满足同样 Ward 恒等式，除 $g$ 的奇点外。
3. 变换可复合，相位反常正比于 Kac-Moody 水平。
4. (2.40)–(2.41) 用 $\beta\to z^{1/2}\beta,\gamma\to z^{-1/2}\gamma$ 在 $0,\infty$ 插入 Ramond 算子。

## 核心公式

$$
Z^a(z)\to g^a{}_b(z)Z^b(z)
$$

$$
Z^a_n\to\oint\frac{dw}{2\pi i}w^{n-\frac12}g^a{}_b(w)Z^b(w)
$$

## 常见误解

- $g(z)$ 必须局部全纯；亚纯时只在奇点处插入谱流算子。
- 相位反常与水平有关，忽略它会把关联函数算错一个常数。

## 相关卡

- [Ramond 顶点算子](../concepts/ramond-vertex-operators.md)
- [Hecke 算子与谱流 Ward 恒等式](../concepts/hecke-operators.md)
- [辛玻色子](../concepts/symplectic-bosons.md)

## 出处（印刷页）

- §2.7 / p.17（`工程文件/work/pages/p018.txt:L5-L6`）
  > The spectral flow automorphisms of the symplectic boson VOA are particularly simple to describe.

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
