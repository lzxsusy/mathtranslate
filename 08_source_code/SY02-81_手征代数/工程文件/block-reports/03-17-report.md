# 块 03-17 翻译报告

## 0. 一行摘要

块 03-17（§3.10 格手征代数与手征幺半群的末段：3.10.14.–3.10.16.）已按任务书完成：**3 个编号段落（3.10.14.–3.10.16.）**、**5 个页标记（p.270–p.274）**、**3 个无号公式 + 1 个带号公式 (3.10.16.1)**、**0 个脚注**；xelatex 实编译 4 页，0 error、0 overfull/underfull、0 missing character，编号与源文逐字一致。

## 1. 基本信息

| 项 | 值 |
| --- | --- |
| 块号 | 03-17 |
| 章 / 节 | 第 3 章「局部理论：手征基础」，§3.10「格手征代数与手征幺半群」（节标题标准中译） |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\03-17.txt`（UTF-8，315 行） |
| 原书印刷页 | p.270 – p.274（连续 5 页） |
| 对应 PDF 页 | p272 – p276（印刷页 + 2） |
| 页面图（核对用） | `C:\Users\admin\Downloads\bd_src\pages\p272.png` … `p276.png`（5 页全部读过；另对 p.270 引理同构、p.271 δ 态射与 $N^{\hat x}$ 构造、p.271 (c) 段李代数等 5 处作了 2.2 倍放大裁切核对） |
| 块首行 | `3.10.14. Let us return to the lattice chiral algebras. Let θ …` → 续块，块首直接 `\srcnum{3.10.14.}`（不写 `\section`） |
| 块尾 | `… In the situation of Example (ii), $\mathcal{G}^{as}_x$ should be equal to $G(K_x)$.`（p.274 末行） |
| 交付文件 | `源码\chapters\03-17.tex`（13191 字符、19667 字节、116 行） |
| 中文字数 | **2811 个汉字**（不含行间公式、LaTeX 命令与西文） |
| 编译验证 | 临时目录 `C:\Users\admin\Downloads\_t0317\`（`\input{preamble}` + `\input{ch0317}` 的副本）→ xelatex 2 遍，4 页 |

## 2. 自检结果（实测）

| 检查项 | 命令 | 结果 | 期望 |
| --- | --- | --- | --- |
| 编号段落数 | `grep -c '\\srcnum'` | **3** | 3（源文实有 3 个，见 §4） |
| 页标记数 | `grep -c '^% \[p\.'` | **5**（p.270–p.274 各一） | 5 |
| 页标记去重 | `grep -o '% \[p\.[0-9]*\]' \| sort -u \| wc -l` | **5**（无重号、无缺号） | 5 |
| 无号公式 | `grep -c 'begin{equation\*}'` | **3** | 3 |
| 带号公式 | `grep -c '\\tag{'` | **1**（(3.10.16.1)） | 与源文一致 |
| 环境配对 | `\begin{` 3 / `\end{` 3 | 配对（全为 `equation*`） | 配对 |
| 花括号 | 程序统计（剥离注释与转义） | 深度终值 **0**、最小值 **0** | 平衡 |
| `$` 配对 | 程序统计 | 674 个，偶数 | 配对 |
| 双反斜杠 | `grep -c '\\\\'` | **0** | 0 |
| Markdown 围栏 | `grep -c '```'` | **0** | 0 |
| `\documentclass` / `\usepackage` / `\newcommand` / `\def` / `\label` / `\ref` / `\cite` | 逐一 grep | 全部 **0** | 0 |
| 脚注 | `grep -c '\\footnote'` | **0** | 0（源文本块无脚注） |
| 证明末 `□` | `\hfill$\square$` | **3**（引理证明、3.10.14(c) 末、3.10.15 证明） | 3 |
| 实机编译 | `xelatex test_0317.tex` ×2 | 4 页，**0 error、0 overfull、0 underfull、0 missing character** | 通过 |

编号段落清单：3.10.14. / 3.10.15. / 3.10.16.

带号公式清单：(3.10.16.1)（$A^{\ell}_{S,Z}:=\lambda\otimes_R R^{*}:=\bigcup\lambda\otimes_R\mathcal{H}om_{\mathcal{O}_X}(R_\alpha,\mathcal{O}_X)$）。

段内小项：`\bditem` 共 22 处——(a)(b) 证明分项、(a)(b)(c) 条件、注 (i)–(vii)、定义 (i)(ii)(iii)、问题 (i)(ii)。

## 3. 逐页 — 编号段落对照

| 印刷页 | 页标记 | 本页内容 |
| --- | --- | --- |
| p.270 | `% [p.270]` | 3.10.14 起（$\theta$-数据、格手征代数 $A_\theta$）；定理（$A^{as}_{\theta x}$ 是海森堡 $\kappa$-扩张 $T(K_x)^\theta$ 的群代数）；注（与 $T(K_x)^\theta$-模范畴等价、$|\det\kappa|$ 个不可约类、Dong [Don]）；证明 (a)（$\theta=1$、Cartier 对偶）；(b)（$F$-余作用转移）；引理（$A^{as}_{\theta x}$ 是 $F^{as}_x$-余主齐性空间）；引理证明起（同构式、$\Xi_\theta$ 共尾性、$\Xi_\theta$ 不依赖 $\theta$） |
| p.271 | `% [p.271]` | 续上句；$\delta$ 的“余积”态射与 $\Xi$ 的记法；$N^{\hat x}$ 的构造、$F^\ell$-余主齐性空间与其反向者的同构；引理证明末（$A^{as}_x=(A^\ell)^{\wedge}_x$、证毕）；(c)（超扩张、$\{\ \}^\theta=\{\ \}^\kappa_x$ 之验证、差 $\langle\ \rangle^\kappa$、李代数配对消失、位似变换论证、$\Gamma\times\Gamma$ 上的配对与奇偶性）；3.10.15 扭曲版本（$H$-等变格代数、$H$-torsor $P$、$A_\theta(P)$、$T(P)(K_x)$）、定理、证明 |
| p.272 | `% [p.272]` | 练习（叙述并证明 [BaK] 的主要结果）；3.10.16 手征幺半群起（归纳代数空间与归纳代数 $Z$-空间、纤维范畴 $\mathcal{I}$、配对 $(\mathcal{G},c)$ 的 (i)(ii)、条件 (a)(b)(c)、定义与交换性、与 3.4.6 等的平行说明、注 (i)(ii)(iii)） |
| p.273 | `% [p.273]` | 注 (iv)（形式群胚作用与可积联络）、(v)（有限投射极限与幺半结构）、(vi)（$\mathcal{G}_{X^I}$、$\nu^{(\pi)}$、$c_{[\pi]}$、手征半群）、(vii)（函子 $\mathcal{G}\mapsto\mathcal{G}_X$ 忠实、$X_{\acute et}$-局部来源）；手征 $\mathcal{G}$-作用的定义；定义 (i)(ii)(iii)（线丛、因子化结构、交换的因子化结构）；$\mathbb{G}_m$-扩张与超 $\mathbb{G}_m$-扩张 |
| p.274 | `% [p.274]` | $\operatorname{Pic}^f(\mathcal{G})$ 与换 $\mathbb{G}_m$ 的说明；例 (i)（局部 Picard 概形 $\mathcal{D}iv(X,\Gamma)_S$）、例 (ii)（仿射 Grassmann 流形）；关于多重 jet 与 [KV] 3.2.4 的注；$A^{\ell}_{S,Z}$ 的构造与 (3.10.16.1)、$\pi_!(\lambda\otimes\pi^!\mathcal{O}_Z)$ 的改写、因子化代数结构；问题 (i)(ii) |

## 4. 关于「编号段落数」的核实（任务书提示项）

- 任务书给的是 **5**，源文实有 **3** 个编号段落：3.10.14. / 3.10.15. / 3.10.16.。实写 `\srcnum` 亦为 **3**。
- 多出的 2 个来自文本层折行/独立成行的误计，已逐行核对：
  - `03-17.txt` 第 **259** 行行首是 `3.10.8) form a commutative chiral monoid. As in 3.10.8, the pull-back of any (λ, c) ∈`——这是上一句「The ind-schemes $\mathcal{D}iv(X,\Gamma)_S$ (see 3.10.8)」的**折行交叉引用**，行首恰好落在 `3.10.8)` 上；真正的编号段落以 `3.10.N.`（带句点、后接正文）起头。
  - `03-17.txt` 第 **288** 行是公式编号 `(3.10.16.1)` **单独成行**，也易被行首数字规则误计为段落。
- 另有若干行首为 `(i)`、`(ii)`、`(a)`、`(b)`、`(c)` 的小项（第 156、161、169、174、175、189、192、197、208、212、227、240、247、265、308 行等）以及第 206、278 行的折行残句，均非编号段落。
- 结论：**以三节编号段落为准，本块编号段落数为 3**，与实写 `\srcnum` 一致。

## 5. 与源文的判断性差异（均已留痕，未擅自改内容）

1. **文本层公式严重走形，一律回页面图重建**：`chunks_v2` 的文本层把上下标压成独立行（如 `Aas / θx`、`F as / x`、`ˆhx(jx∗j∗ xtθ D) αθ`），且大号 `⊗` 与其上下标整块掉行。5 页全读，并对 5 处做了 2.2 倍放大裁切（p.270 引理同构式、p.271 δ 式、p.271 $N^{\hat x}$ 段、p.271 (c) 段两处），据图确认：
   - $\bigotimes$ 的指标在原书是**上标**（$\bigotimes^{F}$、$\bigotimes^{F^\ell}$、$\bigotimes^{F^{as}_x}$），不是下标——已照录为 `\bigotimes^{...}`；
   - $T(K_x)$ 的扩张指标是**上标** $\theta$（$T(K_x)^\theta$、$k[T(K_x)]^\theta$），而 3.10.14 首个定理句的排版确如此，非下标；
   - 李代数记号的 $t$、$\hat h$ 在原书是**直立/斜体 t、h**（非 fraktur），故写 $t(K_x)$、$\hat h_x(\dots)$，未用 `\mathfrak`；
   - 3.10.15 中的配对是 $\{\ \}^\kappa_x$（上标 $\kappa$、下标 $x$），与 3.10.14 的 $\{\ \}^\theta$ 区分清楚。
2. **原著 p.270 引理证明中的一处疑似笔误，照录不订正**：原书印作
   $F^{as}_x\xrightarrow{\sim}A^{as}_{\theta x}\bigotimes^{F^{as}_x}A^{as}_{\theta^{-1}x}\subset A^{as}_{\theta^{-1}x}\hat\otimes A^{as}_{\theta^{-1}x}$，
   右侧环境空间两个因子都写成了 $\theta^{-1}$；按文义第二个因子应为 $A^{as}_{\theta x}$。图像（p272.png）核实原书确如此印，**照录**，留待勘误表处理。
3. **原著 p.271 (c) 段的符号不一致，照录**：该段先写“超扩张 $T(K_x)^\theta$，使 $A^{as}_{\theta x}=k[T(K_x)]^\theta$”，紧接又用 $T(K_x)^\flat$ 指称同一个扩张（“还需验证 $T(K_x)^\flat$ 是海森堡 $\kappa$-扩张”）。未统一，**照录**。
4. **排版层面的处理（不改文字，只改标记）**：
   - `\srcnum{3.10.15.}\bdhead{扭曲版本.}` 与 `\srcnum{3.10.16.}\bdhead{手征幺半群.}` 实测会被 `\bdhead` 的 `\par` 顶开一行，故这两处的段首小标题改用行内 `\textbf{…}`（与 03-12 的处理一致，已渲染确认同排一行）；段中的 `定理./注./引理./证明./练习./定义./例./问题.` 仍用 `\bdhead`（共 14 处）。
   - `\bditem{a}` 直接给出“（a）”样式（`preamble.tex:158` 定义为 `\textbf{(#1)}`），故条件 (a)(b)(c)、证明 (a)(b)(c)、注 (i)–(vii)、定义 (i)(ii)(iii)、问题 (i)(ii) 均照原书用小括号编号，未改成 `enumerate`。
   - 3.10.15 段首“**扭曲版本.**”在原书是小型大写 + 句点，译文作 `\textbf{扭曲版本.}`；3.10.16 的“**手征幺半群.**”同。
   - 证明末 `□` 按 STYLE_GUIDE 写 `\hfill$\square$`（3 处）；原书 p.270 引理证明末的 `q.e.d.` 译作“证毕”。
5. **无图表**：本块无插图、无交换图、无表格，未使用 tikz。

## 6. 术语与体例执行

- 译名按已冻结的 `术语表.tsv`：格手征代数、手征代数、手征幺半群、因子化幺半群、因子化代数、余主齐性空间（cotorsor）、主齐性空间（torsor，首现括注）、归纳概形、归纳代数空间、仿射 Grassmann 流形、紧合（proper）、可积联络、线丛、群胚、Picard 群胚、判别除子、泛除子、纤维范畴、单位截面、海森堡 $\kappa$-扩张、超扩张。
- 固定不译词照 STYLE_GUIDE：Heisenberg、Picard、Grassmann、Cartier、Zariski、Hopf、Dong、Kapranov–Vasserot、[BD]、[BaK]、[KV]、[Don]、loc. cit.；原书的 `q.e.d.` 按中文习惯作“证毕”。
- 首现“中文（English）”：$\theta$-数据（$\theta$-datum）、海森堡 $\kappa$-扩张（Heisenberg $\kappa$-extension）、Cartier 对偶（Cartier duality）、余主齐性空间（cotorsor）、超扩张（super extension）、$H$-主齐性空间（$H$-torsor）、归纳代数空间（ind-algebraic space）、有向系统（directed system）、纤维范畴（fibered category）、泛除子（universal divisor）、判别除子（discriminant divisor）、可分（separable）、因子化幺半群（factorization monoid）、泛形式群胚（formal groupoid）、可积联络（integrable connection）、单位截面（unit section）、手征半群（chiral semigroup）、归纳有限型（ind-finite type）。
- 反斜杠均为单反斜杠；文件内无 `\documentclass`、无 Markdown 围栏、无 `\newcommand`/`\def`/`\label`/`\ref`/`\cite`、无脚注。
- 段首一律 `% [p.印刷页]`；块首直接从 `\srcnum{3.10.14.}` 起，未写 `\section`（续块，节标题已由上游块排定）。

## 7. 公式存疑 / 建议下一轮复核

1. p.270 引理证明中 `⊂ A^{as}_{\theta^{-1}x}\hat\otimes A^{as}_{\theta^{-1}x}`：疑为 $A^{as}_{\theta x}\hat\otimes A^{as}_{\theta^{-1}x}$ 之误，已照录（见 §5.2）。建议合卷时在勘误表登记，是否加译注由 Lead 定夺。
2. p.271 的 $T(K_x)^\flat$ 与同段的 $T(K_x)^\theta$ 指同一物件，术语层面未统一（照录）。若整套书统一改用 $T(K_x)^\theta$，需同步改本段 1 处。
3. $\mathcal{P}^{\theta}(X,\Gamma)^{\kappa}$ 在原书是花体 P；译文用 `\mathcal{P}`。若他块用了别的字形（如 `\mathscr{P}`），合卷时需统一。
4. 3.10.14 定理中的 `$T(K_x)^\theta$` 与 3.10.15 定理中的 `$T(P)(K_x)^\theta$` 均按原书用上标；若后续块出现下标写法，应以本块为准回头统一。

## 8. 衔接

- 上游：块 03-16 应止于 3.10.13（p.270 页首尚有 3.10.13 的残段：$T(K_x)^\flat$ 的中心 $\mathbb{G}_m$-扩张、$\operatorname{Pic}$ 与 $R$-范畴的命题及其证明），属 03-16，本块未重译，避免跨块重复；本块自 3.10.14 起。
- 下游：块 03-18 应从 p.275 页首开始；本块止于 p.274 末行（问题 (ii)），未越界。
- 本文件末尾留有空行，LaTeX 可直接 `\input` 拼接；节标题、章标题由上游块与 `main.tex` 负责，本块不含 `\section`。
