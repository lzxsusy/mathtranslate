# 本篇实际工作流（ggl44 · Frenkel–Langlands–Ngô）

## 1. 顺序与每步产出

| # | 步骤 | 具体做法 | 产出 |
|---|---|---|---|
| 1 | 读任务书与约定 | 读 `out/44_ggl44/TASK.md`、`XREF.md`、`BRIEF.md` §9/§10、`cards/SCHEMA.md`，并读 `tools/lint_cards.py`、`tools/verify_pages.py`、`tools/term_index.py` 以及库外提供的 `audit_locators.py` 的源码 | 一份「校验规则清单」（summary 计汉字、quote 12–120、norm 只留 `[a-z0-9]`、anchor 需 `p.N`+`(x.y)`、errata 9 字段…） |
| 2 | 通读底本 | 逐页读 `txt/44/p001–p054.txt`，同时用脚本扫每页出现的 `(x.y)` 式号，建立「式号→页」表 | 骨架（节→页→一句话）与主定理清单的草稿 |
| 3 | 勘察既有卡 | 列 `datasets/*/cards`，重点读同篇的 `datasets/sy02-32`（24 概念 + 3 推导）与 hav04、be19、lbook04、ggl42、bdh、ngo08、fw07 | 决定「本包不复造 sy02-32 的 24 张」，只立 8 概念 + 4 推导；确定译名 | 
| 4 | 引文收割 | 写 `_build/harvest.py`：按 norm 子串在 txt 里定位，再切原文，生成 `_build/quotes_raw.json`（键 c1a…d4e） | 36 条逐字法语引文（含抽取式重音与连字），页号与引文位置自检 |
| 5 | 外部校正 | 查 arXiv abs 页、AMS review 转贴、Ngô 简历、[FN] arXiv:1004.5323、库内 sy02-32 等 | notes.md §4 的 6 行外部来源表 + E1/E2/E3 三条勘误 |
| 6 | 写卡 | 先写 JSON（quote 用 `@key` 占位），跑 `_build/repair_quotes.py` 注入并校验 pages，再 `json.dumps` 规范化 | `cards/concepts/*.json` 8 张、`cards/derivations/*.json` 4 张 |
| 7 | 术语与精译 | 从骨架里抽 25 条术语（英文/法语原形 → 定名 → 首见页）；4 段精译（p.3、p.25、p.38、p.46） | `terms.tsv`、`excerpts.md` |
| 8 | 勘误落盘 | 三条勘误逐条写「原写法/订正/依据1/依据2/置信度/影响卡片/状态」，用脚本生成保证 tab 数 | `errata.tsv`、`notes.md` 的 ### 勘误 与「未列为勘误的疑点」 |
| 9 | 四项质检 | `lint_cards.py --max-pages 54 --strict`、`verify_pages.py --strict`、`term_index.py check`、`audit_locators.py out/44_ggl44 44 54` | 全过：lint 0 error、verify 0 问题、撞名 0、audit OK |
| 10 | 收尾 | 删 `_build/` 临时目录，回执卡数/检查结果/errata/来源/trace | 本文件、`trace.md`、`notes.md` |

## 2. 最耗时 / 最易错

- **最耗时**：第 2 步通读 + 第 4 步引文收割。54 页法语，且式号密集；引文要逐字（抽取式重音 `d´edi´e`、连字 `ﬁ`、换行连字符 `dif- ﬁcult´e`），任何手抄都会在 `verify_pages` 的 norm 下失配。
- **最易错**：
  1. **anchors 的式号与该页不符**——`audit_locators.py` 不会告诉你「应该是哪一页」，只会报 mismatch；必须先建式号→页表（第 2 步）再写 anchor。
  2. **Prop/Lemme 编号不带括号**（`Lemme 3.26`、`Proposition 5.6`），写成 `eq (3.26)` 会被 audit 判错，只能写 `A p.34` 或引真正带括号的式子。
  3. **errata.tsv 的 tab 数**：9 列，`影响卡片` 留空也要占一格；手写极易错位，脚本生成最稳。
  4. **summary ≤120 汉字**（去掉 `$...$` 与空白后计）——公式多的卡容易超限。
  5. **撞名**：`θ_v`、`Bun_G`、`z-扩张`、`Poisson 求和` 四个词形与既有卡完全同形，必须先查 `_term_index.json` 的既有译名再起标题。

## 3. 重做怎么改

- **换底本页数/版本**：只需改 `_build/harvest.py` 的页号表与 `quotes_raw.json`，重跑 `repair_quotes.py`，再跑四项质检；卡片正文里的页号集中在 `sources[].pages` 与 `steps[].locator`，可用脚本统一替换。
- **补卡**：从 notes.md 的骨架表里挑还没成卡的一节，按「定义 → key_points → formulas → theorems（proof.status 要么 complete 带两步，要么 sketch/gap 带 gap_note）→ pitfalls」的顺序写，sources 至少 2 条（正文页 + 交叉核对页）。
- **改勘误**：动 `errata.tsv` 必须同步 `notes.md` 的 ### 勘误；若卡片按订正写，还要在卡里加 `corrections: [{id: "E1", ...}]` 并把 `errata.tsv` 的「影响卡片」填上该卡 id（lint 会双向核对）。
- **验证引文**：`python tools/verify_pages.py out/44_ggl44 --strict`；单独核查一条时可用 `_build/harvest.py` 的 `norm()` 函数对照 `txt/44/pNNN.txt`。
- **临时物**：`_build/` 只是工作目录，交付前删掉；不要把它或任何本机路径写进卡片。

## 4. 环境备注（影响工作方式）

本次会话没有 `read`/`edit` 原生工具（调用报 unknown tool），但有 `write`（UTF-8 精确）与 `ops_inspect_local_file`/`ops_bash`。因此读文件走 `ops_inspect_local_file`、写文件走 `write`、校验与生成走 `ops_bash` 调 Python；所有脚本都放在 `out/44_ggl44/_build/`，避免污染 `tools/`。
