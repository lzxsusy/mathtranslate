# SY02-86 BRIEF

## 一、原文表

| 项 | 内容 |
|---|---|
| 原题 | S-duality in N=2 supersymmetric gauge theories |
| 作者 | Philip C. Argyres, Nathan Seiberg |
| 底本 | arXiv:0711.0054v3 [hep-th], 2007-12-09, 25 页（PDF p1 为 arXiv 封面，论文 p1 为 PDF p2） |
| 期刊版 | JHEP 0712:088, 2007；DOI 10.1088/1126-6708/2007/12/088 |
| 结构 | §1 无穷耦合与 S-对偶（p1–4）；§2 su(3)+6(3⊕3̄)（p5–9）；§3 β 函数与中心荷（p9–13）；§4 sp(2)+12·4（p13–15）；附录 A 秩 2 拉氏 SCFT（p15–19）；附录 B E6/E7 秩 1 SCFT（p19–22）；附录 C 李代数指数（p22）；附录 D 中心荷归一化（p22–24）；参考文献 p24–25 |
| 图表 | 图 1–3；表 1（12 个秩 2 标度不变理论） |
| 公式 | 编号按节重置；正文 (1.x)–(4.x)，附录 A.x–D.x；具体条数以源文标签为准 |

## 二、施工方式

- 底本 PDF `paper.pdf` 与 arXiv 源 `source/infinite-v3.tex` 放工程根，PDF 不入 git。
- 源文按节切到 `工程文件/work/source_sections/`；子代理只读自己那一块，写 `源码/chunks/chNN.tex`。
- 主控维护 `main.tex`、`preamble.tex`、`refs.tex`；任何人不得改别人的 chunk。
- 公式编号按节重置：正文 (1.x)–(4.x)，附录 A.x–D.x；所有 `\label` 用 `eq:` 前缀，交叉引用统一 `\eqref{}`。
- 图用 `\includegraphics[width=...]{figures/f1infinite.pdf}`；图注重译。
- 术语以 `工程文件/work/glossary.tsv` 为准；`\zhnote{}` 只解释术语选择、版本差异、原文笔误，不补原文没有的数学内容。
- 编译：`xelatex main.tex` 两遍；目标 0 error、0 overfull、0 undefined reference。

## 三、分块表

| 块 | 源文行 | 论文页 | PDF 页 | 内容 |
|---|---|---|---|---|
| ch01 | 75–335 | 1–4 | 2–5 | §1 引言、S-对偶、无穷耦合 proposal、(1.1)–(1.3) |
| ch02 | 336–640 | 5–9 | 6–9 | §2 su(3)+6(3⊕3̄)，(2.1)–(2.10) |
| ch03 | 641–946 | 9–13 | 10–13 | §3 β 函数与中心荷，(3.1)–(3.8) |
| ch04 | 947–1106 | 13–15 | 14–15 | §4 sp(2)+12·4，致谢，(4.1)–(4.3) |
| appA | 1108–1351 | 15–19 | 16–19 | 附录 A 秩 2 拉氏 SCFT，表 1，A.1–A.21 |
| appB | 1352–1630 | 19–22 | 20–22 | 附录 B E6/E7，B.1–B.31 |
| appC | 1631–1676 | 22 | 23 | 附录 C 李代数指数，C.1–C.10 |
| appD | 1677–1763 | 22–24 | 23–25 | 附录 D 中心荷归一化，D.1–D.8 |

## 四、完稿对账

- [x] ch01–ch04、appA–appD 全部落盘（8 块，ch02 16 式、ch03 10 式、ch04 8 式）
- [x] 公式编号与源文逐条对得上（共 65 条：1.1–1.4、2.1–2.16、3.1–3.10、4.1–4.8、A.1–A.8、B.1–B.10、C.1–C.3、D.1–D.6）
- [x] 图 1–3、表 1 完整
- [x] 编译 0 error / 0 overfull / 0 undefined reference（22 页）
- [x] 术语表 80 条，疑点未解=0（10 条全已解）
- [x] 资料卡 5 件套（00–04）
- [x] 版权页、投稿信息、07 包与台账更新（2026-12-04）

## 五、已知坑

- 源文 JHEP3 的 `\be/\ee/\bea/\eea` 不是标准 LaTeX；译文块一律改 standard `equation/align`。
- 源文 `\t` 是 tau，`\e` 是 epsilon，`\a/\b/\g/\m/\n` 是希腊字母；译文块用标准 `\tau/\epsilon/\alpha...`。
- 源文 `\tf{a}{b}` 是 `\frac{a}{b}`；有些写法是 `\tf23`、`\tf1{54}`，分别读作 2/3、1/54。
- 源文 `\tf{20}3`（line 1547）是 20/3，不是 20 乘 3。
- 图 1 在 PDF p2、图 2 在 p3、图 3 在 p7；表 1 在 p17，跨页无。
- 附录 B 的 E6/E7 Casimir 公式极长，逐符号核对，不要重排。
- `\acknowledgments` 是 JHEP 宏；译文用 `\section*{致谢}`。
- 参考文献 20 条，源文 `thebibliography` 在 1764–1843；`refs.tex` 已抽取。
