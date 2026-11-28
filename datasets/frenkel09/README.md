# 规范场论与朗兰兹对偶

**底本**：Edward Frenkel, *Gauge Theory and Langlands Duality*, Séminaire Bourbaki no 1010, Juin 2009, arXiv:0906.2747v1, 32 页。中译：`SY02-51`（28 页译注本，2026-11-28）。

本集是 v0.1 种子集，目前 **1 张概念卡 + 1 张推导卡**，`rights = "rewritten"`、`status = "dev"`、`source-only`。概念卡覆盖 F09 的物理侧主线，推导卡把“S-对偶 → 镜像 → 三角”的两步构造拆开；后续可扩为 S-对偶、Nahm/Arthur、六维起源等 3–5 张。

## 目录

| 文件 | 用途 |
|---|---|
| `README.md` | 本文件 |
| `META.json` | 底本元数据 |
| `SCHEMA.md` | 卡片 JSON 规范 |
| `MAP.md` | 文章骨架与卡片分布 |
| `cards/concepts/` | 概念卡 |
| `cards/derivations/` | 推导卡 |
| `index.jsonl` | 检索索引 |
| `verification.jsonl` | 逐条回源核对记录 |
| `notes.md` | 通读与核对笔记 |

## 首卡

| id | 轨 | 主题 |
|---|---|---|
| `frenkel09/concept/gauge-theory-langlands-bridge` | E | S-对偶 → 扭化/紧化 → Hitchin 镜像 → 膜/线算子/三角 → Nahm/Arthur/6d |
| `frenkel09/deriv/sdual-to-triangle` | E | 把 (5.2) 与 (5.4) 复合，得到三角 (5.3) 的下边 |

## 权利与状态

中文重写，公式照录，英文短引不超过 120 字符；不收原文段落。`status = "dev"` 表示 AI 自检 + 逐条回源，尚未人类认证；`verification.jsonl` 记录每条断言的核对位置。底本 PDF 不入仓，见 `langlands_src/frenkel-gauge-theory-langlands-bourbaki-0906.2747.pdf`。

## 与已有集的关系

- `kw06/`：Kapustin–Witten 2006 的 S-对偶、镜像对称、Hitchin 模空间、Hecke 特征层；本集首卡用其四张卡作 `see_also`（跨集只作阅读入口，不放进 `related`，以免 `--set` 校验把跨集 id 判成 broken）。
- `ggl08/`：Witten《Geometric Langlands from Six Dimensions》；与本集同看可对照“六维起源”的两种讲法。
- `benzvi_glc/`：Ben-Zvi 综述；本集不重复其叙事，只补 F09 的物理机制。
