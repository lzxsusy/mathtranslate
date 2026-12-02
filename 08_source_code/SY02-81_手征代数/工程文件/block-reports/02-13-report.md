# 02-13 块 交付报告

## 一、基本信息

| 项 | 值 |
|---|---|
| 块号 | 02-13（第 2 章 2.8.17 – 2.9.2） |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\02-13.txt`（534 行，UTF-8） |
| 原书页范围 | 印刷页 140–147（PDF 页 142–149；页面图 `pages\p142.png`–`p149.png` 逐页核对过） |
| 块首 | `2.8.17. Tate structures on the jet scheme of a flag space. We change notation: …`（编号段起，故直接 `\srcnum`，无 `\chapter`） |
| 块尾 | `We leave it to the reader to check the compatibilities. □`（2.9.2 证明末） |
| 译文 | `源码\chapters\02-13.tex`（162 行，21506 字符 / 29678 字节，UTF-8） |
| 中文字数 | 汉字 3558（不含标点、公式与 LaTeX 命令） |
| 编号段落 | 3 个 `\srcnum`：2.8.17.、2.9.1.、2.9.2.（任务书要求 3 ✓） |
| 页标记 | 8 个（p.140–p.147 各一行 `% [p.N]`） |
| 带号公式 | 8 个：(2.8.17.1)(2.8.17.2)(2.8.17.3)(2.8.17.4)(2.9.1.1)(2.9.2.1)(2.9.2.2)(2.9.2.3)，均 `\begin{equation*}\tag{…}` |
| 无编号显示式 | 1 个（2.9.2 证明末「乘以 $t$ 的算子」复合式，`\[ … \]`，与兄弟块一致） |
| 脚注 | 7 条（原书 120–126），全部用 `\footnote` 就地放置，编号自动重排为 1–7 |
| 节标题 | `\section{Harish-Chandra 情形与 c-栈情形}`（第 2.9 节，编号由 LaTeX 自动生成） |
| 行内小标题 | 10 个 `\bdhead`：注.×3、定理.、证明.×2、例.×2、练习.、命题. |

## 二、自检结果

```
$ grep -c '\\srcnum' 02-13.tex                             → 3   （任务书要求 3 ✓）
$ grep -o '% \[p\.[0-9]*\]' 02-13.tex | sort -u | wc -l    → 8   （任务书要求 8 ✓，无重复）
$ grep -c '```' 02-13.tex                                  → 0   （无 Markdown 围栏 ✓）
$ \begin / \end                                            → 8 / 8 （配平 ✓）
$ 花括号 { }（剔除 \{ \} 与 % 注释后计数）                  → 净深度 0（配平 ✓）
$ 每行未转义 $ 个数                                        → 全部为偶数（行内公式定界配对 ✓）
$ 双反斜杠命令 \\cmd                                       → 0   （反斜杠均单写 ✓）
$ \footnote                                                → 7   （原书 120–126 ✓）
$ \begin{equation*}/ \tag                                  → 8 / 8 ✓
```

`srcnum` 清单（按出现顺序）：`2.8.17. 2.9.1. 2.9.2.`

页标记清单（按出现顺序）：`140 141 142 143 144 145 146 147`。

## 三、编译验证

用临时壳 `源码\test_0213.tex`（`\input{preamble}` + `\chapter{D-概形的几何}` + `\input{chapters/02-13}` + `\end{document}`）xelatex 编译两遍：

```
Output written on test_0213.pdf (6 pages).
错误（! 开头）: 0    Overfull/Underfull: 0    Warning: 0
```

- 该壳里章节号显示为「第 1 章」，并入 `main.tex`（02-01 的 `\chapter{D-概形的几何}` 起第 2 章）后即为「2.9 Harish-Chandra 情形与 c-栈情形」。
- 已抽页渲染核对首页与末页：(2.8.17.1) 双同构一行带右编号、脚注 1–2 落在页脚、末页 `\hfill$\square$` 定位正常、`\[ … \]` 复合式居中。
- 编译产物 `test_0213.*` 与临时渲染图已删除，不留在工程目录里。

## 四、公式与版式重建说明

文本层对公式打散严重，下列各处按页面图逐字重建（编号与源文完全一致）：

1. **(2.8.17.1)**（p.141）：两个同构同处一行，`\qquad` 分隔，右侧只挂一个 `\tag{2.8.17.1}`——原书即如此排版。
2. **(2.8.17.2)**（p.141）：$H^1(Q,\Omega^1_Q)\otimes\omega_X\xrightarrow{\sim}(R^1p_*h(\Omega^1_{\mathcal{J}Q/X}))^{G_X}$，右端括号用 `\bigl(…\bigr)` 包住上标。
3. **(2.8.17.3)**（p.141）：$(R^2p_*h(DR_{\mathcal{J}Q/X})_{[1,2)})^{G_X}\longrightarrow R^1p_*h(\Omega^1_{\mathcal{J}Q/X})^{G_X}$，跨页（p.141→p.142），续句放在 `% [p.142]` 之后另起行。
4. **(2.8.17.4)**（p.142）：$M_X\to T_X\to \mathrm{Tate}(\mathcal{J}Q)^{\mathcal{J}G}_X$，朴素箭头，无标签。
5. **(2.9.1.1)**（p.145）：三对象同构链 $\mathcal{M}^\ell(R,\mathcal{L})\xrightarrow{\sim}\mathcal{M}(R,\mathcal{L})\xleftarrow{\sim}\mathcal{M}^r(R,\mathcal{L})$，第二个箭头书中是**从右向左**的 `\xleftarrow`。
6. **(2.9.2.1)**（p.146）：$\operatorname{Sym}\mathcal{L}\twoheadrightarrow\operatorname{gr}^\cdot U(\mathcal{L})$，用 `\twoheadrightarrow` 表满射。
7. **(2.9.2.2)**（p.147）：$\mathcal{O}_X[t]\oplus U_t\mathcal{L}_t\xrightarrow{\sim}U_t$。
8. **(2.9.2.3)**（p.147）：$H^{-1}\mathcal{C}^{(a)\prime}\xrightarrow{\ d\ }(U_t\mathcal{L}_t)^{(a)}$，$d$ 写在箭头上方。
9. **无编号式**（p.147）：$\cdot t$ 算子的复合 $U_t^{(a-1)}\xleftarrow{\sim}H^{-1}\mathcal{C}^{(a-1)\prime}\oplus t^{a-1}\mathcal{O}_X\xrightarrow{\ t\ }H^{-1}\mathcal{C}^{(a)\prime}\oplus t^a\mathcal{O}_X$，用 `\[ … \]`（兄弟块 02-03/02-05/02-06 亦如此）。
10. **符号与字体**：$\mathcal{P}^{cl}(\Theta_{\mathcal{J}Q})_X$、$\mathcal{E}(\Theta_{\mathcal{J}G})^\flat$、$\mathrm{Tate}(\mathcal{J}Q)^{\mathcal{J}G}_X$、$\tilde{\mathfrak b}^{\flat/2}_{\mathcal{D}}$、$\mathfrak{b}^{\flat+\sharp}_{\mathcal{D}}$、$\mathfrak{h}^\mu_{\mathcal{D}}$、$\tau'^{\tilde\flat/2}_\Theta$、$\mathcal{C}^{pois}(R)$、$\mathcal{C}^{\ell/r}_R(\mathcal{L},M)$ 全部按书；Lie$^*$ 写法与 02-05 以后各块统一（`Lie$^*$`）。
11. **带尖括号/圆圈的上标**：$(\mathfrak{n}_{\mathcal{D}})^\circ$（书作 n_D^∘）、$\mathcal{L}^\diamond$（书作 ℒ^◊）按图。

## 五、原文疑误与保留原样

1. **p.146 `ℳ^ℓ(X, R)`**：该处上下文是任意概形/代数空间 $X$，正确对象显然是 $\mathcal{M}^\ell(X,\mathcal{L})$（同句后半即作 $\mathcal{M}^r(X,\mathcal{L})$）。已**静默订正**为 $\mathcal{L}$（唯一一处改动原文符号），特此记录。
2. **p.145 `复形 𝒞^ℓ_R(P)`**：书中把 $\mathcal{C}^\ell_R(\mathcal{L},P)$ 缩写成 $\mathcal{C}^\ell_R(P)$，同段后文又写全。**照录**，未改。
3. **p.144 左右模条件**：`(fl)n = l(fn)` 里右模用哑变量 $n$（前面用 $m$），书即如此。**照录**。
4. **p.144 注 (ii)**：`…which is O_X-quasi-coherent Θ_X is` 是原书残句（疑为 `provided Θ_X is`）。按「只要 $\Theta_X$ 是 $\mathcal{O}_X$-拟凝聚的，它就是 $\mathcal{O}_X$-拟凝聚的」处理。
5. **p.144 路线图**：`In 2.9.11 we show …` 与 `In 2.9.11 we formulate …` 原书把 2.9.11 写了两遍（后者应为 2.9.12）。**照录**，未改编号。
6. **2.9.1 与 2.9.2 是行内编号小标题**（`2.9.1. Lie algebroids and modules over them.`），沿用兄弟块 `\srcnum{…}\textbf{…}` 的写法，标题加粗、接排正文。
7. **p.147 末的 2.9.3、2.9.4** 属下一块，本块在 2.9.2 证明的 `□` 处收尾。

## 六、术语处理（术语表冻结，全部照表）

- 照表：李代数胚（Lie algebroid）、包络代数、标准滤过/环滤过、分次的、拟凝聚、增广复合张量范畴、复合张量范畴、主齐性空间、归纳概形、旗流形/旗空间、锚映射、终对象、Borel 子群、Cartan 群、Poincaré-Birkhoff-Witt、Poisson 代数、Koszul 复形、de Rham 复形、Chevalley。
- 首现加英文：旗空间（flag space）、主齐性空间（torsor）、李代数胚（Lie algebroid）、锚映射（anchor map）、包络代数（enveloping algebra）、增广复合张量范畴（augmented compound tensor category）、商叠（quotient stack）、c-栈（c-stack）、单可迁（simply transitive）、形式球（formal ball）、归纳概形（ind-scheme）、双主齐性空间（bitorsor）、$L$-刚性化（$L$-rigidification）、诱导的左、右模（induced left and right modules）、标准滤过（standard filtration）、平坦（flat）。
- 固定不译照 STYLE_GUIDE：Tate、Harish-Chandra、Miura、oper、operad、Koszul、Poincaré-Birkhoff-Witt、Borel、Cartan、Langlands、Gelfand-Kazhdan（作者名）、étale、jet、pro、Poisson、Picard、Chevalley、de Rham。
- 新术语候选（术语表未收，供后续登记）：旗空间、jet 概形、幂零根（nilradical）、Miura oper、双主齐性空间、形式坐标系（formal coordinate system）、diffiety（不译，脚注说明）、$L$-刚性化、标准滤过、增广。
- 星号与上标系统：Lie$^*$ 代数、Lie$^*$ 代数胚、$\mathfrak{g}_{\mathcal{D}}$、$\Theta_{\mathcal{J}Q}$、$\mathcal{P}^{cl}$ 一律保留原书字形；`diffieties`/`Dimension` 在脚注中保留英文原词并加中文说明。

## 七、已知取舍

1. **页标记位置**：p.141、p.142、p.147 三处页码落在段落中间（原书分页即在句中），标记单独成行置于断点处，不切断任何句子成分。
2. **跨页公式 (2.8.17.3)**：箭头本体在 p.141 页末，解释从句「（它来自投影 …）」在 p.142 页首，按原书分页拆开，语义完整。
3. **证明末 `\hfill$\square$`**：2.8.17 与 2.9.2 证明末均按兄弟块写法 `\hfill$\square$`；2.9.2 的 □ 落在末句同一行右侧，与书一致。
4. **p.143 练习的长脚注**（原书 122，含 $\mathcal{P}^{cl}(\Theta_{\mathcal{J}Q})^{Aff}_X=0$ 的提示）整条译出，未压缩。
5. 长段落（如 p.144 的 2.9.1–2.9.11 路线图）保持整段不拆，读者可读性优先；编译无 overfull。

## 八、未纳入的内容

- **2.8.16 及以前**属 02-12 块；本块起于 `2.8.17.`。
- **2.9.3（线丛 $\omega_{\mathcal{L}}$ 与左右模范畴等价）、2.9.4（复合张量结构）及以后**属下一块（02-14），本块止于 p.147 的 `□`。
- 原书脚注 119（若有）在 p.140 之前，未重复；本块脚注为 120–126 共 7 条。
