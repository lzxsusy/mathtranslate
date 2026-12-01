# 工程简况（BRIEF）

## 底本

- 作者：Andrew Neitzke
- 题名：*Moduli of Higgs Bundles*
- 性质：得克萨斯大学奥斯汀分校 2016 年春季课程笔记，作者自标 "Preliminary and incomplete draft"
- 体量：125 页；7 章；239 条编号陈述；正文约 25.4 万字符
- 底本文件：`工程文件/work/source.pdf`（1,052,475 B，pdfTeX 生成，有文字层）
- 底本版本：构建标记 `ae661c9`，creationDate 2021-11-28
- 最新版地址：https://gauss.math.yale.edu/~an592/exports/higgs-bundles.pdf ；源仓库 github.com/neitzke/higgs-bundles

## 章节与页映射（PDF 页码 = 印刷页码）

| 章 | 标题 | 页 | 编号陈述 |
|---|---|---|---|
| §1 | Introductory motivation | p9 | 无 |
| §2 | Local symplectic, complex and Kähler geometry | p10–25 | 2.1–2.56 |
| §3 | Hyperkähler manifolds | p26–62 | 3.1–3.52 |
| §4 | Transition to infinite dimensions | p63–70 | 4.1–4.27 |
| §5 | Moduli of bundles | p71–90 | 5.1–5.37 |
| §6 | Higgs bundles | p91–109 | 6.1–6.40 |
| §7 | Metric formulas | p110–123 | 7.1–7.27 |
| — | References | p123–125 | — |

类型分布：定义 88、命题 65、例 49、定理 20、引理 10、推论 7（合计 239；其中命题 5.6、5.7、6.38 原文无括注标题）。另有独立的习题计数器 120 道（Exercise X.Y，不译，仅在条款索引附录列出）。

## 分块（13 块，见 `work/_chunkmap.tsv`）

| 块 | 页 | 陈述 | 节 |
|---|---|---|---|
| ch01 | 9–16 | 20（2.1–2.20） | §1 与 §2.1–2.5 |
| ch02 | 17–25 | 34（2.21–2.54） | §2.6–2.10 |
| ch03 | 26–37 | 19（2.55–3.17） | §3.1–3.2 |
| ch04 | 38–47 | 20（3.18–3.37） | §3.3–3.6 |
| ch05 | 48–55 | 4（3.38–3.41） | §3.7–3.8 |
| ch06 | 56–62 | 10（3.42–3.51） | §3.9–3.10 |
| ch07 | 63–70 | 26（3.52–4.25） | §4.1–4.6 |
| ch08 | 71–79 | 18（4.26–5.16） | §5.1–5.3 |
| ch09 | 80–91 | 21（5.17–5.37） | §5.4–5.8 |
| ch10 | 92–99 | 13（6.1–6.13） | §6.1–6.4 |
| ch11 | 100–107 | 20（6.14–6.33） | §6.5–6.9 |
| ch12 | 108–116 | 14（6.34–7.7） | §6.10–6.13 与 §7.1–7.4 |
| ch13 | 117–125 | 20（7.8–7.27） | §7.5–7.7 与参考文献 |

## 译本

- 结构：`源码/main.tex`（ctexart，UTF8，fandol）+ `源码/preamble.tex` + `源码/chunks/chNN.tex`
- 语体：照译，不补写、不改写；原文的 `[...]`、`??`、证明省略一律保留并加译注
- 译注：每块 ≤3 条，橙色方框，须带 `[来源：原文 pNNN]`
- 目标：xelatex 三遍，0 error / 0 Overfull / 0 Missing character

## 状态

- 2026-12-01：建工程、prep 完成、分块方案定稿（13 块）、术语表与译写规范落盘、译稿骨架编译通过
- 2026-12-01：13 块全部译完（239 条编号陈述一条不缺）、40 条译注、编译 116 页 0 error / 0 Overfull / 0 Missing character、check 与 gate 通过、资料卡六件齐
- 状态：**已交付 v1.0（2026-12-01）**，116 页
