# 术语标准性审计与修订记录（TERMINOLOGY_AUDIT）

> 任务：task-16｜执行：terminology-fixer｜日期：2026-12-15
> 结论：全稿「相干层 / 相干 sheaf / 相干 sheaves」已清零，统一为「凝聚层」；IndCoh/归纳凝聚层、可构造层、叠、Hecke 特征层、D-模等已按仓库术语标准统一；`qa.py --strict` 与 `verify_structure.py` 源侧均为 0 issue。**18:31 已重建并经 `FINAL_VERIFICATION.md` §12 独立复核**（18:50–18:55）：`deliverables/` md/pdf、`build/` 与 `datasets/encyclopedia/pages/geometric-langlands-physics.md` 均已同步为修订后文本（旧词 0、新词正常、207 页、新哈希）；18:31 版为当时最终交付版（历史对照）。**20:16 发布元数据状态修订后重建（v3，当前交付）**：仅 YAML `status: reviewed`/`reviewed_by: [lead]`/`reviewed_on: 2026-12-15` 与 PDF 时间戳变化；当前 md `3e7bd06d…`/759,036 B、pdf `83d952fb…`/23,187,677 B、207 页；PDF 术语检索计数不变（旧词 0、`凝聚层` 37、`叠` 89、`Hecke 特征层` 105、`本征膜` 270）；18:31 哈希（`af4972d8…`/`4dfe6ef3…`）为历史对照。重建与复核详情见 §6.3/§6.4，v3 见 §6.5；当前交付记录见 `DELIVERY.md` §5.1、`ACCEPTANCE.md` §6.6、`FINAL_VERIFICATION.md` §13。

## 1. 审计范围与写入边界

- **正文**：`chapters/00_front.md`、`01_start_duality.md`、`02_hitchin_mirror.md`、`03_branes.md`、`04_physics_to_glc.md`、`05_quantum_6d_status.md`、`06_ramification_appendices.md`、`07_appendix_lit_figs.md`。
- **规范**：`工程文件/STYLE.md`（§3 新增层论/stack/D-module 术语条；§9 新增本次修订记录）。
- **新建**：本文件 `工程文件/TERMINOLOGY_AUDIT.md`。
- **未改**：`assemble.py`、`build/`、`deliverables/`、`DELIVERY.md`、`ACCEPTANCE.md`、`sources.tsv`、`SOURCE_INDEX.json`、`qa.py`、`verify_structure.py`、既有综述与百科派生页；未运行 `assemble.py`。（以上为 18:20–18:22 术语修订时的写入边界；随后 toolsmith 于 18:31 重建、final-inspector 于 18:50–18:55 独立复核、release-editor 于 19:13 回填 `DELIVERY.md`/`ACCEPTANCE.md`/本文件，均见 §6.3–§6.4。）
- **依据文件（只读）**：
  - `01_corpus_zh/数语规范/TERMS.tsv`（仓库冻结/候选术语库）；
  - `01_corpus_zh/数语规范/几何Langlands术语表_v2.tsv`（几何 Langlands 术语规范 v2）；
  - `01_corpus_zh/数语规范/术语对齐声明.md`；
  - 既有综述 `datasets/encyclopedia/pages/geometric-langlands.md`、`kapustin-witten.md`（参考，不盲从）；
  - 源 PDF：`工程文件/audit_tmp/pdfs/W08.pdf`（仅核 03:288 转述）。

## 2. 术语裁定与依据

| 英文/原稿写法 | 定稿 | 仓库依据 | 备注 |
|---|---|---|---|
| coherent sheaf / coherent sheaves | **凝聚层** | `TERMS.tsv` T0316/T0317/T0318/T0319（coherent sheaf/sheaves → 凝聚层，A/B/I 级）；`几何Langlands术语表_v2.tsv` 第 72 行「coherent sheaf=凝聚层……弃相干层」 | 首现 01:88 括注 `coherent sheaf`；不得写「相干层 / 相干 sheaf / 相干 sheaves」 |
| quasi-coherent sheaf / QCoh | **拟凝聚层** | `TERMS.tsv` T1563/T1564/T1579（quasi-coherent/sheaves → 拟凝聚/拟凝聚层）；v2 第 73 行 | 原稿无「拟相干」；全稿仅 00:43 首现 QCoh 处括注；未出现「拟凝聚层」一词，本次补首现括注 1 处 |
| ind-coherent sheaf / IndCoh | **归纳凝聚层**（`IndCoh` 记号保留） | `TERMS.tsv` T0996/T0997（ind-coherent sheaf/sheaves → 归纳凝聚层，A/I 级）；v2 第 74 行「ind-coherent sheaf=归纳凝聚层……弃『导出凝聚层』」；`术语对齐声明.md` §21 以 IndCoh=归纳凝聚层为例 | 首现 01:21 括注 `ind-coherent sheaves`；`IndCoh`、`IndCoh_{Nilp}` 作为公式记号保留；05 所引 `IndCoh_N` 为 BENZVI26 记号（$N$ 指幂零锥），与 `IndCoh_{Nilp}` 同义，STYLE 已注明 |
| constructible sheaf | **可构造层** | `TERMS.tsv` T0388（constructible sheaf → 可构造层，B 级 frozen）；04 已用「可构造层」7 处 | 05:153 原「构造层」改「可构造层」；06:206「构造层范畴」是动词「构造」+「层范畴」，改为「构造相应的层范畴」以消歧 |
| stack | **叠** | `TERMS.tsv` T1879/T1880/T1881（stack → 叠，A/B/I 级）；v2 第 94 行「stack=叠……弃『栈』」；`术语对齐声明.md` §37 | 02 原全用「栈」17 处、06:269 1 处；统一「叠」；05:243「堆/叠结构」改「叠结构」 |
| sheaf（一般） | **层** | `TERMS.tsv` 多条（skyscraper sheaf=摩天层、ideal sheaf=理想层、locally free sheaf=局部自由层等）；STYLE §3 | 中文行文不写裸词 `sheaf`；仅在原文英文引文、图内英文标签、书名、术语表英文列与必要首现括注保留 |
| Hecke eigensheaf | **Hecke 特征层** | `TERMS.tsv` T0896–T0900（Hecke eigensheaf → Hecke 特征层，A/B/I 级）；v2 第 54 行「弃『本征层』」 | 05/06 原「本征层」8 处、04:209 简称「特征层」2 处已统一；保留 01:25/27、03:210/212、04:257 的图内英文 `Hecke Eigensheaf/eigensheaf` |
| skyscraper sheaf | **摩天层**（首现可括注 `skyscraper sheaf`） | `TERMS.tsv` T1792/T1793（skyscraper sheaf → 摩天层，B 级） | 02:338 为图内英文标签「skyscraper sheaf」，保留；03:51 原「摩天层、skyscraper sheaf 与理想层」改为「摩天层（skyscraper sheaf）与理想层」 |
| Chan–Paton sheaf | **Chan–Paton 层（Chan–Paton sheaf）**，后文「Chan–Paton 层」 | 任务要求；STYLE §3 定规范 | 首现中文行文 03:168 作「Chan–Paton 丛或层（Chan–Paton sheaf）」；03:166/168 图内英文引文与 03:190/194 中文说明分别处理 |
| D-module | **D-模** | `几何Langlands术语表_v2.tsv` 第 70 行（D-module=D-模）；STYLE §3 | 03:288 中文转述「D-module 而非 A-brane」改「D-模而非 A-膜」；图内 `D-modules on Bun_G`、术语表英文列、书名 `D-modules` 保留 |
| local system | **局部系统** | v2 第 83 行（local system=局部系统）；STYLE §3 | 全稿无英文裸词 `local system`；全部已作「局部系统」，未改 |
| perverse sheaf | **反常层**（若出现） | `TERMS.tsv` T1452（perverse sheaf → 反常层，B 级 frozen）；v2 第 68 行 | 全稿无 `perverse`、无「反常层」；仅在 STYLE 列为备用规范 |
| localization / microlocal | **局部化 / 微局部** | 中文数学通行译名；`局部化` 29 处、`微局部` 3 处 | 全部为「Kac–Moody 局部化」「开弦局部化」「局部化到点」与「微局部对应」「Betti/微局部」等标准用法，未改 |
| line bundle | **线丛** | 全稿「线丛」通行；「线束」0 处 | 任务点名的「线束」未出现；未改「线丛」 |

**与既有综述的关系（参考，不盲从）**

- `geometric-langlands.md`：`凝聚层` 26 处、`相干层` 8 处（415、579、631、633、635、1239、1251、1466 行）；`叠` 128 处、`栈` 4 处（1400、1444、1446、1552 行）；`归纳凝聚层` 2 处；无「导出凝聚层」；`局部系统` 134 处。**该综述自身即混用「凝聚层/相干层」「叠/栈」**，与本稿原稿的混用同源。本稿按 `TERMS.tsv`、v2 与多数用法统一为「凝聚层」「叠」；参考综述不在本次写入范围，未修改，建议其维护者另行同步。
- `kapustin-witten.md`：用「叠」4 处，无「相干层」；用「Hecke 特征层」；但把 eigenbrane 写作「特征膜」21 处。**本稿不盲从「特征膜」**：STYLE §3/§9 已冻结「本征膜/本征值」，且全稿「本征膜」「本征值」一致（`特征膜` 0 处、`特征值` 0 处），本次保持不变；「Hecke 特征层」则按参考与术语表统一，并把本稿残留的「Hecke 本征层」改为「Hecke 特征层」。**保留的分歧**：参考用「特征膜」，本稿用「本征膜」；这是 STYLE 已记录的冻结选择，不属本次误译。
- `geometric-langlands.md` 的 `IndCoh` 词条用「归纳凝聚层」，`Coh` 用「凝聚」；与本稿原 04/05 的「归纳凝聚层」一致，与 06 附录 B 原「导出凝聚层范畴」冲突——后者是本次修正对象。

## 3. 检索方法

1. 以备份原稿（临时目录）为基线，对 00–07 逐文件做正则扫描：`相干`、`相干层`、`相干 sheaf/sheaves`、`拟相干`、`拟凝聚`、`归纳凝聚`、`导出凝聚`、`IndCoh`、`ind-coherent`、`coherent`、`可构造`、`构造层`、`堆`、`栈`、`叠`、`stack`、`sheaf/sheaves`、`D-module`、`D-模`、`perverse`、`反常层`、`local system`、`局部系统`、`局部化`、`微局部`、`线束`、`线丛`、`凝聚并消失`、`本征层`、`特征层`、`Hecke 本征层`、`Hecke 特征层` 等。
2. 每条候选逐处读上下文（含图注、图内英文、公式、表格、附录 B 术语表），区分：中文行文中的异译/裸词、原文英文引文或图内标签、书名/术语表英文列、普通动词（「凝聚」「堆砌」「构造」+「层」）。
3. 用带计数断言的脚本做逐文件替换；替换前后行数不变（只改同一行内文字），并逐行生成「原→新」差异；共 **49 行**正文改动。
4. 替换后复扫全部关键词；对残留英文逐条归类（见 §5）；对同义并列、空格、引号与公式做人工核对（如清理 `ind-coherent sheaves` 替换后残留的中英文间空格 7 处）。
5. 对照 `TERMS.tsv`/v2/术语对齐声明与两篇既有综述；运行只读 `qa.py --strict` 与 `verify_structure.py` 源侧检查（见 §6）。

## 4. 修改清单（文件:行号、原→新、依据）

> 行号均为修改后行号；本次正文修改未增删行，行号与修改前一致。统计：正文 8 个文件、**49 行**（下表按类别列 50 行次，其中 03:51 同时含「相干→凝聚」与「skyscraper sheaf」两类改动，去重后 49 行）；STYLE 4 行（40–42、102）；共 53 行改动。

### A. 「相干」→「凝聚」（10 处 / 7 行）

| 位置 | 原（摘录） | 新（摘录） | 依据 |
|---|---|---|---|
| 01:88 | `LocSys` 上的**相干层**范畴 | 上的**凝聚层（coherent sheaf）**范畴 | T0316/T0319；v2；首现括注 |
| 03:47 | 更一般的**相干 sheaf**；`X` 上**相干 sheaves** 的导出范畴 | 更一般的**凝聚层**；`X` 上**凝聚层的**导出范畴 | 同上；同句两处 |
| 03:49 | 以及**相干 sheaf** 的导出范畴（图 6-5 中文图注） | 以及**凝聚层**的导出范畴 | 中文图注，非原英文标签；图内英文未动 |
| 03:51 | 取**相干 sheaf** 的导出范畴；叠上的**相干 sheaf**；一般的**相干 sheaf** 不一定是向量丛 | **凝聚层**（3 处） | T0316/T0319 |
| 07:202 | B-膜与**相干层**/导出范畴 | B-膜与**凝聚层**/导出范畴 | 同上 |
| 07:233 | 开弦 Hilbert 空间与**相干层**/Fukaya 范畴 | 与**凝聚层**/Fukaya 范畴 | 同上 |
| 07:246 | B-膜=**相干层**、A-膜=Fukaya 范畴 | B-膜=**凝聚层**、A-膜=Fukaya 范畴 | 同上 |

### B. sheaf 裸词→「层」/「Chan–Paton 层」（10 行）

| 位置 | 原（摘录） | 新（摘录） | 依据 |
|---|---|---|---|
| 03:31 | 向量丛或更一般的 **sheaf** | 向量丛或更一般的**层（sheaf）** | sheaf=层；首现括注 |
| 03:51 | 例如摩天层、**skyscraper sheaf** 与理想层的推广 | 例如**摩天层（skyscraper sheaf）**与理想层的推广 | 避免「摩天层/摩天层」同义并列；保留英文括注 |
| 03:138 | 非平凡 Chan–Paton 场强或 **sheaf** 复形 | 或**层**复形 | sheaf=层 |
| 03:142 | 作用在由 **sheaf** `U` 描述的膜 | 由**层** `U` 描述的膜 | 同上 |
| 03:158 | 向量丛或 **sheaf** `U` | 向量丛或**层** `U` | 同上 |
| 03:162 | 或 **sheaf** 的纤维 | 或**层**的纤维 | 同上 |
| 03:168 | 只改变 Chan–Paton **丛/sheaf**；带 **sheaf** 复形；改变 **sheaf** 复形的项 | 只改变 **Chan–Paton 丛或层（Chan–Paton sheaf）**；带**层**复形；改变**层**复形的项 | sheaf=层；Chan–Paton 首现括注；同句图内引文 `acts solely on Chan–Paton sheaf` 保留 |
| 03:176 | 其 **Chan–Paton sheaf** 是支撑在 `x` 的摩天层 | 其 **Chan–Paton 层**是…… | 首现后统一中文 |
| 03:190 | Wilson 线把 **Chan–Paton sheaf** 张量上 `E_p`（图 6-12 中文图注） | 把 **Chan–Paton 层**张量上 | 中文图注；图内英文标签保留 |
| 03:194 | 带 **Chan–Paton sheaf** `W` 的零维膜 | 带 **Chan–Paton 层** `W` 的零维膜 | 同上 |

### C. IndCoh / 归纳凝聚层 / 可构造层（11 行）

| 位置 | 原（摘录） | 新（摘录） | 依据 |
|---|---|---|---|
| 01:21 | 带幂零奇异支撑条件的 **Ind-coherent sheaves** | 带幂零奇异支撑条件的**归纳凝聚层（ind-coherent sheaves）** | T0996/T0997；v2「弃导出凝聚层」；首现括注 |
| 02:379 | Whittaker 与 **ind-coherent sheaves** | Whittaker 与**归纳凝聚层** | 同上 |
| 02:389 | Whittaker 与 **ind-coherent sheaves** 的数学路线 | Whittaker 与**归纳凝聚层**的数学路线 | 同上 |
| 05:203 | Eisenstein/抛物诱导、**ind-coherent sheaves** 等纯数学工具 | ……、**归纳凝聚层**等纯数学工具 | 同上 |
| 05:209 | `LocSys` 上的 **ind-coherent sheaves** | 上的**归纳凝聚层** | 同上 |
| 05:235 | （带幂零奇异支撑的 **ind-coherent sheaves**） | （带幂零奇异支撑的**归纳凝聚层**） | 同上 |
| 05:299 | Eisenstein、**ind-coherent sheaves** 等纯数学工具 | ……、**归纳凝聚层**等纯数学工具 | 同上 |
| 06:335 | 术语表 `IndCoh` 行：中文列「导出凝聚层范畴」；解释列「谱侧使用的导出范畴；须带幂零奇点条件」 | 中文列「归纳凝聚层范畴」；解释列「谱侧使用的归纳凝聚层范畴；须带幂零奇异支撑条件」 | 任务指定；T0996/T0997；04:173 用「归纳凝聚层」；「幂零奇异支撑」与 04 统一 |
| 06:336 | `IndCoh` 的**指标**条件 | `IndCoh` 的**下标**条件 | 04:185/491 均称 `Nilp` 为「下标」；此处指 `IndCoh_{Nilp}` 的下标条件 |
| 05:153 | `Bun_G` 上的 D-模/**构造层** | `Bun_G` 上的 D-模/**可构造层** | T0388；04 已统一「可构造层」 |
| 06:206 | 在其上**构造层**范畴并识别对偶群的 Hitchin 纤维化 | 在其上**构造相应的层**范畴并识别…… | 原句为动词「构造」+「层范畴」；加「相应的」消除与术语「构造层」的歧义，不改语义 |

### D. stack→「叠」（11 行；「栈」17+1 处、「堆/叠」1 处）

| 位置 | 原（摘录） | 新（摘录） | 依据 |
|---|---|---|---|
| 02:134 | 真正到**栈**的层面 | 真正到**叠**的层面 | T1879–T1881；v2 弃「栈」；04/05/07 用「叠」 |
| 02:152 | 最后是**栈**的问题；所有 `G`-丛的**栈**；「**栈**/非紧/奇点」 | **叠**（3 处） | 同上 |
| 02:350 | 所有丛的**栈** | 所有丛的**叠** | 同上 |
| 02:358 | 「所有丛的**栈**」；平坦丛的**栈**；一个是模空间、一个是**栈** | **叠**（3 处） | 同上 |
| 02:368 | 所有平坦丛的**栈**；所有 `G`-丛的**栈**；「模空间」与「**栈**」；**栈**的修正 | **叠**（4 处） | 同上 |
| 02:381 | 所有丛的**栈**；**栈**的自同构群 | **叠**（2 处） | 同上 |
| 02:385 | 在 `Bun_G` **栈**上考虑 D-模 | 在 `Bun_G` **叠**上 | 同上 |
| 02:397 | 所有丛的**栈** | 所有丛的**叠** | 同上 |
| 02:428 | 应放在 `Bun_G` **栈**上 | 应放在 `Bun_G` **叠**上 | 同上 |
| 06:269 | §6 四维规范理论与**栈** | §6 四维规范理论与**叠** | 同上；W07 §6 的 stacks 即「叠」 |
| 05:243 | 非紧性、奇点、**堆/叠**结构 | 非紧性、奇点、**叠**结构 | 任务「堆/叠」混用；统一「叠」 |

### E. Hecke 特征层 / D-模（10 行）

| 位置 | 原（摘录） | 新（摘录） | 依据 |
|---|---|---|---|
| 05:157 | 「点 → **本征层**」的代数对应 | 「点 → **特征层**」 | T0896–T0900；v2「弃本征层」；STYLE §3 |
| 05:213 | 「Hecke **本征层**都属于该子范畴」 | 「Hecke **特征层**都属于该子范畴」 | 同上 |
| 05:225 | 「点 → **本征层**」这一物理预言 | 「点 → **特征层**」 | 同上 |
| 05:245 | 比「每个点构造一个**本征层**」丰富得多 | 比「每个点构造一个**特征层**」丰富得多 | 同上 |
| 05:285 | （Hecke 作用、**本征层**、谱分解） | （Hecke 作用、**特征层**、谱分解） | 同上 |
| 06:185 | 一个目标是 Hecke **本征层** | 一个目标是 Hecke **特征层** | 同上 |
| 06:340 | 用来提取 Hecke **本征层**的模型 | 用来提取 Hecke **特征层**的模型 | 同上 |
| 06:341 | Hecke **本征层**的局部形状 | Hecke **特征层**的局部形状 | 同上 |
| 04:209 | 点 `E` 给出**特征层** `F_E`；这些**特征层**的组合 | 点 `E` 给出 **Hecke 特征层** `F_E`；这些 **Hecke 特征层**的组合 | 与 04:191「Hecke 特征层」定义及 STYLE「Hecke eigensheaf=Hecke 特征层」一致 |
| 03:288 | 「**D-module** 而非 `$A$`-**brane** 才是标准右端」 | 「**D-模** 而非 `$A$`-**膜** 才是标准右端」 | W08 §3 p.5 原文为 "not an A-brane ... but a sheaf of D-modules"；此处是中文转述而非逐字英文引文；全稿统一 D-模/A-膜 |

### F. 拟凝聚层首现括注（1 行）

| 位置 | 原（摘录） | 新（摘录） | 依据 |
|---|---|---|---|
| 00:43 | 不是简单的 `QCoh` 版本 | 不是简单的 `QCoh`（**拟凝聚层**）版本 | T1563/T1564/T1579；v2；`QCoh` 全稿首现；原稿「拟相干」0 处，补中文首现 |

### G. STYLE 更新

| 位置 | 修改 | 说明 |
|---|---|---|
| STYLE:40–42 | 新增「层论术语」「`stack` 统一译『叠』」「`D-module` 与 `local system`」三条 | 冻结凝聚层/拟凝聚层/归纳凝聚层/可构造层/叠/Hecke 特征层/Chan–Paton 层/D-模/局部系统/局部化/微局部；列禁写项与保留英文例外 |
| STYLE:102 | 新增「术语标准性（2026-12-15，据 `TERMINOLOGY_AUDIT.md`）」 | 记录本次改动、清零项、保留项与参考综述差异 |

## 5. 未改项、残留英文与可接受项

### 5.1 未改的中文项（按语境判断，不属误译）

| 位置 | 原文 | 理由 |
|---|---|---|
| 03:284 | 一个量子化的磁荷团在 't Hooft 算符位置**凝聚并消失** | 普通动词「凝聚」（condense），不是 coherent sheaf 的「凝聚层」；任务明确勿误改 |
| 02:389 | 在参考文献里**堆砌**物理与数学文献 | 普通动词「堆砌」，与 stack 无关 |
| STYLE:98 | 10 处「不能……也不能……」**堆叠**改写 | 普通动词「堆叠」，与 stack 无关 |
| 06:206 | （已改为「构造相应的层范畴」） | 原「构造层范畴」是动词「构造」+「层范畴」，不是 constructible sheaf；改写只为消除歧义 |
| 05:153 以外的「构造层」 | 无 | 修改后全稿「构造层」8 处全部是「**可**构造层」的子串，无独立「构造层」 |
| 01:25/27、03:210/212、04:257 | 图内/图注英文 `Hecke Eigensheaf`、`Hecke Eigen sheaf`、`Hecke eigensheaf` | 原文/手绘图英文标签，按任务「图注原英文不误改」保留 |
| 02:338、03:51 | `skyscraper sheaf` | 02:338 为图内英文标签；03:51 保留为「摩天层（skyscraper sheaf）」首现括注 |
| 03:51 | `holomorphic V.B. = sheaf of finitely generated O_X-modules` | 图中原文引文，保留 |
| 03:166/168 | `for D-branes, ⊗ acts solely on Chan–Paton sheaf`、`acts solely on Chan–Paton sheaf` | 图内原文引文，保留（03:168 随后中文解释已改「Chan–Paton 层」） |
| 03:208 | `Hecke 特征层（Hecke eigensheaf）` | 中文术语后附英文原名，属必要括注，保留 |
| 02:344、06:332、07:55/332 | `D-modules on Bun_G`、`D-module`（术语表英文列）、书名 `D-modules` | 图内标签、术语表英文列、书名，保留 |
| 06:303/359 | `Hecke eigensheaf`、`fractional Hecke eigensheaf`（术语表英文列） | 术语表英文列，保留 |
| 05:253 | `motives` | 见 5.2；专门术语保留英文 |
| 05:257 | `motives（motivic sheaves）` | 见 5.2；专门术语保留英文 |
| 01:21、01:88、03:31、03:51、03:168 | `ind-coherent sheaves`、`coherent sheaf`、`sheaf`、`skyscraper sheaf`、`Chan–Paton sheaf` | 必要首现括注，保留英文原名 |
| 03:168/190/194 等 | `Chan–Paton 线丛`、`Chan–Paton 丛` | 既有标准译名，保留；未改「线丛」为「线束」 |
| 04:209 | 图中文字 `D$-module`（`$D$-module`） | 图内原文/图注引文，保留；正文已用 D-模 |
| 04:257 | `Hecke eigensheaf / D-module` | 图 7-4 图内英文标签，保留 |

### 5.2 残留英文/可接受项

| 项 | 出现位置 | 判定 | 说明 |
|---|---|---|---|
| `sheaf`/`sheaves` 共 19 处（16 行） | 01:21、01:25、01:27×2、01:88、02:338、03:31、03:51×2、03:166、03:168×2、03:208、03:210、03:212、04:257、05:257、06:303、06:359 | 可接受 | 全部为：必要首现括注 6 处（01:21、01:88、03:31、03:51 摩天层、03:168 Chan–Paton、03:208 Hecke eigensheaf）；图内/图注原文标签与引文 10 处（01:25、01:27×2、02:338、03:51 引文、03:166、03:168 引文、03:210、03:212、04:257）；术语表英文列 2 处（06:303、06:359）；专门术语 `motivic sheaves` 1 处（05:257） |
| `D-module` 共 4 处 | 02:344、06:332、07:55、07:332 | 可接受 | 图内英文标签、术语表英文列、书名（`D-modules`）；中文行文 0 处 |
| `motives` / `motivic sheaves` | 05:253、05:257 | 可接受（建议下版统一） | 动机理论专门术语；仓库术语表无条目，既有综述也未给中文定译；仅 2 行；不属本文核心层论（凝聚/可构造/归纳凝聚）术语链。若下版要译，建议统一为「动机（motives）/动机层（motivic sheaves）」 |
| `stack`、`local system`、`perverse` | 0 处 | 已清零/未出现 | 全稿无英文裸词；`perverse sheaf` 未出现，STYLE 列「反常层」备用 |
| `IndCoh_N` vs `IndCoh_{Nilp}` | 04/06 用 `IndCoh_{Nilp}`；05 用 `IndCoh_N`；01/00 公式用 `IndCoh_{Nilp}` | 可接受（记号变体） | 分别来自 SCHOLZE1252/04 与 BENZVI26/05；`N` 即幂零锥；已定义于 05:209/235、STYLE §3；未改公式，避免误改源记号 |
| `本征膜/本征值` vs 参考综述 `特征膜` | 全稿本征膜/本征值；`kapustin-witten.md` 特征膜 21 处 | 保留本文冻结规范 | STYLE §3/§9 已冻结；全稿一致（`特征膜` 0、`特征值` 0）；参考综述为另一文本，不盲从；本次不改 |
| `轨形`（orbifold） | 00:78、01:78、01:367、02:148/152/154、03:240、04:23/25/31、05:183、06:71、06:358 等 | 标准，未改 | `TERMS.tsv` T1394/T1395/T1396（orbifold=轨形，D 级） |

### 5.3 参考综述残留与构建产物同步（只读项未改；构建产物已于 18:31 重建）

- `datasets/encyclopedia/pages/geometric-langlands.md`：`相干层` 8 处（415、579、631、633、635、1239、1251、1466）、`栈` 4 处（1400、1444、1446、1552）；其 `凝聚层` 26 处、`叠` 128 处。该文件本身混用，建议维护者按同一规范同步为「凝聚层」「叠」；**只读、未改**（`FINAL_VERIFICATION.md` §12.1.4 复核未改）。
- `datasets/encyclopedia/pages/geometric-langlands-physics.md`：本稿的百科派生页；**18:31 重建后已同步为修订后文本**（758,984 B、sha256 `af4972d8…`，与 `deliverables/*.md` 逐字节相同；旧词 0、新词正常）。
- `build/`、`deliverables/`：**18:31 已重建**（md 758,984 B / `af4972d8…`；pdf 23,187,678 B / `4dfe6ef3…`；207 页；旧词 0、新词正常），并经 `FINAL_VERIFICATION.md` §12 独立复核；16:01 首建（术语修订前文本）已被覆盖，仅保留为历史对照（`DELIVERY.md` §5.2、旧日志/旧图备份）。`DELIVERY.md` §5.1/§5.3 与 `FINAL_VERIFICATION.md` §12 已记录新哈希与检索；本文件 §4/§6.1 的源侧计数（18:20–18:22）保持不变。

## 6. 验证结果

### 6.1 关键词计数（修改前 → 修改后，00–07 全文）

| 检索项 | 前 | 后 | 说明 |
|---|---:|---:|---|
| `相干` | 10 | **0** | 4 处「相干层」+ 5 处「相干 sheaf」+ 1 处「相干 sheaves」全部清零 |
| `相干层` | 4 | **0** | 01:88、07:202、07:233、07:246 |
| `相干 sheaf` / `相干 sheaves` | 5 / 1 | **0 / 0** | 03:47/49/51 |
| `拟相干` | 0 | **0** | 原稿无 |
| `拟凝聚` | 0 | **1** | 00:43 首现括注 `QCoh（拟凝聚层）` |
| `导出凝聚` | 1 | **0** | 06:335 表格 |
| `归纳凝聚` | 5 | **14** | 04 原有 5 处 + 新增 9 处（含 06:335 两处「归纳凝聚层范畴」） |
| `栈` | 18 | **0** | 02 17 处 + 06:269 1 处 |
| `堆` | 2 | **1** | 保留 02:389「堆砌」；05:243「堆/叠」已改 |
| `堆/叠` | 1 | **0** | 05:243 |
| `本征层` | 8 | **0** | 05 5 处、06 3 处 |
| `Hecke 特征层` | 96 | **102** | +6：05:213、06:185/340/341 的「Hecke 本征层」4 处 + 04:209 补全 2 处；05:157/225/245/285 的 4 处「本征层」改为「特征层」（不带 Hecke） |
| `特征层` | 98 | **106** | +8：上述 8 处「本征层」全部改为「特征层」 |
| `可构造层` | 7 | **8** | 05:153 原「构造层」并入 |
| 独立 `构造层`（排除「可构造层」） | 2 | **0** | 05:153、06:206 |
| `sheaf`/`sheaves` | 39 | **19** | 全部为首现括注/原文标签/术语表英文列/`motivic sheaves`（见 5.2） |
| `D-module` | 5 | **4** | 03:288 中文转述已改；余 4 处为标签/书名/英文列 |
| `stack` / `local system` / `perverse` | 0 | **0** | 全稿无英文裸词 |
| `线束` | 0 | **0** | 未出现；「线丛」为标准用法，未改 |
| `凝聚并消失` | 1 | **1** | 03:284 普通动词，保留 |
| `叠`（含「折叠/重叠」等普通词） | 71 | **89** | 净增 18（栈→叠）；其中 stack 义 55→73 |
| `D-模` | 156 | **157** | +1：03:288 中文转述的 `D-module` 改为「D-模」；其余原已统一 |

> 说明：`本征膜` 266 处、`本征值` 100 处前后不变（`特征膜`、`特征值` 均为 0），说明本次只动「Hecke 本征层/本征层」这一处非标准写法，未触动已冻结的「本征膜/本征值」体系。18:31 重建后 **PDF 级**检索（旧词 0、新词 37/89/105 等）见 §6.3；源侧与 PDF 计数差异（如 `Hecke 特征层` 源 102 → PDF 105 含 TOC 3 处）见 §6.3 与 `FINAL_VERIFICATION.md` §12.3.1。

### 6.2 命令验证（修改后）

1. `PYTHONIOENCODING=utf-8 python 工程文件/qa.py --strict`：**exit 0，FAIL=0，WARN=0，QA RESULT: PASS**。
   - 图片嵌入 36 张、E.2 索引 36 条、资产 39 张、引用闭包、占位词、结构、美元符奇偶、重叠诊断均通过；
   - 修改前基线同为 exit 0 / FAIL=0 / WARN=0。
2. `verify_structure.py` 源侧（`source_structure` on chapters）：**0 issue，0 warning**；完整 `python 工程文件/verify_structure.py`：**exit 0**（TOC 仍为旧版构建结果，但未改任何标题/编号，TOC 检查 0 issue）。
3. 行数/结构：正文只替换行内文字，8 个文件行数均不变（00=94、01=412、02=429、03=320、04=517、05=320、06=410、07=386）；未新增/删除标题、图注、公式环境、图片嵌入、引用；`$` 奇偶与 qa 检查通过。
4. 备份与差异：修改前全文备份于临时目录；逐行 diff 共 49 行正文 + STYLE 4 行。修改清单与最终 diff 一一对应。
5. **18:31 重建后复跑**（toolsmith，18:30 构建前 / 18:32 构建后）：`qa.py --strict` exit 0、`FAIL=0 WARN=0`、`PASS`；`verify_structure.py` exit 0、0 issue（TOC 检查通过）；日志 `final_check_pages/qa_strict_v2.log`、`verify_structure_v2.log`、`assemble_v2.log`。
6. **18:50–18:55 独立复核**（final-inspector，`FINAL_VERIFICATION.md` §12）：独立复跑 `qa.py --strict`（18:52–18:54）exit 0、`FAIL=0 WARN=0`、`PASS`，`verify_structure.py` exit 0、0 issue；与 toolsmith 日志逐行 diff 无差异；确认 18:31 版为最终交付版、仍可交付、无新问题；详见 §6.3。

### 6.3 18:31 重建后 PDF 级核验与独立复核（历史对照；v3 见 §6.5）

- **构建**：toolsmith 于 **18:31:40–18:31:53 CST** 执行 `assemble.py`（exit 0，xelatex 1 遍，207 页）；`build/main.toc` 16,963 B / sha256 `d772ccf9…`（与 16:01 同哈希）；TOC/书签（122 条）与 16:01 完全一致（11.8 p172、11.9 p173、D.1–D.10 p183–193、F.5 p202、F.6/F.7 p206；无 C.5、无 G/H）。
- **哈希/同步**：md 758,984 B / `af4972d8bd2ca119480bf72a2a66421cdd2dda9122c828e4d26979fe0e07a4d4`；pdf 23,187,678 B / `4dfe6ef363e6aa022e154d0e78ea036688bdb37cb54d08c2f59b13e8ad715cab`；百科派生页 = md（逐字节相同）；`build/main.pdf` = pdf（逐字节相同）；`build/survey_pdf.md` 757,323 B / `461a3dfb…`（按规则独立复算逐字节一致）；`build/body.tex` 835,741 B / `b95c2238…`；`build/main.log` 74,396 B / `32c5a0e4…`。
- **PDF 全文检索**（PyMuPDF normalized；`FINAL_VERIFICATION.md` §12.3.1 独立计数）：旧词 `相干` 0、`相干层` 0、`相干 sheaf` 0、`相干 sheaves` 0、`栈` 0、`本征层` 0、`导出凝聚` 0、`拟相干` 0、`特征膜` 0、`线束` 0；新词 `凝聚层` 37、`拟凝聚` 1、`归纳凝聚` 14、`可构造层` 8、`叠` 89（stack 义 73 + 折叠 12 + 重叠 4）、`Hecke 特征层` 105（TOC 3 + 正文 102）、`特征层` 109、`本征膜` 270（未变）、`本征值` 101（源 100 + TOC 1）、`D-模` 257；`sheaf`/`sheaves` 19、`D-module` 6 为允许语境；`堆砌` 1、`折叠` 12、`重叠` 4 保留；`待回填`/`发布编辑`/`待核`/`TODO`/`占位`/`C.5` 均 0。与 16:01 旧版对照：`相干` 10→0、`相干层` 4→0、`相干 sheaf` 5→0、`相干 sheaves` 1→0、`栈` 18→0、`本征层` 8→0、`导出凝聚` 1→0；`凝聚层` 18→37、`叠` 71→89、`Hecke 特征层` 99→105、`归纳凝聚` 5→14、`拟凝聚` 0→1、`可构造层` 7→8、`特征层` 101→109。
- **版面与目视**（`FINAL_VERIFICATION.md` §12.4）：`main.log` Overfull 1 条 `5.82478pt`（lines 3654–3662；02 §5.5 第 4 条，p71/印刷 70；较 16:01 行号 +2、数值不变）、Underfull 18、Missing 0、`!` 0、LaTeX Warning 0、rerun 0；`v2_*` 与 16:01 渲染比对 9 页 SAME（p1、p4、p5、p190、p195、p201、p202、p204、p205），p18（相干层→凝聚层（coherent sheaf），行内重排无溢出）、p71（栈→叠，5.82pt 段无可见越界）、p196（E.2 图注术语更新，36 行完整）已目视；抽查图见 `final_check_pages/v2_*`（11 张：`v2_p001_cover.png`、`v2_p004_toc_11.8_11.9.png`、`v2_p005_toc_D1-D10_F6-F7.png`、`v2_p071_02_overfull_para.png`、`v2_p190_D71_GR25.png`、`v2_p195_E2_part1.png`、`v2_p196_E2_part2.png`、`v2_p201_F3_part1.png`、`v2_p202_F3_part2.png`、`v2_p204_F5_longpaths_a.png`、`v2_p205_F5_longpaths_b.png`）及 `v1_p018_terms_1601.png`/`v2_p018_terms_1831.png` 新旧对照（`FINAL_VERIFICATION.md` §12.4.1）；无新溢出/重叠/缺页/占位。
- **独立复核结论**（`FINAL_VERIFICATION.md` §12.0/§12.7，18:50–18:55）：18:31 版为**当前最终交付版，仍可交付（发布候选通过）**；无 blocker、无新 major、无新事实/归属/页码错误、无术语误改或新排版溢出；R2-01–R2-06 仍 6/6 关闭、16:45 结论保持；N-1/N-2、m-9/m-10/m-19、M-4 按 `STYLE.md` §9 保留口径不变。`ACCEPTANCE.md` §6.5 与 `DELIVERY.md` §5.1/§5.3 已据以回填。
- 参考综述未同步：`geometric-langlands.md` 仍 `相干层` 8 / `栈` 4（只读未改，见 §5.3）；`kapustin-witten.md` 未改。

> 版本说明（20:35）：本节记录 18:31 术语修订后重建（历史对照）；20:16 发布元数据状态修订后重建（v3，当前交付）的哈希/页数/检索计数见 §6.5。

### 6.4 残留风险（18:31 重建后更新；v3 当前交付见 §6.5）

- **构建产物已更新并复核**：`deliverables/` md/pdf、`build/`、百科派生页已于 18:31 重建为修订后文本，并经 `FINAL_VERIFICATION.md` §12 独立复核（旧词 0、新词正常、207 页、TOC 不变、无新溢出）；16:01 旧文本已被覆盖，仅作历史对照。不再存在「构建产物未更新」风险。当前交付为 **20:16 v3**（§6.5：仅 YAML `reviewed` 元数据与 PDF 时间戳变化，正文/术语/版式与 18:31 一致；`FINAL_VERIFICATION.md` §13 记录同步）；18:31（`af4972d8…`/`4dfe6ef3…`）与 16:01 哈希为历史对照。
- **参考综述未同步（只读，未改）**：`geometric-langlands.md` 仍有「相干层」8 处、「栈」4 处（`FINAL_VERIFICATION.md` §12.1.4 复核未改）；不属本次交付缺陷，建议其维护者按同一规范同步；`kapustin-witten.md` 未改。
- **`motives（motivic sheaves）`**：05:253/257 共 2 行保留英文；仓库术语表无定译；如用户要求全中文，下版可统一为「动机（motives）/动机层（motivic sheaves）」。
- **`IndCoh_N` 与 `IndCoh_{Nilp}` 记号并存**：分别源自 BENZVI26/05 与 SCHOLZE1252/04；`N` 即幂零锥；已在 05:209/235 与 `STYLE.md` §3 说明同义，未改公式。
- **参考综述 `特征膜` vs 本文 `本征膜`**：`STYLE.md` §3/§9 已冻结「本征膜/本征值」；本稿 `特征膜` 0、`本征膜` 270（PDF）；参考综述 `kapustin-witten.md` 用「特征膜」21 处，属另一文本，不盲从；如未来统一需单独全稿改名任务。
- **允许残留英文/普通词**：`sheaf`/`sheaves` 19 处（首现括注/图内标签/术语表英文列/`motivic sheaves`）、`D-module` 6 处（图内标签/术语表英文列/书名）；`堆砌` 1、`折叠` 12、`重叠` 4、`凝聚并消失` 1 为普通词保留；均见 §5.1/§5.2。
- **归档未做**：`papers/PHYS-GLC-SURVEY/`、百科派生页 `geometric-langlands-physics.md`、39 张 glp 资产均 `??` 未跟踪（分支 `master`）；发布前需 lead/维护者 `git add` 提交或整目录归档；`audit_tmp/pdfs/` 第三方源 PDF 不随成品再分发。
- 未逐条回核所有源 PDF（本次术语审计以仓库术语表与既有综述为主要依据；仅 03:288 回核 W08 §3 p.5）；`FINAL_VERIFICATION.md` §12.8 未重读全部 41.5 万字符正文、未重放 `assemble.py`、未重新回核 F09/KW06/GW21/W08 源 PDF（R2 相关行不在 49 行修改内）。

---

### 6.5 20:16 发布元数据状态修订后重建（v3）核对（当前交付）

> 背景：repo-publisher 于 20:01 将 `assemble.py` YAML 的 `status: draft→reviewed`、新增 `reviewed_by: [lead]`、`reviewed_on: 2026-12-15`（version 1.0.0 不变）；toolsmith 于 **20:16:30–20:16:42 CST** 重建（v3，207 页）；`FINAL_VERIFICATION.md` §13（20:35，release-editor 记录同步，非独立内容审校）确认；`ACCEPTANCE.md` §6.6、`DELIVERY.md` §5.1 已同步。**结论：v3 为当前最终交付版，仍可交付；正文/术语/版式与 18:31 一致，PDF 术语检索计数不变。**

- **变更范围**：仅 YAML 元数据 +3 行/+52 B（md 2,916→2,919 行、758,984→759,036 B；YAML 之后正文与 18:31 逐字节一致，body identical True）；PDF 仅 `creationDate`（18:31:52→20:16:41）与文件哈希变化；逐页文本差异 0、书签 122/122 相同、12 页渲染（p1/p4/p5/p18/p71/p190/p195/p196/p201/p202/p204/p205）与 18:31 逐像素一致。
- **当前交付哈希/页数**：md **759,036 B** / `3e7bd06d82f5d0989a156615c3fe107f186619cfc7bac6c898d9633486a240`；pdf **23,187,677 B** / `83d952fb9d81b7d89e8897252680d24cabdd0090f743040f9d2aef92c6df6c15`；**207 页**、122 书签；`main.toc` `d772ccf9…`、`survey_pdf.md` `461a3dfb…`、`body.tex` `b95c2238…` 同 18:31；`main.log` `9dd7d73f…`（仅时间戳差异）；百科派生页 = md（同哈希）；canonical YAML：`status: reviewed`、`reviewed_by: [lead]`、`reviewed_on: 2026-12-15`。
- **PDF 术语检索计数不变**（`sync_and_pages_v3.txt`，与 §6.3 的 18:31 计数逐项一致）：旧词 `相干` 0、`相干层` 0、`相干 sheaf` 0、`相干 sheaves` 0、`栈` 0、`本征层` 0、`导出凝聚` 0；`凝聚层` 37、`叠` 89、`Hecke 特征层` 105、`堆砌` 1、`本征膜` 270；无占位词/C.5。
- **命令**：`qa.py --strict` exit 0 / `FAIL=0 WARN=0` / `PASS`（20:15、20:16）；`verify_structure.py` exit 0 / 0 issue（20:15、20:16）；回填时只读复跑同为 exit 0 / 0 issue。
- **与 18:31 关系**：18:31 哈希（md `af4972d8…`、pdf `4dfe6ef3…`、758,984 B / 23,187,678 B）为历史对照（§6.3/§6.4、`FINAL_VERIFICATION.md` §12）；v3 未重放内容级/术语级独立审校（仅元数据+时间戳，正文未变，§0–§12 结论继续适用）；`FINAL_VERIFICATION.md` §13 为记录同步/只读实测确认。
- **残留保持**：参考综述 `geometric-langlands.md` 仍混用「相干层」8/「栈」4（只读未改，建议维护者同步）；`motives（motivic sheaves）` 2 行保留英文；`IndCoh_N`/`IndCoh_{Nilp}` 并存；允许残留 `sheaf`/`sheaves` 19、`D-module` 6；`本征膜/本征值` 冻结；归档未做（`??` 未跟踪，需 lead/维护者 `git add` 或整目录归档；`audit_tmp/pdfs/` 不随成品再分发）；站点/ModelScope 由其他发布步骤记录。

---

*18:31 重建后 PDF 级核验与独立复核已补入 §6.3；残留风险已按 18:31 版更新（§6.4）。回填：release-editor（task-18），2026-12-15 19:13 CST；依据 `FINAL_VERIFICATION.md` §12、`DELIVERY.md` §5.1/§5.3 与当前最终事实；未改 `chapters/`、底账、工具、`build/`、`deliverables/`。**20:16 元数据重建（v3）核对补入 §6.5；回填：release-editor（task-22），2026-12-15 20:35 CST；依据 `FINAL_VERIFICATION.md` §13、`final_check_pages/sync_and_pages_v3.txt` 与只读实测；未改 `chapters/`、底账、工具、`build/`、`deliverables/`、`site/`。***
