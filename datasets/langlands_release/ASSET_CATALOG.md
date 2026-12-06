# ASSET CATALOG · 自有资产分门别类与关联键

> 自动生成：`datasets/langlands_release/tools/build_catalog.py`。数字随清单变化。

## 0. 一句话

本库的资产不是“一堆文章”，而是 **6 个可独立发布的族**：译注工程、文本单元、填空、资料卡、视频、评测；全部用 `work_id` 与 `split` 两个键串起来，下游按板块取包、按 `grade` 加权、按 `status` 过滤。

## 1. 资产族总表

| 族 | 数量 | 现状 | 关联键 | 可信度字段 |
|---|---:|---|---|---|
| 译注工程 | 104 部（库内 219） | 207 部有 LaTeX；113 个成品 PDF | `work_id` | `grade` / `authority_grade` / `readiness_grade` |
| 文本单元 | 353 条（原型） | 2 部作品；目标 10,000 | `unit_id` → `work_id` | `quality.tier` |
| 填空 | 100 条（原型） | 2 部作品；目标 20,000 | `cloze_id` → `unit_id` | `difficulty` |
| 资料卡 | 2616 张（映射 88 集） | 另有 440 张未映射 | `work_id` / `card_dir` | `status` dev/draft/reviewed/published |
| 视频 | 83 项 / 620.4h | 无字幕；L1 全量、L4 精选 | `bvid` → `split` | `L1/L2/L3/L4` 层 |
| 术语 | 2,400 条 | 564 已确认 | `term_en` / `term_zh` | confirmed/candidate |
| 导读/综述 | 5 页 + 6 个讲义笔记工程 | 综述 v2.0.7 | `split` | 人工审阅 |
| 评测 | 1 个文件（原型） | 目标 500 题 | `split` + holdout | 与训练隔离 |

## 2. 按板块

| 板块 | 作品 | 单元 | 填空 | 卡 | 视频项 | 视频 h | 评级分布 |
|---|---:|---:|---:|---:|---:|---:|---|
| M1 · 证明与主源 | 7 | 0 | 0 | 498 | 12 | 71.4 | A1/B3/C1/D1/S1 |
| M2 · 导论、讲义与综述 | 19 | 293 | 67 | 422 | 45 | 342.8 | A5/B8/C4/D1/S1 |
| M3 · 几何 Satake、Hecke 与量子 Langlands | 10 | 60 | 33 | 176 | 1 | 1.1 | A5/B3/C1/S1 |
| M4 · shtuka、局部与函数域 | 13 | 0 | 0 | 182 | 24 | 186.8 | A5/B5/D1/S2 |
| M5 · Hitchin、Higgs 与谱簇 | 7 | 0 | 0 | 144 | 0 | 0.0 | A3/B3/C1 |
| M6 · 范畴、叠与 D-模工具 | 12 | 0 | 0 | 239 | 0 | 0.0 | A3/B7/C1/D1 |
| M7 · 顶点代数与手征代数 | 2 | 0 | 0 | 0 | 0 | 0.0 | B2 |
| P1 · S-对偶与拓扑场论（KW 主线） | 11 | 0 | 0 | 386 | 0 | 0.0 | A4/B2/C5 |
| P2 · 镜像对称、Hitchin 与几何内窥 | 5 | 0 | 0 | 174 | 1 | 18.4 | A1/B2/C2 |
| P3 · 超对称规范理论前史 | 4 | 0 | 0 | 50 | 0 | 0.0 | C4 |
| P4 · 量子 Langlands 的物理构造 | 5 | 0 | 0 | 136 | 0 | 0.0 | A3/B2 |
| X1 · 物理 ↔ 数学的翻译 | 4 | 0 | 0 | 24 | 0 | 0.0 | A2/B1/C1 |
| GMN · 谱网络与 BPS 态 | 5 | 0 | 0 | 0 | 0 | 0.0 | A4/B1 |

## 3. 关联键

- `work_id`：作品主键（如 `SY02-45`），连接译注、单元、填空、卡、视频标签。
- `split`：板块主键（M1–M7/P1–P4/X1/GMN），单元/卡/视频只归一个 primary split。
- `card_dir`：资料卡目录（如 `glc`、`whittaker`），需经 `CARD_DIRS` 映射到 `work_id`。
- `unit_id`：`LG-<work>-<TYPE>-<NNNN>`，如 `LG-SY02-45-T-0004`；`cloze.unit_id` 回指。
- `bvid`：B 站视频主键；`split` 由标题关键词映射，人工可覆盖。

## 4. 关联强度（给下游的默认规则）

| 关系 | 强度 | 用法 |
|---|---:|---|
| 同一 `work_id` | 1.0 | 必须同包 |
| 同一 `split` + doc edge（prereq/feeds/companion） | 0.7 | 同 batch 分层采样 |
| 同一 `split` 的兄弟作品 | 0.4 | 可同包，按 grade 加权 |
| 跨 split 但共享 card_dir | 0.3 | 只做检索/提示，不混训 |
| 仅有标题相似 | 0.1 | 不用于训练 |

## 5. 评级字段

| 字段 | 含义 | 取值 |
|---|---|---|
| `grade` | 综合语料等级（权威 × 就绪） | S/A/B/C/D |
| `authority_grade` | 底本权威性 | S/A/B/C |
| `readiness_grade` | 翻译/校订/公式/术语就绪度 | S/A/B/C/D |
| `status` | 可训练性 | trainable / review_first / translate_first / exclude |
| `weight` | 建议采样权重 | 1.0 / 0.85 / 0.7 / 0.45 / 0 |

> 评级是**元数据级预筛**，不是学术鉴定；`rating_confidence=low` 的条目必须人工复核后才能进训练集。
