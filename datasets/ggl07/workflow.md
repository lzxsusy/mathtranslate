# 第 07 篇 工作流程

## 实际顺序与每步产出

1. **读规格**：out/07_ggl07/TASK.md、XREF.md、BRIEF.md §9–§10、cards/SCHEMA.md、样板 out/03_ggl03（notes/卡/errata）与 tools/lint_cards.py、verify_pages.py、term_index.py、audit_locators.py 的源码。
   产出：一份内部 checklist——页码口径（PDF 页）、id 前缀 `ggl07/`、必填字段、四项质检命令、「影响卡片」会被当卡 id 校验等实现细节。
2. **读全文**：txt/07/p001–p064 顺序通读，遇公式记式号；同时记下每节一句话与可能的卡点。
   产出：骨架 28 条（notes §1）、主定理清单 18 条（notes §2）、待核公式 19 条、待核记号 3 处。
3. **建「式号→PDF 页」映射**：对每个式号在 64 个页面文本里搜 `(x.y)` 出现处，记下所有页码。
   产出：一张 90 余项的映射表（含 (2.1)→p5/p6/p12/p19 这类多页条目）。这是 audit_locators 能过的前提——locator 必须写「正文所在页」，不是式号第一次被引用的页。
4. **核公式（最耗时）**：写 external/crop_eq.py，用 `page.search_for("(x.y)")` 定位后 200dpi 裁图；对上下标可疑处再 400–450dpi zoom，写 external/span_check.py 按字符 size+origin y 判上标/下标。
   产出：19 式目视核对记录、3 处 span 测量数据、4 条 errata 的候选。
5. **建英文引文库**：按页把正文切成句，连字 ﬁ→fi、非 ASCII 字符替空格，筛 30–112 字符的纯 ASCII 完整句打印。
   产出：40 余条候选 quote（b8 所记），最后用 36 条，`verify_pages --strict` 一次通过。
6. **外部校正**：读库内 ggl08（0905.2720 的 TN 卡）、ggl22（0807.3720 的两张卡）、kw06（HK 商卡）、ggl12/ggl09 相关卡；抓 arXiv abs hep-th/9608085 摘要。
   产出：6 条外部来源（notes `### 外部来源` 表），并据此把 (2.1)(2.2) 判为「已核（约定差异）」而非笔误。
7. **写卡**：先写 1 张概念卡试 lint 摸清报错风格，再按「构造 → 拓扑 → 线丛 → 链接数 → 陈类 → 对偶 → M-theory」的顺序批量写；最后补 3 张推导卡（每步 locator 都回映射表核对）。
   产出：cards/concepts 9 张、cards/derivations 3 张。
8. **errata.tsv**：先写 4 条候选（E1–E4），位置写成「A p.N eq (x.y)（PDF 页 N，印刷页 N−1）」。
9. **notes.md**：题头 + §1 骨架 + §2 主定理 + §3 接口 + `## 核对与勘误`（外部来源表 / 五项清单 / 勘误）+ `## 4. 不懂` + §5 自检。
10. **terms.tsv（22 行）、excerpts.md（3 段）、trace.md（15 条）、workflow.md**。
11. **四项质检**：lint_cards → verify_pages → term_index → audit_locators，发现问题改数据不改工具，直到全绿。

## 最耗时 / 最易错

- **最耗时**：第 4 步公式核对。每式都要先定位、再渲染、再看图；上下标还要量 y 坐标。但它把 4 条 errata 里的 3 条从「疑似」变成「确认」，值得。
- **最易错 1：式号→页**。(2.10) 的矩映射式在 p010，而 p011 只是引用它；映射表里 2.10 有 [10,11] 两项，若抄成 p11 会被 audit_locators 打回。
- **最易错 2：txt 的上下标**。H² 与 H₂ 在 txt 里都是「H2」，肉眼不可分；必须靠裁图或 span 的 y 差（本例 4.3 pt）判断。第一版我把 p18 的正确句子误判成笔误，就是栽在这里。
- **最易错 3：errata 的字段语义**。BRIEF 说「影响卡片写 id 或 `-`」，但 lint 实现把任何非空值当卡 id 校验，`-` 会报错；要么留空，要么填真实卡 id（我选了后者，并让该卡确实与这条 errata 相关）。
- **最易错 4：quote 含公式**。公式在 txt 里断行、符号丢失，quote 一定对不上；只选正文完整句。

## 重做会怎么改

1. **先跑 lint 再写内容**：先放一张最小卡片跑 `--strict`，把 schema 的硬约束（summary ≤120 字、question 问号、corrections 与 errata 双向引用、影响卡片必须是真 id）一次摸清，避免最后返工。
2. **先建式号→页映射表，再动笔写 locator**：把映射表落成 external/eq_pages.tsv，写卡时查表而不是边写边搜。
3. **公式核对前置**：读完全文就先批量裁图（19 式一次跑完），把「已核」标记直接写进阅读笔记，避免写卡时二次翻页。
4. **errata 影响卡片一开始就填真 id**：不依赖「或 `-`」的宽松说法。
5. **notes 与卡片同源**：notes 的主定理清单直接从卡片 theorems 的 statement 抽，避免两处措辞不一致（这次是手写两遍，靠回读对齐）。
6. **excerpts 选段提前定**：读到方法段（p6 B 场、p45 指标定理、p52 Young 图）时就标记，省得回头重读。
