# workflow（第 26 篇）

## 1. 实际顺序与每步产出

| 步 | 动作 | 产出 | 备注 |
|---|---|---|---|
| 1 | 读 TASK.md、XREF.md、BRIEF.md（§9/§10）、cards/SCHEMA.md、lint_cards.py、verify_pages.py、audit_locators.py | 一张硬规则清单：id 正则、quote 12–120、pages ≤61、notes 外部来源表 ≥3 行、errata 9 列、corrections↔errata 对照 | 先读脚本再读论文，省返工 |
| 2 | 通读论文 p001–p061（`txt/26/`，PYTHONIOENCODING=utf-8 分页打印） | notes 的骨架表、主命题清单 S1–S12、可疑点清单 | 约 145 KB 文本；附录 A–F 只抓主线结论，作用量细节留 notes |
| 3 | 外部校正：下载 KW06（hep-th/0604151）、Gukov–Witten（hep-th/0612073）、Kapustin 0811.3264、Setter thesis 2013；pdftotext/pymupdf 抽文本，定位式号 | 6 条外部来源（KW06 eq 3.50–3.51；GW06 eq 2.2；0811 §6.1–6.2；Setter §6.4.4/§6.5.3.4；nLab；kw06 卡） | 外校文件全部放 `external/`，不进卡片/notes 的路径 |
| 4 | 判勘误：p.38 的 $t=0$、p.22 的 appendix 2 | errata E1、E2（均 high，fixed）；p.21 的 $V[-2]$ 与 §7.4 字母命名不判，记「不懂」 | E1 由 §6/§6.5 标题、p.43 结论、Setter thesis 三处支撑；E2 由附录结构与 thesis §A.3 支撑 |
| 5 | 写 13 张卡（9 概念 + 4 推导）：先用 Python 生成器落 JSON，再逐条核 quote | `cards/concepts/*.json` 9 张、`cards/derivations/*.json` 4 张 | related 全指向本包已有 id；D3 加 E1 corrections，C7 加 E2 corrections |
| 6 | 写 notes.md、terms.tsv、excerpts.md | notes（骨架/主命题/接口/核对与勘误/不懂/术语）、terms 29 行、excerpts 4 段（CJK 177/177/188/168） | notes 的「外部来源」表 6 行，「XREF 五项动作」5 行逐条回填 |
| 7 | 跑四项质检，按报错改 | lint 0 错、verify 0 问题、term 0 撞名、audit 0 mismatch | 见下方原始输出 |
| 8 | 写 trace.md、workflow.md | 14 条判断、6 条弯路；本文件 | 只写实际做过的判断，包括三次撤回的 errata |

## 2. 哪步最耗时 / 最易错

**最耗时：第 2 步通读 + 第 3 步外校定位。** 论文 61 页、附录 A–F 占 17 页，且公式抽取有噪声（p029 等页的控制字符、连字 ﬀﬁﬂ）。外校要逐条定位到式号/页码：KW06 的式(3.50)–(3.51)、GW06 的式(2.2)、Setter thesis 的 §6.4.4，都要先在 PDF 里搜到段落再抄页码；这一步比写卡更花时间。

**最易错：quote 的逐字性与页码。** `verify_pages.py` 的归一化只保留 a–z0–9，任何多字/少字（如 "the 3d theory" 少了 "this"）都会报「原文里搜不到」；`pages` 写错一页也会报「页码不符」。首轮 verify 抓出 2 条：C7 的 p24 quote 少了 "4d"、C5 的 p17 实际是 p16。改完后 53 条 A 来源全过。

**第二易错：外部来源的 pages 上限。** lint 的 `--max-pages 61` 对 B/C 来源也生效，所以 thesis p.79、nLab 不能写进卡片 `sources`；改为只把 KW06 p.35–36、GW06 p.5–6 放进卡片，thesis/nLab 放 notes 表。这个限制若不先读 lint 脚本，会在最后一轮才暴露。

## 3. 重做会怎么改

1. **先建 quote 表再写卡**：把要用的英文原句先放进一个 `(quote, page)` 表，用 verify_pages 的同一套 `norm()` 预跑，确认命中页，再写 JSON。这样可以把 quote 错误从「写卡后返工」提前到「写卡前一次通过」。
2. **外部文献先定「可引用页」**：读 lint 的 `max_pages` 后，先决定哪些外部来源能进卡片（页码 ≤61），哪些只能进 notes；不要等到写 sources 时才发现 p.79 越界。
3. **E1/E2 的判定模板化**：先列「内部证据」（标题、结论、摘要、前后节）与「外部证据」（作者后续、同主题综述），再按 BRIEF §9.2 查表；这次 E1 一开始想判 low，就是因为只数了「一处内部矛盾」，没有把标题与结论算作独立位置。
4. **§7.4 这类命名问题单独立「不懂」清单**：不急着写 errata；先把 3d/4d 对应、EM 对偶交换 D/N 的段落抄到 notes，确认没有第二处独立证据后再决定。这次撤回了两个候选 errata（§7.4 字母、p.21 $V[-2]$），撤得对。
5. **卡片生成器保留但删除**：`_gen_cards.py` 只用于批量落 JSON，交付前删掉，`cards/` 下只留最终 JSON。下次可以把它放在包外的临时目录，避免忘记删。

## 4. 自检原始输出

```text
$ python tools/lint_cards.py out/26_ggl26 --max-pages 61 --strict
[ok] 包级检查：核对节 + errata 2 条
[done] 卡 13 张（概念 9 / 推导 4），错误 0
exit=0

$ python tools/verify_pages.py out/26_ggl26 --strict
[done] 核对 53 条（跳过非 A 来源 2 条），问题 0 条
exit=0

$ python tools/term_index.py check out/26_ggl26/cards
[done] 检查 13 张卡，与既有语料撞名 0 处
exit=0

$ python audit_locators.py out/26_ggl26 26 61   # 实际用 TASK 指定的库外脚本路径
OK: all locators with eq numbers match their pages
exit=0
```

## 5. 交付清单

- `notes.md`：骨架（16 节/附录）、主命题 S1–S12、与 01/02/06/11/16/23/28/36 的接口、外部来源 6 条、勘误 E1/E2、XREF 五项动作、8 条「不懂」、术语与撞名处理。
- `cards/concepts/` 9 张；`cards/derivations/` 4 张；`rights=rewritten`，`status=dev`（lint 通过后由 draft 改）。
- `terms.tsv` 29 行；`excerpts.md` 4 段（[p.13]/[p.16]/[p.20]/[p.43]，CJK 177/177/188/168）。
- `errata.tsv` 2 条（E1 p.38 $t=0\to1$；E2 p.22 appendix $2\to B$）。
- `trace.md` 14 条、6 条弯路；`workflow.md` 本文件。
- 未运行 `build_train.py` / `thinking_card.py` / `package.py` / `gglq.py done`；未改 `pdf/`、`tools/`、`txt/`、其他 `out/`；外校 PDF/文本只在 `external/`。
