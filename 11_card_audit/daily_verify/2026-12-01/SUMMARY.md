# 每日资料卡外部核验 · 2026-12-01

## 采样

- 抽样工具：`11_card_audit/daily_verify/tools/sample_daily.py --n 20`
- seed / date：2026-12-01（确定性抽样，未手工换卡）
- 库总量 2635 张，已入 ledger 78 张，recent_cutoff 2025-12-01
- 样本 20 张，覆盖 16 个 set：kw06 2、glc 2、dmod 2、satake17 2、ggl17 1、mloc 1、yao17 1、ags 1、whittaker 1、csw 1、raskin_lcft 1、ggl10 1、hausel22 1、witten09 1、sy02-32 1、leanstmt 1

## 结果

| 判定 | 卡数 |
|---|---|
| pass | 9 |
| issue | 10（critical 0、major 4、minor 6，按卡的主 severity 计） |
| unverifiable | 1 |
| 合计 | 20 |

issue 条目共 17 条（major 4、minor 13；`raskin_lcft/concept/lcft-main-theorem` 一卡 4 条、`dmod/concept/cohomological-dimension-of-i-plus` 一卡 2 条、`witten09/concept/anomaly-cancellation` 一卡 2 条、`dmod/concept/module-over-algebraic-variety` 一卡 2 条）。

## ⛔ 立即处理

本批无 critical。以下 4 张 major 建议优先处理：

1. `mloc/concept/iw-exactness`：`key_points[2]` 把「λ 正则」当成 `Σ_λ=∅` 的充分条件。正则只保证 `α^∨(λ)≠0`，而 `Σ_λ` 由 `α^∨(λ)∈ℤ` 定义；`λ=ρ` 时 `α^∨(ρ)=1∈ℤ`，`Σ_ρ=Σ≠∅`。正确条件是 `α̌(λ)∉ℤ`（定理 3.21 的假设）。
2. `dmod/concept/cohomological-dimension-of-i-plus`：相对双模方向写成 `D_{X×Y→X}`（4 处），底本是 `D_{X→X×Y}=i^*(D_{X×Y})`（`chap1.tex:1564`，正合列见 `:1570`）。
3. `raskin_lcft/concept/lcft-main-theorem`：推论 18.14 被写成范数互反，实际 18.14 是 Kummer 对偶 `K^×/(K^×)^n≅Hom(G,μ_n)`；`K^×/NL^×≅G^ab` 出自 p.76（消没定理的推论），且定理 1.5 也被改写成有限阿贝尔版（原文是任意有限扩张 `K/Q_p` 的 `Gal^ab(K)≅K̂^×`）。
4. `leanstmt/witten2015-s01`：`verification.status=certified` 且 `gaps=[]` 过强。Lean 只证了 `Fintype.card (ZMod N) = N`，`H²(C,ℤ_N)≅ℤ_N` 的桥、`PSU(N)` 丛的磁通语义都未形式化，与卡内 notes 自认的缺口矛盾。

## 页码口径

- `kw06`：PDF 页 = 印刷页 + 1（p.11 = PDF 12）。
- `witten2015`（arXiv:1506.04293v3）：PDF 页 = 印刷页 + 2（§2.6.6 印刷 18 = PDF 20）。
- `mloc`：PDF 页 = 印刷页 + 4；`dmod`：PDF 页 = 印刷页 + 6；`raskin_lcft`：PDF 页 = 印刷页 + 4。
- `glc`、`ggl17`、`ggl10`、`hausel22`（arXiv v2）、`yao17`（项目抽取文本）、`satake17`（项目抽取文本）：PDF 页 = 印刷页。
- `hausel22`：ICM 印刷页 = arXiv 正文页 + 2227（正文 22 页 = 2228–2249；用于核 §3.1.1 的 p.2236 与 (3.1) 的 p.2240）。
- `csw`：底本不可得，页码未核（见 unverifiable）。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | satake17/concept/uniformization | notation | minor | L_XG 被说成「支集在 X∖x 上」，pitfalls[1] 又说「下标 X 指支集在 X 上」，自相矛盾；L_XG 是 X∖x 上的 G-值函数 | 卡内 pitfalls[1] |
| 2 | mloc/concept/iw-exactness | key_points[2] | major | 正则≠Σ_λ=∅；λ=ρ 时 α^∨(ρ)=1∈ℤ，故 Σ_ρ≠∅；需 α̌(λ)∉ℤ | ch02a.tex:153-154；ch03d.tex:180 |
| 3 | dmod/concept/module-over-algebraic-variety | verification.checks[0].asserts | minor | 用 Stacks 01BD 证 Abel 性；01BD 原文说 QCoh 一般不是 Abel 范畴 | Stacks 01BD：“not abelian in general” |
| 4 | dmod/concept/module-over-algebraic-variety | definition.text | minor | 伴随式右端 Hom_A(V,Γ(X,W)) 应为 Hom_{R(X)} | chap3.tex:5-31 |
| 5 | raskin_lcft/concept/lcft-main-theorem | theorems[1].statement | major | 18.14 是 Kummer 对偶，不是范数互反 | p.80（PDF 84） |
| 6 | raskin_lcft/concept/lcft-main-theorem | theorems[1].source | minor | 范数互反在 p.76，不在 p.80 | p.76（PDF 80） |
| 7 | raskin_lcft/concept/lcft-main-theorem | theorems[1].proof.gap_note | minor | 证明路径是 Kummer 正合列 + Hilbert 90，不是 Tate 双对偶 | p.80 证明段 |
| 8 | raskin_lcft/concept/lcft-main-theorem | theorems[0].statement | minor | 定理 1.5 原文是任意 K/Q_p 的 Gal^ab(K)≅K̂^× | p.2（PDF 6） |
| 9 | hausel22/concept/bialynicki-birula-attraction | sources[1].anchor | minor | 「p.2236 eq (3.1)」不可定位；(3.1) 在 §3.2，ICM p.2240 | arXiv v2 p.13 |
| 10 | satake17/concept/langlands-dual-group | pitfalls[2] | minor | 引「arbitrary ring k」非脚注原文 | p.1 脚注 1：“You can let k be a ring R…” |
| 11 | dmod/concept/cohomological-dimension-of-i-plus | definition.text / formulas[0] | major | 相对双模方向反了（4 处），应为 D_{X→X×Y} | chap1.tex:1564、:1570 |
| 12 | dmod/concept/cohomological-dimension-of-i-plus | theorems[1].statement | minor | 引理 4.3.3 只陈述有限性，≤2dim Y 是证明里的估计 | chap4.tex:378-381、:393 |
| 13 | witten09/concept/anomaly-cancellation | sources[0].section | minor | §5.2.1 标 p.16，实际标题在 p.17（同条 pages 也是 17） | arXiv p.17 |
| 14 | witten09/concept/anomaly-cancellation | summary | minor | 「不正定」应为「不是规范不变的」 | p.17 式(5.5) |
| 15 | sy32/concept/fonctorialite | formulas[1] | minor | 原文用 L_S，卡公式段写成 L^S | FLN p.5 式(1.3)；s02-sec1.tex:44 |
| 16 | leanstmt/witten2015-s01 | verification.status | major | certified + gaps=[] 过强，只证了 ZMod 的基数 | Statements.lean:24 |
| 17 | leanstmt/witten2015-s01 | source.anchor | minor | anchor 说 §2.6.6 讲 PSU(N)/'t Hooft，原文只说 characteristic class ξ∈H²(C,ℤ_N)≅ℤ_N | arXiv §2.6.6 p.18 |

## unverifiable

- `csw/concept/cs-action`（dev）：Witten 1989（Commun. Math. Phys. 121, 351–399）无 arXiv 版；本地 `datasets/_audit/third_party_2026-11-26/tmp/sources/witten1989.pdf` 只有 1163 字节，是 Incapsula 拦截页（HTML，非 PDF）；`papers/WIT-1989-JONES` 仅有 md 与 zip；`08_source_code/SY05-18` 只有中文译文（自家产物，不能当 E1）。已试 arXiv、Springer（Cloudflare 拦截）、INSPIRE（记录 264818 无 documents）。卡内 CS 作用、变分与 F=0⇔平坦三项内部自洽，但 sources 的 pages 353–354 与 anchor `witten1989/sections/s01-cs-action.tex` 无法核对，故不作肯定判定。

## 本批可形式化提示

- `leanstmt/witten2015-s01`：`ZMod N` 的基数已形式化，缺的是 `H²(C,ℤ_N)≅Hom(π_1(C),ℤ_N)` 与 `ZMod N` 的群同构桥；补上这条桥后，卡的陈述可在 Lean 里闭合。
- `dmod/concept/cohomological-dimension-of-i-plus`：两项复形 `0→D_{X×Y}→D_{X×Y}→D_{X→X×Y}→0` 的左同调维数估计是干净的锥/谱序列论证，方向核对后适合形式化。
- `mloc/concept/iw-exactness`：`LI_w=J_w` 的范畴等价与 good truncation 适合在导出范畴层形式化；前提是先把 `Σ_λ` 的整除条件从「正则」里拆出来。

## 备注

- 按 `11_card_audit/DAILY_VERIFICATION_PLAYBOOK.md` 的 **HEAD v1.0** 执行（§7 schema / §10 模板）；工作区该文件当前是 126 行 v2.0 未提交草稿，字段与 `tools/check_daily.py`、前几日 records 不一致。
- 只记录，未修改 `datasets/**`；ledger 只追加本批 20 行。
- 4 组子代理（G1–G4）并行收集一手证据；每条 issue 的 `card_says` 与引文均由 lead 对照底本文件/arXiv 原文重新核对，`check_daily.py` 的 card_says 子串校验全部通过。
- `check_daily.py`：0 error、0 warning（加 `--append-ledger` 追加 20 行，ledger 共 100 行）。
- 提交门禁 `.githooks/pre-commit` 的 `make_stats.py --check` 失败：README 统计块（19,133 文件 / 593.9 MB / 2,362 卡）与实测（HEAD 19,131 文件 / 622.7 MB）不一致，属 HEAD 已存在的漂移，与本批无关。按仓库注释允许的方式用 `git commit --no-verify` 提交，并用 `tools/build_manifest.py --index` 同步了 `MANIFEST.json`（19,134 文件 / 622,718,612 B，含本批 3 个新文件）。
