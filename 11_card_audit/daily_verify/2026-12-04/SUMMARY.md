# 每日核验 2026-12-04

- 采样：20 张（无补样；ledger 去重后按 `sha256(date|id)` 确定性抽取，pool 2713）
- 集分布：glc 2、siebert 2、hav04 2；ggl21 / lawrge24 / fg20 / gw06 / benzvi_glc / functoriality / kshms / gw08 / ggl03 / pathintegral / sy0117 / sy02-31 / goresky04 / leanstmt 各 1
- 结果：pass 14 / issue 6（critical 2、major 3、minor 4，共 9 条 issue）/ unverifiable 0
- ⛔ 立即处理：
  - `lawrge/concept/shearing`：shearing 修正猜想的右端写成 `QC^{fatslash}`，源文 (11.19) 是 `IndCoh(^♮)`，范畴与方向都反了。
  - `goresky04/concept/adele-ring`：定义说 `Q\A_Q` 紧（假），应为 `Q\A_Q/R_{>0}` 紧。
- 页码口径（本批实测）：
  - `ggl21`、`ggl03` 的 `pages` 用 PDF 页码（PDF = 印刷 +1，集内无 `pdf_pages` 字段）。
  - `gw08` PDF = 印刷 +1（卡已用 `pdf_pages` 另列，正确）；`pathintegral` PDF = 印刷 +1。
  - `hav04` 中译 PDF = 印刷 +13；`sy02-31` 英文书 PDF = 印刷 +166（书从 p.167 起）。
  - `glc`、`siebert`、`kshms`、`benzvi_glc`、`functoriality`、`gw06`、`lawrge24`、`goresky04` 的 `pages` 与 PDF 页码一致。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | lawrge/concept/shearing | formulas[0] | critical | shearing 右端应为 `IndCoh(M̌/Ǧ)^♮`，卡写成 `QC^{fatslash}` | lawrge.pdf p.56 (11.19)：`IndCoh(M ∨ /G∨ )♮` |
| 2 | goresky04/concept/adele-ring | definition.text | critical | `Q\A_Q` 不紧；紧的是 `Q\A_Q/R_{>0}` | 卡内 theorem 与 definition 矛盾；Goresky p.11 |
| 3 | hav04/concept/hermitian-symmetric-domain | definition.text | major | 定义把分类限到“单连通”，欧氏型未必单连通 | zh.pdf p.250 表 1；同卡 pitfalls[1] |
| 4 | sy02-31/deriv/banach-stack-construction | setup[1] | major | `setup[1]` 与 `gaps[3]` 含 U+000B，`\varphi` 被写成 `arphi` | 卡原文 `(\u000barphi,\Gamma)` |
| 5 | goresky04/concept/adele-ring | pitfalls[0] | major | 2 在 `A` 中可逆（`1/2∈Z_p`，p 奇；`∈Q_2`），并非“2 进不可逆” | Goresky p.11 限制直积定义 |
| 6 | bzg/concept/dual-group | sources[0].pages | minor | 定义在 p.7 §1.4.1，source 只写 p.6 | benzvi.pdf p.7 |
| 7 | sy0117/correction/lambda-z | location | minor | 勘误已被应用，ch12.tex:582 已无 `\Lambda_Z` | ch12.tex:582 现文为 `E_Z^{\pm}` |
| 8 | hav04/concept/hermitian-symmetric-domain | theorems[0].name | minor | 定理编号 1.1 → 1.3，source p.238 → p.237 | zh.pdf p.250 定理 1.3 |
| 9 | goresky04/concept/adele-ring | sources[0] | minor | p.11 无紧性陈述，紧性应引 Tate/[G1] | Goresky p.11 仅定义 A 与 Q 离散 |

## unverifiable

- 无。20 张均找到 E1 一手源；`lawrge24` 用作者主页 2024-12-03 版 PDF，`sy02-31` 用 arXiv:2210.01404（书 pp.199–201 由 §4 起始页 + offset 166 双重对齐）。
- `sy0117` 英文底本 `lbook.pdf` 文件截断损坏（无 trailer），改用中文源码 `ch12.tex` 核对；不足以核英文行，故只判 minor 陈旧勘误，未升级为 unverifiable。

## 本批可形式化提示

- `glc/concept/pointwise-fle`、`glc/concept/spectral-pushforward-square`：定理/引理陈述与页码均逐字可核，可直接进入形式化。
- `kshms/remark/rmk-09-cohomology-category`、`siebert/deriv/gw-virtual-class`、`siebert/deriv/stable-curve-automorphism`：定义与公式完整，需补“DM 叠/虚拟基本类”存在性假设。
- `ggl03/deriv/rigid-limit-alpha-beta-gamma`：推导链完整，形式化时需显式声明 `f≠0, s≠0` 与 `t1,t3` 的实性。
- `leanstmt/witten2008-g04`：卡已标 gap（`sorry_count=1`），适合作为 Lean 缺口练习。
- `sy02-31/deriv/banach-stack-construction`：数学内容可读，但先修 `setup[1]` 的 U+000B 损坏，否则形式化时取错变量。

## 复核记录

- `card_says` 均由卡 JSON 原文切片生成，`check_daily.py` 校验 0 error / 0 warning。
- 逐条 issue 的 evidence quote 已在本地源 grep：`lawrge.pdf p.56`、`benzvi.pdf p.7`、`zh.pdf p.250`、`egh2210.txt L1705/L1747/L1802`、`fulltext.txt p.11`、`ch12.tex:582`。
- 未修改 `datasets/**`；仅新增 `11_card_audit/daily_verify/2026-12-04/` 与追加 `ledger.jsonl`。
