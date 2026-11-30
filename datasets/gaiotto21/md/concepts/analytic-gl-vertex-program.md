# 解析几何 Langlands 的顶点代数路线

> `gaiotto21/concept/analytic-gl-vertex-program` · 轨道 §1 · 状态 dev

> **先自测**：解析几何 Langlands 里的 Gaudin 方程与 Hecke 积分方程，怎样用二维手征代数显式求解？

## 一句话

用二维手征代数（辛玻色子）的关联函数，去解解析几何 Langlands 中出现的微分方程与积分方程；亏格零时这些方程与解都能显式写出。

## 定义

该路线把解析 GL 的微分方程（Gaudin 哈密顿量的本征方程）与积分方程（Hecke 算子）实现为某个二维手征代数 $\mathcal V$ 的 Ward 恒等式：核就是 $\mathcal V$ 的球面关联函数。于是“解方程”变成“算关联函数”，而亏格零的关联函数可由 Wick 收缩显式计算。

**记号**：$\mathcal V_{\mathfrak{sl}_2,3}$、$K_3$、$H_i$、$H^S(z)$、$\mathrm{Sb}[\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2]$。

## 要点

1. 论文目标是构造解析 GL 方程的解，主线是“手征代数关联函数 = 核”。
2. 亏格零情形足够简单，可以不加复杂数学/物理背景就陈述基本结果。
3. 这条路线使人们能接触 Langlands 纲领的 ramified 版本。
4. 技术栈：辛玻色子 → tri-fundamental 表示 → Ramond 模/oper → 非手征 BRST 约化。

## 核心公式

$$
K_3=\dfrac{1}{\sqrt{\det A}}
$$

$$
H_i\circ K_3=H'_i\circ K_3=H''_i\circ K_3
$$

## 常见误解

- 这是物理构造，不是数学定理；原文的“证明”是 Ward 恒等式层面的论证。
- 手征理论是 relative CFT，关联函数多值；单值化要转到非手征理论 $T_{\mathfrak{sl}_2,3}$。

## 相关卡

- [乘法核 $K_3$](../concepts/multiplication-kernel.md)
- [辛玻色子](../concepts/symplectic-bosons.md)
- [Hecke 算子与谱流 Ward 恒等式](../concepts/hecke-operators.md)

## 出处（印刷页）

- §1 / p.1（`工程文件/work/pages/p002.txt:L73-L75`）
  > The objective of this paper is to employ the 2d chiral algebra of symplectic bosons to produce solutions of certain differential and integral equations which occur in the context of the Analytic Geometric Langlands Program

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
