# Tri-fundamental 辛玻色子

> `gaiotto21/concept/trifundamental-bosons` · 轨道 §3 · 状态 dev

> **先自测**：$\mathcal V_{\mathfrak{sl}_2,3}$ 是怎样由辛玻色子构造的？为什么它的三个 Sugawara 向量相等？

## 一句话

$\mathbb C^8=\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2$ 上带 $SL(2)^3$ 不变辛形式的 8 个辛玻色子，给出 $\mathcal V_{\mathfrak{sl}_2,3}$：三套临界水平 $\mathfrak{sl}(2)_{-2}$ 流，其 Sugawara 向量重合。

## 定义

取 $Z^{\alpha\beta\gamma}(z)$（$\alpha,\beta,\gamma=1,2$），辛形式 $\epsilon_{\alpha\alpha'}\epsilon_{\beta\beta'}\epsilon_{\gamma\gamma'}$。三套流为 $J^{\alpha\alpha'}=\tfrac12\epsilon_{\beta\beta'}\epsilon_{\gamma\gamma'}:Z^{\alpha\beta\gamma}Z^{\alpha'\beta'\gamma'}:$，水平为临界值。临界水平的 Sugawara 向量是中心元，且三者相等：$:\det J:=:\det J':=:\det J'':$。

**记号**：$\alpha,\beta,\gamma\in\{1,2\}$；$\epsilon$ 为 $SL(2)$ 不变辛形式；$J,J',J''$ 为三套流。

## 要点

1. GSO 投影后非手征理论有 $PSL(2)^3$ 整体对称性。
2. 三个 Sugawara 相等可用计数论证：真空模 level 2 处只有两个 $SL(2)^3$ 不变后代，其一是应力张量（非中心）。
3. 特殊顶点算子：$V(x,x',x'';z)$（NS，最高权）、$V_\alpha$（加权）、$W$（Ramond 型）、$M(z)$（与流 OPE 平凡）。
4. $W$ 与 $V$ 互换等价于作用一个特殊 Hecke 算子；$M(z)$ 对应积分 Hecke 算子。

## 核心公式

$$
J^{\alpha\alpha'}=\tfrac12\epsilon_{\beta\beta'}\epsilon_{\gamma\gamma'}:Z^{\alpha\beta\gamma}Z^{\alpha'\beta'\gamma'}:
$$

$$
:\det J:=:\det J':=:\det J'':
$$

## 常见误解

- 临界水平是 $-2$，不是 $-\tfrac12$；8 个玻色子的 $\mathfrak{sp}(8)$ 水平为 $-\tfrac12$，其 $\mathfrak{sl}(2)^3$ 子代数为 $-2$。
- Sugawara 相等是这篇论文的关键事实，不是显然的。

## 相关卡

- [辛玻色子](../concepts/symplectic-bosons.md)
- [亏格零关联函数与抛物丛](../concepts/parabolic-bundles.md)
- [谱流](../concepts/spectral-flow.md)

## 出处（印刷页）

- §3 / p.20（`工程文件/work/pages/p021.txt:L12-L13`）
  > In this section we specialize to the case of symplectic bosons valued in C8 = C2⊗C2⊗C2 with an SL(2) × SL(2) × SL(2)-invariant symplectic form.

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
