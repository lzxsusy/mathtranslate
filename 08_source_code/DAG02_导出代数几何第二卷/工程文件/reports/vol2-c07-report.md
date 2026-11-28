# c07 报告

- 单元：V2-C07-INTRO / S01 / S02 / S03 / S04 / S05 / S06（7 个，全部 done）
- 页数：316–357（42 页；INTRO 实际写到 p320 底，§1 从 p321 起；p357 为空白页，§6 止于 p356）
- 编译：`tools/check_chapter2.py ch07 --tag c07a --units INTRO,01,02,03,04,05,06` 两遍 pass、exit=0、error=0、warning=0、缺字=0，PDF 37 页（`build/checks2/c07a/_check2_c07a.pdf`）
- Overfull：2 处（`sec-07-01.tex` 5.24pt、`sec-07-04.tex` 2.52pt，均 <6pt，版面不可见）；其余原 10 余处 80–130pt 超宽已全部用 `gathered` 断行或改写消除
- 目检：输出 p17（定理 3.1.4 页）、p19（(3.5) 方图页）、p36（§6.3 页）渲 PNG 逐符号核对；另核对 p18/p24 的 (3.4)/(3.13) 与 p12、p14 的长公式
- 术语新词：12 条（见 `term-proposals-c07.md`）
- errata：6 条（见 `errata-c07.tsv`）
- nLab 卡：4 张（`formal-moduli-problem`、`chevalley-eilenberg-algebra`、`lie-algebra`、`hopf-algebra`；`nlab_card.py check --strict` 报 0 error 0 todo，全库 81 张）
- 缺口：4 条（G-039 inf-affineness/inf-scheme、G-040 Chev^{enh}、G-041 Distr^{Cocom}、G-042 RealSplitSqZ）
- partial / 未完成：无

## 文件与页范围

| 文件 | 页 | 内容 |
| --- | --- | --- |
| `src/vol2/ch07/sec-07-intro.tex` | 316–320 | 导言，`\section*{导言}` + 0.1–0.5（0.1.1–0.5.1）；(0.1) `\Lie_\cX:=B_{\mathrm{Lie}}\circ\Grp(\coChev^{\mathrm{enh}})\circ\Grp(\Distr^{\Cocom})`、(0.2)(0.3)(0.4)；0.1 节内 4 条 `[label=(\roman*)]` 列表 |
| `sec-07-01.tex` | 321–330 顶部 | §1 形式模问题与余代数，1.1–1.4；引理 1.1.7、注 1.1.8、引理 1.2.2/1.2.6、引理 1.3.2/1.3.5、注 1.3.7、命题 1.4.3、推论 1.4.4、注 1.4.5、命题 1.4.7；公式 (1.1)–(1.5)；tikzcd 图 (1.2) 与结尾三行交换图 |
| `sec-07-02.tex` | 330–334 顶部 | §2 inf-仿射性，2.1–2.3；定义 2.1.2、命题 2.1.4、引理 2.1.6、注 2.1.7、引理 2.2.2、推论 2.2.3、注 2.2.4/2.2.5、命题 2.3.3 及证明；公式 (2.1)–(2.3) |
| `sec-07-03.tex` | 334–345 | §3 从形式群到李代数，3.1–3.7；定理 3.1.4、注 3.1.2、推论 3.2.2/3.2.3/3.2.4/3.2.6/3.2.8、推论 3.3.2/3.3.3/3.3.6/3.3.9、注 3.3.4/3.3.7、猜想 3.4.3、引理 3.5.4、注 3.5.2、推论 3.5.5/3.5.7/3.5.8、定理 3.6.2(a)(b)、推论 3.6.3/3.6.5/3.6.7/3.6.8/3.6.10、命题 3.7.3 及证明、注 3.7.4、推论 3.7.6/3.7.8/3.7.10/3.7.12；公式 (3.1)–(3.15)；6 张 2×2 方图 + (3.13) |
| `sec-07-04.tex` | 345–349 | §4 定理 3.1.4 的证明，4.1–4.3；4.1.4 归约、(4.1)、4.2.2 与 4.2.4 的方块图 (4.2)、引理 4.2.3 及证明、4.3.1 的 `colim` 分解、引理 4.3.2 及证明、4.3.5 方图与 (4.3) |
| `sec-07-05.tex` | 349–353 | §5 形式群与李代数上的模，5.1–5.3；5.1.1 `\cH\text{-}\mathrm{mod}:=\Tot(\IndCoh^{!}(B^{\bullet}(\cH)))`、命题-构造 5.1.2 (5.1)、5.1.3–5.1.6（(5.2)(5.3) 与三层方图）、5.2.1 (5.4)、推论 5.2.4、命题 5.3.2、推论 5.3.3(a)(b)、5.3.4–5.3.5 两步下降 |
| `sec-07-06.tex` | 353–357（p357 空白） | §6 形式群在预叠上的作用，6.1–6.3；6.1.1–6.1.4 与 (6.1)(6.2)、定理 6.1.5、6.2.1 证明想法与 (6.3)、6.2.2 `\mathrm{Aut}^{\mathrm{inf}}(\cY/\cX)`、注 6.2.3、6.2.4、6.3.1–6.3.5（`\Loc_{\fh,\cY/\cX}:=g^{\IndCoh}_*\circ(f/\cH)^{!}` 与三个方图） |

## 版式与工程约定

- 每文件首行 `% source: vol2 p.X-Y`（PDF 页号）；正文 `\section{}`/`\subrun{}{}`/`\pnum{}` 编号逐字照原文，
  定理类环境一律写原文编号（如 `\begin{theorem}[3.1.4]`）；不写 `\chapter`/`\label`/`\index`；章导言用 `\section*{导言}`。
- 每个 sec 文件顶端用 `\providecommand` 定义本章宏，保证单章可编译：
  `\Chev \coChev \Cocom \CocomCoalg \CocomHopf \LieAlg \FormMod \Grp \Ptd \Distr \Specinf \Specinfnil
  \freeLie \oblvLie \Lie \Sym \Prim \Tot \triv \Monoid \ComMonoid \RealSplitSqZ \FormGrpoid \Crys \Loc \DSerre \fh \BarC`。
- 原文 `Chev^{\mathrm{enh}}` 全章按上标写（不用第 6 章的 `\Chevenh`）；`\Specinf` 自带 `^{inf}`，故 ind-nilp 版本另定
  `\Specinfnil`（否则 `Double superscript`）。
- `\Bar` 是导言区重音命令，禁用；Bar 构造写 `\BarC`（§5）或 `\mathrm{Bar}`（§3）。
- `<∞-Sch` 照第一卷 `src/vol1/ch05/sec-05-03.tex` 写 `{}^{<\infty}\Sch^{\mathrm{aff}}_{\mathrm{ft}}`。
- enumitem 无 `shortlabels`，列表写 `\begin{enumerate}[label=(\roman*)]`。

## 公式与图示核对（渲图，不靠文字层）

文字层把上下标压平、箭头退化为 `ÐÐÐ`，以下位置均渲 PNG 逐符号核对后才定稿：

- p336 (3.4)：上排 `\CocomCoalg^{\mathrm{aug}}\xleftarrow{\Distr^{\Cocom^{\mathrm{aug}}}}\Ptd`，左竖 `\Chev^{\mathrm{enh}}` 向上，
  右竖 `B_{\cX}` 向上带 `\sim`，下排 `\LieAlg\xleftarrow{\Lie_\cX}\Grp`（`\sim` 在下）；(3.5) 为其右伴随对偶，箭头全反向。
- p343 (3.13)：`\IndCoh\xrightarrow{\RealSplitSqZ}\Ptd`，左竖 `\freeLie\circ\lbrack-1\rbrack` 向下，右竖 `\Omega_\cX` 向下带 `\sim`，
  下排 `\LieAlg\xrightarrow{\exp_\cX}\Grp`；p344 的注 3.7.4 方图为 `[1]\circ\oblv_{\Lie}` 向上、`\Omega_\cX` 向下带 `\sim`。
- p342 (3.11)：原文为 `F\mapsto\Vect_\cX(F):=\oblv_{\Grp}\circ\exp_\cX\circ\triv_{\Lie}(F)\simeq B^{\Lie}_\cX\circ\exp_\cX\circ\triv_{\Lie}(F\lbrack-1\rbrack)`，
  第二个合取项多一个 `exp_\cX`，照译并加译注（errata #4）。
- p330/p334 交界：§1 止于 1.4.10 证明末、§2 始于同一页中部，按节完整切分，S01 记 321–330、S02 记 330–334。

## 遗留

- 两处 <6pt 的 Overfull（sec-07-01 line 372、sec-07-04 lines 24–26）为长公式两端不可断行所致，未再处理。
- errata #4（(3.11) 的 exp_X）判为「存疑」，未擅自改公式，仅在正文加译注；若后续统一勘误可一并修订。
- 5.1.6「left vertical arrow」重复一句按图判为「right」，已改并加译注，列入 errata #3。
