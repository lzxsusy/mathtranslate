# 从 GNO 对偶群到 Langlands 对偶群

> `kw/deriv/gno-to-langlands` · 轨道 A · 四维物理与对偶 · 状态 dev · 4 步

> **要回答的问题**：GNO 的对偶群为什么就是 Langlands 对偶群？

## 一句话

从 GNO 关于电荷取权格、磁荷取对偶群权格的结果出发，经 Montonen–Olive 的耦合反演与群交换、Atiyah 的指认，得到 N=4 SYM 的 S-对偶是几何 Langlands 对偶的物理来源。

## 目标

说明 GNO 对偶群与 Langlands 对偶群的同一性，并把它接到 N=4 SYM 的 S-对偶上。

## 前提

- GNO（1976）：在含单极子的规范理论中，电荷取规范群 $G$ 的权格，磁荷取对偶群的权格，见 `B p.2`。
- Montonen–Olive（1977）：存在耦合为 $1/e$、规范群为对偶群的理论，它与原理论等价，见 `B p.2`。
- $N=4$ SYM 的 $\theta$ 角把原本的 $\mathbb Z_2$ 对偶扩充为 $\mathrm{SL}(2,\mathbb Z)$，见 `B p.3`。

## 推导链

| # | 步骤 | 为什么 | 出处 | 可信度 |
|---|---|---|---|---|
| 1 | GNO 把电荷格与磁荷格分开：电 Wilson 线的荷取 $G$ 的权格，磁单极的荷取对偶群的权格，两套格子互为对偶格。 | 不先分开两种荷，下面「交换群」就没有可交换的对象；这也是「对偶群」一词的最初含义。 | `B p.2` | A·原文明确写了 |
| 2 | Montonen–Olive 把 GNO 的荷谱观察提升为整个理论的等价：耦合 $e$ 换成 $1/e$ 时，理论必须在另一个群上重新表述，该群即 GNO 对偶群。于是对偶成为两个规范理论之间的等价，而不只是荷谱的巧合。 | 只比较荷谱无法说明动力学等价；MO 猜想补上这一层，「群交换」才是理论层面的陈述。 | `B p.2` | A·原文明确写了 |
| 3 | Atiyah 在 1977 年底指出，GNO 对偶群与数论中的 Langlands 对偶群是同一个对象。Table 1 给出逐群核对：$\mathrm{SU}(N)\leftrightarrow\mathrm{PSU}(N)$、$\mathrm{Sp}(n)\leftrightarrow\mathrm{SO}(2n+1)$、$\mathrm{Spin}(2n)\leftrightarrow\mathrm{SO}(2n)/\mathbb Z_2$，$G_2$ 与 $E_8$ 自对偶。 | 逐群核对只说明两套规则给出一致的群表，同一性本身依赖 Atiyah 的指认；原文把它当既有结果引用，没有给证明。 | `B p.3` | A·原文明确写了 |
| 4 | 在 $N=4$ 中 $\theta\to\theta+2\pi$ 与 $\mathbb Z_2$ 对偶合并成 $\mathrm{SL}(2,\mathbb Z)$；当 $G$ 单链（simply-laced）时 $S$ 生成元为 $\tau\mapsto-1/\tau$，正是交换群的那一半；非单链时按原文为 $\tau\mapsto-1/(n_g\tau)$（$n_g=2$ 对 $F_4$，$3$ 对 $G_2$）。 | 没有 $N=4$ 与 $\theta$ 角，对偶只有 $\mathbb Z_2$，没有连续耦合可作 Möbius 变换，接不上 Langlands 的 $S$ 变换。 | `B p.11 eq (2.17)` | A·原文明确写了 |

## 结论

GNO 的荷格对偶加上 Montonen–Olive 的理论等价，在 $N=4$ 中被 $\theta$ 角扩成 $\mathrm{SL}(2,\mathbb Z)$，其 $S$ 生成元交换的群正是 Langlands 对偶群。这一步把「Langlands 对偶」翻译成四维规范理论的对称性，后面的扭化与紧化才有对象可作用。

## 缺口

- GNO 只给格层面的论证，群层面的等价依赖 Montonen–Olive 猜想与 Atiyah 的指认，原文未证明。

## 最容易讲错的地方

- 把 GNO 对偶群说成「李代数相同或不同」的群：它由根格与余根格的配对决定，与李代数是否同构不是一回事。
- 把 $\mathrm{SL}(2,\mathbb Z)$ 的 $S$ 生成元当成经典对称：它是量子对偶，在 BPS 谱与配分函数层面才成立。

## 相关卡

[GNO 对偶群](../concepts/gno-dual-group.md) · [Langlands 对偶群](../concepts/langlands-dual-group.md) · [电磁对偶](../concepts/electromagnetic-duality.md) · [S-对偶](../concepts/s-duality.md)

## 出处（印刷页）

- B p.2–3（B p.2–3）
- B p.11（B p.11 eq (2.16)）

> 说明：A4：第 1–3 步在 `B p.2–3` 明写，第 4 步在 `B p.11`（(2.16)(2.17)）；Atiyah 指认的证明缺口已记入 gaps，最没把握处是 GNO 格论证到 MO 群等价之间的衔接。
