# P3 · 超对称规范理论前史

> Seiberg–Witten、N=4 SYM 与几何 Langlands 的物理前史。

- 侧别：physics
- 作品 4 部；陈述 24；证明 0；中文语料 843 段；已抽单元 0；填空 0；资料卡 50。

## 前置 / 后续 / 伴随

- → **P1**（prereq）：S-对偶前史先于 KW 主线

## 收录作品

| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SY02-02 | 规范场论中的进阶专题：Higgs 丛的数学与物理 |  | 24 | 0 | 268 | 0 | 0 | 0 | upgrade |
| SY02-01 | 超对称场论与几何 Langlands 对应：硬币的另一面 |  | 0 | 0 | 149 | 0 | 0 | 0 | upgrade |
| SY02-03 | 电磁对偶、磁单极子凝聚与 N=2 超对称 QCD 中的禁闭 |  | 0 | 0 | 173 | 0 | 0 | 50 | upgrade |
| SY02-04 | N=2 超对称规范理论中的 S-对偶导引 |  | 0 | 0 | 253 | 0 | 0 | 0 | upgrade |

## 数据文件

- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）
- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）
- 资料卡：`datasets/<dir>/cards/`

## 训练注意

- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。
- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。
