# SL2 的 L-包

> `fw07/concept/sl2-l-packets` · 轨道 §11 · 状态 dev

> **先自测**：$SL_2$ 的 L-包为什么不是单个表示？

## 一句话

附录用 Whittaker 函数显式构造 $SL_2$ 的 L-包，验证内窥分裂与定理 7.1 的奇偶判据。

## 定义

对 $SL_2$，一个 $PGL_2$-局部系统可能对应两个 $SL_2$-表示，它们组成一个 L-包；内窥分裂把正则 Hecke 本征层分成两个分数本征层，对应包内两个元素。

**记号**：$L$-包：同一 L-参数下的表示集合；$\Pi_\sigma$：包；$\mathrm{Wh}$：Whittaker 函数。

## 要点

1. L-包的大小由内窥群（这里是 $\mathbb Z_2$）控制。
2. 定理 7.1 的 $\#S$ 奇偶判据是包结构的算术表现。
3. 附录用 Whittaker 函数给出显式验证。

## 核心公式

$$
\Pi_\sigma=\{\pi_+,\pi_-\}
$$

## 定理与证明（或缺口）

### 定理 7.1 / 附录

$SL_2$ 的 L-包由两个表示组成，内窥分裂给出两个分数本征层。

> 证明状态：**cited**。附录用 Whittaker 函数证明；本文引用。

出处：`§11 / p.124–127`

## 常见误解

- 把 L-包当成单个表示；包内元素共享 L-参数但不相同。

## 相关卡

- [经典内窥](../concepts/classical-endoscopy.md)
- [分数 Hecke 本征层](../concepts/fractional-hecke-eigensheaf.md)

## 出处（印刷页）

- §11 Appendix. L-packets for SL2 / p.124–127（`源码/sections/s11-appendix.tex:L1-L220`）

> 说明：据 §11 与资料卡 W1/T7.1 重写。
