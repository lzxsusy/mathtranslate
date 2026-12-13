# SY02-150 BRIEF — 约化群的受限 chtoucas 与局部 Langlands 参数化

## 0. 认领

| 项 | 值 |
|---|---|
| 队列 | `_meta/拉夫格文献翻译队列_2026-12.tsv` 第 05 行（计划日 2026-12-16） |
| 工程号 | **SY02-150**（SY02-139 已被既有工程占用；按最大号+1 取号） |
| 认领时间 | 2026-12-13 14:05 |
| 选目理由 | 局部侧关键一步（Genestier–V. Lafforgue）；47 页法文；有 LaTeX 电子源（tar 包内 `cht-restreints-coho7.tex`） |

## 1. 底本

- 作者：Alain Genestier、Vincent Lafforgue；献给 Gérard Laumon。
- 题名：*Chtoucas restreints pour les groupes réductifs et paramétrisation de Langlands locale*
- 出处：arXiv:1709.00978，47 页**法文**；LaTeX 电子源为 tar 包单文件（UTF-8）。
- 结构：9 节 + 3 小节（§1 陈述与 Bernstein 中心；§2 受限 chtoucas；§3 邻近链构造；§4 Drinfeld 引理局部变体；§5 上同调对应图表；§6 prop-mfz 证明完成；§7 γ-因子（7.1 公理/7.2 唯一性/7.3 存在性）；§8 带作用的结果加强；§9 非分裂群）。
- 权利：arXiv 预印本；译文 `rewritten`，底本 L4 禁入。

## 2. 分块

13 块（`work/chunks.json`），5.8–14.6K 字符，块界在段首/环境起点。**法文直译中文，不经英文。**

## 3. 翻译决定

1. 术语沿用 148 号（chtouca 保留、coalescence 合并/fusion 融合、巡游算子、造腿/灭腿算子），并加法文专项 15 条（等特征局部域、一致化元、剩余域、Bernstein 中心、邻近链、上同调对应、γ-因子、非分裂群、torseur 主丛、champ 叠、quotient grossier 粗商等）。
2. 人名不音译；法文长句按中文语序重写；`de/des/les` 不逐词对应。
3. 编号：定理类环境共用 `[section]` 计数；公式 `\numberwithin{equation}{section}`。
4. 文献表不译（`源码/refs.tex`）。
5. 图：`xymatrix` 与 `CD` 照抄。
6. 译注：只做桥梁与原文歧义，每条带「来源：原文 §x，p.xx」；每块 ≤4 条。
7. 页锚：每段 `\ysrc{PDF 页}`（1–47）。

## 4. 状态

- [x] 认领、取号、底本、13 块切分、13 张契约、术语表、TeX 骨架（法文源已试编译通过）
- [x] S1 十三块翻译（两波并行 + 引言补译）
- [x] S2 装配（xelatex ×3：0 error / 0 Overfull / 0 Underfull / 0 Missing / 0 undefined；成品 45 页）
- [x] S3 验收（A/B 双验收：结构/抽样通过；propre→紧合、B-03 注释注等已裁定）
- [x] 资料卡五件套 + `datasets/sy02150/` 24 张 JSON 卡（quote 46/46、card_spec 0 错）
- [x] 登记（RELEASE_REGISTER / 03_translations_meta / 队列 05）
