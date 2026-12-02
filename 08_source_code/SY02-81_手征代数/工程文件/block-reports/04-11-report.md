# 04-11 块翻译报告

## 一、基本信息

| 项 | 值 |
| --- | --- |
| 书名 | 《手征代数》(Beilinson–Drinfeld, *Chiral Algebras*，中译本) |
| 块号 | 04-11（全书最后一批） |
| 源文 | `C:\Users\admin\Downloads\bd_src\chunks_v2\04-11.txt`（500 行） |
| 页面图核对 | `C:\Users\admin\Downloads\bd_src\pages\p346.png` … `p354.png`（PDF 页 = 印刷页 + 2，逐页 `read_image` 核对公式） |
| 印刷页范围 | p.344–p.352（共 **9** 页） |
| 输出 | `C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\04-11.tex`（183 行） |
| 块首性质 | **续块**：p.344 起始处是编号段落 `4.6.4.`，故块首直接 `\srcnum{4.6.4.}`，不补 `\section`；节标题只出现在 p.348 中段的 4.7 处 |
| 块尾 | p.352 的 Remark … `equal to $H^1_{DR}(X,\mathcal{L}_{\langle R\rangle})$.`，与 chunks_plan 的块尾行一致 |

### 自检数据（最终文件实测）

| 检查项 | 要求 | 实测 | 结论 |
| --- | --- | --- | --- |
| `grep -c '\srcnum'` | 8（源文编号段落数） | **8** | ✅ |
| `grep -c '% \[p\.'` | 9（页数） | **9** | ✅ |
| 花括号配平 | `{` = `}` | 差值 **0** | ✅ |
| `\begin` / `\end` | 相等 | **12 / 12** | ✅ |
| 每行 `$` 配对 | 无奇数行 | 无 | ✅ |
| 双反斜杠 `\\` | 0（正文与公式内） | **0** | ✅ |
| 汉字数（不含标点） | 参考 8 页块 2885–4105 | **3507** | 在区间内 |
| 公式编号 | 与源文逐字一致 | 12 个 `\tag{}` + 无号行间公式 | ✅ |
| xelatex 编译 | 无错 | exit 0，0 error，0 `Missing character`，0 Overfull | ✅ |

## 二、逐页段落清单

| 印刷页 | 内容 |
| --- | --- |
| 344 | `\srcnum{4.6.4.}` 4.6.2 命题的带参数版本（$F^\ell=\Sym_{R^\ell}V^\ell$、$C^{ch}(R,V):=C^{ch}(X,R,\{V\})_{\mathcal{P}\mathcal{Q}}$、式 (4.6.4.1)）+ 定理 + 证明。**Footnote 70 附于本段末（见第六节）** |
| 345 | 定理证明续 + `\srcnum{4.6.5.}` 带系数的手征同调版本（$M_{\langle R\rangle}$、$M^L_{\langle R\rangle}$、$\langle M\rangle_R$、Footnote 71、引理 4.6.5.1 式 (4.6.5.1)、命题 4.6.5.2 式 (4.6.5.2)(4.6.5.3) 及证明开头） |
| 346 | 4.6.5.2 证明续（$R^{\{M\}}$、$\phi_{\{R^M\}}$、$S^\ell$、q.e.d.）+ 推论 + 注（多个模块版本，式 (4.6.5.4)）+ `\srcnum{4.6.6.}` 余切复形（$^L\Omega_R$、命题 式 (4.6.6.1)、证明开头） |
| 347 | 式 (4.6.6.2)(4.6.6.3)、引理及其证明、命题证明续（完）+ `\srcnum{4.6.7.}` 完美 $R^\ell[\mathcal{D}_X]$-复形（命题 (i)(ii) 及证明） |
| 348 | 证明续 + 引理 (i)(ii)、推论 + `\srcnum{4.6.8.}` 与对偶相容（命题 (i)(ii)）+ `\srcnum{4.6.9.}` 定理（跨度 ≤ 1）+ 注 + 定理证明 + **`\section{de Rham-Chevalley 代数的手征同调}`** + `\srcnum{4.7.1.}` Lie$^*$ 代数胚的轨道空间 |
| 349 | $\mathcal{C}_R(\mathcal{L})$、$F^n$ 滤、Footnote 72/73、$C^{ch}(X,\mathcal{C}_R(\mathcal{L}))$、Footnote 74、命题 式 (4.7.1.1)、式 (4.7.1.2) 及证明 |
| 350 | `\srcnum{4.7.2.}` $H^{ch}_0$ 的描述（正合列 $H^{ch}_1\to H^0_{DR}\to I/I^2\to0$）、$\mathrm{Spf}\,H^{ch}_0$ 的“形式管”、$\langle Y/\mathcal{G}\rangle$ 商叠、Footnote 75/76、命题 (i)(ii) 式 (4.7.2.1)、证明 (i) |
| 351 | 证明 (ii)（$\phi_{\mathcal{C}}$、Footnote 77、式 (4.7.2.2)、Thom–Sullivan）+ 证明 (iii)（$K:={}^L\Omega_{\mathcal{C}_R(\mathcal{L})}\otimes^L_{\mathcal{C}_R(\mathcal{L})}(\OO_X\otimes F)$、Footnote 78/79、$\tau_{\ge0}K$、$\chi_a$、$\Xi_\cdot$） |
| 352 | 证明 (iii) 完（$f^*\Xi$、$\Hom$-复形、$c$ 与 $\tilde c$）+ 注（$\langle Y\rangle$ 光滑、法丛 $=H^1_{DR}(X,\mathcal{L}_{\langle R\rangle})$）+ `\srcnum{4.7.3.}` Coisson 代数情形（$\mathcal{C}^{cois}(R)$、$\mathcal{C}^{pois}(\Phi)$、Footnote 80/81、命题 式 (4.7.3.1) 及证明开头） |

## 三、编号段落清单（`\srcnum`，共 8）

4.6.4 / 4.6.5 / 4.6.6 / 4.6.7 / 4.6.8 / 4.6.9 / 4.7.1 / 4.7.2

## 四、公式编号清单（`\tag`，共 12）

(4.6.4.1) (4.6.5.1) (4.6.5.2) (4.6.5.3) (4.6.5.4) (4.6.6.1) (4.6.6.2) (4.6.6.3) (4.7.1.1) (4.7.1.2) (4.7.2.1) (4.7.2.2)

另有无号行间公式若干（如 $\Sym^L_{C^{ch}(R)}C^{ch}(R,V)\to C^{ch}(F)$ 在源文即带号，已给 tag；$H^{>0}$ 长链一处按排版需要独立成行，见第八节）。

## 五、译名与新术语

按 `术语表.tsv`（只读，未改动）。本块内需要决定或首次出现的词：

| 英文 | 译名 | 说明 |
| --- | --- | --- |
| span（of an object） | 跨度 | 术语表未收录，全块统一；「the span of $M$ lies in $[b-1,a]$」→「$M$ 的跨度落在 $[b-1,a]$ 内」 |
| oper | oper（不译） | 术语表未收录；STYLE_GUIDE 允许保留，正文用「oper $\mathcal{O}$」 |
| operad | 运算元（operad） | 按术语表，首现括注 |
| constant $\mathcal{D}_X$-algebra | 常值 $\mathcal{D}_X$-代数 | 与「常值层」呼应 |
| plain / very smooth / convenient / perfect | 通常的 / 极光滑 / 便利 / 完美的 | 均按术语表或前块惯例 |
| torsor | 主齐性空间（torsor） | 首现括注，后文用「主齐性空间」 |
| semi-free | 半自由 | 与前块一致 |
| de Rham-Chevalley DG $\mathcal{D}_X$-algebra | de Rham-Chevalley DG $\mathcal{D}_X$-代数 | de Rham / Chevalley 不译 |
| coisson algebra | Coisson 代数 | 书中记号 $\mathcal{C}^{cois}$，Coisson 保留 |
| infinitesimal neighborhood | 无穷小邻域 | |
| classifying simplicial formal $\mathcal{D}_X$-scheme | 分类单纯形式 $\mathcal{D}_X$-概形 | |
| formal tube | 形式管 | 引号保留（源文为 “formal tube”） |

## 六、存疑与处理（逐条）

1. **Footnote 70 的位置（重要）**。源文该脚注（“Strictly speaking, [Q1] considers the setting of complexes over a field of characteristic 0 … see [GK].”）锚定在 4.6.2 证明的末句（“see theorem 7.5 in [Q1]”），该句属**上一块 04-10**（04-10.txt 止于 4.6.3 引理的证明末，未含此脚注）。因脚注文本落在本块 chunk 内，为不丢内容，`\footnote` 附在 4.6.4 首段末（该段正以“4.6.2 中的命题…”开头，语义最近）。**若 04-10 也译了同一脚注，请以 04-10 为准删去本块这一条。**
2. **p.351 的 $\pi_i$ 与 $p_i^*$ 并存**。源文同一句内既写 “the $i$th structure projection $\pi_i:\mathcal{G}_a\to\mathcal{G}_{a-1}$”，又写 “identifies canonically with $p_i^*\mathcal{L}^\circ$ where $\pi_i:\mathcal{G}_a\to Y$”。页面图确认印刷即如此（一处 $p_i^*$、一处 $\pi_i$），译文照印，未改。
3. **p.351 “if $c=0$”**。同段先定义 $\tilde c\in\Ext^1$, 后写 “if $c=0$, then $\tilde E$ is a $\Hom_F(\RGamma_{DR}(X,K)[1],J)$-torsor”；下一段又写 “if $\tilde c=0$”。页面图确认第一处印的是 $c$（无波浪号），疑为原书笔误；译文**照印作 $c$**，未擅改。
4. **`\section` 标题与任务书不一致**。任务书表格写「4.7 de Rham–Chevalley 复形」，但源文与页面图（p.348）均为 “4.7. Chiral homology of the de Rham-Chevalley algebras”。**以源文为准**：`\section{de Rham-Chevalley 代数的手征同调}`。若全书目录另有统一写法，请 Lead 统一。
5. **preamble 宏缺陷（已规避，需 Lead 修）**。`\newcommand{\RGamma}{\operatorname{R\Gamma}}` 在 XeTeX 下编译报 `Missing character: There is no ^^@ in font [lmroman10-regular]`（`\mathrm` 内的 `\Gamma` 取不到字形）。本块 11 处 `\RGamma` 全部改写为 `R\Gamma`（渲染为 *R*Γ，与全书其他块写法一致）。建议把 preamble 的该宏改为 `\newcommand{\RGamma}{R\Gamma}` 后全块统一（本块可不回改）。
6. **未定义的 `\Spf` / `\tot`**。preamble 无此二者，本块用 `\mathrm{Spf}`、`\mathrm{tot}`（直立），与印刷体一致；若要全块统一，请在 preamble 增补。
7. **`\qed` 不存在**，证明末统一用 `\hfill$\square$`（与前块一致）。
8. **4.6.5.2 证明末**源文既写 “Therefore (4.6.5.3) is a quasi-isomorphism; **q.e.d.**” 又带 $\square$。译文保留「q.e.d.」并加 `\hfill$\square$`，与源文一致。

## 七、与源文/任务书的其它不一致

- 任务书要求「节标题行本身不要写成 `\srcnum`」：已遵守（4.7 标题为 `\section`）。
- 任务书要求「首现写中文（English）」：本块首现的 oper、torsor、Coisson 等已括注；$\mathcal{D}$-模、DG、de Rham 等按 STYLE_GUIDE 固定用法。
- 源文分页处跨页同段（p.346→p.347 的 4.6.6 证明、p.347→348、p.351→352 等）在 `.tex` 中**不留空行**，保证不断段；其余 8 处页界恰在段界，正常空行分段。

## 八、排版处理

1. p.350 的长链 $\cdots\to H^0C^{ch}(X,\mathcal{C}_R(\mathcal{L})/F^{n+1})\to H^0C^{ch}(X,\mathcal{C}_R(\mathcal{L})/F^n)\to\cdots$ 源文为行内，直接排会 Overfull 24.7pt，故提为独立行间公式（无号），前后句「故 …… 都是满射。」保持连续。
2. p.349 一句过长的中文（“现考虑同伦含幺交换代数 … 与同伦含幺 Lie …-代数胚”）改为「，以及同伦含幺的 Lie …」，仅加断句、不改内容，消除 Overfull 11.9pt。
3. 所有交换图源文为行内/行间公式者按原样用 `\[...\]` 与 `\xrightarrow{f_\cdot}` 排（无 `tikzcd` 需求）。
4. 页眉、页码不译；`\srcnum`/`\bdhead` 与 equation 编号右对齐由 preamble 负责。

## 九、验证记录

- 组装：`cat header.tex p344.tex … p352.tex > 04-11.tex`（片段在 `C:\Users\admin\Downloads\bd_src\build_0411\`）。
- 编译：`C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\test_0411.tex`（`\input{preamble}` + `\input{chapters/04-11}`），xelatex **2 pass**，`exit 0`，日志中 `^!` = 0、`Missing character` = 0、`Overfull` = 0；仅剩一条无害的 `Underfull \hbox (badness 2326)`。
- 目视：`latex_look` 渲染 p1/p4/p5，编号右齐、`\bdhead` 黑体、证明末 $\square$ 贴右缘、页眉「手征代数」、脚注贴页底，版式正常。

## 十、遗留事项（给 Lead）

1. 04-10 若需补 Footnote 70，请从其块尾接入或删去本块的那一条（见六.1）。
2. 建议修 preamble 的 `\RGamma`（见六.5），并把 `\Spf`、`\tot` 收进 preamble（见六.6）。
3. 4.7 节标题以源文为准（见六.4），如需与全书目录统一请统一下发。
4. 术语表可补录：span→跨度、oper→oper（保留）；本报告第五节已备好条目。
