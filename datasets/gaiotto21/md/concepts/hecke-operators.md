# Hecke 算子与谱流 Ward 恒等式

> `gaiotto21/concept/hecke-operators` · 轨道 §1.2 · 状态 dev

> **先自测**：Hecke 算子为什么是积分算子？它与 Kac-Moody Ward 恒等式是什么关系？

## 一句话

解析 GL 中的 Hecke 算子 $H^S(z)$ 是谱流 Ward 恒等式的解；对 $T_{\mathfrak{sl}_2,3}$，三个 $SL(2)$ 因子的 $S(z)$ 相同，故三组 Hecke 算子也相同。

## 定义

$T_{\mathfrak{sl}_2,3}$ 有局部全纯的 $PGL(2)\times PGL(2)\times PGL(2)$ 对称性；除 Kac-Moody 流给出的无穷小 Ward 恒等式外，还有更大的“谱流” Ward 恒等式，控制由奇异规范变换产生的顶点算子。Hecke 算子 $H^S(z)$ 就是这些恒等式对特定中心顶点算子 $S(z)$ 的解：$\langle S(z)\cdots\rangle=H^S(z)\circ\langle\cdots\rangle$。

**记号**：$S(z)$ 为中心顶点算子；$H^S(z)$ 为 Hecke 算子（积分算子）；三组分别为 $H^S,H^{S'},H^{S''}$。

## 要点

1. Hecke 算子来自奇异规范变换，不是普通 Kac-Moody 流。
2. $S(z)$ 是积分变换，故 $H^S(z)$ 是积分算子。
3. 三个 $SL(2)$ 的 $S(z)$ 相等，故非手征核同时交织三组 Hecke 算子 (1.18)。
4. 手征理论中同类关系因多值性而变复杂，需选围道。

## 核心公式

$$
\langle S(z)\cdots\rangle=H^S(z)\circ\langle\cdots\rangle
$$

$$
H^S(z)\circ\langle\cdots\rangle=H^{S'}(z)\circ\langle\cdots\rangle=H^{S''}(z)\circ\langle\cdots\rangle
$$

## 常见误解

- Hecke 算子与 Gaudin 哈密顿量不是同一对象：前者是积分算子，后者是微分算子。
- 原文脚注 2 提醒：手征版关系涉及围道选择，不同围道给出不同版本的左边。

## 相关卡

- [谱流](../concepts/spectral-flow.md)
- [核的交织关系](../concepts/kernel-intertwining.md)
- [解析几何 Langlands 的顶点代数路线](../concepts/analytic-gl-vertex-program.md)

## 出处（印刷页）

- §1.2 / p.5（`工程文件/work/pages/p006.txt:L32-L33`）
  > A less well-known fact is that invariance under these symmetry transformations leads to a larger set of “spectral flow” Ward identities.

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
