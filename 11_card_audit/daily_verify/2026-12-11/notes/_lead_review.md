# Lead 复核与对子代理结论的调整

本文件记录最终 `records.jsonl` 与四份 `agent-*.md` 的差异，便于复盘。

- **13 grassmann/concept/torsion-freeness-criterion**：agent-c 报 `pages_zh 138 → 139`，理由是「中译 = 英文 PDF − 15」。**不采纳**：grassmann ch8 的 `pages_en − pages_zh = 16`，同章 `continuously-globally-generated` 为 143/159，卡 138/154 与之一致；且 `pitfall[0]` 写引理 2.9 证明在 p.139（命题在 138、证明续到 139），不矛盾。最终 verdict = pass，anchor/中译页列为不可核。
- **3 sy02124/derivation/proof-barr-beck-lurie**：agent-a 报 `sources[0].section`「3.1 一般设定」≠ 中译「一般框架」。**不采纳为 issue**：§3.1 本身存在，只是中译标签不同，不构成 B2「节号不存在」。保留 steps[4] 的内部一致性 issue。
- **6 whittaker/concept/prelim-shv-functor**：agent-b 报两条（pages [12]→[13] 与 anchor :156→:153）。保留 pages issue；anchor 行号偏差 3 行、且 :126 指向节标题属仓内 `@card` 标记惯例，**未单列 issue**。
- **16 sy02-31/concept/constructible-vs-coherent**：agent-d 定 minor，**升为 major**：`definition.text` 的等变群写成 G，而一手源是参数中心化子的分量群；这是定义层的对象错，形式化会直接写错等变群类型。
- **19 grassmann/concept/geometric-satake-correspondence**：agent-d 因本地无 Clay 14 第 5 章判 unverifiable。lead 另取 arXiv:0811.1730v2（Kamnitzer，即该章作者版），Theorem 2.1 三条同构与交换图逐条一致，故 **verdict = pass**；书页 93 与 `anchor ch05.tex:92` 仍列不可核。
- **20 leanstmt/witten2015-s09**：agent-d 按 `n_sources=0` 判 unverifiable，但顶层 `source` 指向明确，lead 用 arXiv:1506.04293v3 核到公式在 §2.6.1 印刷 p.11，卡记 §2.6.2，故 **verdict = issue（minor，source.section）**。

另：agent-a 的 sy02124 section 名问题、agent-c 的 grassmann 页码问题均在最终记录中被剔除；其余 issue 的 `card_says`/`quote` 已由 lead 逐条用 `check_daily.py` 与 `grep -F` 复核。
