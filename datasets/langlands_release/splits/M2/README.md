# M2 · 导论、讲义与综述

> 进入学科的最短路径：导论、讲义、综述与全书。

- 侧别：math
- 作品 19 部；陈述 1811；证明 767；中文语料 1054 段；已抽单元 293；填空 67；资料卡 422。

## 前置 / 后续 / 伴随

- → **M6**（prereq）：导论只给结论；范畴工具在 M6 补齐

## 收录作品

| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SY02-31 | 朗兰兹纲领II_朗兰兹对应的几何化 | 495 | 353 | 119 | 0 | 0 | 0 | 67 | translate |
| SY02-89 | BD-Grassmannian上的Langlands对偶 |  | 333 | 291 | 0 | 0 | 0 | 0 | translate |
| SY02-41 | 局部Langlands几何化Berkeley讲义 | 152 | 252 | 65 | 0 | 0 | 0 | 0 | translate |
| SY02-09 | Langlands纲领导论 | 162 | 209 | 45 | 384 | 293 | 67 | 30 | ready |
| SY02-08 | 圈群的Langlands对应 | 364 | 156 | 72 | 0 | 0 | 0 | 0 | translate |
| SY02-98 | 奇异Soergel双模（Williamson） |  | 130 | 86 | 0 | 0 | 0 | 0 | translate |
| SY02-49 | 几何Satake讨论班讲义 |  | 108 | 14 | 487 | 0 | 0 | 0 | ready |
| SY02-80 | Whittaker系数非消没_Faergeman-Raskin |  | 102 | 40 | 0 | 0 | 0 | 0 | translate |
| SY02-29 | 局部Langlands几何化综述 | 64 | 83 | 3 | 0 | 0 | 0 | 46 | translate |
| SY02-33 | 几何Langlands理论导论（陈麟）_中文译注校订版 | 110 | 47 | 22 | 0 | 0 | 0 | 42 | translate |
| SY02-48 | Ben-Zvi几何Langlands课程讲义 |  | 19 | 0 | 0 | 0 | 0 | 0 | extract |
| SY02-16 | 算术与几何朗兰兹纲领 | 34 | 18 | 0 | 0 | 0 | 0 | 83 | extract |
| SY02-21 | 范畴表示论与局部几何朗兰兹导论 | 105 | 1 | 0 | 0 | 0 | 0 | 0 | extract |
| SY02-10 | 几何朗兰兹对偶是什么？ |  | 0 | 0 | 183 | 0 | 0 | 0 | upgrade |
| SY02-13 | Gaitsgory_几何朗兰兹非正式导论_中文译注 |  | 0 | 2 | 0 | 0 | 0 | 23 | extract |
| SY02-24 | 朗兰兹纲领导论_全书中文译注 | 237 | 0 | 8 | 0 | 0 | 0 | 78 | extract |
| SY02-38 | 朗兰兹纲领入门课程讲义 | 101 | 0 | 0 | 0 | 0 | 0 | 53 | extract |
| SY02-59 | 几何朗兰兹笔记：栈 |  | 0 | 0 | 0 | 0 | 0 | 0 | skip |
| SY99-04 | 上同调类域论（Raskin 讲义） | 91 | 0 | 0 | 0 | 0 | 0 | 0 | extract |

## 数据文件

- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）
- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）
- 资料卡：`datasets/<dir>/cards/`

## 训练注意

- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。
- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。
