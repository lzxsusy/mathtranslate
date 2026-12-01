# 几何 Langlands 文献缺口盘点与入库统计（2026-11）

> **历史快照**（2026-11-28 盘点；本页数字以当时为准，现行数字见 `_meta/stats.json`）。

> 日期：2026-11-28 ｜ 范围：`08_source_code/` 全部 Langlands 相关工程 + 仓外 PDF 库 + 2025–2026 新文献
> 配套：`04_playbook/附件_几何Langlands文献统计_2026-11.xlsx`（7 个 sheet，逐条可筛）
> 台账：`_meta/文献补遗.tsv`（47 条）

## 0. 结论（先看这五条）

1. **仓内已有的不是"没有"，而是"偏科"**：SY02 系列 42 个工程有正文成品，但证明主线只到 GLC I。GLC II–V（904 页）、AGKRRV（346 页）、Færgeman–Raskin（64 页）——**这 1391 页是"几何 Langlands 已被证明"这条主线的全部下半身**，仓内一篇都没有。
2. **24 篇包的对账要改**：不是"4 已译 / 20 未译"，而是 **7 已译 / 12 待译 / 5 排除暂缓**。原来的"已译"里有两个是误判（详见 §5）。
3. **两个隐形缺口比缺论文更麻烦**：`SY02-26` 号称译了 Fargues–Scholze，实际只译第 I 章（356 页里 42 页）；`SY03-21` 号称译了 Frenkel 讲义，本检出副本里连源码和成品目录都没有。
4. **2026 年的新战场已经不在 de Rham 主线**：正特征（GR25）、Betti（Færgeman–Kjærsgaard、Bogdanova）、Dolbeault（Toda 四篇）、相对版本（BSV、Chen–Wang、Liu）——本轮把这四条支线的入口一次性补齐了。
5. **本轮实际补入 26 个 PDF、21 条台账**，P0 七件 1391 页已全部落盘，可以立刻开译。

## 1. 仓内现状（实测，不是自述）

| 项 | 数 | 说明 |
|---|---|---|
| 仓库译注本 | 156 部 | `site/catalog.json`，但只到 SY02-43 且缺 SY02-35，目录滞后于实际 |
| SY02 核心工程 | 50 个编号 / 51 个目录 | SY02-08 多一个空副本；SY02-11 是 0 tex 空壳 |
| 有正文成品 PDF | 42 个 | 含节译 1（SY02-26）、初稿 1（SY02-28） |
| 仅插图 / 无成品 | 1 + 7 | SY02-04 只有 `fig1.pdf`；无成品：01/02/03/07/10/11/13 |
| 邻近主干 | 9 个 | SY01-07、SY03-20/21、SY05-20/25/29、SY07-11、SY99-02/04；其中 4 个工程无成品 |
| 已有资料卡 | 154 张 | `datasets/glc/` |
| 百科页 | 789 行 | `pages/geometric-langlands.md`，draft v1.0.1 |
| 仓外 PDF 库 | 41 份 | `C:\Users\admin\Desktop\数译发布\langlands_src\` |

**层次分布**（50 个 SY02 工程，详见 xlsx `01` 表）：

| 层次 | 数量 | 代表 |
|---|---|---|
| 综述导读 | 11 | SY02-08 圈群的 Langlands 对应（364 页）、SY02-24 导论全书（237 页）、SY02-33 陈麟讲义 |
| 物理解释 / 物理接口 | 10 | SY02-37 Kapustin–Witten（176 页）、SY02-23 解析形式 |
| 基础工具 | 8 | SY02-17 仿射 Grassmann（90 页）、SY02-27 ∞-范畴（219 页）、SY02-25 顶点代数（346 页） |
| 局部 Langlands | 6 | SY02-29 Fargues 综述、SY02-41 Berkeley 讲义（152 页）、SY02-43 Yao |
| 算术应用 | 6 | SY02-20 范畴迹、SY02-36 Kloosterman |
| 证明主线 | 5 | SY02-35 GLC I、SY02-44/45/46/50 |
| 基础几何 | 2 | SY02-14 Hitchin 量子化、SY02-34 Donagi–Pantev |
| 分歧 / 相对 | 2 | SY02-30 驯顺分歧、SY02-15 相对 Langlands（LAWRGE 笔记） |

**读法**：基础工具和综述已经够厚，缺的是**证明链的后半段**和**2026 年的四个新支线**。

## 2. 缺口分类（A–K）

沿用 20 号文档的 A–G 分类，新增 H/J/K 三类（本轮才成形）。"本轮已补"见 §3。

| 类 | 缺口内容 | 现状 | 判定 |
|---|---|---|---|
| A | p-进几何 / 周期映射 | 无工程 | 不补。已有 E 类讲义覆盖，且离几何 Langlands 主线两跳 |
| B | 局部 Langlands 几何化（Fargues–Scholze 体系） | 只译第 I 章 + 课程版兜底 | **半缺口**。II–X 章 314 页；建议按章补译（第 II、III、VIII 章优先），不整译 |
| C | 几何 Langlands 证明主线 | GLC I 已译，II–V / AGKRRV / Færgeman–Raskin 全无 | **最大缺口，P0** |
| D | p-可除群 / 局部模型 | 无 | 不补，低优先（见 20 号 D 类） |
| E | 自守表示 / p-进表示论入门 | 已入库 5 条（Anschütz 等） | 够用 |
| F | 内窥与基本引理 | Ngô 四篇 + 陈宗彬两篇已在库 | 够用 |
| G | 纲领地图 / 综述 | Ben-Zvi 2026 科普（已译 SY02-10） | 已补 |
| **H** | **2025–2026 新进展：正特征、Betti、动机实现** | 全部未译 | **P0/P1**，本轮补 7 篇 |
| **J** | **Dolbeault 几何 Langlands（Toda 学派）** | 全部未译 | **P1**，本轮补 4 篇 |
| **K** | **算术 / 镜像 / Toda 侧翼（Jin–Yun）** | 未译 | P2 |

**引用了但没有底本的证据**（扫仓内 `.tex` 的引用计数）：`2405.03648` 3 处、`2409.07051` 4 处、`2409.08670` 4 处、`2409.09856` 6 处、`2010.01906` **10 处**、`2207.02955` 4 处、`2508.02237` 6 处、`2409.04677` 3 处、`1606.08523` 9 处。**仓内的译注在反复引用这些论文，但它们本身一篇都不在库里。** 这是最硬的缺口证据。

## 3. 本轮补入（21 条，26 个 PDF）

全部 PDF 在 `langlands_src/`，仓内只记书目（`local_file` 只写文件名，符合 COMPLIANCE §4）。

### 3.1 P0：证明主线收口（7 件 / 1391 页）

| 编号 | 文献 | 页 | arXiv | 分 |
|---|---|---|---|---|
| LL-C09 | GLC II: Kac–Moody localization and the FLE | 448 | 2405.03648v3 | 10 |
| LL-C10 | GLC III: compatibility with parabolic induction | 330 | 2409.07051v1 | 9 |
| LL-C11 | GLC IV: ambidexterity | 64 | 2409.08670v1 | 8 |
| LL-C12 | GLC V: the multiplicity one theorem | 62 | 2409.09856v3 | 9 |
| LL-C13 | AGKRRV: restricted variation + nilpotent singular support | 346 | 2010.01906v2 | 10 |
| LL-C14 | Færgeman–Raskin: non-vanishing of Whittaker coefficients | 64 | 2207.02955v1 | 9 |
| LL-H01 | Gaitsgory–Raskin: char p GLC from char 0（2025） | 77 | 2508.02237v1 | 9 |

**为什么是这七件**：GLC I 结尾把定理归约到"FLE +  Whittaker 非消没 + 抛物相容 + ambidexterity + multiplicity one"，正好是 II–V；AGKRRV 提供定理赖以成立的 restricted variation 框架（被仓内引用 10 次，最多）；Færgeman–Raskin 是 I 里唯一被外置的关键引理；GR25 是 2025 年的正特征版本，决定这套证明的适用边界。**缺任何一件，主线讲不完整；七件齐了，可以写一条完整的证明地图。**

### 3.2 P1：分支与相对版本（5 件 / 838 页）

| 编号 | 文献 | 页 | arXiv |
|---|---|---|---|
| LL-C15 | Ben-Zvi–Sakellaridis–Venkatesh《Relative Langlands Duality》 | 474 | 2409.04677v1 |
| LL-J01 | Pădurariu–Toda: Dolbeault GLC via limit categories | 131 | 2508.19624v2 |
| LL-J02 | Toda: Dolbeault GLC type A beyond elliptic locus | 87 | 2606.28878v1 |
| LL-H02 | Færgeman: motivic realization of rigid G-local systems | 79 | 2405.18268v2 |
| LL-H03 | Færgeman–Kjærsgaard: local constancy of Betti automorphic category | 67 | 2610.12384v2 |

### 3.3 P2：新进展与侧翼（7 件 / 349 页）

| 编号 | 文献 | 页 | arXiv |
|---|---|---|---|
| LL-H04 | Bogdanova: quantum Betti GL functor | 30 | 2606.29585v1 |
| LL-H05 | Chen–Wang: Gross–Prasad in geometric Langlands | 22 | 2610.36377v1 |
| LL-H06 | Liu: automorphic commutator relations（relative GLC） | 23 | 2610.05781v1 |
| LL-H07 | Siemon: stacks of parabolic vector bundles | 46 | 2611.31485v1 |
| LL-J03 | Toda: semiorthogonal decompositions of limit categories | 52 | 2611.33771v1 |
| LL-J04 | Toda: Dolbeault GL-type conjecture for surfaces | 52 | 2611.33778v1 |
| LL-K01 | Jin–Yun: mirror symmetry of affine Toda systems | 124 | 2605.21159v1 |

### 3.4 改判与登记（2 条）

- **LL-C17** Ben-Zvi–Nadler《Betti Geometric Langlands》32 页（1606.08523）：20 号文档原判"排除"，2026 年 Betti 支线因 H03/H04 复活，且百科页已有 `gl1-betti-glc` 卡片 → **改判候补**，PDF 已补。
- **LL-C16** Ben-Zvi《What is the GLC about?》34 页（2605.23167）：已是 SY02-10 的底本（49 页中译本），登记为"已译"，补齐台账。

### 3.5 顺手补的 6 份旧账 PDF

24 篇包里早判定要入库、但一直没落盘的 6 篇，本轮一并复制进 `langlands_src/`（台账此前已有条目，只补 `local_file`）：MV 几何 Satake（44 页）、Ginzburg 圈群（89 页）、Bezrukavnikov–Finkelberg（32 页）、Hausel–Thaddeus（31 页）、Bezrukavnikov 仿射 Hecke（60 页）、BSV（474 页）。

## 4. 优先译什么：三批 + 顺序

| 批次 | 内容 | 页数 | 建议顺序与理由 |
|---|---|---|---|
| **第一批** | GLC II → III → IV → V | 904 | 按依赖：II 建 Kac–Moody 局部化与 FLE；III 处理抛物；IV 是 ∞-范畴的 ambidexterity 技术核心；V 收 multiplicity one。**可四人并行，最后合校** |
| **第一批（并行）** | AGKRRV + Færgeman–Raskin | 410 | AGKRRV 是框架（可先译第 1–4 章导引），Færgeman–Raskin 64 页可独立成册 |
| **第二批** | GR25 + BSV + Pădurariu–Toda + Toda type A | 769 | GR25 接第一批的"正特征"问题；BSV 474 页建议按章拆成 3 个工程 |
| **第三批** | Betti 三篇 + Dolbeault 两篇 + Chen–Wang/Liu/Siemon + Jin–Yun | 349 | 新进展，跟 arXiv 走，不急 |

**不建议现在动的**：Fargues–Scholze 全书（314 页剩余）。有 SY02-41 的 152 页课程版兜底，整译性价比低；等 B 类需求明确后按章补。

## 5. 24 篇包对账修正（重要）

原报告（2026-11-25）说"4 已译 / 20 未译"，实测是 **7 / 12 / 5**：

| 判定 | 篇目 |
|---|---|
| 已译 7 | #01 Frenkel→SY03-21（**只有成品记载，缺源码**）、#02 Zhu→SY02-17、#03 Arinkin–Gaitsgory→SY02-50、#04 GLC I→SY02-35、#13 Donagi–Pantev→SY02-34、#21 Kapustin–Witten→SY02-37（176 页全译）、#24 HNY→SY02-36 |
| 待译 12 | #05–08 GLC II–V、#09 Ginzburg 89p、#10 MV 44p、#11 BF 32p、#12 Hausel–Thaddeus 31p、#14 Pădurariu–Toda 131p、#16 AGKRRV 346p、#18 Bezrukavnikov 60p、#20 BSV 474p |
| 排除 / 暂缓 5 | #15 BN Betti（改判候补）、#17 Stoyanovsky 7p、#19 Gaitsgory quantum 11p、#22 Jordan 23p、#23 Lusztig 22p（无文字层） |

**两个误判的成因**（写下来免得再犯）：

1. **SY02-15 不是 BSV**。它的底本是 LAWRGE 2024 会议笔记（73 页，无 arXiv），标题同为"相对朗兰兹对偶"，但内容只是 BSV 的导引。24 包按标题匹配，把 #20 记成"已译"。→ 以后对账必须核 `底本` 字段的 arXiv 号与页数，不能只看标题。
2. **SY02-26 只译了第 I 章**。Fargues–Scholze 356 页，工程自述"全本"但 PDF 只有 42 页（p.7–44）。→ 以后 `投稿信息.md` 必须写"原文 X 页 / 译本 Y 页 / 译了哪些章"。

## 6. 台账订正

| 条目 | 原状态 | 改为 |
|---|---|---|
| LL-C06 Arkhipov–Bezrukavnikov（Sandvik） | 已核 | 已译（SY02-40，21 页） |
| LL-C07 Goresky 朗兰兹猜想讲义 | 已核 | 已译（SY02-42，23 页） |
| LL-C08 Yao 局部 Langlands 讲义 | 已核 | 已译（SY02-43，37 页） |
| LL-E02 Anschütz 入门讲义 | 候补 | 已译（SY02-38，101 页） |

台账从 26 条增至 **47 条**；备份在 `_meta/文献补遗.tsv.bak-2026-11-28`。

## 7. 统计表怎么用

`04_playbook/附件_几何Langlands文献统计_2026-11.xlsx`：

| sheet | 内容 | 行数 |
|---|---|---|
| 00_总览 | 关键数字、A–K 缺口表、读法 | — |
| 01_已有_核心50 | SY02 全部 50 个工程：层次 / 底本 / 原文页 / 成品页 / 备注 | 50 |
| 02_已有_邻近 | 9 个邻近工程 | 9 |
| 03_缺口_本轮新入库 | 21 条，按 P0/P1/P2 着色排序 | 21 |
| 04_缺口_在库待译 | 往期台账里还没译的 21 条（含候补） | 21 |
| 05_排除与暂缓 | 6 类，写明理由 | 6 |
| 06_台账订正与对账 | 4 条订正 + 4 条结构发现 + 24 包对账 | 13 |

**维护规则**（沿用 20 号 §7）：

1. 新文献先写进 `_meta/文献补遗.tsv`，五维打分 ≥6 才进第一批；
2. 开工程时把 `local_file` 填上，PDF 只进 `langlands_src/`，**不进仓**；
3. 译完后把 `status` 改成"已译（工程号，页数，年月）"，并在 xlsx `01` 表加一行；
4. 每季度重跑一次本盘点，重点看 arXiv 新编号与 `catalog.json` 是否又落后。

## 8. 还没做的（明确留白）

- **SY03-21 需要补源码**：只有 86 页成品记载，本检出副本无 `源码/`、`成品/`。要么从发布渠道找回，要么重译（原讲义 hep-th/0512172）。
- **SF II–X 章**：314 页，待定按章补译方案。
- **`catalog.json` 与 `langlands_inventory.tsv`** 都落后于实际（缺 SY02-35、SY02-44–50、SY02-48/49/50），需要一次重建；本轮未动，避免与发布流程冲突。
- **P1 里 LL-C01 Gaitsgory–Lurie《Weil 猜想》336 页**仍是候补，未进本轮下载（属"另一个纲领"，但会用到同一套 ∞-范畴机器，看后续需求）。

---

*本盘点基于 2026-11-28 的仓库快照；PDF 页数用 PyMuPDF 实测；成品页数取 `08_source_code/*/成品/` 下 PDF 实际页数。*
