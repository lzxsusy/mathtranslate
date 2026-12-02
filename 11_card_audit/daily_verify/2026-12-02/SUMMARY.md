# 每日资料卡外部核验 · 2026-12-02

## 采样

- 工具：`python 11_card_audit/daily_verify/tools/sample_daily.py --n 20`（seed `2026-12-02`，确定性抽样，同日重跑结果一致）
- 库总量 2704 张；已在 `ledger.jsonl` 的 98 张被排除；`recent_cutoff = 2025-12-02`
- 20 张覆盖 17 个 set：seidel 2、whittaker 2、kshms 2；ggl13 / geoq / ggl19 / sy02-29 / lawrge24 / ggl24 / ggl18 / gw06 / sy02-31 / satake17 / grassmann / gw08 / sy0238 / raskin_glc 各 1

## 结果

| 判定 | 卡数 |
| --- | --- |
| pass | 11 |
| issue | 9 |
| unverifiable | 0 |
| **合计** | **20** |

issue 条目共 **17** 条（major 4、minor 13；按卡的最高 severity 计：major 卡 3 张、minor 卡 6 张）。
一卡多条：`sy02-31` 5 条、`ggl18` 3 条、`grassmann` 2 条、`raskin_glc` 2 条。

## ⛔ 立即处理

1. `lawrge/concept/relative-langlands-duality` — `formulas[2]` 把对偶 Hamilton 空间写成恒等式 `M=T^*X, \check M=T^*\check X`。底本 §3 p.18 自己更正过：「I actually lied a bit … they are in general associated to the analogue of their cotangent spaces … And in some example, M has the interpretation as a cotangent space T*X」；p.52 Example 10.21 还专门讨论「M 不是 T*X」的情形。主陈述因此被加强成恒等式。
2. `sy02-31/concept/coherent-springer-sheaf` — (a) 整卡 LaTeX **双重转义**（文件里 `\\\\pi`，解析后仍是 `\\pi`，LaTeX 排成换行+字母），summary / definition / theorems / key_points / formulas 全部中招；(b) 命题 4.14 写成「**修正的** Grothendieck–Serre 对偶」，原文（`ch-a2-05.tex:308`；arXiv:2008.02998v3 p.60）与注 4.27 都是通常的对偶，修正版是 §3.4 另定义的 `{}'\mathbb D^{Se}`，卡内 key_points 又用回通常版，自相矛盾。
3. `satake17/concept/t-structure` — `pitfalls[1]` 称 `τ_{≥0}τ_{≤0}` 会得到「一般不在心中」的对象。源文 `s06_p16-19.txt:116` 恰恰把 `H^i(X)` 定义为 `τ_{≥0}τ_{≤0}(X[i])`，定理 6.4 又用 `τ_{≤0}τ_{≥0}:C→C♥` 表示上同调——两个复合都落 heart 且给同一上同调函子；此条与卡自身 notation / key_points[1] 也矛盾。

## 页码口径

- **ggl13**：库内 `pages` = 源 **PDF 页序**（`datasets/ggl13/SCHEMA.md`，`tools/verify_pages.py` 用 quote 回查），PDF = 印刷 + 1；卡 [12]/[13] 正确。
- **geoq**：`%[原文 p.N]` 为印刷页；中译 PDF = 印刷 + 1（本轮未独立核 PDF，见 unverifiable）。
- **seidel**：`\znote{N}` = 原书页，`\SourcePage{N}` = 中译页；英文原书 PDF 在本机，PDF = 印刷 + 8（PDF238 = 印刷 230）。
- **ggl19**：印刷 = PDF − 1。
- **sy02-29 / whittaker / lawrge24 / kshms / ggl24 / ggl18 / sy0238**：PDF = 印刷（逐页页脚核对）。
- **gw06 / gw08**：PDF = 印刷 + 1。
- **sy02-31**：印刷 = PDF − 13（book p.99 = arXiv:2008.02998v3 p.60）。
- **satake17**：底本抽取文本按 `########## 原文第 N 页` 切页。
- **grassmann**：中译 PDF = 印刷 + 6（p.59 = 页脚 53）；英文 PDF = 印刷 + 9（p.64 = 页脚 55）。
- **raskin_glc**：`\srcpage{N}` 标记其后内容属第 N 页（与 ggl13 的 PDF 页序约定不同，按 `READING_GUIDE.md` 的 srcpage 语义判定）。

## issue 清单

| # | 卡 | 字段 | severity | 问题 | 应为 |
| --- | --- | --- | --- | --- | --- |
| 1 | `lawrge/concept/relative-langlands-duality` | `formulas[2]` | major | 把对偶 Hamilton 空间写成 T\*X / T\*ǨX 的恒等式；原文 p.18 只对「某些例子」成立，p.52 Example 10.21 有反例 | 改为「M 为超球 Hamilton G-空间，T\*X 仅为常见特例」，删去恒等断言 |
| 2 | `kshms/concept/conj-02-collapse-ma-model` | `sources[0].pages` | minor | 猜想 2 跨 p.16–17（δ-邻域与 a)、b) 在 p.17），`[16]` 未覆盖 | `[16, 17]` |
| 3 | `ggl18/concept/level-relation-geometric-langlands` | `sources[3].pages` | minor | Paper II（arXiv:0804.0804）全文 47 页，p.67 越界；所引句实际在 p.29 | `[29, 29]` |
| 4 | 同上 | `sources[3].section` | minor | §5 是 Hecke eigensheaves（p.30 起）；(4.13) 与 ADE 推导在 §4；且 Paper II 只覆盖 simply-laced ADE，不是「一般群」 | 「§4（仅 simply-laced ADE；对照 (4.13)）」 |
| 5 | 同上 | `sources[1].quote` | minor | 原文 `“classical”` 带引号（标记这是极限意义下的「经典」），卡删引号，quote 不逐字 | 补回引号 |
| 6 | `gw06/concept/eigenbrane` | `definition.text` | minor | 零膜 `B_E` 支撑在希钦模空间 `MH` 的点 `x_E`，不是 `M(α,p;G)`；卡同句前半已把 E 取在 `M_H(α;p)` | 「支撑在 `MH` 的点 `x_E` 上（即 E 本身）」 |
| 7 | `sy02-31/concept/coherent-springer-sheaf` | `definition.text` | major | 整卡 LaTeX 双重转义（`\\\\pi` → 解析后 `\\pi`，排成换行+字母），5 个字段全中招 | 每个命令只保留一层转义（文件 `\\pi`，解析 `\pi`） |
| 8 | 同上 | `theorems[0].statement` | major | 命题 4.14 原文是「关于 Loc^tame 上（通常的）Grothendieck–Serre 对偶自对偶」，无「修正的」 | 删「修正的」，proof.steps 按通常对偶重写 |
| 9 | 同上 | `definition.text` | minor | 源 §4.4 假设是「Ḟ/F 驯顺分歧」（`ch-a2-05.tex:299`），不是「G 非分歧」（那是 §4.3 的假设） | 「设 Ḟ/F 驯顺分歧、G 带 pinning、ι 分裂」 |
| 10 | 同上 | `definition.text` | minor | `π^?` 的源/靶混用：源 `:301` 为 `π^unip: Loc^unip_B→Loc^tame_G`，`:303` 值域 `Coh(Loc^tame_G)`；卡写成 `Coh(Loc^unip_G)` | 拆成 `π^tame` 与 `π^unip` 两行，值域统一 `Coh(Loc^tame_G)` |
| 11 | 同上 | `provenance_note` | minor | 源 `:340` 只说「[88] 在 G 非分歧且 Λ 特征零时证明猜想 4.15」，卡夸成「一般情形」，与同句后半自相矛盾 | 「在 G 非分歧且 Λ 为特征零域时由 [88] 证明」 |
| 12 | `satake17/concept/t-structure` | `pitfalls[1]` | major | 称 `τ_{≥0}τ_{≤0}` 得「一般不在心中」的对象；源 :116 正是这样定义 `H^i`，:117-118 定理 6.4 用同一函子 | 两个复合都落 heart 且给同一上同调函子 |
| 13 | `grassmann/concept/torsion-pair-and-tilt` | `sources[0].pages_zh` | minor | 只写 60，定义与 HRS 在中译 p.59（页脚 53），p.60 只有 A_s/Ext | `"59–60"` |
| 14 | 同上 | `sources[0].pages_en` | minor | 只写 65，定义在英文 p.64（页脚 55），p.65 只有 HRS/notation/Ext | `"64–65"` |
| 15 | `sy38/deriv/eichler-shimura-to-charpoly` | `steps[0].locator` | minor | 定理 9.1 印在 p.73（p073.txt:37），p.75 只有公式 (3) | 「A p.73–76 定理 9.1 与 K₁(N)-不变量分解」 |
| 16 | `raskin_glc/correction/perverse-lisse-swap` | `sources[0].pages` | minor | 所引段在 `\srcpage{8}`（:7）之下，`\srcpage{9}` 在 :101（Fourier 变换起），故为 p.8；location/provenance 的 p.9 同错 | `[8]`，并把 location 与 provenance_note 的 p.9 一并改 p.8 |
| 17 | 同上 | `sources[0].anchor` | minor | `L95-L110` 是命题 3.1.4（:90-94）、注 3.1.5 与 §3.2 Fourier 变换，不含所引句 | `源码/sections/s03-coeff.tex:L71-L81` |

## unverifiable

- 没有整卡 `unverifiable`（20 张均找到可核的一手源）。
- 局部不可核：`geoq/concept/bohr-sommerfeld` 的 `pdf_pages` 无底本 PDF 可对（仓内无 SY07-03 底本 PDF），只按「中译 PDF = 印刷 + 1」推定；该卡 confidence 记 **medium**，并在 `unverifiable_aspects` 注明。
- `seidel/concept/brane-structure` 与 `seidel/concept/matching-cycle` 已用**本机英文底本 PDF** 逐字核对（`D:/C-Offload/Users/admin/Desktop/平板导入_2026-11-05/11_Notein 笔记与分区/Seidel, Fukaya categories and Picard-Lefschetz theory.pdf`，PDF 页 = 印刷页 + 8）：§11h p.163（(α,w₂) 抽象版）、§11j p.170（(α\#,P\#) 几何版）、§16g p.230–231（matching path/cycle、Remark 16.11）均与卡一致，无不可核项。

## 本批可形式化提示

- `sy02-31` 的 `CohSpr`（`π^?_*` 直像推前）与修好后的 4.14 自对偶，是干净的形式化目标：需要 Loc^tame 的 lisse ℓ-进层范畴 + Grothendieck–Serre 对偶。
- `satake17` 的 t-结构：`(τ_{≤0}, τ_{≥0})` 伴随三元组 + 上同调函子 `H^i`，陈述层清晰（Mathlib 缺三角范畴 t-结构的完整 API）。
- `kshms` 猜想 2 与 `seidel` matching cycle 属度量/辛几何陈述，短期只能形式化「陈述骨架」（Gromov–Hausdorff 收敛、Fukaya 范畴对象）。

## 备注

- 本轮按 **committed HEAD 的 playbook v1.0** 执行。工作区 `11_card_audit/DAILY_VERIFICATION_PLAYBOOK.md` 有未提交的 v2 草稿（改成了「漂移监控」，删掉了 §7 JSONL schema 与 §10 SUMMARY 模板，与 `check_daily.py` 的校验口径不匹配），未采用。
- 只读核验：未修改 `datasets/**` 任何文件。
- 4 个 subagent 各 5 张并行取源；每条 issue 的 `card_says`（机器校验为卡 JSON 去空白子串）与 `evidence.quote` 均由 lead 回原文件/PDF 逐条复核。原始 4 份 `part*.jsonl`、merge 脚本与 brief 留在 `_parts/`（不随提交）。
- `check_daily.py`：20 行 **0 error / 0 warning**；`--append-ledger` 追加 20 行，ledger 由 100 → 120 行。
- `grassmann` 底本工程不在仓内：`08_source_code/GRASSMANN-精读_格拉斯曼模空间与向量丛精读/` 只有 BRIEF/README/STATUS/产出/版权，无 `source/`、无 PDF；底本与 PDF 在 `C:/Users/admin/Downloads/Grassmannians-精读/`。该卡 anchor 无法在干净 clone 中复核，建议把底本源纳入仓库或在 META 登记外部路径。
- 分支：当前工作树在 `pilot/hms-cards`（有大量既存未提交改动），本轮 daily-verify 在 master 的独立 worktree 中提交，避免污染该分支。
- 底本来源：`ggl13`/`ggl18`/`gw06`/`kshms` 用仓内 `datasets/_audit/third_party_2026-11-26/tmp/sources/` 的 PDF；`ggl19`/`whittaker`/`sy02-29` 用下载的 arXiv PDF；`seidel` 用本机 `D:/C-Offload/Users/admin/Desktop/平板导入_2026-11-05/11_Notein 笔记与分区/Seidel, Fukaya categories and Picard-Lefschetz theory.pdf`；`satake17` 用 `工程文件/work/原文/s06_p16-19.txt` 的按页抽取文本。
- 仓库状态提醒：`datasets/whittaker`（161 个卡文件）、`datasets/pchar`、`datasets/ab_equiv` 在 git 中**未被跟踪**（`git ls-files` 为空）。本轮 n=6、n=16 两张卡来自 `datasets/whittaker`，因此在干净 clone 上复跑 `check_daily.py` 会对这两行报 `card not found`——这是仓库状态问题，不是记录错误；在本机工作树上复跑为 0 error。建议后续把这三个 set 正式提交，或让抽样器跳过未跟踪集。
