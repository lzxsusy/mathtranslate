# ch16b 块交稿报告

块：第 16 章 §16.4 尾（原书 p.279 上半）＋ §16.5–§16.9（原书 pp.279–290；底本 PDF p-291–p-302）
译稿：`源码/chunks/ch16b.tex`（684 行、24 821 字符、汉字 6 278 个）
编译：`tools/check_chunk.py ch16b` → **error 0 / undefined 0 / missing char 0 / Overfull 0**；`check_ch16b.pdf` 共 **9 页**（原书 12 页，中文更紧凑）
补译 §16.4 尾部 pp.279–280：接 ch16a 末句「…联络诱导出」续译至 §16.4 结束，含推论 16.4.9、16.4.10（一般 $G$-丛）；`tools/check_coverage.py` 现报 ch16b 原文 28 / 中文 28 / 缺 0。

---

## 1. 结构对照（原书编号一处不缺）

| 原书编号 | 中文标题 / 内容 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| 16.4.9 | 推论：$\mathcal{C}onn$ 上的泊松结构是「重言」的，哈密顿算子即 $\nabla_{\mathrm{ad}}$ | 279 | `\statement{推论}{16.4.9}{}`＋`thm:16.4.9` |
| 16.4.10 | 一般 $G$-丛（$\mathcal{C}onn_{\mathcal P}$、$\hat\fg^{\mathcal P}$ 的扭定义） | 279 | `\para{16.4.10}{一般 $G$-丛}` |
| §16.5 | Virasoro 泊松结构（开篇：$Vir^*$ 的 Kirillov–Kostant 结构、$Vir^*_c$、(16.5.1)） | 279–280 | `\section{Virasoro 泊松结构}`＋`sec:16.5`＋`eq:16.5.1` |
| 16.5.1 | 引理：$Vir^*_c$ 与 $\operatorname{Proj}_{\frac c6}$ 的 $\Der\KK$-等变同构 | 280 | `\statement{引理}{16.5.1}{}`＋`thm:16.5.1` |
| 16.5.2 | 推论：$Vir$ 作为 $\Der\KK$ 的中心扩张的刻画 | 280 | `\statement{推论}{16.5.2}{}`＋`thm:16.5.2` |
| 16.5.3 | 引理：$\Fun(Vir^*_c)_{\mathrm{loc}}$ 的封闭性与 $\Lie(\Sym'(\mathrm{vir}_c))$ | 280 | `\statement{引理}{16.5.3}{}`＋`thm:16.5.3` |
| 16.5.4 | 重言泊松结构（$\lambda=1$、$\operatorname{Proj}$、$L_{\mathrm{ad}}$、$\mathfrak{sl}_2$-oper、$GL_3$-oper） | 281 | `\para{16.5.4}{重言泊松结构}` |
| 16.5.5 | 引理：$\operatorname{Proj}$ 上泊松结构的「重言」性 | 281 | `\statement{引理}{16.5.5}{}`＋`thm:16.5.5` |
| §16.6 | Oper（经典 W-代数 $\mathcal W_\infty(\fg)$ 与 $\fg$-oper 的关系、Beilinson–Drinfeld） | 281 | `\section{oper}`＋`sec:16.6` |
| 16.6.1 | 定义：$GL_n$-oper（旗＋联络、Griffiths 横截性、非退化性） | 281 | `\statement{定义}{16.6.1}{}`＋`thm:16.6.1` |
| 16.6.2 | 显式形式：(16.6.1) 矩阵、(16.6.2) 规范形、(16.6.3) $n$ 阶算子 | 282 | `\para{16.6.2}{显式形式}`＋`eq:16.6.1`–`eq:16.6.3` |
| 16.6.3 | 一般约化代数群的 oper（$\mathbf O\subset\fn^\perp/\fb$、$H$-主齐性空间、扭丛一形式 $\nabla/\mathcal E_B$） | 282–283 | `\para{16.6.3}{一般约化代数群的 oper}` |
| 16.6.4 | 定义：$G$-oper 与 $\fg$-oper、$\Op_\fg(X)$ | 283 | `\statement{定义}{16.6.4}{}`＋`thm:16.6.4` |
| 16.6.5 | $\mathfrak{sl}_2$-oper 即射影联络 | 283 | `\para{16.6.5}{…}` |
| 16.6.6 | $SL_n$-oper 与 $PGL_n$-oper（$q_1=0$、$\mathcal E_1\simeq\Omega^{\frac{n-1}{2}}$、$n=2$ 的扩张、$H^1(X,\Z_2)$） | 283–284 | `\para{16.6.6}{…}` |
| 16.6.7 | 圆盘上的 oper（$\Op'_\fg(D)$、$\Op_\fg(D)\simeq\Op'_\fg(D)/B(\OO)$、环路空间、$\Op_\fg(D^\times)\simeq\Op'_\fg(D^\times)/LB$） | 284 | `\para{16.6.7}{圆盘上的 oper}` |
| §16.7 | 经典 Drinfeld–Sokolov 约化（开篇：$\hat\fg^*_1$ 的约化与泊松结构） | 285 | `\section{经典 Drinfeld--Sokolov 约化}`＋`sec:16.7` |
| 16.7.1 | 哈密顿约化（对合理想 $I$、$P/I$、$I/I^2$ 的作用、经典 BRST、Marsden–Weinstein 约化） | 285–286 | `\para{16.7.1}{哈密顿约化}` |
| 16.7.2 | 命题–定义：$(P/I)^{I/I^2}$ 上的泊松代数结构 | 285 | `\statement{命题--定义}{16.7.2}{}`＋`thm:16.7.2` |
| 16.7.3 | 按哈密顿群作用约化（矩映射 $\mu$、$\mu^{-1}(0)/G$、余伴随轨道 $\mathrm{Orb}$） | 285–286 | `\para{16.7.3}{按哈密顿群作用约化}` |
| 16.7.4 | 经典 DS 约化（$L\fn_+\subset L\fb_+\subset L\fg$、泛函 $\chi$、$-p_-dt$、$p_-dt$ 的 $\mathfrak{sl}_n$ 矩阵） | 286 | `\para{16.7.4}{经典 Drinfeld--Sokolov 约化}` |
| 16.7.5 | 引理：$LN_+$ 的作用自由、商 $\simeq L\mathfrak a_+$ | 287 | `\statement{引理}{16.7.5}{}`＋`thm:16.7.5` |
| 16.7.6 | 命题：$\mu^{-1}(\chi)/LN_+\simeq\Op_\fg(D^\times)$ | 287 | `\statement{命题}{16.7.6}{}`＋`thm:16.7.6` |
| 16.7.7 | 证明（$LB_+\cdot(-p_-dt)$、$\mathbf O$ 的环路空间、(16.7.1)） | 287 | `\statement{证明}{16.7.7}{}`＋`thm:16.7.7`＋`eq:16.7.1` |
| 16.7.8 | 注：$\Aut\OO$ 的作用（变量替换公式、$\psi_1$ 与 $(d_i+1)$-微分、$\Op_\fg(D^\times)$ 的直和分解、重言描述） | 287–288 | `\para{16.7.8}{注：$\Aut\OO$ 的作用}` |
| §16.8 | 经典与量子 Drinfeld–Sokolov 约化的比较（$C^\bullet_{\mathbf k}(\fg)$、$d_{\mathbf k}=d_{st}+\mathbf k\chi$） | 288 | `\section{经典与量子 Drinfeld--Sokolov 约化的比较}`＋`sec:16.8` |
| 16.8.1 | 引理：(1) 上同调集中；(2) $C^\bullet_\infty(\fg)$；(3) $\mathcal W_\infty(\fg)$ | 288 | `\statement{引理}{16.8.1}{}`＋`thm:16.8.1` |
| 16.8.2 | 证明（$\C[\mathbf h]$-模的一般事实、$C^\bullet_{\mathbf k}(\fg)_0$ 与 $C^\bullet_{\mathbf k}(\fg)'$） | 288–289 | `\statement{证明}{16.8.2}{}`＋`thm:16.8.2` |
| 16.8.3 | 与 oper 的等同（$\mathcal C(\fg)$、$\Aut\OO$-等变） | 289 | `\para{16.8.3}{与 oper 的等同}` |
| 16.8.4 | 命题：$\mathcal W_\infty(\fg)\simeq\Fun\Op_\fg(D)$ | 289 | `\statement{命题}{16.8.4}{}`＋`thm:16.8.4` |
| 16.8.5 | 注：顶点泊松代数的哈密顿约化（$(\fn_+\otimes t^{-1}\C[t^{-1}])v_1\subset v_1(\fg)$） | 289 | `\para{16.8.5}{注}` |
| 16.8.6 | 局部李代数（$\Lie(\mathcal W_\infty(\fg))\simeq\Fun(\Op_\fg(D^\times))_{\mathrm{loc}}$、量子化） | 289–290 | `\para{16.8.6}{局部李代数}` |
| §16.9 | 文献注记（[Kac3][Pr][Kac4,BKV,BDK][EF][BD4][FF7,F1][DS][BD2,BD3]） | 290 | `\section{文献注记}`＋`sec:16.9` |

**块边界**：起于原书 p.279 的 §16.5 标题（该页上半页仍是 ch16a 的 §16.4.9–§16.4.10 与定理段），止于 p.290 §16.9 末句「经典 Drinfeld–Sokolov 约化最初正是在 [DS] 中引入的。」。本块**不写 `\chapter`**，章标题在 ch16a。

**编号统计**：5 条 `\tag` 公式（(16.5.1)、(16.6.1)–(16.6.3)、(16.7.1)，编号与页序连续）；15 个无编号显示式（含三处 `pmatrix` 矩阵、$\mu^{-1}(\chi)$ 的两个、$\nabla_{\mathrm{ad}}$ 的定义式）；14 个 `\para`；14 个 `\statement`（引理 5、定义 2、命题 2、推论 2、命题–定义 1、证明 2）；4 条 `\zhnote`；跨块引用一律写成文字（「第 15 章」「§16.4.3」「引理 16.4.3」等），**不用 `\ref`**，故 `undefined 0`。

---

## 2. 公式核对清单（逐条比对页面图 p-291–p-302）

| 编号 | 原书页 | 内容要点 | 结果 |
| --- | --- | --- | --- |
| (16.5.1) | 279 | $0\to\C C\to Vir\to\Der\KK\to0$ | 一致 |
| (16.6.1) | 282 | $d+$ 上三角 $*\ /\ +$ 矩阵 $dt$（首行全 $*$，次对角为 $+$，其余 $0$） | 一致（行数、$*$ 与 $+$ 的位置逐格核对） |
| (16.6.2) | 282 | $\partial_t-(q_1\ q_2\ \cdots\ q_n;\ 1\ 0\ \cdots\ 0;\ \cdots;\ 0\ \cdots\ 1\ 0)$ | 一致 |
| (16.6.3) | 282 | $\partial_t^n-q_1\partial_t^{n-1}-q_2\partial_t^{n-2}-\cdots-q_n$ | 一致 |
| (16.7.1) | 287 | $\mu^{-1}(\chi)/LN_+\simeq\mu^{-1}(L\mathbf O)/LB_+$ | 一致 |

**另核的关键无编号式**（均与页面图逐字一致）：
- p.279（§16.4 尾）：$\nabla_{\mathrm{ad}}:\fg\otimes\KK\to\fg\otimes\Omega_\KK$、$\nabla_{\mathrm{ad}}(x)=dx+[f,x]$、$\fg_{\mathcal P}=\mathcal P\times_G\fg$、$\hat\fg^{\mathcal P}$ 与 $L\fg_{\mathcal P}$、$\fg\otimes\Omega_\KK\simeq(L\fg)^*$、标准扩张 (16.4.1)。
- p.280：$L:\Omega^{-\frac12}_\KK\to\Omega^{\frac32}_\KK$（$\lambda$-射影联络）、$\Hom_\OO(\Omega^{-\frac12}_\KK,\Omega^{\frac32}_\KK)\simeq\Omega^2_\KK$、引理 16.5.1 的 $\operatorname{Proj}_{\frac c6}$。
- p.281：$T^*_L\operatorname{Proj}\to T_L\operatorname{Proj}$、$L_{\mathrm{ad}}:\Omega^{-1}_\KK\to\Omega^2_\KK$、$\mathcal E_i/\mathcal E_{i-1}\to(\mathcal E_{i+1}/\mathcal E_i)\otimes\Omega$。
- p.283：$(\fg/\fb)_{\mathcal E_B}=\mathcal E_B\underset{B}{\times}\fg/\fb$、$\nabla/\mathcal E_B$、$\C f_i\subset\fn_-$、$\Op_\fg(X)$、$\partial_t^2-q:\Omega^{-\frac12}\to\Omega^{\frac32}$。
- p.283–284：$\mathcal E_{i+1}/\mathcal E_i\simeq\mathcal E_1\otimes\Omega^{-i}$、$\mathcal E_1\simeq\Omega^{\frac{n-1}{2}}$（**正**指数）、$0\to\Omega^{\frac12}\to\mathcal E\to\Omega^{-\frac12}\to0$、$\operatorname{Ext}(\Omega^{-\frac12},\Omega^{\frac12})\simeq H^1(\Omega)=\C$。
- p.284：$\partial_t^n-q_2\partial_t^{n-2}-\cdots-q_n:\Omega^{\frac{-n+1}{2}}\to\Omega^{\frac{n+1}{2}}$（原书把负号写在分子上，照录 $\frac{-n+1}{2}$）、$H^1(X,\Z_2)$、$H^1(X,Z(G))$、$Z(SL_n)=\Z_n$。
- p.284（16.6.7）：$\nabla=d-p(t)dt-A(t)dt$、$A(t)\in\fb(\OO)$、$p(t)\in\mathbf O(\OO)$、$\Op_\fg(D)\simeq\Op'_\fg(D)/B(\OO)$、$L\mathbf O\simeq LH$、$\Op_\fg(D^\times)\simeq\Op'_\fg(D^\times)/LB$。
- p.286：$\chi(e^\alpha\otimes t^n)=-1$（$\alpha=\alpha_i$ 单根、$n=-1$）其余 $0$；$-p_-dt=-\sum_{i=1}^{\ell}\frac{(\alpha_i,\alpha_i)}{2}f_i\,dt$；$p_-dt$ 的 $\mathfrak{sl}_n$ 矩阵（首列 $1$、次对角）。
- p.287：$d-p_-dt-A(t)dt$、$A(t)\in L\fb_+$、$-A(t)dt\bmod L\fb_+dt$、$\partial_t-p_--A(t)$、$A(t)\in L\mathfrak a_+=\mathfrak a_+\otimes\KK$、$\partial_t-p_--A(t)\mapsto\partial_w-\phi'(w)p_--\phi'(w)A(\phi(w))$、$\partial_w-p_--\tilde A(w)$。
- p.288：$\mathfrak a_+=\operatorname{span}\{p^{(i)}_+\}_{i=1}^{\ell}$、$\bigoplus_{i=2}^{\ell}\Omega^{d_i+1}_\KK\cdot p^{(i)}_+$、$d_{\mathbf k}=d_{st}+\mathbf k\chi$、$C^\bullet_{\mathbf k}(\fg)/(\mathbf k^{-1}-k^{-1})C^\bullet_{\mathbf k}(\fg)\simeq C^\bullet_k(\fg)$、$C^\bullet_\infty(\fg)\overset{\mathrm{def}}{=}C^\bullet_{\mathbf k}(\fg)/\mathbf k^{-1}\cdot C^\bullet_{\mathbf k}(\fg)$、$\mathcal W_\infty(\fg)\overset{\mathrm{def}}{=}\mathcal W_{\mathbf k}(\fg)/\mathbf k^{-1}\cdot\mathcal W_{\mathbf k}(\fg)$。
- p.289：$C^\bullet_h=C^\bullet/(\mathbf h-h)C^\bullet$、$H^0_h\simeq H^0/(\mathbf h-h)H^0$、$\mathbf k^{-1}\widehat J^a_n$ 与 $\psi^*_{\alpha,n}$、$\mathcal C(\fg)=\mathcal C'(\fg))/N_+[[t]]$（见 §5）、$\mathcal W_\infty(\fg)\simeq\Fun\Op_\fg(D)$、$(\fn_+\otimes t^{-1}\C[t^{-1}])v_1\subset v_1(\fg)$。
- p.290：$\Lie(\mathcal W_\infty(\fg))\simeq\Fun(\Op_\fg(D^\times))_{\mathrm{loc}}$、$\mathcal W_\infty(\mathfrak{sl}_2)\simeq\Sym'(\mathrm{vir}_{-6})$。

核对方式：先把底本文字层（`_底本/SY02-25/ch_blocks/ch16b.txt`）当作定位与措辞的草稿，**全部公式再按页面图逐个裁剪放大复核**——文字层会把上下标压平、把矩阵拆成单字符行，不可直接采信。两处最易出错的地方已专门放大验证：$\mathcal E_1\simeq\Omega^{\frac{n-1}{2}}$ 是**正**指数（p.283），算子端写作 $\Omega^{\frac{-n+1}{2}}\to\Omega^{\frac{n+1}{2}}$（p.284），二者正好对偶；$p_-dt$ 的 $\mathfrak{sl}_n$ 矩阵首列全 $1$、次对角为 $1$、其余 $0$（p.286）。

---

## 3. 译注清单（4 条）

| # | 位置 | 内容 | 依据 |
| --- | --- | --- | --- |
| 1 | 推论 16.5.2 后（脚注 1） | 下标是 $\frac c6$ 而不是 $c$：射影联络在坐标变换下多出 $\lambda S(\phi)$（$S$ 为 Schwarz 导数），只有 $\lambda=\frac c6$ 时 $\Der\KK$ 在 $\operatorname{Proj}_\lambda$ 上的作用才与 $Vir^*_c$ 的余伴随作用相符 | [来源：原书 p.280 §16.5.1 与 §8.2 射影联络的变换律] |
| 2 | 16.6.6 的 $\mathcal E_1$ 一行（脚注 2） | 两个指数方向相反：旗给出 $\mathcal E_1\simeq\Omega^{\frac{n-1}{2}}$，而 $n$ 阶算子从 $\Omega^{\frac{-n+1}{2}}$ 作用到 $\Omega^{\frac{n+1}{2}}$ | [来源：原书 p.283 §16.6.6 与 p.284 §16.6.6 末段] |
| 3 | 16.8 引理 16.8.1 前（脚注 3） | 粗体 $\mathbf k$ 是形式变量、普通 $k$ 是取值；$C^\bullet_{\mathbf k}(\fg)$ 是 $\C[\mathbf k^{-1}]$ 上的复形，$C^\bullet_k(\fg)$ 是 $\mathbf k=k$ 处的特殊化；$d_{\mathbf k}$ 与 $d_\infty$ 同理 | [来源：原书 p.288 §16.8 定义段] |
| 4 | 16.8.3 首句（脚注 4） | 【原文如此】$\mathcal C(\fg)=\mathcal C'(\fg))/N_+[[t]]$ 多一个右括号，按 §15.4 应为 $\mathcal C'(\fg)/N_+[[t]]$ | [来源：原书 p.289 §16.8.3；§15.4 定义] |

条数密度：9 页 4 条（约每 2.3 页 1 条），符合「每 2–3 页 ≤1 条」。

---

## 4. 新增术语（12 条，已追加至 `工程文件/work/glossary.tsv` 末尾）

tautological Poisson structure 重言泊松结构／hamiltonian reduction 哈密顿约化／moment map 矩映射／involutive ideal 对合理想／loop space 环路空间／Griffiths transversality Griffiths 横截性／classical W-algebra 经典 W-代数／reduced Poisson manifold 约化泊松流形／Kirillov–Kostant structure Kirillov–Kostant 结构／vertex Poisson superalgebra 顶点泊松超代数／subprincipal symbol 次主象征／coisson algebra coisson 代数。

已存在、本块复用而未重登：oper（保留原文）、projective connection 射影联络、theta characteristic theta 特征、jet scheme 射流概形、primitive/loop algebra 环路代数、torsor 主齐性空间、coadjoint action 余伴随作用（ch16a）、Poisson submanifold 泊松子流形（ch16a）、symbol 主象征（ch08a）、vertex Poisson algebra 顶点泊松代数（ch16a）、W-algebra W-代数（ch15a）。

**行尾**：追加时把 `glossary.tsv` 的行尾统一成 LF（原文件为 CRLF/LF 混排，372 行 CRLF），**内容未改任何既有行**。

---

## 5. 原文笔误与疑点（详见 `ch16b-formula-fixes.tsv`）

1. **p.284**「In the same way as in at the end of §16.6.2」——`in` 衍字（as in at 叠用）。中文无对应成分，译文按通顺处理，登记备查。
2. **p.288**（§16.8.3）$\mathcal C(\fg)=\mathcal C'(\fg))/N_+[[t]]$——多一个右括号。**照排＋【原文如此】＋译注 4**。
3. **p.281**（定义 16.6.4 后）「reductive algebraic algebra $\fg$」——疑为 reductive algebraic group。
4. **p.287**（引理 16.7.5 前）「operators of the form (16.6.1), with trace zero and the subdiagonal entries $-1$」——(16.6.1) 是 $*$/$+$ 矩阵，「迹零、次对角 $-1$」实指 $p_-dt$ 型算子，指代不精确。
5. **p.288**「for any $\mathbf k\ne0$」——$\mathbf k$ 是形式变量，「$\ne0$」实为对取值的条件，已由译注 3 说明。

---

## 6. 排版说明

- 小标题统一 `\statement{类型}{编号}{}`（标签 `thm:16.x.y`）与 `\para{编号}{标题}`；`\statement` 的第三参数本块均为空，双语标题或来源信息不写进编号行。
- 公式编号一律 `\tag{16.x.y}`＋`\label{eq:16.x.y}`，不自动编号；无编号显示式用 `\[ \]`；未用 `$$`、`eqnarray`、`\newcommand`。
- 两个矩阵用 `pmatrix`，行内 `&` 与 `\\` 与原书逐个对齐；`*` 用 `*`（数学模式星号），`+` 用 `+`。
- 章/节/定理的跨块引用**全部写成文字**（「第 15 章」「§16.4.3」「引理 15.2.7」），既与库内既有块一致，也保证单块编译无 `??`。
- 名次表/文献引用按库内惯例写纯文本 `[Kac3]`、`[BD3, BD2]`（不建 bib 键）。
- 未改 `preamble.tex`／`main.tex`／其他块；未新增宏（$\operatorname{Proj}$、$\operatorname{Ext}$、$\mathrm{Orb}$、$\mathfrak a$ 均为就地写法）。

---

## 7. 未决事项 / 合册注意

1. **节号显示**：`check_chunk.py` 对 b 块只 `\setcounter{chapter}{15}`（`CHAPTER_OF-1`），本块又不写 `\chapter`，故 check PDF 上显示「15.5 Virasoro 泊松结构」等；合册进第 16 章后自动成为 16.5–16.9。这是脚本对本块的预期行为，不是编号错误。
2. **渲染**：本机 poppler 缺 Adobe-GB1 语言包，`pdftoppm`/`pdftotext` 会把中文整页丢字；`mutool draw -r 105 -F png` 正常。已用 mutool 逐页目视 9 页：无溢出、无缺字、矩阵与 itemize 位置正常、4 条脚注均落在被注段落所在页。
3. **ch16a 衔接**：本块首行即 `\section{Virasoro 泊松结构}`，上一块应止于 §16.4.10（p.279 上半页，「The Lie algebra $\fg^\mathcal P$ may be defined as follows…」一段末）。若 ch16a 末尾多/少一句，合册时按 p.279 页面图对齐。
4. **$\fn_+$ 的字体**：p.289 原文该处 $\fn_+$ 疑排成粗体正体（$\mathbf n_+$），其余各处均为 fraktur $\fn_+$；本块统一用 `\fn_+`，与 ch15a/ch15b 一致。
