# 描述 II：级 1 仿射 Kac–Moody 模

> `witten09/concept/description-ii` · 轨道 §5.5.2 · 状态 dev

> **先自测**：级 1 仿射 Kac–Moody 的表示怎样与描述 I 的瞬子数对应，$U$ 扭化改变了什么？

## 一句话

在 $R\to0$ 极限，$\mathrm{TN}_k\to\mathbb R^3$，每个固定点 $\vec x_j$ 上出现级 1 全纯 WZW 模型。BPS 态由仿射 Kac–Moody 代数（在 $U$ 扭化下）的级 1 可积表示给出；$P$ 作用为 $L_0$，其本征值在真空表示中为整数，一般表示则模 $\mathbb Z$ 同余于常数 $r$。

## 定义

描述 II 是 $R\to0$ 的极限：$\mathrm{TN}_k$ 的纤维收缩，得到 $\mathbb R^3$ 上 $k$ 个点 $\vec x_j$，每个点承载一个级 1 全纯 WZW 模型（等价的仿射 Kac–Moody 代数）。无穷远和乐 $U$ 使这些代数被扭化：$J(\theta+2\pi)=UJ(\theta)U^{-1}$。级 1 的扭化 Kac–Moody 表示构成 $\\mathbb Z$ 的一个扭子（与注 5.2 同一个扭子）。在真空表示中 $L_0$（即 $P$）本征值为整数；一般表示中本征值模 $\\mathbb Z$ 等于常数 $r$，与描述 I 的 $r+\\mathbb Z$ 一致。

**记号**：$U$：无穷远和乐；$J$：流代数生成元；$L_0$：$S^1$ 旋转生成元；$r$：最高权决定的常数；$W_j$：第 $j$ 个点的表示空间。

## 要点

1. 描述 II：$R\to0$，$\mathrm{TN}_k\to\mathbb R^3$，$k$ 个点上出现级 1 WZW。
2. 和乐 $U$ 扭化 Kac–Moody：$J(\theta+2\pi)=UJ(\theta)U^{-1}$。
3. 级 1 表示是 $\mathbb Z$ 的扭子；$P=L_0$ 在真空中整，一般表示模 $\mathbb Z$ 为 $r$。
4. 与描述 I 的 $\hat I\in r+\mathbb Z$ 精确对应。

## 核心公式

$$
J(\theta+2\pi)=UJ(\theta)U^{-1},\qquad P=L_0
$$

$$
L_0\big|_{W_j}\in r+\mathbb Z
$$

## 常见误解

- 描述 II 里没有瞬子：$R\to0$ 后曲率消失，保留的超对称与描述 I 不同。
- $U\neq1$ 时不能只用真空表示；扭化把表示集变成扭子。

## 相关卡

- [两种方法计算 BPS 态空间](../concepts/two-ways-bps.md)
- [描述 I：瞬子模空间的 $L^2$ 调和形式](../concepts/description-i.md)
- [对偶群：单链假设与非单链的 $\lambda$ 扭化](../concepts/dual-group.md)

## 出处（印刷页）

- §5.5.2 描述 II（p.25） / p.26（`工程文件/work/pages/p026.txt:L10-L12`）
  > The representations of this twisted Kac-Moody algebra at level 1 are a torsor for Z – the same torsor that we met in Remark 5.2.

> 说明：据 §5.5.2（p.25–26）重写；术语按工程 glossary.tsv（仿射 Kac–Moody、级 1、扭子）。
