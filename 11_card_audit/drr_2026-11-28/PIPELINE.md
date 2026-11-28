# DRR v1.0：深度残差审阅流水线

> 2026-11-28。为「几何 Langlands 综述 + 资料卡」的大规模复审设计。
> 目标不是再跑一遍「N 个 agent 各读全文」，而是把审阅变成一条**只传残差**的流水线：
> 每一级只处理上一级标记出来的、可证伪的最小问题；正文本身通过「恒等捷径」原样保留，
> 只有被证据推翻的局部才允许产生修正。

## 0. 为什么上一轮会失效

上一轮不是没有审计，而是审计的**产物**没有变成**可追踪的状态**。三类失效：

| 失效 | 表现 | 机理 |
|---|---|---|
| 覆盖失效 | 8 个 agent 各读全文，重复读同一批显眼段落，跨文件/跨卡的一致性问题无人负责 | 全文重读带来「熟悉感」，但不带来「覆盖率」；注意力集中在叙事主线，边角与状态字段没人看 |
| 判定失效 | 「和讲义一致」「读起来像原文」被当成「数学上为真」 | 没有盲验；先看了既有写法或别人的改法，产生锚定；把「来源如此」与「命题为真」混为一谈 |
| 落地失效 | 审计说已修，提交版仍是错的；修好的卡被后一次重生成覆盖 | 修复没有单一账本、没有提交纪律、没有回归闸门；「已修」是口头状态，不是可验证状态 |

一句话：**失效不在「读得不够多」，在「读完之后没有把结论变成带证据、带状态、带回归的账本」。**

## 1. 与 ResNet 的对应

| ResNet | 本流水线 |
|---|---|
| identity shortcut | 现有正文原样保留；没有通过 G2 的缺陷不得改文 |
| residual branch | 每一级只产出「修正量」：一条 defect / 一个 patch，不重写全文 |
| depth | 多级窄感受野：L0 全局定位 → L1 原子化 → L2 盲验 → L3 裁定 → L4 最小补丁 → L5 回归 |
| projection shortcut | 跨文件/跨语言（综述↔卡↔原文）用显式 anchor map 对齐，不靠「语义相似」 |
| batch norm / gate | G0–G5 闸门；没过的残差回流，不进入正文 |
| degradation problem | 每级只做小修正，禁止「顺手重写」；深度增加不等于改动增加 |

关键不是「层数多」，而是**每一层的输入是上一层的残差，而不是原始全文**。

## 2. 角色与职责

| 层 | 角色 | 输入 | 输出 | 禁止 |
|---|---|---|---|---|
| L0 | Warden（框架设计者/裁定者） | 全文 + 外部反馈 + 账本 | defect ledger、裁定、争议表 | 亲自改文、亲自逐条校对 |
| L1 | Normalizer | L0 的 defect | 原子 Review Unit（RU） | 补全证据、下结论 |
| L2 | Blind Verifier | 单个 RU + 最小上下文 | uphold / overturn / uncertain + 证据 | 看外部建议改法、看其他 verifier 结论、读全文 |
| L3 | Adjudicator | 冲突 RU + 全部证据 | binding disposition | 用「多数票」代替证据 |
| L4 | Patch Author | binding disposition + 精确 span | 最小 diff | 改 span 之外的字、顺手统一文风 |
| L5 | Regression Verifier | diff + 邻域 + 全量机械门 | pass / fail + 回归项 | 重读全文、重新裁定 |
| L6 | Consistency Auditor | 全仓库结构化数据 | hash/taxonomy/status/link 报告 | 读正文做数学判断 |

L0 只做一次全文阅读（the stem convolution）；此后所有层都不再要求「通读」。

## 3. Review Unit（RU）

每条 RU 是一个 JSON 对象，最小字段：

```json
{
  "id": "A1",
  "origin": "external | lead | regression",
  "domain": "survey | glc-card | kw-card | kw-doc | map | mechanical",
  "severity": "P1 | P2 | P3",
  "anchor": {"file": "...", "line_start": 169, "line_end": 169, "quote": "..."},
  "question": "一句可证伪的问题，不含结论",
  "claim_type": "math | source | consistency | status | mechanical",
  "source_refs": [{"file": "...", "page": "...", "eq": "..."}],
  "context_window": "只给 anchor ±N 行或指定字段",
  "cross_refs": ["其他必须同时检查的锚点"],
  "proposed_fix_hidden": "外部建议原文；L2 不可见",
  "status": "open | verifying | adjudicated | patched | regressed | disputed"
}
```

**准入条件（G0）**：先固定被审 commit（不是工作树）；没有精确 anchor、没有可证伪问题、没有至少一个证据入口的，不得进入 L2；退回 L0 补。所有引用/哈希复算以被审 commit 为准，**不得用工作树反驳针对提交版的意见**。

## 4. 闸门

- **G0 准入**：RU 完整性。
- **G1 盲验**：P1 至少两名独立 verifier（一名来源核验、一名数学核验）；P2/P3 至少一名。两人结论一致 → 进入 G2；不一致 → L3。
- **G2 裁定**：只有「原文逐字」「数学反例/证明」「跨文件可机械核对的事实」三类证据可以 binding。外部意见、既往审计、作者偏好都只是线索，不是证据。
- **G3 补丁最小性**：diff 只能落在 RU 的 span；不允许改邻句、不允许顺手统一术语；状态标签只能降不能升（除非有证明）。
- **G4 回归**：跑全量机械门（lint / schema / hash / link / taxonomy / status），并检查被改 anchor 的所有入链。审计报告里的「已修」必须对应一个 commit；只在工作树里的修复一律视为未修。
- **G5 发布**：残余（disputed / uncertain）单列；没有「已全部修完」这种话，只有「本轮 residual 为空」或「residual 如下」。

## 5. 盲验规则

1. Verifier 只看到：`anchor.quote`、`question`、`source_refs`、`context_window`。**看不到**外部建议改法、严重级别、其他 verifier 的结论。
2. Verifier 可以申请至多 2 个额外证据页；由 L1 提供，不得自行扩大阅读范围。
3. 来源核验必须给**逐字引文 + 页码/公式号**；数学核验必须给**证明或反例**，不能只给「我认为」。
4. 允许 `uncertain`；`uncertain` 不丢人，强行二选一才是失败。
5. 同一 RU 的两名 verifier 使用不同方法：一人「回原文」，一人「不看原文、只判断数学/逻辑是否成立」。两者都过才叫稳。

## 6. 残余循环

```
L0 defect → L1 RU → L2 verdict → (冲突) L3 → L4 patch → L5 regression
                                      ↑                         |
                                      └── 新 defect（回归/邻域）──┘
```

停止条件（任一）：
- residual 为空；
- 预算耗尽；
- 同一 RU 连续两轮 `uncertain` → 进入争议表，不再自动修。

争议表是**交付物**，不是失败：它是给专家写邮件时最值钱的部分。

## 7. 度量

| 指标 | 定义 | 用途 |
|---|---|---|
| 缺陷产出率 | 每 1k 行确认 defect 数 | 判断哪类文档最脆 |
| 误报率 | overturn / 总 external findings | 判断外部审核的可信度 |
| 逃逸率 | 回归阶段新发现 / 已修 | 判断闸门是否漏 |
| 补丁抖动 | 同一 span 被改次数 | 判断是否在「猜」 |
| 来源覆盖 | 有逐字引文的 RU / 总 RU | 判断证据强度 |
| 状态膨胀 | 被降级的 complete/proof 数 | 判断此前的「已证」有多少是虚的 |

## 8. 本轮的落地方式

- 外部反馈 45 项全部进入账本，但**不预设其对**；每项都要过 G1。
- L0 额外加入本轮通读发现的 defect（尤其外部反馈没提的跨文件/状态问题）。
- 分域并行只发生在 L2（互不共享上下文）；L4 补丁按文件域串行，避免并发覆盖。
- 最终交付：`ledger.jsonl`、`verdicts/`、`adjudication.md`、`disputes.md`、`CHANGELOG.md`。
