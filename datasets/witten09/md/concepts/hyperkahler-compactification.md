# 超凯勒紧化 $M_6=\mathbb R\times S^1\times X$

> `witten09/concept/hyperkahler-compactification` · 轨道 §5.3 · 状态 dev

> **先自测**：为什么这个紧化保留超对称，BPS 态与椭圆亏格又怎样联系？

## 一句话

取 $M_6=\mathbb R\times S^1\times X$，$X$ 为超凯勒四流形；因 $\mathbb R\times S^1$ 平坦、$X$ 超凯勒，$M_6$ 有协变常旋量，保留超对称。约化到三维（或二维）后，BPS 态由 $H-P$ 的零模刻画，其计数由椭圆亏格 $F(q)=\mathrm{Tr}_V(-1)^F q^P$ 给出。

## 定义

取 $M_6=\mathbb R\times S^1\times X$，度规为乘积，$X$ 是超凯勒四流形。$\mathbb R\times S^1$ 平坦、$X$ 超凯勒，故 $M_6$ 存在协变常旋量场，保留部分超对称。约化后三维理论有超荷 $Q_\alpha$ 满足 $\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(H-P)$（5.6），其中 $H$ 为能量、$P$ 为沿 $S^1$ 的动量。被 $H-P$ 湮灭的态称为 BPS 态；令 $V$ 为 BPS 态空间，则 $(-1)^F$ 与 $q^P$ 在其上良好定义，椭圆亏格 $F(q)=\mathrm{Tr}_V(-1)^F q^P$ 是形变不变量。

**记号**：$X$：超凯勒四流形；$H$：能量；$P$：沿 $S^1$ 的动量；$V$：BPS 态空间；$F(q)$：椭圆亏格。

## 要点

1. 乘积 $\mathbb R\times S^1\times X$ + 超凯勒 $X$ ⇒ 协变常旋量 ⇒ 保留超对称。
2. 超荷代数 $\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(H-P)$（5.6）。
3. BPS 态 = $H-P$ 的零模；$P$ 在 BPS 态上取整。
4. 椭圆亏格 $F(q)=\mathrm{Tr}_V(-1)^F q^P$ 是形变不变量。

## 核心公式

$$
M_6=\mathbb R\times S^1\times X,\qquad X\ \text{hyper-Kähler}
$$

$$
\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(H-P),\qquad F(q)=\mathrm{Tr}_V(-1)^F q^P
$$

## 常见误解

- 超凯勒是 $X$ 的条件（三个复结构），不是 $M_6$ 整体的条件。
- $P$ 是沿 $S^1$ 的动量，不是空间动量；别与三维动量混淆。

## 相关卡

- [BPS 态与椭圆亏格](../concepts/bps-states.md)
- [两种方法计算 BPS 态空间](../concepts/two-ways-bps.md)
- [Taub-NUT 空间：超凯勒度规与三全纯 $U(1)$](../concepts/taub-nut.md)

## 出处（印刷页）

- §5.3 超凯勒紧化（p.18） / p.19（`工程文件/work/pages/p019.txt:L9-L11`）
  > Because R × S1 is ﬂat and X is hyper-Kahler, so that M6 = R × S1 × X admits covariantly constant spinor ﬁelds, there are also unbroken supersymmetries.

> 说明：据 §5.3（p.18–20）重写；术语按工程 glossary.tsv（超凯勒、BPS 态、椭圆亏格）。
