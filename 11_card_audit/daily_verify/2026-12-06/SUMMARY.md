# 每日核验 2026-12-06

- 采样：20 张（一次性抽样，seed=2026-12-06；library_total 3055，ledger 178）。集分布：sy0530 2，其余 18 集各 1（seidel、kp08、dmod、sy02-31、fw07、ggl14、kap10、ggl29、pchar、ggl12、ggl30、fg20、sy02-29、lbook04、kshms、pathintegral、glc、ggl03）。
- 结果：pass 15 / issue 4（critical 1、major 3、minor 0）/ unverifiable 1。
- ⛔ 立即处理：ggl12/concept/khovanov-trace-from-5d —— (4.10) 是原文已得关系（"we have obtained the relation"），被卡写成"猜想（p85 conjecturally）"；p85 的 conjecturally 修饰的是它与 Khovanov 同调的经典关系。
- 页码口径：dmod PDF=印刷+6（PDF142 首行 136）；kp08、ggl03、pathintegral PDF=印刷+1；sy02-31 书页≈arXiv 页+40（书从印刷 39 起、多 2 页）；ggl30 可核 arXiv 版 §7 在 p.11 而卡记 p.12（疑 12 页出版版，未判错）；fg20 两条 §1/§3 引文在印刷 p.2/p.16 而卡按节首页记 p.1/p.15；sy0530 书页与 arXiv 页不同，按节号对齐。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | ggl12/concept/khovanov-trace-from-5d | theorems[0].name | critical | (4.10) 是已得关系，不是猜想；conjecturally 说的是它与 Khovanov 的关系 | ggl12.pdf p.84 "we have obtained the relation"；p.85 "The relation (4.10) becomes – conjecturally – the classical relation" |
| 2 | sy02-31/concept/derived-satake-isomorphism | theorems[1].statement | major | 定理 4.21 (4.15) 的 End 后多了 ^op；源无 ^op，猜想 4.11 才有，且与卡自身 definition 矛盾 | arXiv:2008.02998 e-print Xinwen_Zhu.tex:2857 `H_I≅End_{O_Loc^tame}CohSpr^unip` |
| 3 | fw07/concept/sl2-l-packets | theorems[0].statement | major | SL2 的 L-包是"一个或两个"，卡写成恒为两个，并把内窥分数本征层混入 | 0710.5939 p.90 "contains either one or two irreducible representations" |
| 4 | sy0530/concept/frobenius-algebra-2d-tqft | key_points[1] | major | α 来自"带一个出边界的环面"（亏格 1），卡译成"双环面"（亏格 2），使 θ(α^g) 的 g 错位 | Teleman, Five Lectures on TQFT p.3 "the vector output by a torus with a single outgoing circle" |

## unverifiable

- lbook04/concept/ch11-lgroup-reps：缺可读的一手源。试过 Springer 章节页 10.1007/978-0-8176-8226-2_11（"Dual Groups and Langlands Functoriality", pp 251–268，仅元数据/付费）、vdoc.pub（curl 无输出、web_fetch TypeError）、r.jina.ai（被拦）、本地 datasets/_audit/third_party_2026-11-26/tmp/sources/lbook.pdf（6,991,872 字节，0 个 startxref/%%EOF，截断不可修复）。可确认的只有卡 pages 254–257 在章 pp 251–268 内、pdf 256–259 与 +2 偏移一致。

## pass 卡备注（不是 issue）

- seidel/deriv/mu-d-grading：原书 PDF 不可得（EMS 付费墙、archive/vdoc 被拦）；deg μ^d=2−d 用 Keller arXiv:math/9910179 p.5 的"degree 2−n"间接佐证，confidence=medium。
- dmod/riemann-hilbert-correspondence：两条源是 Miličić 中译本批注（pp.136/140），本地 dmod.pdf 页首行 136/140 验证偏移 PDF−6；原书无 RH 章，卡 definition 已说明。
- ggl30/classical-satake：arXiv:math/9911050v1 共 11 页，§7 全在 p.11；卡记 p.12，疑为出版版页码，无法证伪。
- fg20/twisted-d-module：11 条 quote 的数学内容全对；仅 §1/§3 两条页码按节首页记（p.1/p.15 vs 印刷 p.2/p.16）。
- pchar/multiplicative-gerbe：卡 quote 是 LaTeX 化转写（\mathscr{G}、$$），PDF 文本层为纯文字，内容逐项一致；未判 B3。
- sy0530/thurston-diagram：书第 1 章 pp 1–65，§1.3.3 在 pp 11–13；arXiv:1401.1606 对应 §3.3 p.11–12，内容逐条命中。

## 可形式化提示

- ggl12：(4.10) 在 ρ、ρ∨ 平凡时可当恒等式形式化；Khovanov 识别单独列为猜想。
- sy02-31：去掉 ^op；注意 H_I 本身已定义为 (End δ_I)^op，别叠两层。
- fw07：包大小写成 ∈{1,2}，singleton 对应 σ 不分裂。
- sy0530/frobenius：α 用"一次穿孔环面"（genus 1, one boundary）的类；θ(α^g) 从 g=0 起。

## 闸门

- `check_daily.py --file ... --sample ... --append-ledger`：20 行，0 error，0 warning；ledger 追加 20 行。
- 每卡 checks ≥ 3 且覆盖 A/B/C；4 条 issue 的 card_says 均经 `re.sub(r"\s+","",...)` 子串校验。
