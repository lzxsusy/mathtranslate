# 几何 Langlands 讲座 · 每日翻译计划（2026-11）

> 日期：2026-11-28 ｜ 状态：D1 已完成（28 页）｜ D2 起按队列推进 ｜ 每天 23:06（Asia/Shanghai）启动
> 来源包：`C:\Users\admin\xwechat_files\wxid_x0ix6rgox7aq22_4797\msg\file\2026-11\几何朗兰兹纲领讲座资料合集_1(1).zip`
> 解压暂存：`C:\Users\admin\Downloads\几何朗兰兹讲座合集_2026-11\`
> 底本库：`C:\Users\admin\Desktop\数译发布\langlands_src\`（PDF 不入仓）
> 机器可读：`_meta/几何Langlands讲座清点.tsv`（18 条）、`_meta/每日翻译计划.tsv`（10 条 + 1 排除）
> 配套：`04_playbook/28_几何Langlands文献缺口盘点_2026-11.md`、`04_playbook/02_文献引进标准.md`
>
> **2026-11-30 更新（两批）**
>
> ① **Gaitsgory 课程讲义**（Math 221/224/267y 与 2011–12 研讨班，26 个文件 / 388 页，仓库此前全无）→ 合并为 5 个工程
> **SY02-64…68**，队列 seq 12–16；其中 SY02-64（Math 267y《几何表示论》61 页）已于当日译完交付（70 页）。
> 清点、缺口分层与选型理由见 `04_playbook/34_Gaitsgory课程讲义清点与排期_2026-11.md`。
>
> ② **Langlands 论文合集**（87 个 PDF / 86 唯一 / 23 分类，按 arXiv 关键词批量检索而来）→ 逐篇核过后**只收 10 篇**
> （46 篇误命中或价值过低、4 篇已译、26 篇进候选池），合并为 6 个工程 **SY02-69…74**（406 页），队列 seq 17–22，
> 插在 SY02-64 之后、BSV 长篇（SY02-60）之前。详见 `04_playbook/35_Langlands论文合集清点与排期_2026-11.md`。
>
> 两批之后本文 §4 的旧日期作废：**以 `_meta/每日翻译计划.tsv` 的 `start_date` 为准**（`seq` 是稳定编号，不是执行顺序；
> 行已按 `start_date` 排序）。GLC 系列（SY02-53 → 54 → 55）保持连续，教学层剩余四卷（SY02-80…78）整体后移到 BSV 之后。

## 0. 结论（先看这五条）

1. **清点口径**：zip 里 19 个 PDF，去掉 Ben-Zvi 两份同文，**18 篇唯一文献**；其中 **8 篇仓内已译**，**9 篇待译**，**1 篇排除**。
2. **筛选结论**：18 篇中 **8 篇已译、9 篇待译建议译、1 篇排除**（Witten 的 PIRSA 幻灯片，83 页几乎无文字层，按“幻灯片一票否决”）。
3. **最高价值两件**：GLC V（62 页，P0，证明主线收官）与 BSV《Relative Langlands Duality》（474 页，P1，相对 Langlands 奠基长文）。前者 3 天，后者 30 天连载。
4. **排期逻辑**：先用 5 个短篇（32/30/16/17/19/23 页）建立术语与译名，再攻 P0 与 95 页路线图，最后进 474 页长篇；**短篇当天收，长篇按天连载**，不硬塞“一天一篇必须完”。
5. **D1 已完成**：`SY02-51_规范理论与朗兰兹对偶（Frenkel Bourbaki 1010）`，32 页原文，2026-11-28 交付 28 页译注本；与已译 Kapustin–Witten（SY02-37）、Frenkel CFT（SY03-21）正好凑成“物理三连”。

## 1. 清点：18 篇唯一文献

| # | 文献 | 作者 | 页 | 仓内状态 | 工程 |
|---|---|---|---|---|---|
| 1 | Lecture notes for an introductory course on the Langlands program | Anschütz | 103 | 已译 | SY02-38 |
| 2 | Relative Langlands Duality | Ben-Zvi–Sakellaridis–Venkatesh | 451/474 | 待译 | 拟 SY02-60 |
| 3 | What is the Geometric Langlands Correspondence about? | Ben-Zvi | 34 | 已译 | SY02-10 |
| 4 | From local class field to the curve and vice versa | Fargues | 16 | 待译 | 拟 SY02-56 |
| 5 | Lectures on the Langlands Program and Conformal Field Theory | Frenkel | 128 | 已译 | SY03-21 |
| 6 | Gauge Theory and Langlands Duality | Frenkel | 32 | 已译 | SY02-51 |
| 7 | Proof of the Geometric Langlands Conjecture I | Gaitsgory et al. | 43 | 已译 | SY02-35 |
| 8 | Proof of the Geometric Langlands Conjecture V | Gaitsgory–Raskin | 62 | 待译 | 拟 SY02-53 |
| 9 | Outline of the Proof … for GL2 | Gaitsgory | 95 | 待译 | 拟 SY02-55 |
| 10 | Generalities on DG Categories | Gaitsgory | 17 | 待译 | 拟 SY02-57 |
| 11 | Categories over the Ran Space | Gaitsgory | 19 | 待译 | 拟 SY02-58 |
| 12 | Stacks | Gaitsgory | 23 | 待译 | 拟 SY02-59 |
| 13 | Electric-Magnetic Duality and the Geometric Langlands Program | Kapustin–Witten | 236 | 已译 | SY02-37 |
| 14 | Relative Langlands Duality（LAWRGE 2024 讲义） | LAWRGE 2024 | 73 | 已译 | SY02-15 |
| 15 | Introduction to Geometric Langlands（Yale 2025） | Raskin | 74 | 待译 | 拟 SY02-54 |
| 16 | Geometric Langlands（Bourbaki 1252） | Scholze | 56 | 已译 | SY02-45 |
| 17 | Geometric Langlands From Six Dimensions | Witten | 30 | 待译 | 拟 SY02-52 |
| 18 | Gauge Theory, Geometric Langlands, and All That | Witten | 83 | 排除 | — |

### 1.1 三个必须记住的版本坑

- **GLC V**：zip 内是 arXiv **v2，54 页**；仓外库 `langlands_src/glc-v-multiplicity-one-2409.09856.pdf` 是 **v3，62 页**。开译必须用 v3，否则页码、编号、证明段落全部对不上。
- **BSV**：zip 内是 2023-07 版 **451 页**；仓外库 `benzvi-sakellaridis-venkatesh-relative-langlands-2409.04677.pdf` 是 2024-09 版 **474 页**。开译用 474 页版，并在 BRIEF 里写明版本。
- **Fargues**：zip 内件 540,672 B 截断损坏（qpdf：`can't find startxref`、`unable to find trailer dictionary`，PyMuPDF 报 0 页）。已从 HAL 下载修复版：`https://hal.science/hal-01216763v2/document`，16 页，存 `Fargues-repaired.pdf`。

### 1.2 去重核查（别把“同系列”当“重复”）

- `SY02-13` 是 Gaitsgory 为《朗兰兹纲领导论》写的第 12 章（13 页），不是 95 页的 GL2 Outline。
- `SY02-27` 是陈麟 2024 年无穷范畴讲义（203 页），不是 Gaitsgory 的 DG 笔记；两者可互补，不构成重复。
- `SY02-44` 是 Gaitsgory《Extended Whittaker Category》（17 页），与 DG / Ran / Stacks 同属“Notes on Geometric Langlands”系列；**这是三连笔记值得译的连续性理由**。
- `SY02-47` 是 Raskin 2025-07 五讲的 18 页笔记（Lin Chen 记录），与 Yale Fall 2025 的 74 页课程**不是同一份**。

## 2. 筛选标准

按 `04_playbook/02_文献引进标准.md` 的三层闸门：

1. **体裁闸门**：<3 页摘要、访谈、科普、幻灯片一票否决。Witten 的 PIRSA 幻灯片在此被排除。
2. **重复闸门**：已有中译、或仓内已有同一底本 → 不收。本包 7 篇已译，全部跳过。
3. **技术密度闸门**：定义—定理—证明链完整，或对主线有不可替代的解释力。

10 分卡五维（各 0–2）：原创性、技术密度、体量、不可替代、可用性；加分最多 +1。
**≥6 进第一批，4–5 备选，<4 不收。** 本计划对“不可替代”的口径是：仓内无同题中译，且不是已译工程的导引/缩写/同文。

## 3. 评分与结论

| 文献 | 原创 | 密度 | 体量 | 不可替代 | 可用 | 加分 | 总分 | 结论 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| GLC V | 2 | 2 | 1 | 2 | 2 | +1 | **10** | 建议译（P0） |
| BSV | 2 | 2 | 2 | 2 | 2 | 0 | **10** | 建议译（P1，长篇） |
| Frenkel Bourbaki | 1 | 2 | 1 | 2 | 2 | +1 | **9** | 建议译（首篇） |
| Witten 六维 | 2 | 1 | 1 | 2 | 2 | +1 | **9** | 建议译 |
| Raskin Yale 2025 | 1 | 2 | 1 | 2 | 2 | +1 | **9** | 建议译 |
| Gaitsgory Outline GL2 | 1 | 2 | 1 | 2 | 2 | 0 | **8** | 建议译 |
| Ran Space | 2 | 2 | 1 | 1 | 2 | 0 | **8** | 建议译 |
| DG Categories | 1 | 2 | 1 | 1 | 2 | 0 | **7** | 备选（工具链） |
| Stacks | 1 | 2 | 1 | 1 | 2 | 0 | **7** | 备选（工具链） |
| Fargues | 1 | 1 | 1 | 2 | 2 | 0 | **7** | 备选（侧翼） |
| Witten PIRSA 幻灯片 | 1 | 0 | 2 | 1 | 0 | 0 | **4** | **排除** |

**逐条理由（只写“为什么值/不值”，不写套话）：**

- **GLC V（10）**：几何 Langlands 证明五部曲的第五部，重数一定理是“证明完成”的最后一环；仓内只有 GLC I，缺这一环，主线不闭合。作者群与 GLC I 重叠，术语可复用。唯一要注意：用 v3。
- **BSV（10）**：相对 Langlands 的奠基长文，把周期、L-函数、对偶群放进同一框架；仓内 SY02-15 只是 LAWRGE 的 73 页导引，**不是这 474 页正文**。篇幅大，但价值最高，值得 30 天连载。
- **Frenkel Bourbaki（9）**：用规范场论语言重述几何 Langlands：'t Hooft 算子、S-对偶、Kapustin–Witten 的物理图像；32 页，Bourbaki 体例，定义—定理—证明链完整。与 SY02-37（236 页 KW）和 SY03-21（128 页 CFT）形成“物理三连”，首篇最合适。
- **Witten 六维（9）**：从 6d (2,0) 理论紧化到 4d 的视角，解释 GLC 的物理来源；30 页，概念密度高，与 KW 的 4d 电磁对偶互补。不是严格证明，但“为什么是这组对象”讲得最清楚。
- **Raskin Yale 2025（9）**：当前最新的几何 Langlands 课程讲义，从基本定义到 GLC 陈述与证明思路；74 页，教学层，适合作为入门与术语校准。多名 scribe 记录，需在 BRIEF 里注明“课程笔记，非作者定稿”。
- **Gaitsgory Outline GL2（8）**：2014 年的 GL2 证明路线图，部分已被 2024 五部曲取代，但它是理解“为什么这样构造”的最佳历史文本；95 页，具体到 GL2，适合与 GLC I/V 对照读。**不是 P0，但很值。**
- **Ran Space（8）**：Ran 空间上的范畴是 factorizable sheaves / chiral homology 的技术核心；19 页，短，且与已译 SY02-44 同系列，工具链连续性最好。
- **DG Categories（7）**：DG 范畴的快速入口；17 页。仓内 SY02-27 已覆盖无穷范畴，但这本是 GLC 语境的 DG 版本，作为工具书值得补，优先级低于 Ran。
- **Stacks（7）**：DG 栈的定义与例子；23 页。同理，工具链补全，单独读价值一般，三连读才有用。
- **Fargues（7）**：从局部类域论到曲线，p-进几何侧翼的导引；16 页，短。它不直接服务 de Rham 主线，但能补 SY02-26 只译 Fargues–Scholze 第 I 章的缺口；作为侧翼备选。
- **Witten PIRSA（4）**：83 页幻灯片，文字层几乎为空（第 1 页只有标题和 PIRSA 链接），按体裁闸门一票否决；不因作者名气破例。

## 4. 每日队列（10 篇，46 天）

| 序 | 开工日 | 天数 | 工程 | 文献 | 页 | 状态 |
|---:|---|---:|---|---|---:|---|
| 1 | 2026-11-28 | 1 | SY02-51 | Frenkel《规范理论与朗兰兹对偶》 | 32 | **已完成（28 页）** |
| 2 | 2026-11-29 | 1 | SY02-52 | Witten《从六维看几何朗兰兹》 | 30 | 排队 |
| 3 | 2026-11-30 | 3 | SY02-53 | GLC V《重数一定理》 | 62 | 排队 |
| 4 | 2026-12-03 | 3 | SY02-54 | Raskin《几何朗兰兹导论》 | 74 | 排队 |
| 5 | 2026-12-06 | 4 | SY02-55 | Gaitsgory《GL2 证明纲要》 | 95 | 排队 |
| 6 | 2026-12-10 | 1 | SY02-56 | Fargues《从局部类域论到曲线》 | 16 | 排队 |
| 7 | 2026-12-11 | 1 | SY02-57 | Gaitsgory《DG 范畴》 | 17 | 排队 |
| 8 | 2026-12-12 | 1 | SY02-58 | Gaitsgory《Ran 空间上的范畴》 | 19 | 排队 |
| 9 | 2026-12-13 | 1 | SY02-59 | Gaitsgory《栈》 | 23 | 排队 |
| 10 | 2026-12-14 | 30 | SY02-60 | BSV《相对朗兰兹对偶》 | 474 | 排队（长篇） |

**排期规则：**

- **短篇当天收**：≤32 页的篇目，一个夜间档完成；没完成不硬切，状态改“进行中”，次日继续。
- **长篇按天连载**：GLC V（3 天）、Raskin（3 天）、Outline（4 天）、BSV（30 天）。长篇期间不另起新篇，避免术语和上下文断裂。
- **BSV 拆三个工程**：按章拆成 `SY02-60A/B/C`（第 I–III 章 / 第 IV–V 章 / 第 VI–VII 章及附录），每天 16–20 页；具体章界在开工前用 `pdftotext` 的目录页确认。
- **每周日复盘**：检查实际页/天、术语复用率、编译错误；如连续两天完不成，自动把后续篇目顺延，不压缩质量。

## 5. 每天 23:06 的七步流程

> 目标：一个夜间档 4 小时左右；**04:00 硬收工**，未完成写 handoff。质量优先于“当天必须完”。

### 第 1 步 23:06–23:15｜交接与确认

- 读 `_meta/每日翻译计划.tsv`，按 Asia/Shanghai 日期找今天应开的篇目。
- 读该工程 `工程文件/BRIEF.md`、`00_开工必读.md`、`STYLE_GUIDE.md`、`工程文件/work/glossary.tsv`、昨日 `handoff.md`。
- 跑闸门：`python tools/check_memo_gate.py --role <角色>`；不通过就先补，不进入翻译。
- 在 `BRIEF.md` 状态栏写“D<n> 开工”。

### 第 2 步 23:15–23:30｜底本与分块

- 确认版本（GLC V 用 v3、BSV 用 474 页、Fargues 用 HAL 修复版），复制到 `langlands_src/`，记录 SHA256 与页数。
- `python 04_playbook/tools/translate_kit.py prep <pdf> <工程>/工程文件/work --pages-per-chunk 5`
- `python 04_playbook/tools/translate_kit.py budget <工程>/工程文件/work`
- 生成/更新 `工程文件/work/00_契约卡.md`：
  `python 04_playbook/tools/translate_kit.py contract <工程>/工程文件/work`

### 第 3 步 23:30–00:15｜通读与疑点

- 整篇通读（不是逐句译），写 `work/通读笔记.md`：五步逻辑链、每节作用、依赖的前置概念。
- 写 `work/疑点清单.md`：版本差异、记法冲突、疑似笔误、需要查证的引用；**未解决项必须标“待查”，不能带病开译**。
- 跑 G0：`python 04_playbook/tools/translate_kit.py gate <工程>/工程文件/work`；通读/疑点/术语/契约/顺序五项全绿才进第 4 步。

### 第 4 步 00:15–00:45｜术语

- 从全文抽术语，填 `work/glossary.tsv`（外文 / 中文 / 依据 / 状态）。
- 先查 `01_corpus_zh/termbase.jsonl` 和已译同系列工程（GLC I、KW、CFT、SY02-44），**能复用就复用**；新造译名标 `candidate`，在 BRIEF 里写理由。
- 关键译名先定：如 `factorization algebra`、`chiral homology`、`Ran space`、`DG category`、`Hecke eigensheaf`。

### 第 5 步 00:45–03:00｜分块翻译

- 按 5 页/块，逐块写 `源码/chunks/chunk-XX.tex`；每块先读原文整块，再落笔，不逐句机翻。
- 译注用 `\footnote{}` 或边注，标来源等级（A/B/I）；**不把译注写成“我觉得”**。
- 每完成一块，立刻 `xelatex` 编译该块（或整本），把错误消灭在当块，不攒到最后。
- 术语变更回填 `glossary.tsv`，并在 `work/术语变更.md` 记一行“旧→新，原因”。

### 第 6 步 03:00–03:30｜质量闸门

- `xelatex` 三遍，0 error；检查 overfull/underfull 是否在可接受范围。
- `python 04_playbook/tools/translate_kit.py check <工程>/工程文件/work`
- `python tools/check_numbers.py`、`python tools/make_stats.py --check`、`python tools/build_norm.py --check`
- 抽查 3 段：公式编号、定理环境、引用页码与原文一致；不对就回改。

### 第 7 步 03:30–04:00｜回填与发布

- 更新 `工程文件/BRIEF.md` 状态、`CHANGELOG.md`、`RELEASE_REGISTER.csv`（只加本工程一行）。
- 更新 `_meta/文献补遗.tsv`（status/工程号/local_file）与 `_meta/每日翻译计划.tsv`（今日状态、实际页数）。
- 若是新工程：`python tools/build_site.py` 重生成站点；检查 `site/p/index.html` 出现新工程。
- `git add` **只加本工程 + 本计划相关文件**，不要 `git add -A`（仓库本来就有大量未跟踪文档）。
- 提交并推送：`git push atomgit master:main`（AtomGit 主力；Gitee 镜像按需）。
- 写 `handoff.md`：今天做到哪、明天从哪页开始、未解决的疑点、下一个 agent 的第一条命令。

## 6. 首日任务：SY02-51

**目标**：32 页 Bourbaki  exposé 当天完成初译 + 可编译 PDF；至少交付“引言 + 第 1 节”的完整译文，其余块有 handoff。

1. 建目录：`08_source_code/SY02-51_规范理论与朗兰兹对偶/`，从 SY02-35 复制 `工程文件/BRIEF.md`、`STYLE_GUIDE.md`、`源码/main.tex`、`源码/preamble.tex` 的骨架，按需改。
2. 复制底本：`langlands_src/frenkel-gauge-theory-langlands-bourbaki-0906.2747.pdf`（32 页，arXiv:0906.2747v1）。
3. `prep` 到 `工程文件/work/`，分块 5 页/块（7 块）。
4. 通读 + 疑点 + 术语 + 契约卡，过 G0。
5. 逐块翻译；优先保证引言、第 1 节（'t Hooft 算子与 S-对偶）质量。
6. 编译、检查、登记、提交；写 handoff。

**为什么首篇是它**：32 页、独立、Bourbaki 体例完整；与已译 KW（SY02-37）和 CFT（SY03-21）构成物理三连；当天可交付，能立刻验证“每日一篇”的流水线，而不是一上来就陷进 62 页的 GLC V。

## 7. 风险与例外

| 风险 | 处理 |
|---|---|
| 版本拿错（GLC V v2/v3、BSV 451/474） | 开译前在 BRIEF 写“版本 + 页数 + SHA256”；`prep` 后用 `pdfinfo` 复核页数 |
| Fargues zip 件损坏 | 只用 HAL 修复版；BRIEF 注明“zip 件不可用，HAL v2 替代” |
| 课程笔记非作者定稿（Raskin） | BRIEF 标“scribe 记录，非定稿”；译注里保留“原文如此” |
| 幻灯片/无文字层 | 一票否决；不因作者名气破例 |
| 长篇拖垮日更 | 长篇期间不另起新篇；04:00 硬收工；未完成写 handoff，状态改“进行中” |
| 仓库本来 dirty | 提交只挑本工程与本计划文件；推送前 `git status` 复核，绝不 `git add -A` |
| 调度重复触发 | 用 `new` 目标，每天新会话；prompt 自包含，先读本文件再动手 |

## 8. 包外下一阶段（不在本 zip，但仓外库已有）

本包只带来 GLC V，**GLC II–IV 不在 zip 里**，但 `langlands_src/` 已有 PDF。按 28 号文档的 P0 缺口，下一阶段顺序建议：

1. **GLC II–IV**（904 页，P0）：与 GLC I/V 同一主线，术语完全复用；GLC V 译完后立刻接。
2. **AGKRRV**（346 页，P0）：与 GLC 五部曲配套的“纲领性”长文。
3. **Færgeman–Raskin**（64 页，P0）：Whittaker 非消没，短，适合插在长篇之间。
4. **GR25 / Pădurariu–Toda**（P1）：正特征与 Dolbeault 支线，按 28 号文档的入口补。

这四组不写进本 TSV 的 46 天，避免“计划一开始就排到明年夏天”；等 GLC V 交付后，再开 `31_...` 续篇。

## 9. 维护规则

- **每天**：更新 `_meta/每日翻译计划.tsv` 的 `status` 与实际页数；完成一篇就把 `status` 改“已完成”，并在 `note` 写成品页数。
- **每周日**：跑一次 `python tools/make_stats.py --check` 和站点重建；对照计划看偏差；偏差 >2 天就重排后续，不删篇目。
- **每篇开工前**：在 `_meta/文献补遗.tsv` 有则更新、无则新增；`score` 用本文件 §3 的分，不另起一套。
- **每篇交付后**：`RELEASE_REGISTER.csv` 加一行；`BRIEF.md` 状态改“已完成”；`handoff.md` 归档到 `工程文件/work/archive/`。
- **站点**：主页“每日翻译计划”卡片与 `plan.html` 都从两个 TSV 读，**不要手改 site/**；改完跑 `python tools/build_site.py`。

---

**今日第一条命令**（D1，2026-11-28）：

```bash
cd /c/Users/admin/Desktop/数译发布/gitee_shuyi
mkdir -p "08_source_code/SY02-51_规范理论与朗兰兹对偶/工程文件/work"
cp "/c/Users/admin/Desktop/数译发布/langlands_src/frenkel-gauge-theory-langlands-bourbaki-0906.2747.pdf" \
   "08_source_code/SY02-51_规范理论与朗兰兹对偶/工程文件/work/source.pdf"
python 04_playbook/tools/translate_kit.py prep \
   "08_source_code/SY02-51_规范理论与朗兰兹对偶/工程文件/work/source.pdf" \
   "08_source_code/SY02-51_规范理论与朗兰兹对偶/工程文件/work" --pages-per-chunk 5
```
