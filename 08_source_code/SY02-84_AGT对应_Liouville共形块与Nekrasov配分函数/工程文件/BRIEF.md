# BRIEF · SY02-84《四维规范理论中的 Liouville 关联函数》

## 一、原文

| 项 | 内容 |
|---|---|
| 原题 | Liouville Correlation Functions from Four-dimensional Gauge Theories |
| 作者 | Luis F. Alday, Davide Gaiotto, Yuji Tachikawa |
| 预印本 | arXiv:0906.3219v2，2010-02-09，33 页 |
| 期刊版 | *Lett. Math. Phys.* **91** (2010) 167–197 |
| 底本 | `agt_0906.3219.pdf`（33 页，含附录） |
| 源文 | `source/Liouville.tex`（1,540 行，JHEP3 文档类） |
| 页映射 | 原书页 = PDF 页（JHEP 页脚 `– n –` 与 PDF 页一致） |

## 二、结构与分块

| 块 | 内容 | 源文行 | 页 | 负责 |
|---|---|---|---|---|
| ch01 | 1 Introduction | 48–159 | 2–3 | 译者 A |
| ch02 | 2 Review: 4d N=2 SCFTs | 160–301 | 3–6 | 译者 A |
| ch03 | 3 Instanton sums and conformal blocks（3.1–3.5） | 302–638 | 6–11 | 译者 B |
| ch04 | 4 Liouville correlators（4.1–4.3） | 639–849 | 11–15 | 译者 C |
| ch05 | 5 SW differential and insertion of T(z) | 850–906 | 15–16 | 译者 C |
| ch06 | 6 Conclusions and Open Problems | 907–1026 | 16–18 | 译者 C |
| appA | A Liouville theory（A.1–A.2） | 1036–1197 | 19–22 | 译者 D |
| appB | B Nekrasov formulae（B.1–B.3） | 1198–1457 | 23–27 | 译者 E |
| appC | C U(1) factors（C.1–C.2） | 1458–1539 | 28–30 | 译者 E |
| refs | 参考文献 36 条 | `Liouville.bbl` | 30–33 | 主控 |

## 三、施工方式

- 每个译者只改自己负责的 `源码/chunks/chNN.tex`，不改 `main.tex`、`preamble.tex`、`refs.tex` 和别人的块。
- 保持源文公式编号：每个 `\begin{equation}` / `\begin{align}` 都保留，不合并、不增删编号公式；不编号的 `\[...\]` 仍不编号。
- 源文宏可直接用：`\cN`、`\CalN`、`\bZ`、`\bR`、`\SU`、`\SO`、`\Tr`、`\vev{}`、`\cF`、`\FF{}{}{}{}{}`；不要新定义与 `preamble.tex` 冲突的宏。
- 引用照抄 `\cite{key}`，key 不改；36 条已在 `refs.tex`。
- 公式里的 `\epsilon_{1,2}` 保留；中文行文里的“瞬子”“配分函数”等按 `glossary.tsv`。
- 译注只在确有需要时加，格式 `\zhnote{...}`，只解释术语选择、省略步骤或版本差异，不补原文没有的数学内容。
- 每块开头写一行注释 `% block: chNN | source lines a–b | pages p–q`，方便主控对账。

## 四、已知坑

1. 源文是 JHEP3 文档类，不能直接 `\input`；只取 `\section` 以下正文。
2. `\cN=2^*` 是 N=2* 理论，不是“N=2 的星号脚注”；统一译“N=2* 理论”。
3. `\FF{a}{b}{c}{d}{e}` 是 Nekrasov 配分函数的四指标记号，展开为 `\cF_a[^b_d{}^c_e]`；不要拆错上下标。
4. `q=e^{2\pi i\tau}`；`\Lambda` 是动力学能标；`\mu_i` 是质量参数；不要把这些符号译成中文。
5. `puncture` 统一译“ puncture（穿刺点）”，首现括注，后文可单用“穿刺点”。
6. `conformal block` 译“共形块”；`degenerate field` 译“退化场”；`screening charge` 译“屏蔽荷”。
7. 附录 B 的 instanton 部分公式极密，逐式核对源文，不要凭记忆改系数。
8. 源文有 `\begin{align}` 内嵌 `\label`；保留 label，不要重复。

## 五、完稿对账（2026-12-03 完成）
- [x] 2026-12-03 23:10 夜班复核：`translate_kit.py gate/check` 通过；xelatex 三遍 0 error / 0 Overfull / 0 Missing character。


- 终稿：23 页，xelatex 0 error、0 overfull hbox、0 undefined reference；剩 FandolSong sc 字形与 3 处 Underfull vbox（无害）。
- 成品：`成品/SY02-84_AGT对应_Liouville共形块与Nekrasov配分函数.pdf`（532 KB，与源码 main.pdf 同 sha256）。

- [x] 六块全部编译通过，无 overfull 超过 5pt
- [x] 公式编号与源文一致
- [x] 术语表覆盖重复术语
- [x] 疑点清单 `未解=0`
- [x] 成品 PDF 放入 `成品/`
- [x] `资料卡/` 由主控完成
