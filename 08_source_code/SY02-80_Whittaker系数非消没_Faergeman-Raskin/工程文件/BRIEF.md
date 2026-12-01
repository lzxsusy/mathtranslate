# SY02-80 工程简介（BRIEF）

## 一、原文表

| 项 | 内容 |
|---|---|
| 原题 | arXiv:2207.02955 |
| 作者 | Joakim F\ae{}rgeman, Sam Raskin |
| 规模 | 64 页 |
| 底本 | 本地包 `../GL_证明主线_2026-12/pdf/2207.02955.pdf`；LaTeX 源 `源码/original.tex` |
| 结构 | 见下表；按 `\section` 切分，共 13 块 |

## 二、施工方式

1. 原文整节在 `工程文件/work/source_sections/chNN.tex`；译文写 `源码/chunks/chNN.tex`。
2. 保留全部公式、`\label`、定理环境与编号；只译文字，不重排数学。
3. 术语以 `工程文件/work/glossary.tsv` 为唯一裁决；新术语先入 `definitions.tsv`。
4. 译注用 `\zhnote{...}`，带 `[来源：…]` 或 `[译者按（无外部依据）…]`。
5. 每块完成后在 `工程文件/work/reports/` 写 5 行报告。

## 三、分块表

| 块 | 节标题 | 源行数 | 目标文件 | 状态 |
|---|---|---|---:|---|
| ch00 | front | 57 行 | `源码/chunks/ch00.tex` | 待译 |
| ch01 | Introduction | 1093 行 | `源码/chunks/ch01.tex` | 待译 |
| ch02 | Notation | 627 行 | `源码/chunks/ch02.tex` | 待译 |
| ch03 | Irregular singular support in finite dimensions | 495 行 | `源码/chunks/ch03.tex` | 待译 |
| ch04 | Irregular singular support on $\Bun_G$ | 301 行 | `源码/chunks/ch04.tex` | 待译 |
| ch05 | Background on coefficient functors | 378 行 | `源码/chunks/ch05.tex` | 待译 |
| ch06 | The index formula | 325 行 | `源码/chunks/ch06.tex` | 待译 |
| ch07 | Exactness of tempered Hecke functors | 560 行 | `源码/chunks/ch07.tex` | 待译 |
| ch08 | Whittaker coefficients of nilpotent sheaves | 516 行 | `源码/chunks/ch08.tex` | 待译 |
| ch09 | Regular nilpotent singular support and Hecke functors | 394 行 | `源码/chunks/ch09.tex` | 待译 |
| ch10 | Conservativeness of Whittaker coefficients | 452 行 | `源码/chunks/ch10.tex` | 待译 |
| ch11 | The structure of Hecke eigensheaves | 722 行 | `源码/chunks/ch11.tex` | 待译 |
| ch12 | Existence of Hecke eigensheaves via localization | 387 行 | `源码/chunks/ch12.tex` | 待译 |

## 四、完稿对账

- 原文 64 页；译文页数以编译为准。
- 定理类条目数量应与原文同量级（0.6–1.6 倍）。
- 参考文献照排，不译缩写。
- 交付：`源码/main.tex` 可编译、`成品/` PDF、`资料卡/`、`03_translations_meta/SY02-80/投稿信息.md`。

## 五、已知坑

- 源文件是整篇 `amsart`，导言区宏很多；不要改动 `preamble.tex` 的数学宏。
- `\section` 标题含 `\texorpdfstring` 时，切分标题只作目录用，正文标题保留原命令。
- 公式编号、定理编号必须与原文一致；不要依赖自动编号。
