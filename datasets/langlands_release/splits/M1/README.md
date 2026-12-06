# M1 · 证明与主源

> 几何 Langlands 猜想的原始证明与主源论文。

- 侧别：math
- 作品 7 部；陈述 384；证明 126；中文语料 1152 段（29,831 字）；已抽单元 0；填空 0；资料卡 590。

## 前置 / 后续 / 伴随

- ← **M3**（feeds）：Satake/Hecke 是 GLC 证明的第一段
- ← **M4**（feeds）：shtuka 与局部对应提供证明的算术侧

## 收录作品

| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SY02-52 | Whittaker范畴的局部与整体（Gaitsgory） | 108 | 73 | 30 | 0 | 0 | 0 | 161 | translate |
| SY02-53 | 正特征下的几何Langlands（Chen–Zhu） | 63 | 69 | 28 | 0 | 0 | 0 | 113 | translate |
| SY02-87 | 裤子上的SL2-PGL2几何Langlands与定型性猜想 |  | 66 | 52 | 0 | 0 | 0 | 0 | translate |
| SY02-35 | 几何Langlands猜想I_函子的构造 | 59 | 34 | 7 | 0 | 0 | 0 | 210 | translate |
| SY02-47 | Raskin射影曲线上的几何Langlands讲义 | 25 | 28 | 3 | 0 | 0 | 0 | 0 | extract |
| SY02-46 | Laumon布尔巴基906Drinfeld-Langlands对应 | 15 | 16 | 2 | 0 | 0 | 0 | 14 | extract |
| SY02-55 | 几何朗兰兹猜想 GL2 证明纲要 | 96 | 98 | 4 | 1152 | 0 | 0 | 92 | extract |

## 数据文件

- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）
- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）
- 资料卡：`datasets/<dir>/cards/`

## 训练注意

- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。
- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。
