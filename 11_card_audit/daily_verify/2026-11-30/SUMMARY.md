# 每日资料卡外部核验 · 2026-11-30

## 采样

- 抽样工具：`11_card_audit/daily_verify/tools/sample_daily.py --n 20`
- seed / date：2026-11-30（确定性抽样，未手工换卡）
- 库总量 2567 张，已入 ledger 58 张，recent_cutoff 2025-11-30
- 样本 20 张，覆盖 18 个 set：yao17 1、geoq 1、goresky04 1、cdm14 1、benzvi_glc 1、mloc 1、whittaker 2、ggl26 1、bdh 1、grassmann 1、sy02-29 1、ggl13 1、seidel 2、sy0117 1、kw06 1、kp08 1、pathintegral 1、glc 1

## 结果

| 判定 | 卡数 |
|---|---|
| pass | 13 |
| issue | 6（critical 0、major 3、minor 3，按卡的主 severity 计） |
| unverifiable | 1 |
| 合计 | 20 |

issue 条目共 7 条（major 3、minor 4；`sy0117/concept/crepant-resolution` 同时有 major 与 minor 各一条）。

## ⛔ 立即处理

本批无 critical。以下 3 张 major 建议优先处理：

1. `kp08/concept/t-zero-endpoint`：把 σ 写成“自对偶 2-形式”，原文 σ 是 ad(E)_C 的截面（0-形式），2-形式是 χ。
2. `sy0117/concept/crepant-resolution`：把 BKR 的 C³/G 结论推广成“任意三维 Gorenstein 奇点必有 crepant 消解”，锚点并不支持。
3. `bzg/concept/beilinson-bernstein`：旗簇版 BB 定理的 source 写成 survey §5.5 p.25，该页只讲 Bun_G 的 Kac-Moody 局部化。

## 页码口径

- yao17、goresky04、benzvi、bdh、glc、sy02-29：PDF 页 = 印刷页。
- mloc：PDF 页 = 印刷页 + 4。
- ggl26、ggl13：按各自 `notes.md`，p.N 指 PDF 页；印刷页 = PDF 页 − 1。
- kw06：PDF 页 = 印刷页 + 1。
- kp08：PDF 页 = 印刷页 + 1（封面为印刷页 0）。
- seidel：PDF 页 = 印刷页 + 8。
- geoq、pathintegral：中译 PDF 页 = 原书页 + 1（译本页标记推定，底本 PDF 未入库）。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | yao17/concept/llc-finer-properties | definition.notation | minor | 把 r_n 与 rec_n 等同；r_n 是 rec_n 对应的 W_K 的 l-adic 表示 | Yao 2017 p.22 Prop. 2.15：“where rn denotes the l–adic representation of WK associated to the Weil-Deligne representation recn” |
| 2 | goresky04/concept/automorphic-representation | definition.notation | minor | “平代环”不是术语，应为阿代尔环/赋值向量环 | Goresky 2004 p.11：“The object A forms a locally compact ring” |
| 3 | bzg/concept/beilinson-bernstein | theorems[0].source | major | 旗簇 BB 定理出处写成 §5.5 p.25，该页只给 Bun_G 的 Kac-Moody 局部化 | Benzvi survey p.25：“The local-to-global construction (Θ-series) is given by ... Beilinson-Bernstein localization construction” |
| 4 | seidel/concept/dehn-twist | theorems[0].statement | minor | 单值写成未定义的 h_γ；原书 eq (16.6) 用 h_λ（λ 为绕 γ 往返的回路） | Seidel 2009 p.224：“Then the monodromy around is essentially a Dehn twist along V” |
| 5 | sy0117/concept/crepant-resolution | definition.text | major | 把 BKR 的 C³/G 结论推广成任意三维 Gorenstein 奇点；锚点只讨论三维环簇 | ch08.tex:582：“这种消解称为 crepant 消解”（全章无 Gorenstein/BKR） |
| 6 | sy0117/concept/crepant-resolution | sources[0].section | minor | section 写 §8.3，anchor 570-600 实际在 §8.4 | ch08.tex:541：“一、二、三维镜像对称” |
| 7 | kp08/concept/t-zero-endpoint | definition.text | major | σ 写成“自对偶 2-形式”；原文 σ 是 ad(E)_C 的截面（0-形式），χ 才是 2-形式 | Kapustin 2008 p.4：“a section σ of ad(E)C” |

## unverifiable

- `grassmann/concept/property-np`（draft）：底本不在库。仓库无 `source/chapters/ch02.tex` 或英文 Clay 14 PDF；`08_source_code/GRASSMANN-精读.../README.md` 明确说中文源在工程本地、本目录不含。已 grep“充裕线丛/正规生成/K_{i,q}”、find Desktop 的 `en-原书.pdf`/`zh-译文.pdf`、检查 `datasets/_audit/third_party_2026-11-26/tmp/sources/`，均无底本。A 类（数学陈述）与 B 类（sources）均无法外部核对，未据此判卡错。

## 本批可形式化提示

- `cdm14/deriv/dr-kan`：dR 保极限/余极限 + 左 Kan 延拓是干净的泛性质，适合先形式化 functor 的 Kan extension 刻画。
- `mloc/concept/intertwining-and-holonomic`：LI_w 的范畴等价与 holonomic 子范畴，适合在 derived category 层形式化（注意译本 4.x→5.x 改号）。
- `bdh/concept/hecke-eigensheaf-main-theorem`：5.4.2 的 α_{V1⊗V2}=α_{V1}∘(V1⊛α_{V2}) 是明确自然同构，可作为张量相容性的形式化目标。

## 备注

- 本次按 `11_card_audit/DAILY_VERIFICATION_PLAYBOOK.md` 的 **HEAD v1.0** 执行（§7 schema / §10 模板）；工作区该文件当前是 126 行 v2.0，未含 §7 schema 与 §10 模板，且与 `tools/check_daily.py`、前几日 records 的字段不一致。
- 只记录，未修改 `datasets/**`；ledger 只追加本批 20 行。
- `check_daily.py`：0 error、0 warning。
