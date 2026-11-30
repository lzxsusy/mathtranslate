# 子代数初级与纯向量

> `gaiotto21/concept/subalgebra-primaries` · 轨道 §2.3 · 状态 dev

> **先自测**：在 $G$ 作用于辛玻色子的一般情形，哪些 $V_v$ 是 $\mathfrak g$ 的最高权态？

## 一句话

当辛玻色子取约化群 $G$ 的辛表示 $R$ 时，只有 $\mathfrak g$ 的 Kac-Moody 流相关；纯向量 $v$（动量映射为零）给出 $\mathfrak g$ 的最高权顶点算子。

## 定义

取生成元 $T^I_{ab}$，构造 $J^I(z)=\tfrac12T^I_{ab}:Z^aZ^b:$，其水平正比于 $R$ 的二阶 Casimir。若 $v$ 满足 $T^{I,ab}v_av_b=0$（纯向量），则 $V_v$ 是 $\mathfrak g$ 的最高权；零模作用为 $J^I_0|v;0\rangle=T^I_{ab}\omega^{bc}v_c\partial_{v_a}|v;0\rangle$，即 $\mathfrak g$ 在纯向量射影空间上作为微分算子作用。

**记号**：$T^I_{ab}$ 为 $\mathfrak g$ 生成元；$J^I$ 为流；纯向量条件 $T^{I,ab}v_av_b=0$。

## 要点

1. 非临界水平时可出现共形嵌入，关联函数满足 Knizhnik–Zamolodchikov 方程。
2. 临界水平时中心 $Z[\widehat{\mathfrak g}_{-h^\vee}]$ 映入手征代数，像之间的线性关系给出关联函数的微分方程。
3. 含流的关联函数可写成 $v_i$ 的微分算子作用于 $1/|\det M|$ (2.21)。
4. 本文关心的是临界水平、$\mathfrak g=\mathfrak{sl}_2^3$ 的情形。

## 核心公式

$$
J^I(z)=\tfrac12T^I_{ab}:Z^a(z)Z^b(z):
$$

$$
J^I_0|v;0\rangle=T^I_{ab}\omega^{bc}v_c\,\partial_{v_a}|v;0\rangle
$$

## 常见误解

- “纯向量”是表示论条件，不是 $v\ne0$ 的平凡条件。
- 临界与非临界水平导致完全不同的方程（微分方程 vs KZ 方程），不要混用。

## 相关卡

- [辛玻色子](../concepts/symplectic-bosons.md)
- [Tri-fundamental 辛玻色子](../concepts/trifundamental-bosons.md)
- [$\mathfrak{sl}_2$ Gaudin 哈密顿量](../concepts/gaudin-hamiltonians.md)

## 出处（印刷页）

- §2.3 / p.12（`工程文件/work/pages/p013.txt:L12-L13`）
  > In applications, we will typically be interested in symplectic bosons which transform in a symplectic representation R of some reductive group G.

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
