# 描述 I：瞬子模空间的 $L^2$ 调和形式

> `witten09/concept/description-i` · 轨道 §5.5.1 · 状态 dev

> **先自测**：为什么瞬子给出 BPS 态，模空间的 $L^2$ 调和形式又怎样计数它们？

## 一句话

在 $S\to0$ 极限，BPS 态由 $\mathbb R\times\mathrm{TN}_k$ 上 $G$ 规范理论的瞬子给出：瞬子是时间无关、在 $\mathrm{TN}_k$ 上反自对偶的联络。其模空间 $M_n$ 的 $L^2$ 调和形式给出 BPS 态：$V=\bigoplus_n H^*_{L^2\mathrm{harm}}(M_n)$（5.16），$P$ 作用为瞬子数。

## 定义

描述 I 是 $S\to0$ 的极限：六维理论约化为 $\mathbb R\times\mathrm{TN}_k$ 上的 $G$ 规范理论，无穷远和乐为 $U$。BPS 态对应时间无关、反自对偶的瞬子；给定瞬子数 $n$，瞬子模空间记为 $M_n$。量子化该模空间，BPS 态空间为 $V=\bigoplus_n H^*_{L^2\mathrm{harm}}(M_n)$（5.16），其中 $P$ 作用为瞬子数 $n$。由于 $\mathrm{TN}_k$ 非紧，瞬子数不必整，而是 $\hat I=I+\text{磁荷的线性组合}\in r+\mathbb Z$；$r$ 由特征类 $a$ 决定。

**记号**：$M_n$：瞬子模空间；$H^*_{L^2\mathrm{harm}}$：$L^2$ 调和形式上同调；$I$：瞬子数；$r$：由 $a$ 决定的常数；$U$：无穷远和乐。

## 要点

1. 描述 I：$S\to0$，$G$ 规范理论在 $\mathbb R\times\mathrm{TN}_k$ 上，和乐 $U$。
2. BPS = 时间无关反自对偶瞬子；模空间 $M_n$。
3. $V=\bigoplus_n H^*_{L^2\mathrm{harm}}(M_n)$（5.16），$P$ = 瞬子数。
4. 非紧导致瞬子数平移：$\hat I\in r+\mathbb Z$。

## 核心公式

$$
V=\bigoplus_{n}H^*_{L^2\mathrm{harm}}(M_n),\qquad P\big|_{H^*(M_n)}=n
$$

$$
\hat I=I+\text{(magnetic charges)}\in r+\mathbb Z
$$

## 常见误解

- $\mathrm{TN}_k$ 非紧，瞬子模空间也非紧；必须用 $L^2$ 调和形式，而非普通上同调。
- 瞬子数不整不是错误：磁荷平移给出 $r+\mathbb Z$。

## 相关卡

- [两种方法计算 BPS 态空间](../concepts/two-ways-bps.md)
- [描述 II：级 1 仿射 Kac–Moody 模](../concepts/description-ii.md)
- [两套计算的相等：(5.17) 与几何 Langlands](../concepts/bps-algebra-isomorphism.md)

## 出处（印刷页）

- §5.5.1 描述 I（p.23） / p.24（`工程文件/work/pages/p024.txt:L43-L46`）
  > What are BPS states in this description? Classically, the minimum energy ﬁelds of given instanton number are the instantons – that is the gauge ﬁelds that are independent of time and are anti-selfdual connections on TNk.

> 说明：据 §5.5.1（p.23–25）重写；术语按工程 glossary.tsv（瞬子、模空间、L² 调和形式）。
