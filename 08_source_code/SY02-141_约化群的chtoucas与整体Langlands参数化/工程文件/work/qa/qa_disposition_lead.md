# 独立语义 QA 与 Lead 处置（2026-12-26）

四组独立语义 QA（max 档子代理，逐段对照，不是抽样）：`qa_ch01_ch02.md`、`qa_ch03_ch04.md`、`qa_ch05_ch06.md`、`qa_ch07_ch08.md`。

| 组 | 块 | S（数学错误） | G（明显误译/术语） | A（可选） |
|---|---|---|---|---|
| qa141-a | ch01–ch02 | 0 | 0 | 11（另存疑 2 项） |
| qa141-b | ch03–ch04 | 0 | 0 | 8（含存疑 2） |
| qa141-c | ch05–ch06 | 0 | **1** | 4 |
| qa141-d | ch07–ch08 | 0 | 0 | 7 |
| **合计** | ch01–ch08 | **0** | **1** | **30** |

## Lead 对 G 的处置（已回改并复验）

- **G1（ch06.tex 原第 159 行；源 ch06 243–244 行；PDF p30）**：`espace caractéristique` 被译成「特征空间」，违反术语冻结。已改为「广义特征空间，或说 “espace caractéristique”」，与 ch01 第 35 行和 `glossary.tsv` 一致。回改后重编译通过（0 error / 0 Overfull / 0 Underfull / 0 missing）；mech_check 仍 OK。

## 采纳的 A 级润色（不改数学）

- ch05：`évidente`「自然的」→「显然的」；
- ch05：`$\mc O_E$-光滑子层` → 「光滑 $\mc O_E$-子层」；
- ch06：「它等于乘以标量……的乘法」→「它就是乘以标量……的乘法」。

## 未改的 A 级（留档，不阻断）

其余 A 级（约 27 条）为可选措辞/标点/语序建议，不影响数学内容、量词、假设、编号、引用、术语冻结；记在各 QA 报告中，后班可在续译时一并做统一润色，不冒称已改。

## 装配前已做的排版回改（不是 QA 发现）

为消掉 3 条 Underfull hbox，Lead 改了三处中文措辞（不改任何数学）：ch04「用与论证 B) 类似的论证，但此次涉及」→「采用与上面论证 B) 时类似的论证，只不过此次涉及的是」；ch08「包括分裂群）而言」→「其中也包括分裂群）来说」及「第二部分涉及 Galois 群的作用」→「第二部分则讨论 Galois 群的作用如何介入」。改后 xelatex 三遍 0 Underfull。另：main.tex 把 abstract 移到 `\maketitle` 之前（amsart 要求），消除 amsart 的 abstract 位置 warning；导读加了一句「阶段稿里指向未译正文的引用会显示成 ??」。`\tolerance`/`\emergencystretch` 保持 5000/3em（曾试 9000/6em 无效，已恢复，未改阈值）。
