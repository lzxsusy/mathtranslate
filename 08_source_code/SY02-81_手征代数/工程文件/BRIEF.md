# BRIEF · SY02-81《手征代数》中译注本

> 立项：2026-12-02　｜ Lead：lead（DSH 会话）
> 底本：A. Beilinson, V. Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004.
> 依据：`04_playbook/01_数学文献翻译纪律.md` v2.1、`04_playbook/07_整书对照校订流水线.md` v2.0、`04_playbook/23_资料卡制作规范_v1.0`、`04_playbook/17_仓库理念与上传规范.md`。

## 0. 一句话目标

把 BD《Chiral Algebras》全书（377 页）译成可编译的中文 LaTeX 注本，完成机械审计与抽样校订，
产出资料卡；底本与页面图不入仓，不 push。

## 1. 底本核验

| 项 | 值 |
|---|---|
| 书名 | *Chiral Algebras* |
| 作者 | Alexander Beilinson, Vladimir Drinfeld |
| 丛书 | AMS Colloquium Publications, Vol. 51, 2004 |
| PDF | 377 页 / 原生 TeX 产出（CMBX10/CMR10/EUSM10），无图片层，文字层可用但上下标错位 |
| 页映射 | **原书印刷页 = PDF 页 − 2**（PDF 13 = 原书 p.11） |
| 结构 | 导言(1–10) + 4 章（11–362）+ 文献(363–368) + 索引记号(369–377) |
| 底本存放 | 仓外 `C:\Users\admin\Downloads\bd_src\`：`pNNN.txt` 逐页文本、`pages\pNNN.png` 页面图、`chunks\<id>.txt` 分块文本 |
| 仓库工程 | `C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\` |

## 2. 章节与分块

| 单元 | 标题 | 原书页 | 块 |
|---|---|---|---|
| 导言 | Introduction | 1–10 | 00-introa/b（2 块） |
| 第 1 章 | Axiomatic Patterns 公理模式 | 11–52 | 01-01 … 01-04c（7 块） |
| 第 2 章 | Geometry of D-schemes D-概形的几何 | 53–156 | 02-01a … 02-09b（15 块） |
| 第 3 章 | Local Theory: Chiral Basics 局部理论：手征基础 | 157–274 | 03-01 … 03-10c（17 块） |
| 第 4 章 | Global Theory: Chiral Homology 整体理论：手征同调 | 275–362 | 04-01a … 04-09（16 块） |

共 57 块，约 109.5 万英文字符；切块清单与每块硬指标见 `工程文件/chunks_plan.json` 与
`工程文件/tasks/<id>.md`。

## 3. 文件地图

```
SY02-81_手征代数/
├── 源码/
│   ├── main.tex            主文件（Lead 维护）
│   ├── preamble.tex        导言区（Lead 维护；含 \srcnum/\bdhead/\zhnote/tikzcd）
│   ├── front/              titlepage, colophon, translator
│   ├── chapters/           57 个块，译手只写自己那块
│   └── back/               bibliography（后置）
├── 工程文件/
│   ├── BRIEF.md            本文件
│   ├── STYLE_GUIDE.md      体例与硬规则（译手必读）
│   ├── 术语表.tsv          冻结术语（译手只读）
│   ├── chunks_plan.json    57 块清单（页范围/编号段落数/路径）
│   ├── tasks/<id>.md       每块任务书
│   ├── block-reports/      每块报告（译手写）
│   ├── 施工计划.md         进度表
│   ├── 通读笔记.md         全局地图
│   ├── 疑点清单.tsv        术语/公式/跳步疑点
│   └── 研究/               外部书评与解读
├── 资料卡/                 速览 + cards（JSON）
└── deliverable/            成品 PDF
```

## 4. 体例要点（详见 STYLE_GUIDE）

- 原书以编号段落组织（2.1.8.），译文照录，`\srcnum{2.1.8.}`；公式编号 `\tag{2.1.8.1}`。
- 每页留痕 `% [p.N]`；页眉页码不译。
- 术语首次“中文（English）”，其后中文；固定不译词见术语表。
- 公式必须按页面图重建；图表用 `tikzcd`；丢失要标 `% DIAGRAM-MISSING`。

## 5. 当前状态

- [x] 底本核验、逐页文本/页面图、57 块切分、任务书
- [x] 骨架编译通过（ctexbook + fandol + xelatex，含 tikzcd/\tag）
- [ ] 全书翻译（pilot：导言+第 1 章）
- [ ] 合并编译、机械审计、抽样校订
- [ ] 资料卡
- [ ] 外部书评/解读整理（子代理进行中）

## 6. 合规

- 底本 PDF、英文全文、页面图一律在仓外 `bd_src/`，**不入 Git**。
- 成品 PDF 不入 Git；不 push，发布由主人决定。
- 译注须有 A/B 级来源；禁知乎等二手平台。
