# 02-11 块 交付报告

## 一、基本信息

| 项 | 值 |
|---|---|
| 块号 | 02-11（第 2 章 2.7.10 – 2.8.10） |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\02-11.txt`（548 行，23690 字节） |
| 原书页范围 | 印刷页 127–134（PDF 129–136，页面图 `pages\p129.png`–`p136.png` 全部核对过） |
| 块首 | `2.7.10. The local duality. …`（p.127 页中起；该页页首的证明尾与 `REMARK` 属 02-10 块，本块未重复） |
| 块尾 | `… The cocycle ζ for these χn's coincides with ζ for χ, µ from 2.8.8.`（p.134 页中；源文件第 548 行即止于此） |
| 译文 | `源码\chapters\02-11.tex`（208 行，23118 字符，31292 字节，UTF-8） |
| 中文字数 | 汉字 3572（不含标点与公式） |
| 编号段落 | 16 个 `\srcnum`：2.7.10–2.7.14（5）+ 节号行 `2.8.`（1）+ 2.8.1–2.8.10（10），见第五节 |
| 页标记 | 8 个（p.127–p.134 各一行 `% [p.N]`，置于行首） |
| 带号公式 | 9 个：(2.7.10.1)、(2.7.12.1)、(2.7.14.1)、(2.7.14.2)、(2.7.14.3)、(2.7.14.4)、(2.8.3.1)、(2.8.4.1)、(2.8.6.1)，均用 `\begin{equation*}\tag{…}` |
| 无号公式 | 4 个：本书中 ζ0、ζ1、ζ2 分作三个独立显示式（p.133），ψᵃₙ 一个（p.134） |
| 脚注 | 9 条（原书 103–111，自动重排为 1–9） |
| 交换图 | 无（本块不含图式） |
| 节标题 | `\section{Tate 结构与特征类}`（第 2.8 节，p.129 页中插入，编号由 LaTeX 自动生成） |

## 二、自检结果

```
$ grep -c '\\srcnum' 02-11.tex                                  → 16   （任务书要求 16 ✓）
$ grep -o '% \[p\.[0-9]*\]' 02-11.tex | sort -u | wc -l         → 8    （任务书要求 8 ✓，且与总数相等，无重复）
$ grep -c '```' 02-11.tex                                       → 0    （无 Markdown 围栏 ✓）
$ 花括号 { }                                                    → 775 / 775 （配对 ✓）
$ \begin / \end                                                  → 13 / 13  （配对 ✓）
$ `\\` 双反斜杠                                                  → 0        （全文无反斜杠成对书写 ✓）
$ $ 符号个数                                                    → 1156（偶数，行内公式定界配对 ✓）
$ \begin{equation*} / \tag                                      → 13 / 9   （9 个带号 + 4 个无号 ✓）
$ \footnote                                                     → 9        （原书 103–111 ✓）
```

`srcnum` 清单（按出现顺序）：
`2.7.10. 2.7.11. 2.7.12. 2.7.13. 2.7.14. 2.8. 2.8.1. 2.8.2. 2.8.3. 2.8.4. 2.8.5. 2.8.6. 2.8.7. 2.8.8. 2.8.9. 2.8.10.`

页标记清单（按出现顺序）：`127 128 129 130 131 132 133 134`。

## 三、编译验证

用临时壳 `源码\test_0211.tex`（`\input{preamble}` + `\input{chapters/02-11}` + `\end{document}`）xelatex 两遍：

```
Output written on test_0211.pdf (7 pages).
LaTeX Error: 0    Overfull: 0    Warning: 0
Underfull \hbox (badness 2512) in paragraph at lines 196--197   ← 仅 1 处，见第七节第 3 条
```

- 壳里没有 `\chapter`，所以本块的 `\section` 显示为「0.1」；并入 `main.tex`（02-01 的 `\chapter{D-概形的几何}` = 第 2 章）后即为「2.8 Tate 结构与特征类」，与源文一致。
- 节标题不含数学，未用 `\texorpdfstring`（与 02-06 处理 `Lie$^*$` 标题的情形不同）。

## 四、公式与版式重建说明

1. **(2.7.10.1)**（p.127）：`V ⊗_{D_{U_x}} K_x ≅ V_(x)` 的下标是双层的（`\otimes_{\mathcal{D}_{U_x}}`），文本层只剩 `⊗` 与散开的 `DUx`；已按页面图（放大 3 倍裁片核对）重建为 `V\otimes_{\mathcal{D}_{U_x}}K_x\xrightarrow{\ \sim\ }V_{(x)}`。同式的 `V_{(x)}` 是「带括号的下标」，与 `V_\xi`、`V^\circ_{\xi'}` 区分。
2. **推前映射的标签 `( )`**（p.129）：书中 `h(V)_η\otimes h(V^\circ)_η \xrightarrow{(\ )} h(ω)_η \xrightarrow{\mathrm{Res}_x} k` 的箭头标签就是一对圆括号（表示该配对本身），照录为 `\xrightarrow{(\ )}`，未擅自补成 `(\ ,\ )`。
3. **(2.7.14.2)/(2.7.14.3)/(2.7.14.4)**（p.128–129）：`\overline{\mathfrak{gl}}(V)^\natural_\eta`（上划线 + ♮ 上标 + η 下标）、`\mathfrak{gl}_f/\mathfrak{gl}_c/\mathfrak{gl}_d(V_{(x)})` 的下标字母依页面图核对（文本层把它们压成 `glf`、`glc`、`gld`）；`\alpha=(+,-)`、`\beta=(+,+)` 中逗号后留空照书。`\mathfrak{gl}(V)^\flat_{(x)}` 的 ♭ 在上、`(x)` 在下，分层照书。
4. **`\mathcal{E}(V)^{\flat\diamond}`**（p.130）：书中是「♭ 与 ◇ 两个上标叠在括号外」，写作 `^{\flat\diamond}`。
5. **(2.8.3.1)**：`h(DR_{Y/X})_{[1,2)}:=\tau_{\le2}\sigma_{\ge1}h(DR_{Y/X})`；两个分量为 `h(\Omega^1)` 与 `h(\Omega^2)^{closed}:=\operatorname{Ker}(d:h(\Omega^2)\to h(\Omega^3))`。主齐性空间的记号照书写作 `h(DR_{Y/X})_{[1,2)}\mathrm{-}tors`（文本层 `tors` 是斜体，故不用 `\text{}`）。
6. **脚本层 T 与 C**（p.132）：书中用花体 `𝒯`、`𝒞`，与 Lie\* 代数胚 `\mathcal{E}(V)` 区分，译文中一律 `\mathcal{T}`、`\mathcal{C}`；群胚 `\mathcal{C}_\zeta`、复形 `C`（罗马体）、Chern 类 `ch_a^{\mathcal{D}}` 三者字形不同，已分开。
7. **ζ0、ζ1、ζ2**（p.133）：书中是三个独立的**无编号**显示式（不是 align），逐个用 `equation*` 排；`\zeta_1` 中的 `d_{\partial_0^*\nabla}\mu`（下标里再带 `\partial_0^*`）与 `\tfrac12[\mu,\mu]` 依页面图重建。
8. **Chern–Simons 插值**（p.133–134）：`\rho_n(d\varphi)=d\rho_n(\varphi)+\sum(-1)^i\rho_{n-1}(\varphi|_{\Delta^i_{n-1}})` 中 `\Delta^i_{n-1}\subset\Delta_n` 的上标 `i` 与下标 `n-1` 照书；`\psi^a_n` 用 `\bigl(…\bigr)` 括住 `\partial_i^*\chi^a_{n-1}-\chi^a_n|_{\Delta^i_{n-1}}`。

## 五、关于第 16 个 `\srcnum{2.8.}`

源文实际以「编号段」形式出现的条目是 **15 个**：2.7.10–2.7.14（5）+ 2.8.1–2.8.10（10）（`grep -c '^2\.[0-9]\+\.[0-9]\+\.' 02-11.txt` = 15）。
任务书给的计数是 **16**，差额正好是 p.129 的节标题行 `2.8. Tate structures and characteristic classes`——它与编号段同形，且任务书把「首段/末段」标为 2.7.10/2.8.10，可见 16 = 15 + 节号行。

处理方式与本工程 `02-06` 块对 `2.4.`/`2.5.` 的处理完全一致：

```latex
\section{Tate 结构与特征类}
% 源文 p.129 的节标题行以“2.8.”开头；节号已由 section 生成，紧随的导言段照录该编号，以与任务书的编号段落计数（16）一致（处理方式与 02-06 块对“2.5.”一致）。
\srcnum{2.8.} Tate 扩张替代了矩阵 Lie$^*$ 代数所缺失的迹映射。…
```

于是译文读作「2.8 Tate 结构与特征类」标题 + 「**2.8.** Tate 扩张替代了……」，与源文一一对应，不多不少 16 个 `\srcnum`。
若后续统一要求「节标题不占 `\srcnum`」，删去该行即可（计数变 15）。

## 六、术语处理（术语表冻结，全部照表）

- 照表：Tate 扩张、Tate 结构、Tate 向量空间、特征类、Chern 类、余循环（cocycle）、上链（cochain）、主齐性空间（torsor）、群胚（groupoid）、Picard 群胚、Lie\* 代数、Lie\* 代数胚、手征微分算子（cdo）、结合\*、伴随作用、交换代数、有限秩投射、完备化、分式域、一般点、闭点、光滑、平坦、凝聚、诱导 $\mathcal{D}$-模、直和项、刚性、局部平凡、超覆盖、面态射（face morphism）、Čech、Stokes 公式、插值。
- 首现加英文：局部对偶（local duality）、特殊拓扑（special topology）、中心扩张（central extension）、相对 de Rham 复形（relative de Rham complex）、曲率（curvature）、d-导子（d-derivation）、弱等变（weakly equivariant）、jet 概形。
- 固定不译词照 STYLE_GUIDE：Tate、Chern、Chern-Simons、Weil、Picard、Baer、Lie、de Rham、Čech、Stokes、Grassmann（未出现）、Miura、oper、jet、cdo、étale、Riemann-Roch、Frenkel、Gaitsgory、Clifford、BRST（未出现）；`[BS]`、`[AG]`、`[GMS1–3]`、`[SGA 4]` 原样保留。
- 星号系统一律保留上标：Lie$^*$、结合$^*$、$^*$-配对、$P^*_2$、$\mathfrak{gl}(V)^\flat$（♭ 不译）、$\mathcal{E}(V)^\flat$、$\mathfrak{gl}(V)^\natural$（♮ 不译）。
- 新术语（术语表未收，已尽量贴字面，供后续登记）：特殊子代数（special subalgebra）、局部对偶、离散算子（discrete operator）、紧算子（compact operator）、超覆盖（hypercovering）、层化作用（sheafified action）。

## 七、已知取舍

1. **照录原书的几处小疵（未擅改，供校订时定夺）**：
   - p.127 2.7.11 中 `V^\circ_{\xi'}\in\Xi_x(j_{x*}V')`（书中是 `V'` 而非 `V`）；
   - p.133 ζ2 写作 `\in\Gamma(\mathcal{Y}_3,h(\Omega^1))\subset\Gamma(\mathcal{Y}_2,h(\Omega^1\otimes\mathfrak{gl}(V)^\flat))`（下标 3 与 2 不一致）；
   - p.133 2.8.9 证明中 `\gamma_a` 是 `\mathcal{C}(\mathcal{Y}_2)` 中的态射（按上下文应为 `\mathcal{Y}_1`）；
   - p.134 末行 `\chi_n:=p_0^*\chi_1+d_{\nabla^0_n}\mu_n+\frac12[\mu_n,\mu_n]`（书中此处是 `\chi_1`，与上一句的 `\chi^1_n` 不同标法）。
   以上均按页面图放大核对后照录，未按数学含义改动。
2. **`\rho_n` 的目标** `\Gamma(Z,h(\Omega^{\cdot-n}_Z))` 中指数是 `\cdot-n`（点号代表复形次数），照书。
3. **唯一的 Underfull**（第 196–197 行）：`\nabla_n:=` 之后是 `\sum t_i\nabla^i_n`，源文在此处正好跨页（p.133 末 → p.134 首），译文保留该断点并在此处插入 `% [p.134]`，于是该行右侧留白（badness 2512），属正常跨页排版，不影响内容。
4. **页标记按「每页起始」置于行首**：p.127 的标记在块首第一行之前（该页前段属上一块），p.134 的标记落在 2.8.10 的中段续行处，与源文分页一致。
5. **脚注编号**：原书 103–111 由 LaTeX 自动重排为 1–9，正文上标位置照书（103 挂 `V^\circ` 前、105 挂「连续」句末、107 挂「其 Tate 扩张」后、109 挂「由上面的 (a)、(b) 可以清楚看出」后、110 挂 `P^{cl}(\mathcal{L})` 前）。

## 八、未纳入的内容

- **2.8.11 与 2.8.12** 虽在同一印刷页 p.134 上，但**不在本块源文件内**（`02-11.txt` 第 548 行止于 2.8.10 末句，全文无 `2.8.11.`/`2.8.12.` 字样），应属 02-12 块；本块严格止于任务书给的块尾句。
- p.127 页首的证明尾（`defined as restrictions of s^F_c, s^F_d, …`）与紧随的 `REMARK`（`Suppose that every gr_iF is either compact or discrete…`）属 02-10 块，本块未重复；故本块的脚注从原书 103 起。
