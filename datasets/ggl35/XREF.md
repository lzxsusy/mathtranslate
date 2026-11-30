# 第 35 篇 · 外部核对底稿（xref）

- arXiv: `math/0508382`　抓取时间：2026-11-30T21:00:17
- 本文件是**机器抓的数据**，不是结论。下面每一栏都要人去核，并把核过的写进
  `notes.md` 的「## 核对与勘误」节；判为原文笔误的写进 `errata.tsv`。

## 1. arXiv 版本史（有 v2/v3 就要逐条核修版差异）

- 版本数：**3**　初版 2005-08-20　最后更新 2006-07-11
- 版本：v1 Sat, 20 Aug 2005；v2 Fri, 18 Nov 2005；v3 Tue, 11 Jul 2006
  > 本篇有多个版本。**先 diff 各版正文**再判定笔误——作者修版常常正是替我们改掉了一处错。
- 标题：Local geometric Langlands correspondence and affine Kac-Moody algebras
- 作者：Edward Frenkel, Dennis Gaitsgory
- 分类：math.RT
- comment：156 pages

**摘要原文**（正文与摘要的数值/符号若冲突，必有一处错）：

> By a local geometric Langlands correspondence for a complex reductive group G we understand a construction which assigns to a local system on the punctured disc for the Langlands dual group of G, a category equipped with an action of the formal loop group G((t)). We propose a conjectural description of these categories as categories of representations of the corresponding affine Kac-Moody algebra of critical level, and, in some cases, as categories of D-modules on the ind-schemes G((t))/K. We describe in detail these categories and interrelations between them and provide supporting evidence for our conjectures. In particular, we prove that a certain quotient category of representations of critical level is equivalent to the category of quasicoherent sheaves on a thickening of the scheme of nilpotent opers associated to the Langlands dual group.

## 2. 引文概况

- INSPIRE recid 691149　被引 **19** 次　参考文献 0 条

**库内这几篇引用了本篇**（复述同一结论时的写法＝第三方校验）：

- [17] 准拓扑规范 sigma 模型、几何朗兰兹纲领与纽结　`1111.0691`
- [20] 拓扑场论、高阶范畴及其应用　`1004.2307`
- [06] 镜像对称、Hitchin 方程与朗兰兹对偶　`0802.0999`

最近的被引（挑与本文最相关的 2–3 篇复述去看）：

- An analytic version of the Langlands correspondence for complex curves　`1908.09677`
- Quantum Langlands dualities of boundary conditions, D-modules, and conformal blocks　`1805.00203`
- Quasi-Topological Gauged Sigma Models, The Geometric Langlands Program, And Knots　`1111.0691`
- Langlands duality for representations of quantum groups　`—`
- Topological Field Theory, Higher Categories, and Their Applications　`1004.2307`
- Boundary Conformal Field Theory Analysis of the H$^{+}_{3}$ Model　`—`
- Gauging Spacetime Symmetries On The Worldsheet And The Geometric Langlands Program. II　`0804.0804`
- Mirror Symmetry, Hitchin's Equations, And Langlands Duality　`0802.0999`

## 3. 库内可直接对照的篇目（已全译或已有卡，优先拿它们的措辞来校）

| 序 | 中文题名 | 可核什么 |
|---|---|---|
| 01 | 电磁对偶与几何朗兰兹纲领（67 张卡 `datasets/kw06`） | 扭化参数 t、S-对偶、brane 词典 |
| 02 | 规范理论、分歧与几何朗兰兹纲领（中译 SY02-06） | 分歧、wild ramification、算子 |
| 06 | 镜像对称、Hitchin 方程与朗兰兹对偶（SY05-25） | Hitchin 模空间、A/B-膜词典 |
| 11 | 量子力学路径积分的新视角（SY03-01） | 量子化、路径积分定义 |
| 16 | 几何内窥与镜像对称（SY01-07） | 内窥、Langlands 对偶群 |
| 23 | 四维规范场论中的纽结不变量（SY05-01） | 四维 N=4、边界条件 |
| 28 | Hitchin 可积系统的量子化与 Hecke 特征层（`datasets/bdh`） | D-模、量子化、特征层 |
| 36 | 朗兰兹纲领与共形场论讲义（SY03-21） | 整体图景、术语定名 |

## 4. 外部校正动作清单（本栏必须逐条回填）

| # | 核什么 | 怎么核 | 结论 |
|---|---|---|---|
| 1 | 主定理的陈述与符号 | 摘要 + 被引论文的复述 + 库内互引篇 | |
| 2 | 关键公式的系数/符号/指数 | 至少另 2 处独立出处（库内卡、nLab、另一篇 arXiv） | |
| 3 | 命题编号与交叉引用 | 正文内引用处是否指向正确条目 | |
| 4 | 数值/维数一致性 | 两边算一遍（如 dim、rank、指数） | |
| 5 | 记号与前后定义 | 同一符号在 §1 与 §5 是否同义 | |

可用外部检索：arXiv abs 页、nLab（`ncatlab.org/nlab/show/…`）、
作者后续论文、库内 46 篇、`datasets/*` 既有卡片。每条结论都要写下**出处定位**
（页/式号/§）。

