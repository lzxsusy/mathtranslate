# P1 · S-对偶与拓扑场论（KW 主线）

> Kapustin–Witten 主线：S-对偶、扭化与拓扑场论。

- 侧别：physics
- 作品 11 部；陈述 43；证明 7；中文语料 3288 段；已抽单元 0；填空 0；资料卡 386。

## 前置 / 后续 / 伴随

- ← **P3**（prereq）：S-对偶前史先于 KW 主线
- → **X1**（feeds）：KW 主线是物理→数学翻译的主源
- ← **P4**（companion）：量子 Langlands 是 KW 主线的量子化

## 收录作品

| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SY99-02 | Setter 博士论文：TQFT 与几何 Langlands |  | 43 | 6 | 616 | 0 | 0 | 0 | upgrade |
| SY02-05 | 电磁对偶与 Langlands 纲领之间 | 308 | 0 | 1 | 1670 | 0 | 0 | 0 | upgrade |
| SY02-06 | 规范理论、分歧与几何朗兰兹纲领 | 133 | 0 | 0 | 856 | 0 | 0 | 0 | upgrade |
| SY02-07 | Langlands 对偶与拓扑场论 |  | 0 | 0 | 146 | 0 | 0 | 0 | upgrade |
| SY02-23 | 规范场论与几何朗兰兹的解析形式 | 96 | 0 | 0 | 0 | 0 | 0 | 0 | extract |
| SY02-37 | 电磁对偶与几何Langlands纲领（Kapustin–Witten） | 6 | 0 | 0 | 0 | 0 | 0 | 282 | extract |
| SY02-54 | 超对称边界条件（Gaiotto–Witten） |  | 0 | 0 | 0 | 0 | 0 | 64 | extract |
| SY02-61 | S对偶边界条件与几何Langlands（Gaiotto） |  | 0 | 0 | 0 | 0 | 0 | 0 | extract |
| SY02-62 | 从六维看几何朗兰兹（Witten） |  | 0 | 0 | 0 | 0 | 0 | 0 | extract |
| SY02-93 | Nahm与Bogomolny方程及几何Langlands（Witten） |  | 0 | 0 | 0 | 0 | 0 | 0 | extract |
| SY03-20 | 规范理论与几何朗兰兹续谈 |  | 0 | 0 | 0 | 0 | 0 | 40 | extract |

## 数据文件

- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）
- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）
- 资料卡：`datasets/<dir>/cards/`

## 训练注意

- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。
- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。
