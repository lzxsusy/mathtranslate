# 规范反常与 $W$ 上的 WZW 项

> `witten09/concept/anomaly-cancellation` · 轨道 §5.2.1 · 状态 dev

> **先自测**：反常二形式从哪里来，为什么必须在 $W$ 上放一个级 1 的 WZW 模型？

## 一句话

把 $W$ 挖去后，作用量改变 $\Delta I$ 在规范变换下不正定：$\mathrm{CS}(A)\to\mathrm{CS}(A)+dX_2$，故 $\Delta I\to\Delta I-i\int_W X_2$，$X_2=\frac{1}{4\pi}\mathrm{Tr}\,\epsilon\,dA$ 是反常二形式。这个反常由 $W$ 上级 1 的全纯 WZW 模型抵消，于是 $\exp(-\Delta I)$ 是行列式线丛的截面。

## 定义

在无穷小 $G$ 规范变换 $A\to A-d_A\epsilon$ 下，Chern–Simons 三形式变换为 $\mathrm{CS}(A)\to\mathrm{CS}(A)+dX_2$，其中 $X_2=\frac{1}{4\pi}\mathrm{Tr}\,\epsilon\,dA$ 是物理学家所称的反常二形式。因此 $W$ 上的作用量改变量 $\Delta I$ 不是规范不变的，而是 $\Delta I\to\Delta I-i\int_W X_2$；等价地，$\exp(-\Delta I)$ 不是函数而是 $A/G$ 上行列式线丛 $L$ 的截面。要使量子理论一致，$W$ 上必须放一个级 1 的全纯 WZW 模型，其自身的反常正好抵消这一项。

**记号**：$A$：规范场；$\epsilon$：无穷小规范参数；$X_2$：反常二形式；$W$：固定点集；$L$：行列式线丛。

## 要点

1. $\mathrm{CS}(A)\to\mathrm{CS}(A)+dX_2$，$X_2=\frac{1}{4\pi}\mathrm{Tr}\,\epsilon dA$。
2. $\Delta I\to\Delta I-i\int_W X_2$：不是规范不变量。
3. $\exp(-\Delta I)$ 是行列式线丛 $L$ 的截面，不是普通函数。
4. $W$ 上级 1 全纯 WZW 的反常抵消它，理论才自洽。

## 核心公式

$$
X_2=\frac{1}{4\pi}\mathrm{Tr}\,\epsilon\,dA,\qquad \Delta I\to\Delta I-i\int_W X_2
$$

$$
\exp(-\Delta I)\in\Gamma(L),\qquad L\to A/G
$$

## 常见误解

- 反常不是“计算错误”，而是量子理论一致性的障碍；抵消它需要额外的二维自由度。
- WZW 的级必须是 1；级数由链接球面的第一 Chern 类决定。

## 相关卡

- [固定点集 $W$ 与余维计数](../concepts/fixed-point-set-w.md)
- [具体论证：M 理论、D4 膜与级 1 流代数](../concepts/concrete-argument.md)
- [允许奇性：$U(1)$ 作用不自由时的商](../concepts/allowing-singularities.md)

## 出处（印刷页）

- §5.2.1 反常（p.16） / p.17（`工程文件/work/pages/p017.txt:L38-L41`）
  > On the other hand, under an inﬁnitesimal G gauge transformation A →A −dAǫ, the Chern- Simons three-form CS(A) transforms by CS(A) →CS(A) + dX2, where X2 is known to physicists as the anomaly two-form (explicitly, X2 = (1/4π) Tr ǫdA).

> 说明：据 §5.2.1（p.16–17）重写；术语按工程 glossary.tsv（反常、Chern–Simons、WZW 模型）。
