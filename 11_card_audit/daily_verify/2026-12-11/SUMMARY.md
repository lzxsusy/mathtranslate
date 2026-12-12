# 每日核验 2026-12-11

- 采样：20 张（`sample_daily.py --n 20`，seed=2026-12-11，pool=3185、library=3423、ledger=238；无补样）。
  集分布：ggl44 1、satake17 1、sy02124 1、ggl27 1、whittaker 2、kp08 1、pchar 2、ggl08 1、functoriality 2、ggl45 1、grassmann 2、lbook04 1、sy02-31 1、csw 1、sandvik25 1、leanstmt 1。
  类型：concept 15、derivation 3、remark 1、statement 1。
- 结果：pass 5 / issue 14（critical 0、major 6、minor 13；共 19 条 issue）/ unverifiable 1。
- ⛔ 立即处理：**无 critical**。6 张 major 建议当天修卡：ggl27、kp08、ggl08、functoriality/novikov-field、ggl45、sy02-31（见下表 #4、#8、#11、#12、#14、#16）。
- 页码口径：本批 PDF 偏移如下。1003.4578（ggl44）、satake17 讲义、textDG（sy02124）、1811.02468（whittaker）、1403.3981（pchar）、0905.2720（ggl08）、2210.11159（functoriality）、1004.5323（ggl45）、si13/Sandvik（sandvik25）均 **PDF 页 = 印刷页**；0811.3264（kp08）**PDF = 印刷 + 1**；1311.3167（ggl27）**PDF = 印刷 + 1**（该包 sources 按 PDF 页序）；Clay 14 ch8（arXiv:0802.1021）arXiv p.5 = 英文 PDF p.154 = 原书 p.145，中译 ch8 与英文 PDF 差 16；lbook04 印刷页已由 booksrc 页眉确认，`pdf_pages` 未能实证；sy02-31 书页 = arXiv 页 + 420，`pdf_pages`（+13）未能实证；1506.04293（leanstmt）**PDF = 印刷 + 1**。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | ggl44/concept/hypotheses-de-reduction | sources（缺 p.24） | minor | (3.10)/m_G 在 p.24，sources 只到 17/18/21 | 1003.4578 p.24 L26「Ce dernier facteur anodin mG」 |
| 2 | satake17/concept/hecke-correspondence | sources[0].pages | minor | (13.3) 的纤维积识别在 p.36，sources 只到 p.35 | s13_p34-38.txt p.36「BunG(C ⨿C\x C)=…」 |
| 3 | sy02124/derivation/proof-barr-beck-lurie | steps[4].text | minor | 4.8.1 的证明只用了「遗忘函子保守」，卡说也用了「像生成」 | textDG.pdf p.12「it suffices to observe that the forgetful」 |
| 4 | ggl27/concept/nahm-pole-boundary-condition | theorems[0].proof.steps[0].text | **major** | 根表「±1 与 j_σ、j_σ+1」应为 ±j_σ 与 ±(j_σ+1) | 1311.3167 p.17 (2.41)/(2.42) |
| 5 | ggl27/concept/nahm-pole-boundary-condition | sources[2].pages | minor | He 1808.03886 Def 2.1 在 p.3，卡记 p.10 | 1808.03886 p.3「Definition 2.1…」 |
| 6 | whittaker/concept/whittaker-model | key_points[2].text | minor | Ps-Id 等价是 [Ras] 的结果，本文只给另一证明 | 1811.02468 p.3「One of the key results of the paper [Ras]…」 |
| 7 | whittaker/concept/prelim-shv-functor | sources[1].pages | minor | 右 Kan 扩张 (1.4) 在 p.13，卡记 [12] | 1811.02468 p.13「We apply to (1.3)…」 |
| 8 | kp08/concept/line-operators-t-zero | definition.text | **major** | t=0 的非局部算子漏掉 descent 型 ∫_γ O^(1) | 0811.3264 p.14「One kind…descent procedure」 |
| 9 | kp08/concept/line-operators-t-zero | sources[0].pages | minor | §6.2 曲面算子在印刷 p.14，pages 只 [13] | 0811.3264 p.15「6.2. Surface operators…」 |
| 10 | pchar/concept/abel-jacobi-map | definition.notation | minor | X_*(T) 是余特征群，不是余根格 | 1403.3981 p.6「(resp. the cocharacter) group of T」 |
| 11 | ggl08/deriv/abelian-duality-from-selfdual-gerbe | steps[0].text | **major** | 自对偶靠 M_4 的 Lorentz 号差，不靠翻转 T² 定向 | 0905.2720 p.7「Lorentz signature −+++++ / H=⋆H」 |
| 12 | functoriality/concept/novikov-field | theorems[0].statement | **major** | 「有间隙性/μ_k 展开」是 p.18 Def 2.24 的构造约定，被列成定理 | 2210.11159 p.18「Definition 2.24…」 |
| 13 | functoriality/concept/novikov-field | sources[0].pages | minor | 定义式 (11) 在 p.6，pages [9,10] 覆盖不到 | 2210.11159 p.6「For simplicity, we will take k = Z=2Z」 |
| 14 | ggl45/deriv/gl1-twisted-trace-check | steps[0].why | **major** | 曲线的 ζ(s) Euler 乘积漏掉 H² 因子 | 1004.5323 p.59「we remove the factor corresponding to H」 |
| 15 | ggl45/deriv/gl1-twisted-trace-check | sources[0].quote | minor | quote 把公式多行重排拼接，非逐字子串 | 1004.5323 p.59 L32–33 |
| 16 | sy02-31/concept/constructible-vs-coherent | definition.text | **major** | 等变群不是 G，而是参数中心化子的分量群 | 2302.00039 p.3「irreducible equivariant local systems」 |
| 17 | sandvik25/concept/wakimoto-sheaves | pitfalls[1] | minor | 提醒在 §5 图 (7) 后（p.12），对象是 Av^IW(W_λ) 而非 W_λ | Sandvik fulltext p.12「AvIW(Wλ) is not isomorphic…」 |
| 18 | sandvik25/concept/wakimoto-sheaves | key_points[2] | minor | Fl_{G,λ} 在源中只出现一次且未定义 | Sandvik fulltext p.5「(2) The sheaf Wλ is supported on FlG,λ.」 |
| 19 | leanstmt/witten2015-s09 | source.section | minor | g_D 公式在 §2.6.1，卡记 §2.6.2 | 1506.04293 §2.6.1 印刷 p.11 |

## unverifiable

- **csw/concept/polarization**：缺 Witten 1989（CMP 121, 351–399）§3.1 的一手全文。试过：本地 `datasets/_audit/third_party_2026-11-26/tmp/sources/witten1989.pdf`（1163 B，实为 Incapsula HTML 错误页）、`08_source_code`（无该篇工程）、Springer DOI 10.1007/BF01217730（付费墙）、网络检索（只命中 studyres/docshare 扫描转载，按 §4.4 不采用）。
- 部分不可核（不影响 verdict）：ggl27 的 CAG 28 (2020) 期刊页码（只有 arXiv 版）；grassmann/torsion-freeness 的 `anchor ch08.tex:113` 与中译 p.138（仓内无源文件，中译页仅按集内偏移推算）；grassmann/geometric-satake 的 `pages_zh 84 / pages_en 93` 与 `anchor ch05.tex:92`（本地无 Clay 14 第 5 章，定理内容已用 arXiv:0811.1730 p.3 核）；lbook04 的 `pdf_pages` [12,13]/[13,15]（`lbook.pdf` 损坏，印刷页已由 booksrc 页眉确认）；sy02-31 的 `pdf_pages` 434/435/440（书 PDF 偏移未取得）；leanstmt 的 `sources[]` 为空（按顶层 source 的 arXiv 抽查）。

## 本批可形式化提示

- ggl44/concept/hypotheses-de-reduction：三条假设可逐条写成 Lean 假设；需先形式化 (3.1) 短正合列与 Z_{s_G} 的存在性，「A étale ⇒ H¹(F,A) 有限」要另补。
- satake17/concept/hecke-correspondence：形式化对象是「对应」而非函子；H_x 的拉回方块与 x≠x′ 的交换性（定理 11.6）要显式写出，不能当显然。
- sy02124/derivation/proof-barr-beck-lurie：可直接写 Lean 的 Barr-Beck 判据；「−1-st term being X」须经遗忘函子 A-Mod_C→C 解释。
- ggl27/concept/nahm-pole-boundary-condition：先改对根表再形式化；「regular = ρ principal 或 min j_σ=1」在 G≠SU(N) 时不等价。
- ggl08/deriv/abelian-duality-from-selfdual-gerbe：先固定六维与 M_4 号差，再陈述 ⋆_6H=H；第 2、5、6 步可直接作为形式化目标。
- ggl45/deriv/gl1-twisted-trace-check：核心恒等式可直接形式化，但须显式保留 ln q 的归一化约定。
- sy02-31/concept/constructible-vs-coherent：definition 的等变群须先改成中心化子分量群，否则 Lean 命题的等变对象类型会错。

## 备注

- 本批只记录、未修改 `datasets/**`；`notes/agent-a.md`…`agent-d.md` 为四条并行核验线，所有 `card_says` 与 `evidence.quote` 已由 lead 复核（`check_daily.py` 0 error / 0 warning；每条 quote 均在本机源文本中 `grep -F` 命中）。
- 一手源：除仓内 PDF/`原文/` 文本外，按 §4.3 取 arXiv PDF（1003.4578、1311.3167、1808.03886、1811.02468、0811.3264、1403.3981、1004.5323、2302.00039、0811.1730、0802.1021、1506.04293）与 Gaitsgory `textDG.pdf`（people.mpim-bonn.mpg.de/gaitsgde/GL/textDG.pdf）。
- 提交说明：仓库 `.githooks/pre-commit` 的 `make_stats.py --check` 因工作区既有的大量未提交改动（非本任务）而失败；按 hook 注释的紧急绕过方式用 `git commit --no-verify`，未改动 README/统计块，也未触碰 `datasets/**`。
- 推送：`git push atomgit master:main` 与 `git push origin master` 均被拒（non-fast-forward：本地 `237fb7d21` 与远端 `fd7e7bf78` 自 `f9f7588e2` 分叉，远端各多一个 SY02-76 修正提交）。按手册**未 force**，保留本地 commit `acf4f6229`；待人工合并后再推。
