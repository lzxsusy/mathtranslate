# BPS 态与椭圆亏格

> `witten09/concept/bps-states` · 轨道 §5.3 · 状态 dev

> **先自测**：为什么 BPS 态在形变下稳定，椭圆亏格为什么只依赖 $R/S$？

## 一句话

BPS 态是被 $H-P$ 湮灭的态；它们在一族形变下不变，因此可用椭圆亏格 $F(q)=\mathrm{Tr}_V(-1)^F q^P$ 计数。$F(q)$ 只依赖 $q=e^{-2\pi R/S}$（或 $R/S$ 比），是几何 Langlands 两侧比较的桥梁。

## 定义

在 $M_6=\mathbb R\times S^1\times X$ 的约化里，超荷满足 $\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(H-P)$；被 $H-P$ 湮灭的态即 BPS 态，它们在保持超对称的形变下不能衰变（能量下界被 $|P|$ 饱和）。设 $V$ 为 BPS 态空间，Fermi 数 $(-1)^F$ 与动量 $P$ 都对易，故可定义椭圆亏格 $F(q)=\mathrm{Tr}_V(-1)^F q^P$。由于四维共形不变性只依赖 $R/S$ 的比（$S$ 为另一圆半径），$F(q)$ 只依赖这一比。

**记号**：$V$：BPS 态空间；$F$：Fermi 数；$P$：沿 $S^1$ 的动量；$q=e^{-2\\pi R/S}$；$F(q)$：椭圆亏格。

## 要点

1. BPS 条件：$H-P=0$，即能量等于动量（沿紧化圆）。
2. BPS 态在保超对称形变下稳定，故可计数。
3. $F(q)=\mathrm{Tr}_V(-1)^F q^P$ 是形变不变量。
4. 共形不变性使 $F$ 只依赖 $R/S$，这是两侧比较的关键。

## 核心公式

$$
H-P=0\ \text{on}\ V,\qquad F(q)=\mathrm{Tr}_V(-1)^F q^P
$$

$$
q=e^{-2\pi R/S}
$$

## 常见误解

- BPS 态不是“最低能量态”的全体：还要求能量恰好等于中心荷/动量。
- $(-1)^F$ 使 $F(q)$ 可能为负/零，不能当普通配分函数解释。

## 相关卡

- [超凯勒紧化 $M_6=\mathbb R\times S^1\times X$](../concepts/hyperkahler-compactification.md)
- [两种方法计算 BPS 态空间](../concepts/two-ways-bps.md)
- [描述 I：瞬子模空间的 $L^2$ 调和形式](../concepts/description-i.md)

## 出处（印刷页）

- §5.3 BPS 态（p.18） / p.19（`工程文件/work/pages/p019.txt:L20-L22`）
  > States that are annihilated by H −P are known as BPS states and play a special role in the quantum theory [31].

> 说明：据 §5.3（p.18–19）重写；术语按工程 glossary.tsv（BPS 态、椭圆亏格、Fermi 数）。
