# be19｜《内窥之后：迹公式、Beyond Endoscopy 与 Braverman–Kazhdan 提案》资料卡

> 底本：*On the Langlands Program: Endoscopy and Beyond*（IMS Lecture Notes Series，World Scientific 2024；2019 年 1 月新加坡国立大学 IMS 主题项目讲义集，编者 Wee Teck Gan、Dihua Jiang、Lei Zhang、Chen-Bo Zhu）。
> 本集只覆盖**第 5、6、7 讲**：Julia Gordon《轨道积分与测度的正规化》（pp. 247–314）、S. Ali Altuğ《Beyond Endoscopy 与迹公式》（pp. 315–378）、Zhiluo Luo《Braverman–Kazhdan 提案导引》（pp. 379–436）。中译选本 134 页。

本集是与 SY02-90 译注工程配套的结构化知识卡：把三讲里可长期复用的概念、推导、例子与校订整理成卡片，供后续精读、检索与（未来）形式化对照使用。**卡片正文全部为改写，不复制译本整段；`status` 一律 `dev`，未经外部人工复核。**

## 一、范围与选材

- **只做第 5–7 讲**。本书前四讲不收：Parab 的 SL(2) 不变迹公式、Kaletha 的稳定迹公式（96 页）、Atobe 的 Mœglin A-包与 p-进 ABV 包，分别与既有的 SY02-82（Clay 4 第 1/8 章）、SY08-06（Arthur《内窥分类》）重叠或属局部表示论专门化，与仓库「迹公式 → 志村簇 → 自守表示/内窥」主线关系较弱。
- 第 5–7 讲恰好构成「测度正规化 → BE 迹公式 → BK 提案」的闭环，补上 `04_playbook/21` 指出的「LL-G01 §11 Beyond Endoscopy」缺口，并与几何 Langlands 主线（Frenkel–Witten、Ngô）相接。
- **权利**：底本受版权保护。本集只存**改写卡**与**校订记录**（`rights: rewritten`），每张卡引用一条短句用于定位。

## 二、页锚口径

- **印刷页 = PDF 页 − 13**（PDF 260 = 印刷 247；PDF 449 = 印刷 436）。
- `sources.pages` 写**印刷页**；`pdf_pages` 写 PDF 页，并统一用 `page_note` 说明换算关系。
- `quote` 逐字取自本工程**中译源码** `源码/chapters/*.tex`（与成品 PDF 文本一致，LaTeX 记号原样保留）；不做二次改写。
- `anchor` 指向 `源码/chapters/chXX_YY.tex:L起-L止`，行号即 quote 所在行。

## 三、规模

- 22 张卡：概念 16、推导 2、例子 2、校订 2；`index.jsonl` 与 `taxonomy.md` 由 `工程文件/work/gen_index.py` 生成。
- 卡片由 `工程文件/work/build_cards.py` 生成：needle → 行号、页锚 → 印刷页、related 类型解析、`card_spec_check --set be19` 校验（0 hard）。

## 四、读法

1. 先读概念卡 `beyond-endoscopy`、`functoriality-transfer`、`automorphic-l-function`（第 2 讲骨架）。
2. 再读 `orbital-integral`、`geometric-measure`、`canonical-measure`、`weyl-discriminant`（第 5 讲测度线）。
3. 最后读 `braverman-kazhdan`、`godement-jacquet`、`schwartz-bruhat`、`local-poisson`（第 3 讲）。
4. 两条推导卡 `trace-formula-be`、`bk-poisson-global` 是两条主线的路线图；两个例子卡演示具体计算。

## 五、已知缺口

- 第 5 讲的 Tamagawa 数/解析类数公式线只有零散提及，未单独成卡（需要更多原文细节）。
- 第 6 讲 §3 的全纯尖形式技术估计（3.3.2–3.3.7）未成卡；只保留 `poisson-summation-be` 与推导卡。
- 所有卡片 `status: dev`，`quote` 为源码行而非 PDF 文本层子串；若后续接入统一校验器，需按 `validate_anchors` 口径重跑。
