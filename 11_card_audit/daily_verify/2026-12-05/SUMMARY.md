# 每日核验 2026-12-05

- 采样：20 张（无补样；`sha256(date|id)` 确定性抽取，pool 2917，ledger 核验前 138 条）
- 集分布：kp08 2、mloc 2；kap10 / raskin_lcft / seidel / bdh / benzvi_glc / sy0246 / hit06 / ags / gaiotto16 / sy02-31 / glc / gw08 / dg02 / kshms / hausel22 / hav04 各 1
- 结果：pass 8 / issue 12（critical 0、major 7、minor 10，共 17 条 issue）/ unverifiable 0
- ⛔ 立即处理：无 critical。最需先修的是 `kp08/concept/quantum-geometric-langlands`（把单向 if 写成充要）与 `bdh/concept/tstar-bun-hamiltonian-reduction`（因果倒置），二者都会直接误导证明依赖。
- 页码口径（本批实测）：
  - `kap10`、`bdh`、`benzvi_glc`、`sy0246`、`hit06`、`ags`、`glc`、`dg02`、`kshms`、`seidel`：PDF = 印刷页（seidel 页上直接印 301–304）。
  - `kp08`、`gw08`：PDF = 印刷 +1；`gaiotto16`：PDF = 印刷 +3；`mloc`、`raskin_lcft`：PDF = 印刷 +4。
  - `sy02-31` 英文书：PDF = 印刷 +13（PDF 453 = 印 440）；`hav04` 中译/英文：PDF = 印刷 +13（中文 PDF 45 = 印 32；英文 PDF 45 = 印 32）。
  - `hausel22`：arXiv 版无印刷页脚，按 README「印刷页 = 2227 + PDF 页」取 p.2234 = PDF 7；作者主页正式版 PDF 已 404，未能独立复核该映射。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | kap10/deriv/maurer-cartan-to-monoidal-deformation | sources[0].pages | minor | 式(2)–(5) 与 Conjecture 都在印 14，`pages` 只写 [15] | kap10 1004.2307 p.14 L59–100 |
| 2 | kp08/concept/quantum-geometric-langlands | definition.text | major | 「当且仅当」把源文单向 `if` 加强为充要 | Kapustin 0811.3264 p.2 L79–81、L105–107 |
| 3 | mloc/concept/global-sections-functor | theorems[].source | minor | 三处页码按 PDF−1 记（38/38/28），应 35/35/25 | mloc PDF 39=印35、PDF 29=印25 |
| 4 | raskin_lcft/correction/tate-superscript | provenance_note | major | 源文本就是 $M^{hG}$，卡却称「原文疑误」，把译文笔误归给 Raskin | Raskin PDF 61=印57，hG 字号 6.97 vs 正文 9.96、基线高 3.6–4.1 pt |
| 5 | bdh/concept/tstar-bun-hamiltonian-reduction | summary | major | 因果倒置：(38) 由「Nilp 迷向」推出，不是 (38) ⇒ 迷向 | bdh p.49 Thm 2.10.2 后两段 |
| 6 | bdh/concept/tstar-bun-hamiltonian-reduction | sources[0].page_note | minor | `\SourcePage{10}` 在 ch01.tex 中不存在；1.2.1 起于印 p.9 | bdh p.9；ch01.tex 仅有 {6}{7}{11}{12}{13}{14} |
| 7 | mloc/concept/single-reflection-intertwining | theorems[0].source | minor | 定理 8.3 在印 73（PDF 77），不在 p.72 | mloc PDF 77 页首 8.3 |
| 8 | mloc/concept/single-reflection-intertwining | theorems[1].proof.gap_note | minor | 底本与译本都作 4.6/4.7；annote 实际改的是「5.4→8.4」 | mloc PDF 78；ch03f.tex:259–261 |
| 9 | hit06/deriv/g2-two-coverings | setup | minor | $p_S$ 是 $S\to C$ 三次映射，六重是 $p_C\circ p_S$ | Hitchin math/0611524 p.18「degree 3 map」 |
| 10 | ags/concept/t-structure-on-indcoh | definition.text | major | 漏掉「含零截面」前提 | AG §4.4 首句 p.36；s04-indcoherent.tex:180 |
| 11 | ags/concept/t-structure-on-indcoh | pitfalls[3] | minor | 「没有任何对应」与命题 4.4.5 正部等价矛盾 | AG Prop 4.4.5 p.36 |
| 12 | sy02-31/concept/equivariant-sheaf-on-loop-space | definition.text | major | 圆作用在分次叠 $\mathbb L^u_{\underline q}=\mathbb L^u_q/\GG_m$，不在 $\mathbb L^u_{q,G}$ | 书 p.441；ch-a5-02.tex:348–352 |
| 13 | kp08/concept/surface-operators | definition.text | major | 漏「非」字，正则性按字面不可满足 | Kapustin 0811.3264 p.14；ch-a4-01.tex:5 |
| 14 | dg02/concept/thm-11-8 | sources[0].anchor | minor | anchor L57 是页起点，定理 11.8 在 L83–L97（`thm` 在 L93） | ch-13.tex:57 vs 83–97 |
| 15 | dg02/concept/thm-11-8 | summary | minor | 定理 4.4 没有「第三条」；11.8 实际用于引理 14.2 条件 (3) | dg02 p.16 Thm 4.4、p.36 §14.3 |
| 16 | dg02/concept/thm-11-8 | theorems[0].proof.note | minor | 证明不用引理 13.6（它是 §13.5 Complements 的 remark） | dg02 p.34 |
| 17 | hausel22/concept/classical-limit-langlands | pitfalls[3] | major | Wilson/Hecke 两侧写反，与所引 (3.12) 相反 | arXiv p.18 (3.12)：$H^\mu:D^b(M_{\mathrm{Dol}})\to$ 自身，$W^\mu:D^b(M^\vee_{\mathrm{Dol}})\to$ 自身 |

## unverifiable

- 无。20 张均找到 E1 一手源（本地 PDF 或 arXiv abs/pdf/e-print）。
- 唯一的页码未独立复核：`hausel22` 的「印 2234 = arXiv PDF 7」依赖 README 的 2227+PDF 页口径；作者主页正式版 `HauselICM.pdf` 返回 404，未能用出版社版页脚确认。卡引用的 (2.5) 本身已在 arXiv PDF 7 逐字命中。

## 本批可形式化提示

- `seidel/deriv/theorem-b-construction`、`kshms/concept/dfn-22-rigid-analytic-space`、`hav04/concept/lemma-8-2-parabolic-partition`、`glc/concept/factorization-fle`、`gw08/concept/kramers-wannier-analogy`：陈述与出处逐字可核，可直接进入形式化。
- `kap10/deriv/maurer-cartan-to-monoidal-deformation`：数学陈述可形式化，但先把 `pages` 补成 [14,15]，否则取不到式 (3)。
- `kp08/concept/quantum-geometric-langlands`、`sy02-31/concept/equivariant-sheaf-on-loop-space`、`ags/concept/t-structure-on-indcoh`：定义需先按 issue 修正（条件方向 / 圆作用所在叠 / 零截面前提），否则形式化会锁死错误版本。
- `bdh/concept/tstar-bun-hamiltonian-reduction`：证明依赖的因果链需按 issue #5 调序后再形式化。

## 复核记录

- 20 张分给 4 个 subagent（各 5 张）做初核；所有 issue 的 `card_says` 与 `evidence.quote` 由 lead 回源复核，未直接拼接 subagent 结论。
- `card_says` 均由卡 JSON 原文切片生成；`check_daily.py` 校验 0 error / 0 warning；`ledger.jsonl` 追加 20 行（按 `(date,id)` 去重）。
- evidence 引文回源：`kap10` p.14、`kp08` p.2/p.14/p.15、`mloc` PDF 77/78、`raskin` PDF 61、`bdh` p.9/p.49、`hit06` p.18、`ags` p.36、`sy02-31` p.441、`dg02` p.16/p.34/p.36、`hausel22` arXiv p.7/p.8/p.18，以及对应 08_source_code 译本行。
- 未修改 `datasets/**`；仅新增 `11_card_audit/daily_verify/2026-12-05/` 并追加 `11_card_audit/daily_verify/ledger.jsonl`。
