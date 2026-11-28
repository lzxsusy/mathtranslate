# c06 报告

- 单元：V2-C06-INTRO / S01 / S02 / S03 / S04 / S05 / S06 / S07 / A / B / C（11 个，全部 done）
- 页数：252–315（64 页；INTRO 实际写到 p255 顶部，§1 从 p255 起）
- 编译：0 error 0 warning 0 缺字，PDF 55 页（`build/checks2/c06fin/_check2_c06fin.pdf`）
- 目检：输出 p9 / p11 / p13 / p21 / p34 / p36 / p40 / p43 / p48 / p53 / p55；源页 p252 / 254 / 256 / 261 / 263 / 264 / 296 / 306 / 307 / 308
- 术语新词：12 条（见 `term-proposals-c06.md`）
- errata：0 条（`errata-c06.tsv` 仅表头；逐页核对 + 渲图目检未发现实质性错误）
- nLab 卡：2 张（`koszul-duality`、`operad`，`check --strict` 报 0 error 0 todo）
- 缺口：3 条（G-033 cofree^{fake}、G-034 B^{enh}/Chev^{enh}、G-035 ind-nilpotent co-algebra）
- partial / 未完成：无

## 文件与页范围

| 文件 | 页 | 内容 |
| --- | --- | --- |
| `src/vol2/ch06/sec-06-intro.tex` | 252–255 | 导言 0.1–0.2.7；(0.1) Chev^{enh} ⊣ coChev^{enh}、(0.2) 四行链、0.2.4 交换图 |
| `sec-06-01.tex` | 255–267 | §1 算畴上的代数，1.1.1–1.8.5；Lemma 1.2.6、Prop 1.4.6、Lemma 1.6.2、Prop 1.6.4、Prop 1.7.2、Cor 1.7.3、Prop 1.8.3、Cor 1.8.4、Prop 1.8.6、Cor 1.8.7 及全部证明；16 张 tikzcd 图 |
| `sec-06-02.tex` | 268–277 | §2 Koszul 对偶，2.1–2.11；Remark 2.2.2、Conj 2.6.6、Remark 2.6.7（2021-11 反例）、Conj 2.8.4（含 footnote 5）、Conj 2.8.9、Remark 2.8.10、Conj 2.9.3、Thm 2.9.4、Prop 2.10.3、Lemma 2.10.4、Cor 2.10.5/2.10.7、Thm 2.11.2/2.11.4；公式 (2.1)–(2.17) |
| `sec-06-03.tex` | 278–282 | §3 结合代数，3.1–3.3；Remark 3.1.3、(3.1)–(3.5) |
| `sec-06-04.tex` | 283–288 | §4 李代数与余交换余代数，4.1–4.4；Lemma 4.1.6、Cor 4.1.7、Thm 4.2.4、Cor 4.2.5、Prop 4.3.3、Remark 4.4.4、Thm 4.4.6 |
| `sec-06-05.tex` | 289–293 | §5 泛包络，5.1–5.3；Remark 5.1.3、Thm 5.2.4、Cor 5.2.6、Lemma 5.2.8、Prop 5.3.3 |
| `sec-06-06.tex` | 294–296 | §6 通过环路的泛包络，6.1–6.3；Thm 6.1.2、Remark 6.1.3–6.1.5、Cor 6.1.7、Prop 6.2.6 |
| `sec-06-07.tex` | 297–305 | §7 模，7.1–7.4；Prop 7.2.2、Cor 7.2.4、Lemma 7.2.9、Lemma 7.4.5、Remark 7.4.7；8 张 tikzcd 图 |
| `sec-06-A.tex` | 306–309 | 附录 A：定理 2.9.4 的证明，A.1–A.3（Lemma A.1.2、Cor A.1.4、Prop A.2.3、Lemma A.2.5、Lemma A.3.3、Cor A.3.4、七步证明） |
| `sec-06-B.tex` | 310–311 | 附录 B：PBW 定理的证明，B.1–B.2（Thm B.1.5） |
| `sec-06-C.tex` | 312–315 | 附录 C：交换余代数与双代数，C.1–C.2（Prop C.1.3 与六步证明） |

附录三文件按要求用 `\section*{附录 X：……}` + `\addcontentsline{toc}{section}{……}` + `\markright{……}` 三行；
`\section{}`/`\subrun{}{}`/`\pnum{}` 编号照抄原文；定理类可选参数一律写原文编号；每文件首行 `% source: vol2 p.X-Y`。

## 公式与图示核对（渲图逐符号）

本章算畴/余代数公式极密，文字层箭头退化为 `ÐÐÐ`、交换图乱码、上下标压平，以下位置均渲 PNG 逐符号核对后才定稿：

- p256：`\mathcal{P}\star V=\bigoplus_{n\ge1}(\mathcal{P}(n)\otimes V^{\otimes n})_{\Sigma_n}`、`free_{\mathcal{P}}\dashv\oblv_{\mathcal{P}}`、`\mathrm{Assoc}^{\mathrm{aug}}(n)=k^{\Sigma_n}`、`\mathrm{Com}^{\mathrm{aug}}(n)=k`。
- p261：`\mathrm{Fib}(k[\epsilon]/\epsilon^2\otimes V^{\deg=0}\to V^{\deg=0})`（1.8）、1.4.4 两图（`\triv_{\mathcal{P}}` 向上、`AddFil` 向右）。
- p263：(1.11) 是 **3 行 2 列**（原稿误写成 2 行 3 列，已重写）、第二图为 3 行 2 列且 `(\mathrm{gr}\to\mathrm{Fil})` 向上。
- p264：(1.12) `B_{\mathcal{P}}:\Grp(\mathcal{P}\text{-}\Alg(\bO))\rightleftarrows\mathcal{P}\text{-}\Alg(\bO):\Omega_{\mathcal{P}}`；1.6.4 证明两张图竖箭头**向下**（原稿误写成向上，已改 `\arrow[d,...]`）。
- p296：§6.3 末尾为「…reduces the assertion to the proposition when C = Spc … by the Yoneda lemma」，证明在 p296 收尾。
- p306/307/308：附录 A 的 `\mathcal{M}_n`、`\mathcal{N}`、`\mathcal{Q}` 全为花体（原稿曾用正体 N/M，已统一为 `\cN`/`\cM`）；`\coBar^{n}_{*}(\mathcal{N},\mathcal{Q},A)=(\mathcal{N}\star\mathcal{Q}\star\cdots\star\mathcal{Q})*A`；`\mathcal{N}\star^{\mathcal{Q}}A:=\Tot(\coBar^{\bullet}_{*}(\mathcal{N},\mathcal{Q},A))`；`\mathrm{Fib}(\mathcal{N}_n\to\mathcal{N}_{n-1})\simeq\iota_n(\mathcal{Q}^{\vee}(n))*\mathcal{Q}`。

## 编译与版式

- 全章：`check_chapter2.py ch06 --tag c06fin --units INTRO,01,...,C --offset 0`，两遍 exit=0，「0 error 0 warning 0 缺字」。
- 单测单元时必须带上 INTRO：`\oblv`、`\bO` 等宏定义在 `sec-06-intro.tex` 顶部，否则报 `! Undefined control sequence l.56 …\oblv_{\mathcal{P}}`。
- 已知坑（已修，供后续章节参考）：
  1. tikzcd 标签中的方括号会截断 `\arrow` 可选参数：`"[-1]"` 必须写 `"{[-1]}"`，否则报 `! Argument of \tikz@quote@@parser has an extra }.`；
  2. 标签内含半角逗号（如 `"\BarC(U(\fh),-)"`）要在引号内再套花括号，否则报 `! Package pgf Error: Unknown arrow tip kind ')"'`；
  3. 全角「：」不能落在数学模式内（报 Missing character）；
  4. `\Bar` 在本工程已被预定义为重音宏，`\Bar^{\bullet}` 报 `! Missing { inserted.`，一律改用 `\BarC=\mathrm{Bar}`；
  5. `\Id \Sym \fh \Alg \Chev \Hopf \Cocom \Prim \Coalg \fake \coFib` 等 preamble 未定义，各文件顶部 `\providecommand` 自补。
- 剩余 overfull：1 处，1.07pt（不可见）。其余 4 处大的（(1.12)、(1.15)、1.8.3 箭头链、§2 三处长链、C 开头长行内公式）已用 `gathered`/`aligned` 断行解决。
- 文字层英文残留清查：`[中文]\s+[A-Za-z]{3,}\s+[中文]` 只剩人名/缩写（Yoneda、Kan、Rees、Chevalley、Koszul、Hopf、PBW、Bar），符合冻结表；两处 `mere` 已改「仅视为」。
- 术语一致性：`tautological` 全章统一译「平凡」（按定义即得），共 8 个文件 9 处，未留「同义反复」。

## 未做/遗留

- errata 为 0 条：本章文字层虽有多处压平，但渲图核对后未发现原文实质性错误；`[FraG, Rem 3.5.3]` 的错误声称与 2021-11 反例都是原书自述，按原文译出并保留原脚注，不计 errata。
- nLab 只查了 `Koszul duality` 与 `operad` 两条（本章核心概念），其余（ind-nilpotent、cofree^{fake}、B^{enh}）nLab 无对应条目，已登记为缺口而非卡片。
