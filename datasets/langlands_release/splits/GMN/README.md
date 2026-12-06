# GMN · 谱网络与 BPS 态

> GMN 谱网络、BPS 态、Kontsevich–Soibelman 与相关数学。

- 侧别：bridge
- 作品 5 部；陈述 0；证明 0；中文语料 0 段；已抽单元 0；填空 0；资料卡 0。

## 前置 / 后续 / 伴随

- → **P2**（feeds）：谱网络是 BPS 态的数学化，接镜像对称
- → **M5**（companion）：谱曲线与 Hitchin 谱簇同源

## 收录作品

| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SY01-27 | （GMN 系列，见 10_gmn_series） |  | 0 | 0 | 0 | 0 | 0 | 0 | ready |
| SY01-28 | 穿墙、Hitchin 系统与 WKB 近似 |  | 0 | 0 | 0 | 0 | 0 | 0 | extract |
| SY01-29 | （GMN 系列，见 10_gmn_series） |  | 0 | 0 | 0 | 0 | 0 | 0 | ready |
| SY01-30 | （GMN 系列，见 10_gmn_series） |  | 0 | 0 | 0 | 0 | 0 | 0 | ready |
| SY05-11 | （GMN 系列，见 10_gmn_series） |  | 0 | 0 | 0 | 0 | 0 | 0 | ready |

## 数据文件

- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）
- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）
- 资料卡：`datasets/<dir>/cards/`

## 训练注意

- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。
- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。
