# M6 · 范畴、叠与 D-模工具

> ∞-范畴、可因子化层、晶体/D-模与叠论工具。

- 侧别：math
- 作品 12 部；陈述 2139；证明 567；中文语料 0 段；已抽单元 0；填空 0；资料卡 239。

## 前置 / 后续 / 伴随

- ← **M2**（prereq）：导论只给结论；范畴工具在 M6 补齐
- → **M3**（prereq）：D-模/可因子化层是几何 Satake 的语言
- ← **M7**（prereq）：顶点代数进入可因子化层之前先读 M7

## 收录作品

| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SY02-76 | 几何Langlands猜想II_Kac-Moody局部化与FLE |  | 692 | 242 | 0 | 0 | 0 | 0 | translate |
| SY02-77 | 几何Langlands猜想III_抛物诱导相容性 |  | 400 | 96 | 0 | 0 | 0 | 0 | translate |
| SY02-27 | 无穷范畴讲义 | 219 | 359 | 31 | 0 | 0 | 0 | 0 | translate |
| SY02-50 | 凝聚层的奇异支撑与几何Langlands猜想 |  | 220 | 118 | 0 | 0 | 0 | 34 | translate |
| SY02-79 | 几何Langlands猜想V_重数一定理 |  | 130 | 8 | 0 | 0 | 0 | 0 | translate |
| SY02-78 | 几何Langlands猜想IV_伴随性 |  | 126 | 14 | 0 | 0 | 0 | 0 | translate |
| SY02-64 | 几何表示论CategoryO与局部化（Gaitsgory Math267y） |  | 116 | 0 | 0 | 0 | 0 | 0 | translate |
| SY02-88 | Hecke范畴与奇偶层三篇合卷 |  | 62 | 4 | 0 | 0 | 0 | 0 | translate |
| SY02-73 | 可因子化层笔记（Gaitsgory） |  | 19 | 0 | 0 | 0 | 0 | 0 | extract |
| SY02-22 | Springer理论与轨道积分讲义 | 71 | 15 | 0 | 0 | 0 | 0 | 0 | extract |
| SY02-12 | 晶体与D-模（Gaitsgory–Rozenblyum） | 73 | 0 | 54 | 0 | 0 | 0 | 205 | extract |
| SY02-58 | 几何朗兰兹笔记：Ran 空间上的范畴 |  | 0 | 0 | 0 | 0 | 0 | 0 | skip |

## 数据文件

- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）
- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）
- 资料卡：`datasets/<dir>/cards/`

## 训练注意

- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。
- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。
