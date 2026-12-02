# 块 01-06 校订报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/01-06.txt`（印刷页 p.46–p.52 / PDF p.48–p.54）
- 校订对象：`源码/chapters/01-06.tex`（98 行，19923 字节）
- 页面图：`bd_src/pages/p048.png … p054.png`（整页 `read_image`，记号字形再裁剪放大 2.2–2.6 倍核对）
- 体例/术语依据：`工程文件/STYLE_GUIDE.md`、`工程文件/术语表.tsv`

## 一、结论

| 级别 | 数量 | 说明 |
|---|---|---|
| **P1**（数学内容、编号、记号、交叉引用错误） | **修 4 处** | 1.4.18 例 (ii)、例 (iii)、例、练习四处把**花体 $\mathcal{L}$（Lie$^*$ $A$-代数胚）**误作斜体 $L$（该书 $L$ 专指 Lie$^*$ 代数），已逐处改正 |
| P2（体例/用词） | 修 2 处 | `01-06.tex:2` 章内重复的"首现括注"已删；`01-06.tex:31` "规范化"→"正规化"（normalizes） |
| 遗留（须 Lead 知悉/决定） | 3 条 | 见第五节；均为全书既定处理，未擅改 |

- 未改 `\srcnum` 编号体系、未加 `\label/\ref`、未新增宏、未动 preamble/main。
- 编译验证：临时壳 `_rev0106.tex`（`\input{preamble}` + `\input{chapters/01-06}`），xelatex 2 passes，**5 页，0 错误、0 Overfull、无缺字**；再用 `latex_look` 渲染第 1 页复核：$\mathcal{L}$、$\Sym\mathcal{L}$、$\tau_{\mathcal{L}}$、$\Sym^\flat_A\mathcal{L}$、$\Sym_A(\mathcal{L}[n])$ 均正确排版，无溢出（仅 1 条既有 Underfull hbox，lines 29–30，改动前即存在）。

## 二、结构与硬指标（机械核对）

| 项 | 期望 | 实测 | 结论 |
|---|---|---|---|
| `\srcnum` | 11（1.4.18–1.4.28） | 11 | ✓ 连续、无缺、无重 |
| 页标记 `% [p.N]` | 7（p.46–p.52 各一次） | 7 | ✓ 顺序正确 |
| 带号公式 `\tag` | 8（1.4.23.1、1.4.23.2、1.4.24.1、1.4.26.1、1.4.26.2、1.4.27.1–3） | 8 | ✓ 编号与源文逐一对齐 |
| 无号行间公式 | 1（$\gamma_s:=\otimes^{T_s}_{I_s,R_s}\psi_i\in\dots$） | 1 | ✓ 属空间与下标正确 |
| 脚注 | 原书 17–21，共 5 个 | 5（4 行内） | ✓ 锚点位置一致；15/16 锚点在 01-05 块，不属本块 |
| `$` / 花括号 / 环境 | 配平 | 逐行奇偶 0 异常 / 配平 / `equation*` 8–8 | ✓ |
| 块首/块尾 | 1.4.18 起、"$\{\ \}$ 是 $\cdot$ 的导子"三条恒等式止 | 一致 | ✓ 未越入 1.4.17（在 `01-05.tex`）与 1.5 节 |
| 英文残留 | 0 | 仅保留 Chevalley / Coisson / BRST / Poisson / Lie / Schouten-Nijenhuis / Kostant-Kirillov 等表内固定词 | ✓ |

## 三、逐页核对（页码为印刷页）

- **p.46**：1.4.18 定义全段（复合 Poisson 括号、伴随作用 $\tau_{\{\ \}}$、Leibniz 法则、$\Omega_A$ 上的 Lie$^*$ 代数胚结构、$\tau_{\Omega_A}(d,id_A)=\{\ \}$）。本页底部脚注 15、16 的锚点句在 p.46 上半（属 01-05 块正文），故本块无脚注 15/16 是正确的，不是漏译。
- **p.47**：反段落、$\mathcal{C}ois(\mathcal{M}^{*!})$ 张量范畴段（$\{\ \}=\sum_{i\in I}\{\ \}^{\sim}_i$、$\otimes_{I\setminus\{j\}}A_i$-线性延拓）、注（泛性）、例 (i)(ii)(iii)、超/DG 超情形与 $n$-Coisson 段。**花体字形在此页逐处放大确认**：例 (i) 的 Lie$^*$ 代数为罗马 $L$；例 (ii)$\supset$、例 (iii) 后句、注记中的代数胚为花体 $\mathcal{L}$。
- **p.48**：注 (i)(ii)、例（$\Sym_A(\mathcal{L}[n])$、$\tau_{\mathcal{L}}$）、练习（$\Hom_A(\mathcal{L},A)$、$\Sym_A(\mathcal{L}[1])$、$\mathcal{C}_A(\mathcal{L})^1$）、1.4.19 全段（$(A/I)^I$、$B:=(A/\alpha(L)A)^L$、$L\in\mathcal{L}ie(\mathcal{M}^*)$）、1.4.20 全段（$\tau^{(A)}_M\in P^*_2(\{A,M\},M)$、$\mathcal{M}(A,\Omega_A)\simeq\mathcal{M}(A,\{\ \})$、$\mathcal{M}(A,\{\ \})^{*!}$）、1.4.21 开头（$L,L'\in\mathcal{CM}^s$、$\langle\ \rangle\in P^*_2(\{L',L\},\mathbf{1})$）。
- **p.49**：1.4.21 续段（$\mathcal{Cl}_c:=\Sym(L'[-1]\oplus L[1])$、$\mathbb{Z}$-分次 $\mathcal{Cl}^{(\cdot)}_c$、三个 (i)(ii)(iii) 子段、$F_c$、引理 1.4.22 + 证明、1.4.23 开头 $\beta:L\to L\otimes L^\circ=L[1]\otimes L^\circ[-1]\subset\mathcal{Cl}^{(0)}_c$；(1.4.23.1) $\ell:L_\dagger\to A\otimes\mathcal{Cl}_c$、$\ell^{(0)}=\alpha+\beta$、$\ell^{(-1)}:=\ell$）。
- **p.50**：(1.4.23.2) $\eth_c:=\tilde\alpha+\tfrac12\tilde\beta$（放大确认书用 ð，且分数为展示型）、命题 1.4.24 (i)(ii)(iii) + 证明、(1.4.24.1)、引理 1.4.25 + 证明、BRST 约化与正则性（$H^{\neq0}_{\mathrm{BRST}}=0$）、1.4.26（$\bar A:=A/\alpha(L)A$、$I$ 为 $\ell^{(-1)}$ 之像生成、$\Sym(L^\circ[-1])$ 商）。
- **p.51**：(1.4.26.2) $H^0_{\mathrm{BRST}}(L,A)_c\to\bar A^L$；1.4.27 伪张量结构全段：(1.4.27.1) 的 $\bigotimes_{s\in S}\mathcal{L}\mathrm{ie}_{I_s}$（文本层残缺为 "LieIs"，译文重建正确）、(1.4.27.2)、$J\to I$ 的复合条件（$R\le T$、$I,R$ 在 $Q(T)$ 中横截、$\inf\{I,R\}=S$）、$\gamma_s$ 的属空间、$\mathbb{Z}$-分次 $P^c_I(\{L_i\},M)^n$、$Q(I,m)$、$P^c_I(\{L_i\},M)^{|I|}$ 与 $0$ 次、(1.4.27.3) $\mathcal{M}^!\otimes\mathcal{L}\mathrm{ie}\to\mathcal{M}^c\to\mathcal{M}^*$；注（1.1.12）；引理 1.4.28 + 证明开头。
- **p.52**：证明余下三小节（$\cdot\otimes[\ ]$ 的 Jacobi=$\cdot$ 的结合性、$\{\ \}$ 的 Jacobi、$\{\ \}$ 以 $\cdot$ 的导子作用），□ 置于第三小节行末，与源文一致。

## 四、本次修改

### P1（4 处，$L\to\mathcal{L}$）

| # | 位置 | 页码 | 原文 | 原译 | 改后 |
|---|---|---|---|---|---|
| 1 | `01-06.tex:10`（1.4.18 例 (ii)） | p.47 | if $A$ is a commutative$^{!}$ algebra and $\mathcal{L}$ is a Lie$^*$ $A$-algebroid, then the symmetric$^{!}$ algebra $\Sym\mathcal{L}:=\Sym_A\mathcal{L}$ of the $A$-module $\mathcal{L}$ carries a unique coisson bracket $\{\ \}$ such that $\{\Sym^p\mathcal{L},\Sym^q\mathcal{L}\}\subset\Sym^{p+q-1}\mathcal{L}$, and $\{\ \}$ coincides with $[\ ]$ on $\Sym^1\times\Sym^1$ and with $\tau_{\mathcal{L}}$ on $\Sym^1\times\Sym^0$ | 若 $A$ 是交换$^{!}$ 代数，$L$ 是 Lie$^*$ $A$-代数胚，则 $A$-模 $L$ 的对称$^{!}$ 代数 $\Sym L:=\Sym_A L$ 带有唯一的 Coisson 括号 $\{\ \}$，使得 $\{\Sym^pL,\Sym^qL\}\subset\Sym^{p+q-1}L$，且 $\{\ \}$ 在 $\Sym^1\times\Sym^1$ 上与 $[\ ]$ 一致，在 $\Sym^1\times\Sym^0$ 上与 $\tau_L$ 一致 | 四个 $L$ 及 $\tau_L$ 全部改作 $\mathcal{L}$、$\tau_{\mathcal{L}}$ |
| 2 | `01-06.tex:11`（1.4.18 例 (iii) 后句） | p.47 | if $\mathcal{L}^\flat$ is a central extension of a Lie$^*$ algebroid $\mathcal{L}$ by $A$, then the twisted symmetric algebra $\Sym^\flat_A\mathcal{L}$ inherits a coisson bracket from $\Sym_A(\mathcal{L}^\flat)$ | 若 $L^\flat$ 是 Lie$^*$ 代数胚 $L$ 被 $A$ 的中心扩张，则扭对称代数 $\Sym^\flat_A L$ 从 $\Sym_A(L^\flat)$ 继承 Coisson 括号 | 改作 $\mathcal{L}^\flat$、$\mathcal{L}$、$\Sym^\flat_A\mathcal{L}$、$\Sym_A(\mathcal{L}^\flat)$（同段前句 Lie$^*$ 代数仍用罗马 $L$，未动） |
| 3 | `01-06.tex:16`（例，p.47 末起） | p.47 | For any Lie$^*$ $A$-algebroid $\mathcal{L}$ the symmetric$^{!}$ algebra $\Sym_A(\mathcal{L}[n])$ is naturally an $n$-coisson algebra whose bracket \dots coincides with $[\ ]$ on $\Sym^1\times\Sym^1$ and with $\tau_{\mathcal{L}}$ on $\Sym^1\times\Sym^0$ | 对任何 Lie$^*$ $A$-代数胚 $L$，对称$^{!}$ 代数 $\Sym_A(L[n])$ 自然地是 $n$-Coisson 代数……在 $\Sym^1\times\Sym^0$ 上与 $\tau_L$ 一致 | $L$、$\tau_L$ 改作 $\mathcal{L}$、$\tau_{\mathcal{L}}$ |
| 4 | `01-06.tex:18`（练习） | p.48 | Any $\nu\in\Hom_A(\mathcal{L},A)$ yields a degree 1 odd derivation $d_\nu$ of the algebra $\Sym_A(\mathcal{L}[1])$ \dots considered as an element of $\mathcal{C}_A(\mathcal{L})^1$ | 任何 $\nu\in\Hom_A(L,A)$ 给出代数 $\Sym_A(L[1])$ 的次数 1 奇导子 $d_\nu$……（看作 $C_A(L)^1$ 的元素……） | 改作 $\Hom_A(\mathcal{L},A)$、$\Sym_A(\mathcal{L}[1])$、$C_A(\mathcal{L})^1$ |

> 依据：p.47/p.48 的 $\mathcal{L}$ 与 $L$ 字形放大 2.2–2.6 倍后明显不同——$\mathcal{L}$ 带左下回环（花体），$L$ 为斜体罗马；且"Lie$^*$ $A$-代数胚"自 1.4.11 起在全书一律记作 $\mathcal{L}$（`01-05.tex` 共 132 处 `\mathcal{L}`，`01-04-review.md` 亦把"统一作 $\mathcal{L}$"列为已核准项）。原译把代数胚写成 $L$，与 1.4.18 例 (i)/1.4.19/1.4.23 中"Lie$^*$ 代数"的 $L$ 混同，读者会以为两处是同一类对象。

### P2（2 处）

1. `01-06.tex:2`：删去章内重复的"首现括注"。原："…上的 Lie$^*$ $A$-代数胚（Lie$^*$ $A$-algebroid）结构"；改后："…上的 Lie$^*$ $A$-代数胚结构"。依据：`01-05.tex:3` 已首现括注，`STYLE_GUIDE` 要求括注只保留第一次。
2. `01-06.tex:31`（1.4.21 (iii)）："这个子代数**规范化** $L[1],L'[-1]$" → "这个子代数**正规化** …"。依据：源文 normalizes；全书 `02-08/02-14/03-09–03-12` 均用"正规化"表示 normalize。

## 五、遗留问题（须 Lead 知悉/决定，未擅改）

1. **花体/无衬线体字母的扁平化（全书既定）**：源文 de Rham-Chevalley 代数为 $\mathcal{C}_A$、BRST 代数为 $\mathfrak{C}_{\mathrm{BRST}}$、复合张量结构为无衬线 $\mathsf{M}$；译稿统一作 $C_A$（`01-06.tex:18`、`:19`、`:20`）、$C_{\mathrm{BRST}}$（`:50`、`:60`、`:62`）、$\mathcal{M}$（`:66`、`:72`、`:74`、`:86`；`preamble.tex:92` 即 `\newcommand{\MM}{\mathcal{M}}`）。数学内容不受影响，且属全书一致处理，本块未改；若 Lead 决定恢复花体，需全书统一。
2. **"$!$-子代数"与"（$:=$…）"括注**：`01-06.tex:21` "则 $B$ 是 $A/I$ 的 $!$-子代数"直译自 "B is a $^!$ subalgebra"，与同段"$A$ 的交换$^{!}$ 代数"并存，可读性一般；同处"$B:=(A/I)^I$（$:=$ $A/I$ 的最大 $I$-不变子对象……）"以"$:=$"起首，中文略生硬。二者在 `01-03.tex:102/106`（`$!$-增广函子`）、`02-07.tex:96`、`02-13.tex:110`（`（$:=$ …）`）均有同型先例，属全书体例，故照录未改，提请 Lead 决定是否统一改写。
3. **展示型分数**：源文 (1.4.23.2) 的 $\tfrac12$ 作展示型 $1/2$，译稿用 `\tfrac12`；`00-01.tex:151`、`01-04.tex:21`、`01-05.tex:74`、`02-11.tex:171` 同用 `\tfrac12`，属既定体例，未改。

## 六、明确核过、确认不需改的"可疑点"（附证据）

| 位置 | 疑点 | 结论 |
|---|---|---|
| 本块开头的脚注 15/16 | 是否漏译 | 两锚点句（"the set$^{15}$ $\mathfrak{F}(P)$"、"$\mathcal{C}\otimes P$,$^{16}$"）在 p.46 上半，属 01-05 块正文，本块不收正确 |
| p.50 (1.4.23.2) | 源文本层作 "$\partial_c$" / "a + 1/2 b" | 放大为 $\eth_c:=\tilde\alpha+\tfrac12\tilde\beta$（花体 ð），译文 `\eth_c` 正确；$\eth$（而非 $\partial$）在 "(iii) $\eth_c$ is a unique even element…" 与 "BRST property of $\eth$ or $d$" 两处亦一致 |
| p.50 命题 1.4.24 (iii) | 量词方向 | "$\eth_c$ 是 $h(A\otimes\mathcal{Cl}_c[1])$ 中唯一 0 次偶元素，使 $[\eth_c,\ell^{(-1)}]$ 等于 $\ell^{(0)}$；$d$ 是 $A\otimes\mathcal{Cl}$ 上唯一 1 次奇导子，使 $d\ell^{(-1)}=\ell^{(0)}$"——与图一致 |
| p.49 (1.4.23.1) | $L_\dagger$ 还是 $L^\dagger$ | 图为**下标**匕首，译文 $L_\dagger$ 正确（与 1.4.16 的 $L_\dagger$ 同一记号） |
| p.51 (1.4.27.1) | 文本层 "LieIs"、属空间残缺 | 图为 $P^*_S(\{\bigotimes_{i\in I_s}L_i\},M)\otimes(\bigotimes_{s\in S}\mathcal{L}\mathrm{ie}_{I_s})$，译文重建正确 |
| p.51 $\gamma_s$ | $\otimes^{T_s}_{I_s,R_s}$ 的上下标次序 | 与图一致；属空间 $\bigotimes_{j\in J_r}K_j$（$r\in R_s$）与 $\bigotimes_{i\in I_s}L_i$、$\bigotimes_{t\in T_s}\mathcal{L}\mathrm{ie}_{J_t}$ 均正确 |
| p.51 1.4.27 | $\inf\{I,R\}=S$ 还是 $\sup$ | 图为 $\inf$；$R\le T$、$I$ 与 $R$ 在 $Q(T)$ 中横截，译文一致 |
| p.48 1.4.19 | $B:=(A/\alpha(L)A)^L$ 的上标方向 | 图为 $L$ 不变量子对象，译文 $(A/\alpha(L)A)^L$ 正确；$(A/I)^I$ 亦正确 |
| p.48 1.4.20 | $\tau^{(A)}_M$ 的属空间 | 图为 $P^*_2(\{A,M\},M)$，不是 $P^*_2(\{M,M\},M)$，译文正确 |
| p.51 (1.4.26.2) | 箭头方向 | $H^0_{\mathrm{BRST}}(L,A)_c\to\bar A^L$（右向），译文正确 |
| p.51 1.4.28 | "coisson algebra" 还是 "Lie 代数" | 原文 "Lie algebras in $\mathsf{M}^c$ are the same as coisson algebras without unit in $\mathsf{M}^{*!}$"，译文"$\mathcal{M}^c$ 中的 Lie 代数是 $\mathcal{M}^{*!}$ 中无单位的 Coisson 代数"正确 |
| p.48 练习句 | "当且仅当"方向 | "compatible iff $\nu$ is closed" → 译文"相容，当且仅当……是闭的"，方向正确 |
| p.52 注 | "By 1.1.12 … uniquely determined by … together with the $\mathbb{Z}$-grading" | 译文"由……与 $P^c$ 上的 $\mathbb{Z}$-分次唯一确定"，与图一致 |
| 1.4.18 (ii) | 原书 $\Sym\mathcal{L}$ 无空格 | 源文即排作 $\mathrm{Sym}\,\mathcal{L}$（无 `\,`），译文照录，非漏排 |
| "c operations" | 是否应译"复合运算" | `STYLE_GUIDE` 规定 $c$ 为复合张量范畴的固定符号，译文"在自然的方式下复合……$c$-运算"保留 $c$，合规 |
| 术语 | Coisson 代数/括号、BRST 约化/微分/荷/性质、Clifford 代数、中心扩张、中心化子、对称代数、复合张量范畴、伪张量结构、Lie$^*$ 代数胚 | 与 `术语表.tsv` 一致；"hamiltonian reduction 哈密顿约化""coisson module Coisson 模""Schouten-Nijenhuis 括号"表内缺，译法类推合理，建议 Lead 补入术语表 |

## 七、覆盖率

| 项 | 覆盖 |
|---|---|
| 编号段落 | 11/11（1.4.18、1.4.19、1.4.20、1.4.21、1.4.22、1.4.23、1.4.24、1.4.25、1.4.26、1.4.27、1.4.28），逐段与源文对齐，无合并、无省略 |
| 无编号小节 | 6/6（注 p.47、例 p.47、注 p.47–48、例 p.48、练习 p.48、注 p.51） |
| 证明 | 4/4（1.4.22、1.4.24、1.4.25、1.4.28），每段与源文句序一致 |
| 公式 | 9/9（8 个带号 + 1 个无号行间式）；公式内符号、上下标、正负号、箭头方向逐条对照页面图 |
| 脚注 | 5/5（17–21） |
| 页 | 7/7（p.46–p.52） |
| 术语 | 本块出现的表内术语 100% 比对；首现括注 1 处（Coisson 代数）保留 |
