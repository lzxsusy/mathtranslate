# B-模型膜（BBB 膜）

> `gaiotto16/concept/b-model-brane` · 轨道 §1.1.2 · 状态 dev

> **先自测**：BBB 膜与普通的 B-膜差在哪里？超全纯联络为什么不是平坦联络，而这一点又如何决定它在几何 Langlands 中的角色？

## 一句话

BBB 膜是在 Hitchin 模空间 $M_H(C,G)$ 的每一个复结构下都与 B-模型扭化相容的半 BPS 边界条件；原型由 $M_H$ 上的 Chan–PaTon 丛配一个超全纯联络给出，即曲率在每个复结构下都是 $(1,1)$ 型。它是几何 Langlands 中膜范畴一侧的基本对象：基本例子是 Dirichlet 条件 $D_\mu$，把边界场固定在 $M_H$ 的点 $\mu$。

## 定义

在本文的 twisted compactification 里，4d $\mathcal N=4$ 超 Yang–Mills 沿 $C$ 紧化到 2d 后，边界条件可按扭化分类。BBB 膜是「在 $M_H(C,G)$ 的每一个复结构中都兼容 B-模型扭化」的边界条件（p.4）；换句话说，在 twistor $\mathbb P^1$ 的每个点 $\zeta$ 上它都是 B-型对象，p.49 用一句话概括为「A BBB brane is a B-brane in each complex structure」。原型构造是：取 $M_H(C,G)$ 上的 Chan–PaTon 丛，配一个超全纯联络——曲率在每个复结构下都是 $(1,1)$ 型（p.4）。最基本的 BBB 对象是 Dirichlet 边界条件 $D_\mu$，它把边界处的场约束在 Hitchin 模空间的特定点 $\mu$（p.4）。与 BAA 膜相对：BAA 只在复结构 $I$ 下是 B-型，在 $J,K$ 等与 $I$ 正交的复结构下是 A-型（p.4）。

**记号**：$M_H(C,G)$：$G$ Hitchin 模空间；$\zeta\in\mathbb P^1$：twistor 球坐标；$I,J,K$：三个复结构；$D_\mu$：点 $\mu$ 处的 Dirichlet 边界条件；$F$：Chan–PaTon 丛的曲率；$\mathrm{Bun}(C,G)$：$G$-丛模空间。

## 要点

1. 判别标准是「每个复结构」：BBB 膜在 twistor $\mathbb P^1$ 的所有 $\zeta$ 上都是 B-型；p.49 的总结句是 “A BBB brane is a B-brane in each complex structure.”
2. 原型数据是 $(M_H$ 上的 Chan–PaTon 丛，超全纯联络)，超全纯指曲率在每个复结构下为 $(1,1)$ 型（p.4）。
3. 基本例子 $D_\mu$ 把边界场钉在 $M_H$ 的点 $\mu$；在几何 Langlands 中它对应 Hecke 特征层的对偶侧对象（p.4–5）。
4. BBB 与 BAA 的分工：BBB 全复结构 B-型，BAA 是 $I$ 下 B-型、$J,K$ 下 A-型；几何 Langlands 被期望编码的就是这两类半 BPS 边界条件之间的 mirror 关系（p.4）。
5. mirror symmetry 匹配的是特定复结构 $K$ 下更大的 B/A 膜范畴；BBB 与 BAA 是其中带额外结构的子范畴，因此在本文设置里出现得最自然（p.4 脚注 1）。

## 核心公式

$$
F^{(0,2)}_{\zeta}=0\quad\forall\,\zeta\in\mathbb P^1\quad(\text{超全纯联络：每个复结构下 }(1,1)\text{ 型})
$$

$$
D_\mu:\quad \left.\text{(connection, scalars)}\right|_{\partial M}=\mu\in M_H(C,G)
$$

## 常见误解

- BBB 不等于「$I$ 下的 B-膜」：后者只是 BAA 膜在 $I$ 下的性质；BBB 要求 $J,K$ 等所有复结构也都是 B-型（p.4）。
- 超全纯联络不是平坦联络：平坦要求曲率为零，超全纯只要求曲率在每个复结构下为 $(1,1)$ 型，$(0,2)$ 与 $(2,0)$ 分量消失（p.4）。
- 不要把 BBB 与 BAA 的扭化表混用：BAA 在 $I$ 下 B、在 $J,K$ 下 A；BBB 三个复结构全是 B（p.4）。
- 不要把几何 Langlands 直接等同于普通 mirror symmetry：原文只说它被期望编码 BBB 与 BAA 两类半 BPS 边界条件之间的 mirror 关系的数学侧面（p.4），且 BBB/BAA 是更大 B/A 膜范畴的子范畴（脚注 1）。
- BBB 膜是半 BPS 边界条件，不是任意 B-膜；说「所有 B-膜都是 BBB」会丢掉每个复结构都要 B-型这一条（p.49）。

## 相关卡

- [BBB 膜范畴](../concepts/bbb-brane-category.md)

## 出处（印刷页）

- §1.1.2 BBB branes / p.4（`工程文件/work/pages/p005.txt:L10-L13`）
  > BBB branes are boundary conditions which are compatible with the B-model twist in every complex structure of MH(C, G). A prototypical BBB brane is defined by a Chan-Paton bundle on MH(C, G) equipped with a hyper-holomorphic connection, i.e. a connection whose curvature is of type (1, 1) in all complex structures.
- §1.1.3 BAA branes（脚注 1） / p.4（`工程文件/work/pages/p005.txt:L37-L39`）
  > Mirror symmetry and the Geometric Langlands program can also be thought of as matching the larger categories of B and A branes in a speciﬁc complex structure “K”. The sub-categories of BBB and BAA branes, though, have useful extra structures and occur most naturally in our setup.
- §C The category of BBB branes / p.49（`工程文件/work/pages/p050.txt:L29-L29`）
  > A BBB brane is a B-brane in each complex structure.

> 说明：据原书 §1.1.2（p.4）、§1.1.3 脚注 1（p.4）与 §C（p.49）重写；术语按工程 glossary.tsv（BBB 膜、超全纯、twistor 球、Hitchin 模空间）。
