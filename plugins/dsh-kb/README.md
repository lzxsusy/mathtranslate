# dsh-kb v1.1 — 数译知识库：从「高亮器」到「定位器」

DSH 插件。把一句关于数学文献的困惑，定位到**某书 · 某节 · 某定理 · 原书某页**，并给出可直接引用的 `cite`、原文摘录、依据和读它之前缺的预备知识。

> 兼容性（v1.1.0，2026-12-25）：在 DSH Desktop **`0.4.0-alpha.1`** 上热加载并实测 10 个工具；
> `engines.dsh` 声明为 `^0.4.0-alpha.1`。验收脚本 PASS 18 · FAIL 0 · SKIP 2；41 项单元测试全过。

## v1.1 更新（2026-12-25）

- **适配 DSH 0.4.0-alpha.1**：`engines.dsh` 从 `^0.3.0-rc.4` 更新到 `^0.4.0-alpha.1`。旧声明在 DSH 0.4 启动时被判为 `incompatible-version`，插件不会注册；更新后实测热加载成功，10 个 `kb_*` 工具全部可用。
- **知识单元层重建**：从 AtomGit `main` 最新提交 `797809640` 的干净快照重跑全库构建。
  **110,316 → 188,221 个单元（+77,905，+70.6%）**、**135 → 253 部作品（+118）**；
  带编号陈述 31,884 → 45,882（+13,998），带原书页单元 72,465 → 80,360（+7,895）。
- **译文层刷新**：48,765 → **50,130 段**、84 → **86 个工程**、395.4 → **406.5 万汉字**（+1,365 段）。
- **资料卡层合并**：保留原包 5,675 张并合入最新提交导出的新增卡，去重后 **5,681 张 / 76 部作品**（默认不检索 `draft`，已核可检索 2,101 张）。
- **原文层**：仍是 **7,644 段 / 33 个工程**；这次没有新增公开原文抽文。
- 检索边界、性能与构建告警见下文；**体量变大不等于每条新作品都有页码**。

## 先分清：定位器 vs 高亮器

| | 高亮器（v0.4 的 `kb_search`，保留） | 定位器（v1.0 新增 `kb_locate`） |
|---|---|---|
| 检索单位 | 资料卡 / 译文段 / 原文段 | **知识单元 unit**：书、章、节、类型、编号、原书页、TeX 行号 |
| 回答什么 | 「哪段文字提到了这个词」 | 「**哪个定理**、在**哪本书哪一节哪一页**、凭什么」 |
| 引用 | 卡片 id + 页码 | 一句 `SY08-02《凝聚层的导出范畴》§3.2 定理 3.2.1（原书 p.548）` |
| 词不达意时 | 按词频凑几条 | `located:false` + 低置信候选，并说明缺什么 |
| 适合 | 已知术语，找材料 | 不知道自己不知道什么，先定位 |

一句话：**`kb_search` 告诉你「哪段话提到了它」，`kb_locate` 告诉你「它到底是什么、在哪、凭什么、读之前还缺什么」。**

一次定位返回的每条 locator 都带：

- `cite`：固定格式的引用，可直接写进笔记；
- `excerpt`：原书那句话（不是摘要）；
- `why`：命中了哪些概念/性质，为什么排这里；
- `needs`：读懂它之前应先看的定义（带 cite 和 uid）；
- `confidence`：`high / medium / low`。

## 工具（10 个）

| 工具 | 用途 |
|---|---|
| `kb_locate(question, work?, kind?, limit?)` | **定位**：问题 → 可引用的单元列表（新） |
| `kb_get_unit(uid \| work+number \| work+section)` | 取单元全文、引用关系、前后单元、对齐译文（新） |
| `kb_outline(work, depth?, numbers_only?)` | 看一部书的章节目录与编号（新） |
| `kb_neighbors(uid, dir?)` | 先修 / 被引用 / 证明 / 相邻编号陈述（新） |
| `kb_search(query, layer?, ...)` | 原来的三层检索（cards / zh / source） |
| `kb_card(id)` | 单张资料卡全文 |
| `kb_brief(work? \| query?)` | 阅读前置包（跨书线索） |
| `kb_source(pkg, page?, query?)` | 底本原文整页 |
| `kb_zh(pkg, para?, query?)` | 中文译文前后文 |
| `kb_stats()` | 卡片层 + 原文层 + 译文层 + 知识单元层现状 |

所有工具返回 `{ ok, text, value? }`：`text` 是给人/Agent 读的 markdown，`value` 是同一结果的结构化对象。

## 安装（本地）

```bash
# 1) 知识单元数据（A 的构建产物）已随包放在 data/kb；若刚重建过，刷新它：
node -e "require('fs').cpSync('out/kb','data/kb',{recursive:true})"

# 2) 看会装什么（不写文件）
python install.py --dry-run

# 3) 安装（会先备份 node_modules/dsh-kb → dsh-kb.bak-<时间戳>）
python install.py
```

装完**完全退出 DSH 桌面端再打开**（或在命令面板 Reload）生效。安装脚本不会碰 profile 里的其他文件；失败会自动回滚。

## 三个真实调用

### 1. 定位：`kb_locate`

```json
{ "question": "什么是全忠实函子？" }
```

示例输出（v1.0 历史示例，仅用于说明字段结构；扩充语料后的排序与候选数以当前数据为准）：

```markdown
# 定位：什么是全忠实函子？

意图：概念 全忠实 / 函子 · 性质 全忠实 · 问法 definition

## 结论

[1] **SY08-02《凝聚层的导出范畴》§1.1 定义 1.3（原书 p.521）**
  它说：若自然映射 Hom(X,Y)→Hom(FX,FY) 对任意两个对象 X,Y∈C 都是双射，
  则称函子 F:C→D 为全忠实的。
  为什么是它：命中概念「全忠实」「函子」（statement）+ 困惑点「全忠实」（statement）；§1.1 本节定义
  去读：kb_get_unit(uid="SY08-02:1.1:definition:1.3")
  置信度：high

[2] **SY07-05《圏論（梶浦宏成）》§4.1 定义 4.12（原书 p.66）**
  它说：……若对任意对象 X,Y，映射 Hom_C(X,Y)→Hom_C'(FX,FY) 都是单射，
  则称 F 为忠实函子；若还是全单射，则称 F 为全忠实函子。
  为什么是它：命中概念「全忠实」「函子」（statement）+ 困惑点「全忠实」（statement）；§4.1 本节定义
  缺预备：§3.8 定义 3.34（单射）
  去读：kb_get_unit(uid="SY07-05:4.1:definition:4.12")
  置信度：high
```

### 2. 取全文：`kb_get_unit`

```json
{ "uid": "SY08-02:3.2:theorem:3.2.1" }
```

示例输出（v1.0 历史示例；同一 uid 的字段结构不变）：

```markdown
# SY08-02:3.2:theorem:3.2.1

- 作品：SY08-02《凝聚层的导出范畴》
- 类型：theorem · 编号 3.2.1
- 章：§3 导出范畴之间的全忠实函子
- 节：§3.2 凝聚层导出范畴之间的全忠实函子
- 原书页：p.548
- 源码：chunks/ch03a.tex:173–175
- 置信度：exact

## 陈述

设 F 是从范畴 D^b(M) 到范畴 D^b(X) 的正合函子……假设 F 全忠实，并且有右（或左）伴随函子。
则存在对象 E∈D^b(M×X)，使得 F 同构于由 (30) 定义的函子 Φ_E，且对象 E 在同构意义下唯一确定。

## 前后单元
← SY08-02:3.2:section:3.2
→ SY08-02:3.2:theorem:3.2.2
```

### 3. 旧检索照旧：`kb_search`

```json
{ "query": "Hecke 特征层", "limit": 3 }
```

示例输出（v1.0 历史示例；当前 `kb_search("Hecke 特征层")` 首条仍是同 id 的卡片）：

```markdown
[1] Beilinson-Drinfeld 定理：Aut_σ 是 Hecke 特征层  (glc.concept.hecke-eigensheaf-oper)
   已核（≥2 轮） · concept · glc · p.70–71
   对每个 V∈Rep(Ǧ)，H_{V,x} 在 Aut_σ 上等于张量 V_{σ,x}，故它是 Hecke 特征层。…
```

## 数据与探测顺序

```
data/kb/          # 知识单元层：188,221 units / 253 部作品（units.jsonl.gz + works/sections/terms + build_report.json）
data/cards/       # 5,681 张资料卡 / 76 部作品（已验证+已核 2,101 张；draft 仅显式请求时参与）
data/zh/          # 50,130 段可检索中文译文 / 86 个工程（压缩存放：zh_paragraphs.jsonl.gz）
data/src/         # 7,644 段底本原文抽文 / 33 个工程（src_paragraphs.jsonl.gz）
```

> 知识单元、译文和原文三个大层都以确定性 gzip 随包发布；解包后包体约 **54 MiB**（`units.jsonl.gz` 约 36 MB，原 315 MB 的 `units.jsonl` 压缩到 11.4%），避免仓库单文件超过 100 MiB。运行时在内存中解压。DSH `0.4.0-alpha.1` 本机实测：知识单元首次按需加载约 **4.6 s**，之后 warm p50 约 **0.17–0.24 s**。更大的索引换来更广的定位范围，也意味着首次加载与内存占用增加。

运行时按 `repo/data/kb → repo/kb → 包内 data/kb → out/kb → out` 探测。`repo` 配置项语义与旧版一致：给了外部仓库就优先用外部数据；没有 `units.jsonl` 时 6 个旧工具照常工作，4 个新工具明确报「引擎未就绪」，不会硬凑。

## 验收

```bash
node tests/acceptance.mjs        # PASS / FAIL / SKIP
node tests/acceptance.mjs --json # 机器可读
```

覆盖设计 §5 的 A1–A10（定位准确性、拒答、确定性、目录、取全文、源码行号）、旧工具回归（含与 v0.4.0 逐字对比）、`kb_stats` v2 字段、冷启动 < 5 s、warm p50 < 500 ms。

**SKIP 不等于通过**：没有 A 的产物或 B 的模块时明确打印 SKIP；只有真实断言失败才返回非 0 退出码。

升级前 v1.0.1 在旧数据（110,316 units / 135 works）上复跑同为 **PASS 18 · FAIL 0 · SKIP 2**，warm p50 约 140 ms；升级后的结果如下。

2026-12-25 在 **188,221 units / 253 works** 上复验：`node tests/acceptance.mjs` **PASS 18 · FAIL 0 · SKIP 2**（C4 缺少旧版包可对照、C6 引擎缺失降级不适用）；`node --test tests/` **41 pass / 0 fail**；独立金标 `qa/run_gold.mjs` **13 PASS / 0 FAIL**；独立结构 QA `ERRORS 0 / WARNINGS 1`。在运行中的 DSH `0.4.0-alpha.1` 里，`kb_stats / kb_outline / kb_locate / kb_search` 均实际返回了新数据的结果（例如新增作品 `SY22-12` 可查目录并定位到 §1.2）。

## 边界

- 纯 JS、零外部依赖、不联网、不调模型；只做索引与检索，不生成数学内容。
- 定位质量取决于构建产物的结构还原（A）与打分（B）；`build_report.json` 里的告警会汇总到 `kb_stats`。
- 译文对齐只有单元带 `zh_para_ids` 时才精确；没有时如实提示用 `kb_zh` 查同书译文，不假装对齐。
- 卡片/原文/译文三层数据沿用旧包的证据与可信度标记；`draft` 卡默认不参与检索。
- **新索引的覆盖并不均匀**：253 部作品中 239 部有 TeX、14 部走中文兜底；虽然带页单元从 72,465 增至 80,360，但新收录的 118 部里相当一部分源文件没有原书页标记，所以带页率从 65.7% 降到 42.7%。没有页码的单元仍可定位，但引用时须回原文核页。本次构建记录 244 条告警（主要为未解析的 `\ref`、空公式文本）；独立结构 QA 另提示 `SY02-94` 有陈述但未识别到编号/页码，这些限制未隐藏。
- `data/kb/units.jsonl.gz` 是新的压缩发布形态，`loadKb` 仍兼容原来的 `units.jsonl` 与 `*.units.jsonl`；源码/构建输出保持明文，随包分发时压缩。

## License

CC-BY-4.0。数据来源与校对记录见 `data/cards` 各卡的 `sources` / `review` 字段。
