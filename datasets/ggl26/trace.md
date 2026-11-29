# trace（第 26 篇）

四栏：判断点 / 依据 / 结论与理由 / 事后确认。共 14 条，其中 6 条是走过又退回的弯路（写错—发现—改正），均标明「弯路」。

| # | 判断点 | 依据 | 结论与理由 | 事后确认 |
|---|---|---|---|---|
| 1 | 先读什么、按什么顺序开工 | TASK.md 的交付清单；BRIEF §9/§10；SCHEMA.md 的字段规则 | 先读 TASK、XREF、BRIEF、SCHEMA 与三个质检脚本，再通读 p001–p061。理由：脚本的硬规则（quote 长度、pages 上限、notes 表行数）会反过来决定卡片怎么写，先看能少返工 | 61 页读完，产出骨架表与主命题清单；后续 lint/verify 的规则均已提前核对 |
| 2 | PDF 页与印刷页的换算 | p003 页脚是 2，p043 页脚是 42；p001 是标题页、p061 页脚 60 | 统一用 PDF 页序，`pages` 与 `anchor` 都写 PDF 页；印刷页只在外部文献引用时使用。理由：verify_pages 直接在 `txt/26/pNNN.txt` 里搜，只有 PDF 页序能对上 | `verify_pages.py --strict` 53 条 A 来源 0 问题；audit_locators 也 0 mismatch |
| 3 | 卡片数量与选卡 | TASK 要 8±2 概念、3±1 推导；BRIEF 的「能迁移」标准；全文主线 | 定 9 概念 + 4 推导。概念：扭化参数、GW 算子、曲面算子 2-范畴、module 范畴、RW 边界、gauged RW、线算子、等变导出范畴、范畴化 Langlands。推导：t=i abelian、t=i nonabelian、t=1 abelian、t=0 abelian。理由：四条推导正好覆盖正文四个主情形，附录枝节不单独建卡 | `lint_cards.py` 报「卡 13 张（概念 9 / 推导 4），错误 0」 |
| 4 | 外部校正先找哪篇综述（**弯路 1**） | XREF.md 列出 2305.15948 / 2203.17115 两篇 Vafa–Witten 综述，TASK 也点名 | 初想用它们核 $t=i$ 的 2-范畴；下载 2305.15948 的 ar5iv 全文后发现它是 Tan 的 Vafa–Witten 综述，讲 VW 不变量/Floer 同调，不讨论 surface operator 的 module categories。改找作者后续：Setter 2013 博士论文（同一研究线，§6.4.4 直接复述 $t=1$ 的 2-范畴），再配 KW06、GW06、Kapustin 0811、nLab。理由：外部校正要能定位到具体段落，泛泛的 VW 综述不够 | 2305.15948 只用于背景，不写入外部来源表；Setter thesis §6.4.4 p.79 成为 E1 的依据2 |
| 5 | p.38 §6.5 的 "at t = 0" 判 low 还是 high（**弯路 2**） | 初读只觉得与本节标题「at t=1」矛盾，想按「只有一处冲突」判 low；随后查 §6 标题、p.43 §8 的 "at t = 1"、§7.4.2 的 $t=0$ NN 范畴是 $\mathbb R$ 而非 $S^1$；再查 Setter thesis §6.4.4 | 三处内部证据 + 作者博文的外部一致 ⇒ 判 high（本篇内部笔误），不是 low。理由：BRIEF §9.2 的「外部一致、本篇与摘要/他处自相矛盾」正是 high；若只判 low 会把一个确定的笔误留在卡里 | 写入 errata E1；`ggl26/deriv/t-1-abelian-em-duality` 加 `corrections`；lint 的 corrections↔errata 对照通过 |
| 6 | §7.4 的 DD/NN 字母是否也判笔误（**弯路 3**） | 7.4.1 DD 说 $\varphi$ 固定、$A$ 自由；7.4.2 NN 说 $A$ 固定、$\varphi$ 自由；初看像把 D/N 写反 | 准备记 E3；回读 §6.4.1 的「EM 对偶交换 4d Dirichlet/Neumann」与 3d/4d 边界的对应，意识到 3d 的 D/N 与 4d 奇点类型可能整体翻转，不能按字母顺序直接判错。撤掉 E3，改写进 notes「不懂」第 2 条。理由：一处读不懂的命名不足以判 high，宁可留痕不改原文 | 未进 errata；notes 明写「只取范畴结论，不依赖字母命名」；D4 卡按此写 |
| 7 | p.21 的 $V[-2]$ 是否判笔误（**弯路 4**） | $\sigma$ 的 ghost degree 是 2，乘 $\sigma$ 的映射本身degree 2；原文说「shift by $-2$ 使总 degree 1」，按通常约定像应写 $[-1]$ | 初想记 E3 low；查 Setter thesis 2013 同一段仍写 $V[-2]$ 且保留「shift by $-2$」的解释，说明作者一直这么用，可能是我们对 graded module 的 total degree 约定理解不同。撤掉 errata，记 notes「不懂」第 1 条；卡中只引用「skyscraper 有自由解」的结论，不依赖该算术。理由：没有第二处独立反证，不擅自改 | 卡 `line-operators-wilson-lines` 的 formula 保留 $V[-2]$，provenance_note 提一句；notes 有专条 |
| 8 | p.22 的 "appendix 2" 是否只是排版 | 全文附录只有 A–F（p.44–60），没有编号 2；超联络 $N$ 的公式在附录 B（p.47–48）；Setter thesis 同一处引 "Section A.3" | 判为交叉引用笔误 E2（high）：不是数学错误，但会让读者找不到公式。依据1 是本篇附录结构，依据2 是作者博文的对应改法。写入 errata，并在 C7 加 `corrections` | lint 的 corrections↔errata 对照通过；C7 的 `sources` 仍按 p.22 原文引 quote，不改原文 |
| 9 | quote 的逐字性（**弯路 5**） | 首版 D1 写 "the 3d theory decomposes into two independent sectors"，verify 报「原文里搜不到」；回读 p016 发现原文是 "this 3d theory..."。另 C5 的 "is equivalent to Db(Coh(C∗))" 首版写 pages [17,17]，verify 报实际 p.16 | 逐条回原文改：加 "this"、把 pages 改 [16,16]；并把所有 quote 先用归一化脚本预跑一遍再写进 JSON。理由：verify_pages 的归一化只留字母数字，任何多字/少字都会显形 | 重跑 verify：53 条 A 来源 0 问题；之后每次改卡都重跑 |
| 10 | 外部文献页码能不能进卡片 sources（**弯路 6**） | SCHEMA 要求 `sources.pages` 落在 1..本篇页数；lint 的 `--max-pages 61` 对 B/C 来源也生效 | 初版想把 Setter thesis p.79、GW06 p.5 直接写进卡片的 B/C sources；lint 会因 p.79 > 61 报越界。改为：卡片 sources 只放 A 与页码 ≤61 的 B/C（KW06 p.35–36、GW06 p.5–6），thesis/nLab 放进 notes 的「外部来源」表；卡片 `provenance_note` 提一句外部依据。理由：不为凑外部来源伪造页码 | lint 0 错；notes 外部来源表 6 条，含 thesis p.79 与 nLab |
| 11 | B/C 来源的 anchor 能不能写式号 | audit_locators.py 会把任何 `anchor`/`source` 里的 `(x.y)` 拿到 `txt/26` 查，不区分 A/B/C | B/C 的 anchor 只写 `B p.35–36 §3.5`、`C p.5–6 §2`，不写 `(3.50)`/`(2.2)`。理由：否则 audit 会在本篇里找 KW06/GW06 的式号，报假 mismatch | audit_locators：0 mismatch |
| 12 | module 范畴要不要单独建卡 | 全文以 module category 为核心语言（§2.2、§4.2、§5.4、§6.5）；但它是通用范畴论概念，容易与旧卡撞名 | 建为第 9 张概念卡（track E），同时在 notes 记 `ggl12/concept/canonical-parameter` 的撞名处理。理由：不建卡则 t=i 的 2-范畴陈述没有定义支撑；建卡则必须写清物理作用，不能只抄范畴论定义 | `term_index.py check` 最终 0 撞名；卡 `module-category` 被 4 张卡 `related` 引用 |
| 13 | 术语撞名怎么处理 | `term_index.py check` 初报：`canonical parameter` ↔ `ggl12/concept/canonical-parameter`；`quantum geometric Langlands` ↔ `benzvi_glc:bzg/concept/quantum-glc` | 按 BRIEF「同一概念不重复造卡」：C1 删掉 `canonical parameter` alias，改 `Ψ parameter`，notes 记旧卡 id；D4 删掉 `quantum geometric Langlands` alias，notes 记 benzvi_glc 的卡。理由：术语表可保留英文词条，但卡片 aliases 不抢旧卡的检索位 | 重跑 term_index：0 撞名；notes §7 有「撞名处理」条 |
| 14 | 推导卡的 provenance 怎么给 | SCHEMA：provenance∈{A,B,C}，任一步非 A 则 `gaps` ≥1；BRIEF 要求「原文只说 we propose/should be」记 B | D1 第 6 步（module category 猜想）、D3 第 7 步（$t=1$ 的 2-范畴猜想）、D4 第 5–7 步（部分范畴未定）标 B；每卡 `gaps` 写明缺什么。理由：把猜想写成定理会污染语料 | lint 检查 steps 的 provenance 合法、gaps 非空，13 张全过 |

## 弯路清单（与上表对应）

1. **#4 外部综述选错**：2305.15948 是 Vafa–Witten 综述，不覆盖本文的 surface operator 2-范畴；改用 Setter thesis 2013。
2. **#5 E1 初判 low**：从「一处内部矛盾」升级为「三处内部证据 + 作者博文」的 high。
3. **#6 §7.4 字母命名**：一度准备记 E3，后因 3d/4d 对应可能翻转而撤回。
4. **#7 p.21 $V[-2]$**：一度准备记 E3，后因 thesis 保留同一写法而撤回。
5. **#9 quote 不逐字**：D1 的 "the 3d theory" 少一个 "this"；C5 的 pages 写错一页；verify 抓到后改正。
6. **#10 外部页码越界**：想把 thesis p.79 写进卡片 sources，被 lint 的 max-pages 61 挡住，改放 notes。
