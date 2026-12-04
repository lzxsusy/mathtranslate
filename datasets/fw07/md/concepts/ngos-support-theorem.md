# Ngô 支撑定理

> `fw07/concept/ngos-support-theorem` · 轨道 §1.6 · 状态 dev

> **先自测**：支撑定理与几何内窥有什么关系？

## 一句话

Ngô 的支撑定理说 Hitchin 纤维的支撑在 $\kappa$-分解下由端点的稳定化决定；它是基本引理证明的几何核心。

## 定义

对 $a\in\boldsymbol B$，Hitchin 纤维 $\mathcal M_a$ 的支撑被 Ngô 的 $\kappa$-分解描述；支撑的每个层片对应一个内窥群，端点由稳定化给出。

**记号**：$\kappa$：Ngô 的分解不变量；$\mathcal M_a$：Hitchin 纤维；$\boldsymbol P_a$：Prym 簇。

## 要点

1. 支撑定理把 Hitchin 纤维的几何分解成内窥层片。
2. $\kappa$-分解的参数是内窥数据的算术版本。
3. 基本引理的证明用支撑定理把轨道积分化为端点计算。

## 核心公式

$$
\mathcal M_a=\bigcup_{\kappa}\mathcal M_{a,\kappa}
$$

## 定理与证明（或缺口）

### 支撑定理

Hitchin 纤维的支撑由 $\kappa$-分解与内窥端点描述。

> 证明状态：**cited**。Ngô 的定理；本文只引用其结论。

出处：`§1.6 / p.10–12`

## 常见误解

- 把支撑定理当成“纤维的支撑是闭集”这种平凡陈述；它说的是支撑的层片结构。

## 相关卡

- [经典内窥](../concepts/classical-endoscopy.md)
- [稳定化](../concepts/stabilization.md)

## 出处（印刷页）

- §1.6 Connection With The Work Of B.-C. Ngô / p.10–12（`源码/sections/s01-intro.tex:L300-L380`）

> 说明：据 §1.6 与资料卡技术坐标重写；Ngô 工程见 SY02-85。
