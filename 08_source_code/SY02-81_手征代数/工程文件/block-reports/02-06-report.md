# 02-06 块 交付报告

## 一、基本信息

| 项 | 值 |
|---|---|
| 块号 | 02-06（第 2 章 2.4.5 – 2.5.6） |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\02-06.txt`（566 行） |
| 原书页范围 | 印刷页 91–99（PDF 93–101，页面图 `pages\p093.png`–`p101.png` 全部核对过） |
| 块首 | `2.4.5. Here is another description of ⟨R⟩. …`（编号段起，故直接 `\srcnum`，无 `\chapter`/`\section`） |
| 块尾 | `… algebra. Thus g ⊗ωX[−dim X] is naturally a homotopy Lie∗ algebra.`（2.5.6 (d) 末） |
| 译文 | `源码\chapters\02-06.tex`（232 行，21345 字符，UTF-8） |
| 中文字数 | 汉字 3515（不含标点与公式） |
| 编号段落 | 15 个 `\srcnum`：2.4.5–2.4.12（8）+ 节号 2.5（1）+ 2.5.1–2.5.6（6），见第五节 |
| 页标记 | 9 个（p.91–p.99 各一行 `% [p.N]`，置于行首） |
| 带号公式 | 11 个：(2.4.5.1)、(2.4.6.1)、(2.4.8.1)、(2.4.9.1)、(2.4.10.1)、(2.4.12.1)、(2.4.12.2)、(2.5.1.1)、(2.5.2.1)、(2.5.3.1)、(2.5.4.1)，均用 `\begin{equation*}\tag{…}` |
| 脚注 | 5 条（原书 53–57，自动重排为 1–5）；原书脚注 52 属上一块，未重复 |
| 交换图 | 2 个 `tikzcd`：(2.4.6.1)、(2.5.1.1) |
| 节标题 | `\section{Lie* 代数与 Lie* 代数胚}`（第 2.5 节，编号由 LaTeX 自动生成） |

## 二、自检结果

```
$ grep -c '\\srcnum' 02-06.tex                                  → 15   （任务书要求 15 ✓）
$ grep -o '% \[p\.[0-9]*\]' 02-06.tex | sort -u | wc -l         → 9    （任务书要求 9 ✓，且与总数相等，无重复）
$ grep -c '```' 02-06.tex                                       → 0    （无 Markdown 围栏 ✓）
$ 花括号 { }                                                    → 578 / 578 （配对 ✓）
$ \begin / \end                                                 → 13 / 13  （配对 ✓）
$ `\\` 双反斜杠                                                  → 1 处     （仅 tikzcd 行分隔，正文无反斜杠成对书写 ✓）
$ $ 符号个数                                                    → 1226（偶数，行内公式定界配对 ✓）
$ \begin{equation*} / \tag                                      → 11 / 11  （✓）
$ \footnote                                                     → 5        （原书 53–57 ✓）
```

`srcnum` 清单（按出现顺序）：
`2.4.5. 2.4.6. 2.4.7. 2.4.8. 2.4.9. 2.4.10. 2.4.11. 2.4.12. 2.5. 2.5.1. 2.5.2. 2.5.3. 2.5.4. 2.5.5. 2.5.6.`

页标记清单（按出现顺序）：`91 92 93 94 95 96 97 98 99`。

## 三、编译验证

用临时壳 `源码\test_0206.tex`（`\input{preamble}` + `\input{chapters/02-06}` + `\end{document}`）xelatex 两遍：

```
Output written on test_0206.pdf (7 pages).
LaTeX Error: 0    Overfull/Underfull: 0    Warning: 0
```

- 该壳里没有 `\chapter`，所以节标题显示为「0.1」；并入 `main.tex`（`02-01` 起 `\chapter{D-概形的几何}` = 第 2 章，节依次 2.1、2.2、2.3、2.4）后即为「2.5 Lie\* 代数与 Lie\* 代数胚」，与源文一致。
- 节标题含数学，已按兄弟块（`02-04.tex`）的写法用 `\texorpdfstring{…}{Lie* 代数与 Lie* 代数胚}`，消除 hyperref 书签告警。

## 四、公式与版式重建说明

1. **(2.4.5.1) 前面的复合态射**（p.91）：以 $Rj_*j^*(R\boxtimes R)\to\Delta_*\Delta^!(R\boxtimes R)[1]\xrightarrow{\sim}\Delta_*(R\otimes^L_{!}R)[-n+1]$ 与乘积 $R\otimes^L_{!}R\to R\otimes_{!}R\to R$ 复合。文本层把 `⊗^L_!` 打散成乱码，已按页面图重建；上下标分层照书。
2. **(2.4.6.1)**（p.92）：文本层只剩 `µ`、`µ_x` 与一排 `x`（竖直箭头占位）。按页面图重建为 tikzcd：上排 $H^0_{DR}(U,R\boxtimes R[2n-1])\xrightarrow{\mu}H^0_{DR}(X,R)$，下排 $R^\ell_x\otimes H^0_{DR}(U_x,R[n-1])\xrightarrow{\mu_x}R^\ell_x$，两个**无标签的竖直箭头自下而上**（书中即如此），编号排在整个图右侧。
3. **(2.5.1.1)**（p.96）：书中是同一对对象间的两个反向箭头，$i_*$ 在上、$i^!$ 在下，用 `bend left` 绘制；文字「对局部闭嵌入 $i:X\hookrightarrow Y$，有（见 2.2.5）伴随函子」照书。
4. **文本层 `I` 实为 `\mathcal{J}`**（对角理想层）：p.94 图确认 $H^{n-1}D=\Delta_*\mathcal{J}$，故 2.4.6 证明中「其最高非零上同调为 $H^{n-1}D=\Delta_*\mathcal{J}$」及 $\nu':H^n_{DR}(X,\mathcal{J})\to H^{2n}_{DR}(X,R)^{\otimes 2}$ 都用 $\mathcal{J}$。
5. **2.4.9**：$\mathcal{O}_x:=\varinjlim\mathcal{O}_x/\mathfrak{m}^n_x$、$H\hat\otimes\mathcal{O}_x:=\varinjlim H\otimes\mathcal{O}_x/\mathfrak{m}^n_x\mathcal{O}_x$、$H\hat\otimes\mathcal{O}_x=H[[t]]$、$H\hat\otimes\mathcal{K}_x=H((t))$ 按书；$K_x$ 为 $\mathcal{O}_x$ 的分式域。
6. **2.4.12**：$R^{as}_S=\hat\otimes R^{as}_{x_s}:=\varinjlim\otimes R^\ell_{\xi_sx_s}$、(2.4.12.1) $v:R^{as}_S\to\langle R\rangle(U_S)$、(2.4.12.2) $r_S=\varinjlim\operatorname{Res}^{R_\xi}_S:H^0_{DR}(U_S,R)\to\prod R^{as}_{x_s}\to R^{as}_S$ 照书。
7. **2.4.10 推论 (iii)**：$(\otimes R_\alpha)^{as}_x=\hat\otimes R^{as}_{\alpha x}$；同条中 $(\mathrm{Sym}\,\mathcal{D}_{U_x})^{as}_x=\mathrm{Sym}(\omega_{K_x})$ 照书。
8. 2.5.6 证明中的多指标按书：$\alpha=(\alpha_1,\dots,\alpha_n)\in\mathbb{Z}^k_+$，$t^\alpha:=t_1^{\alpha_1}\cdots t_k^{\alpha_k}\in\mathcal{O}_X$，$\partial^\alpha:=\partial^{\alpha_1}_{t_1}\cdots\partial^{\alpha_k}_{t_k}\in\mathcal{D}_X$（源文这里的 $n$/$k$ 混用是原书原样，未擅改）。

## 五、关于第 15 个 `\srcnum{2.5.}`

源文 p.95 的节标题行在 txt 中写作 `2.5. Lie* algebras and algebroids`，与编号段同形。任务书给的计数是 **15**，
即 2.4.5–2.4.12（8 个）+ 节号行 `2.5.`（1 个）+ 2.5.1–2.5.6（6 个）。处理方式与本工程 `02-05` 块对 `2.4.` 的处理完全一致：

```latex
\section{\texorpdfstring{Lie$^*$ 代数与 Lie$^*$ 代数胚}{Lie* 代数与 Lie* 代数胚}}
% 源文 p.95 的节标题行以“2.5.”开头；节号已由 section 生成，紧随的导言段照录该编号，以与任务书的编号段落计数一致。
\srcnum{2.5.} Lie$^*$ 代数（Lie$^*$ algebra）的概念（如果不是名称的话）无疑早已为数学物理界所熟知。…
```

于是译文读作「2.5 Lie\* 代数与 Lie\* 代数胚」标题 + 「**2.5.** Lie\* 代数（…）的概念……」，与源文一一对应，不多不少 15 个 `\srcnum`。
若后续统一要求「节标题不占 `\srcnum`」，删去该行即可（计数变 14）。

另：源文中有 `Remark. One may also deduce 2.4.6 in the case |S|=1 (i.e., (a) above) from 2.4.5.` 一句，
行首的 `2.4.5.` 是对 2.4.5 的**引用**而非新段落编号，译文按一整段「注.」处理，没有为它另起 `\srcnum`。

## 六、术语处理（术语表冻结，全部照表）

- 照表：水平截面空间、Lie\* 代数、Lie\* 代数胚、归纳概形/归纳仿射、形式圆盘/形式去心圆盘、投射极限、余核、完美、凝聚、光滑/形式光滑、增广函子、可靠（reliable）、非退化、全忠实、伪张量结构、张量范畴、结合\*、伴随作用、张量函子、闭理想、闭子概形、紧合（proper）、支撑、纤维。
- 首现加英文：Lie\* 代数（Lie\* algebra）、共形代数（conformal algebras）、伪代数（pseudoalgebras）、锥（cone）、正合三角（exact triangle）、留数（residue）、合理的（reasonable）。
- 新术语（术语表未收，已尽量贴字面，供后续登记）：稳定化子（stabilizer）、双微分算子（bidifferential operator）、好的作用（good action）、合理商、余核（coker）、水平导子（horizontal derivation）、同伦 Lie\* 代数（homotopy Lie\* algebra）、Lie-Bäcklund 代数（不译）、lisse（不译）。
- 星号系统一律保留上标：Lie$^*$ / Lie$^!$、结合$^*$ / 交换$^*$、$\mathcal{E}nd^*(M)$、$P^*_2$、$\Theta_X^*$、$\mathcal{B}^*$、$\mathrm{Diff}(X)^*$，与原书区分。
- 固定不译词照 STYLE_GUIDE：operad（首现「operad（运算元）」）、Coisson、Ran、Tate、Harish-Chandra、BRST、BV、Kac-Moody、Virasoro、WZW、KZ、Dolbeault、de Rham、Chevalley、Cousin、Koszul、Verdier、Atiyah、Borel、Cartan、Weyl、Picard、Verma、Fock、Heisenberg、Clifford、Sugawara、Knizhnik-Zamolodchikov、Wess-Zumino-Witten、Miura、Wakimoto、Baer、Yoneda、étale、pro。

## 七、已知取舍

1. **命题 2.4.7(ii) 证明末句**：书上是行内的 $\Hom_{\langle R\rangle}(R\Gamma_{DR}(X,\Omega_R)_{\langle R\rangle}[n-1],N)$。本工程 xeCJK 下中文与行内公式之间不设断行点，行内写法会稳定产生 24–60pt 的 overfull（已实测），故改为**独立的无编号显示式**，句子其余部分照旧：「由对偶性，它等于 ⏎ Hom…, ⏎ 而由我们的条件，后者消没。」
2. **p.94 的例**（$k[t_0,t_1,\cdots]]$、$k[\cdots,t_{-1},t_0,t_1,\cdots]]$、$k[[t_0,t_1,\cdots]]$ 三个拓扑代数）书上是行内，同样为消除 overfull 改为一个显示式（`\quad\text{与}\quad` 连接），三个定义与「合理/不合理」的判断文字不动。
3. 证明尾 `\hfill$\square$` 若落在满行之后会换行靠右（如 2.4.4 证明末），属正常 qed 排版。
4. 页标记按「每页起始」置于行首；跨页的句子在 p.92 页首自然续行（中文断行不避词界）。

## 八、未纳入的内容

- **2.5.7 及以后**属 02-07 块（源文自 `2.5.7. Lie! coalgebras versus Lie* algebras.` 起），本块止于 p.99 末行的 `…homotopy Lie* algebra.`。
- 原书**脚注 52**（`Here F is a commutative algebra`，挂在 p.91 页首的上一段）属 02-05 块，本块未重复；本块脚注为原书 53–57。
