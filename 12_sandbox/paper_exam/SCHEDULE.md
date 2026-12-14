# 排期：Moore 文章包（16 篇）→ 沙盒流水线

> 建立：2026-12-14　｜　来源：微信收到 `Moore文章.zip`（16 份 PDF，共 1,417 页）
> 依据守则：`METHODOLOGY_paper_to_sandbox.md`、`sandbox_batch/README.md`、`AI研讨班工程/00_制度与模板/研讨班宪章_v0.2.md`
> 流水线：作者(author) → 盲考(solver) → 阅卷(grader)；**lead 只做编排与验收，不生产**。

---

## 0. 本包与仓库主旨的对应

仓库主线三段：**BPS 态与墙穿越**（物理侧）＋ **Seiberg–Witten / 库伦分支几何**（几何侧）＋ **拓扑弦 / 镜像对称**（计算侧）。
本包 16 篇全部落在这三段之内，其中 13 篇为 Gregory W. Moore 本人合著，3 篇为他这条线上的后续工作。

沙盒适配的唯一硬门槛（来自方法论 §2 与 §3.5）：

1. 论文必须是**输入 → 中间检查点 → 输出**的推导链，而不是纯综述；
2. 输出必须是**可独立重算的量**（维数、指标、周期、模形式系数、BPS 指数），且原文**不直接印出**要考的那个数；
3. 必须有**自洽测谎仪**（曲线-周期、模形式变换、指标求和规则）。

---

## 1. 全量清单（16 篇）

| # | 沙盒 id | arXiv | 题名 | 作者 | 页 | 编号公式 | 主题域 | 沙盒适配 | 难度 |
|---:|---|---|---|---|---:|---:|---|---|---|
| 1 | `bm1610_framed_bps` | 1610.00697 | A Note on the Semiclassical Formulation of BPS States in 4d N=2 Theories | Brennan–Moore | 22 | 66 | 03 QFT / BPS | ★★★ 显式 L²-指标公式、SU(2) 具体模空间 | 中 |
| 2 | `mn1711_ad4` | 1711.09257 | The Partition Function of Argyres–Douglas Theory on a Four-Manifold | Moore–Nidaiev | 34 | 128 | 02 电磁对偶 / 03 | ★★★ u-平面积分 + 模形式 + SW 不变量 | 中高 |
| 3 | `gmt1110_finite_area` | 1110.2657 | On 6d N=(2,0) Theory Compactified on a Riemann Surface with Finite Area | Gaiotto–Moore–Tachikawa | 22 | 73 | 04 弦论 / 03 | ★★★ 亏格 2 配分函数比值、有限面积极限 | 中高 |
| 4 | `cdms1301_geo_bps` | 1301.3065 | Geometric Engineering of (Framed) BPS States | Chuang–Diaconescu–Manschot–Moore–Soibelman | 119 | 472 | 01 镜像 / BPS | ★★ 导出范畴 + 环面 CY 几何工程；长 | 高 |
| 5 | `mrv1404_brane_bending` | 1404.7158 | Brane Bending and Monopole Moduli | Moore–Royston–Van den Bleeken | 50 | 173 | 03 / 弦论 | ★★ 膜弯曲 → 单极模空间；几何直觉强 | 中高 |
| 6 | `mrv1512_semiclassical` | 1512.08924 | Semiclassical Framed BPS States | Moore–Royston–Van den Bleeken | 238 | 1487 | 03 BPS | ★★ 上篇的完整版；页码过大，须拆班 | 高 |
| 7 | `bmmr1805_dirac_zeromodes` | 1805.08783 | Wall Crossing from Dirac Zeromodes | Brennan–Moore–Royston | 61 | 237 | 03 BPS / 墙穿越 | ★★★ 零模计数 → 墙穿越不变量 | 中高 |
| 8 | `bdm1810_thooft_defects` | 1810.07191 | 't Hooft Defects and Wall Crossing in SQM | Brennan–Dey–Moore | 104 | 267 | 03 / 05 | ★★ 单极泡利 → 't Hooft 缺陷期望值 | 高 |
| 9 | `km2010_categorical_wc` | 2010.11837 | Categorical Wall-Crossing in Landau–Ginzburg Models | Khan–Moore | 80 | 0（编号失效） | 01 镜像 / 范畴 | ★ 文本层编号丢失，需回页图重建 | 高 |
| 10 | `mm2104_n2star_correlators` | 2104.06492 | Topological Correlators of SU(2) N=2* SYM on Four-Manifolds | Manschot–Moore | 169 | 931 | 02 / 03 | ★★★ 模形式 + 拓扑关联函数，数值极硬 | 高 |
| 11 | `km2408_infrared_masses` | 2408.08372 | On the Algebra of the Infrared with Twisted Masses | Khan–Moore | 112 | 379 | 03 / 镜像 | ★★ 红外代数 + 界面范畴 | 高 |
| 12 | `mss2411_twisting` | 2411.14396 | Topological Twisting of 4d N=2 Supersymmetric Field Theories | Moore–Saxena–Singh | 97 | 450 | 03 QFT | ★★ 拓扑扭曲的系统分类（约定重） | 中高 |
| 13 | `kmstz2509_ktheoretic_donaldson` | 2509.23042 | Path Integral Derivations of K-Theoretic Donaldson Invariants | Kim–Manschot–Moore–Tao–Zhang | 201 | 1264 | 02 / 05 | ★★★ 计算极密；须拆班 | 高 |
| 14 | `bh2510_quantum_curve_strip` | 2510.07146 | Quantum Curve for Strip Geometries, Topological Recursion and Open GW/DT Invariants | Banerjee–Hock | 36 | 139 | 01 镜像 / 拓扑弦 | ★★★ 量子曲线 → 拓扑递归 → 开 GW/DT；数字可独立算 | 中高 |
| 15 | `gcg2607_resurgent_modularity` | 2607.00880 | Modularity of Resurgent Topological String | Guo–Chen–Gu | 45 | 298 | 拓扑弦 /  resurgence | ★★ Borel 奇点 + 模性 | 中高 |
| 16 | `gu2611_bps_resurgent` | 2611.15480 | BPS Invariants from Resurgent Topological String | Gu | 33 | 114 | 拓扑弦 / BPS | ★★ 综述型，推导链较弱，宜作"综述不设沙盒"对照 | 中 |

### 查重（2026-12-14，对 AtomGit 主库 `lzxSUSUY/mathtranslate`）

16 篇里有 **1 篇已经译过**：

| arXiv | 主库位置 | 说明 |
|---|---|---|
| 2411.14396 | `08_source_code/SY02-153_…`（commit `bc65cd1a8`） | Moore–Saxena–Singh，拓扑扭曲 |

处理：
- **译文不必重做**，做沙盒时可直接用主库已有译本对照（省一道工序）；
- 其余 15 篇主库 `git log --all --grep` 无命中，属新增；
- 主库另有 1 条相关线索：`04_playbook/16_译中验算与原文缺陷发现.md`——本轮查出的 (5.18) 排印错
  正好与那份文件同一主题，批次 B 开工前先读它，避免重复造方法。

> 编号公式数为 PDF 文本层里 `(N.M)` 形态的出现次数，仅作篇幅/密度参考；`km2010_categorical_wc` 的 0 是抽取问题（该 PDF 用另一套编号排版），排版时须回页图。

---

## 2. 分批

### 批次 A（2026-12-14，本轮）

| 沙盒 id | 论文 | 为什么是它 | author 强度 | solver 强度 | grader 强度 |
|---|---|---|---|---|---|
| `bm1610_framed_bps` | Brennan–Moore 2016（22 页） | 主线正中（framed BPS 的定义）；正文短、推导链干净、有 SU(2) 显式公式可独立重算 | **high** | **max** | **max** |
| `mn1711_ad4` | Moore–Nidaiev 2017（34 页） | u-平面积分 → AD3 配分函数 → SW 不变量，输出直接是四维流形不变量（最硬的测谎仪） | **max** | **max** | **max** |

**强度决策说明**（对应"按难易程度决定子智能体思考强度"）：

- **author**：`bm1610` 是 22 页的 note，章节结构自带 (输入/构造/两个应用)，抽骨架不需要长链推理 → `high`；
  `mn1711` 要把 u-平面积分、模形式、SW 不变量三层约定在量规里对齐，一步错整份量规失效 → `max`。
- **solver**：两篇都给 `max`。依据是本仓库的既有教训（`METHODOLOGY` §6、"数值不是瓶颈，概念才是"）：
  盲考失分全部发生在推导层，降一档会直接把差异抹平，实验失去意义。
- **grader**：两篇都给 `max`。宪章第十一条要求阅卷独立、逐点锚定、必须重跑代码；这一环是防作弊的唯一闸门，不降档。

### 批次 B（下一轮，建议）

`gmt1110_finite_area`（1110.2657）＋ `bh2510_quantum_curve_strip`（2510.07146）。
两篇都短、输出都可独立重算，且一篇补"弦紧致化"、一篇补"拓扑递归"，补齐本包的两端。

### 批次 C（拆班后）

`cdms1301_geo_bps`、`mrv1512_semiclassical`、`mm2104_n2star_correlators`、`kmstz2509_ktheoretic_donaldson`
四篇 >100 页：按"构造 / 计算 / 例子"各拆一个沙盒，同一篇可出 2–3 个独立沙盒。

### 暂缓

`gu2611_bps_resurgent`（综述，无独立推导链）——留作"综述型论文不适合沙盒"的对照样本；
`km2010_categorical_wc`——先补页图与编号，再谈沙盒。

---

## 3. 产物落位（与既有批次一致）

```
sandbox_batch/
  manifest.json                        # 已追加本轮 2 条
  papers_txt/<arXiv>.txt               # 已抽取（本轮 16 份）
  prompts/<id>/PROMPT.md               # 考生唯一可见
  notes/<id>_READING.md                # 作者阅读报告（含答案，隔离）
  grading/<id>_RUBRIC.md               # 100 分量规，锚定原文公式号
  grading/<id>_GRADE.md                # 阅卷批改单
  grading/_ref/<id>_author_verify.py   # 作者独立数值复核脚本
  runs/<id>/answer_sheet.md, compute.py, numbers.json, tool_log.md
```

## 4. 验收清单（lead 执行）

- [ ] `prompts/<id>/` 与 `runs/<id>/` 里**不存在** RUBRIC / READING / key_facts；
- [ ] 考生 `tool_log.md` 无越界读取、无联网；
- [ ] 重跑 `runs/<id>/compute.py`，`numbers.json` 与答卷数字一致；
- [ ] 抽查 RUBRIC ≥5 个锚点，确认公式号与 `papers_txt` 对得上；
- [ ] 阅卷人确实重跑代码（`_GRADE.md` 里有重跑记录），且扣分都有锚点；
- [ ] 分数、关键错误、结论写入 `RESULTS.md`。
