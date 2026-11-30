# Ramond 顶点算子

> `gaiotto21/concept/ramond-vertex-operators` · 轨道 §2.5 · 状态 dev

> **先自测**：Ramond 扇区的顶点算子怎样定义？为什么必须成对？

## 一句话

Ramond 扇区的顶点算子带 $Z^a\to-Z^a$ 的割线，必须成对出现；最高权 Ramond 算子构成零模 Weyl 代数的模。

## 定义

Ramond 算子处有 $Z^a\to-Z^a$ 的割线，模式指标为整数。最高权 Ramond 算子被正模湮灭，并构成零模 Weyl 代数 $[Z^a_0,Z^b_0]=\omega^{ab}$ 的模。手征理论中没有典范的 Weyl 模；非手征理论取 $L^2(\mathbb C^n)$ 上的标准表示（拉格朗日分裂，一半作乘法、一半作微分），不同极化由广义 Fourier 变换联系。

**记号**：$[Z^a_0,Z^b_0]=\omega^{ab}$；$R_0$ 为被 $\gamma_0$ 湮灭的最高权算子；$\int d\alpha\,e^{\alpha\beta_0}\circ R$ 被 $\beta_0$ 湮灭。

## 要点

1. Ramond 算子成对出现，因为割线要配对抵消。
2. 非手征理论的 Ramond 态空间 = 零模量子力学的态空间（$\mathbb C^{2n}$ 相空间）被负模自由作用。
3. 最高权 Ramond 模同时是 Kac-Moody 的最高权模，零模作用给 metaplectic 表示。
4. 不同拉格朗日分裂给出不同模，手征理论中关联函数多值。

## 核心公式

$$
[Z^a_0,Z^b_0]=\omega^{ab}
$$

$$
\int d\alpha\,\big[e^{\alpha\beta_0}\circ R\big]
$$

## 常见误解

- 手征理论没有典范 Weyl 模；非手征理论才有 $L^2$ 的典范选择。
- Ramond 与 NS 的模式指标一个是整数、一个是半整数，不能互换。

## 相关卡

- [Ramond 关联函数与行列式 ansatz](../concepts/ramond-correlators.md)
- [谱流](../concepts/spectral-flow.md)
- [辛玻色子](../concepts/symplectic-bosons.md)

## 出处（印刷页）

- §2.5 / p.14（`工程文件/work/pages/p015.txt:L25-L26`）
  > Vertex operators in the Ramond sector introduce a Za →−Za cut starting from the vertex operator location.

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
