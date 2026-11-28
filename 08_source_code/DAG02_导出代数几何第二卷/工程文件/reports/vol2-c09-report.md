# c09 报告

- 单元：V2-C09-INTRO / S01 / S02 / S03 / S04 / S05 / S06 / S07 / A（9/9）
- 页数：412–458（47 页正文）。原书 p459 为空白页，p460–465 为第二卷总参考文献（[AG]…[TT]），不属本章正文，未译
- 编译：0 error，0 缺字，PDF 43 页（`check_chapter2.py ch09 --tag c09 --units INTRO,01,02,03,04,05,06,07,A`，两遍 pass 均 exit=0）；log 中 0 Overfull、0 hyperref 警告、3 Underfull（长行拉伸，可忽略）
- 目检：编译 PDF p1（INTRO）/ p6（S01）/ p13（S02）/ p20（S03）/ p26（S04）/ p30（S05）/ p32–p35（S06–S07）/ p43（附录 A）；另与原书 p412、p413、p414、p417、p419、p420、p421、p423、p425、p426、p427、p428、p429、p430、p431、p433、p434、p436、p437、p438、p450–p458 逐图对照（共 27 页渲图，逐符号核对公式与交换图）
- 术语新词：9 条（见 `term-proposals-c09.md`）
- 首现括注（§3 版式要求）：导言 §0.1 起共 8 处——形变到正规锥（deformation to the normal cone）、无穷小邻域（infinitesimal neighborhood）、李代数胚（Lie algebroid）、泛包络代数（universal enveloping algebra）、PBW 滤过（PBW filtration）、Hodge 滤过（Hodge filtration）、法丛（normal bundle）、形变到法丛（deformation to the normal bundle）、形式模问题（formal moduli problem）、正则浸入（regular embedding）；附录 A 另有 Weil restriction（标量限制）
- errata：4 条（`errata-c09.tsv`；4 条均已在正文加译者注 footnote）
- nLab 卡：新建 3 张（`lie-algebroid`、`formal-moduli-problems-and-dg-lie-algebras`、`hodge-theory`，均 status=checked）；`nlab_card.py check --strict` 全库 0 error、0 todo（未跑 `index`）
- 缺口：2 条（G-031 `Weil restriction`、G-032 `deformation to the normal bundle`）
- partial / 未完成：无

## 分节与文件对应

按「一整节不劈开、落在其起始单元」的策略切文件，因此个别单元收进了下一单元的起始页顶部：

| 单元 | 文件 | 原书页 | 含跨页内容 |
| --- | --- | --- | --- |
| V2-C09-INTRO | `sec-09-intro.tex` | 412–417 | — |
| V2-C09-S01 | `sec-09-01.tex` | 418–424 | §1.6.2–1.6.5（p424 顶） |
| V2-C09-S02 | `sec-09-02.tex` | 424–431 | §2.5.2（p431 顶） |
| V2-C09-S03 | `sec-09-03.tex` | 431–434 | — |
| V2-C09-S04 | `sec-09-04.tex` | 435–438 | §4.3.1–4.3.2（p438 顶） |
| V2-C09-S05 | `sec-09-05.tex` | 438–445 | §5.6.2 结尾与 □（p445 顶） |
| V2-C09-S06 | `sec-09-06.tex` | 445–449 | §6.5.4–6.5.7（p449 顶） |
| V2-C09-S07 | `sec-09-07.tex` | 449–456 | §7.6.3（p456 顶） |
| V2-C09-A | `sec-09-A.tex` | 456–458 | 附录 A 全文（含 (A.1)–(A.7)） |

## 内容与公式核对

- 公式编号全部按原文：INTRO (0.1)–(0.5)、S01 (1.1)–(1.3)、S02 (2.1)–(2.5)、S03 (3.1)–(3.3)、S04 (4.1)–(4.4)、S05 (5.1)–(5.3)、S06 (6.1)–(6.4)、S07 (7.1)–(7.6)、附录 (A.1)–(A.7)。原文中不编号的图表（如 §1.2 的两个拉回方块、§2.3.1 的宏观 Weil 公式）亦不编号。
- 定理类均用原文编号作可选参数：定理 4.1.3 / 5.1.3 / 6.1.2 / 6.5.3 / 7.2.2、命题 2.3.6 / 3.2.6 / 5.2.2 / 5.5.4 / 7.1.5 / 7.3.4 / 7.5.4、命题-构造 1.3.3 / 5.3.2、推论 4.1.6 / 5.2.3 / 5.2.5 / 6.1.4 / 7.2.4 / 7.3.2、引理 2.3.4 / 6.3.5 / 6.5.6 / 7.4.5 等。
- 形变到法丛、滤过、Weil restriction 的公式与交换图（共 20 余个 tikzcd）全部先 `pdf_pages.py png` 渲图、`read_image` 逐符号核对后再写，未依赖文字层（其箭头为 ÐÐÐ、图为乱码）。
- 完整性：脚本比对原书编号段（`x.y.z`）与译文 `\pnum`，无遗漏；41 个 `\subrun` 与原文小节一一对应（0.1–0.4、1.1–1.6、2.1–2.5、3.1–3.3、4.1–4.3、5.1–5.6、6.1–6.5、7.1–7.6、A.1–A.3）。

## 需要 lead 知道的两点

1. **filtration 的译名**：任务消息写「filtration 过滤」，但 `TERMINOLOGY.md` 冻结表作「滤过」（`filtered object — 滤过对象`、`filtered ∞-category — 滤过 ∞-范畴`、`Hodge ﬁltration — Hodge 滤过`），且第二卷 ch08 与前言统一用「滤过」。按「本表 > 其它」的优先级，本章 76 处已统一改为「滤过」；若 lead 决定全卷改用「过滤」，请对 ch09 做一次反向替换（`滤过`→`过滤`）。
2. **附录 A 的实际范围**：p459 是空白页，p460 起是第二卷总参考文献，故本单元只译 p456–458 三页；附录 A 的 (A.5) 有原书排版错误（左上角应为 $\cZ_1$，印作 $\cZ_2$），已按 (A.6) 更正并在正文加注。
