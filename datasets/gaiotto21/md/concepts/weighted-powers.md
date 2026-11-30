# 加权幂顶点算子

> `gaiotto21/concept/weighted-powers` · 轨道 §2.4 · 状态 dev

> **先自测**：$\delta$ 函数型算子之外，怎样得到分数幂型的顶点算子？

## 一句话

$V_{v;\alpha}=\oint d\lambda\,\lambda^{-\alpha-1}e^{\lambda v_aZ^a}$ 表示基本场的分数幂 $(v_aZ^a)^\alpha$；$\alpha$ 改变算子按 $v$ 缩放的权，从而扭曲线丛。

## 定义

定义 $V_{v;\alpha}:=\oint d\lambda\,\lambda^{-\alpha-1}e^{\lambda v_aZ^a}$，它“道德上”是 $(v_aZ^a)^\alpha$。其模包含所有相差整数的 $\alpha$。球面关联函数为 $\oint\prod_i d\lambda_i\lambda_i^{-\alpha_i-1}e^{\lambda_i\lambda_jM^{ij}}$；非手征版本用 $\int d^2\lambda\,\lambda^{-\alpha-1}\bar\lambda^{-\tilde\alpha-1}:e^{\lambda v_aZ^a-\bar\lambda\bar v_{\bar a}\bar Z^{\bar a}}:$，单值性要求 $\alpha-\tilde\alpha\in\mathbb Z$，收敛性要求 $\mathrm{Re}(\alpha+\tilde\alpha)=0$。

**记号**：$\alpha,\tilde\alpha$ 为权；$\lambda$ 的分数幂使围道选择更多。

## 要点

1. 分数幂使 $V_{v;\alpha}$ 按 $v$ 缩放时带 $\mathcal O(\alpha)$ 的扭转。
2. 纯向量 $v$ 时它仍是 Kac-Moody 初级，零模仍作微分算子。
3. Gaudin 最高权的改变正比于 $\alpha$。
4. 一般权的核即由这类算子的关联函数给出。

## 核心公式

$$
V_{v;\alpha}=\oint d\lambda\,\lambda^{-\alpha-1}e^{\lambda v_aZ^a}
$$

$$
\alpha-\tilde\alpha\in\mathbb Z,\qquad \mathrm{Re}(\alpha+\tilde\alpha)=0
$$

## 常见误解

- $\lambda^{-\alpha-1}$ 的分支由围道固定，换围道换共形块。
- $\alpha$ 不是整数时 $(v_aZ^a)^\alpha$ 只是形式记号。

## 相关卡

- [Neveu-Schwarz 顶点算子 $V_v$](../concepts/ns-vertex-operators.md)
- [一般权与积分表示](../concepts/general-weights.md)
- [Ramond 顶点算子](../concepts/ramond-vertex-operators.md)

## 出处（印刷页）

- §2.4 / p.13（`工程文件/work/pages/p014.txt:L19-L20`）
  > The construction of the δ-function vertex operators is just one example of a vast zoo of possibilities.

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
