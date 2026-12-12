# 粘合条件 g₁⊕g₂⊂e₈

- **id**：`sy0363/concept/gluing-condition`
- **类型**：concept
- **节**：§2
- **问题**：为什么两个 NHC 不能任意粘在一起，粘合条件的数学形式是什么？

> 用 −1 曲线粘两个 NHC 时，最大希格斯相下的相容条件是两条曲线上的规范代数直和嵌入 e₈。

## 定义

设 $\mathcal{C}_{(1)}$、$\mathcal{C}_{(2)}$ 是两个不可希格斯化簇，引入一条 $-1$ 曲线同时与 $\mathcal{C}_{(1)}$ 中的曲线 $\Sigma_{(1)}$、$\mathcal{C}_{(2)}$ 中的曲线 $\Sigma_{(2)}$ 相交，得到 $\mathcal{C}_{\text{new}}=(\mathcal{C}_{(1)},1,\mathcal{C}_{(2)})$（式 (2.6)）。在最大希格斯相下，相容性要求两条曲线上的规范代数满足 $\mathfrak{g}_{(1)}\oplus\mathfrak{g}_{(2)}\subset\mathfrak{e}_{8}$；附录 C 通过枚举 $-1$ 曲线能接哪些 Kodaira 型来逐案验证。

**记号**：$\mathcal{C}_{(1)},\mathcal{C}_{(2)}$：待粘合的簇；$1$：粘合用的 $-1$ 曲线；$\mathfrak{g}_{(1)},\mathfrak{g}_{(2)}$：两条被粘曲线上的规范代数。

## 关键点

- $-1$ 曲线接 0 条或 1 条曲线时条件自动满足；接 2 条时相当于判别式轨迹的两支相撞，需要重新分析（p.39）。
- 由于整族曲线必须同时可收缩，每条 $-1$ 曲线至多接两条曲线，且交数都是 1（p.39）。
- 每个 NHC 曲线的规范代数都是 $\mathfrak{e}_{8}$ 的子代数，因此单侧总能嵌入 $\mathfrak{e}_{8}$（p.39）。
- 例：$-6$ 曲线可接带 $\mathfrak{su}(3)$ 的 $-3$，但不能接带 $\mathfrak{g}_{2}$ 的 $-3$，因为 $\mathfrak{e}_{6}\oplus\mathfrak{g}_{2}\not\subset\mathfrak{e}_{8}$；改接 $-5$ 才行，因为 $\mathfrak{f}_{4}\oplus\mathfrak{g}_{2}\subset\mathfrak{e}_{8}$（p.7）。

## 公式

```latex
\mathcal{C}_{\text{new}}=(\mathcal{C}_{(1)},1,\mathcal{C}_{(2)})
\mathfrak{g}_{(1)}\oplus\mathfrak{g}_{(2)}\subset\mathfrak{e}_{8}
\mathfrak{f}_{4}\oplus\mathfrak{g}_{2}\subset\mathfrak{e}_{8},\qquad \mathfrak{e}_{6}\oplus\mathfrak{g}_{2}\not\subset\mathfrak{e}_{8}
```

## 常见错误

- 该条件只对最大希格斯相（极小 Kodaira 型）成立；超过极小奇异型后要换成“嵌入某个父代数”，例如 $\mathfrak{so}(m)\oplus\mathfrak{so}(n)\subset\mathfrak{so}(m+n)$（p.30）。
- 不能凭“都是例外群”猜包含关系：$\mathfrak{f}_{4}\oplus\mathfrak{f}_{4}\not\subset\mathfrak{e}_{8}$，而 $\mathfrak{f}_{4}\oplus\mathfrak{g}_{2}\subset\mathfrak{e}_{8}$；§4 的排除论证正靠这类逐条判定（p.20；疑点清单 B4）。
- $\mathfrak{sp}(1)$ 与 $\mathfrak{su}(2)$ 是同一个代数但两种 F-理论实现，粘合表里分开列；混用会导致 Kodaira 型对不上（附录 C，p.40；疑点清单 B1）。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §2（粘合构造与条件）（印刷页 7；PDF 页 8）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_02.tex:61-67`
  - 引文：Algebraically, this requires the combined gauge algebra g(1) ⊕g(2) ⊂e8 (as we verify in Appendix C).
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） 附录 C 最大希格斯化情形下的粘合条件（印刷页 39；PDF 页 40）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_12.tex:1-19`
  - 引文：The “gluing condition” which we would like to verify states that the direct sum of the Lie algebras gΣj must be a subalgebra of e8.

加工说明：据底本 §2 与附录 C 重写；(2.6) 与 (C.1) 对照 PDF p.8、p.40–41，包含关系取疑点清单 B4 的复核。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。
