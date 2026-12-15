# paper_exam · 论文笔试沙盒

> 本目录是 `12_sandbox/` 下的一个**子专栏**。父专栏的愿景与原则见 [`../README.md`](../README.md)，
> 本目录只是在那个框架里加一种**不同裁判方式**的沙盒。

---

## 它和 `12_sandbox/` 的关系

父专栏的沙盒是**编译器裁判**：把数学陈述翻译成 Lean 4，`0 error + sorry=0` 才算 certified。
本目录的沙盒是**量规裁判**：把论文改造成一份可批改的书面答卷，按锚定原文公式编号的 100 分量规逐点给分。

两者测的不是同一件事：

| | 父专栏（`12_sandbox/`） | 本目录（`paper_exam/`） |
|---|---|---|
| 裁判 | Lean 4 编译器 | 100 分量规（人/agent 逐点判） |
| 测什么 | 能不能把陈述**形式化**、把证明**补完整** | 能不能从输入**一步步推出**输出 |
| 对错 | 机器可判定 | 机器可复现（代码）+ 人可复核（锚点） |
| 输出 | `certified` / `gap` | 分数 + 逐点批改单 + 记号对照表 |
| 底本要求 | 有可形式化的定理陈述 | 有输入→检查点→输出的推导链 |

**互补**：能通过 `paper_exam` 的推导，不一定能形式化；反过来也一样。
两条合起来才是「数学沙盒」的完整面。

---

## 为什么要有这一种

父专栏的 README 里写「把前沿数学做成大模型可以反复跑、编译器可以判对错的环境」。
但**编译器只能判形式化的那一半**。物理/几何论文里大量结论目前无法形式化（甚至没有一致的记号体系），
而那恰恰是模型最容易"背出漂亮结果、却接不上推导"的地方。

`paper_exam` 用三条硬约束补这一半：

1. **数值 + 代码可复现**：每个数必须由 `compute.py` 从输入机械算出，重跑逐字节一致；
2. **锚定公式编号的量规**：每个扣分必须指到论文的某个公式/行，没有锚点的扣分无效；
3. **测谎仪**：曲线-周期自洽、模形式变换、指标求和规则——错的推导会在自检里露馅。

---

## 目录

```
paper_exam/
├── README.md              # 本文件
├── METHODOLOGY.md         # 方法论：怎么把论文拆成沙盒（含「约定块」硬规则）
├── DECISIONS.md           # 为什么这么规划：11 条决策，每条写 问题/选择/代价/何时会改
├── SCHEDULE.md            # 排期：16 篇的难度分档与四批计划
├── ACCEPTANCE.md          # 本轮验收单：隔离检查、重跑、锚点、记号对照
├── INCIDENTS.md           # 问题台账：论文自身的错、量规的自我修正、流程缺陷
├── DISCLAIMER.md          # 版权边界
├── LICENSE.md             # 代码 MIT + 文本 CC BY 4.0
├── CONTRIBUTING.md        # 三类反馈入口
├── index.json             # 全量索引
└── sandboxes/<id>/        # 每条沙盒一个目录
```

每条沙盒含：`PROMPT.md`（零公式题面 + §0.5 记号约定）、`RUBRIC.md`（量规）、
`READING.md`（作者精读，含答案）、`answer_sheet.md` + `compute.py` + `numbers.json` + `tool_log.md`（盲考答卷）、
`GRADE.md`（逐点批改单）、`verify.py`（独立复核脚本）、`meta.json`。

---

## 已有沙盒

九条（v0.5.0）：

| id | 论文 | 难度 | 盲考得分 |
|---|---|---|---:|
| `bm1610_framed_bps` | Brennan–Moore, *A Note on the Semiclassical Formulation of BPS States in 4d N=2 Theories*（arXiv:1610.00697） | 中 | **79.5** |
| `mn1711_ad4` | Moore–Nidaiev, *The Partition Function of Argyres-Douglas Theory on a Four-Manifold*（arXiv:1711.09257） | 中高 | **51.5** |
| `06_martone_sw` | Martone, *The constraining power of Coulomb Branch Geometry*（arXiv:2006.14038） | 中高 | **82** |
| `sw_9407087` | Seiberg–Witten, *Electric-Magnetic Duality, Monopole Condensation, and Confinement*（hep-th/9407087） | 高 | **69** |
| `sy0363_scft_orbifold` | Heckman–Morrison–Vafa, *On the Classification of 6D SCFTs and Generalized ADE Orbifolds*（arXiv:1312.5746） | 高 | **87.25** |
| `sy0516_moduli_rs` | Giacchetto–Lewański, *Les Houches lecture notes on moduli spaces of Riemann surfaces*（arXiv:2410.13273） | 中高 | **76** |
| `sy0523_elliptic_qft` | Berwick-Evans, *Elliptic cohomology and quantum field theory*（arXiv:2408.07693） | 中高 | **83.05** |
| `sy0101_mirror_tst` | Alim, *Lectures on Mirror Symmetry and Topological String Theory*（arXiv:1207.0496） | 中高 | **72.3** |
| `witten1510_topo` | Witten, *Three Lectures On Topological Phases of Matter*（arXiv:1510.07698v2） | 中 | **96** |

前六条是较早的批次（其中 `06_martone_sw` / `sw_9407087` 早于三阶段流水线，**题面缺 §0.5 记号约定**，
已在 2026-12-14 补写，见 `INCIDENTS.md` INC-0008）；`sy0523` / `sy0101` 来自仓库 `08_source_code` 存量工程的分诊
（`TRIAGE_QUEUE.md` A 类）。`witten1510_topo`（2026-12-15，v0.5.0）是新增的凝聚态/拓扑物相主题，
含 QWZ、Haldane、Weyl 晶格、六味 Dirac 畴壁与分数量子霍尔五组可独立重算的数值检查。

**后两条是本目录的前身**（2026-12-12 的单篇实验，早于 author→solver→grader 三阶段流水线），
它们也是整套方法论的来源：`sw_9407087` 那次"给不给评分标准，分数从 100 掉到 69，掉的 31 分全在推导"
直接催生了"数值可复现 + 几何自洽"双测谎仪的设计。

## 已知会推翻的东西

- **量规是公开的**，所以这两条沙盒不适合再当"没被污染"的干净盲考。干净盲考请用新选的文章。
- `mn1711` 有一次**受污染的历史运行**（题面漏了两个答案提示），已改名
  `answer_sheet_contaminated.md` 一并公开——因为它恰好证明了"一个提示就能改掉整条曲线"。
- 本轮查出一条论文排印错（`bm1610` 的 (5.18)），四路独立核算，复核脚本
  `_verify/` 与译本译注均引用同一份证据。详见 `INCIDENTS.md` INC-0001。

---

## 与仓库其它部分的关系

- **不打包译文原文**：遵守 `12_sandbox/README.md` §许可 的 clean-room 口径。
  本目录已有的一份中译（1610 的译文）**留在 `08_source_code/` 的译本工程里**，本目录只引路径、不复制。
- **不发布原文 PDF / 页图**：本目录零二进制文件。
- **不另造术语**：题面与量规里的术语，凡与 `01_corpus_zh/数语规范/TERMS.tsv` 冲突的，以规范为准。

---

## 魔搭（ModelScope）镜像

数据集页：<https://modelscope.cn/datasets/lzxSUSY/shuyi-paper-sandboxes>

本仓库仍为唯一真相源；魔搭上是同一份内容的镜像（全量发布，public，CC-BY-4.0）。

---

**交接必读**：[`HANDOVER.md`](HANDOVER.md) —— 完整工程方法论（四阶段流水线、脚本速查、发布流程、踩过的坑、当前状态与待办）。
