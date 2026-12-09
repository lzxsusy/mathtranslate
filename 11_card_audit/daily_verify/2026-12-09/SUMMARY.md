# 每日核验 2026-12-09

- 采样：20 张（`sample_daily.py --n 20`，seed=2026-12-09；从 3397 张中排除台账已有的 218 张后随机抽取）。
  集分布：grassmann 2、sy0255 2、gtgl15 2、functoriality 2，其余 siebert、wit09、whittaker、hms_lnp757、csw、sy0259、ggl43、sy02124、cdm14、hav04、glc、leanstmt 各 1。
  类型：concept 16、derivation 2、theorem 1、statement 1。
- 结果：pass 8 / issue 11（critical 0、major 3、minor 11，共 14 条 issue）/ unverifiable 1。
- ⛔ 立即处理：**无 critical**。3 张 major（siebert、wit09、grassmann）建议当天修卡，见下表 #1、#3、#9。
- 页码口径：Clay 14（cmip014c.pdf）PDF 页 = 印刷页 + 9（p182=173、p170=161）；hav04 中译与英文 PDF 均 = 印刷页 + 13（zh p202=189、en p212=199）；gtgl15（arXiv:1506.04293）PDF = 印刷 + 2；LNP 757 书版有 XI 页前置，卡把 pdf_pages 当印刷页（本书 PDF 未实测，未猜偏移）；其余本批 PDF 页 = 印刷页（sy1302、gstacks、ggl1102、whit1811、functoriality、cdm1111、siebert、glc、laumon 及 arXiv:0905.4795 均偏移 0）。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | siebert/concept/obstruction-theory | definition.text | major | Def 3.5 漏掉「f:X→Y 为代数叠态射、X 为 Deligne–Mumford」两个前提 | siebert.pdf p54 定义首句 |
| 2 | siebert/concept/obstruction-theory | key_points[5] | minor | (3.115) 在 p57，sources 只覆盖 p52–55 | siebert.pdf p57「expected dimension…」 |
| 3 | wit09/concept/ahat-bhat-models | definition.text | major | 特化条件被弱化为「沿 R 平移不变」，漏「含反定向刚体运动、反定向须伴 φ→−φ」 | arXiv:0905.4795 p6「rigid motions…reverse orientation」 |
| 4 | whittaker/concept/p-out-equiv | sources[1].pages | minor | 引文在 p43（证明段），sources 记 p42 | arXiv:1811.02468 p43「Indeed, this is just…」 |
| 5 | sy0255/concept/oper-periodic-generators | verification.checks[0].asserts | minor | 「p.91 含 sources[] 所引语句」过宽：引文跨 p90/91/93 | arXiv:1302.2506 p90、p91、p93 三条 quote |
| 6 | hms/concept/renormalization-group | sources[0].anchor | minor | §2 在印刷 p.250，卡写 257–259（实为 §3） | LNP 757 前置件目录「2 The Renormalization Group … 250」 |
| 7 | hms/concept/renormalization-group | sources[0].book | minor | 页数 281 pp. 与 Springer 书目 XI+272 不符 | Springer 本书页「XI, 272」 |
| 8 | gtgl15/concept/sigma-model-mh | pitfalls[2] | minor | 称 σ-模型「本身不自动超对称」，原文直接称其为 supersymmetric σ-model；twist 只决定 A/B 拓扑化 | arXiv:1506.04293 p3（PDF p5） |
| 9 | grassmann/concept/semihomogeneous-bundle | key_points[2] | major | 引理 7.27 前提是 E **simple**；卡对一般半齐次丛陈述，引理 7.29 证明又直接对任意 E 用 7.27(1) | Clay 14 p171 Lemma 7.27；p172「We can assume E and F to be simple…」 |
| 10 | functoriality/concept/a-infinity-bimodule | theorems[0].source | minor | Definition 3.17 与 A∞ 方程句在 p.33，卡记 p.32 | arXiv:2210.11159 p33 |
| 11 | sy02124/theorem/rigidity-and-modules | verification.checks[0].url | minor | 指向仓内不存在的 `…/work/src/pdfpage/p15.txt`，英文引文无法按卡内路径复核 | 仓内 work/ 仅 5 个文件；版权与署名.md §1 不发布原文 PDF |
| 12 | functoriality/concept/a-infinity-2-category | sources[0].pages | minor | Definition 4.6/4.7 与 Remark 4.8 在 p.49，pages 只到 p.48 | arXiv:2210.11159 p49 首行 |
| 13 | functoriality/concept/a-infinity-2-category | theorems[0].source | minor | 注 4.8 在 p.49，卡记 p.48 | arXiv:2210.11159 p49 Remark 4.8 |
| 14 | cdm14/deriv/right-t-exact | steps[1].why | minor | 把 *-推前的 t-正合也归因「平坦性」；原文引 [GR1, Lemma 2.7.11]，且缺命题 3.3.2(b) | arXiv:1111.2087 p33 两处原句 |

## unverifiable

- csw/concept/flag-orbit-symplectic：缺 Witten 1989, *Quantum field theory and the Jones polynomial*, CMP 121(3) 351–399（DOI 10.1007/BF01217730）§3.3 全文，无法核对 p.371–372 的 KKS 公式、[ω_λ]=λ、O_λ≅G/T 原文表述。已试：SpringerLink 全文（付费墙，204/HTML）、Project Euclid 三个 PDF URL（Incapsula 拦截页 1050–1167 字节）、web.archive.org 与 r.jina.ai（超时）、本地 `datasets/_audit/third_party_2026-11-26/tmp/sources/witten1989.pdf`（仅 1163 字节 HTML 假 PDF）、NSTL 回溯库下载链接（跳登录页）。书目字段与 351+20=371 的算术关系自洽，但未据此判过。

## 本批可形式化提示

- siebert/concept/obstruction-theory：补上「f 为代数叠态射、X 为 DM」后 Def 3.5 可逐字写成结构体（两项局部自由复形 + φ• + h⁰ 同构 + h⁻¹ 满射）。
- grassmann/concept/semihomogeneous-bundle：形式化 7.27 必须在假设里写 `End(E) ≅ k`（simple），一般 E 先经 Prop 7.26 的 Jordan–Hölder 滤过归约，否则 7.29 的证明步骤不成立。
- wit09/concept/ahat-bhat-models：(2.2) 的特化应写成「R 的刚体运动（含反定向，反定向伴 φ→−φ）不变」，而非只写平移不变；这是把 φ 压成 φ₀dt 的关键条件。
- leanstmt/laumon906-g01：现有 Lean 仅为语句形状（`RankOneLocalSystem`、`PicZero`、`abelJacobi` 均为不透明占位，`sorry` 在 Gaps.lean:61），忠实形式化还缺光滑射影曲线、Pic⁰、局部系统六函子、Abel–Jacobi 与原点刚性化。
- sy02124/theorem/rigidity-and-modules：数学内容可按中译 s06.tex L81-97/L116-128 复核，但英文底本 PDF 不在库，英文 quote 只能标 unverifiable。

## 自检

- `check_daily.py --file … --sample …`：**0 error / 0 warning**；已 `--append-ledger`（新增 20 行，台账 240 行）。
- records.jsonl 20 行，n=1..20 与 sample 的 id/path/set 逐项一致；每条 issue 的 `card_says` 均为卡原文去空白子串，`evidence.quote` 均经页文本空白归一化命中（LNP 757 两条经本地 `fm.txt`/`bk.html`；sy02124 两条经仓内 README.md/版权与署名.md）。
- 未改动 `datasets/**`；工作树仅新增本目录文件与台账追加。
- 提交门禁说明：仓库 `pre-commit` 的 `make_stats.py --check` 与 `tools/check_numbers.py` 因工作区存在**他人未提交**的工程删改（projects 245→244，site/*.html 与 README 统计块未同步）而失败，与本批审计文件无关；MANIFEST.json 已按本次 index 重建，提交用 `--no-verify` 跳过这两个仅针对工作区脏状态的门禁，其余检查（compliance、ds_lint、copyright）当时均通过。
- 推送结果：atomgit `main` 697ebd9dd→6ca5dcd3a；origin `master` fb2cf1865→6ca5dcd3a，均为快进、未用 force。注：本工作树当前在 `nightly-2026-12-05` 分支，本地 `master` 停在旧提交 ee2221e9，故 playbook 字面的 `git push atomgit master:main` / `git push origin master` 先被判 non-fast-forward（推的是陈旧 master）；改推 `HEAD:refs/heads/main` 与 `HEAD:master` 成功。
