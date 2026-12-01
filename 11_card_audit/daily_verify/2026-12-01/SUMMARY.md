# 每日资料卡外部核验 · 2026-12-01

## 采样

- 抽样工具：`11_card_audit/daily_verify/tools/sample_daily.py --n 20`
- seed / date：2026-12-01（确定性抽样，未手工换卡）
- 库总量 2635 张，已入 ledger 78 张，recent_cutoff 2025-12-01
- 样本 20 张，覆盖 16 个 set：kw06 2、glc 2、dmod 2、satake17 2、ggl17 1、mloc 1、yao17 1、ags 1、whittaker 1、csw 1、raskin_lcft 1、ggl10 1、hausel22 1、witten09 1、sy02-32 1、leanstmt 1

## 结果

| 判定 | 卡数 |
|---|---|
| pass | 6 |
| issue | 14（critical 0、major 6、minor 8，按卡的主 severity 计） |
| unverifiable | 0 |
| 合计 | 20 |

issue 条目共 22 条（major 6、minor 16）。一卡多条的有：`raskin_lcft/concept/lcft-main-theorem` 4 条、`dmod/concept/cohomological-dimension-of-i-plus` 2 条、`dmod/concept/module-over-algebraic-variety` 2 条、`ggl10/concept/knot-monodromy` 2 条、`witten09/concept/anomaly-cancellation` 2 条。

## ⛔ 立即处理

本批无 critical。以下 6 张 major 建议优先处理：

1. `ggl17/concept/twisted-02-sigma-model`：definition 说扭化后「U(1)_R 不再作用」，与 Tan p.11 原文相反——原文明确该作用量「both U(1)_R- and Q+-invariant」，Q_+ 荷 1 与 V 荷 −1 相消；扭化真正去掉的是第二个右行超对称。卡内 sources 引的正是这句，自相矛盾。
2. `mloc/concept/iw-exactness`：`key_points[2]` 把「λ 正则」当成 `Σ_λ=∅` 的充分条件。正则只保证 `α^∨(λ)≠0`，而 `Σ_λ` 由 `α^∨(λ)∈ℤ` 定义；`λ=ρ` 时 `α^∨(ρ)=1∈ℤ`，`Σ_ρ=Σ≠∅`。正确条件是 `α̌(λ)∉ℤ`。
3. `csw/concept/cs-action`：证明第 2 步分部积分符号写反（`∫Tr(A∧dδA)=+∫Tr(dA∧δA)`，卡写负号），按所写符号第 3 步合不出 `2Tr(δA∧F)`，证明链不闭合；最终 δL 公式本身正确。
4. `dmod/concept/cohomological-dimension-of-i-plus`：相对双模方向写成 `D_{X×Y→X}`（4 处），底本是 `D_{X→X×Y}=i^*(D_{X×Y})`。
5. `raskin_lcft/concept/lcft-main-theorem`：推论 18.14 被写成范数互反，实际 18.14 是 Kummer 对偶 `K^×/(K^×)^n≅Hom(G,μ_n)`；`K^×/NL^×≅G^ab` 出自 p.76（消没定理的推论），且定理 1.5 也被改写成有限阿贝尔版。
6. `leanstmt/witten2015-s01`：`verification.status=certified` 且 `gaps=[]` 过强。Lean 只证了 `Fintype.card (ZMod N) = N`，`H²(C,ℤ_N)≅ℤ_N` 的桥、`PSU(N)` 丛的磁通语义都未形式化，与卡内 notes 自认的缺口矛盾。

## 页码口径

- `kw06`：PDF 页 = 印刷页 + 1（p.11 = PDF 12）。
- `witten2015`（arXiv:1506.04293v3）：PDF 页 = 印刷页 + 2（§2.6.6 印刷 18 = PDF 20）。
- `mloc`：PDF 页 = 印刷页 + 4；`dmod`：PDF 页 = 印刷页 + 6；`raskin_lcft`：PDF 页 = 印刷页 + 4。
- `glc`、`ggl17`、`ggl10`、`hausel22`（arXiv v2）、`yao17`（项目抽取文本）、`satake17`（项目抽取文本）：PDF 页 = 印刷页。
- `hausel22`：ICM 印刷页 = arXiv 正文页 + 2227（正文 22 页 = 2228–2249；§3.1.1 = 2236、定理 3.1 = 2237、式 (3.1) = 2240）。
- `csw`：底本不可得，页码未核（见下）。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | ggl17/concept/twisted-02-sigma-model | definition.text（summary 同） | major | 说扭化后「U(1)_R 不再作用」；原文说作用量仍 both U(1)_R- and Q+-invariant，扭化只去掉第二个右行超对称 | Tan p.11：“Q+ must have charge q = 1 … continues to be invariant under the U(1)R symmetry group” |
| 2 | kw/concept/bogomolny-equation | theorems[0].proof.gap_note | minor | 只引「给出一个精确框架」，把 p.161 的 Z=Z′ 与 p.162 的 Z′=Hecke 修改说得太弱 | KW p.161：“so all orbits are stable and Z = Z′” |
| 3 | satake17/concept/uniformization | notation | minor | L_XG 被说成「支集在 X∖x 上」，pitfalls[1] 又说「下标 X 指支集在 X 上」，自相矛盾 | 卡内 pitfalls[1] |
| 4 | mloc/concept/iw-exactness | key_points[2] | major | 正则≠Σ_λ=∅；λ=ρ 时 α^∨(ρ)=1∈ℤ，Σ_ρ≠∅；需 α̌(λ)∉ℤ | ch02a.tex:153-154；ch03d.tex:180 |
| 5 | dmod/concept/module-over-algebraic-variety | verification.checks[0].asserts | minor | 用 Stacks 01BD 证 Abel 性；01BD 原文说 QCoh 一般不是 Abel 范畴 | Stacks 01BD：“not abelian in general” |
| 6 | dmod/concept/module-over-algebraic-variety | definition.text | minor | 伴随式右端 Hom_A(V,Γ(X,W)) 应为 Hom_{R(X)} | chap3.tex:5-31 |
| 7 | csw/concept/cs-action | theorems[0].proof.steps（第 2 步） | major | 分部积分符号反了（应为 +∫Tr(dA∧δA)），证明链不闭合；δL 公式对 | 卡内 steps[1] |
| 8 | raskin_lcft/concept/lcft-main-theorem | theorems[1].statement | major | 18.14 是 Kummer 对偶，不是范数互反 | p.80（PDF 84） |
| 9 | raskin_lcft/concept/lcft-main-theorem | theorems[1].source | minor | 范数互反在 p.76，不在 p.80 | p.76（PDF 80） |
| 10 | raskin_lcft/concept/lcft-main-theorem | theorems[1].proof.gap_note | minor | 证明路径是 Kummer 正合列 + Hilbert 90，不是 Tate 双对偶 | p.80 证明段 |
| 11 | raskin_lcft/concept/lcft-main-theorem | theorems[0].statement | minor | 定理 1.5 原文是任意 K/Q_p 的 Gal^ab(K)≅K̂^× | p.2（PDF 6） |
| 12 | ggl10/concept/knot-monodromy | sources[1].quote | minor | 原文大写 “We write”，卡抄成小写 “we write” | p.82 |
| 13 | ggl10/concept/knot-monodromy | pitfalls[2] | minor | 整数 k 是 level 量子化条件，不是 U=exp(2πμ_R/k) 的定义条件 | p.78 |
| 14 | hausel22/concept/bialynicki-birula-attraction | sources[1].anchor | minor | 「p.2236 eq (3.1)」不可定位；(3.1) 在 §3.2，ICM p.2240 | arXiv v2 p.13 |
| 15 | satake17/concept/langlands-dual-group | pitfalls[2] | minor | 引「arbitrary ring k」非脚注原文 | p.1 脚注 1：“You can let k be a ring R…” |
| 16 | dmod/concept/cohomological-dimension-of-i-plus | definition.text / formulas[0] | major | 相对双模方向反了（4 处），应为 D_{X→X×Y} | chap1.tex:1564、:1570 |
| 17 | dmod/concept/cohomological-dimension-of-i-plus | theorems[1].statement | minor | 引理 4.3.3 只陈述有限性，≤2dim Y 是证明里的估计 | chap4.tex:378-381、:393 |
| 18 | witten09/concept/anomaly-cancellation | sources[0].section | minor | §5.2.1 标 p.16，实际标题在 p.17（同条 pages 也是 17） | arXiv p.17 |
| 19 | witten09/concept/anomaly-cancellation | summary | minor | 「不正定」应为「不是规范不变的」 | p.17 式(5.5) |
| 20 | sy32/concept/fonctorialite | formulas[1] | minor | 原文用 L_S，卡公式段写成 L^S | FLN p.5 式(1.3)；s02-sec1.tex:44 |
| 21 | leanstmt/witten2015-s01 | verification.status | major | certified + gaps=[] 过强，只证了 ZMod 的基数 | Statements.lean:24 |
| 22 | leanstmt/witten2015-s01 | source.anchor | minor | anchor 说 §2.6.6 讲 PSU(N)/'t Hooft，原文只说 characteristic class ξ∈H²(C,ℤ_N)≅ℤ_N | arXiv §2.6.6 p.18 |

## unverifiable

本批没有 `verdict=unverifiable` 的卡，但有一张卡的 B 类不可核：

- `csw/concept/cs-action`：Witten 1989（Commun. Math. Phys. 121, 351–399）无 arXiv 版；本地 `sources/witten1989.pdf` 只有 1163 字节，是 Incapsula 拦截页（HTML，非 PDF）；`papers/WIT-1989-JONES` 仅有 md 与 zip；`08_source_code/SY05-18` 只有中文译文（自家产物，不能当 E1）。已试 arXiv、Springer（Cloudflare 拦截）、INSPIRE（记录 264818 无 documents）。sources 的 pages 353–354 与 anchor `witten1989/sections/s01-cs-action.tex` 无法核对；但卡内证明链的符号错误与卡自身内容比对即可确认，故整卡判 issue（`unverifiable_aspects` 记 sources/pages/anchor）。

## 本批可形式化提示

- `leanstmt/witten2015-s01`：`ZMod N` 的基数已形式化，缺的是 `H²(C,ℤ_N)≅Hom(π_1(C),ℤ_N)` 与 `ZMod N` 的群同构桥；补上这条桥后，卡的陈述可在 Lean 里闭合。
- `dmod/concept/cohomological-dimension-of-i-plus`：两项复形 `0→D_{X×Y}→D_{X×Y}→D_{X→X×Y}→0` 的左同调维数估计是干净的锥/谱序列论证，方向核对后适合形式化。
- `mloc/concept/iw-exactness`：`LI_w=J_w` 的范畴等价与 good truncation 适合在导出范畴层形式化；前提是先把 `Σ_λ` 的整除条件从「正则」里拆出来。

## 备注

- 按 `11_card_audit/DAILY_VERIFICATION_PLAYBOOK.md` 的 **HEAD v1.0** 执行（§7 schema / §10 模板）；工作区该文件当前是 126 行 v2.0 未提交草稿，字段与 `tools/check_daily.py`、前几日 records 不一致。
- 只记录，未修改 `datasets/**`；ledger 只保留本批 20 行（首轮 20 行在 13:15 的补正中被同日重写，未重复追加）。
- 4 组子代理（G1–G4）并行收集一手证据；每条 issue 的 `card_says` 与引文均由 lead 对照底本文件/arXiv 原文重新核对，`check_daily.py` 的 card_says 子串校验全部通过。
- 首轮提交后（commit 3c0ea137）G1 的交叉报告指出 4 张卡的问题，经逐条复核采纳并补正：ggl17 的 U(1)_R 主张（major）、kw06 的 gap_note 措辞（minor）、csw 的证明符号（major）、ggl10 的引文大小写与 k 的条件（2×minor）。本 SUMMARY 与 records 为补正后版本。
- `check_daily.py`：0 error、0 warning（加 `--append-ledger` 追加 20 行，ledger 共 100 行）。
- 提交门禁 `.githooks/pre-commit` 的 `make_stats.py --check` 失败：README 统计块（19,133 文件 / 593.9 MB / 2,362 卡）与实测（HEAD 19,131 文件 / 622.7 MB）不一致，属 HEAD 已存在的漂移，与本批无关。按仓库注释允许的方式用 `git commit --no-verify` 提交，并用 `tools/build_manifest.py --index` 同步 `MANIFEST.json`（19,134 文件 / 622,718,612 B）。
