# kap10 · 页码地图（印刷页 → 卡片）

由 `tools/gen_map.py` 从卡片 `sources[].pages` 生成；印刷页即底本页眉，
本集 `pdf_pages = pages`（底本 PDF 的第 1 页就是印刷页 1，无封面偏移）。
同一张卡可覆盖多页，表中取最小页。

## §1 引言（pp.1–3）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.1 | `kap10/concept/geometric-langlands-program` 几何 Langlands 纲领 | concept |
| p.2 | `kap10/concept/atiyah-axioms` Atiyah 公理与 n 维 TFT 的函子式定义 | concept |

## §2.1 二维中的扩展 TFT（pp.3–5）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.3 | `kap10/concept/brane-category-2d` 二维 TFT 的膜范畴 | concept |
| p.4 | `kap10/concept/boundary-changing-point-operator` 变界点算子与向量空间 $V_{AB}$ | concept |
| p.4 | `kap10/deriv/half-plane-to-brane-category` 从半平面到膜范畴：为什么边界条件构成范畴 | derivation |
| p.5 | `kap10/concept/fusion-product` 融合积（fusion product） | concept |

## §2.2 三维中的扩展 TFT（pp.5–9）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.5 | `kap10/concept/extended-tft` 扩展拓扑场论（extended TFT） | concept |
| p.6 | `kap10/concept/two-category-of-boundary-conditions` 三维 TFT 的边界条件 2-范畴 | concept |
| p.7 | `kap10/concept/boundary-changing-line-operator` 变界线算子与其范畴 $\mathcal{W}_{XY}$ | concept |
| p.8 | `kap10/concept/pentagon-identity` 五边形恒等式与融合积的结合性 | concept |
| p.8 | `kap10/deriv/line-operator-to-2category` 从变界线算子到 2-范畴：五边形与融合 | derivation |

## §2.3 $n$ 维中的扩展 TFT（pp.9–10）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.9 | `kap10/concept/defect` 缺陷（defect）与 $k$ 维缺陷 | concept |
| p.9 | `kap10/concept/kaluza-klein-reduction` Kaluza–Klein 约化 | concept |
| p.10 | `kap10/concept/monoidal-k-category` 幺半 / 编织幺半 / 对称幺半 $k$-范畴 | concept |
| p.10 | `kap10/deriv/defect-dimension-to-k-category` 从缺陷融合到幺半 $k$-范畴结构 | derivation |

## §3.1 定义与基本性质（pp.10–13）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.11 | `kap10/concept/rozansky-witten-model` Rozansky–Witten 模型 | concept |
| p.12 | `kap10/concept/coherent-sheaves-derived-category` 凝聚层的导出范畴与 B-模型 | concept |
| p.12 | `kap10/concept/complex-lagrangian-brane` 复 Lagrange 子流形作为边界条件 | concept |
| p.12 | `kap10/concept/two-periodic-derived-category` 2-周期导出范畴 $D_{\Z_2}(\Coh(X))$ | concept |
| p.13 | `kap10/concept/matrix-factorization` 矩阵分解与道格拉斯范畴 | concept |
| p.13 | `kap10/deriv/lagrangian-intersection-to-matrix-factorization` 从复 Lagrange 子流形交点得到矩阵分解范畴 | derivation |

## §3.2 凝聚层导出范畴的幺半形变（pp.13–16）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.14 | `kap10/concept/maurer-cartan-equation` Maurer–Cartan 型方程 (3) 与形变参数 $\beta$ | concept |
| p.14 | `kap10/concept/monoidal-deformations-conjecture` 幺半形变猜想（§3.2） | concept |
| p.15 | `kap10/deriv/maurer-cartan-to-monoidal-deformation` 从 Maurer–Cartan 解到幺半形变：猜想的机制 | derivation |

## §4.1 电磁对偶与拓扑规范理论（pp.16–17）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.16 | `kap10/concept/four-dimensional-topological-gauge-theory` 四维拓扑规范理论 | concept |
| p.16 | `kap10/concept/montonen-olive-duality` Montonen–Olive 对偶 | concept |

## §4.2 从拓扑规范理论到几何 Langlands 对偶（pp.17–18）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.17 | `kap10/concept/fukaya-floer-category` Fukaya–Floer 范畴与 A-模型一侧 | concept |
| p.17 | `kap10/concept/geometric-langlands-twist-family` GL-扭化族 $\mathcal{F}(G,t,C)$ | concept |
| p.17 | `kap10/concept/mo-implies-geometric-langlands` 由 Montonen–Olive 对偶推出几何 Langlands 对偶 | concept |
| p.18 | `kap10/deriv/montonen-olive-parameter-map` Montonen–Olive 对偶如何作用在扭化参数上 | derivation |

## §5 开放问题（pp.18–20）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.19 | `kap10/concept/infinity-n-category` $\infty$-范畴与扩展 TFT 的严格化 | concept |
| p.19 | `kap10/concept/rigid-braided-monoidal-2category` 刚性编织幺半 2-范畴 $\mathcal{F}(G,t,S^1)$ | concept |
| p.19 | `kap10/concept/three-categories-gl` 几何 Langlands 对偶的 3-范畴陈述 | concept |
| p.20 | `kap10/deriv/three-categories-gl-derivation` 四构件重构：从 3-范畴等价推出曲面上的对偶 | derivation |
