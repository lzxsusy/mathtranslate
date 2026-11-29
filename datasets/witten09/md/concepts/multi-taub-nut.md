# 多 Taub-NUT 空间 $\mathrm{TN}_k$

> `witten09/concept/multi-taub-nut` · 轨道 §5.4 · 状态 dev

> **先自测**：$\mathrm{TN}_k$ 与 $A_{k-1}$ 奇性的消解是什么关系，为什么它带有 $k-1$ 个额外的 2-圈？

## 一句话

$\mathrm{TN}_k$ 是 $k$ 个中心的 Taub-NUT 空间：$U=1/R^2+\sum_j 1/(2|\vec x-\vec x_j|)$，是 $A_{k-1}$ 奇性的超凯勒消解，拓扑上为 $\mathbb R^4$ 加 $k-1$ 个 2-圈。$k$ 个中心重合时退化为轨形 $\mathbb R^4/\mathbb Z_k$。

## 定义

取 $k$ 个中心 $\vec x_1,\dots,\vec x_k\in\mathbb R^3$，令 $U=1/R^2+\sum_{j=1}^k\frac{1}{2|\vec x-\vec x_j|}$，得到完备超凯勒流形 $\mathrm{TN}_k$（5.11），即多 Taub-NUT 空间。它可视为 $A_{k-1}$ 奇性 $\mathbb C^2/\mathbb Z_k$ 的超凯勒消解：中心分开时奇异点被 $k-1$ 个 2-圈替换；用仿射坐标可写 $\mathrm{TN}_k$ 的复结构为 $uv=f(w)$（5.10），$f$ 的零点给出 $k$ 个中心。$k$ 个中心重合时回到轨形极限。

**记号**：$\vec x_j$：$k$ 个中心；$U$：多中心调和函数；$\mathrm{TN}_k$：多 Taub-NUT；$A_{k-1}$：奇性类型；$f(w)=\prod_j(w-w_j)$。

## 要点

1. $k$ 个中心：$U=1/R^2+\sum_j 1/(2|\vec x-\vec x_j|)$（5.11）。
2. 是 $A_{k-1}$ 奇性的超凯勒消解；$k$ 个中心分开时出现 $k-1$ 个 2-圈。
3. 复结构 $uv=f(w)$（5.10），$f$ 的零点即中心。
4. 中心重合时退化为 $\mathbb R^4/\mathbb Z_k$ 轨形（§5.5.4）。

## 核心公式

$$
U=\frac{1}{R^2}+\sum_{j=1}^{k}\frac{1}{2|\vec x-\vec x_j|}
$$

$$
uv=f(w),\qquad f(w)=\prod_{j=1}^{k}(w-w_j)
$$

## 常见误解

- $\mathrm{TN}_k$ 与 ALE 消解在复辛意义下相同，但超凯勒度规不同；这一点在 §5.5.2 比较两种描述时很重要。
- $k=1$ 时 $\mathrm{TN}_1=\mathrm{TN}$，没有额外的 2-圈。

## 相关卡

- [Taub-NUT 空间：超凯勒度规与三全纯 $U(1)$](../concepts/taub-nut.md)
- [$\Gamma_k$：二阶上同调的替代物](../concepts/gamma-k.md)
- [$\Gamma_k$ 的基与对偶非紧 2-圈](../concepts/dual-cycles.md)

## 出处（印刷页）

- §5.4 多 Taub-NUT（p.20） / p.21（`工程文件/work/pages/p021.txt:L38-L39`）
  > This gives a complete hyper-Kahler manifold, originally constructed in [33], that we call the multi-Taub-NUT space and denote as TNk.

> 说明：据 §5.4（p.20–21）重写；术语按工程 glossary.tsv（多 Taub-NUT、ALE 消解、轨形）。
