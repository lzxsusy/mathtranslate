# 每日核验 2026-12-03

- 采样：20 张（首次 18 + 补样 2，seed=2026-12-03，pool 2588）；集分布：dmod 2、glc 2，其余 mloc/gtgl15/sy0238/sandvik25/gaiotto21/whittaker/lbook04/gaiotto16/gaits04/grassmann/geoq/satake17/sy02-31/ggl17/fg20/ggl27 各 1。
- 结果：**pass 11 / issue 9 / unverifiable 0**；issue 条目 11（critical 0、major 3、minor 8）；confidence high 19、medium 1（n=13）。
- ⛔ 立即处理：
  - `sandvik25/concept/antispherical-quotient`：定义把「左 W-陪集」写成「双边 W-陪集」（definition/notation/pitfalls 三处同错），会改变被商掉的 IC_w 集合。
  - `sy02-31/concept/discretized-weil-group`：`Γ_F=varprojlim_{P⊂P_F}W^0_F/P` 取极限实际得到 W^0_F 而不是 Γ_F，量词错。
  - `ggl27/concept/algebraic-boundary-condition`：`sources[3]` 引「CAG 28 (2020) §4 代数边界条件的复述」，CAG §4 实为 Indicial operator，且该条无 quote。
- 页码口径（本批实测）：
  - mloc PDF=印刷+4；gtgl15 PDF=印刷+2；lbook04 PDF=印刷+4；glc PDF=印刷；dmod PDF=印刷+6；ggl17 PDF=印刷；fg20 PDF=印刷；ggl27 PDF=印刷+1（sources 按 set notes 沿用 PDF 页序）；
  - sy0238（anschuetz2020.pdf）PDF=印刷；sy02-31 印刷=PDF−13（p.8↔PDF 21、p.9↔22）；gaits04 PDF=印刷+2；geoq PDF=印刷+1；satake17 偏移 0；grassmann 中译 137↔英 PDF 152、138↔153。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | mloc/concept/intertwining-functor-i-w | sources[1].pages | minor | [47,48] → [47,49]（pdf_pages [51,53]），引理 3.3(ii) 在印刷 49 | mloc.pdf PDF p.53 页眉「3. INTERTWINING FUNCTORS 49」含 (ii) 及 (D_wλ)p1=(D_λp2)T_w |
| 2 | sy38/concept/automorphic-forms-functions-model | key_points[0] | minor | 把「模性」写成左 GL₂(ℚ)-不变（空间定义自带、恒真），应指 Γ-作用 + 上同调条件 | anschuetz2020.pdf p.30 Upshot 三条 bullet 后 «match modularity, holomorphic at cusps, holomorphic» |
| 3 | sandvik25/concept/antispherical-quotient | definition.text | major | 「双边 W-陪集」→「左 W-陪集」；notation 与 pitfalls[0] 同根因未重复计 | fulltext.txt:301 «w which are minimal in Ww»、body1.tex:462「每个左 W-陪集」 |
| 4 | gaits04/concept/smooth-funct | annotations[0].text | minor | 「任何向量都被某个开紧子群固定」→ 只有光滑向量如此 | ch12_sec1.tex:20「只考虑光滑函数，即关于某个开紧子群不变的函数」 |
| 5 | grassmann/concept/gv-sheaf | pitfalls[1] | minor | 「𝒪_X 连 GV 都不是」→ 𝒪_X 是 GV 层，只是 i=g 处不满足 codim>i、非 M-正则 | 卡内自证（Vⁱ(𝒪_X)={𝒪_X}，Koszul 消失）；底本不在仓内，B 类记 unverifiable |
| 6 | sy02-31/concept/discretized-weil-group | formulas[2] | major | Γ_F=varprojlim_{P⊂P_F}W⁰_F/P 实际=W⁰_F；P 应遍 W⁰_F 的开正规有限指数子群 | ch-a1-01.tex:89-91（:87 定义 W⁰_F） |
| 7 | sy02-31/concept/discretized-weil-group | theorems[0].statement | minor | 「有限商 W⁰_F/P」→「离散群，有限生成但无限」 | ch-a1-01.tex:103 «discrete group ... finitely generated» |
| 8 | sy02-31/concept/discretized-weil-group | sources[0].pages | minor | pages [9] → [8,9]，pdf_pages [22] → [21,22]（锚点 L81–L91 跨 p.8–9） | ch-a1-01.tex:61 `\ysrc{8}`、:89 `\ysrc{9}` |
| 9 | ggl17/concept/tcdo-sheaf | definition.text | minor | 「Aᵃ_z 正是 Ω̂^{1,cl}_X 的元素」→ Aᵃ_z∈h*，其与 H¹(X,Ω^{1,cl}_X) 一一对应 | ggl17.pdf p.60 «as an element of (a complexification of) h∗»、p.61 «isomorphic to the elements of H¹(X, Ω1,cl X)» |
| 10 | fg20/deriv/examples | sources[6].pages | minor | [76] → [77]（gaps[0] 同根因未重复计） | fg20 PDF p.77 «An important open question is to describe explicitly the action of the duality groupoid on pairs (G, ω).» |
| 11 | ggl27/concept/algebraic-boundary-condition | sources[3].section | major | 引「CAG 28 (2020) §4 代数边界条件复述」不存在；§4 为 Indicial operator，§4.1 «Perturbations of Type I»，该条亦无 quote | cag2020.txt:574 «4 Indicial operator»、:758 «4.1. Perturbations of Type I»；`grep -c "algebraic boundary condition"` = 0 |

## unverifiable

- `grassmann/concept/gv-sheaf`：B 类（底本 ch08.tex 与英文 PDF）不在仓内，判 unverifiable；试过 `ls 项目目录`（仅 产出/）、`find . -name ch08.tex`（命中均属别书）、`产出/导读/ch08-导读.md`、`产出/汇总/cards-ch08.tsv`（间接佐证原书 p.144–145）、`datasets/_audit/.../sources/pp_reg3.pdf`（24 页 arXiv 版，仅核定理 2.3 编号）。整体 verdict 仍为 issue（C 类可判），confidence=medium。
- 其余 19 张的 A/B/C 类均有仓内一手源或 nLab/Stacks 术语佐证，无 unverifiable 段。

## 本批可形式化提示

- `satake17/deriv/satake-semisimple`：Proposition 12.1/12.3/12.4/12.7 陈述与源逐字一致，可直接形式化；唯一缺口是 step 3 的 Ext¹ 计算（源文自认「a fun argument … did not go into」），需补 `Ext¹(IC_w, IC_w)=0` 或改用 BBD 分解。
- `gaiotto16/concept/hitchin-moduli-space`：definition 与 4 条公式全部与源一致，可直接形式化，无需补假设。
- `gaiotto21/concept/symplectic-bosons`、`whittaker/concept/global-whittaker-right-adjoint`、`dmod/concept/good-filtration`、`dmod/concept/flat-connection`、`lbook04/concept/ch7-multiplicity-one`：定义/定理与源一致，形式化时只需补常规前置。

## 闸门记录

- `check_daily.py --file .../records.jsonl --sample .../sample.json --append-ledger`：**0 error / 0 warning**；ledger 120 → 140 行。
- 20 张全部记录，每卡 ≥3 checks 且 A/B/C 全覆盖；全部 issue 的 `card_says` 均为卡 JSON 去空白子串，全部 `evidence.quote` 均在源文件 grep 到（命令与命中行见 `notes/g*.md` 与 records 的 checks.detail）。
- `git status` 除本批产物外，仅有 pre-commit 门禁触发的统计刷新：`README.md`、`00_README.md`、`_meta/stats.json`、`_meta/stats_history.jsonl`、`_meta/口径.md`、`_meta/资产清点.md`，以及 hook 自动重建的 `MANIFEST.json`（校验时临时拷入的 `datasets/whittaker` 已删）。
