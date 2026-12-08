# M4 · shtuka、局部与函数域

> 函数域证明线、shtuka、Fargues–Scholze 与 p 进局部对应。

- 侧别：math
- 作品 14 部；陈述 516；证明 244；中文语料 994 段；已抽单元 0；填空 0；资料卡 233。

## 前置 / 后续 / 伴随

- → **M1**（feeds）：shtuka 与局部对应提供证明的算术侧

## 收录作品

| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SY02-131 | 椭圆曲线上半稳定丛的均匀化（Li–Nadler） | 44 | 138 | 87 | 707 | 0 | 0 | 51 | translate |
| SY02-95 | 局部几何Langlands中的谱分解（Raskin） |  | 124 | 92 | 0 | 0 | 0 | 0 | translate |
| SY02-30 | 驯顺分歧的几何朗兰兹对应 | 76 | 86 | 20 | 0 | 0 | 0 | 0 | translate |
| SY02-43 | 一般线性群局部Langlands对应讲义 | 37 | 61 | 17 | 0 | 0 | 0 | 29 | translate |
| SY02-26 | 局部Langlands对应的几何化 | 42 | 33 | 0 | 0 | 0 | 0 | 13 | translate |
| SY02-18 | shtuka及其模空间导论 | 46 | 19 | 6 | 0 | 0 | 0 | 0 | extract |
| SY02-15 | 相对朗兰兹对偶 | 65 | 16 | 1 | 287 | 0 | 0 | 47 | upgrade |
| SY02-19 | 几何朗兰兹的一个算术应用 | 56 | 13 | 5 | 0 | 0 | 0 | 0 | extract |
| SY02-32 | 迹公式与函子性_一个纲领的开端 | 39 | 10 | 2 | 0 | 0 | 0 | 31 | extract |
| SY02-96 | 从局部类域论到曲线（Fargues） |  | 10 | 1 | 0 | 0 | 0 | 0 | extract |
| SY02-28 | p进局部系统的刚性与Riemann-Hilbert对应 | 10 | 6 | 0 | 0 | 0 | 0 | 44 | extract |
| SY02-39 | Drinfeld-chtoucas与Langlands对应（Lafforgue） | 42 | 0 | 13 | 0 | 0 | 0 | 18 | extract |
| SY02-60 | 相对朗兰兹对偶 |  | 0 | 0 | 0 | 0 | 0 | 0 | skip |
| SY02-72 | 从几何到函数论朗兰兹（Gaitsgory 2016） |  | 0 | 0 | 0 | 0 | 0 | 0 | extract |

## 数据文件

- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）
- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）
- 资料卡：`datasets/<dir>/cards/`

## 训练注意

- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。
- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。
