# SY02-123 几何 Langlands 导论（Raskin, Yale Math 7450, Fall 2025）

## 一句话

Sam Raskin 在耶鲁 2025 年秋的课程讲义：从 Gauss 和与类域论讲到曲线、几何类域论、Hecke 特征层与 Lang 同源，最后走到几何 Langlands 猜想的完整陈述。全书 25 讲，74 页。

## 进度（2026-12-06 首夜）

| 项 | 值 |
|---|---|
| 底本 | `source/main.pdf`，74 页，sha256 `a2e06af9…fde08`（L4 禁入，不入库） |
| 已译 | **§1–§8（底本 p1–p24）**，4/13 块 |
| 成品 | `成品/SY02-123_几何Langlands导论_首夜稿v0.1.pdf`，27 页，sha256 `2d2369fe3fcb8ad7…` |
| 编译 | xelatex 三遍：0 error / 0 Overfull / 0 Missing character（仅 Fandol 无 sc 字形的无害警告） |
| 质检 | `translate_kit.py gate` 通过；`check` 通过（限已译 p001–p024：原文 85 / 译文 77 个定理级标记） |
| 编号 | 定理 1–9、命题 1–4、定义 1–13、注 1–18、例 1–21、断言 1–6（另 1 条无编号）、推论 1–3、引理 1–2、练习 1–2；式 (1)–(16) |

## 目录结构

```
SY02-123_几何Langlands导论（Raskin Yale 2025）/
├── source/main.pdf              底本（不入库）
├── 源码/main.tex                主控（手工标题页 + 目录 + 拼块）
├── 源码/chunks/ch01–ch04.tex    逐块译文
├── 工程文件/work/               fulltext、pages/p001–p074、契约、术语、定义、疑点
├── 工程文件/tools/              拼装与收尾脚本
├── 成品/                        首夜稿 PDF
├── 资料卡/                      待补（全译后）
└── HANDOFF.md                   下一夜从哪继续
```

## 体例

- 原文按 25 次课程记录分节，标题带日期与记录者（Scribe），译文照排。
- 原文各类条目**各自连续编号**（Theorem 1…17、Definition 1…35 等），译文照此，不改成 `12.3` 式的节内编号。
- 原文的「Claim」在各讲重新从 1 起，译文按全书连续（p14 处已加译注说明）。
- 译注统一 `\zhnote{}`，必带 `[来源：原文 §x pNN]`。
- 原文两幅手绘示意图（p65、p67 附近）不裁图，改文字重述 + 译注，全译到该块时执行。
