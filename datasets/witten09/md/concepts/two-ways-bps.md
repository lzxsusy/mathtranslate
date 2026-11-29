# 两种方法计算 BPS 态空间

> `witten09/concept/two-ways-bps` · 轨道 §5.5 · 状态 dev

> **先自测**：两种描述分别在什么极限下有效，为什么它们的结果必须相同？

## 一句话

取 $M_6=\mathbb R\times S^1\times\mathrm{TN}_k$，用两种极限计算 BPS 态空间：$S\to0$（描述 I，四维规范理论侧）与 $R\to0$（描述 II，二维 WZW 侧）。由于共形不变性只依赖 $R/S$，两种结果必须等价；这个等价就是几何 Langlands 在曲面情形的主张。

## 定义

在 $M_6=\mathbb R\times S^1\times\mathrm{TN}_k$ 上（5.14），$S^1$ 周长 $2\pi S$，$\mathrm{TN}_k$ 无穷远纤维周长 $2\pi R$。理论有 $U(1)\times U(1)'$ 对称性：$U(1)$ 转动 $S^1$，$U(1)'$ 是 $\mathrm{TN}_k$ 的三全纯等距。BPS 态由 $\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(H-P)$（5.15）中的 $H-P$ 零模给出。取 $S\to0$ 得到描述 I（$G$ 规范理论在 $\mathbb R\times\mathrm{TN}_k$ 上）；取 $R\to0$ 得到描述 II（$\mathrm{TN}_k\to\mathbb R^3$，每个固定点上出现级 1 WZW）。因为六维理论共形不变，只有比值 $R/S$ 有意义，两种极限描述同一组 BPS 态。

**记号**：$S$：$S^1$ 半径；$R$：$\mathrm{TN}_k$ 纤维半径；$U(1),U(1)'$：两个旋转对称；$P$：$U(1)$ 生成元；$H$：能量。

## 要点

1. $M_6=\mathbb R\times S^1\times\mathrm{TN}_k$（5.14），参数 $R,S$。
2. 描述 I：$S\to0$，$G$ 规范理论在 $\mathbb R\times\mathrm{TN}_k$ 上。
3. 描述 II：$R\to0$，$\mathrm{TN}_k\to\mathbb R^3$，固定点上出现级 1 WZW。
4. 共形不变 ⇒ 只依赖 $R/S$ ⇒ 两种描述等价。

## 核心公式

$$
M_6=\mathbb R\times S^1\times\mathrm{TN}_k,\qquad q=e^{-2\pi R/S}
$$

$$
\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(H-P)
$$

## 常见误解

- 两种描述不是“两个理论”，而是同一六维理论在两个极限下的有效描述。
- 描述 I 与 II 保留的超对称不同（见 §5.5.2 末），因此不能把瞬子直接搬进 II。

## 相关卡

- [描述 I：瞬子模空间的 $L^2$ 调和形式](../concepts/description-i.md)
- [描述 II：级 1 仿射 Kac–Moody 模](../concepts/description-ii.md)
- [两套计算的相等：(5.17) 与几何 Langlands](../concepts/bps-algebra-isomorphism.md)

## 出处（印刷页）

- §5.5 两种算法（p.22） / p.23（`工程文件/work/pages/p023.txt:L6-L8`）
  > Now we are going to study in two diﬀerent ways the space of BPS states of the (0, 2) model formulated on

> 说明：据 §5.5（p.22–23）重写；术语按工程 glossary.tsv（BPS 态、极限、共形不变）。
