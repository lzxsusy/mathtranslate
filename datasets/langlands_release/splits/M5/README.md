# M5 · Hitchin、Higgs 与谱簇

> Hitchin 系统、Higgs 丛、谱曲线与非阿贝尔 Hodge 理论。

- 侧别：math
- 作品 7 部；陈述 338；证明 99；中文语料 0 段；已抽单元 0；填空 0；资料卡 144。

## 前置 / 后续 / 伴随

- → **M3**（companion）：Hitchin 谱簇给 Satake 的几何图像
- ← **P2**（companion）：镜像对称与 Hitchin 系统互为镜像
- ← **GMN**（companion）：谱曲线与 Hitchin 谱簇同源

## 收录作品

| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SY02-66 | Higgs丛的模空间（Neitzke UT Austin 2016） |  | 192 | 23 | 0 | 0 | 0 | 0 | translate |
| SY02-99 | 平方函子与乘性Hitchin纤维化 |  | 55 | 28 | 0 | 0 | 0 | 0 | translate |
| SY02-94 | Higgs丛的Gerbe（Donagi-Gaitsgory） |  | 51 | 18 | 0 | 0 | 0 | 0 | translate |
| SY02-34 | Hitchin系统的Langlands对偶 | 70 | 26 | 25 | 0 | 0 | 0 | 30 | extract |
| SY02-65 | 扭子族与几何Langlands谱簇 |  | 9 | 0 | 0 | 0 | 0 | 0 | extract |
| SY02-92 | G2谱曲线与Langlands对偶（Hitchin） |  | 5 | 5 | 0 | 0 | 0 | 0 | extract |
| SY02-14 | Hitchin可积系统的量子化与Hecke特征层 | 194 | 0 | 0 | 0 | 0 | 0 | 114 | extract |

## 数据文件

- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）
- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）
- 资料卡：`datasets/<dir>/cards/`

## 训练注意

- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。
- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。
