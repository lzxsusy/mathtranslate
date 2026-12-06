# P2 · 镜像对称、Hitchin 与几何内窥

> 镜像对称、SYZ、Hitchin 系统与几何内窥的物理侧。

- 侧别：physics
- 作品 5 部；陈述 75；证明 27；中文语料 1760 段；已抽单元 0；填空 0；资料卡 174。

## 前置 / 后续 / 伴随

- → **M5**（companion）：镜像对称与 Hitchin 系统互为镜像
- ← **GMN**（feeds）：谱网络是 BPS 态的数学化，接镜像对称

## 收录作品

| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SY02-90 | 内窥之后_Beyond Endoscopy与Braverman-Kazhdan |  | 44 | 15 | 0 | 0 | 0 | 0 | translate |
| SY05-29 | 朗兰兹对偶Hitchin系统的增强镜像对称 |  | 31 | 0 | 0 | 0 | 0 | 29 | translate |
| SY01-07 | 几何内窥与镜像对称 | 97 | 0 | 0 | 1518 | 0 | 0 | 0 | upgrade |
| SY05-25 | 镜像对称、Hitchin 方程与朗兰兹对偶 |  | 0 | 0 | 80 | 0 | 0 | 70 | upgrade |
| SY99-03 | SYZ 镜像对称（讨论班讲义） |  | 0 | 12 | 162 | 0 | 0 | 75 | upgrade |

## 数据文件

- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）
- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）
- 资料卡：`datasets/<dir>/cards/`

## 训练注意

- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。
- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。
