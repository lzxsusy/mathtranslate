# 02-04 块译校报告

## 一、基本信息

| 项 | 值 |
| --- | --- |
| 作品 | SY02-81《手征代数》(Beilinson–Drinfeld, *Chiral Algebras*) |
| 块号 | 02-04 |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\02-04.txt` |
| 源文件规模 | 569 行 / 23846 字节（UTF-8） |
| 原书印刷页 | p.76 – p.84（共 9 页） |
| 对应 PDF 页 | p.78 – p.86（PDF = 印刷页 + 2） |
| 页面图 | `C:\Users\admin\Downloads\bd_src\pages\p078.png` … `p086.png`（九页全部逐页比对） |
| 产物 | `C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\02-04.tex`（214 行 / 28231 字节） |
| 块首形态 | 续块，直接从 `\srcnum{2.2.15.}` 起（源文首行 `2.2.15. According to 2.2.13, ...`），不写 `\chapter`、不写 2.2 节标题（"2.2 复合张量结构"已在 02-02 块起节）；本块中途在 p.79 写 `\section{\texorpdfstring{$D_X$}{D\_X}-概形}` |
| 块尾 | 源文止于 2.3.11 引理证明末的 `... implies the desired descent property. □`（p.84 页中），译文止于该 □；2.3.12 起属 02-05 块，本块未越界 |

自检结果：`grep -c '\srcnum'` = **17**（与任务书一致）；`grep -c '^% \[p\.'` = **9**（与页数一致）；花括号 616/616 配平；`\begin`/`\end` 13 对全部配对（`equation*` 12 + `aligned` 1）；无 Markdown 围栏、无 `\documentclass`、无 `\newcommand`/`\label`/`\ref`/`\cite`。

## 二、编号段落清单（17 段）

| # | 编号 | 位置 | 内容 |
| --- | --- | --- | --- |
| 1 | 2.2.15. | p.76 | $\mathcal{H}om^*(L,M)=\underline{\operatorname{Hom}}_{D_X}(L,M\otimes D_X)$、求值 $*$-配对 $\varepsilon$、复合 $c$ |
| 2 | 2.2.16. | p.77 | $\mathcal{E}nd^*(M)$、$M^\circ$、配对 $\langle\,\rangle$；注 (i) $(D_X)^r$ 与 $M^\circ=\underline{\operatorname{Hom}}_{D_X}(M^\ell,D_X)$；注 (ii) ${}_DF$、$F_D$ |
| 3 | 2.2.17. | p.77 | 整体对偶：$V,V^\circ$、迹态射、配对 (2.2.17.1)、引理与证明、非紧合情形、族情形 |
| 4 | 2.2.18. | p.78 | 对偶函子的伪张量延拓、增广函子 $h^!$、对偶链的注 |
| 5 | 2.2.19. | p.78 | 关于增广函子的注、复合态射、嵌入 $h_{IJ}$、引理（微分子空间）与证明 |
| 6 | 2.2.20. | p.78–79 | 技术引理 (i)(ii)(iii) 及证明、$\hat h_I(\varphi)_x$ 的连续延拓、$\tilde h_x$ 的注 |
| 7 | 2.3.1. | p.80 | 交换 $D_X$-代数、$D_X$-概形、$\mathcal{C}omu_D(X)$、$\mathcal{S}ch_D(X)$、代数 $D_X$-空间、微分方程的注、$\mathcal{C}omu^!(X)$ |
| 8 | 2.3.2. | p.80 | jet 概形：遗忘函子 $o$ 与伴随 $\mathcal{J}$、$\mathcal{J}R$ 的显式构造、$(\mathcal{J}Z)_{D(X)}\cong Z(X)$ |
| 9 | 2.3.3. | p.81 | $\mathcal{J}R$ 的另一种描述（$\mathcal{O}_{X(n)}$）、引理 (2.3.3.1) 与证明、jet 概形的 $k$-点、étale 局部化的注 |
| 10 | 2.3.4. | p.81 | 微分算子环 $A^\ell[D_X]$ 及其泛性、$A^\ell\otimes_{\mathcal{O}_X}D_X\cong A^\ell[D_X]$、$\mathcal{O}_Y[D_X]$ |
| 11 | 2.3.5. | p.81–82 | $A^\ell[D_X]$-模、$\mathcal{M}^\ell(X,A^\ell)$、$f^*$/$f_\cdot$、平坦下降、$Y$ 上的范畴与层、标准等价、$\mathcal{O}_Y[D_X]$-模上的 $*$ 运算 |
| 12 | 2.3.6. | p.82 | 定理：仿射 $D_X$-概形上 $\mathcal{O}_Y[D_X]$-模投射性的局部性 |
| 13 | 2.3.7. | p.82 | 有限生成情形的证明（诱导模、$\underline{\operatorname{Hom}}(P,N)$ 的拟凝聚性与无环性） |
| 14 | 2.3.8. | p.82–83 | 无有限生成假设：Grothendieck 猜想、Raynaud–Gruson、Mittag-Leffler 条件 |
| 15 | 2.3.9. | p.83 | 引理（平坦即整体平坦）与证明 |
| 16 | 2.3.10. | p.83 | $Y$-局部投射、向量 $D_X$-丛 |
| 17 | 2.3.11. | p.83–84 | 增广复合张量结构、operad $\mathcal{B}^{*!}_A$、基变换 (2.3.11.1)、$f_\cdot$ (2.3.11.2)、局部性引理与证明 |

## 三、页标记（9 个）

`% [p.76]` `% [p.77]` … `% [p.84]`，每页起始独占一行，与源文 `% ===== PDF page N (printed N-2) =====` 一一对应。三处页边界落在句中，均按"页标记独占一行、正文接续"处理，不拆句：

- p.78 → p.79：落在 2.2.20 引言的末句与 `\bdhead{引理.}` 之间。
- p.79 → p.80：落在 `...* 运算在` ／ `2.3.11–2.3.12 中讨论...` 之间（源文原样断句）。
- p.81 → p.82：落在 2.3.5 的 `...其中` ／ `$f^*M:=B^\ell\otimes_{A^\ell}M$` 之间。
- p.83 → p.84：落在 2.3.11 证明的 `...把下降数据` ／ `与运算 $\psi\in\ldots$ 等同起来` 之间。

## 四、编号公式（12 个，全部 `\begin{equation*}\tag{…}`）

| 标签 | 内容 | 核对方式 |
| --- | --- | --- |
| (2.2.15.1) | $c\in\mathcal{P}^*_2(\{\mathcal{H}om^*(L,M),\mathcal{H}om^*(K,L)\},\mathcal{H}om^*(K,M))$ | 页面图 p078 |
| (2.2.16.1) | $(F_D)^\circ=(F^*\otimes\omega_X)_D,\quad({}_DF)^\circ=(F^*)_D$ | 页面图 p079 |
| (2.2.17.1) | $R\Gamma_{DR}(X,V^\circ)\otimes R\Gamma_{DR}(X,V)\to k[-n]$ | 页面图 p079 |
| (2.2.17.2) | $(V^\circ)_{const}\xrightarrow{\sim}H^0_{DR}(X,V)^*\otimes\omega_X$ | 页面图 p079 |
| (2.2.19.1) | $h_{IJ}:\mathcal{P}^*_{I\sqcup J}(\{L_i,A_j\},M)\hookrightarrow\operatorname{Hom}(\bigotimes_Jh(A_j),\mathcal{P}^*_I(\{L_i\},M))$ | 页面图 p080 |
| (2.2.20.1) | $\varphi(L_{i_0\xi}\boxtimes(\boxtimes_{i\ne i_0}L_i))\subset\Delta^{(I)}_*M_\xi$ | 页面图 p081 |
| (2.3.1.1) | $\mathcal{C}omu^!(X)\xrightarrow{\sim}\mathcal{C}omu_D(X)$ | 页面图 p082 |
| (2.3.2.1) | $o:\mathcal{C}omu_D(X)\to\mathcal{C}omu(X),\quad\mathcal{S}ch_D(X)\to\mathcal{S}ch(X)$ | 页面图 p082 |
| (2.3.2.2) | $\mathcal{C}omu(X)\to\mathcal{C}omu_D(X),\quad\mathcal{S}ch(X)\to\mathcal{S}ch_D(X)$ | 页面图 p082 |
| (2.3.3.1) | $\operatorname{Hom}(\mathcal{J}R,B)=\varprojlim\operatorname{Hom}(\mathcal{O}_{X(n)}\otimes_{\mathcal{O}_X}R,\ B\otimes_{\mathcal{O}_X}\mathcal{O}_{X(n)})$ | 页面图 p083 |
| (2.3.11.1) | $f^*:\mathcal{M}(X,A^\ell)^{*!}\to\mathcal{M}(X,B^\ell)^{*!}$ | 页面图 p085 |
| (2.3.11.2) | $f_\cdot:\mathcal{M}(X,B^\ell)^*\to\mathcal{M}(X,A^\ell)^*$ | 页面图 p085 |

另有 5 处无编号行间公式（`\[ … \]`），其中 2.2.18 的对偶链用 `aligned` 排三行：

1. p.76：$\mathcal{H}om^*(L,M)=\underline{\operatorname{Hom}}_{D_X}(L,M\otimes_{\mathcal{O}_X}D_X)\in\mathcal{M}(X)$。
2. p.76：复合 $c$ 的展开 $\underline{\operatorname{Hom}}(L,M\otimes D_X)\otimes_k\underline{\operatorname{Hom}}(K,L\otimes D_X)\to\underline{\operatorname{Hom}}(K,(M\otimes D_X)\otimes D_X)=\underline{\operatorname{Hom}}(K,M\otimes D_X)\otimes D_X$。
3. p.78：2.2.18 的三行对偶链（$\operatorname{Hom}({}_DG^*,\otimes({}_DF^*_i))=\cdots=\operatorname{Hom}(\boxtimes F_{iD},\Delta^{(I)}_*G_D)$）。
4. p.78：2.2.19 证明中把 $\mathcal{P}^*_{I\sqcup J}$ 单射映入的两个 $\operatorname{Hom}$ 等式。

本块**无图、无表、无交换图**（源文此处无 tikzcd 场景，故未用 `tikzcd`，也未留 `DIAGRAM-*` 标记）。

## 五、脚注（7 条，编号 35–41）

源文 p.76 页脚尚有 33、34 两条，但附于 2.2.14（属 02-03 块），本块未译。

- 35（p.76）：记号参见 2.2.13。
- 36（p.77）：第二个等式中按通常方式把左右 $D$-模等同。
- 37（p.77）：只需对 $V=D_X$ 验证。
- 38（p.77）：$H^0_{DR}(X,V)^*$ 视为射有限维向量空间。
- 39（p.78）：只需对 $M=D_X$ 验证。
- 40（p.78）：由 2.2.8，$h$ 非退化。
- 41（p.82）：$f$ 在 $\mathcal{M}^\ell(X)$ 中忠实平坦 $\iff$ 作为 $\mathcal{O}_X$-代数态射忠实平坦。

编号用 `\footnote` 自动生成，未手写 35–41（与全书其他块一致，页脚序号由 LaTeX 顺序控制）。

## 六、术语处理

严格按已冻结的 `工程文件\术语表.tsv`，未改动任何条目。本块首现括注：

| 英文 | 处理 |
| --- | --- |
| pseudo-tensor functor | 伪张量函子（pseudo-tensor functor）（2.2.18，p.78） |
| augmentation functor | 增广函子（augmentation functor）（2.2.18，p.78） |
| compound tensor structure | 复合张量结构（compound tensor structure）（2.3.11，p.83） |
| commutative $D_X$-algebra | 交换 $D_X$-代数（commutative $D_X$-algebra）（2.3.1，p.80） |
| $D_X$-scheme | $D_X$-概形（$D_X$-scheme）（2.3.1，p.80） |
| jet scheme | jet 概形（jet scheme）（p.79 节引言处首见括注，2.3.2 起径用） |
| operad | operad（运算元）（2.3.11，p.83，首见括注；其后径用 operad） |
| vector $D_X$-bundle | 向量 $D_X$-丛（vector $D_X$-bundle）（2.3.10，p.83） |

沿用既有条目：D-module → D-模、coherent → 凝聚的、quasi-coherent → 拟凝聚、induced module → 诱导模、augmentation → 增广、section → 截面、horizontal → 水平、projective → 投射、presentable/presented → 表示、trace morphism → 迹态射（02-03 块 p.70 已首现括注，本块不再括注）。

固定不译（照 `STYLE_GUIDE` 第 5 节）：étale、jet、operad、Mittag-Leffler、fpqc、Serre、Grothendieck、Raynaud–Gruson、Kaplansky、Euler–Lagrange、Hopf。人名与文献标签 `[G] [V] [DF] [Z] [Gr1] [RG] [Ka]` 保留原样。

表中无对应项、本块暂定者（**待统稿决定是否补录术语表**）：

| 英文 | 暂定中译 |
| --- | --- |
| integrable connection | 可积联络 |
| algebraic $D_X$-space | 代数 $D_X$-空间 |
| commutative unital algebra | 交换含幺代数 |
| differential equation system | 微分方程组 |
| coordinate system | 坐标系 |
| essential image | 本质像 |
| formally smooth | 形式光滑 |
| ring of differential operators with coefficients in $A^\ell$ | 系数在 $A^\ell$ 中的微分算子环 |
| quasi-coherent as $\mathcal{O}_X$-modules | 作为 $\mathcal{O}_X$-模拟凝聚 |
| faithfully flat descent | 忠实平坦下降 |
| sheaf of categories | 范畴的层 |
| acyclic (for $\underline{\operatorname{Hom}}(P,N)$) | 无环的 |
| finite left resolution | 有限左消解 |
| directed ordered set | 有向序集 |
| Mittag-Leffler condition | Mittag-Leffler 条件 |
| proper | 紧合 |
| cohomology with compact supports | 紧支集上同调 |
| differential operator (w.r.t. variables) | 微分算子（关于…变量） |
| formal neighborhood | 形式邻域 |

## 七、存疑与处理说明

1. **(2.2.15.1) 之后的复合式末项**：源文为 $\underline{\operatorname{Hom}}(K,(M\otimes D_X)\otimes D_X)=\underline{\operatorname{Hom}}(K,M\otimes D_X)\otimes D_X$，两端看似不对称（左端 $\underline{\operatorname{Hom}}$ 内是 $(M\otimes D_X)\otimes D_X$，右端是 $\underline{\operatorname{Hom}}(K,M\otimes D_X)\otimes D_X$）。已放大页面图核对（`bd_src\crop\c1.png`），原书确实如此，**照录未改**。
2. **$M\otimes D_X=M\otimes_{D_X}\mathcal{B}^*_{\{1,2\}}$**（p.76）：等式右端张量积的下标经放大确认为 $D_X$（非 $\mathcal{O}_X$），照录。
3. **2.2.18 对偶链首项的 $\operatorname{Hom}$ 无下标**（其余各项分别带 $\mathcal{O}_X$、$\mathcal{O}_{X^I}$ 或无限定），照录；链中 $(\Delta^{(I)}\cdot G)_D$ 的"$\cdot$"按源文排为 `\Delta^{(I)}\cdot G`，与 02-03 报告的存疑第 4 条相呼应（源文 $\Delta^{(I)*}$／$\Delta^{(I)\cdot}$ 确有区分）。
4. **2.2.17 的 $(V^\circ)_{const}$**：源文下标是正体 `const`，排为 `_{const}`；$V^\circ$ 用 `^\circ`（同 2.2.16 的 $M^\circ$）。
5. **2.2.19 证明中 $\operatorname{Tr}$ 的分解**：$M\otimes_{D_X}\mathcal{B}^*_{I\sqcup J}\to M\otimes_{D_X}\mathcal{B}^*_{I\sqcup J}\otimes_{D_X^{\otimes J}}\mathcal{O}^{\otimes J}_X=M\otimes_{D_X}\mathcal{B}^*_I$，最后一步下标经放大（`c2.png`）确认为 $D_X^{\otimes J}$，照录。
6. **2.3.11 的 operad 名**：源文为 $\mathcal{B}^{*!}_A$（星号后接叹号，均为上标），放大核对（`c3.png`）后照录，未写成 $\mathcal{B}^{!*}_A$。
7. **2.3.5 的 $\mathcal{M}^\ell(\operatorname{Spec}A^\ell)=\mathcal{M}^\ell(X,A)$ 与 $\mathcal{M}(\operatorname{Spec}A^\ell)=\mathcal{M}(X,A^\ell)$**：两式右端一个用 $A$、一个用 $A^\ell$，源文如此，照录未"对齐"。
8. **2.3.2 中 $\mathcal{J}R$ 的生成元关系**：源文为 $\partial(1\otimes r_1\cdot1\otimes r_2-1\otimes r_1r_2)\in\operatorname{Sym}^2(D_X\otimes_{\mathcal{O}_X}R)+D_X\otimes_{\mathcal{O}_X}R$ 与 $\partial(1\otimes1_R-1)\in D_X\otimes R+\mathcal{O}_X$，后一式两项的下标与前一式不完全对称，源文如此，照录。
9. **2.2.19 引理的 $(\ast)$ 条件**：源文用 `(∗)`（U+2217）；为遵守"正文不用 Unicode 数学符号"，排为 `$(\ast)$`，正文引用处同改。
10. **2.3.9 引理证明**：源文 "M has a finite left resolution consisting of globally flat $\mathcal{O}_Y[D_X]$-modules (indeed, M is $\mathcal{O}_Y$-flat, so the canonical resolution $(DR(M))_D$ has the required property)"，括号内为论据而非断言，译文保留括号结构。
11. **块边界**：p.76 页首的 `2.2.14`、`(2.2.14.1)` 与脚注 33、34 属 02-03 块，本块一律未译；p.84 页中 `2.3.12` 起属 02-05 块，本块止于 2.3.11 证明的 □。故本块与 02-03 共享页标记 `p.76`、与 02-05 共享 `p.84`，合并时若出现连续两个同名页标记注释，属预期。

## 八、编译验证（重要环境提示）

为验证 LaTeX 合法性，用同目录 `preamble.tex` 建了一个仅含本章的临时 wrapper（`\input{preamble}` + `\input{chapters/02-04}`）以 `xelatex` 编译，结果：

- **退出码 0，无 `!` 错误，0 个 Overfull hbox，0 个 Missing character**，5 个 Underfull hbox（正常中文断行），输出 7 页。
- 临时文件已全部删除，未在 `源码/` 留下任何中间产物。
- 首版 `\section{$D_X$-概形}` 触发 3 条 hyperref "Token not allowed in a PDF string" 警告，已改为 `\section{\texorpdfstring{$D_X$}{D\_X}-概形}`，警告清除、书签仍为 "D_X-概形"。

**环境问题（非本块引入，请统稿者注意）**：本机 MiKTeX 的 `xelatex + ctexbook(fontset=fandol)` 产出的 PDF **不含任何 CJK 字形**——`pdffonts` 只见 Latin Modern/CM 字体，无 Fandol；`pdftotext` 抽不到中文。用最小测试文档（三行 ctexbook + "中文测试"）复现同样现象，且现有 `main.pdf` 亦如此（其 p.5 只抽得到 "chiral algebra / coisson" 等英文词）。`kpsewhich FandolSong-Regular.otf` 能找到字体文件，故疑为字体嵌入失败。**结论：本块无法用 PDF 目视校对，改以逐页比对页面图 p078–p086 核对全部公式**；但统稿者若也依赖 PDF 目视检查，需先修复字体环境。

## 九、自检汇总

| 检查项 | 命令 | 结果 |
| --- | --- | --- |
| 编号段落数 | `grep -c '\srcnum' 02-04.tex` | 17（任务书 17）✓ |
| 页标记数 | `grep -c '^% \[p\.' 02-04.tex` | 9（任务书 9）✓ |
| 花括号配平 | 计数 | 616 / 616 ✓ |
| `$` 配平 | 计数 | 1114（偶数）✓ |
| `\begin`/`\end` | 计数 | 13 / 13 配对 ✓ |
| 编号公式 | `grep -c '\tag'` | 12，标签与源文逐字一致 ✓ |
| 禁用命令 | 扫描 | 无 `\documentclass`/`\newcommand`/`\label`/`\ref`/`\cite`/代码围栏 ✓ |
| Unicode 数学符号 | 扫描 | 仅余 `é`(étale)、`–`（区间号）、中文标点，无 `→ ≤ ⊗` 等 ✓ |
| 中文汉字数 | 统计 | 3560 |
