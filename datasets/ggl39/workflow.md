# 39 实际工作流

> 目标：把 arXiv:0706.0322v1 做成一个可交付的文献卡片包（notes + 9 概念卡 + 3 推导卡 + terms/excerpts/errata/trace）。
> 库根 `ggl_文献库`，PDF 页 = 印刷页，全文 47 页。

1. **读规矩**（约 10 分钟）
   - 读 `out/39_ggl39/TASK.md`、`XREF.md`、`BRIEF.md` §9（外部校正与勘误）、§10（训练数据）、`cards/SCHEMA.md`。
   - 读 `tools/lint_cards.py`、`tools/verify_pages.py`、`audit_locators.py`（库外的页码校验脚本）、`tools/term_index.py` 的源码，把硬规则抄成清单（summary ≤120、quote 12–120、anchor 正则、proof 三态、errata 9 列等）。
   - 读已发布包 `datasets/ggl37`（概念卡 + 推导卡各一张）当格式模板。

2. **通读全文**（约 1.5 小时）
   - `txt/39/p001.txt … p047.txt` 按节读：目录 → §2 概述（定理 2.1–2.8）→ §4 圈空间 → §5 局部化（核心）→ §6 Steinberg → §7 参数空间 → §8 附录 → 参考文献。
   - 边读边把「定义、定理陈述、证明形状」记进临时清单，同时记下每个陈述所在的 PDF 页（本篇页眉 = 印刷页，无偏移）。

3. **外部校正**（约 40 分钟）
   - arXiv API 按作者/题目检索后续论文：命中 1002.3636（*Loop Spaces and Connections*）与 0904.1247（*The Character Theory of a Complex Group*），取摘要原文。
   - 取 nLab `derived loop space` 条目正文作第三方旁证。
   - 核任务提示里的 BG02 / FG 两个 arXiv 号（math/9912097 = Braverman–Gaitsgory；math/0508382 = Frenkel–Gaitsgory）。
   - 结论：本篇的 periodic 限制被 1002.3636 摘要明确承认并补完——这是本包最重要的一条外部校正，写进 notes 与两张卡。

4. **库内交叉**（约 20 分钟）
   - 读 `_term_index.json` 与 `datasets/` 的 `ggl29/ggl35/ggl37/ggl41` 旧卡，定译名、查撞名；撞了 4 个别名，改标题加限定词。
   - 对照 BRIEF §7 的已完成清单，写「与 01/02/06/11/16/23/28/36 的接口」八条。

5. **写卡**（约 1 小时）
   - 用一次性 Python 生成器（`_gen39.py`）把 12 张卡建成 dict 再 dump JSON：9 概念（导出圈空间、Hochschild 空间、S¹-局部化、周期化、Koszul/Rees、Steinberg=圈空间、Steinberg→HC 双模、Langlands 参数空间、Vogan 对偶）+ 3 推导（局部化五步、Steinberg 四步、Steinberg 周期局部化五步）。
   - 每条 A 类引文都从 txt 里逐字摘、控制长度、确保不跨页；proof 状态按「有话可跟 / 只有思路 / 纯陈述」分三档，sketch/gap 一律写 gap_note。

6. **写笔记与附件**（约 40 分钟）
   - `notes.md`：书目、骨架表（30 行）、主定理表（36 行）、八条接口、核对与勘误（外部来源 5 行 + 勘误 3 条）、不懂 6 条。
   - `errata.tsv`：E1（Obs 3.1→3.2，medium）、E2（[Be] 重号，low）、E3（Tabauda/期刊名，medium）。
   - `terms.tsv` 27 行、`excerpts.md` 3 段精译（p.21 / p.29 / p.31）。

7. **自检与修**（约 30 分钟）
   - `verify_pages.py`：38 条 A 类引文全部落在声明页，0 问题。
   - `lint_cards.py --max-pages 47 --strict`：首轮只报「缺 notes.md」（顺序问题），补上 notes 后 0 错。
   - `audit_locators.py out/39_ggl39 39 47`：locator 全部是 `A p.N §x.y` 形式，0 问题。
   - `term_index.py check`：撞名逐条判断，译名以旧卡为准，用限定词区分。
   - 最后把卡片 `status` 从 draft 改 dev。

8. **没做的事**（有意为之）
   - 没有下载任何 PDF 到 `external/`（BRIEF §9.5 允许，但网页文本已够）。
   - 没有改 `pdf/`、`txt/`、`tools/`、其它 `out/`；没有跑 `build_train`/`thinking_card`/`package.py`/`gglq.py done`；没有 git 操作。
