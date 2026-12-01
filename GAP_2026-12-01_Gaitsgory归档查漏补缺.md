# 查漏补缺：Gaitsgory 归档 19 篇 vs 数译仓库

> 日期：2026-12-01 ｜ 对象：`C:\Users\admin\Desktop\Gaitsgory_QuantumLanglandsCorrespondence.zip`（19 个 PDF）
> 口径：以本仓 `08_source_code/`（成品目录）与 `03_translations_meta/_PDF清单.tsv` 为"已在库"的判据；按 arXiv 号与标题双重核对。

## 一、结论先行

1. 19 个 PDF 里，**只有 2 篇已在库**：`Ind-coherent sheaves`（arXiv:1105.4857 → `SY08-05` 归纳凝聚层，124 页原文 / 141 页成品）与 `Crystals and D-modules`（arXiv:1111.2087 → `SY02-12` 晶体与 D-模，65 页）。
2. 另外 17 篇全部缺失。其中有 1 组重复文件（`Gaitsgory_IndCoherentSheaves_arXiv1105.4857.pdf` 与 `..._text.pdf` 同一篇，文字版/扫描版），实际是 **17 篇不同文献**。
3. 按"对几何朗兰兹体系的支撑度"排序，最该补的是**两组**：
   - **小文章组**（各 7–20 页，都是纲领/桥梁，性价比最高）：`Quantum Langlands Correspondence`（11 页，**本次已译，见 `SY02-71`**）、`From geometric to function-theoretic Langlands`（15 页）、`Notes on factorizable sheaves`（20 页）、`A generalized vanishing conjecture`（7 页）。
   - **技术主干组**（70–125 页，长、难，但整个 `Bun_G`/归纳概形/层论机器都架在上面）：`Sheaves of categories and 1-affineness`（98 页）、`Functors given by kernels…`（74 页）、`DG indschemes`（115 页）。
4. 已按此排序译出第一顺位的那一篇：`Quantum Langlands Correspondence` → **`SY02-71`《量子朗兰兹对应》**（11 页 → 19 页，含导读、译者说明、6 处校勘）。

## 二、全表（19 个文件）

“档”= 建议优先级：**A** 强烈建议补（纲领/短而关键）、**B** 技术主干（长，需排期）、**C** 大论文（单篇独立价值高，但工程量大）、**D** 教学讲义/短笔记（可缓）。

| # | 文件 | 页 | 是什么 | 库内 | 档 |
|---|---|---|---|---|---|
| 1 | `Gaitsgory_QuantumLanglandsCorrespondence` | 11 | **量子朗兰兹对应**：局部/整体 QGL 的猜想清单，2-函子 $\Psi^{c,-1/c}_{G\to\check G}$ 的公理化，$c=0,\infty$ 两个极限 | **本次译出 → SY02-71** | A |
| 2 | `Gaitsgory_FromGeometricToFunctionTheoreticLanglands_Shtukas` | 15 | **从几何朗兰兹到函数域朗兰兹（或：如何发明 shtukas）**：取 Frobenius 的迹把几何侧范畴化到函数侧，"自守函数空间 = 自守层范畴上 Frobenius 的迹" | 缺 | A |
| 3 | `Gaitsgory_NotesOnFactorizableSheaves` | 20 | **可因子化层笔记**：从 Hopf 代数到可因子化层，配置空间 $X_\lambda$；是 [BFS] 的导读，而 [BFS] 正是 QLC 里 $c$ 无理时两边的公共值 | 缺 | A |
| 4 | `Gaitsgory_GeneralizedVanishingConjecture` | 7 | **广义消失猜想**：2010-07-29 Arinkin–Drinfeld–Gaitsgory–Kazhdan 谈话产物，$\mathrm{Rep}(\check G)^{[\mathrm{Ran}]}\to\mathrm{QCoh}(\mathrm{LocSys}_{\check G})$ 的导出局部化 | 缺 | A |
| 5 | `Gaitsgory_SheavesOfCategoriesAnd1Affineness` | 98 | **范畴层与 1-仿射性**：定义 prestack 的 1-仿射性并证明一批 prestack（含 $\mathrm{Bun}_G$ 类对象）具有该性质；`QCoh` 的 monoidal 结构的理论地基 | 缺 | B |
| 6 | `Gaitsgory_FunctorsGivenByKernelsAdjunctionDuality` | 74 | **由核给出的函子、伴随与对偶**：D-模层上连续函子 ↔ 核，并给出伴随/对偶的判据；整套"函子即核"的机器 | 缺 | B |
| 7 | `GaitsgoryRozenblyum_DGIndschemes` | 115 | **DG 归纳概形**：$\mathrm{Gr}_G$、$\mathrm{Bun}_G$、ja 各种 mapping stack 的严格基础（本仓 `SY08-05` 归纳凝聚层的姊妹篇） | 缺 | B |
| 8 | `DrinfeldGaitsgory_FinitenessQuestionsAlgebraicStacks` | 124 | **代数叠的有限性问题**（Drinfeld–Gaitsgory）：$\mathrm{Bun}_G$ 上凝聚层的有限性/紧生成性 | 缺 | B |
| 9 | `Gaitsgory_AtiyahBottFormulaModuliOfBundles` | 126 | **$\mathrm{Bun}_G$ 上同调的 Atiyah–Bott 公式**：Ran 空间、同调乘积公式、非阿贝尔 Poincaré 对偶；几何朗兰兹里"计数特征层"的坐标版本 | 缺 | C |
| 10 | `Gaitsgory_AsymptoticsOfGeometricWhittakerCoefficients` | 82 | **几何 Whittaker 系数的渐近**（Arinkin–Gaitsgory, 2015-03-16）：QLC 里 `[Ga]` 扭化 Whittaker 模型的延伸，与猜想 6.2 的"Whittaker 系数 → tautological 凝聚层"直接相关 | 缺 | C |
| 11 | `Gaitsgory_WhatActsOnGeometricEisensteinSeries` | 51 | **什么作用于几何 Eisenstein 级数**：描述 $\mathrm{Hom}(\mathrm{Eis}_!(\mathcal F_1),\mathrm{Eis}_!(\mathcal F_2))$，$\Phi=\mathrm{CT}^*\circ\mathrm{Eis}_!$ 作为 $\mathcal D(\mathrm{Bun}_T)$ 上的 monad | 缺 | C |
| 12 | `Gaitsgory_LocalizationLongIntertwiningAffineKacMoody` | 46 | **局部化与长交织算子**（Arkhipov–Gaitsgory）：仿射 Kac–Moody 的局部化、长交织算子；`KL` 范畴的原型文献 | 缺 | C |
| 13 | `GaitsgoryRozenblyum_CrystalsAndDmodules` | 65 | 晶体与 D-模 | **已有：SY02-12** | — |
| 14 | `Gaitsgory_IndCoherentSheaves_arXiv1105.4857` | 124 | 归纳凝聚层（文字版 A） | **已有：SY08-05** | — |
| 15 | `Gaitsgory_IndCoherentSheaves_text` | 124 | 同上（文字版 B，重复） | 重复 | — |
| 16 | `Gaitsgory_GeneralitiesOnDGcategories` | 17 | **DG 范畴的一般性**（"Notes on GL" 讲义） | 缺 | D |
| 17 | `Gaitsgory_QuasiCoherentSheavesOnStacks` | 21 | **叠上的拟凝聚层**（讲义） | 缺 | D |
| 18 | `Gaitsgory_Stacks` | 23 | **叠**（讲义） | 缺 | D |
| 19 | `Rozenblyum_FilteredColimitsOfCategories` | 2 | **范畴的滤过余极限**（2 页技术笔记） | 缺 | D |

## 三、为什么这样排

1. **A 档的共同点：短、且是"路标"。** 它们不铺机器，只把"我们要什么"写死。一篇 11 页的 QLC 笔记能让人在半天内知道整个量子朗兰兹纲领的形状；`From geometric to function-theoretic Langlands` 用 15 页把"几何 ↔ 函数域"的翻译原则讲透（对读本仓 `SY02-57` 的物理侧与 `SY02-70` 的消失猜想尤其好用）；`Notes on factorizable sheaves` 是 [BFS] 的中文导读，而 [BFS] 在 QLC 里扮演"$c$ 无理时两边的公共值"这一角色，没有它那一段只能空着；`A generalized vanishing conjecture` 只有 7 页，却是"导出局部化"这条线的标准入口。
2. **B 档是机器，不是结论。** `1-affineness`、`kernels/adjunction/duality`、`DG indschemes` 三篇合起来就是"在 $\mathrm{Bun}_G$、$\mathrm{Gr}_G$ 上说范畴话"的语法。它们长、术语密、翻译成本高，但只要以后要碰 $D^c(\mathrm{Bun}_G)$-mod 的函子性（QLC 的 §4 整节），就绕不开。
3. **C 档是独立大论文**，各自有独立的读者群（Eisenstein 级数、Whittaker 系数渐近、Atiyah–Bott 公式、长交织算子）。单篇价值不低，但一篇 80–130 页的译注本是一个独立工程，需要单独排期；其中 `Asymptotics of geometric Whittaker coefficients` 与 QLC 的关联最紧（都是 Whittaker 一侧），若要顺着 QLC 往下读，应提到 C 档之首。
4. **D 档是讲义/技术笔记**，页数少但内容是"别的论文的前置知识"，已在 `SY08-05`、`SY02-27` 等工程里以别的形式覆盖大半，可缓。

## 四、与库内既有编号的区分（避免误判为"已有"）

| 容易混淆的篇目 | 库内实际是什么 | 与本归档的关系 |
|---|---|---|
| 消失猜想 | `SY02-70`《几何朗兰兹对应的消失猜想》= arXiv:math/0204081，60 页 | **不是**本归档第 4 项那个 7 页的 `A generalized vanishing conjecture`（2010 年谈话笔记）；两篇都要有 |
| 量子几何朗兰兹 | `SY02-57` = Kapustin, arXiv:0811.3264，物理侧 | **不是**本归档第 1 项 Gaitsgory 的 QLC 笔记；两篇题目几乎同名，正好互为姊妹篇 |
| 无穷范畴 | `SY02-27` = 陈麟课程讲义 | **不是** `Generalities on DG categories`（Gaitsgory 的"Notes on GL"） |
| 局部几何朗兰兹 | `SY02-35` = Gaitsgory–Raskin, arXiv:2405.03599 | 该篇综述与本归档的 `Sheaves of categories`、`Functors given by kernels` 有大量技术重叠，可先读 `SY02-35` 判断要不要补这两篇 |
| 归纳凝聚层 | `SY08-05` = 本归档第 14/15 项 | 已在库，无需重复 |

## 五、建议的下一步

1. **先补 A 档剩下的三篇**（15 + 20 + 7 = 42 页），一个批次做完，正好把"量子/几何/函数域"三侧的路标补齐，与已完成的 `SY02-71` 组成一个完整的"纲领层"。
2. **再补 B 档的 `Sheaves of categories and 1-affineness`**（98 页）。它是 `SY08-05` 的天然续篇（归纳凝聚层讲"什么是层"，1-仿射性讲"什么时候层范畴由整体截面决定"），且 `SY02-35` 已经用中文铺过一遍相关概念，读者已有落脚点。
3. **C 档里优先 `Asymptotics of geometric Whittaker coefficients`**，理由见上（与 QLC 直接衔接）；`Atiyah–Bott` 与 `What acts on Eisenstein` 可按读者需求另排。
4. **D 档暂时不译**，等 `SY02-27`（无穷范畴讲义）扩充到 DG 层时再一并处理，避免同一套基础讲义重复劳动。

## 六、本次实际产出

- 新增工程 `08_source_code/SY02-71_量子朗兰兹对应（Gaitsgory）/`，成品 `deliverable/SY02-71_量子朗兰兹对应_译注本.pdf`（19 页）。
- `03_translations_meta/_PDF清单.tsv` 增补 `SY02-71` 一行。
- 本报告：`GAP_2026-12-01_Gaitsgory归档查漏补缺.md`。
