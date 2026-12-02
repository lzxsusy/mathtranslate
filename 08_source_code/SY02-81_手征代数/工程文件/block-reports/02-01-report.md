# 块 02-01 译稿报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/02-01.txt`（462 行，4213 词；PDF p.55–63 / 印刷页 p.53–61）
- 输出：`源码/chapters/02-01.tex`（228 行；块首 `\chapter{D-概形的几何}` + 章首题词 + `\section{D-模：回顾与记号}`；块尾止于 PDF p.63 末句「特殊情形见 2.1.7 与 2.1.8 中的例 (iii).」）
- 指标：编号段落 10（`\srcnum` 实测 10：2.1.1.–2.1.10.）；页标记 9（`% [p.53]` … `% [p.61]`）；编号公式 14（`equation*` + `\tag`）
- 中文字数：3755（仅计 CJK 汉字；含 CJK 标点为 4322）
- 块首写法：按任务书「章首写 `\chapter`、节首写 `\section`」，其后直接从 `\srcnum{2.1.1.}` 起
- 脚注：源文 13 条全部译出（`\footnote` 实测 13），另题词英译用 `\footnotemark`+`\footnotetext` 1 条；编号交给 LaTeX，不硬写

## 一、段落清单（源文 → 译文，逐段对应，无合并无省略）

| 源文位置 | 内容 | 译文 |
|---|---|---|
| p.53 | 章标题 "CHAPTER 2 / Geometry of D-schemes" | `\chapter{D-概形的几何}` |
| p.53 | 章首题词：4 行俄诗拉丁转写 + "M. I. Kovalinski, 《格里戈里·斯科沃罗达的生平…》" | `quote` 内中译韵文 + `flushright` 署名 |
| p.53 | 脚注¹：题词原文为俄文，作者英文自译 | `\footnotetext{【原书脚注】…}` 保留英文原文 |
| p.53 | 2.1 节标题 "D-modules: recollections and notation" | `\section{D-模：回顾与记号}` |
| p.53 | 引言段（D-模语言之地位；参考文献 [Ber][Ba][Kas2]；可跳过） | 1 段 |
| p.53 | 本节内容一览（2.1.1–2.1.17 逐项） | 1 段 |
| p.53 | 基域约定（特征零） | 1 段 |
| p.53 | 超对象约定（1.1.16） | 1 段 |
| p.53–54 | `\srcnum{2.1.1.}` 左、右 D-模；同伦平坦性：$\MM_{\OO}(X)$、$\MM^r(X)$/$\MM^\ell(X)$ 定义（跨 pdf 54/55 页） | 首段 |
| p.54 | 左 D-模 = 带可积联络的 $\OO$-模；主要用右 D-模并简记 $\MM(X)$；遗忘函子 $o^r$、$o^\ell$ | 1 段（`% [p.54]` 插在此段首） |
| p.54 | 左 D-模的张量积 $G\otimes L$；$\MM^\ell(X)$ 为张量范畴、$o^\ell$ 张量 | 1 段 |
| p.54 | 右⊗左 → 右（$\tau$ 的作用公式）；$\omega_X$ 的右 D-模结构 $\nu\tau=-\Lie_\tau(\nu)$ | 1 段 |
| p.54 | $L\mapsto L^r=L\omega_X$ 为等价，逆为 $M\mapsto M^\ell=M\otimes\omega_X^{-1}$ | 1 段 |
| p.54 | D-复形命名；(2.1.1.1) 典范等价；两个 $t$-结构（$\MM^r$、$\MM^\ell$ 差平移）；$o^\ell$ 的简记 | 1 段 + `(2.1.1.1)` |
| p.54 | 同伦 $\OO_X$-平坦（引 [Sp]；脚注² "K-平坦"）及等价刻画；同伦 $D_X$-平坦；与 $DR\to h$ 拟同构的判据 | 1 段 + 脚注² |
| p.54 | `\srcnum{2.1.2.}` 函子性：光滑簇态射给出 $(f_*,f^!)$ | 1 段 |
| p.54 | (2.1.2.1) 伴随图；标准相容性（基变换、紧合 $f$ 的伴随） | `(2.1.2.1)` tikzcd |
| p.54 | $f$ 拟有限 ⇒ $f_*$ 左正合；$f$ 仿射 ⇒ $f_*$ 关于 $\MM^r$ 右正合 | 1 段 |
| p.55 | (2.1.2.2) 三行函子交换图（$Rf^!$、$f^!$、$Lf^*$；$\uparrow o^r$、$\downarrow o^\ell$） | `(2.1.2.2)` tikzcd（`% [p.55]` 前有「函子图」引句） |
| p.55 | 图交换；$Rf^!$、$Lf^*$ 为标准拉回；(2.1.2.1) 等同导出函子；$f^!$ 右正合；$\MM^\ell$ 上的 $f^*$ = 带联络 $\OO$-模的拉回 | 1 段 |
| p.55 | 外张量积：$\prod\MM^r(X_i)\to\MM^r(\prod X_i)$、$\prod\MM^\ell(X_i)\to\MM^\ell(\prod X_i)$；脚注³ 超线典范同构与排序无关；$f_*$、$f^!$ 与 $\boxtimes$ 相容 | 1 段 + 脚注³ |
| p.55 | 对角嵌入 $\Delta^{(I)}$；(2.1.2.3) 对 $L_i\in D\MM^\ell(X)$；(2.1.2.4) 对 $L_i\in\MM^\ell(X)$ | 2 段 + `(2.1.2.3)`、`(2.1.2.4)` |
| p.55–56 | `\srcnum{2.1.3.}` 闭嵌入：$i_*$ 关于 $\MM^r$ 正合、$i^!$ 左正合；互逆等价；$\MM(Y)_X$（Kashiwara） | 1 段（跨页） |
| p.56 | 显式描述：$i^!N$ 为被 $\mathcal I$ 杀死的截面；$i^*L=L/\mathcal I L$；(2.1.3.1) $i_*M=i_\cdot(M\otimes_{D_X}i^*D_Y)$ | 1 段 + `(2.1.3.1)` |
| p.56 | $i_*M$ 的右 $D_Y$-模结构；等同 $M\xrightarrow{\sim}i^!i_*M$，$m\mapsto m\otimes 1$；(2.1.3.2) $i_*(M\otimes i^*L)\simeq(i_*M)\otimes L$ 及元素对应 | 2 段 + `(2.1.3.2)` |
| p.56 | `\bdhead{注.}` 奇异概形上的 D-模：$\MM(X)$ 与保守左正合 $o$；脚注⁴；$i_*$ 与 Kashiwara；$o(M)=i^!(o^ri_*M)$ | 3 段 + 脚注⁴ |
| p.56 | 两种定义：[S2]（脚注⁵ 解析框架）与 [BD] 7.10（晶体式；脚注⁶ 无穷小加厚 $i_Z$） | 1 段 + 脚注⁵⁶ |
| p.56 | `\srcnum{2.1.4.}` 拉回函子：$f^*$ 关于 $\MM^\ell$ 正合；光滑下降；$\MM^\ell(X_{\mathrm{sm}})$；光滑代数叠 | 1 段 |
| p.56 | `\bdhead{注.}`（奇异情形）$f^\dagger=f^![-\dim X/Y]$ 的 $t$-正合性与下降 | 1 段 |
| p.56 | 光滑时 $f^\dagger$ 与 $f^*$ 重合（脚注⁷ 等同 $M$ 与 $M^\ell$） | 1 段 |
| p.56 | 推广到局部完全交；$f^\dagger:=f^![-d]$ | 1 段 |
| p.56 | `\bdhead{命题.}` $f^\dagger$ 是 $t$-正合的 | 1 段 |
| p.56 | 两个证明的引语 | 1 段 |
| p.57 | `\bdhead{第一个证明.}` $H^if^!M=0$（$i<-d$），脚注⁸ 分层论证；化归 $f=\pi i$；$i_*i^!\pi^*M[n]$ 计算；仿射开嵌入直像正合 | 1 段 + 脚注⁸ |
| p.57 | `\bdhead{第二个证明.}` 闭嵌入进 $Y\times\mathbb A^n$；子概形 $X_k$ 链；$H^pf^!M$ 为直极限；Cohen–Macaulay ⇒ $H^pf_k^!M_{\OO}=0$（$p\neq -d$） | 1 段 + `\hfill$\square$` |
| p.57 | `\bdhead{注.}` 仅 Cohen–Macaulay 不够（$2\times3$ 矩阵反例） | 1 段 |
| p.57 | `\srcnum{2.1.5.}` 向量 D-丛：仿射时的局部性（2.3.6）；定义 | 1 段 |
| p.57 | 对偶 $V^\circ=\Hom_{D_X}(V^\ell,D_X)$；$(V^\circ)^\circ=V$ | 1 段 |
| p.57 | 向量 D-丛不必局部自由（[CH]、[BGK]） | 1 段 |
| p.57 | `\bdhead{例.}` 仿射曲线、$V\subset D_X$ 在 $x$ 外等于 $D_X$（脚注⁹ 长度 1 的投射消解）；与 $\hat{\OO}_x$ 的开子空间对应 | 1 段 + 脚注⁹ |
| p.57 | 局部自由时 $V=\varphi D_X$、$\varphi$ 零阶、$V=t^nD_X$、对应 $\OO_x$ 的开理想 | 1 段 |
| p.57–58 | `\srcnum{2.1.6.}` 中间 de Rham 上同调层：$h(M):=M\otimes_{D_X}\OO_X=M/M\Theta_X$；$\bar m$ | 1 段（`% [p.58]` 在此段后） |
| p.58 | $h(M)$ 看作 étale 层（第 4 章用；本章 Zariski 亦可） | 1 段 |
| p.58 | $M\otimes_{D_X}L=h(M\otimes L)$ | 1 段 |
| p.58 | `\bdhead{引理.}` (i) 非零凝聚 ⇒ $h(M)\neq0$；(ii) 无 $\OO_X$-挠 ⇒ $\Hom(L,M)\hookrightarrow\Hom(h(L),h(M))$ | 1 段（(i)(ii) 两行） |
| p.58 | `\bdhead{证明.}` (i)(a) 支撑维数归纳 + Kashiwara；脚注¹⁰ 好滤过与 EGA IV 6.9.2 | 2 段 + 脚注¹⁰ |
| p.58 | (i)(b) 对 $\dim X$ 归纳；超曲面 $i:Y\hookrightarrow X$、补集 $j:U\hookrightarrow X$；$M_Y:=i^!(j_*j^*M/M)=(i^*M^\ell)^r$；$j_\cdot j^{\cdot}h(M)=h(j_*j^*M)$、$h(i_*M_Y)=i_\cdot h(M_Y)$；$i_*M_Y$ 是 $j_*j^*M$ 的商 | 1 段 |
| p.58 | (ii)(a) $h$ 右正合 ⇒ 只需 $h(L)\to h(M)$ 非零；化归 $L,M,M/L$ 为自由 $\OO_X$-模 | 1 段 |
| p.58 | (ii)(b) $\dim X$ 归纳；$h(j_*j^*L)\to h(j_*j^*M)$ 以 $h(L_Y)\to h(M_Y)$ 为商 | 1 段 + `\hfill$\square$` |
| p.58 | `\srcnum{2.1.7.}` de Rham 复形：$DR(M)^i=M\otimes_{\OO_X}\Lambda^{-i}\Theta_X$；$h=H^0DR$；$DR(M)=M\overset{L}{\otimes}_{D_X}\OO_X$；局部投射时 $DR\to h$ 拟同构 | 1 段 |
| p.58 | $\Gamma_{DR}$、$R\Gamma_{DR}$ 的记号 | 1 段 |
| p.58 | 光滑态射：$Rf_\cdot(DR(M))\simeq DR(f_*M)$；$f_\cdot$ 为层论直像 | 1 段 |
| p.58 | (a) 整体 de Rham 上同调 $H^\cdot_{DR}=H^\cdot\pi_*M$ | 1 段 |
| p.58 | (b) 闭嵌入：$i_\cdot DR(M)\hookrightarrow DR\,i_*(M)$；$i_\cdot h(M)=h(i_*M)$ | 1 段 |
| p.59 | 情形 (b) 中 $DR(Ri^!N)\to Ri^!DR(N)$ 为拟同构（脚注¹¹ 标准正合三角） | 1 段 + 脚注¹¹ |
| p.59 | `\bdhead{引理.}` 仿射曲线上 $H^0_{DR}(X,M)\to\Gamma(X,h(M))$ 满 | 1 段 |
| p.59 | `\bdhead{证明.}` $K=\Ker d$、$I=\Img d$；$H^2(X,K)=0$、$H^1(X,M^\ell)=0$ ⇒ $H^1(X,I)=0$ | 1 段 + `\hfill$\square$` |
| p.59 | `\srcnum{2.1.8.}` 诱导 D-模（细节见 [S1]）；$B_{\mathcal D}:=B\otimes_{\OO_X}D_X$；$DR(B_{\mathcal D})$ 无环性；$b\otimes\partial\mapsto b\partial(1)$；$h(B_{\mathcal D})\simeq B$ | 1 段 + `(2.1.8.1)` |
| p.59 | $h(\varphi):h(B_{\mathcal D})\to h(C_{\mathcal D})$ 是微分算子；`(2.1.8.2)` $h:\Hom(B_{\mathcal D},C_{\mathcal D})\to\mathcal{D}\mathrm{iff}(B,C)$ 为同构；逆映射 $\psi\mapsto\psi_{\mathcal D}$、$\psi_b(f)=\psi(bf)$ | 1 段 + `(2.1.8.2)` |
| p.59 | 范畴 $\mathcal{D}\mathrm{iff}(X)$；全忠实 $\mathcal{D}\mathrm{iff}(X)\hookrightarrow\MM(X)$ | 1 段 |
| p.59 | `(2.1.8.3)` $(B\otimes_{\OO_X}N)_{\mathcal D}\simeq B_{\mathcal D}\otimes N$；$\MM^\ell(X)$ 在 $\mathcal{D}\mathrm{iff}(X)$ 上的作用（脚注¹² 通常张量积）；$\cdot_{\mathcal D}$ 与之交换 | 1 段 + `(2.1.8.3)` + 脚注¹² |
| p.59 | "恒等"函子忠实 ⇒ $P$ 上 $\mathcal{D}\mathrm{iff}(X)$-结构 = 拟凝聚 $\OO_X$-模结构的等价类 | 1 段 |
| p.59–60 | `\bdhead{注.}` $(\OO_X,D_X)$-双模；对角理想局部幂零作用；$B\mapsto B_{\mathcal D}$ 为范畴等价 | 1 段（`% [p.60]` 在此段前） |
| p.60 | `\bdhead{例.}` (i) 形式邻域可收缩；$E$ 带典范 $\mathcal{D}\mathrm{iff}(X)$-结构，与收缩选取无关 | 2 段 |
| p.60 | (i) 续：对角嵌入 $X\hookrightarrow X^n$；对应 $D_X$-模为 $\Delta^!(E\otimes_{\OO_{X^n}}D_{X^n})$ | 1 段 |
| p.60 | (ii) $DR(M)$ 是 $\mathcal{D}\mathrm{iff}(X)$ 中复形；$DR(L\otimes M)=L\otimes DR(M)$ | 1 段 |
| p.60 | (iii) $i_\cdot B\hookrightarrow i_\cdot(B\otimes_{\OO_X}D_X)\hookrightarrow i_*(B_{\mathcal D})$；$\gamma:(i_\cdot B)_{\mathcal D}\to i_*(B_{\mathcal D})$ 为同构 | 1 段 |
| p.60 | `\srcnum{2.1.9.}` $DR(M)$ 为 $\mathcal{D}\mathrm{iff}(X)$ 中复形（一阶微分算子）；$DR(M)_{\mathcal D}$；$H^0DR(M)_{\mathcal D}\simeq M$ | 1 段 + `(2.1.9.1)` |
| p.60 | `\srcnum{2.1.10.}` DG 范畴间函子 `(2.1.10.1)` $DR$ 与 $\cdot_{\mathcal D}$；自然态射 $\nu,\mu$ | 1 段 + `(2.1.10.1)` |
| p.60 | $\mathcal{D}\mathrm{iff}(X)$ 非阿贝尔；仿 Saito 定义拟同构；导出范畴 $D\mathcal{D}\mathrm{iff}(X)$ | 1 段 |
| p.60 | `\bdhead{注.}` 朴素拟同构；$\OO$-平坦 $N$ 的判据；有界凝聚时朴素 ⇒ 拟同构（脚注¹³ 锥的最高上同调）；一般情形反例 $B=DR(M)$、$C=0$ | 3 段 + 脚注¹³ |
| p.60–61 | $\mu,\nu$ 相容：$DR(\mu_M),\nu_{DR(M)}$ 同伦；`% [p.61]` 后接 $(\nu_B)_{\mathcal D},\mu_{B_{\mathcal D}}$ | 1 段（跨页） |
| p.61 | 等价 `(2.1.10.2)` $D\MM(X)\rightleftarrows D\mathcal{D}\mathrm{iff}(X)$ | `(2.1.10.2)` |
| p.61 | 层论推前 $Rf_\cdot$ 与 $f_*$ 等同；`(2.1.10.3)` $DR(f_*M)=Rf_\cdot DR(M)$、$f_*(B_{\mathcal D})=(Rf_\cdot(B))_{\mathcal D}$；末句「特殊情形见 2.1.7 与 2.1.8 中的例 (iii)」 | 2 段 + `(2.1.10.3)` |

合计：正文段落 71 个（含引句、注、例、证明），与源文逐段一一对应；脚注 13 条齐全。

## 二、公式清单

编号式 14 个，均用 `equation*` + `\tag`，编号与源文完全一致：

- (2.1.1.1) `D\MM^\ell(X)\xrightarrow{\sim}D\MM^r(X),\quad L\mapsto L\omega_X[\dim X]`
- (2.1.2.1) tikzcd：`D\MM(X)\arrow[r,"f_*",shift left] & D\MM(Y)\arrow[l,"f^!",shift left]`
- (2.1.2.2) tikzcd 三行：$D\MM_{\OO}(X)\xleftarrow{Rf^!}D\MM_{\OO}(Y)$；$D\MM(X)\xleftarrow{f^!}D\MM(Y)$；$D\MM_{\OO}(X)\xleftarrow{Lf^*}D\MM_{\OO}(Y)$，竖箭头 $\uparrow o^r$（中行→上行）、$\downarrow o^\ell$（中行→下行）
- (2.1.2.3) `\bigotimes L_i=\Delta^{(I)!}(\boxtimes L_i)`
- (2.1.2.4) `\bigotimes L_i=\Delta^{(I)*}(\boxtimes L_i)`
- (2.1.3.1) `i_*M=i_\cdot(M\otimes_{D_X}i^*D_Y)`
- (2.1.3.2) `i_*(M\otimes i^*L)\xrightarrow{\sim}(i_*M)\otimes L`
- (2.1.8.1) `\nu_B:DR(B_{\mathcal D})\to B`
- (2.1.8.2) `h:\Hom(B_{\mathcal D},C_{\mathcal D})\to\mathcal{D}\mathrm{iff}(B,C)`
- (2.1.8.3) `(B\otimes_{\OO_X}N)_{\mathcal D}\xrightarrow{\sim}B_{\mathcal D}\otimes N,\ (b\otimes n)\otimes\partial\mapsto(b\otimes n)\partial`
- (2.1.9.1) `\mu_M:DR(M)_{\mathcal D}\to M`
- (2.1.10.1) `DR:C\MM(X)\to C\mathcal{D}\mathrm{iff}(X),\quad \cdot_{\mathcal D}:C\mathcal{D}\mathrm{iff}(X)\to C\MM(X)`
- (2.1.10.2) `D\MM(X)\ \overset{\sim}{\rightleftarrows}\ D\mathcal{D}\mathrm{iff}(X)`
- (2.1.10.3) `DR(f_*M)=Rf_\cdot DR(M),\quad f_*(B_{\mathcal D})=(Rf_\cdot(B))_{\mathcal D}`

未编号的照录为行内或行间式（择要）：$(Lf^*F)\otimes\omega_X[\dim X]=Rf^!(F\otimes\omega_Y[\dim Y])$；$\prod\MM^r(X_i)\to\MM^r(\prod X_i)$、$\prod\MM^\ell(X_i)\to\MM^\ell(\prod X_i)$；$\omega_{\Pi X_i}[\dim\Pi X_i]\simeq\boxtimes(\omega_{X_i}[\dim X_i])$；$(\prod f_i)_*(\boxtimes M_i)=\boxtimes(f_{i*}M_i)$、$(\prod f_i)^!(\boxtimes N_i)=\boxtimes(f_i^!N_i)$；$i^*L=L/\mathcal I L$；$M\xrightarrow{\sim}i^!i_*M$，$m\mapsto m\otimes 1$；$o(M)=i^!(o^ri_*M)$；$f^\dagger:=f^![-\dim X/Y]$；$f^\dagger:=f^![-d]$；$i_*f^!M=i_*i^!\pi^*M[n]$；$M_Y:=i^!(j_*j^*M/M)=(i^*M^\ell)^r$；$h(M):=M\otimes_{D_X}\OO_X=M/M\Theta_X$；$DR(M)^i:=M\otimes_{\OO_X}\Lambda^{-i}\Theta_X$；$DR(M)=M\overset{L}{\otimes}_{D_X}\OO_X$；$Rf_\cdot(DR(M))\simeq DR(f_*M)$；$H^\cdot_{DR}(X,M)=H^\cdot\pi_*M$；$i_\cdot DR(M)\hookrightarrow DR\,i_*(M)$；$B_{\mathcal D}:=B\otimes_{\OO_X}D_X$；$b\otimes\partial\mapsto b\partial(1)$；$\psi_b(f)=\psi(bf)$；$\psi_{\mathcal D}:b\otimes\partial\mapsto\psi_b\partial$；$\Ker(\OO_X\otimes_k\OO_X\xrightarrow{\cdot}\OO_X)$；$\Delta^!(E\otimes_{\OO_{X^n}}D_{X^n})$；$i_\cdot B\hookrightarrow i_\cdot(B\otimes_{\OO_X}D_X)\hookrightarrow i_*(B_{\mathcal D})$；$\id_N\otimes\psi$；$DR(\mu_M),\nu_{DR(M)}:DR(DR(M)_{\mathcal D})\to DR(M)$。

公式逐条对照 page 图（p057、p059、p060、p061；1275×1650）核对过上标/下标、$\otimes$ 的下标（$_{D_X}$、$_{\OO_X}$、$_{\OO_{X^n}}$）、$\overset{L}{\otimes}$ 的上标 L、$\Delta^{(I)!}$ 与 $\Delta^{(I)*}$、$i_\cdot$ 与 $i_*$ 的字形区别。

## 三、术语处理

冻结术语按 `术语表.tsv` 照用（chiral algebra 手征代数、D-module D-模、de Rham 不译、Kashiwara 引理、Cohen–Macaulay、quasi-coherent 拟凝聚、flabby 等从表）。本块新出现、术语表未收的处理（建议入表）：

| 英文 | 译法 | 备注 |
|---|---|---|
| left / right D-module | 左 / 右 D-模 | 简称「D-模」指右 D-模，与源文一致 |
| t-structure | $t$-结构 | 保留 $t$ |
| canonical equivalence | 典范等价 | (2.1.1.1) |
| homotopically flat (homotopically $\OO_X$-flat) | 同伦平坦（同伦 $\OO_X$-平坦） | 脚注² 注明即 Spaltenstein 的「$K$-平坦」 |
| D-complex | D-复形 | |
| functoriality | 函子性 | |
| base change | 基变换 | |
| proper | 紧合的 | |
| quasi-finite / affine | 拟有限 / 仿射 | |
| exterior tensor product | 外张量积 | |
| diagonal embedding | 对角嵌入 | |
| closed embedding | 闭嵌入 | |
| right adjoint | 右伴随 | |
| closed embedding (Kashiwara's lemma) | 闭嵌入（Kashiwara 引理） | |
| ideal sheaf | 理想 | 源文作 "the ideal $\mathcal I\subset\OO_Y$" |
| locally complete intersection | 局部完全交 | |
| pure relative dimension | 纯相对维数 | |
| smooth descent | 光滑下降 | |
| smooth topology | 光滑拓扑 | |
| algebraic stack | 代数叠 | |
| vector D-bundle | 向量 D-丛 | 首现附英文 |
| locally projective | 局部投射 | |
| dual | 对偶 | |
| null-homotopic / acyclic | 无环的 | |
| middle de Rham cohomology sheaf | 中间 de Rham 上同调层 | |
| $\OO_X$-torsion | $\OO_X$-挠 | 无挠 = no torsion |
| good filtration | 好滤过 | |
| normal bundle | 法丛 | |
| hypersurface | 超曲面 | |
| complement | 补集 | |
| generic point | 一般点 | |
| support | 支撑 | |
| de Rham complex | de Rham 复形 | de Rham 不译 |
| quasi-isomorphism | 拟同构 | |
| global de Rham cohomology | 整体 de Rham 上同调 | |
| push-forward | 推前 | |
| sheaf-theoretical direct image | 层论直像 | $f_\cdot$ |
| induced D-module | 诱导 D-模 | |
| differential operator | 微分算子 | |
| faithfully full functor | 全忠实函子 | |
| action (of tensor category) | 作用 | |
| $(\OO_X,D_X)$-bimodule | $(\OO_X,D_X)$-双模 | |
| locally nilpotent | 局部幂零 | |
| formal neighborhood | 形式邻域 | |
| retraction | 收缩 | |
| set-theoretically supported | （作为集合）支撑在 | |
| naive quasi-isomorphism | 朴素拟同构 | |
| DG category | DG 范畴 | |
| bounded above | 有界于上 | |
| cone | 锥 | |
| field of fractions | 分式域 | |
| constant sheaf | 常值层 | |

记号层面另作统一（未改原书记号）：$\MM^r$、$\MM^\ell$、$\MM_{\OO}$、$\MM(X)$、$D\MM(X)$；$i_\cdot$/$f_\cdot$ 为层论直像、$i_*$/$f_*$ 为 D-模直像；$V^\circ$ 为对偶；$\mathcal{D}\mathrm{iff}(X)$ 为微分算子范畴（源文正文作花体 $\mathcal Diff$，(2.1.8.2) 作直立体 Diff，译文统一为 $\mathcal{D}\mathrm{iff}$）。

## 四、与源文的不一致 / 存疑点

1. **页标记落点**：p.54、p.56、p.58、p.59、p.60、p.61 的页界都落在段落中间，页中无编号，故 `% [p.N]` 一律插在该跨页段落的下一个段落开头（p.54 的标记即插在 2.1.1 首段与「左 D-模与带可积联络的 $\OO$-模…」之间）。页标记数 9 与任务书页数 9 相符，不重复、不遗漏。
2. **$j_\cdot j^{\cdot}h(M)$**：p.060 页面图与文本层均作 $j_\cdot j^{\cdot}$（第二个 $j$ 是上标点），据此判为层论拉回（$j^{-1}$），照录为 `j_\cdot j^{\cdot}`。若通读时认为应作 $j^*$，只需改此一处。
3. **(2.1.2.2) 竖箭头方向**：页面图上 $\uparrow o^r$ 由中行指向顶行、$\downarrow o^\ell$ 由中行指向底行，与「遗忘函子」通常的书写方向相反；译文用 tikzcd 的 `[u]`/`[d]` 原样复现，未「纠正」。
4. **$f^\dagger=f^![-\dim X/Y]$**：源文写作 `\dim X/Y`（非 $\dim X - \dim Y$），照录。
5. **2.1.4 命题的表述**：源文「for every D-module $M$ on $Y$, $f^\dagger M$ is a D-module」字面上是同义反复，译文补足为「$f^\dagger M$ 是 $X$ 上的 D-模」以通顺，语义未增删。
6. **题词**：原书只给俄文的拉丁转写，英译在脚注里。译文正文排中译韵文（保留「树林 / 坟冢 / 音乐」三行结构），脚注保留作者英文自译原文并冠「【原书脚注】」，依 01-01 的既定体例。
7. **脚注编号**：13 条脚注用 LaTeX 自动编号，不硬写 1–13；全书累计编号由主文件编译决定（本块单独编译时为 1–13）。
8. **$\mathcal{D}\mathrm{iff}$ 字形**：(2.1.8.2) 源文右端作直立体 Diff，正文其余作花体 $\mathcal Diff$；译文统一花体 `\mathcal{D}\mathrm{iff}`，未在两处之间切换。
9. **$H^\cdot$ 与 $H^i$**：源文混用 $H^\cdot_{DR}(X,M)$（p.58 (a)）与 $H^i$；译文照录，未统一。
10. **块边界**：块首含章标题与题词（任务书要求章首写 `\chapter`）；块尾止于 p.61 末句「特殊情形见 2.1.7 与 2.1.8 中的例 (iii).」，2.1.11「拟诱导 D-模」不在本块，未译、未越界。

## 五、图表

- (2.1.2.1)：两结点伴随图，用 tikzcd，`shift left` 双向箭头。
- (2.1.2.2)：三行两列的函子图，用 tikzcd（`column sep=large,row sep=large`），横向三条箭头（$Rf^!$、$f^!$、$Lf^*$ 均自右向左）、四条竖箭头（顶行 $\uparrow o^r$ 两条、底行 $\downarrow o^\ell$ 两条），图前有引句「函子图」。
- 本块无插图、无 `% DIAGRAM-MISSING`。

## 六、自检

- `\srcnum` 计数：10（2.1.1.、2.1.2.、2.1.3.、2.1.4.、2.1.5.、2.1.6.、2.1.7.、2.1.8.、2.1.9.、2.1.10.）= 任务书指标 10
- 页标记：`% [p.53]` … `% [p.61]` 共 9 个（`grep -c '^% \[p\.'` = 9）= 任务书页数 9
- 反斜杠：全部单写（无 `\\chapter` 一类双写）；文件内无 Markdown 围栏（`grep -c '```'` = 0）
- 配平：花括号 278/278；`$` 1146（偶数）；`\begin`/`\end` 各 18；`equation*` 14 对（与 14 个 tag 一一对应）
- 编号公式的 tag 与源文精确一致：2.1.1.1、2.1.2.1–2.1.2.4、2.1.3.1、2.1.3.2、2.1.8.1–2.1.8.3、2.1.9.1、2.1.10.1–2.1.10.3
- 编译：在临时探针文件（`\input{preamble}` + `\input{chapters/02-01}`）上用 `xelatex -interaction=nonstopmode -halt-on-error` 编译，exit 0，7 页，0 错误；log 中 Overfull / Underfull / Missing character 计数为 0（探针文件与中间产物已删除，未进仓库）
- 英文残留：去掉行内/行间公式与命令后，唯一的长英文串是题词脚注里的作者英译原文（有意保留），无整句未译
- 中文字数：3755（CJK 汉字），含 CJK 标点 4322
