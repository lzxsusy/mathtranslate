# 不可希格斯化簇（NHC）

- **id**：`sy0363/concept/non-higgsable-cluster`
- **类型**：concept
- **节**：§2
- **问题**：什么曲线构型在最大希格斯相下仍强制携带规范代数，能携带哪些代数？

> NHC 是最大希格斯化后仍不能被希格斯掉的规范代数所支撑的曲线构型，由刚性 −n 曲线经 −1 曲线粘成树。

## 定义

在最大希格斯化相（激活所有可能的超多重态真空期望值）中，仍不能被希格斯掉的规范代数所支撑的曲线构型，称为不可希格斯化簇（non-Higgsable cluster，NHC）。此时非阿贝尔规范对称性只能由刚性曲线支撑：曲线是 $\mathbb{P}^{1}$，自交数为 $-n<0$，局部几何为 $\mathcal{O}(-n)\to\mathbb{P}^{1}$；这些簇只与自交数为 $-1$ 的曲线相交。单曲线 NHC 的规范代数完全由 $n$ 决定；多曲线 NHC 只有 $3,2$、$3,2,2$、$2,3,2$ 三种。

**记号**：$n$：曲线自交数的绝对值（构型串中的数字）；$\mathfrak{g}_{\Sigma}$：曲线 $\Sigma$ 上的规范代数；$\mathfrak{h}_{0}$：$3,2,2$ 中不承载代数的中间曲线的 Kodaira 型 $(\operatorname{ord}f,\operatorname{ord}g)=(1,1)$。

## 关键点

- 单曲线表 (2.3)：$n=3,4,5,6,7,8,12$ 分别给 $\mathfrak{su}(3),\mathfrak{so}(8),\mathfrak{f}_{4},\mathfrak{e}_{6},\mathfrak{e}_{7},\mathfrak{e}_{7},\mathfrak{e}_{8}$；$n=1,2$ 没有规范对称性（p.6）。
- 多曲线表 (2.5) 只有 $3,2$（$\mathfrak{g}_{2}\oplus\mathfrak{su}(2)$）、$3,2,2$（$\mathfrak{g}_{2}\oplus\mathfrak{sp}(1)$）、$2,3,2$（$\mathfrak{su}(2)\oplus\mathfrak{so}(7)\oplus\mathfrak{su}(2)$）三种（p.7）。
- $n=9,10,11$ 仍是 $\mathfrak{e}_{8}$，但带小瞬子：$g_{3}(z^{\prime})$ 的零点标出瞬子位置，吹胀这些零点得到一条 $-12$ 曲线加 $12-n$ 条 $-1$ 曲线（p.6）。
- 用 $-1$ 曲线粘两个 NHC 时要求 $\mathfrak{g}_{(1)}\oplus\mathfrak{g}_{(2)}\subset\mathfrak{e}_{8}$；例如 $-6$ 曲线可接带 $\mathfrak{su}(3)$ 的 $-3$，但不能接带 $\mathfrak{g}_{2}$ 的 $-3$（p.7）。
- $3,2,2$ 中间的 $-2$ 曲线也承载规范代数 $\mathfrak{sp}(1)$，因此“自交数 $-2$ 的曲线一定没有规范代数”是错的（p.7）。

## 公式

```latex
n=3,4,5,6,7,8,12\ \longmapsto\ \mathfrak{su}(3),\mathfrak{so}(8),\mathfrak{f}_{4},\mathfrak{e}_{6},\mathfrak{e}_{7},\mathfrak{e}_{7},\mathfrak{e}_{8}
y^{2}=x^{3}+g_{3}(z^{\prime})z^{5}
\mathfrak{g}_{(1)}\oplus\mathfrak{g}_{(2)}\subset\mathfrak{e}_{8}
```

## 常见错误

- “不可希格斯化”指不能通过希格斯机制消去，不是“非希格斯”；该项目前尚无外部中译依据（BRIEF §4 只列英文），Lead 冻结前按《工程文件/术语表.md》用“不可希格斯化簇”（疑点清单 C1/F9）。
- 不要以为只有 $n\ge3$ 的曲线才有规范代数：$3,2,2$ 中间的 $-2$ 曲线带 $\mathfrak{sp}(1)$，它之所以带代数，是因为邻线已有奇异纤维并把奇异性施加过来（p.7）。
- $n=7$ 与 $n=8$ 都给 $\mathfrak{e}_{7}$，但 $n=7$ 还带半个 $\mathbf{56}$；只记“都給 e7”会丢掉这条区别（(2.3)，p.6）。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §2 来自 F-理论的 6D 理论（NHC 定义）（印刷页 5；PDF 页 6）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_02.tex:25-25`
  - 引文：Such configurations of curves can be decomposed into a set of “non-Higgsable clusters” which only intersect curves with self-intersection −1.
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §2（单曲线表与消失阶）（印刷页 6；PDF 页 7）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_02.tex:31-40`
  - 引文：When n > 2, there is a gauge symmetry, and the minimal order of vanishing of f, g and ∆ along Σ is dictated by n.
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §2（多曲线表与 sp(1)）（印刷页 7；PDF 页 8）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_02.tex:49-59`
  - 引文：We label the symmetry algebra for the middle −2 curve as sp(1) rather than su(2) because it arises in a different way in F-theory.

加工说明：据底本 §2 重写；表 (2.3)(2.5) 逐行对照 PDF p.7–8，中文定名状态见《工程文件/术语表.md》。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。
