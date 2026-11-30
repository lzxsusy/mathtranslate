# workflow：第 30 篇的实际流程

## 一句话

先建元数据与页码换算，再按“读原文 → 核外部 → 写 notes/errata → 写卡 → 写辅助文件 → 跑四道自检”的顺序推进；卡片先 draft，lint 全绿后统一改 dev。最终 13 张卡（概念 10、推导 3），四项检查全过。

## 实际顺序与产出

| 步 | 动作 | 产出 / 结果 |
|---|---|---|
| 1 | 读 `TASK.md`、`XREF.md`、`BRIEF.md` §9–§10、`cards/SCHEMA.md`、`tools/lint_cards.py`、`tools/verify_pages.py`、`audit_locators.py` | 确认交付清单、字段规则、errata 三源定则、audit 补 verify 盲区的机制 |
| 2 | 逐页读 `txt/30/p001.txt`–`p012.txt` | 确认 p001 是 Brandeis 封面、p002 页脚为 1，锁定“PDF 页 = 印刷页 + 1”；整理 §1–§7 的定理/公式清单 |
| 3 | 用 PyMuPDF 渲染 p004/p006/p007/p008/p009/p010 到 `external/`，逐张目视 | 核对 Thm 4.4、(4.6)(4.7)(4.8)、Lemma 3.11、(3.12)、(5.3)(5.4) 的上下标与符号；发现 (3.12) 的 i^0→i^* 未标 shift 但原文如此 |
| 4 | 抓 arXiv abs（math/9911050、alg-geom/9703010、math/0401222、alg-geom/9511007）、nLab 两页、Zhu 1603.05593 的 HTML | 建 6 行外部来源表；补期刊卷页 7 (2000) 13–24、DOI、MR、Zbl；从 Zhu Thm 5.3.9 取独立对照 |
| 5 | 写 `notes.md`、`errata.tsv` | notes 含书目、章节地图、核心结果、核对与勘误、旧卡关系、遗留；errata 4 条（E1–E4，全 low/open） |
| 6 | 写 10 张概念卡 | `cards/concepts/*.json`，全部 draft；C6 带 corrections E1；C 类 source 的 pages 记本篇对应页 |
| 7 | 写 3 张推导卡 | `cards/derivations/*.json`，步骤 4–5 步；D1/D3 有 provenance B 的步骤并各带 gaps |
| 8 | 写 `terms.tsv`、`excerpts.md`、`trace.md` | 术语 24 行；摘录 4 段（p.3、p.7、p.8、p.10，各 150–400 汉字）；trace 12 条（含 8 条真实弯路：PDF 路径、i^0 误判、卷页缺失、E1 降级、errata 空值、C 类 pages、撞名、nLab 404） |
| 9 | 跑四项自检、修错、改 status | 首轮 lint 因 errata 的“-”报 3 条，改成空字段后通过；随后 13 张卡 draft→dev，重跑四项全绿 |
| 10 | 写本文件 | 记录顺序、耗时点、易错点、重做方式与原始输出 |

## 最耗时 / 最易错

- **最耗时**：把 Thm 4.4 的证明链（(4.6) 维数 → (4.7) 单边消灭 → (4.8) 一般位置 → Cor 4.5 正合）读成一条可复述的推导，并与 Zhu Thm 5.3.9 逐项对齐。原文只给 outline，必须自己补“为什么纯维数能推出 k[Irr] 张成”。
- **最易错 1：页码**。p001 是封面，所有 `p.N` 必须用 PDF 页序；卡片 pages、errata 位置、excerpts 的 `[p.N]` 三处口径要一致，否则 verify_pages 与 audit_locators 会各错一半。
- **最易错 2：locator 的 eq 编号**。audit_locators 只看“同一段里同时有 p.N 与 (x.y)”的情况；写 `A p.8 eq (4.6)` 就必须 p008.txt 真有 (4.6)，写 `A p.3 (2.2)–(2.3)` 就必须两个编号都在 p003。混写多个 p 段会只取第一个，容易漏检。
- **最易错 3：errata 的“影响卡片”**。空值要留空字段；写 `-` 会被 lint 当成不存在的卡片 id（首轮就是这么挂的）。
- **最易错 4：C 类 source 的 pages**。lint 只允许 1..12，verify_pages 又只比 A 类；C 类 pages 必须填本篇对应页，外部定位写进 section，否则要么越界要么无法回溯。

## 重做怎么改

1. 先删 `cards/` 下本包 JSON 与 `notes.md`、`errata.tsv`、`terms.tsv`、`excerpts.md`、`trace.md`、`workflow.md`，保留 `external/` 的页面图与 Zhu HTML（可复用）。
2. 页码换算先写成一句话贴在笔记顶部：PDF 页 = 印刷页 + 1；所有引用从 txt 的 p00X 直接取，不再二次换算。
3. 先写 errata 再写卡：E1 会影响 weight-decomposition 卡；先定 errata 可避免卡片改两遍。
4. 卡片按“概念 1–5 → 推导 1–2 → 概念 6–10 → 推导 3”的顺序写，每写完 3 张就跑一次 lint + verify，早发现 quote 不匹配。
5. 最后统一 draft→dev，再跑四项并把原始输出粘回本文件。

## 自检原始输出（最终一轮，status 已改 dev）

```
=== lint ===
[ok] 包级检查：核对节 + errata 4 条
[done] 卡 13 张（概念 10 / 推导 3），错误 0
EXIT:0
=== verify_pages ===
[done] 核对 26 条（跳过非 A 来源 4 条），问题 0 条
EXIT:0
=== term_index ===
[撞名] ggl30/concept/affine-grassmannian  «affine Grassmannian Gr_G»  ↔  ggl15:ggl15/concept/affine-grassmannian-schubert（affine Grassmannian Gr_G）
[done] 检查 13 张卡，与既有语料撞名 1 处
EXIT:0
=== audit_locators ===
OK: all locators with eq numbers match their pages
EXIT:0
```

说明：term_index 的 1 处撞名是同一概念的合法复用（旧卡 ggl15 已用同一英文名），已在 `notes.md` 记录；该命令不带 `--strict`，退出码 0。
