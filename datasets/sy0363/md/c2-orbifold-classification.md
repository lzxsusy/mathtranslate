# C²/Γ 轨形端点与 U(2) 离散子群

- **id**：`sy0363/concept/c2-orbifold-classification`
- **类型**：concept
- **节**：§3–§4
- **问题**：为什么极小 6D SCFT 的端点都是 C²/Γ 型轨形，允许的 Γ 又是哪些群？

> 吹落到不含 −1 曲线的端点后，底必形如 C²/Γ；允许的 Γ 只有 SU(2) 的 ADE 子群与 A、D 型推广。

## 定义

端点（endpoint）指反复吹落所有 $-1$ 曲线后、不再含 $-1$ 曲线的曲线构型 $\mathcal{C}_{\text{end}}$ 所对应的底 $B_{\text{end}}$。本文的主要结果是：所有端点都由 F-理论在 $B_{\text{end}}=\mathbb{C}^{2}/\Gamma$ 上给出，其中 $\Gamma$ 是 $U(2)$ 的离散子群。允许的 $\Gamma$ 有两类：$\Gamma\subset SU(2)$ 的 ADE 有限子群（给出 $(2,0)$ 理论），以及两类非循环情形——$p$ 阶循环群 $A(x_{1},\dots,x_{r})$ 与广义 D 型群 $D(y\,|\,x_{1},\dots,x_{\ell})$，二者都由 Hirzebruch–Jung 负连分数 $p/q$ 描述。

**记号**：$\mathcal{C}=x_{1}\cdots x_{r}$：一条 $\mathbb{P}^{1}$ 链，$x_{i}$ 表示自交数取负；$\omega=e^{2\pi i/p}$；$p/q$：负连分数；$D_{p+q,q}$：广义 D 型群的常用标号。

## 关键点

- $\Gamma\subset SU(2)$ 时 $\mathbb{C}^{2}/\Gamma$ 本身是 Calabi–Yau，椭圆纤维化可以平凡（$B\times T^{2}$），于是得到 $(2,0)$ 的 ADE 分类（p.9）。
- $\Gamma\not\subset SU(2)$ 时，微扰 IIB 下 $\mathbb{C}^{2}/\Gamma$ 带闭弦快子；F-理论整族仍是 Calabi–Yau 三维体，靠轴-膨胀子的位置依赖 profile 保住超对称（p.4）。
- A 型生成元为 $(z_{1},z_{2})\mapsto(\omega z_{1},\omega^{q}z_{2})$，且 $p/q=x_{1}-1/(x_{2}-\cdots-1/x_{r})$（式 (4.6)）；D 型把起点换成 $y-1$（式 (4.7)）。
- $U(2)$ 有限子群的全分类比这更大，但除 $SU(2)$ 的 ADE 子群外，只有 $A$、$D$ 两族能作为 F-理论的端点（p.14）。

## 公式

```latex
\mathcal{C}\to\cdots\to\mathcal{C}_{\text{end}},\qquad B_{\text{end}}=\mathbb{C}^{2}/\Gamma,\quad \Gamma\subset U(2)\ \text{离散}
(z_{1},z_{2})\mapsto(\omega z_{1},\omega^{q}z_{2}),\qquad \omega=e^{2\pi i/p},\qquad \frac{p}{q}=x_{1}-\frac{1}{x_{2}-\cdots\frac{1}{x_{r}}}
\frac{p}{q}=(y-1)-\frac{1}{x_{1}-\cdots\frac{1}{x_{\ell}}}\quad(\text{D 型})
```

## 常见错误

- $p/q$ 是负连分数：$24/7$ 写作 $4-1/(2-1/4)$，不能按正号 $4+1/(2+1/4)$ 读（附录 D；疑点清单 A8）。
- 左右反读构型 $x_{r}\cdots x_{1}$ 给同一轨形群的另一生成元，不是另一个几何；表 1、表 2 因此只列一个代表（p.13、p.27；疑点清单 A10）。
- “端点”不是图论意义的 endpoint，而是“吹落到没有 $-1$ 曲线”的构型；把它当成图的叶节点会误解 §4 的排除论证（p.13；疑点清单 C3）。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §4 极小模型的分类，(4.3)（印刷页 13；PDF 页 14）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_04.tex:86-91`
  - 引文：Quite surprisingly, it turns out that all the endpoints are specified by taking F-theory on a base of the form:
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §3.3 单簇与轨形，(3.6)–(3.7)（印刷页 10；PDF 页 11）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_03.tex:78-94`
  - 引文：Upon blowdown, all of these configurations define an orbifold of C2 by a discrete cyclic subgroup of U(2).
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §4 极小模型的分类（端点允许的群）（印刷页 14；PDF 页 15）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_04.tex:118-118`
  - 引文：The finite subgroups of U(2) have been classified [41–43] and our groups A(x1, ..., xr) and D(y|x1, ..., xℓ) do not exhaust the list, but in addition to the ADE subgroups of SU(2), they are the only ones which occur as endpoints in F-theory.

加工说明：据底本 §3.3、§4 重写；(4.3)–(4.7) 与 PDF p.14–15 逐行对照，负连分数读法从疑点清单 A8。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。
