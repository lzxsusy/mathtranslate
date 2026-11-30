# Neveu-Schwarz 顶点算子 $V_v$

> `gaiotto21/concept/ns-vertex-operators` · 轨道 §2.2 · 状态 dev

> **先自测**：怎样定义不属于真空模的顶点算子，并计算它们的关联函数？

## 一句话

NS 扇区的顶点算子是辛玻色子绕其单值的算子，模式指标为半整数；非真空模算子可用拉格朗日乘子写成 $V_v=\oint d\lambda\,e^{\lambda v_aZ^a}\simeq\delta(v_aZ^a)$。

## 定义

NS 顶点算子满足半整数模式展开 $Z^a_n\circ V(z)=\oint_z\dfrac{dw}{2\pi i}w^{n-\frac12}Z(w)V(z)$。以 $\beta\gamma$ 系统的 $\delta(\beta)$、$\delta(\gamma)$ 为原型，论文考虑 $\delta(\beta+v\gamma)$，并用 $\delta(\beta+v\gamma)\simeq\oint d\lambda\,e^{\lambda(\beta+v\gamma)}$ 表示；协变地写为 $V_v\equiv\oint d\lambda\,e^{\lambda v_aZ^a}\simeq\delta(v_aZ^a)$。

**记号**：$v\in\mathbb C^{2n}$ 为极化向量；$\lambda$ 为辅助积分变量。

## 要点

1. 真空模算子 = $Z^a$ 及其导数的多项式。
2. $V_v$ 不在真空模内，但可用拉格朗日乘子表示。
3. 标准玻色化技术不足以处理 $\delta(\beta+v\gamma)$，论文改用围道积分。
4. $V_v$ 的关联函数给出 $1/\sqrt{\det M}$，是 $K_3$ 的原型。

## 核心公式

$$
V_v\equiv\oint d\lambda\,e^{\lambda v_aZ^a}\simeq\delta(v_aZ^a)
$$

$$
\langle\prod_iV_{v_i}\rangle=\int\prod_id\lambda_i\,e^{\lambda_i\lambda_jM^{ij}}=\dfrac{1}{\sqrt{\det M}}
$$

## 常见误解

- $\delta(v_aZ^a)$ 是形式记号，严格定义靠围道积分。
- 模式指标是半整数，Ramond 扇区则用整数指标，两者不能混用。

## 相关卡

- [辛玻色子](../concepts/symplectic-bosons.md)
- [关联函数与行列式公式](../concepts/correlation-determinant.md)
- [Ramond 顶点算子](../concepts/ramond-vertex-operators.md)

## 出处（印刷页）

- §2.2 / p.9（`工程文件/work/pages/p010.txt:L24-L25`）
  > The Neveu-Schwarz sector consists of vertex operators around which the symplectic bosons are single-valued

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
