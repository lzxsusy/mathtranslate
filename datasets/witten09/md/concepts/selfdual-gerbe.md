# 六维自对偶 gerbe 理论

> `witten09/concept/selfdual-gerbe` · 轨道 §3 · 状态 dev

> **先自测**：自对偶三形式为什么不能被普通作用量描述，它的量子化难点在哪里？

## 一句话

六维中三形式 $H$ 可满足自对偶条件 $H=\star H$ 与 $dH=0$；它可看成某种 $U(1)$ gerbe 的曲率。自对偶使作用量 $\int H\wedge\star H$ 恒为零，因此这个“线性但微妙”的理论没有普通的作用量描述。

## 定义

在六维 Lorentz 号差 $(-+++++)$ 下，实三形式 $H$ 可以自对偶：$H=\star H$，其中 $\star$ 是 Hodge 星算子。给它配上双曲型运动方程 $dH=0$（Bianchi 恒等式），就得到线性理论。$H$ 可解释为带联络的 $U(1)$ gerbe 的曲率。与规范理论不同，没有办从作用量导出这个系统：自然候选 $S=\int_{M_6}H\wedge\star H$ 在 $H$ 自对偶时等于 $\int H\wedge H=0$。尽管如此，闭的、自对偶的 $H$ 场确实有量子场论，其部分结构可由整体 Cauchy 超曲面 $M_5$ 说明。

**记号**：$H$：六维三形式；$\star$：Hodge 星；$M_6$：六维流形；$M_5\subset M_6$：Cauchy 超曲面；$B$：gerbe 联络（$H=dB$ 的类比）。

## 要点

1. $H=\star H$ 且 $dH=0$：自对偶 + Bianchi。
2. 作用量 $\int H\wedge\star H=0$：自对偶使候选作用量退化。
3. 物理上 $H$ 是 $U(1)$ gerbe 的曲率，而非普通 $U(1)$ 丛的曲率。
4. 量子化要固定 $M_5$ 上 gerbe 的拓扑类，再在自对偶约束下量子化。

## 核心公式

$$
H=\star H,\qquad dH=0
$$

$$
S=\int_{M_6}H\wedge\star H=\int_{M_6}H\wedge H=0\quad(H=\star H)
$$

## 常见误解

- “自对偶”只在 Lorentz 号差的六维有意义；欧氏化后 $H$ 仍自对偶但不再是实的（见脚注 4）。
- 作用量为零不等于理论平凡：约束本身要被量子化，这正是微妙之处。

## 相关卡

- [六维实自对偶三形式理论的量子化](../concepts/selfdual-threeform-qft.md)
- [六维 (0,2) 型超共形理论](../concepts/six-dimensional-theory.md)

## 出处（印刷页）

- §3 自对偶 gerbe 理论（p.5） / p.6（`工程文件/work/pages/p006.txt:L48-L49`）
  > To set the stage, I will begin by sketching a linear, but subtle, quantum ﬁeld theory in six dimensions.

> 说明：据 §3（p.5–7）重写；术语按工程 glossary.tsv（gerbe、自对偶、三形式）。
