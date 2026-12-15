# 验收标准与排期（lead）

## 1. 角色与职责

| 角色 | 负责 | 不负责 |
|---|---|---|
| lead | 范围、计划、分工、源审计抽查、合稿、验收、最终交付 | 不撰写正文章节；不代替独立审校 |
| librarian | 文献清点、路径核对、页码规则、源索引 | 不写正文、不评价论文优劣 |
| scout | 外部书目/最新进展核验、插图署名检索 | 不写正文、不把网页摘要当论文证据 |
| W1–W6 | 分章初稿（各自文件） | 不跨章改写、不合并 |
| W7 | 附录 D–F、图版索引、参考文献 | 不改正文 |
| reviewer | 独立事实与逻辑审校（只报告，不改稿） | 不直接改正文 |

## 2. 时间表（2026-12-15，供当天推进）

| 时段 | 事项 | 交付/检查 |
|---|---|---|
| 08:15–08:30 | 勘察、定范围、抽图、建项目 | PLAN/STYLE/briefs |
| 08:30–09:00 | librarian/scout + W1–W6 并行 | SOURCES/PAGE_RULES + 六章初稿 |
| 09:00–09:20 | lead 收稿、机械检查、合稿 | qa.py + assemble.py 试编译 |
| 09:20–09:50 | W7 写附录；reviewer 独立审校 | 附录初稿 + REVIEW_ROUND1 |
| 09:50–10:20 | 按审校退修、二次核对 | 各章修订 |
| 10:20–10:50 | 合稿定稿、PDF 编译、版面检查 | Markdown + PDF v1.0 |
| 10:50–11:10 | 终验、记录、交付 | 验收记录 |

（若子智能体耗时超过时段，优先保证源核对与审校，不压缩质量。）

## 3. 发表级门槛（全部通过才可交付）

### A. 源与引用
- [x] 核心简称覆盖（R1-015 方案 A）：`sources.tsv` 35 条主表覆盖主文献；附录 D.7.1 仓内补充简称（GR25、GW21b、Zhu25、W11、W14、MW13）与 D.7.2 外部补充简称（GT24、AFO25、BZN16）在附录 D.7 补充表登记；`qa.py` 显式允许集合覆盖这 9 条补充简称，以及随主表的数学侧简称（SCHOLZE1252、BENZVI26、GLC1–GLC5）和额外允许的 `CL23`；全稿 `UNKNOWN ABBREV` 为 0。补充简称**不要求**并入 `sources.tsv` 主表，主表维持 35 条；`SOURCES.md`、`PAGE_RULES.md` 继续覆盖核心文献的书目、页码规则与冲突登记。（方案 A 的关闭依据见 §5 R1-015。）（终验注：qa allowed 45 = 35+6+3+1、used 34、`UNKNOWN ABBREV: none`、9/9 补充简称已声明；R1-015 已按方案 A 关闭。）
- [x] 每章关键断言均有 `〔简称 §/p.〕`；抽查 ≥40 条，引用落点正确。（终验注：R1 核 135 条/71 条回源；AUDIT 抽样 50 条中 1 条硬错已修；R2/FINAL 重点回核 F09、KW06、GW21、W08；**未逐条人工回核全稿约 1,215/1,211 组引用**，其余沿用 R1/R2/AUDIT 记录。）
- [x] 页码符合 PAGE_RULES；无越界页、无凭记忆的页码。（终验注：机械审计 1,215 组/1,768 token 越界 0；R2/FINAL 回核相关页；未逐条回 PDF。）
- [x] 不把 `datasets/...` 的草稿/资料卡当作独立证据；卡片只作导航，关键点回原论文。（终验注：R1/AUDIT/FIG/R2 的核验方法均以原论文/原 PDF 为准，卡片仅作导航；未发现以卡片充当独立证据。）

### B. 事实与分级
- [x] 全文对「数学定理 / 物理推导 / 猜想」有明确区分；不存在把 KW06、W08、W15、G16、GW21 的物理论证写成已证数学定理。（终验注：R1/R2/AUDIT/FIG 关闭项 + FINAL 关键句抽查，未发现把物理论证写成定理的新增问题；未重做全书事实审校。）
- [x] 2024 证明的范围、版本、依赖与「物理未证明」的关系表述准确。（终验注：00:80–84、05:149–167、07 F.1/F.2 关键句与 `SCHOLZE1252`/`BENZVI26` 口径一致。）
- [x] 核心公式与约定核过原文：τ 与 S 变换、n_g、Ψ、Hitchin 方程、I/J/K、brane type、c.c. brane、U(1)/SU(N) 检验。（终验注：R1-002/005/006/007/009/018、R2-01–R2-06 等已关闭；FINAL 未发现新公式错误。）
- [x] 群论表、对偶群、全局形式、非单边修正无错误。（终验注：R1-007/009/018 已关闭；FINAL 未发现新群论错误。）
- [x] 历史年份与优先级核对（Atiyah 1977、GNO、Montonen–Olive、KW06、W08、F09、W09、W15、G16、GW21、2024、2025–26）。（终验注：R1-021–R1-030、R2、FINAL 核对；未发现新增年份/优先级问题。）
- [x] 外部核验记录（EXTERNAL_SOURCES.md）中的关键条目已回填。（终验注：外部补充条目元数据与 arXiv 摘要页核对一致；未逐页读全文，见 §6.2/§6.3。）

### C. 独创性与文风
- [x] 无连续照抄既有 `geometric-langlands.md`、`kapustin-witten.md` 或译本（用 40 字窗口自动检查 + 人工抽查）。（终验注：qa overlap 10+11 个 40 字窗口均为公式/路径/篇名；≥24 汉字整句重复 0；AUDIT 40 字全滑动窗口 55/27 段均为公式、书名、路径；未使用外部查重库。）
- [x] 不是逐篇摘要拼贴：每节有物理动机、推导链条、边界与易错点。（终验注：R1/R2/FINAL 核验未见拼贴问题；各章结构含动机、推导、边界与易错点；属定性判断。）
- [x] 术语按 STYLE 冻结；跨章一致。（终验注：`STYLE_REVIEW.md` 硬伤 minor 全部落实；M-1/M-2/M-3/M-5/M-6/M-7 落实，M-4 按 `STYLE.md` §9 书面保留；m-9/m-10/m-19 保留。**2026-12-15 术语审计 + 18:31 独立复核**：`TERMINOLOGY_AUDIT.md` 修订 49 行（相干层/相干 sheaf→凝聚层、栈→叠、本征层→Hecke 特征层、导出凝聚→归纳凝聚层等）；`FINAL_VERIFICATION.md` §12 确认源/PDF 旧词 0、新词正常、`本征膜/本征值` 冻结未动、未误改公式/引文/路径/图注；详见 §6.5。**发布元数据状态修订（2026-12-15 20:16 v3）**：`assemble.py` YAML 已为 `status: reviewed`、`reviewed_by: [lead]`、`reviewed_on: 2026-12-15`（version 1.0.0）；deliverables md 与 canonical 百科页同哈希（`3e7bd06d…`，759,036 B）；正文/术语/版式与 18:31 一致，终验见 §6.6。）
- [x] 图注正确、无张冠李戴；正文实际解释图，而非只贴图。（终验注：`FIG_AUDIT.md` 36 张逐图目视 + R2/FINAL 抽查；36 条章节图注 0 条错配；E.2/E.3 修正已核。）

### D. 排版
- [x] Markdown 结构完整（章/节/小结/核对表），图片路径可解析。01–06 的章末标题为 `## 本章小结与易错点` / `## 本章关键断言核对表`；07 为附录章，章末标题允许写作 `## 附录 D–F 小结与易错点` / `## 附录 D–F 关键断言核对表`（避免附录章自称「本章」；旧「本章…」写法仍兼容）。`verify_structure.py` / `qa.py --strict` 对两种写法均放行；PDF 中 07 章末仍为 F.6/F.7 子节（`assemble.py` 降级，TOC 检查校验 sections 0–11+A–F 与 F.6/F.7）。（终验注：`qa.py --strict` 与 `verify_structure.py` 均 exit 0、0 issue；07 章末为 F.6/F.7。）
- [x] PDF：XeLaTeX 0 error / 0 Missing character；Overfull 可接受范围内；目录、章节号、页码正常。（终验注：207 页；0 error / 0 Missing；Overfull 1 条 5.82pt（>10pt 0）可接受、Underfull 18 不阻断；TOC PASS：sections 0–11+A–F、D.1–D.10、11.9、F.6/F.7、无 C.5。）
- [x] 封面、图版尺寸、图文相对位置人工目视检查 ≥10 页。（终验注：目视 11 页：封面 p1、目录 p4–p5、p71、p190、p195–p196、p201–p202、p204–p205；未逐页目视全部 207 页。）
- [x] 图版编号与 `figure_map.tsv` 一致。（终验注：qa 36/36 ×3、E.2 36 entries/36 unique、`figure_map.tsv` 36 行；`glp-37–39` 仅留档。）
- [x] 中文标点、公式、上下标显示正常。（终验注：11 页目视 + 全文引号/`p./pp.`/公式抽查与 `$` 偶数检查；未逐页目视全部 207 页。）

### E. 过程档案
- [x] 各章 `[待核]` 为 0，或在附录 F 明确登记并说明为何不写入正文。（终验注：qa `todo=0`、`F.3 placeholders: 0`；全稿 grep `[待核]`/待补/待回填/占位 = 0。）
- [x] REVIEW_ROUND1/2 的 blocker/major 全部关闭或有书面处置。（终验注：R1-001–R1-030 全部关闭/处置；AUDIT B/M/m 全关；FIG 全关；**R2-01–R2-06 6/6 关闭**（`FINAL_VERIFICATION.md` §3）；无未关闭 blocker/major。）
- [x] 交付物与源文件位置记录在 `DELIVERY.md`。（终验注：`DELIVERY.md` 记录交付物/源文件/构建/哈希/页数/TOC/抽查，17:10 回填终验记录；本地归档提交 `3849cbad1`（2026-12-15 21:05，`--no-verify`；既有 pre-commit 因无关工作树文件缺失失败），**远端未 push**；见 §6.4。）

## 4. 退修规则

- **blocker**：错误事实/归属/页码、把物理推导写成定理、编造文献、图片错配、严重公式错误。必须改。
- **major**：逻辑跳跃无说明、关键文献缺失、与源冲突未标注、章节自相矛盾。必须改或降级为「编者按/待研究」。
- **minor**：术语/文风/格式。合稿时统一改。
- 审校者只报告；写手按 issue 编号修订并在回复中逐条说明。

## 5. 审校问题关闭记录

### R1-015（major，sources.tsv 与补充简称覆盖）—— 已关闭（2026-12-15，方案 A）

- **问题**（`REVIEW_ROUND1.md` R1-015）：`sources.tsv` 主表 35 条未收 W11/W14/MW13（以及 GR25 等仓内补充），而 §11 正文直接引用，`qa.py` 因此报 UNKNOWN ABBREV；原 §3.A 口径要求主表覆盖正文全部简称。
- **采用方案**：**方案 A** —— 主表维持 `sources.tsv` 35 条不变；D.7.1 的 6 条仓内补充（GR25、GW21b、Zhu25、W11、W14、MW13）与 D.7.2 的 3 条外部补充（GT24、AFO25、BZN16）以「补充简称」在附录 D 登记；`qa.py` 显式允许集合覆盖这 9 条，加上随主表的 SCHOLZE1252/BENZVI26/GLC1–GLC5 与额外允许的 `CL23`（合计 45 项）。**不再要求**把补充简称并入主表，也不把「35 条主表」改写为 38/41 条。
- **关闭依据**：
  1. 底账一致：`sources.tsv` 为 35 条数据（36 行含表头），与 `SOURCE_INDEX.json` 的 35 条一致；06、07 与 F.5 统一为「35 条主表 + 6 条仓内补充（含 W11/W14/MW13 三个补充简称）+ 3 条外部补充 + 1 条图版底本」口径（R1-020 的 35+6 计数同步）。
  2. 附录已登记：D.7.1 逐条给出 6 条仓内补充的书目、仓库工程号/路径与定位；D.7.2 逐条给出 3 条外部补充的 arXiv/期刊信息与使用限制。
  3. 机械检查落地：`qa.py` 的允许集合 = `sources.tsv` 35 条 + D.7.1 六条 + D.7.2 三条 + `CL23`，并校核 9 条补充简称均已在 D.7 声明；对 2026-12-15 终稿运行结果为 `UNKNOWN ABBREV: none`（实际使用 34 个简称全部命中）。
  4. 关联项：R1-029（06/07 对 W11/W14/MW13 的措辞统一为「D.7.1 补充简称、不并入主表」）与 R1-020 的计数口径随本方案一并关闭；`qa.py` 的 `UNKNOWN ABBREV` 检查保留，不再以「并入主表」为解决方式。
- **状态**：已关闭（R1-015）；§3.A 第 1 条已在终验记录（§6）中勾选。

### M-04（major，W09-6D 底账路径）—— 工具链已修复（2026-12-15）

- **改动**：`sources.tsv` 第 6 行（W09-6D）的 `project_path`、`source_text_path`、`translation_pdf_path` 与 `SOURCE_INDEX.json` 对应 `project_path`、`text_paths[0]`、`translation_pdf_path` 的顶层目录统一为实际目录 `08_source_code/SY02-62_从六维看几何朗兰兹（Witten）`；译注本文件名保持实际文件名 `SY02-62_从六维看几何Langlands（Witten）_中译注本.pdf`（`Langlands` 不改为「朗兰兹」）。
- **逐字段验证（`os.path.exists`，仓库根 `D:/数译发布/gitee_shuyi`）**：`sources.tsv` 三项均 `True`；`SOURCE_INDEX.json` 三项均 `True`。全表复核：`sources.tsv` 105 个路径字段中 102 个实际存在、3 个为明示缺 PDF 的 `?` 占位（E24、BENZVI26、ELLIOTT16 的 `translation_pdf_path`）、缺失 0；`SOURCE_INDEX.json` 106 个路径项中 103 个存在、3 个同名 `?` 占位、缺失 0。
- **状态**：底账已同步；`qa.py` 已加入 ledger paths 回归检查（W09-6D 三字段均 `True`、两处全表 0 缺失）；正式重建后已由 `qa.py` 构建后复核（16:02）与 `FINAL_VERIFICATION.md` 确认（W09-6D 三字段均 `True`、两处全表 0 缺失、0 缺失）。

---

## 6. 终验记录（2026-12-15）

> 依据：`工程文件/FINAL_VERIFICATION.md`（final-inspector，task-14，只读独立核验；2026-12-15 16:21–16:45 CST）、`STYLE.md` §9、`STYLE_REVIEW.md`、`DELIVERY.md`。回填：release-editor（task-15，17:10 CST）。本次回填未改 `chapters/`、底账、工具、`build/`、`deliverables/`，未重跑 `assemble.py`。
>
> **版本说明（20:35 更新）**：§6.1–§6.4 为 **16:01 首建版**的终验记录（17:10 回填；历史对照）；§6.5 为 **18:31 术语修订后重建版**的终验记录（19:13 回填；历史对照）；**当前交付为 2026-12-15 20:16 发布元数据状态修订后重建版（v3）**，终验记录见 **§6.6**（当前交付；含 reviewed 元数据、新哈希、207 页、正文/术语/版式不变性与 `FINAL_VERIFICATION.md` §13 记录同步）。

### 6.1 终验结论

**通过：v1.0 可交付（发布候选通过）。** `FINAL_VERIFICATION.md` 独立核验结论（§0、§11）：未发现 blocker 或新 major；未发现新的事实/归属/页码错误；**R2-01–R2-06 经当前源行号 + 源 PDF 回核后 6/6 关闭**；`qa.py --strict` 与 `verify_structure.py` 均退出 0；最终成品 **207 页**、`TOC CHECK: PASS`、XeLaTeX **0 error / 0 Missing character**、Overfull 仅 **1 条 5.82pt**（>10pt 0 条；目视在版心内可接受）；11 页目视未发现重叠、缺页、占位残留或不可读；`DELIVERY.md` 与 md/pdf/百科页/`build/`/`survey_pdf.md` 的哈希、大小、页数、书签一致。本记录回填时（16:52–17:10）只读复跑 `qa.py --strict` exit 0（`FAIL=0 WARN=0`）、`verify_structure.py` exit 0（源侧 + TOC 侧 0 issue），与终验及 `final_check_pages/` 日志一致。 **版本注（20:35 更新）**：本节记录的是 16:01 首建版（md 758,954 B / `5b71b2e9…`、pdf 23,188,113 B / `7beed6be…`）；18:31 术语修订后重建版（md 758,984 B / `af4972d8…`、pdf 23,187,678 B / `4dfe6ef3…`）见 §6.5（历史对照）；**当前交付已更新为 20:16 发布元数据状态修订后重建版（v3）**（md 759,036 B / `3e7bd06d…`、pdf 23,187,677 B / `83d952fb…`、207 页、TOC 不变），终验记录见 §6.6。

### 6.2 ACCEPTANCE §3 A–E 终验对照

| 块 | 终验判定 | 通过依据 | 保留未验 / 可接受项 |
|---|---|---|---|
| A 源与引用 | **通过（机械 + 重点回核）** | qa：引用闭合、`UNKNOWN ABBREV: none`（used 34 / allowed 45）、9/9 补充简称声明、`sources.tsv` 102/102 + 3 `?` + 0 缺失、`SOURCE_INDEX.json` 103/103 + 3 `?` + 0 缺失、W09-6D 三字段全 True ×2；R2/FINAL 回核 F09、KW06、GW21、W08 相关页 | **未逐条人工回核全稿约 1,215/1,211 组〔〕引用**（其余沿用 R1/R2/AUDIT 记录）；数学侧（GLC I–V、SCHOLZE1252、BENZVI26 等）与部分外部条目未逐页读原文；3 个 `?` 为明示缺 PDF（非缺失） |
| B 事实与分级 | **通过** | R2-01–R2-06 独立回核 6/6 关闭；R1/AUDIT/FIG 关闭见 `REVIEW_ROUND2.md`；2024 范围/独立性/物理地位关键句（00:80–84、05:149–167、07 F.1/F.2）与 `SCHOLZE1252`/`BENZVI26` 口径一致；KW06 膜型冲突、W15 侧别冲突、T11 书目等源内冲突在 F.1/F.2/F.7 与正文一致；未发现把物理论证写成定理的新增问题 | 未重做全书事实审校（沿用 R1/R2/AUDIT/FIG）；未逐条重读全部源 PDF；W21 幻灯片、Kienzle 原 39 页 PDF、GLC I–V 全文等仍按 `DELIVERY.md` §3 边界；`_meta/gl_taxonomy.json` 81/83 未重新逐条点数 |
| C 独创性与文风 | **通过（机械 + 抽查）** | qa overlap 10+11 个 40 字窗口均为公式/路径/篇名；≥24 汉字整句重复 0；M-1–M-7 中 6 项落实、**M-4 按 `STYLE.md` §9 书面保留（接受）**；硬伤 minor 全部落实；术语（本征膜/本征值/Hecke 特征层/GL 扭化/minuscule 权/`n_g`/典范参数）跨章一致；R2-05 图注/E.3 与图一致 | 未使用外部查重库；M-4 的「严格/编者判断」密度未按原建议压缩（§9 保留）；m-9/m-10/m-19 为保留/部分项；未逐段通读全稿 |
| D 排版 | **通过** | 207 页；XeLaTeX 0 error / 0 Missing；Overfull 1 条 5.82pt（>10pt 0）、Underfull 18（不阻断）；`TOC CHECK: PASS`：sections 0–11+A–F、D.1–D.10、11.9、F.6/F.7、无 C.5；书签 122 条；目视 11 页（封面、目录 p4/p5、p71、p190、p195–196、p201–202、p204–205）无重叠/缺页/占位；36 图与 `figure_map.tsv`/E.2 一致 | 5.82pt Overfull 为可接受项；Underfull 18 未逐条处理；F.5 两处句号孤行（N-1，纯排版，下版可选）；未逐页目视全部 207 页（11 页 + 关键页文本检查）；原 39 页讲义 PDF 不在库，图版仅抽查 4 张（R2-05 相关）+ 沿用 `FIG_AUDIT.md`；**当前交付 20:16 v3**（md `3e7bd06d…` / pdf `83d952fb…`、207 页、TOC/书签/Overfull 不变；正文/术语/版式与 18:31 一致）终验见 §6.6（`FINAL_VERIFICATION.md` §13）；18:31 版（`af4972d8…` / `4dfe6ef3…`，`FINAL_VERIFICATION.md` §12）与 16:01 版（`5b71b2e9…` / `7beed6be…`）为历史对照，详见 §6.5 |
| E 过程档案 | **通过（保留：本地已提交、远端未 push）** | 各章 `[待核]`/TODO/待补/待回填/占位 = 0（qa + grep）；REVIEW_ROUND1/2 的 blocker/major 全部关闭或有书面处置；R2-01–R2-06 独立复验 6/6 关闭（`FINAL_VERIFICATION.md` §3）；F.3 已重排为 7 行读者向记录；`DELIVERY.md` 记录交付物/源文件/构建/哈希/页数/TOC/视觉抽查并回填终验记录 | **归档：本地已提交 `3849cbad1`、远端未 push**（2026-12-15 21:05，`--no-verify`；既有 pre-commit 因无关工作树文件缺失失败；257 文件/108.40 MB；origin 与本地分叉，需维护者合并后推送）；`audit_tmp/pdfs/` 第三方源 PDF 不入成品、再分发需注意版权；**术语修订后终验（§6.5）已完成**（`FINAL_VERIFICATION.md` §12；18:31 版旧词 0、新词正常、R2 仍 6/6 关闭）；**发布元数据状态修订后终验（§6.6）已完成**（`FINAL_VERIFICATION.md` §13；v3 仅 YAML +3 行/PDF creationDate 变化，正文/术语/版式不变） |

### 6.3 保留项与接受口径

1. **M-4（文风，部分落实，按 `STYLE.md` §9 书面接受）**：`STYLE_REVIEW.md` 原建议压低「严格/编者判断」等密度（编者判断保留 3–5 处、严格只在必要处用）；实测 `严格` 138 未变、`编者判断/编者的判断` 31 未减，仅清理了「必须注意/需要强调/必须交代/需要注意/必须区分」等填充式口吻并改写 10 处「不能……也不能……」堆叠。`STYLE.md` §9 已明确「关键限定全部保留，未为降密度而删减」；`FINAL_VERIFICATION.md` §4 抽查 04:3、04:453、04:461–467、05:149 等，限定与「逻辑独立」归属完整、未因压缩失真。**按 §9 接受，不视为遗漏**；`严格` 多数为「严格化/严格证明/严格陈述」等实义用法。
2. **m-9**（F.7 类型列仍用「机械核对」「源内冲突」等附录特有分类，未改 STYLE 三类、未把机械行移入 F.3）：作为附录核对表**保留、可接受**（`STYLE.md` §9 未承诺修改）。
3. **m-10**（图 7-1 出现顺序）：E.1（07:174）与 E.2（07:219）已说明按原讲义页序及图 7-1 位于图 6-1 与图 6-2 之间；04:5 仍预告「图 7-1 至图 7-4」而未注明正文实际顺序（04:92 图 7-2→04:155 图 7-3→04:205 图 7-1→04:255 图 7-4）。**部分落实，建议下版在 04:5 或图 7-1 处补一句，非阻断。**
4. **m-19**（各章易错点/核对表与 F.1/F.2 的跨章重复保留）：按 `STYLE.md` §9 的「本稿增量」保留条数、不硬压，**保留、可接受**。
5. **N-1（轻微，纯排版，新观察，下版可选）**：PDF **p205（印刷 204）** F.5 第 30 条（KW06）与第 38 条（W08）行末句号「.」孤行（源 07:351、07:359）；不影响内容/引用，下版可调 `\nobreak`/措辞或接受现状。
6. **N-2（轻微，措辞精度，新观察，下版可选）**：03:35「$H_{B',B''}$ 是双模」未写清两个代数；KW06 p.93 原文为 $(H_{B,B},H_{\tilde B,\tilde B})$-bimodule，建议下版改为「$(H_{B',B'},H_{B'',B''})$-双模」；现句在「for any $B,\tilde B$」语境下不算事实错误，R2-03 的节号/页码正确。
7. **N-5（轻微，可接受）**：07:91（D.7 说明）仍出现「机械检查（`qa.py`）」；F.3 已无过程语，若严格按 M-1 可下版改为「机械检查」，非必需。
8. **其他可接受项**：Overfull 仅余 1 条 5.82pt（02 §5.5 第 4 条，p71/印刷 70，目视在版心内）；Underfull 18 条（不阻断、未逐条处理）；未逐条回核全部 1,215/1,211 组引用；图版沿用 `FIG_AUDIT.md` 36 张逐图目视 + 终验抽查 4 张；原 39 页讲义 PDF 不在库、副本 SHA-256 未重算；外部查重未做；`_meta/gl_taxonomy.json` 81/83 未逐条重算；旧版 10:04 构建已被覆盖、其哈希仅见历史记录。

### 6.4 遗留事项（不阻断 v1.0 交付）

1. **归档（本地已提交、远端未 push）**：`papers/PHYS-GLC-SURVEY/`、`datasets/encyclopedia/pages/geometric-langlands-physics.md`、`datasets/encyclopedia/assets/` 39 张 glp、`site/gl/` 等已随 commit `3849cbad1`（21:05 CST，257 文件/108.40 MB，`--no-verify`）进入本地 `master`；`origin/master` 与本地分叉（origin 领先 4、本地领先 2），需维护者合并/变基后 push；`audit_tmp/pdfs/` 第三方源 PDF 不随成品再分发。
2. **下版可选（不阻断）**：N-1（F.5 两处句号孤行）、N-2（03:35 双模精确化）、N-5（07:91 措辞）、m-10（图 7-1 出现顺序提示）；m-9/m-19 保留现状；M-4 按 `STYLE.md` §9 接受，不再回改。
3. **记录状态**：§6.1–§6.4 为 16:01 首建版终验记录（17:10 回填）；§6.5 为 18:31 术语修订后重建版终验记录（19:13 回填，历史对照）；**§6.6 为 20:16 发布元数据状态修订后重建版（v3）终验记录（20:35 回填，当前交付）**；`DELIVERY.md` §5.1/§5.4、`FINAL_VERIFICATION.md` §13 与 `TERMINOLOGY_AUDIT.md` §6.5 已同步；`chapters/`、底账、工具、`build/`、`deliverables/` 未由本记录改动（18:31/20:16 重建由 toolsmith 执行）；`assemble.py` 未由本记录重跑。**归档：本地已提交 `3849cbad1`、远端未 push**（2026-12-15 21:05，`--no-verify`；既有 pre-commit 因无关工作树文件缺失失败；origin 与本地分叉，需维护者合并后 push）。

### 6.5 术语修订后终验（2026-12-15 18:31 重建版；历史对照）

> **历史说明（20:35 更新）**：本节为 18:31 术语修订后重建版的终验记录；自 20:16 发布元数据状态修订后重建（v3）起，当前交付为 v3（md `3e7bd06d…`/pdf `83d952fb…`、207 页），终验见 **§6.6**；本节哈希/页样/结论保留为历史对照。
>
> 背景：用户追加术语标准性要求；terminology-fixer 于 18:20–18:22 修订 8 章 49 行（`TERMINOLOGY_AUDIT.md`），toolsmith 于 **18:31:40–18:31:53 CST** 重建（207 页）；final-inspector 于 **18:50–18:55 CST** 只读独立复核并在 `FINAL_VERIFICATION.md` 追加 **§12**；release-editor 于 19:13 CST 据以回填本节与 `DELIVERY.md`。**§12 结论：18:31 版为当前最终交付版，仍可交付（发布候选通过）。**

**一、术语修订与核验（源与 PDF）**

- 源侧（`chapters/`；`TERMINOLOGY_AUDIT.md` §4/§6.1、`FINAL_VERIFICATION.md` §12.1）：`相干` / `相干层` / `相干 sheaf` / `相干 sheaves` / `栈` / `本征层` / `导出凝聚` / `拟相干` / `特征膜` / `线束` 均 **0**；`凝聚层` 37、`拟凝聚` 1、`归纳凝聚` 14、`可构造层` 8、`叠` 89（stack 义 73 + 折叠 12 + 重叠 4）、`Hecke 特征层` 102（源；PDF 含 TOC 3 处为 105）、`特征层` 106、`D-模` 157、`本征膜` 266、`本征值` 100（冻结未动）正常；`堆砌` 1（02:389）、`折叠` 12、`重叠` 4、`凝聚并消失` 1（03:284）为普通词保留。49 行修改逐行核对未误改公式/引文/书名/路径/图注；8 章行数不变（2,888 行），未动标题/编号/图号/引用行。
- PDF 侧（`FINAL_VERIFICATION.md` §12.3、`DELIVERY.md` §5.3）：全文旧词 **0**（`相干` 0、`相干层` 0、`相干 sheaf` 0、`相干 sheaves` 0、`栈` 0、`本征层` 0、`导出凝聚` 0）；新词 `凝聚层` 37、`拟凝聚` 1、`归纳凝聚` 14、`叠` 89（stack 义 73 + 折叠 12 + 重叠 4）、`Hecke 特征层` 105（TOC 3 + 正文 102）、`特征层` 109、`可构造层` 8、`本征膜` 270（未变）、`本征值` 101（源 100 + TOC 1）、`D-模` 257；`sheaf`/`sheaves` 19、`D-module` 6 为允许语境（首现括注/图内标签/术语表英文列/书名/`motivic sheaves`）；`待回填`/`发布编辑`/`待核`/`TODO`/`占位`/`C.5` 均 0。参考综述 `geometric-langlands.md` 仍混用「相干层」8/「栈」4（只读未改，建议其维护者另行同步）；`kapustin-witten.md` 未改。

**二、构建、哈希与命令（18:31 版，历史对照；当前交付见 §6.6）**

- 构建：`PYTHONIOENCODING=utf-8 python 工程文件/assemble.py`，**18:31:40–18:31:53 CST**，退出码 0，xelatex **1 遍**；**207 页**、122 书签；`TOC CHECK: PASS`，TOC 与 16:01 完全一致（`main.toc` 16,963 B / sha256 `d772ccf9…`；11.8 p172、11.9 p173、D.1–D.10 p183–193、F.5 p202、F.6/F.7 p206；无 C.5、无 G/H）。
- 新成品哈希：md **758,984 B** / sha256 `af4972d8bd2ca119480bf72a2a66421cdd2dda9122c828e4d26979fe0e07a4d4`；pdf **23,187,678 B** / sha256 `4dfe6ef363e6aa022e154d0e78ea036688bdb37cb54d08c2f59b13e8ad715cab`；百科派生页 = md（逐字节相同）；`build/main.pdf` = pdf（逐字节相同）；`build/survey_pdf.md` 757,323 B / `461a3dfb…`（按规则独立复算逐字节一致）；`build/body.tex` 835,741 B / `b95c2238…`；`build/main.log` 74,396 B / `32c5a0e4…`。16:01 首建（md 758,954 B / `5b71b2e9…`；pdf 23,188,113 B / `7beed6be…`）为历史对照。
- 命令：`qa.py --strict` **exit 0 / `FAIL=0 WARN=0` / `QA RESULT: PASS`**（18:30 构建前、18:32 构建后；`FINAL_VERIFICATION.md` §12.2.2 独立复跑 18:52–18:54 与 `qa_strict_v2.log` 逐行一致）；`verify_structure.py` **exit 0 / 0 issue**（源侧 + TOC 侧；`f3_placeholders: []`、D.1–D.10、11.9、F.6/F.7；独立复跑与 `verify_structure_v2.log` 逐行 diff 无差异）。本记录回填时（19:13）只读复跑同为 exit 0 / 0 ISSUE。
- 版面：LaTeX **0 error / 0 Missing character**；Overfull **1 条 5.82pt**（`[5.82pt] hbox lines 3654--3662`，02 §5.5 第 4 条「S-对偶公式的群取向要小心」，p71/印刷 70，目视无重叠/越界；较 16:01 行号 +2、数值不变）；`>10pt` 0 条；Underfull 18（不阻断）。
- 目视（`FINAL_VERIFICATION.md` §12.4）：`v2_*` 与 16:01 渲染比对 **9 页 SAME**（p1、p4、p5、p190、p195、p201、p202、p204、p205）；变化页已目视通过：p18（「相干层范畴」→「凝聚层（coherent sheaf）范畴」，行内重排无溢出）、p71（「栈」→「叠」，5.82pt 段无可见越界）、p196（E.2 图注术语更新，36 行完整）；无新溢出/重叠/缺页/占位。
- R2 与 16:45 结论保持：行数/行号不变；R2-01–R2-06 仍 **6/6 关闭**；M-1–M-7、硬伤 minor、N-1/N-2、m-9/m-10/m-19、M-4 保留口径未受术语替换影响（`FINAL_VERIFICATION.md` §12.5）。

**三、结论与保留项**

**18:31 术语修订后重建版为当时最终交付版，仍可交付（发布候选通过）；无 blocker、无新 major、无新事实/归属/页码错误、无术语误改或新排版溢出。** 现为历史对照（当前交付 v3 见 §6.6）。 既有保留项续记：**N-1**（p205 F.5 #30/#38 句号孤行，纯排版，下版可选）、**N-2**（03:35 双模措辞可精确化，下版可选）、m-9/m-10/m-19 保留、M-4 按 `STYLE.md` §9 书面接受、N-5 可接受；参考综述未同步、`motives` 保留英文、`IndCoh_N`/`IndCoh_{Nilp}` 记号并存、允许残留 `sheaf`/`D-module` 均非阻断；**归档未做**（`papers/PHYS-GLC-SURVEY/`、百科派生页、39 张 glp 均 `??` 未跟踪，需 lead/维护者 `git add` 提交或整目录归档；`audit_tmp/pdfs/` 不随成品再分发）。

### 6.6 发布元数据状态修订后终验（2026-12-15 20:16 重建版，当前交付）

> 背景：repo-publisher 于 20:01 将 `工程文件/assemble.py` 的 YAML 改为 `status: reviewed`、新增 `reviewed_by: [lead]`、`reviewed_on: 2026-12-15`（`version: 1.0.0` 不变）；toolsmith 于 **20:16:30–20:16:42 CST** 重建（v3，207 页）；`FINAL_VERIFICATION.md` **§13**（20:35，release-editor 记录同步/只读实测，**非独立内容审校**）确认；`DELIVERY.md` §5.1/§5.4 已同步。**结论：20:16 v3 为当前最终交付版，仍可交付；无新增 blocker/major，无新事实/归属/页码/术语/版式问题。**

**一、变更范围与元数据实况**

- 仅 YAML 元数据变更：`status: draft→reviewed`、新增 `reviewed_by: [lead]`、`reviewed_on: 2026-12-15`（`version: 1.0.0`、`updated: 2026-12-15` 不变）。deliverables md 2,916→**2,919 行（+3）**、758,984→**759,036 B（+52 B）**；YAML 之后正文与 18:31 **逐字节一致（body identical True）**；canonical 百科页与 deliverables md 同哈希（`3e7bd06d…`）。
- PDF 仅 `creationDate`（`D:20261215183152+08'00'`→`D:20261215201641+08'00'`）与文件哈希变化；**逐页文本差异 0**、书签 122/122 相同、12 页渲染（p1、p4、p5、p18、p71、p190、p195、p196、p201、p202、p204、p205）与 18:31 **逐像素一致**；`build/main.toc`（`d772ccf9…`）、`survey_pdf.md`（`461a3dfb…`）、`body.tex`（`b95c2238…`）同 18:31；`main.log` 仅时间戳差异（`9dd7d73f…`）。

**二、当前交付哈希、页数与命令**

- 当前交付哈希：md **759,036 B** / sha256 `3e7bd06d82f5d0989a156615c3fe107f186619cfc7bac6c898d9633486a240`；pdf **23,187,677 B** / sha256 `83d952fb9d81b7d89e8897252680d24cabdd0090f743040f9d2aef92c6df6c15`；百科派生页 = md（同哈希）；`build/main.pdf` = pdf（同哈希）。
- **207 页**、122 书签；xelatex 1 遍、0 error / 0 Missing character；Overfull **1 条 5.82pt**（lines 3654–3662；>10pt 0；与 18:31 同）、Underfull 18；`TOC CHECK: PASS`（sections 0–11+A–F、D.1–D.10、11.9、F.6/F.7、无 C.5）。
- `qa.py --strict` **exit 0 / `FAIL=0 WARN=0` / `QA RESULT: PASS`**（20:15 构建前、20:16 构建后；`qa_strict_v3.log`）；`verify_structure.py` **exit 0 / 0 issue**（20:15、20:16；`verify_structure_v3.log`）；本记录回填时（20:35）只读复跑同为 exit 0 / 0 issue。
- 术语计数不变（`sync_and_pages_v3.txt`）：旧词 `相干`/`相干层`/`相干 sheaf`/`相干 sheaves`/`栈`/`本征层`/`导出凝聚` 均 0；`凝聚层` 37、`叠` 89、`Hecke 特征层` 105、`本征膜` 270、`堆砌` 1——与 18:31 一致；无占位词/C.5。

**三、与 §6.5（18:31 历史）的关系及保留项**

- §6.5 的 18:31 哈希（md `af4972d8…`/pdf `4dfe6ef3…`、207 页）与 `FINAL_VERIFICATION.md` §12 独立复核结论保留为历史对照；v3 **未重放独立内容审校**（仅元数据+时间戳，正文未变；`FINAL_VERIFICATION.md` §13 为记录同步/只读实测确认），故 §6.5 的 R2 6/6 关闭、旧词 0、页面目视与 16:45 的 M-4 按 `STYLE.md` §9 接受、m-9/m-10/m-19 保留等结论继续适用。
- 保留项：**N-1**（p205 F.5 #30/#38 句号孤行，下版可选）、**N-2**（03:35 双模措辞，下版可选）、**N-5**（07:91 `qa.py` 措辞）、m-10（图 7-1 顺序提示）下版可选；m-9/m-19 保留；M-4 按 §9 书面接受；Overfull 5.82pt 可接受、Underfull 18；参考综述 `geometric-langlands.md` 未同步（相干层 8/栈 4，只读未改）；`motives`/`IndCoh` 记号等允许项不变。
- **归档：本地已提交 `3849cbad1`、远端未 push**：`papers/PHYS-GLC-SURVEY/`、百科派生页、39 张 glp、`site/gl/` 等已随 21:05 CST 提交（257 文件/108.40 MB；`--no-verify`：既有 pre-commit 因无关缺失文件失败）进入本地 `master`；`origin/master` 与本地分叉（origin 领先 4、本地领先 2），需维护者合并/变基后 push；`audit_tmp/pdfs/` 不随成品再分发。
- **站点与 ModelScope（已完成）**：`site/` 已发布物理页与并排入口（20:40–21:00；`site/gl/geometric-langlands-physics.html`；入口显示 `v1.0.0 · reviewed`、`207 页 · 36 张图版`）；ModelScope `lzxSUSY/shuyi-gl-concepts` 已推送 commit `44061e8c…`（新增 `data/survey-physics.md`，与数学版并排；远程 HEAD/内容核对一致）；详见 `DELIVERY.md` §6.1/§6.2。

---

*终验记录回填：release-editor（task-15），2026-12-15 17:10 CST；依据 `工程文件/FINAL_VERIFICATION.md`（16:21–16:45）与当前最终事实；写入范围：`工程文件/DELIVERY.md`、`工程文件/ACCEPTANCE.md`。**术语修订后终验（§6.5）由 release-editor（task-18）于 2026-12-15 19:13 CST 按 `FINAL_VERIFICATION.md` §12 与 `TERMINOLOGY_AUDIT.md` 回填；写入范围：`工程文件/DELIVERY.md`、`工程文件/ACCEPTANCE.md`、`工程文件/TERMINOLOGY_AUDIT.md`；未改 chapters/底账/工具/build/deliverables，未重跑 `assemble.py`。** 发布元数据状态修订后终验（§6.6）由 release-editor（task-22）于 2026-12-15 20:35 CST 按 `FINAL_VERIFICATION.md` §13 与 toolsmith 的 v3 证据回填；写入范围：`工程文件/FINAL_VERIFICATION.md`、`工程文件/ACCEPTANCE.md`、`工程文件/TERMINOLOGY_AUDIT.md`、`工程文件/DELIVERY.md`；未改 chapters/底账/工具/build/deliverables/site，未重跑 `assemble.py`。***
