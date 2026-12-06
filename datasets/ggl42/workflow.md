# 42 · 工作流复盘

## 实际顺序与每步产出

1. **读任务与规范**（约 6 分钟）。读 `TASK.md`、`XREF.md`、`BRIEF.md` §9–§10、`cards/SCHEMA.md`，并逐行读 `tools/lint_cards.py`、`tools/verify_pages.py`、`tools/term_index.py`、`audit_locators.py`（在库外一层）。产出：一张规则清单（id 正则、quote 12–120 字符、anchor 以 `A p.N` 开头、notes 的核对节必须有 ≥3 数据行、errata 9 列与 high 需依据2、locator 里式号与页号必须自洽）。
2. **通读 txt/42**（约 25 分钟）。先粗读 p001–p036 记骨架，再对 §1–§5 的定理页做逐字摘录（p3、p4、p8、p10、p12、p13、p15、p19、p20、p25、p28、p30、p31、p35），把可作 quote 的英文串按页存成清单。产出：骨架表、主定理清单、quote 候选池。
3. **版本 diff**（约 15 分钟）。curl 取 v1–v4 源包 → 发现是 gzip 单文件 → `gzip.decompress` 解到 `external/v{1..4}/main.tex` → diff。产出：版本差异结论（v4 大改写，新增 Setting 1.1 / [GR2] 归因 / Thm 5.9–5.10），写进 notes。
4. **外部取证**（约 12 分钟）。取 nLab 三页（derived loop space、Hochschild homology、dualizable object）、作者前文 arXiv:1002.3636 源、arXiv abs 页与两篇 [BN10b] 的标题页；再 grep 库内 39/40/41 的卡片与 terms 做中文定名对照。产出：6 条外部来源表 + 译名依据。
5. **定勘误**（约 10 分钟）。把四处候选（Γg、τ(f,s)、[BN10b] 重复、Corollarys）逐一回到四版 TeX 源确认是作者笔误而非抽取错误；把 `B/B ≃ eG/G` 判为 OCR 噪声并撤销。产出：errata.tsv 4 条（1 条 high、3 条 medium）。
6. **写卡**（约 35 分钟）。用生成脚本一次产出 9 张概念卡 + 4 张推导卡（JSON 用 Python `json.dump` 保证单反斜杠 LaTeX）。产出：13 个 JSON。
7. **写 notes / terms / excerpts**（约 30 分钟）。notes 按 41 号包的六段结构；terms 34 行；excerpts 3 段并逐段数字数（157/208/166 汉字）。产出：三份文本。
8. **四检与修**（约 20 分钟）。lint → 5 处 quote 超长 → 截短重生成 → verify_pages 1 处引文漏 "an" → 改 → 全过；audit_locators 一次过；term_index 报 2 处英文撞名（非阻塞）。产出：四检结果与 trace.md / workflow.md。

## 最耗时

写卡（35 分钟）与通读摘录（25 分钟）。前者耗在「每条 sources 的 quote 必须是逐字原文且 12–120 字符」——抄长句容易超限、截短又怕破坏逐字性，只能反复 lint。后者耗在本文公式与交换图极多，而 txt 抽取把图排成乱码（p.12、p.20、p.31 的图尤其严重），必须靠上下文重建定理内容。

## 最易错

1. **quote 与页码的匹配**：verify_pages 只核 `text=A` 的来源，且做「小写 + 只留字母数字」的归一化，连字（ﬁ、ﬀ）会被展开。所以抄 quote 时必须照 txt 原样（含 "diﬀerential" 这类连字），不能顺手改成 ASCII。
2. **anchor 前缀**：lint 要求 anchor 以 `A p.N` 开头，写成 "p.13, Definition" 直接失败。
3. **errata 的 high 门槛**：high 必须填依据2，且依据2要是独立出处；只有同稿互证时只能给 medium。
4. **locator 的式号**：audit_locators 会把 `p.N` 与 `(x.y)` 配对核对，写一个该页没有的式号就报错；本文式号少，最稳的写法是「A p.N，Prop X.Y 的证明」。
5. **notes 的外部来源表**：lint 只数表格行数，表头与分隔行也算，所以「3 条数据行」其实要 5 行表格才稳；我写了 6 条数据行。

## 如果重做，怎么改

- 先跑一遍 `lint_cards.py` 的空包，确认包级规则（notes 节名、errata 列数）再动笔，能省一轮返工。
- quote 候选池在通读阶段就按「≤120 字符」截好并标注页号，写卡时直接取，避免第 8 步集中返工。
- 版本 diff 放在通读之前：知道 v4 是大改写后，读正文时就会留意「哪些句子是 v4 新增」，勘误判定也更有把握（E4 就是这样定位的）。
- 中文定名先查库内 terms 再定，别按直觉译（「循环空间」这次就白改了一轮）。
- 卡片生成脚本保留到四检全过再删；本次脚本 `_gen_cards.py` 在交付前删除，只留 JSON。
- 若时间充裕，应把 §5.2 的 Prop 5.4–5.6 证明逐行读一遍再写 `volume-forms-and-integration` 卡；本次只读到 Prop 5.5 的证明开头，卡里的 proof 标了 sketch。
