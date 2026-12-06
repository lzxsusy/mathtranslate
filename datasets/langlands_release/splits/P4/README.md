# P4 · 量子 Langlands 的物理构造

> 边界条件、D-模、顶点代数与量子 Langlands 对偶的构造。

- 侧别：physics
- 作品 5 部；陈述 2；证明 0；中文语料 0 段；已抽单元 0；填空 0；资料卡 136。

## 前置 / 后续 / 伴随

- → **P1**（companion）：量子 Langlands 是 KW 主线的量子化

## 收录作品

| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SY02-67 | 边界条件、D-模与共形块的量子 Langlands 对偶（Frenkel–Gaiotto） |  | 1 | 0 | 0 | 0 | 0 | 36 | extract |
| SY02-71 | 量子朗兰兹对应（Gaitsgory） |  | 1 | 0 | 0 | 0 | 0 | 10 | extract |
| SY02-57 | 量子几何朗兰兹对偶（Kapustin） |  | 0 | 0 | 0 | 0 | 0 | 30 | extract |
| SY02-63 | 亏格零解析几何Langlands的顶点代数构造（Gaiotto） |  | 0 | 0 | 0 | 0 | 0 | 60 | extract |
| SY02-75 | Vafa–Witten 理论：不变量、Floer 同调、Higgs 丛、与几何 Langlands 对应 |  | 0 | 0 | 0 | 0 | 0 | 0 | extract |

## 数据文件

- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）
- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）
- 资料卡：`datasets/<dir>/cards/`

## 训练注意

- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。
- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。
