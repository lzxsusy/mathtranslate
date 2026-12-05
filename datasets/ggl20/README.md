# 拓扑场论、高阶范畴及其应用

**底本**：Topological Field Theory, Higher Categories, and Their Applications（GGL 合集 #20（balasubramanian/ggl.html））

资料卡 14 张（概念 10 / 推导 4），随 [GGL 未译文献汉化流水线]逐日产出。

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
| A | 四维物理与对偶 | 9 |
| B | 扭化与拓扑 | 3 |
| C | 曲线与模空间 | 2 |

## 权利与状态

全部卡片 `rights = "rewritten"`：中文重写，公式照录，英文短引 ≤120 字符，不收原文段落。`status = "dev"` 表示 AI 自检通过、待人类认证。

## 同一篇论文的新资料集

本集是旧 GGL 流水线的产物，**已冻结**：不改写、不删除。同一篇论文（Kapustin, *Topological Field Theory, Higher Categories, and Their Applications*, arXiv:1004.2307）的 v1.0 规范重做版见 [`datasets/kap10/`](../kap10/README.md)——34 张卡、印刷页 1–22、逐字英文 `quote` + 中译 chunk 行号 `anchor`。两集口径差异（页码基准、track、引文与锚点规范）见 [`kap10/NOTES.md`](../kap10/NOTES.md)。
