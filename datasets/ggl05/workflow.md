# 05 workflow：实际做法、坑与重做方案

## 0 交付清单与规模

| 项 | 数量 | 路径 |
| --- | --- | --- |
| 概念卡 | 9 张 | `cards/concepts/` |
| 推导卡 | 4 张 | `cards/derivations/` |
| 术语 | 29 行 | `terms.tsv` |
| 摘译 | 4 段（p002 / p012 / p022 / p033），汉字数 167 / 191 / 191 / 180 | `excerpts.md` |
| 勘误 | 5 条（E1–E5，high 3 / medium 2） | `errata.tsv` |
| 笔记 | 骨架、15 条主命题、接口、记号、8 条不懂、核对与勘误、XREF 回填 | `notes.md` |
| trace | 12 条，其中 5 条标为弯路 | `trace.md` |
| 卡片状态 | 全部 `dev` | — |

## 1 实际顺序（每步产出）

| 步 | 做了什么 | 产出 |
| --- | --- | --- |
| 1 | 读 `TASK.md`、`XREF.md`、`BRIEF.md`（§9 外部校正、§10 训练数据）、`cards/SCHEMA.md`，再读 `tools/lint_cards.py`、`tools/verify_pages.py`、`audit_locators.py` 的实现 | 规格边界：哪些字段会被机器校验、quote 怎么归一化、locator 怎么切段 |
| 2 | grep 全部 `txt/05/p*.txt` 抽章节标题，拼出「节→PDF 页」表；用 p001 页脚与 p003 页头确认 PDF 页 = 印刷页 | 笔记 §2 骨架表 |
| 3 | 逐页通读 p001–p063（p011.txt 被判为 binary，改用 `cat` 读）；把公式号、页码、关键句随手记成清单 | 笔记 §3 主命题 15 条、猜出的 5 处笔误候选 |
| 4 | 对 5 处候选逐个渲染 PDF 原图（p011 用 400 dpi 裁图，另渲 p012、p014、p020、p054、p055、p058）逐字比对 | 确认 E1–E5；撤回两处伪笔误（(3.9) 的括号、(6.10) 的「矛盾」） |
| 5 | 外校：读 `pdf/01`（Kapustin–Witten）与 `pdf/02`（Gukov–Witten）对应页；取 Biquard–Boalch、Boalch 的 arXiv 文本 | 笔记 §4 接口 + `### 外部来源` 4 条 |
| 6 | 写 13 张卡（用 3 个一次性脚本生成 JSON，脚本留在包内非交付目录） | 9 概念 + 4 推导 |
| 7 | 写 `errata.tsv`（E1–E5），决定 corrections 只挂在 4 张受影响卡上 | 勘误台账 |
| 8 | 写 `notes.md`（含两张表与 XREF 五项回填） | 笔记 |
| 9 | 写 `terms.tsv`、`excerpts.md`、`trace.md`、本文件 | 其余交付 |
| 10 | 跑四条自检，修 3 类问题，把 13 张卡 `draft`→`dev`，复跑 | 全绿 |

## 2 最耗时的地方

1. **逐页核公式**（占时间一半以上）。§5 的维数链 (5.2)→(5.3)→(5.4)→(5.7)→(5.8) 每一步都要自己重算一遍才敢写进卡；`(3.19)(3.20)` 的系数也重做了 WKB 才确认 `4|w|/(n−1)` 不是笔误。
2. **渲染原图比对印刷字符**。文本层会把分式拆散、把括号吃掉（(3.9)）、把连字合成 ﬁ，因此五处笔误全部靠原图定案；`p011` 的「2n−1 additional sectors」还特地 400 dpi 裁图，确认不是 OCR 把 3 认成 1。
3. **两套规则的交叉约束**。`lint_cards.py` 要求 anchor 形如 `^[A-D] p\.\d+`，`audit_locators.py` 又要求同一段里的 `p.N` 与 `(x.y)` 在该页真实共现——写 C 源（他文）时这两个要求会打架，最后用 `；` 把「页码段」与「式号段」拆开才同时满足。

## 3 最易错的地方

1. **locator 的页码**：式号所在的页必须实扫。比如 §3.4 从 p026 开始，但 `(3.26)(3.27)` 印在 **p027**；`(2.9)` 在全篇出现 5 次，locator 必须指到真正使用它的那一页。
2. **quote 必须逐字**：`verify_pages.py` 把 quote 归一化后在全部 `p*.txt` 里搜，命中页必须落在 pages 区间。首轮我自己造的 2 条 quote 直接被判 FAIL。
3. **quote 里不能有会被归一化掉的差异**：希腊字母、`⋆`、`·` 都会被丢掉，所以引文宁可截短到纯 ASCII 片段，也不要把公式抄进 quote。
4. **errata 与卡片的双向引用**：`corrections[].id` 必须在 `errata.tsv` 里存在，`errata` 的「影响卡片」里每个 id 也必须真实存在——两边任一处改名就会同时挂。
5. **`errata.tsv` 的「影响卡片」不能写 `-`**：本库 lint 把逗号分隔后的每个非空 token 都当卡 id，于是 `-` 会被判「卡不存在」。E4 不涉及任何卡，最终写成空字段（仍保持 9 列）。
6. **摘要式的自造术语**：`nearly abelian` 这类词必须按原文的用法译，不能换成「近似交换」之类；否则 `term_index.py` 的撞名检查就失去意义。

## 4 重做的话怎么改

1. **先写 locator 索引再写卡**：把 `\(\d+\.\d+\)` 在全部 `p*.txt` 里扫一遍，得到「式号→页」表，写卡时直接查表，不要凭印象填页码。
2. **quote 从 `p*.txt` 里复制**，复制后立刻跑一次 `verify_pages.py`；不要先写正文再回头补 quote。
3. **笔误候选先列清单再渲图**：先按「同一页内自相矛盾 / 同一式子两行不一致 / 与正文公式冲突」三类分桶，再只渲这几页；渲染时记录 dpi 与裁切区域，便于事后复核。
4. **errata 先定 confidence 再写卡**：high 必须有两条独立依据（lint 强制），所以要先凑齐外部出处再决定卡片是按订正写还是标「存疑」；顺序反过来会返工。
5. **卡片生成脚本不要留在交付目录**：本次放在非交付子目录，`package.py` 会跳过；若重做，直接复用这三个脚本改内容即可。

## 5 四条自检的原始输出

```
$ python tools/lint_cards.py out/05_ggl05 --max-pages 63 --strict
[ok] 包级检查：核对节 + errata 5 条
[done] 卡 13 张（概念 9 / 推导 4），错误 0
[exit 0]

$ python tools/verify_pages.py out/05_ggl05 --strict
[done] 核对 27 条（跳过非 A 来源 3 条），问题 0 条
[exit 0]

$ python tools/term_index.py check out/05_ggl05/cards
[撞名] ggl05/concept/affine-deformation-dmodules  «twisted D-module»  ↔  bdh:bdh/concept/twisted-dmodule-lambda（twisted D-module）
[撞名] ggl05/concept/isomonodromy-flat-connection  «isomonodromic deformation»  ↔  ggl24:ggl24/concept/isomonodromic-schlesinger（isomonodromic deformation）
[撞名] ggl05/concept/stokes-rays-sectors  «Stokes rays»  ↔  pathintegral:pi/concept/stokes-rays-asymptotic-summation（Stokes rays）
[撞名] ggl05/concept/wild-ramification  «wild ramification»  ↔  gw06:gw06/concept/ramification（wild ramification）
[撞名] ggl05/deriv/monodromy-dimension-count  «维数计数»  ↔  gtgl15:gtgl15/deriv/dimension-count（维数计数）
[done] 检查 13 张卡，与既有语料撞名 5 处
[exit 0]

$ python <主控目录>/audit_locators.py out/05_ggl05 5 63
OK: all locators with eq numbers match their pages
[exit 0]
```

撞名 5 处均非错误：`isomonodromic deformation` 在 ggl24 的旧卡里译作「等单值形变」，与本包一致；其余四处是同一英文术语在不同篇目重复出现，按 BRIEF 的规定「译名以旧卡为准」，本包未另造新译名。

## 6 首轮自检的失败记录（保留，便于对照）

- `lint_cards.py` 首轮报 `errata E4 的影响卡片 - 不存在`（1 条错误）→ 把 E4 的该字段改成空。
- `verify_pages.py` 首轮报 2 条 FAIL（borel-halving 的两条自造 quote）→ 换成 p040、p041 的原文句。
- `audit_locators.py` 首轮报 1 条 mismatch：`C p.15 GW eq(2.25)` —— 他把 p.15 当成**本篇**第 15 页去找 `(2.25)`。改用 `C p.15 GW06 S 对偶交换 α 与 η；GW eq(2.25)` 分段后同时满足 lint 的 anchor 正则与 audit 的「同页」规则。
