# Gaitsgory 课程讲义合集 · 清点、缺口与排期（2026-11）

> **历史快照**：文中「157 页」是当时清点的讲义页数，不是全库工程数。
> 日期：2026-11-30 ｜ 发起：主人（m00001）｜ 执行：lead
> 来源包：`C:\Users\admin\xwechat_files\wxid_x0ix6rgox7aq22_4797\business\favorite\temp\Gaitsgory 课程讲义合集.zip`（4,421,009 B）
> 解压暂存：`C:\Users\admin\Downloads\_gg_lecture\`（26 个 PDF + 1 个说明 txt，合计 388 页）
> 机器可读：`_meta/Gaitsgory课程讲义清点_2026-11.tsv`（26 条）
> 关联：`04_playbook/30_几何Langlands讲座每日翻译计划_2026-11.md`（主队列）、`04_playbook/28_几何Langlands文献缺口盘点_2026-11.md`（A–K 缺口分类）

## 0. 结论（先看这五条）

1. **清点口径**：zip 里 26 个 PDF，**388 页**，分三组：Math 221 交换代数（17 个文件）、Math 224/267y 几何表示论（2 个）、2011–12 研讨班（7 个）。文件夹名带「讲义」但 `week1..week13` 实为 **13 份习题集**，不是讲稿。
2. **仓库对照**：26 个文件 **全部未入库**——grep `Math221`/`Math 224`/`267y` 在 `08_source_code/` 零命中，`Category O`、`Gerbe`、`factorizable` 亦无对应工程。所以这不是「补几篇漏译」，而是**新增一整个板块：Gaitsgory 的教学层（课程与研讨班）**。
3. **缺口性质**：仓库现有 169 个工程把「研究论文 + 综述」铺得很厚，但 **Gaitsgory 怎么把机器教出来**这一层是空的。这批材料正好补这一层：Category O → 局部化 → 扭曲 D-模 → 融合张量积 / 因子化层，是 GLC II「Kac–Moody 局部化与 FLE」的前置语言。
4. **分组而非逐篇**：26 个文件里 13 份是习题集、4 份是不同学生记的同一门课，逐篇立项会把工程号烧光。按教学单元合并成 **5 个工程 SY02-64…68**（见 §3）。
5. **今天只补一个**：**SY02-64 = Math 267y Fall 2005《几何表示论》61 页**（Category O + D-模 + 局部化定理 + 扭曲 D-模），理由见 §4。其余 4 个工程进队列，从长计议。

## 1. 清点：26 个文件

### 1.1 交换代数 Math 221（Harvard, Fall 2008）· 17 个文件 / 128 页

| 文件 | 页 | 实际内容 |
|---|---|---|
| `ComAlg_Math221_week1..week13.pdf` | 22 | **13 份习题集**（Problem Set 1–13，含 (*) 难题、(**) 选做），非讲稿；week 编号与 PS 编号错位（week2 仍标 PS 1，week8 标 PS 7，week9 标 PS 10） |
| `ComAlg_notes_SherryGong.pdf` | 66 | "Math 221 Notes, 2nd Half"，Sherry Gong 记，覆盖后半学期 |
| `ComAlg_notes_YiSun.pdf` | 14 | "Math 221 Notes: Part 1"，Yi Sun 记，张量积/平坦/射影 |
| `ComAlg_notes_BrentHo.pdf` | 17 | Brent Ho 记，2009-01-03 定稿 |
| `ComAlg_notes_FrancoisGreer.pdf` | 9 | 专题笔记 "Grothendieck R-points" |

四份学生笔记内容互不覆盖（Part 1 / 2nd Half / 全本 / 专题），**不宜取其一**，需合并成一卷并标注作者。

### 1.2 几何表示论 · 2 个文件 / 157 页

| 文件 | 页 | 内容 |
|---|---|---|
| `GRepTheory_Math267y_Fall2005_CatO.pdf` | 61 | 2005 秋 Math 267y。10 节：Category O 基础 → Chevalley 与 Harish-Chandra 同构 → O 的进一步性质（中心分解/对偶/反支配）→ O 的投射对象与 BGG 互反 → D-模基础 → 局部化理论（Beilinson–Bernstein）→ 与 g 相关的代数几何（Kostant 定理）→ 局部化定理的证明 → 扭曲 D-模 → (对偶) Verma 模的识别 |
| `GRepTheory_Math224_Spring2017.pdf` | 96 | 2017 春 Math 224「实约化群的表示」。逐周逐日记录（"Week 1, Day 1 (Tue, Jan 24)"），从分布的作起 |

### 1.3 研讨班 2011–2012 · 7 个文件 / 101 页

| 文件 | 页 | 作者 | 题目 |
|---|---|---|---|
| `Sem11_Fortuna_tenprod.pdf` | 7 | Fortuna | Tensor product in category O_κ |
| `Sem11_LocVsGlob.pdf` | 14 | Gaitsgory | Local vs global definition of the fusion tensor product |
| `Sem11_Negut_Conformalblocks.pdf` | 8 | Negut | Connecting coinvariants |
| `Sem11_Tsymb_CatO.pdf` | 10 | — | Talk #2: Category O（Kac–Moody 代数 \hat g_κ） |
| `Sem11_UnivConstr.pdf` | 35 | Gaitsgory | Universal constructions of crystals: the categorical meaning of the Sugawara construction |
| `Sem12_FactorizableGerbes.pdf` | 7 | Gaitsgory | Factorizable gerbes: corrections of the talk |
| `Sem12_notes.pdf` | 20 | Gaitsgory | Notes on factorizable sheaves（preliminary version） |

> `Sem12_notes.pdf` 与同目录另一压缩包 `Gaitsgory_QuantumLanglandsCorrespondence.zip` 里的 `NotesOnFactorizableSheaves` **字节数相同（225,620）**，是同一篇。

## 2. 仓库对照

- `08_source_code/` 现有 169 个目录，SY02 系列占 01–54、57、61–63（55/56/58/59/60 空号，但已写在 `_meta/每日翻译计划.tsv` 队列里指向别的书）。
- **为避免与主队列的预留号冲突，新工程从 SY02-64 起编号。**
- 近邻工程（判断重叠用）：
  - `SY05-20_代数群的几何表示论（第 I–II 卷）`——Chriss–Ginzburg 教材，含 perverse sheaves on flag variety、Category O、局部化。**与 Math 267y 主题重叠，但那是教材译本，不是 Gaitsgory 的讲法。**
  - `SY07-10_D-模的代数理论讲义（Miličić）`、`SY07-11_局部化与约化李群的表示论（Miličić）`——D-模与局部化的既有译本，**与 Math 224 重叠度高于与 267y**。
  - `SY02-25_顶点代数与代数曲线（第二版）`——手征代数/共形块，**与研讨班的融合张量积部分部分重叠**。
  - `SY02-44/52`（Whittaker 范畴）、`SY02-57/58/59`（DG 范畴 / Ran 空间 / 栈）——Gaitsgory 自己笔记系列。
- 结论：**没有一个文件能靠现有工程「近似覆盖」**。Math 267y 与 224 是同一个题材的不同讲法（Gaitsgory vs Chriss–Ginzburg / Miličić），研讨班包则是仓库完全空白的层。

## 3. 分组与评分

评分沿用 `04_playbook/30` 的 10 分卡（原创 / 密度 / 体量 / 不可替代 / 可用），≥6 进第一批。

| 工程号 | 名称 | 文件 | 页 | 评分 | 优先级 | 计划 |
|---|---|---|---|---|---|---|
| **SY02-64** | 几何表示论：Category O 与局部化（Math 267y，2005 秋） | 1 | 61 | **9** | **P0** | 2026-11-30 起 2 天 |
| SY02-75 | 实约化群的表示（Math 224，2017 春） | 1 | 96 | 6 | P2 | 2026-12-03 起 3 天 |
| SY02-76 | 交换代数（Math 221，2008 秋）：习题集 + 四份学生笔记 | 17 | 128 | 5 | P3 | 2026-12-06 起 4 天 |
| SY02-77 | 研讨班 2011：融合张量积与晶体的范畴构造 | 5 | 74 | 8 | P1 | 2026-12-10 起 3 天 |
| SY02-78 | 研讨班 2012：因子化层与因子化 gerbe | 2 | 27 | 7 | P2 | 2026-12-13 起 1 天 |

合计 **388 页 / 5 个工程 / 13 个工作日**。`SY02-77` 的 74 页里 `Sem11_UnivConstr`（35 页）是主干，其余 4 篇是同一研讨班里接续它的 talk，合并成一卷才不会读断。

## 4. 今天为什么选 Math 267y（61 页）

- **直通主线**：GLC II《Kac–Moody localization and the FLE》的「localization」在有限维情形就是 Beilinson–Bernstein 局部化定理，Category O 的语言（Verma、标准滤过、BGG 互反、对偶）是它的字典。仓库有 GLC I 与 V，但中间这一步的**教材层**一直靠 Chriss–Ginzburg 顶，而 CG 与 Gaitsgory 的记号不同（CG 走 perverse sheaves 与 Springer，Gaitsgory 走 D-模与 Category O），来回切很费事。
- **自足**：一篇 61 页，10 节首尾相连，从半单李代数讲到扭曲 D-模与对偶 Verma 的识别，不依赖同批其他文件。研讨班的 5 篇则互为前后文，单译一篇读不动，适合整包排。
- **体量合规**：按仓库「≤32 页一夜」的规矩，61 页是**两个工作日**的量，不是硬塞一篇 128 页的。
- **可复用的术语底座**：Category O / Verma / 标准滤过 / 局部化 / 扭曲 D-模 这批译名一旦定下，后面 Math 224 与研讨班 2011 直接受益。

不选其他的理由：Math 224（96 页）是实约化群经典理论，与 `SY07-11` 重叠最多；Math 221（128 页）里 22 页是习题、106 页是四份学生笔记，基础层仓库已厚；研讨班整包 101 页且需要前后合读，不适合当「今天补一篇」。

## 5. 排期落点

- `_meta/每日翻译计划.tsv`：新增 5 行（seq 12–16），`SY02-64` 排 2026-11-30、其余顺延；原 `SY02-53`（GLC V，62 页）由 11-30 顺延到 **12-15** 起 3 天，不与新课重叠。
- `_meta/Gaitsgory课程讲义清点_2026-11.tsv`：26 条逐文件清点，含页数、类别、所属工程、评分。
- 本届工作完成后本文档回填「实际」列（页数、成品名）。
