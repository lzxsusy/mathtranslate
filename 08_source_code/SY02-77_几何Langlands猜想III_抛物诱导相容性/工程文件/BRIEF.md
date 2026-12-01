# SY02-77 工程简介（BRIEF）

## 一、原文表

| 项 | 内容 |
|---|---|
| 原题 | arXiv:2409.07051 |
| 作者 | Justin Campbell, Lin Chen, Dennis Gaitsgory, Sam Raskin |
| 规模 | 330 页 |
| 底本 | 本地包 `../GL_证明主线_2026-12/pdf/2409.07051.pdf`；LaTeX 源 `源码/original.tex` |
| 结构 | 见下表；按 `\section` 切分，共 26 块 |

## 二、施工方式

1. 原文整节在 `工程文件/work/source_sections/chNN.tex`；译文写 `源码/chunks/chNN.tex`。
2. 保留全部公式、`\label`、定理环境与编号；只译文字，不重排数学。
3. 术语以 `工程文件/work/glossary.tsv` 为唯一裁决；新术语先入 `definitions.tsv`。
4. 译注用 `\zhnote{...}`，带 `[来源：…]` 或 `[译者按（无外部依据）…]`。
5. 每块完成后在 `工程文件/work/reports/` 写 5 行报告。

## 三、分块表

| 块 | 节标题 | 源行数 | 目标文件 | 状态 |
|---|---|---|---:|---|
| ch00 | front | 39 行 | `源码/chunks/ch00.tex` | 待译 |
| ch01 | Introduction | 971 行 | `源码/chunks/ch01.tex` | 待译 |
| ch02 | The local semi-infinite category | 1420 行 | `源码/chunks/ch02.tex` | 待译 |
| ch03 | Spectral semi-infinite category/ies | 994 行 | `源码/chunks/ch03.tex` | 待译 |
| ch04 | Jacquet and Wakimoto functors for Kac-Moody modules | 1462 行 | `源码/chunks/ch04.tex` | 待译 |
| ch05 | Jacquet and Wakimoto functors for Kac-Moody modules | 1082 行 | `源码/chunks/ch05.tex` | 待译 |
| ch06 | Jacquet functor(s) for opers | 1209 行 | `源码/chunks/ch06.tex` | 待译 |
| ch07 | Compatibility of the FLE with the Jacquet functors | 435 行 | `源码/chunks/ch07.tex` | 待译 |
| ch08 | Proof of \thmref{t:local Jacquet dual enh | 1352 行 | `源码/chunks/ch08.tex` | 待译 |
| ch09 | Proof of \thmref{t:local Jacquet dual enh | 555 行 | `源码/chunks/ch09.tex` | 待译 |
| ch10 | Eisenstein and constant term functors on the geometric side | 1197 行 | `源码/chunks/ch10.tex` | 待译 |
| ch11 | Global interpretation of the enhanced functors | 1482 行 | `源码/chunks/ch11.tex` | 待译 |
| ch12 | Interaction of parabolic induction with the Whittaker model | 1651 行 | `源码/chunks/ch12.tex` | 待译 |
| ch13 | Constant term of Kac-Moody localization | 1150 行 | `源码/chunks/ch13.tex` | 待译 |
| ch14 | Spectral Eisenstein and constant term functors | 2094 行 | `源码/chunks/ch14.tex` | 待译 |
| ch15 | Spectral constant term functor and opers | 1096 行 | `源码/chunks/ch15.tex` | 待译 |
| ch16 | Langlands functor and Eisenstein series | 583 行 | `源码/chunks/ch16.tex` | 待译 |
| ch17 | Langlands functor and constant terms | 1547 行 | `源码/chunks/ch17.tex` | 待译 |
| ch18 | The left adjoint of the Langlands functor | 718 行 | `源码/chunks/ch18.tex` | 待译 |
| ch19 | The Langlands functor is an equivalence on the Eisenstein part(s) | 918 行 | `源码/chunks/ch19.tex` | 待译 |
| ch20 | The spectral semi-infinite category/ies over the Ran space | 1101 行 | `源码/chunks/ch20.tex` | 待译 |
| ch21 | Proof of semi-infinite Casselman-Shalika | 720 行 | `源码/chunks/ch21.tex` | 待译 |
| ch22 | Sheaves on the (pointwise) \texorpdfstring{$\LS_{\sH | 387 行 | `源码/chunks/ch22.tex` | 待译 |
| ch23 | Compactness of \texorpdfstring{$\Omega^{\on{spec | 410 行 | `源码/chunks/ch23.tex` | 待译 |
| ch24 | Proof of semi-infinite geometric Satake | 1066 行 | `源码/chunks/ch24.tex` | 待译 |
| ch25 | Proof of \thmref{t:FG1 | 1311 行 | `源码/chunks/ch25.tex` | 待译 |

## 四、完稿对账

- 原文 330 页；译文页数以编译为准。
- 定理类条目数量应与原文同量级（0.6–1.6 倍）。
- 参考文献照排，不译缩写。
- 交付：`源码/main.tex` 可编译、`成品/` PDF、`资料卡/`、`03_translations_meta/SY02-77/投稿信息.md`。

## 五、已知坑

- 源文件是整篇 `amsart`，导言区宏很多；不要改动 `preamble.tex` 的数学宏。
- `\section` 标题含 `\texorpdfstring` 时，切分标题只作目录用，正文标题保留原命令。
- 公式编号、定理编号必须与原文一致；不要依赖自动编号。
