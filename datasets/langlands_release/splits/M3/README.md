# M3 · 几何 Satake、Hecke 与量子 Langlands

> 从 Satake 同构到 Hecke 特征层、Kloosterman 层与量子化。

- 侧别：math
- 作品 10 部；陈述 591；证明 333；中文语料 0 段；已抽单元 60；填空 33；资料卡 176。

## 前置 / 后续 / 伴随

- ← **M6**（prereq）：D-模/可因子化层是几何 Satake 的语言
- → **M1**（feeds）：Satake/Hecke 是 GLC 证明的第一段
- ← **M5**（companion）：Hitchin 谱簇给 Satake 的几何图像
- ← **X1**（feeds）：物理翻译回数学，落到几何 Satake

## 收录作品

| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SY02-97 | 仿射特征层的谱化身与模导出Satake |  | 257 | 179 | 0 | 0 | 0 | 0 | translate |
| SY02-17 | 仿射Grassmann簇与几何Satake等价 | 89 | 132 | 65 | 0 | 0 | 0 | 176 | translate |
| SY02-70 | Gaitsgory消失猜想 |  | 51 | 29 | 0 | 0 | 0 | 0 | translate |
| SY02-69 | 几何朗兰兹猜想（Frenkel-Gaitsgory-Vilonen） |  | 42 | 16 | 0 | 0 | 0 | 0 | translate |
| SY02-36 | 约化群的Kloosterman层 | 61 | 34 | 26 | 0 | 0 | 0 | 0 | translate |
| SY02-20 | 几何Satake范畴迹与志村簇算术 | 59 | 24 | 7 | 0 | 0 | 0 | 0 | extract |
| SY02-45 | Scholze布尔巴基1252几何Langlands的证明 | 45 | 23 | 3 | 0 | 60 | 33 | 0 | extract |
| SY02-40 | Arkhipov–Bezrukavnikov等价（Sandvik BunG讲义） | 21 | 17 | 5 | 0 | 0 | 0 | 0 | extract |
| SY02-74 | 一个广义消失猜想（Gaitsgory） |  | 11 | 0 | 0 | 0 | 0 | 0 | extract |
| SY02-44 | 扩展Whittaker范畴（Gaitsgory） | 24 | 0 | 3 | 0 | 0 | 0 | 0 | extract |

## 数据文件

- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）
- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）
- 资料卡：`datasets/<dir>/cards/`

## 训练注意

- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。
- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。
