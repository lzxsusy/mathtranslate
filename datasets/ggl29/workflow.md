# workflow · 第 29 篇（Ginzburg，alg-geom/9511007v4，89 页）

## 实际顺序

1. **读规矩**：先读 `out/29_ggl29/TASK.md`、`XREF.md`、`BRIEF.md` §9/§10、`cards/SCHEMA.md`；再读 `tools/lint_cards.py`（含包级 `check_pkg`）和 `tools/verify_pages.py` 的校对逻辑——后面所有字段写法都由这两个脚本的正则反推。
2. **通读原文**：按 `txt/29/p001..p089.txt` 顺序通读，边读边记「节标题→页码→一句话」和所有带编号的定理/命题页码，形成 notes 的骨架表与主定理清单（33 行）。关键定理回看 PDF 渲染核对符号（$\vee$ 与 $*$、上下标、$\mathfrak g^\vee$ 的层级）。
3. **外部核对**（BRIEF §9 三源定则）：arXiv abs 页 + INSPIRE API（网页是 JS 空壳，改抓 API 才拿到 recid/页数/被引）+ Mirković–Vilonen 与 Zhu 两篇综述的摘要作独立复述；再查库内 `datasets/` 的 bdh、benzvi_glc、ags、ggl30 卡作第二、第三出处，写下 notes 的「外部来源」6 行表。
4. **定勘误**：逐条比较「原文写法 vs 上下文自洽性 vs 同页其他编号」。最终 3 条（E1 定理号 1.5.3→1.6.3、E2 $G\to G^\vee$、E3 perverse shaves→sheaves），每条都给两条独立依据；另有 3 条先疑后撤（p.18 的 deg、p.19 的最低权、p.23 的 "Theorem 1.3" 简写），写进 notes「已核一致」与 trace。
5. **建卡**：先写一个生成脚本（临时文件），把 11 张卡的结构化内容一次性落盘，避免手写 JSON 时括号/逗号出错；概念 8 张（轨道分层、卷积张量结构、几何 Satake、Hecke 特征层、主幂零分次、Hopf 代数本原元、Koszul 对偶 Ext、全局幂零簇），推导 3 张（$T$-等变上同调证 Satake、特征簇证整体 Hecke 特征层、KL 多项式定分次维数）。每张卡先定「可迁移的那一条」（定义/构造/定理/论证链），枝节留给 notes。
6. **写 errata/terms**：errata 三行（9 字段，high/fixed，影响卡片用逗号分隔的已存在 id）；terms 22 行，先过 `datasets/_term_index.json` 查重，撞名的四个术语改别名（几何 Satake 加 for loop group、幂零簇写成 Nilp inside T*Bun_G 等）。
7. **写 excerpts**：选三处最吃重的段落（定理 1.4.1 的陈述、定理 1.5.7 的陈述、全局幂零簇与定理 6.5.1），逐句精译，标 `[p.N]`。
8. **自检与修**：`lint_cards.py --strict` → `verify_pages.py --strict` → `term_index.py check` → `audit_locators.py`。按报错修了六轮：id 前缀 `derivation`→`deriv`、别名四次撞名、errata 影响卡片的分隔符、excerpts 字数不足、若干 quote 与页文本不匹配（改从 txt 页逐字取）、status 从 draft 改 dev。
9. **收尾**：删掉生成脚本与备份文件，只留交付物；四项自检复跑确认全绿。

## 每步产出

| 步骤 | 产出 |
|---|---|
| 读规矩 | 对 lint 字段规则与 quote 校验方式的口头清单，写进 trace 的判断行 |
| 通读 | notes 的骨架表（8 节）、主定理清单（33 条编号+页+一句话） |
| 外校 | notes「外部来源」6 行、XREF 五项动作回填表 |
| 建卡 | `cards/concepts/*.json` 8 张、`cards/derivations/*.json` 3 张 |
| errata/terms | `errata.tsv`（表头+3 行）、`terms.tsv`（22 行） |
| excerpts | `excerpts.md` 3 段（156/191/218 汉字符） |
| 自检 | 四项全绿 + `trace.md`（16 行，7 条弯路）、`workflow.md` |

## 最耗时 / 最易错

- **最耗时**：89 页通读 + 给 33 条主定理逐条配页码与一句话（约占一半时间）；其次是外校——arXiv 页能开、INSPIRE 网页打不开，绕去 API 才把「89 页 / 被引 40 / texkey」坐实。
- **最易错一：quote 与 OCR 文本不一致**。PDF 视觉里的 `ﬁ`、断行连字符、上下标在 txt 里形态不同；`verify_pages.py` 会归一化（小写、只留字母数字、连字展开），但仍要求归一化后连续命中。教训：A 类来源的 quote 一律从 txt 页复制，再回 PDF 核语义。
- **最易错二：式号**。OCR 把式号压成 `(x.y.0)`（如 (1.5.4)→(1.5.0)、(5.6.3)→(5.6.0)），照 OCR 写 locator 会指向不存在的式号；`audit_locators.py` 只查同一分号段里 `p.N` 与 `(x.y)` 并存的 locator，所以策略是「正文明确引用式号处才写式号，其余写 `p.N §x.y`」。
- **最易错三：id 前缀与撞名**。推导卡目录叫 `derivations/`，但 id 必须用 `ggl29/deriv/<slug>`；`term_index.py check` 对 title/alias 做精确匹配，库内已有的「geometric Satake equivalence」「Hecke eigen-sheaf」「global nilpotent cone」「Hitchin fibration」全部撞名，只能改名不能改 id。
- **最易错四：errata 与卡片的互指**。`corrections` 里的 id 必须在 `errata.tsv` 第一列出现；errata 的「影响卡片」按逗号切分并逐个要求存在，写 `-` 或分号都会报错。

## 重做怎么改

- **只重做某张卡**：改对应 JSON 的字段→跑 `lint_cards.py`（单卡错误会带文件名）→跑 `verify_pages.py` 核 quote→跑 `audit_locators.py` 核式号。三件都不必动其他卡。
- **重做勘误**：先改 `errata.tsv`，再同步所有 `corrections` 引用（用 `grep '"id": "E` 全局找），最后 `lint_cards.py --strict` 一次过（它同时校验 errata 字段与互指）。
- **重做术语**：改 `terms.tsv` 后跑 `term_index.py check`，撞名会列出具体术语与相撞的库内卡；只许改别名/title，id 不动，否则所有 `related` 失效。
- **重做译文**：只改 `excerpts.md` 的中文，保留 `[p.N]` 标记与英文公式；用 `[\u4e00-\u9fff]` 复查 150–400 区间。
- **整包重来**：`notes.md` 的骨架表与主定理清单是其余一切的索引，先重建它；卡片一律从「本文特有的定义/构造/定理/论证链」里挑，避免与库内 `benzvi_glc`、`ggl30`、`bdh` 的一般概念卡重复。
