# 量子场论的三层输出：配分函数、态空间、态向量

> `witten09/concept/qft-three-layers` · 轨道 §1 · 状态 dev

> **先自测**：三层输出之间如何互相推出，为什么六维理论必须放弃“配分函数是一个数”这一条？

## 一句话

维滕把 $d$ 维量子场论的输出分成三层：闭 $d$ 流形上的配分函数（一个数）、闭 $(d-1)$ 流形上的态空间（一个向量空间）、以及带边流形给出的态向量。全文用它当坐标系；六维理论之所以“微妙”，正因它的配分函数不再是数，而是一个向量空间（共形块空间）。

## 定义

在 $d$ 维量子场论中，配分函数 $Z(X_d)$ 把闭 $d$ 维流形（带适当结构）映到数；态空间 $\mathcal H(X_{d-1})$ 把闭 $(d-1)$ 维流形映到向量空间；带边流形 $X_d$（$\partial X_d=X_{d-1}$）给出态向量 $\psi_{X_d}\in\mathcal H(X_{d-1})$。若边界为空，则 $\psi_{X_d}\in\mathcal H(\emptyset)=\mathbb C$ 退化为配分函数。原文在 §1 用这套语言组织“范畴与物理”，并在 §4.1 指出六维理论的“配分函数”应换成共形块空间里的向量。

**记号**：$Z(X_d)\in\mathbb C$：配分函数；$\mathcal H(X_{d-1})$：态空间；$\psi_{X_d}\in\mathcal H(\partial X_d)$：态向量；$\emptyset$：空流形。

## 要点

1. 配分函数是数：$Z(X_d)\in\mathbb C$，空 $d$ 流形给 $Z(\emptyset)=1$。
2. 态空间是向量空间：$\mathcal H(X_{d-1})$，空 $(d-1)$ 流形给 $\mathcal H(\emptyset)=\mathbb C$。
3. 带边流形给态向量；边界为空时回到配分函数，三层由“粘合”互相推出。
4. 本文的关键偏离：六维 $(0,2)$ 型理论的配分函数不是数，而是共形块空间中的一个向量（§4.1）。

## 核心公式

$$
Z:\{X_d\}\to\mathbb C,\qquad \mathcal H:\{X_{d-1}\}\to\mathrm{Vect}
$$

$$
\psi_{X_d}\in\mathcal H(\partial X_d),\qquad \psi_{X_d}\big|_{\partial X_d=\emptyset}=Z(X_d)
$$

## 常见误解

- 不要把这里的“三层”与 §1.2 的两个范畴等价混为一谈：三层是一般 QFT 的输出格式，两个范畴才是几何 Langlands 的陈述对象。
- 原文的 QFT 不一定酉，故态空间只保证是向量空间，不保证是 Hilbert 空间。

## 相关卡

- [电磁对偶（S-对偶）作为几何 Langlands 的物理来源](../concepts/electric-magnetic-duality.md)
- [几何 Langlands 对应：两个范畴的等价](../concepts/geometric-langlands-correspondence.md)

## 出处（印刷页）

- §1 引言（p.1） / p.1（`工程文件/work/pages/p001.txt:L16-L18`）
  > A d-dimensional quantum ﬁeld theory (QFT) associates a number, known as the partition function Z(Xd), to a closed d-manifold Xd endowed with appropriate structure.
- §1 第三层：范畴（p.1） / p.2（`工程文件/work/pages/p002.txt:L5-L6`）
  > Less familiar is that it is possible to continue the above discussion to lower dimensions.

> 说明：据 §1（p.1）重写；术语按工程 glossary.tsv（配分函数、态空间、态向量）。
