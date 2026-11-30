# Langlands 论文合集 · 清点、筛选与排期（2026-11）

> 日期：2026-11-30 ｜ 发起：主人（m01021）｜ 执行：lead
> 来源包：`C:\Users\admin\xwechat_files\wxid_x0ix6rgox7aq22_4797\msg\file\2026-11\Langlands_Papers_Collection.zip`（36,763,121 B）
> 解压暂存：`C:\Users\admin\Downloads\_gl_papers\`（23 个分类目录、87 个 PDF、42.4 MB）
> 机器可读：`_meta/Langlands论文合集清点_2026-11.tsv`（87 行，含裁定与理由）
> 关联：`04_playbook/34_Gaitsgory课程讲义清点与排期_2026-11.md`（上一批）、`04_playbook/28_几何Langlands文献缺口盘点_2026-11.md`（A–K 缺口分类）

## 0. 结论（先看这六条）

1. **清点**：87 个 PDF（86 个唯一，`0012255v3.pdf` 在 `01_geometric_langlands` 与 `14_positive_characteristic` 各放一份，md5 相同），23 个分类，合计约 **2,300 页**。
2. **对照仓库**：**4 篇已译**——`0905.2720` = SY02-62、`2504.07502` = SY02-16、`0604617` = SY02-34、`0207078` = SY02-46。其余 **83 篇未入库**。
3. **但只有 10 篇值得立项**。这个包是**按 arXiv 关键词批量检索**拼出来的，23 个分类里约 **46 份与主线无关或价值过低**（Hopf 代数循环上同调被归到「Hitchin 系统」、伪有限域上的随机超图被归到「S-对偶」、仿射 Grassmannian 上的数值算法被归到「仿射 Grassmannian」）。不逐一核就照单全收，会把工程号与夜间档位全部烧掉。
4. **立项 6 个工程（SY02-69…74），10 篇、406 页**：几何 Langlands 的**奠基论文**（FGV 2000）、**Hecke 范畴**综述三件套、**与定型性猜想**（Færgeman–Raskin）、**具体情形**（Nadler–Yun 裤子上的 SL2）、**现代主干**（Campbell–Raskin BD Grassmannian）、**谱侧**（Ben-Zvi–Nadler–Preygel + Riche）。
5. **另一个 26 篇进候选池**（1,322 页），不立项、只在有档期空档或与当期主题接上时取用，见 §5。
6. **排期做了重排**：新立项的 6 个插在 SY02-64 之后、BSV 长篇（SY02-60）之前；GLC V 保持在第 3 位推进不打断系列；教学层剩余 4 个（SY02-75…78）整体后移到 BSV 之后。**以 `_meta/每日翻译计划.tsv` 的 `start_date` 为准**（`seq` 是稳定编号，不是执行顺序）。

## 1. 清点：23 个分类

| 分类 | 篇数 | 分类 | 篇数 |
|---|---:|---|---:|
| 01 geometric Langlands | 4 | 13 tame ramification | 4 |
| 02 Hecke eigensheaf | 4 | 14 positive characteristic | 4 |
| 03 Hitchin system | 4 | 15 geometric representation theory | 4 |
| 04 Hitchin fibration | 4 | 16 perverse sheaves | 4 |
| 05 Beilinson–Drinfeld | 4 | 17 Hecke category | 4 |
| 06 Gaitsgory | 4 | 18 Soergel bimodules | 4 |
| 07 electric-magnetic duality | 4 | 19 coherent local systems | 4 |
| 08 S-duality | 4 | 20 Springer resolution | 3 |
| 09 Montonen–Olive | 4 | 21 affine Grassmannian | 4 |
| 10 Kapustin–Witten | 2 | 22 Satake equivalence | 2 |
| 11 Langlands parameter | 4 | 23 categorification | 5 |
| 12 ramification | 3 | | |

## 2. 必须先说清的一个坑：分类 ≠ 主题

这批 PDF 是抓 arXiv 检索结果得来的，分类标签只反映「命中过某个关键词」。逐篇核过首屏后，**46 篇应直接剔除**，其中 12 篇是彻底的误命中（拿到 Hitchin 席的是一篇 Hopf 代数论文，拿到 S-对偶席的是一篇伪有限域论文）。典型例子：

| 文件 | 挂在 | 实际是 |
|---|---|---|
| `03_hitchin_system/0303069v1` | Hitchin system | Hopf 代数与 Hopf 代数胚的循环上同调 |
| `03_hitchin_system/9410015v1` | Hitchin system | 双矩阵模型的连续环形振幅 |
| `08_s_duality/0209164v5` | S-duality | 算子代数与拓扑（Schick 讲义） |
| `08_s_duality/0701029v4` | S-duality | 伪有限域中随机超图的解释 |
| `07_electric_magnetic/0103086v2` | 电磁对偶 | 翘曲紧化中的动力学对称破缺 |
| `13_tame_ramification/1912.06337v2` | 驯顺分歧 | 赋值论中的 Abhyankar 引理推广 |
| `13_tame_ramification/2101.12655v1` | 驯顺分歧 | 环谱的分歧检测（同伦论） |
| `13_tame_ramification/2308.02660v2` | 驯顺分歧 | 驯顺分歧与 F-纯度中心（正特征代数几何） |
| `21_affine_grassmannian/1607.01833v3` | 仿射 Grassmannian | 仿射 Grassmannian 上的**数值算法** |

另有 34 篇方向沾边但价值不足：专题过窄（节点退化 Hitchin 纤维化、三面体 Soergel 双模）、与仓库已有工程高度重叠（Sugiyama 的 Hitchin 量子化 vs SY02-14）、或属算术侧局部表示论（Langlands 参数 4 篇，与本仓几何主线不接）。逐条理由见 TSV 的 `reason` 列。

## 3. 已译 4 篇（对照结果）

| arXiv | 题名 | 对应工程 |
|---|---|---|
| `0905.2720v1` | Geometric Langlands From Six Dimensions（Witten） | SY02-62 |
| `2504.07502v1` | Arithmetic and Geometric Langlands Program（Zhu, ICM 2022） | SY02-16 |
| `math/0604617v3` | Langlands duality for Hitchin systems（Donagi–Pantev） | SY02-34 |
| `math/0207078v1` | Travaux de Frenkel–Gaitsgory–Vilonen（Laumon, Bourbaki 906） | SY02-46 |

这四条对照同时也验证了一件事：仓库此前的口径（底本登记在 `RELEASE_REGISTER.csv`）是可靠的，未译的 83 篇确实是空白。

## 4. 立项 6 个（SY02-69…74，10 篇、406 页）

| 工程 | 篇目 | 页 | 分数 | 为什么收 |
|---|---|---:|---:|---|
| **SY02-69** | FGV《On the geometric Langlands conjecture》`0012255`（2000） | 54 | **10** | **奠基论文**：把 GLC 归约为消失猜想，并用 Lafforgue 的结果在有限域情形证出。仓库只有 Laumon 的 Bourbaki 转述（SY02-46）和后续 GLC I/V，**没有原文**。不读这一篇，后面 GLC II–V 的动机都是二手转述 |
| **SY02-70** | Williamson《Parity sheaves and the Hecke category》`1801.00896`（30）＋ Elias《The Hecke category is bigraded》`2305.08278`（7）＋ Miemietz《Categorification in Representation Theory》`2608.19830`（18） | 55 | **9** | 仓库的 **Hecke 范畴 / 奇偶层 / Soergel 这一层完全空白**（170 个工程里没有一个专讲）。三篇合卷：一篇综述 + 一篇 7 页短文 + 一篇 18 页范畴化综述，正好补成一层，且总量只有 55 页 |
| **SY02-71** | Nadler–Yun《GLC for SL(2), PGL(2) over the pair of pants》`1610.08398`（42）＋ Færgeman–Raskin《The Arinkin–Gaitsgory temperedness conjecture》`2108.02719`（11） | 53 | **9** | 一个是**能看见全貌的具体情形**（裤子分解、SL2/PGL2），一个是**缺口盘点 C 类点名**的定型性猜想，后者只有 11 页——单位成本最低的高价值缺口 |
| **SY02-72** | Campbell–Raskin《Langlands duality on the Beilinson–Drinfeld Grassmannian》`2310.19734`（2023） | 95 | **8** | 现代 GLC 的**主干论文**：把 Langlands 对偶放到 BD Grassmannian 上。与 SY02-17（仿射 Grassmann / Satake）、SY02-57–59（DG 范畴三连）直接拼接 |
| **SY02-73** | Raskin《On the notion of spectral decomposition in local geometric Langlands》`1511.01378` | 83 | **8** | 局部几何 Langlands 的**谱分解**，是 SY02-54（Raskin Yale 课程）的研究版；仓库正好先有课程、再补论文，顺序合适 |
| **SY02-74** | Ben-Zvi–Nadler–Preygel《A spectral incarnation of affine character sheaves》`1312.7163`（28）＋ Riche《Kostant section, universal centralizer, and a modular derived Satake equivalence》`1411.3112`（38） | 66 | **7** | 谱侧的两块基石：仿射特征层的谱化身，与正特征/模的导出 Satake。与 SY02-49（几何 Satake 讨论班）、SY02-20（Satake 范畴迹）互为补足 |

**合并逻辑**：同作者/同主题的小篇合成一卷，避免把工程号花在 7 页的注记上；但每卷内篇目独立分节，译注与页锚仍逐篇对齐原文。

## 5. 候选池：26 篇（1,322 页，不立项）

有档期空档、或当期主题正好接上时再取。按主题排：

| 主题 | 篇目 |
|---|---|
| Hitchin 线补充 | Maulik–Shen–Yin `2407.05177`（48）、Gallego `2509.14364`（51）、Früh `2602.00274`（79） |
| DAG 后续（接 DAG01/02 与 SY02-12） | Loubaton–Ruit `2507.07807`（21）、Heuts `2408.06173`（58） |
| Hecke / Soergel 纵深 | Williamson `1010.1283`（71）、Elias–Rogel–Tubbenhauer `2507.10061`（62）、Rogel–Thiel `2307.07276`（34）、Eberhardt `2208.01665`（20） |
| 反常层 | Ehrig–Stroppel `1511.04111`（78）、Kapranov–Soibelman `2512.22718`（44） |
| 正特征 / 分歧 | Travkin `1110.5707`（57）、Shen `1810.12491`（37）、Farang-Hariri `1501.06793`（50） |
| 表示论与范畴化 | Okounkov `1701.00713`（48）、Webster `1602.05992`（23）、Eberhardt–Kelly `1609.05956`（46） |
| 物理侧 | Creutzig–Gaiotto `1708.00875`（65，S-对偶的顶点代数，接 SY02-25）、Kapustin–Saulina `0710.2097`（56）、Gagliardo–Uhlenbeck `1401.7366`（15） |
| GLC 新进展 | Chen–Yi `2407.20593`（29）、Wang `2509.05526`（61）、Bertoloni Meli–Koshikawa `2611.00220`（155，体量过大） |
| Springer / 仿射 Grassmannian | Achar–Rider `1408.7050`（50）、Graham–Precup–Russell `2611.05629`（48）、Yi `2201.11850`（16） |

## 6. 排期（重排后）

规则不变：≤32 页一夜收；长篇按天连载，连载期间不另起新篇；新篇开工日按分数从高到低填，**但 GLC 系列（SY02-53 → 54 → 55）保持连续**，教学层整体后移。

| 开工日 | 天数 | 工程 | 篇目 | 页 | 分 |
|---|---:|---|---|---:|---:|
| 12-01 | 3 | **SY02-69** | FGV 奠基论文 | 54 | 10 |
| 12-04 | 2 | **SY02-71** | Nadler–Yun + Færgeman–Raskin | 53 | 9 |
| 12-06 | 3 | SY02-53 | GLC V 重数一定理（不动） | 62 | 10 |
| 12-09 | 2 | **SY02-70** | Hecke 范畴三件套 | 55 | 9 |
| 12-11 | 4 | **SY02-72** | Campbell–Raskin | 95 | 8 |
| 12-15 | 4 | **SY02-73** | Raskin 谱分解 | 83 | 8 |
| 12-19 | 3 | **SY02-74** | BNP + Riche | 66 | 7 |
| 12-22 | 3 | SY02-54 | Raskin Yale 课程 | 74 | 9 |
| 12-25 | 4 | SY02-55 | GLC GL2 纲要 | 95 | 8 |
| 12-29→01-01 | 4×1 | SY02-56/57/58/59 | 短篇四连 | 75 | 7–8 |
| 01-02 | 30 | SY02-60 | BSV 相对 Langlands 对偶 | 474 | 10 |
| 02-01→02-11 | 3+4+3+1 | SY02-75/76/77/78 | 教学层剩余四卷 | 325 | 5–8 |

**为什么把教学层挪到最后**：SY02-75（Math 224，96 页）与 SY07-11（Miličić 局部化与约化李群）重叠明显，分数 6；SY02-76（Math 221）是习题集与学生笔记，分数 5。这两卷价值真实，但**不如一篇 54 页的奠基论文**。先补主线，教学层作为长尾。

## 7. 与已有工程的关系

- **SY02-69** 是 SY02-35（GLC I 函子的构造）、SY02-53（GLC V 重数一）的**共同前置**；Laumon 的转述（SY02-46）读完可对照原文。
- **SY02-70** 补的是 SY02-17（仿射 Grassmann / Satake）与 SY02-22（Springer 理论）之间缺的**Hecke 范畴**层；与 SY05-20（Chriss–Ginzburg）的 §7 对照最省力。
- **SY02-71 / 72 / 73** 三条都落在「几何 Langlands 的证明框架」上，与 SY02-21（Dhillon 局部几何 Langlands 导论）、SY02-54（Raskin 课程）形成一个注释层。
- **SY02-74** 与 SY02-49（几何 Satake 讨论班）、SY02-20（Satake 范畴迹）互为补足；Riche 那篇的「模导出 Satake」正是 SY02-53 正特征线需要的工具。

## 8. 没做的事

1. 没有逐篇读完全文——裁定依据是首屏摘要、作者、年份、页数与仓库已有工程的对照；`收录` 的 10 篇在开工前仍需按 §1.0 通读。
2. 没有把候选池的 26 篇写进排期（只列表），避免队列表继续膨胀到 2027 年中。
3. 没有动 `RELEASE_REGISTER.csv`——新工程尚未立项目录，等开工那天登记（R5 门禁会拦）。
4. 没有去核 arXiv 是否有更新版本（本次按 zip 内的版本记页数），开工当日再确认 v 号。

## 9. 号段核对（本次发现的三处撞号）

写排期时顺手核了「队列表里的工程号」与「`08_source_code` 下已建目录」，发现**三处历史撞号**（都不是这次新收的十篇，是此前排队时按顺序编的占位号）：

| 队列表里的号 | 队列表说的是 | 磁盘上同一号是 |
|---|---|---|
| SY02-53 | 几何朗兰兹猜想 V：重数一定理 | `SY02-53_正特征下的几何Langlands（Chen–Zhu）` |
| SY02-54 | 几何朗兰兹导论（Raskin Yale 2025） | `SY02-54_超对称边界条件（Gaiotto–Witten）` |
| SY02-57 | 几何朗兰兹笔记：DG 范畴 | `SY02-57_量子几何朗兰兹对偶（Kapustin）` |

`tools/check_proj_numbers.py` 就是为这件事写的：同号且标题相似度 < 0.35 判「疑似撞号」，有则退出码 1，可挂进 nightly 流程。

```
python tools/check_proj_numbers.py           # 人读
python tools/check_proj_numbers.py --strict  # 撞号即失败
```

**本次的处理口径**（只在队列表里加警示，不改号）：

- 这三个号**留到各自开工当天再改**——改号要同步 doc 28/30 里的多处引用，现在改只是把临时号换成另一个临时号，收益为零。
- 队列表对应三行的 `note` 已加 `⚠ 号段核对：…开工前须改号`。
- **规则**：`code` 列只是占位号；开工当天跑一次 `check_proj_numbers.py`，取最小空号并回写队列表。这样并行会话再多也不会互相踩。

**新收的这批号已核**：`SY02-69…74`（Langlands 论文合集）与 `SY02-75…78`（教学层，原拟 65…68，因 `SY02-65_扭子族与几何Langlands谱簇` 被并行工程占用而整体后移）。磁盘现状：SY02 已用 60 个、最大 65、空号 55/56/58/59/60。
