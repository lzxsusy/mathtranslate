# SY02-76 工程简介（BRIEF）

## 一、原文表

| 项 | 内容 |
|---|---|
| 原题 | arXiv:2405.03648 |
| 作者 | D. Arinkin, D. Beraldo, L. Chen, J. F\ae{}rgeman,  D. Gaitsgory, K. Lin, S. Raskin, N. Rozenblyum |
| 规模 | 448 页 |
| 底本 | 本地包 `../GL_证明主线_2026-12/pdf/2405.03648.pdf`；LaTeX 源 `源码/original.tex` |
| 结构 | 见下表；按 `\section` 切分，共 31 块 |

## 二、施工方式

1. 原文整节在 `工程文件/work/source_sections/chNN.tex`；译文写 `源码/chunks/chNN.tex`。
2. 保留全部公式、`\label`、定理环境与编号；只译文字，不重排数学。
3. 术语以 `工程文件/work/glossary.tsv` 为唯一裁决；新术语先入 `definitions.tsv`。
4. 译注用 `\zhnote{...}`，带 `[来源：…]` 或 `[译者按（无外部依据）…]`。
5. 每块完成后在 `工程文件/work/reports/` 写 5 行报告。

## 三、分块表

| 块 | 节标题 | 源行数 | 目标文件 | 状态 |
|---|---|---|---:|---|
| ch00 | front | 46 行 | `源码/chunks/ch00.tex` | 待译 |
| ch01 | Introduction | 914 行 | `源码/chunks/ch01.tex` | 待译 |
| ch02 | Geometric Satake and Casselman-Shalika formula: recollections | 1077 行 | `源码/chunks/ch02.tex` | 待译 |
| ch03 | Kac-Moody modules and the Kazhdan-Lusztig category | 506 行 | `源码/chunks/ch03.tex` | 待译 |
| ch04 | Ind-coherent sheaves on monodromy-free opers | 1510 行 | `源码/chunks/ch04.tex` | 待译 |
| ch05 | Digression: \texorpdfstring{$\IndCoh^*$ | 1679 行 | `源码/chunks/ch05.tex` | 待译 |
| ch06 | The Feigin-Frenkel isomorphism and its applications | 612 行 | `源码/chunks/ch06.tex` | 待译 |
| ch07 | The critical FLE | 793 行 | `源码/chunks/ch07.tex` | 待译 |
| ch08 | Digression: factorization modules categories over $\Rep(\cG)$ | 455 行 | `源码/chunks/ch08.tex` | 待译 |
| ch09 | Proof of the pointwise version of the critical FLE | 735 行 | `源码/chunks/ch09.tex` | 待译 |
| ch10 | Compatibility of the critical FLE with duality | 983 行 | `源码/chunks/ch10.tex` | 待译 |
| ch11 | The coefficient and Poincar\'e functor(s) | 766 行 | `源码/chunks/ch11.tex` | 待译 |
| ch12 | The localization functor | 1114 行 | `源码/chunks/ch12.tex` | 待译 |
| ch13 | Digression: local-to-global functors and unitality | 1687 行 | `源码/chunks/ch13.tex` | 待译 |
| ch14 | Properties of the localization functor | 1605 行 | `源码/chunks/ch14.tex` | 待译 |
| ch15 | Localization via the infinitesimal Hecke groupoid | 1160 行 | `源码/chunks/ch15.tex` | 待译 |
| ch16 | The composition of localization and coefficient functors | 429 行 | `源码/chunks/ch16.tex` | 待译 |
| ch17 | The Hecke eigen-property of critical localization | 1736 行 | `源码/chunks/ch17.tex` | 待译 |
| ch18 | Proof of \thmref{t:ins vac reg | 723 行 | `源码/chunks/ch18.tex` | 待译 |
| ch19 | Spectral Poincar\'e functor(s) | 1097 行 | `源码/chunks/ch19.tex` | 待译 |
| ch20 | The Langlands functor | 793 行 | `源码/chunks/ch20.tex` | 待译 |
| ch21 | Ind-coherent sheaves in infinite type | 1872 行 | `源码/chunks/ch21.tex` | 待译 |
| ch22 | Factorization patterns | 3859 行 | `源码/chunks/ch22.tex` | 待译 |
| ch23 | Unital structures | 4655 行 | `源码/chunks/ch23.tex` | 待译 |
| ch24 | Chiral modules | 1235 行 | `源码/chunks/ch24.tex` | 待译 |
| ch25 | The spectral spherical category | 2772 行 | `源码/chunks/ch25.tex` | 待译 |
| ch26 | Horizontal sections of affine D-schemes | 699 行 | `源码/chunks/ch26.tex` | 待译 |
| ch27 | From module categories over \texorpdfstring{$\QCoh(\LS^\mer_\cG)$ | 738 行 | `源码/chunks/ch27.tex` | 待译 |
| ch28 | Unital local-to-global functors and monoidal actions | 1342 行 | `源码/chunks/ch28.tex` | 待译 |
| ch29 | The integration functor in the non-unital setting | 671 行 | `源码/chunks/ch29.tex` | 待译 |
| ch30 | A homotopical device for coaction | 714 行 | `源码/chunks/ch30.tex` | 待译 |

## 四、完稿对账

- 原文 448 页；译文页数以编译为准。
- 定理类条目数量应与原文同量级（0.6–1.6 倍）。
- 参考文献照排，不译缩写。
- 交付：`源码/main.tex` 可编译、`成品/` PDF、`资料卡/`、`03_translations_meta/SY02-76/投稿信息.md`。

## 五、已知坑

- 源文件是整篇 `amsart`，导言区宏很多；不要改动 `preamble.tex` 的数学宏。
- `\section` 标题含 `\texorpdfstring` 时，切分标题只作目录用，正文标题保留原命令。
- 公式编号、定理编号必须与原文一致；不要依赖自动编号。
