# 超全纯丛

> `gaiotto16/concept/hyperholomorphic-bundle` · 轨道 §1.1.2 · 状态 dev

> **先自测**：超全纯联络的条件是什么，它为什么给出 BBB 膜的原型？

## 一句话

BBB 膜的原型：$M_H(C,G)$ 上的 Chan–Paton 丛，带超全纯联络——曲率在扭量球上每个复结构下都是 $(1,1)$ 型。更一般的 BBB 膜应由超全纯版的凝聚层复形描述；全文把与 $B$ 关联的 BBB 膜层记为 $V(C,G,B)$。

## 定义

设 $E$ 为 $M_H(C,G)$ 上的复向量丛，$\nabla$ 为其联络，$F_\nabla$ 为曲率。若 $F_\nabla$ 在扭量球上每个复结构下都是 $(1,1)$ 型，则称 $\nabla$ 为超全纯联络，$(E,\nabla)$ 为超全纯丛。BBB 膜的原型即 $M_H(C,G)$ 上带超全纯联络的 CP 丛。

**记号**：$E$：Chan–Paton 丛；$\nabla$：联络；$F_\nabla$：曲率；$I,J,K$：三个复结构；$\Omega^{1,1}_I(M_H)$：复结构 $I$ 下 $(1,1)$ 型形式空间；$V(C,G,B)$：$B$ 对应的 BBB 膜层。

## 要点

1. 原文定义：超全纯联络是曲率在所有复结构下均为 $(1,1)$ 型的联络；原型 BBB 膜由 $M_H(C,G)$ 上带此联络的 CP 丛给出（p.4）。
2. 更一般的 BBB 膜应由某种超全纯版的凝聚层复形描述，因为 BBB 膜在每个复结构下都映为标准 B-膜（p.4）。
3. 原文明确不知道这种「扭量球上的一族 B-膜」成为 BBB 膜的充要数学条件，只在附录 B、C 讨论重要例子与暂定刻画（p.4）。
4. 全文用 $V(C,G,B)$ 记与 $B$ 关联的 BBB 膜的层（p.5）。

## 核心公式

$$
F_\nabla \in \Omega^{1,1}_{I}(M_H) \cap \Omega^{1,1}_{J}(M_H) \cap \Omega^{1,1}_{K}(M_H)
$$

$$
\text{BBB brane} \;\rightsquigarrow\; V(C,G,B)
$$

## 常见误解

- 超全纯比单个复结构下的全纯强：要求在整族复结构下曲率都是 $(1,1)$ 型（p.4）。
- 原文承认一般 BBB 膜的充要条件未知；附录 B、C 的例子不是一般定理（p.4）。
- $V(C,G,B)$ 是层（经典描述），带超全纯联络的 CP 丛只是原型，二者不要等同（p.4–5）。

## 相关卡

- [BBB 膜](../concepts/bbb-brane.md)

## 出处（印刷页）

- §1.1.2 BBB branes / p.4（`工程文件/work/pages/p005.txt:L10-L11`）
  > BBB branes are boundary conditions which are compatible with the B-model twist in every complex structure of MH(C, G).
- §1.1.2 BBB branes / p.4（`工程文件/work/pages/p005.txt:L11-L13`）
  > A prototypical BBB brane is deﬁned by a Chan-Paton bundle on MH(C, G) equipped with a hyper-holomorphic connection, i.e. a connection whose curvature is of type (1, 1) in all complex structures.

> 说明：据原文 §1.1.2（p.4）与 §1.1.4（p.5）中文重写；术语按工程 glossary.tsv（超全纯、BBB 膜、Chan–Paton 丛）。
