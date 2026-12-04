# 第 38 篇 · 工作流记录

## 实际顺序与产出

1. **读规则**（约 15 分钟）：TASK.md、XREF.md、BRIEF.md §9–§10、cards/SCHEMA.md，再读 `tools/lint_cards.py`、`tools/verify_pages.py`、`tools/term_index.py`、`audit_locators.py` 的源码。产出：心里的一张硬约束表（quote 12–120 字符、pages ≤32、notes 必须有「核对与勘误」+ ≥3 行外部来源表、errata 9 列、corrections.id 必须在 errata 里）。
2. **通读原文 32 页**（约 25 分钟）：txt/38/p001–p032 全部过一遍，边读边记节骨架、式号→页、可作 quote 的短句。产出：主命题清单草稿、式号页表（(2.4)→p9 … (6.3)→p26）。
3. **定位外部对照物**（约 30 分钟）：本库没有 KW06 全文 → 在发布仓 datasets 下找到 kw06.txt；核 §11.2 p.184/196、§3.5 p.36；再看 FW 译本 s02-duality.tex 的分数膜与 A_cc 段。产出：E1 与 (4.2) 两项判断的证据链。
4. **写 12 张卡**（约 40 分钟）：9 概念 + 3 推导，先概念后推导；每张卡先定「一句话 + 定义 + 3 条 key_points + 1–2 条公式 + 1 条带证明骨架的定理」，再补 pitfalls/related/sources。产出：`cards/concepts/*.json` 9 张、`cards/derivations/*.json` 3 张，status=draft。
5. **首轮自检**（约 10 分钟）：lint 报「缺 notes.md」，卡级 0 错；verify_pages 39 条 quote 0 问题。据此确认卡片结构无误，再写正文。
6. **写 notes/errata/terms/excerpts/trace**（约 40 分钟）：notes 按 ggl26 的版式（骨架表、主命题表、接口表、外部来源表、勘误、XREF 五项、不懂、术语）；errata 5 条；terms 22 行；excerpts 4 段（p.2、p.10、p.14、p.24）；trace 12 条。
7. **收尾自检**（约 15 分钟）：lint --strict、verify_pages --strict、term_index、audit_locators 四项全绿后，把 12 张卡 status 由 draft 改 dev，再复跑 lint。

## 最耗时 / 最易错

- **最耗时**：KW06 全文的定位与逐字核对（第 3 步）。BRIEF 以为本库有 txt/01，实际没有；最后在 datasets 的 `_audit` 临时目录里找到 63 万字节的 kw06.txt。没有它，E1 只能停在 medium。
- **最易错**：
  - quote 的逐字性：pdftotext 保留 ﬀ/ﬁ/ﬂ 连字，手打必错；要避开连字词或从 txt 原样复制。
  - 式号→页：audit_locators 要求 `(x.y)` 字面出现在 locator 写的页里，错一页就报错；必须先 grep 再写卡。
  - errata 的「影响卡片」列：填 `-` 会被 lint 当成卡 id 报错，必须留空。
  - 篇号映射：out/ 下没有 01/02/06…，XREF §3 才是权威，不能凭印象。
- **判断上的弯路**（详见 trace #4–#7）：KW06 全文位置、B 来源被 max-pages 挡、t 变换的假矛盾、E1 的置信度。

## 重做怎么改

1. 先写一个一次性脚本，把 32 页里所有 `(x.y)` 式号与所在页抽成表，写卡时直接查，省掉反复 grep。
2. KW06 的定位改成流程第一步：先确认外部对照物路径，再读原文；否则读到一半才发现要用的引文没有出处。
3. 卡片 sources 从一开始就只写 A（受 max_pages 限制），B/C 的核对信息直接进 notes 的「外部来源」表，减少返工。
4. errata 先按「影响卡片留空」写，最后再补卡 id；避免 lint 的 `-` 陷阱。
5. 若能访问 arXiv/期刊版，优先核 Astérisque 332 (2010) 与 v1 的差异；本次只核了 v1，已在「不懂」里注明。
