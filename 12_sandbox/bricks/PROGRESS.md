# 积木工程 PROGRESS

> 目标：把仓库里已有的译文拆成「可被一步引用」的最小陈述积木，供沙盒（说明书 + 元器件 + 评分）使用。
> 设计依据：`../docs/00_顶层设计报告_v0.1.md`（编译器优先）、`../docs/02_路线图.md`（90 天只做复现性 + 公开 preview）、
> `C:\Users\admin\Desktop\数译发布\证明沙盒\积木盘点_v0.1_2026-12-07.md`、`证明沙盒\计划书_v0.1_2026-12-07.md`。

## 当前状态

| 层 | 数量 | 说明 |
| --- | --- | --- |
| 已核（命题表，人工整理） | 286 | SY02-27《无穷范畴讲义》，状态「已核」 |
| 机检页锚通过（reviewed） | 962 | DAG 两卷 861 + 概念卡 101（陈麟 84 + GLC II 17） |
| published | 57 | 概念卡中已发布者 |
| draft | 46 | 页锚与编号都回找失败，待人工定位；明细见 `疑点.tsv`（48 条，含 SY02-27 2 条） |
| raw | 2,470 | 未审（全部 `\pnum` 段落，1,410 条 + 未抽查的环境记录） |
| **合计** | **3,821** | reviewed 及以上 1,305；带依赖边 1,127；成品页锚 3,409+17 |

> 注意：`reviewed` 只代表「陈述文本与成品 PDF 页锚对上了」，**不等于数学审校**；数学正确性仍以底本与译文对照为准。

各文件构成（2026-12-11）：

| 文件 | 条数 | 类型分布 | 依赖边 | 成品页锚 |
| --- | --- | --- | --- | --- |
| `data/sy02-27.bricks.jsonl` | 286 | 定义 94 / 命题 80 / 定理 60 / 构造 15 / 例 12 / 推论 10 | 286（表内自带） | 286（100%） |
| `data/dag01.bricks.jsonl` | 1,763 | 段落 829 / 定义 192 / 引理 159 / 命题 152 / 按语 143 / 推论 113 / 定理 88 / 构造 71 / 记号 16 | 331（18.8%） | 1,591（90.2%） |
| `data/dag02.bricks.jsonl` | 1,560 | 段落 581 / 定义 186 / 命题 167 / 推论 162 / 引理 142 / 按语 134 / 定理 107 / 构造 57 / 记号 13 / 猜想 10 / 例 1 | 352（22.6%） | 1,354（86.8%） |
| `data/sy02-33.bricks.jsonl` | 54 | 定理 21 / 引理 9 / 命题 7 / 定义 6 / 按语 6 / 猜想 4 / 推论 1 | 0 | 37（68.5%） |
| `data/glc.cards.jsonl` | 141 | 全部「定义」（陈麟 154 张概念卡，跳过 13 张与上面 54 条环境陈述重复的定理卡） | 141（100%） | 141（100%，卡片自带） |

「段落」= `\pnum{}` 编号段落（含公式与叙述），「定义/引理/…」= 按中文关键词猜的类型，**均未经人审**。

## 目录

```
12_sandbox/bricks/
├── README.md
├── PROGRESS.md
├── schema.json              # brick v0 结构（必填/枚举/锚点规则）
├── data/
│   ├── sy02-27.bricks.jsonl # 286 条，status=已核
│   ├── dag01.bricks.jsonl   # 1,763 条，status=raw
│   ├── dag02.bricks.jsonl   # 1,560 条，status=raw
│   ├── sy02-33.bricks.jsonl # 54 条，status=raw
│   ├── glc.cards.jsonl     # 141 条，概念卡导入，status=reviewed
│   └── glc2.cards.jsonl    # 17 条，GLC II 概念卡，status=reviewed
├── manual/
│   └── manual_v0.md        # 说明书 v0（10 页当量）
├── tasks/
│   ├── T-0001.json … T-0010.json   # 任务包（L1/L2）
└── tools/
    ├── import_props.py      # 02-命题.tsv → bricks（A 母版 13 列 / B 通用表）
    ├── extract_dag.py       # DAG 源码 → bricks（\pnum + 定理环境）
    ├── extract_tex.py       # 每章一个 .tex、环境带 {标题}{编号} 的书（陈麟）→ bricks
    ├── import_cards.py      # datasets/glc 概念卡 → bricks（自带三锚 + related 依赖）
    ├── map_pages.py         # 用成品 PDF 回填 product_pdf_page（章跨度 + 行首编号 + 偏移回填）
    ├── link_deps.py         # 依赖边：\ref{label} 与中文「定理 X.Y.Z / 第 N 章定理 X.Y.Z」
    ├── dedupe.py            # 按陈述文本去重，环境记录优先于 \pnum 段落
    ├── review.py            # 页锚机检：confirmed/relocated/unlocated
    ├── fix_altanchors.py    # SY02-27 按讲估页偏移
    ├── taskgen.py           # 积木 → 任务包（L1/L2/L3）
    └── validate.py          # schema 校验（--raw 模式只查通用字段）
```

## 2026-12-07（D0–D1）

- D0：盘点已有「积木块」——3,249 张资料卡、1,023 行命题表、154 张 GLC 卡、47 条 Lean 陈述（21 certified）、
  353 条 units_v0（deps 全空）；结论是「解释型资料卡多，陈述型积木少」。
- D1：冻结 `schema.json` v0；`import_props.py` 导入 SY02-27 286 条（0 error）；
  `extract_dag.py` 抽出 DAG01 1,790 / DAG02 1,594 条 raw（0 error）；
  `map_pages.py` 首版页锚命中 90.4% / 87.1%。

## 2026-12-08（D2，夜）

新增与变化：

1. **新增 SY02-33《几何 Langlands 理论导论（陈麟）》54 条**（`extract_tex.py`）：
   定理 21、引理 9、命题 7、定义 6、按语 6、猜想 4、推论 1；原书页来自 `\srcpage{}`，
   成品页锚自动回填 37/54（68.5%），其余 17 条留在 `product_pdf_page=0` 待人审。
   **说明**：这本书环境齐全但编号陈述只有 54 条——12 个 `note` 里 6 个用 `\numberednote` 给号（已收），
   另外 6 个无号；6 个 `example` 无号且无 `{编号}` 参数，未收。达不到计划里的 80–120 条。
2. **DAG 两卷重跑 + 去重**：1790→**1,763**（删 27 条与定理环境重复的 `\pnum` 段落）、
   1594→**1,560**（删 34 条），`dedupe.py` 按陈述 md5 去重、环境记录优先。
3. **依赖边首次成网**（`link_deps.py`）：DAG01 331 条（18.8%）、DAG02 352 条（22.6%）；
   同号多义时按成品页邻近消歧。SY02-33 为 0：该书定理环境里没有 `\label`，交叉引用都写在正文叙述里，
   `\ref` 全指向章/节，暂不连。
4. `map_pages.py` 加「页偏移回填」：命中样本的成品页−原书页偏移足够一致时，用中位偏移补 0 值。

## 2026-12-10（D2c）

1. **三锚补齐**：`extract_dag.py` 从文件头 `% source: vol1 p.N-M` 填 `anchors.orig_page`，并写
   `translation_anchor = <相对 tex 路径>::<编号>`；DAG 两卷 3,323 条的「原书页 + 译文锚点」覆盖 100%。
2. **概念层入库**：`import_cards.py` 把 `datasets/glc` 的 154 张概念卡导入为 **141 条** brick
   （跳过 13 张与 SY02-33 环境陈述同号的定理卡）；卡片自带印刷页/成品页/源码锚，
   `related` 转 `concept:` 依赖——141 条三锚齐全、141 条带依赖边。
3. **全量校验**：5 个文件 3,804 条 `validate.py` **0 error**；成品页锚 3,409/3,804（89.6%，
   DAG 缺 378 条是纯公式段/跨章编号歧义）。
4. 文件：dag01 1,763、dag02 1,560、sy02-33 54、glc.cards 141、sy02-27 286。

## 2026-12-11（D3）

1. **schema 扩展**：新增 `kind_source`（env/guess/table/card）、`review{verdict,checked_on,evidence}`、`title_zh`。
2. **新工具 `review.py`**：按固定 seed 抽样；取陈述的中文片段到成品 PDF 回找（记录页 ±1 内 → `confirmed`；
   在别页找到 → `relocated` 并改写页锚；找不到 → `unlocated`）；只有 `kind_source=env` 且页锚对上/改正的
   记录才升 `reviewed`。
3. **本轮抽样 200 条**：DAG01 80 + DAG02 80 + SY02-27 40。结果 confirmed 117、relocated 39、unlocated 44；
   DAG 两卷共 **145 条升 `reviewed`**（DAG01 71 / DAG02 74）。
4. **SY02-27 的 40 条只有 11 条能在其成品 PDF 回找到**：该 PDF 219 页 / 7.4 万汉字，文本层与命题表不完全一致，
   其余 29 条记入疑点，待重导 PDF 或按原书页码人工核。
5. `疑点.tsv` 共 83 条（relocated 39 + unlocated 44），列：`brick_id / 问题 / 编号 / 陈述片段 / 证据`。
6. 全量 `validate.py` **0 error**；status 分布：已核 286 / reviewed 229 / published 57 / draft 15 / raw 3,217。

## 2026-12-12（D3b：SY02-27 页锚修复）

1. **根因**：SY02-27 命题表的「PDF页」是**底本 PDF 页**，不是成品页；译本把每讲首页压缩，
   偏移在 10–15 之间逐讲变化。此前机检 40 条只有 11 条对得上，就是这个原因。
2. **修复**：新增 `tools/fix_altanchors.py`，按「讲」枚举偏移 6–20，取该讲各条编号在成品页上命中率最高者；
   27 讲全部估出偏移（10–15），286 条锚点已重写。
3. **review.py 修 bug**：编号回退检查误用了「只留汉字」的页文本，永远匹配不到数字；改为用原始文本。
4. **复检**：SY02-27 重抽 40 条 → confirmed 38 / unlocated 2；DAG 两卷对 15 条 unlocated 按编号回查，
   修复 2 条（DAG01）。
5. 当前：3,804 条；status = raw 3,217 / 已核 286 / reviewed 231 / published 57 / draft 13；
   `疑点.tsv` 45 条（relocated 30 + unlocated 15）；`validate.py` **0 error**。
6. 说明：SY02-27 的陈述是命题表的**改写摘要**（不是 PDF 逐字文本），因此文本回找天然偏低，
   编号命中才是可信证据；其余 246 条按同一偏移规则已可定位，待下一轮抽样复核。

## 2026-12-13（D3c：全量机检）

1. **修 `review.py` 两个问题**：`len(pool) < n` 时会退化为全表抽样（漏掉 env 过滤），改成 `pool` 为空才回退；
   relocated 改为「在所有命中页里取离原记录最近的一页」，避免被前文引述带偏。
2. **DAG 两卷环境记录全查**：DAG01 438 条 → reviewed **413**（confirmed 259 / relocated 154）、unlocated 25；
   DAG02 469 条 → reviewed **448**（confirmed 257 / relocated 191）、unlocated 21。
3. **SY02-27 全 286 条复核**（按 12-12 的逐讲偏移）：confirmed 275 / relocated 9 / unlocated 2。
4. 当前分布：已核 286 / reviewed **945** / published 57 / draft 46 / raw 2,470；
   `疑点.tsv` 只留 unlocated **48 条**（relocated 已改锚，不再列为疑点）。
5. 口径：`reviewed` = 陈述内容与成品 PDF 页锚对得上（含 relocated 后改正），**不是数学审校**。

## 2026-12-14（D4/D5：说明书 v0 + 任务生成器）

1. **新增 `data/glc2.cards.jsonl` 17 条**：GLC II（arXiv:2405.03648v3）精读加注本的 17 张概念卡，
   三锚齐全、`related` → `concept:` 依赖，status=reviewed。
2. **写 `manual/manual_v0.md`**（10 页当量，底座盒说明书 v0）：封闭世界规则、卡片体系、
   提交格式（use/derive/subgoal/conclude/note 五种步型）、真实玩具例子（`T-0004`：
   `DAG01:ch04:prop6.3.7` 由 `DAG01:ch04:lem6.3.2` 装配）、惯例、领域地图、禁止项。
3. **新增 `tools/taskgen.py`** 并生成 `tasks/T-0001..T-0010.json`：从 reviewed 卡片出发，
   L2 链（目标依赖目标）+ L1 单目标；任务包含 goal/usable/budget/hidden/manual，校验 0 error。
4. 当前：**3,821 条**（reviewed 及以上 1,305）；`validate.py` 0 error；draft 46；deps 1,127。
5. **未做**：SY02-76 的 GLC II 正文陈述暂不抽——该工程 chunks 没有 `\ysrc` 页锚，需先定页锚规则
   （建议用 `工作/pages` 映射或重编译带 synctex），否则新卡只有两锚。

## 2026-12-15（D6：L0 裁判）

1. **新增 `tools/judge_l0.py`**：12 条结构检查——提交形状与 task_id/goal、步型五选一、
   `use` 在可用集且状态合格、依赖闭合、`bind` 类型一致、`derive` 规则白名单+只能引用前向步、
   `subgoal` 必须是合格卡、`conclude` 必须是目标且依赖已建立、全部目标都要 conclude、步数预算、
   重复 `use`、非法步号。提供 `--task/--sub` 单测与 `--selftest`。
2. **修 `taskgen.py`**：目标依赖必须全部可满足（此前 T-0002 的目标依赖一张 `raw` 段落，被 L0 判死）；
   重新生成 `tasks/T-0001..T-0010.json`（1 个 L2 + 9 个 L1），并为每个任务生成参考提交
   `tasks/ref/T-*.json`。
3. **自测**：10/10 任务最小提交通过；4/4 负面探针被拒（不存在卡、前向引用、空提交、超预算重复 use）。
4. 说明书玩具例子任务号同步为 `T-0003`（prop6.3.7 ← lem6.3.2）。
5. 积木库不变：3,821 条，`validate.py` 0 error。

## 2026-12-17（D7：GLC II 陈述首批入库）

1. **新增 `data/sy02-76.bricks.jsonl` 42 条**：SY02-76《几何 Langlands 猜想 II》ch01–ch06 的定理类环境
   （theorem 10 / lemma 11 / proposition 8 / corollary 12 / exercise 1），全部 status=raw，三锚齐全。
2. **页锚规则**（SY02-76 的 chunks 没有 \\ysrc）：
   - `orig_page`：把英文底本 `work/source_sections` 同 label 的正文分词，取 5/4 词前缀窗口＋滑动窗口，
     在 `work/pdftext/pNNN.txt` 里投票定位原书页；
   - `product_pdf_page`：中文陈述的最长汉字串前 10 字在 `源码/main.pdf` 全页文本里回找；
   - `translation_anchor`：`chunks/chNN.tex::行号`。
3. 46 条环境记录中 4 条无法同时拿到 orig+product 页锚（2 条纯公式/过短），本次只发布 42 条三锚齐全的，
   其余待人工；42/42 已回查成品页确实含该陈述片段。
4. 新增工具 `tools/extract_glc2.py`（剥 \\zhnote、去 label、解析 thm/lem/prop/cor/defn/quest/thmconstr）。
5. 累计 **3,863 条**；status：raw 2,512 / reviewed 962 / 已核 286 / published 57 / draft 46；`validate.py` **0 error**。

## 2026-12-18（D8：GLC II 依赖边核查 + L1 双裁判脚手架）

1. **SY02-76 依赖边核查**：42 条陈述共 24 个不同 \\ref 目标，全部是公式标签（e:…）或节标签（sss:…），
   没有指向可入盒陈述的引用 → deps 仍为空。\\thmref 等只出现在环境之外的正文与证明里，未计入。
2. **4 条未收记录定案**：ch05 的 `l:cosimpl plus part`、`c:cosimpl plus part` 在 chunks 中被整段注释掉
   （% 开头）→ 不进盒；ch03 `l:DS on KL exact`、ch06 `l:coaction functor term KL n` 为短公式型陈述，缺 orig 页 → 留人工。
3. **新增 `tools/judge_l1.py`**：取证包（逐步列出步型、所引卡片陈述/依赖/目标）→ J1 严格逻辑、J2 译文忠实两份 prompt →
   `--aggregate` 汇总（逐步 0/1/2，merge=min，双裁判一致率与 Cohen κ）。已为 10 个任务生成 `l1_packets/`（30 个文件）。
4. **环境问题**：DSH 自带 python 的 PyMuPDF（fitz）已不可用（`ModuleNotFoundError`），
   `review.py / map_pages.py / fix_altanchors.py` 暂时无法重跑，需重装 pymupdf 或换解释器。
5. 累计 **3,863 条**；status 不变（raw 2,512 / reviewed 962 / 已核 286 / published 57 / draft 46）；`validate.py` **0 error**。

## 2026-12-20（D9：L1 双裁判首次实跑）

1. **任务扩到 12 个**（T-0001..T-0012：1 个 L2 + 11 个 L1）。到不了 30：按「目标全部依赖都必须是已审（reviewed/已核/published）卡片」筛选，只有 12 个目标合格（其余目标的依赖落在 raw 段落或 concept id 上）。
   同步重生成 `tasks/ref/T-*.json` 与 `l1_packets/`（36 个文件）。
2. **judge_l0 修一处**：SY02-27 表的 deps 里有 `SY02-27.concept.*`（盒外术语，不是卡），不再要求它们「已建立」；
   selftest **12/12 通过、4/4 负面探针被拒**。
3. **两份独立裁判首次实跑**（J1 严格逻辑、J2 译文忠实，各自读取证包，互不可见）：
   - T-0003（prop6.3.7 ← lem6.3.2）：J1 = J2 = {步1:2, 步2:0}，goal_ok=false；
   - T-0001（cor2.2.6 + lem2.2.5 ← prop2.2.3）：J1 = J2 = {步1:2, 步2:0, 步3:0}，goal_ok=false；
   - 两组一致率 1.0、Cohen κ=1.0（样本仅 2 题 5 步，只说明这两题裁判一致）。
4. **重要发现**：`minimal_sub` 生成的「参考提交」只能过 L0，两份裁判都拒（结论跳跃：把引理直接当目标用）。
   说明书 §4 的玩具例子已改注为「L0-only 反例」，不再是合法装配示例。
5. 判词与汇总存 `l1_results/`（4 份判词 + 2 份 aggregate）；积木库不变：**3,863 条**，`validate.py` 0 error。

## 2026-12-21（D10/D11：装回 PyMuPDF + SY02-76 机检）

1. **PyMuPDF 装回**：`python -m pip install pymupdf` 成功（fitz 可导入），review/map_pages 恢复可跑。
2. **SY02-76 的 42 条重跑 review**（main.pdf）：confirmed 25、relocated 8（页锚已改正）、unlocated 9；
   **33 条升 reviewed，9 条降 draft**；`疑点.tsv` 重新生成为 57 条（原 48 + 新 9）。
3. **正例尝试失败（记录在案）**：在 1,338 张已审卡里找「近乎重述」的卡片对（3-gram Dice >0.55）有 148 对，
   但最高分对子都只差关键符号（`QCoh` vs `IndCoh`、`PreStklaft` vs `PreStk`、`Seqext` vs `Sq`），
   **不能**当「同一陈述的换述」拿来做正例——否则是造假题。决定：不凑正例。
4. 当前：**3,863 条**；status = raw 2,470 / reviewed 995 / 已核 286 / published 57 / draft 55；`validate.py` 0 error。
5. 下一步把任务设计改小（子目标化/多卡可用），再让裁判找正例；否则 12 个任务全是 L0-only 反例。

## 2026-12-22（D12：recall 任务 + 首个 L1 正例）

1. **新增 level-0 `recall` 任务 10 个**（T-0013..T-0022）：目标是一张已审定义卡，可用集就是它自己，
   提交 = `use` 它 + `conclude`。生成器 `tools/make_recall_tasks.py`（从 40 张「reviewed 且无依赖」的定义卡里取 10 张）。
2. **judge_l0 支持 recall**：只在 `task.type == "recall"` 时允许 `use` 目标卡；selftest **22/22 通过、4/4 负面探针被拒**。
   重生成 22 份参考提交与 `l1_packets/`（66 个文件）。
3. **首个 L1 正例**：T-0013（DAG01:ch01:def3.7.5）两份独立裁判都判 {步1:2, 步2:2}、**goal_ok=true**；
   一致率 1.0、κ=1.0。判词与 aggregate 存 `l1_results/T-0013.*`。
4. 现有任务：**22 个** = 10 个 L0(recall) + 11 个 L1 + 1 个 L2。说明：recall 只验证「引用—重述」链路，
   不算数学装配；真正的装配正例还没造出来（D10 那条结论仍然成立）。
5. 积木库不变：**3,863 条**，`validate.py` 0 error。

## 2026-12-23（D13：宽可用集任务 + 首个装配尝试判决）

1. **新增 `tools/widen_tasks.py`**，为 12 个装配任务做宽可用集版本 **T-0023..T-0034**（`type=assembly_wide`）：
   可用集 = 原 usable + 同节已审卡 + 同章定义卡（≤20 张）；每题附 `tasks/wide/T-*.worksheet.md`。
   T-0031/T-0032 的 usable 依赖闭包修好后，`judge_l0 --selftest` **34/34 通过、4/4 负面探针被拒**。
2. **第一个装配尝试**：让独立 solver（subagent）读 T-0025 worksheet（目标 prop6.3.7，6 张可用卡）写出 7 步提交：
   use lem6.3.2、prop6.3.4 及 4 张定义卡，conclude by [1,2]。
   - L0：**通过**（7 步，预算 30）。
   - L1（J1/J2 独立）：**步1–6 = 2，步7 = 0，goal_ok=false**（一致率 1.0，κ=1.0）。
     理由：引理 6.3.2 只给成对 ⊠ 与 Ψ_X 相容，命题 6.3.4 只给全忠实/完美域等价，推不出全局唯一对称幺半结构与 Ψ。
3. **结论**：仍没有真正的装配正例；唯一 L1 正例还是 recall 的 T-0013。当前瓶颈是卡库里缺少把局部结论拼到全局命题的中间引理——
   要么换更小的目标，要么补更多可引用卡（例如把证明里的中间断言也抽成卡）。
4. 判词存 `l1_results/T-0025.attempt.*`；任务总数 34（10 recall + 11 L1 + 1 L2 + 12 wide）；积木 3,863 条，`validate.py` 0 error。

## 2026-12-25（D14：DAG 证明积木 285 条）

1. **新增 `tools/extract_proofs.py`**：把 DAG 两卷的 `\\begin{proof}…\\end{proof}` 抽成 `kind=proof` 积木：
   `data/dag01.proofs.jsonl` **136 条**、`data/dag02.proofs.jsonl` **149 条**，共 **285 条**（status=raw）。
   - 编号：证明块之前最近的 `\\begin{env}[N]` 或 `\\pnum{N}` → `brick_id = {pkg}:{block}:pf{N}`；
   - 锚：`orig_page` 取文件头 `% source … p.N`（285/285 命中）；`translation_anchor = tex::行`；成品页先留 0（两锚即可，validate 0 error）。
2. **schema**：`kind` 枚举加入 `proof`。
3. 累计 **4,148 条**（3,863 + 285）；status：raw 2,755 / reviewed 995 / 已核 286 / published 57 / draft 55。
4. 用途（下一批）：这些证明文本是「缺口填空 / 证明装配」任务的中间步骤来源——把证明里的断言拆成可用卡，
   才能让 T-0025 这类目标有真正的桥接引理可用。
5. **validate.py 同步加 proof 到 KINDS**（否则 285 条报 kind 非法）；修后全量 4,148 条 0 error。
6. **gitee 配额满**：推送被拒（Repo size 1033.32MB > quota 1024MB）。gitee master 停在 `3b5c8055d`（缺 validate 的 proof 一行修复）；
   atomgit main = `7905510c9` 已含全部修复。需要清历史大文件后 gitee 才能继续推。

## 2026-12-26（D15：proof_step 积木 1,262 条）

1. **新增 `tools/extract_proofsteps.py`**：把 285 条 proof 积木按句号切成 `kind=proof_step` 的中间断言积木
   （`data/dag01.proofsteps.jsonl` 710 条、`data/dag02.proofsteps.jsonl` 552 条，共 **1,262 条**，status=raw）。
   每条：`brick_id = <proof_id>-sNN`、`statement_zh` 为该句（保留句号）、`deps = [父 proof 积木]`、
   `anchors` 继承父（`translation_anchor` 加 `#sNN`，`orig_page` 同父，成品页 0）。
2. **schema / validate.py** 的 kind 枚举加入 `proof_step`。
3. 累计 **5,410 条**（4,148 + 1,262）；status：raw 4,017 / reviewed 995 / 已核 286 / published 57 / draft 55；`validate.py` **0 error**。
4. 下批：用 proof_step 造「缺口填空」任务——给目标+证明句池，抽掉其中一句让 solver 补回，再交双裁判。

## 已知问题（下一批修）

1. **类型靠关键词猜**：`definition` 里混有「本章定义…」的叙述段落；人审时必须逐条改。
2. **页锚缺口**：DAG 约 10–13%、SY02-33 约 31% 未命中（纯公式段、跨章编号歧义、跨页段）。
3. **依赖边偏少**：DAG 只有约两成陈述显式引用编号；其余依赖要从「由…得」「见 §」、证明骨架里补。
4. **段落噪声**：`\pnum` 段落里有「以下是…：」「我们断言：」这类导语（DAG 共 99 条 <10 字），
   人审时合并或丢弃。
5. **SY02-33 类型单一**：只有 54 条，且 example 未收；概念卡已另立 `glc.cards.jsonl` 141 条补足。
6. **环境数 vs 积木数**：DAG01 真实环境 436 条（定理 30/定义 17/引理 119/命题 106/推论 84/按语 80）、
   DAG02 468 条，其余为 `\\pnum` 段落。类型字段仍是关键词猜测（definition 明显偏高）；
   D3 人审先按「环境记录优先、段落降级为 paragraph」处理，并在 schema 加 `kind_source` 标注来源。

## 下一步

- D3：人审 120 条（DAG01 40 + DAG02 40 + SY02-27 40），达到 `reviewed` 才进盒；同步补 `疑点.tsv`。
- D2b（已完成）：陈麟 54 条环境 + 141 张概念卡，共 195 条，覆盖定义与定理两层。
- D4（已完成）：说明书 v0 写在 `manual/manual_v0.md`。
- D5（已完成）：`tools/taskgen.py` + 10 个任务包。
- D6（已完成）：`tools/judge_l0.py` + 10 个任务参考提交 + 自测通过。
- D7（已完成）：SY02-76 页锚规则 + GLC II 前 6 章 42 条陈述入库。
- D8（已完成）：SY02-76 依赖边核查（0 条陈述引用）+ judge_l1 脚手架 + l1_packets。
- D9（已完成）：L1 双裁判实跑 T-0001/T-0003，κ=1.0；任务 12 个（1 L2 + 11 L1）。
- D10（部分完成）：正例不能靠「重述对」；已加 recall 类任务拿到首个 L1 正例（T-0013）。
- D14（完成）：DAG 证明积木 285 条入库（kind=proof）。
- D15（完成）：proof 按句切 proof_step 1,262 条入库。
- D11（完成）：pymupdf 已装回；SY02-76 重跑 review（33 reviewed / 9 draft）。
- D12（完成）：recall 任务 + 首个 L1 正例 T-0013。
- D13（完成）：宽可用集任务 12 个 + T-0025 装配尝试（L0 过、L1 拒）。
- 每晚 18:00 由定时任务继续（`schedule-81f1133e-02be-47b2-8204-db91f0e4f0a7`）。
