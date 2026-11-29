# 带重数的点：$A_{r-1}$ 轨形与级 $r$ WZW

> `witten09/concept/points-with-multiplicity` · 轨道 §5.5.4 · 状态 dev

> **先自测**：中心重合时两种描述各自发生什么，$\varphi:\mathbb Z_r\to G$ 的分次从哪里来？

## 一句话

若 $\mathrm{TN}_k$ 的 $r$ 个中心重合，出现 $A_{r-1}$ 轨形奇性 $\mathbb R^4/\mathbb Z_r$；在描述 I 中 BPS 态按同态 $\varphi:\mathbb Z_r\to G$ 分次，在描述 II 中 $r$ 个级 1 WZW 合并为级 $r$ 的 WZW，其可积模按 $\varphi$ 分解。$E_8$ 的例子给出与三维 Chern–Simons 的对应。

## 定义

设 $r$ 个中心 $\\vec x_j$ 重合。描述 I 中 $\\mathrm{TN}_k$ 退化为 $A_{r-1}$ 轨形奇性，局部模型 $\\mathbb R^4/\\mathbb Z_r$；在 $\\mathbb R^4/\\mathbb Z_r$ 上定义规范理论需要选择 $\\mathbb Z_r$ 在 $G$ 丛纤维上的作用，即同态 $\\varphi:\\mathbb Z_r\\to G$，BPS 态空间 $V$ 按 $\\varphi$ 分次。描述 II 中 $r$ 个级 1 全纯 WZW 模型在同一点合并为级 $r$ 的 WZW 模型；级 $r$ 的可积表示分解为按 $\\varphi$ 标注的块，与描述 I 的分次一致。$E_8$ 情形下这对应三维 Chern–Simons 理论中级 $r$ 的 Wilson 圈与 $r$ 阶单值。

**记号**：$r$：重合中心数；$\mathbb R^4/\mathbb Z_r$：轨形；$\varphi:\mathbb Z_r\to G$：分次同态；级 $r$ WZW。

## 要点

1. $r$ 个中心重合 ⇒ $A_{r-1}$ 轨形 $\mathbb R^4/\mathbb Z_r$。
2. 描述 I：需要 $\varphi:\mathbb Z_r\to G$，$V$ 按 $\varphi$ 分次。
3. 描述 II：$r$ 个级 1 WZW 合并为级 $r$ WZW，可积模按 $\varphi$ 分解。
4. $E_8$ 例：对应 3d Chern–Simons 级 $r$ 的 Wilson 圈与 $r$ 阶单值。

## 核心公式

$$
\mathbb R^4/\mathbb Z_r,\qquad \varphi:\mathbb Z_r\to G
$$

$$
\bigotimes_{j=1}^{r}W_j\ \longrightarrow\ \text{level }r\ \mathrm{WZW}
$$

## 常见误解

- 轨形上的规范理论不是“把群换成 $\mathbb Z_r$”：$\mathbb Z_r$ 作用在 $G$ 丛的纤维上，选择 $\varphi$ 是额外数据。
- 级 $r$ WZW 不是 $r$ 个独立级 1 因子的直积；重合后只有一个模型。

## 相关卡

- [多 Taub-NUT 空间 $\mathrm{TN}_k$](../concepts/multi-taub-nut.md)
- [描述 II：级 1 仿射 Kac–Moody 模](../concepts/description-ii.md)
- [两套计算的相等：(5.17) 与几何 Langlands](../concepts/bps-algebra-isomorphism.md)

## 出处（印刷页）

- §5.5.4 带重数点（p.27） / p.28（`工程文件/work/pages/p028.txt:L26-L27`）
  > In Description I, when this happens, TNk develops a Ar−1 singularity, which is an orbifold singularity, locally modeled by R4/Zr.

> 说明：据 §5.5.4（p.27–28）重写；术语按工程 glossary.tsv（轨形、带重数点、级 r WZW）。
