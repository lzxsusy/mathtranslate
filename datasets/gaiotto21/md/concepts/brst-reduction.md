# 非手征 BRST 约化 $SbV/G$

> `gaiotto21/concept/brst-reduction` · 轨道 §5 · 状态 dev

> **先自测**：怎样从辛玻色子构造新的手征代数 $SbV/G$？它的模与关联函数怎样算？

## 一句话

对取在 $G$ 表示 $V$ 中的辛玻色子（$\mathfrak g$ 流水平为临界值两倍）加 $bc$ 鬼场，用 $Q\sim bcc+cJ$、$\{Q,b\}=J$ 作 BRST 约化，得 $SbV/G$——复辛商的手征版本。

## 定义

设辛玻色子取值于约化群 $G$ 的表示 $V$，$\mathfrak g$ 流水平为临界值两倍。加取值于 $\mathfrak g$ 的 $bc$ 鬼场，取 BRST 荷 $Q\sim bcc+cJ$ 使 $\{Q,b\}=J$。上同调给出（可能是导出意义下的）手征代数 $SbV/G$，即 $V$ 对 $G$ 的复辛商的手征类比。$SbV$ 的模经 BRST 约化给 $SbV/G$ 的模；$G$ 谱流等价的模有同一像；对易的 $G'$ 对称性保持同水平。

**记号**：$bc$：鬼场；$Q$：BRST 荷；$SbV/G$：约化后的手征代数；$\mathrm{Bun}_G$：$G$ 丛模空间。

## 要点

1. 真空模下降为真空模；最高权 Ramond 模若在 $G$ 零模下不变则 BRST 闭，也下降。
2. $SbV$ 的关联函数是 $\mathrm{Bun}_G$ 上可能奇异的截面，$SbV/G$ 的关联函数是在中维圈上的积分。
3. 非手征版本给 2d CFT $T^V_{Sb}/G$；其关联函数是 $\mathrm{Bun}_G$ 上的密度。
4. $T^V_{Sb}$ 的关联函数在零模出现的 theta 除子上发散，需可积才能定义约化理论。

## 核心公式

$$
\{Q,b\}=J
$$

$$
\langle\cdots\rangle_{SbV/G}=\int_{\text{middle cycles}\subset\mathrm{Bun}_G}\langle\cdots\rangle_{SbV}
$$

## 常见误解

- 水平必须是临界值的两倍，否则 $\{Q,b\}=J$ 的常数项不对。
- 约化后的代数是导出的（derived），不能假设它就是普通 VOA。

## 相关卡

- [辛玻色子](../concepts/symplectic-bosons.md)
- [$V_{\mathfrak{sl}(2),4}$ 与 $T_{\mathfrak{sl}(2),4}$](../concepts/sl2-four-algebra.md)
- [$\mathrm{SO}(2N+1)\subset\mathrm{SO}(2N+2)$ 对偶核](../concepts/so-dual-kernel.md)

## 出处（印刷页）

- §5 / p.29（`工程文件/work/pages/p030.txt:L4-L5`）
  > Take a collection of symplectic bosons in a representation V of a reductive group G

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。
