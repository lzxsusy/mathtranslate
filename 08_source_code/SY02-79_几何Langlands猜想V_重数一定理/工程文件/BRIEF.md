# SY02-79 工程简介（BRIEF）

> 状态：v1.1「精读加注本」已完成，2026-12-14；成品 76 页，资料卡 19 张（`datasets/glc5`）。

## 一、原文表

| 项 | 内容 |
|---|---|
| 原题 | arXiv:2409.09856 |
| 作者 | Dennis Gaitsgory, Sam Raskin |
| 规模 | 62 页 |
| 底本 | 本地包 `../GL_证明主线_2026-12/pdf/2409.09856.pdf`；LaTeX 源 `源码/original.tex` |
| 结构 | 见下表；按 `\section` 切分，共 11 块 |

## 二、施工方式

1. 原文整节在 `工程文件/work/source_sections/chNN.tex`；译文写 `源码/chunks/chNN.tex`。
2. 保留全部公式、`\label`、定理环境与编号；只译文字，不重排数学。
3. 术语以 `工程文件/work/glossary.tsv` 为唯一裁决；新术语先入 `definitions.tsv`。
4. 译注用 `\zhnote{...}`，带 `[来源：…]` 或 `[译者按（无外部依据）…]`。
5. 每块完成后在 `工程文件/work/reports/` 写 5 行报告。

## 三、分块表

| 块 | 节标题 | 源行数 | 目标文件 | 状态 |
|---|---|---|---:|---|
| ch00 | front | 47 行 | `源码/chunks/ch00.tex` | 已完成（v1.1） |
| ch01 | Introduction | 774 行 | `源码/chunks/ch01.tex` | 已完成（v1.1） |
| ch02 | Summary of the preceding results | 172 行 | `源码/chunks/ch02.tex` | 已完成（v1.1） |
| ch03 | Reduction to the case when \texorpdfstring{$G$ | 804 行 | `源码/chunks/ch03.tex` | 已完成（v1.1） |
| ch04 | Low genus cases | 95 行 | `源码/chunks/ch04.tex` | 已完成（v1.1） |
| ch05 | Calculation of the fundamental group | 374 行 | `源码/chunks/ch05.tex` | 已完成（v1.1） |
| ch06 | The core of the proof | 497 行 | `源码/chunks/ch06.tex` | 已完成（v1.1） |
| ch07 | The vacuum Poincar\'e object | 265 行 | `源码/chunks/ch07.tex` | 已完成（v1.1） |
| ch08 | Geometry of \texorpdfstring{$\Bun_G$ | 453 行 | `源码/chunks/ch08.tex` | 已完成（v1.1） |
| ch09 | 2-Fourier-Mukai transform of the automorphic category | 1668 行 | `源码/chunks/ch09.tex` | 已完成（v1.1） |
| ch10 | Review of (semi-)stability for \texorpdfstring{$G$ | 959 行 | `源码/chunks/ch10.tex` | 已完成（v1.1） |

## 四、完稿对账

- 原文 62 页；译文页数以编译为准。
- 定理类条目数量应与原文同量级（0.6–1.6 倍）。
- 参考文献照排，不译缩写。
- 交付：`源码/main.tex` 可编译、`成品/` PDF、`资料卡/`、`03_translations_meta/SY02-79/投稿信息.md`。

## 五、已知坑

- 源文件是整篇 `amsart`，导言区宏很多；不要改动 `preamble.tex` 的数学宏。
- `\section` 标题含 `\texorpdfstring` 时，切分标题只作目录用，正文标题保留原命令。
- 公式编号、定理编号必须与原文一致；不要依赖自动编号。
