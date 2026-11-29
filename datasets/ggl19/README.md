# 量子几何朗兰兹对偶、规范理论与平坦联络模空间的量子化

**底本**：A Note on Quantum Geometric Langlands Duality, Gauge Theory, and Quantization of the Moduli Space of Flat Connections（GGL 合集 #19（balasubramanian/ggl.html））

资料卡 12 张（概念 8 / 推导 4），随 [GGL 未译文献汉化流水线]逐日产出。

## 目录

| 文件 | 用途 |
|---|---|
| `README.md` | 本文件 |
| `MAP.md` | 文章骨架与卡片分布 |
| `SCHEMA.md` | 卡片 JSON 规范 |
| `cards/concepts/` | 概念卡 |
| `cards/derivations/` | 推导卡 |
| `index.jsonl` | 检索索引 |
| `terms.tsv` | 术语对照表 |
| `notes.md` | 通读笔记（含核对与勘误） |
| `excerpts.md` | 关键段落精译 |
| `errata.tsv` | 勘误登记（九列） |
| `XREF.md` | 外部校正底稿（arXiv/INSPIRE） |
| `trace.md` | 思考链：判断点与理由 |
| `workflow.md` | 本篇工作流 |
| `train.jsonl` | SFT 训练样本（原文窗口 → 卡片） |

## 轨道分布

| 轨 | 名称 | 张数 |
|---|---|---|
| B | 扭化与拓扑 | 2 |
| C | 曲线与模空间 | 2 |
| D | 二维、膜与算子 | 3 |
| E | Langlands 与翻译器 | 5 |

## 权利与状态

全部卡片 `rights = "rewritten"`：中文重写，公式照录，英文短引 ≤120 字符，不收原文段落。`status = "dev"` 表示 AI 自检通过、待人类认证。

## 后继（2026-11-30）

同一篇论文已按 v1.0 规范重做为 **30 张系统卡**：`datasets/kp08/`（23 概念 + 7 推导，印刷页口径、逐字英文 quote、中译 chunk 行号锚点），中译注本在 `08_source_code/SY02-57_量子几何朗兰兹对偶（Kapustin）/`。本集（ggl19）的 12 张卡是 2025 年旧流水线产物，**保留原样、不改写**；两集互为参照，口径差异见 `datasets/kp08/NOTES.md`。
