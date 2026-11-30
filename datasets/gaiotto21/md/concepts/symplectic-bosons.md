# 辛玻色子

> `gaiotto21/concept/symplectic-bosons` · 轨道 §2.1 · 状态 dev

> **先自测**：辛玻色子是什么？它的作用量、OPE 与流代数怎样写？

## 一句话

$2n$ 个维度 $\tfrac12$ 的玻色 $\beta\gamma$ 系统，具有 $Sp(2n)$ 整体对称性；其双线性流构成临界水平 $-\tfrac12$ 的 Kac-Moody 代数。

## 定义

把 $2n$ 个场收成向量 $Z^a$，作用量为 $\dfrac{1}{2\pi}\int d^2z\,\omega_{ab}Z^a\bar\partial Z^b$，OPE 为 $Z^a(z)Z^b(w)\sim\omega^{ab}/(z-w)$。正规序双线性 $J^{ab}(z)=:Z^aZ^b:$ 给出 $\mathfrak{sp}(2n)_{-1/2}$ Kac-Moody 流；应力张量 $T=\tfrac12\omega_{ab}:\partial Z^aZ^b:$ 与 Sugawara 张量一致。

**记号**：$\omega_{ab}$ 为辛形式，$\omega^{ab}$ 为其逆；$a,b=1,\dots,2n$；$Z^a$ 为玻色场。

## 要点

1. 它是 2d 自由手征费米子的 Grassmann-偶类比。
2. 维度选 $\tfrac12$ 使 $\beta,\gamma$ 地位对等，并带来 $SL(2)$ 整体对称性。
3. $n$ 份基本系统给 $Sp(2n)$ 对称性。
4. 手征理论有反常，关联函数多值；非手征版本才是真 CFT。

## 核心公式

$$
\dfrac{1}{2\pi}\int d^2z\,\omega_{ab}Z^a\bar\partial Z^b
$$

$$
Z^a(z)Z^b(w)\sim\dfrac{\omega^{ab}}{z-w}
$$

$$
J^{ab}(z)=:Z^a(z)Z^b(z):
$$

## 常见误解

- $Sp(2n)$ 的指标升降用 $\omega_{ab}$ 与 $\omega^{ab}$，不要与度规混淆。
- 临界水平是 $-\tfrac12$，不是 $1$；这决定了后面 $\mathfrak{sl}(2)_{-2}$ 的来源。

## 相关卡

- [Neveu-Schwarz 顶点算子 $V_v$](../concepts/ns-vertex-operators.md)
- [Tri-fundamental 辛玻色子](../concepts/trifundamental-bosons.md)
- [谱流](../concepts/spectral-flow.md)

## 出处（印刷页）

- §2.1 / p.8（`工程文件/work/pages/p009.txt:L4-L4`）
  > Chiral symplectic bosons are the Grassmann-even analogue of 2d free chiral fermions

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
