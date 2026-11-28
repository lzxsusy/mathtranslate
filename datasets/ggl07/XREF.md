# 第 07 篇 · 外部核对底稿（xref）

- arXiv: `0902.0948`　抓取时间：2026-11-28T21:00:33
- 本文件是**机器抓的数据**，不是结论。下面每一栏都要人去核，并把核过的写进
  `notes.md` 的「## 核对与勘误」节；判为原文笔误的写进 `errata.tsv`。

## 1. arXiv 版本史（有 v2/v3 就要逐条核修版差异）

- 版本数：**2**　初版 2009-02-05　最后更新 2009-06-06
- 版本：v1 Thu, 5 Feb 2009；v2 Sat, 6 Jun 2009
  > 本篇有多个版本。**先 diff 各版正文**再判定笔误——作者修版常常正是替我们改掉了一处错。
- 标题：Branes, Instantons, And Taub-NUT Spaces
- 作者：Edward Witten
- 分类：hep-th
- comment：63 pp
- journal-ref：JHEP 0906:067,2009（期刊版可能已修正笔误，值得对照）

**摘要原文**（正文与摘要的数值/符号若冲突，必有一处错）：

> ALE and Taub-NUT (or ALF) hyper-Kahler four-manifolds can be naturally constructed as hyper-Kahler quotients. In the ALE case, this construction has long been understood in terms of D-branes; here we give a D-brane derivation in the Taub-NUT case. Likewise, instantons on ALE spaces and on Taub-NUT spaces have ADHM-like constructions related to hyper-Kahler quotients. Here we refine the analysis in the Taub-NUT case by making use of a D-brane probe, and give an application to M-theory.

## 2. 引文概况

- INSPIRE recid 812614　被引 **99** 次　参考文献 0 条

最近的被引（挑与本文最相关的 2–3 篇复述去看）：

- Flat space limits of symmetric Taub-NUT instantons　`2608.16487`
- Algorithmic Dualization of Unitary Circular Quivers　`2607.01327`
- A class of half-BPS boundary conditions for $A_{K-1}$ circular quivers　`2606.03339`
- Gauging global symmetries with magnetic quivers　`—`
- A few comments on (hyper)kähler geometry　`2511.11786`
- M5 branes on ADE singularities: BPS spectrum and partition functions　`2510.19682`
- Non-invertible symmetries of two-dimensional non-linear sigma models　`2503.20865`
- Symmetries beyond branes: geometric engineering and isometries　`2503.19022`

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

