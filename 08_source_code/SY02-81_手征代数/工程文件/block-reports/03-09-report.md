# 块报告 · 03-09

## 1. 基本信息

- 底本：`C:\Users\admin\Downloads\bd_src\chunks_v2\03-09.txt`（660 行，23 967 字节）
- 原书印刷页：**p.215–p.223**（PDF 217–225），页标记 9 个
- 块首：`3.7.6. Let I be a finite set.`（编号段落；本节 3.7 的 `\section{从 Lie* 代数到手征代数}` 已在前块给出，故直接 `\srcnum`）
- 块尾：`... so we have defined a pseudo-tensor structure M(X, L^{ch})^{ch} on M(X, L^{ch}).`（3.7.16 末句）
- 交付：`源码/chapters/03-09.tex`（235 行）
- 中文字数（汉字计）：**3353**

## 2. 编号段落清单（共 11 个）

| 编号 | 页码 | 内容 |
|---|---|---|
| 3.7.6. | p.215–216 | **手征包络的构造**：$p_I$、$j_I:V=V_{\tilde I}\hookrightarrow X\times X^I$、$V_{(x_i)}$、$\mathrm{DR}(L)=\Cone(L\otimes\Theta_X\to L)$；(3.7.6.1) $L^\natural_{X^I}:=H^0(p_Ij_I)_\bullet j_I^*(\mathrm{DR}(L)\boxtimes\mathcal O_{X^I})$、纤维 $H^0_{DR}(V_{(x_i)},L)=\Gamma(V_{(x_i)},h(L))$、$L^{\natural r}_{X^I}$；(i) 对角嵌入 $\Delta^{(I/S)}$、(3.7.6.2)、$\mathcal R(X)$ 上的左 $\mathcal D$-模、标准态射 $\pi:J\to I$ 与 (3.7.6.3)；p.216：$J=\emptyset$ 时 $L^\natural_0=\Gamma(X,h(L))$、(3.7.6.4)；(ii) 余核 $L^\ell_{X^I}=H^0p_{I\bullet}\tilde F_{X^I}$、$\tilde\Phi_{X^I}$、$X$-局部性、$S\in\mathcal Q(I)$ 与 (3.7.6.5)、$j^{(I)*}\prod_ip_i^*L^\ell$；(3.7.6.5) 的另一解释 → 交换图 (3.7.6.6) 与竖直嵌入余核的态射；(iii) $L^\natural_{X^I}$ 的张量范畴李代数结构：$*\text{-}$括号 → $((p_Ij_I)_\bullet j_I^*(\mathrm{DR}(L)\boxtimes\mathcal O))^{\otimes 2}\to(p_Ij_I)_\bullet j_I^*(\Delta^{\bullet}\mathrm{DR}(\Delta_*L)\boxtimes\mathcal O)$ → $[\,]^\natural$；与李代数结构的相容性 |
| 3.7.7. | p.217 | **因子化代数 $V$**：(3.7.7.1) $V_{X^I}:=U(L^\natural_{X^I})/U(L^\natural_{X^I})L^\natural_0$、真空表示、$U(L^\natural)$ 与 $V$ 是 $\mathcal R(X)$ 上的左 $\mathcal D$-模、因子化同构 $c$ 由 (3.7.6.6) 给出、(3.7.7.2) $\boxtimes_SV_{X^{I_s}}\to\bigotimes_SU(L^\natural_{X^I})/U(L^\natural_{X^I})q_s^*L^\natural_{X^{I\setminus I_s}}\leftarrow V_{X^I}$ |
| 3.7.8. | p.217–218 | **引理**（$U(L_1)/U(L_1)N_1\xrightarrow{\sim}U(L_2)/U(L_2)N_2$）+ **注**（$U(L_1)\otimes_{U(N_1)}U(N_2)\xrightarrow{\sim}U(L_2)$，脚注 54）；**第一个证明** (i)(ii)(iii)：(a)(b)、$\Hom_{L_1}(Q\otimes P_1,R)=\Hom_{L_1}(P_1,\Hom(Q,R))=\Hom_{N_1}(Q,R)$、$a:L_2\otimes P_1\to P_1$；p.218：$a$ 是李作用（$\Lambda^2L_2\otimes P_1$）、**第二个证明**（Lie DG 代数 $\tilde L,\tilde N$、同调 Chevalley 复形 $C$、$C=U(\tilde L)\otimes\Sym(\tilde N[1])$、$\mathrm{gr}_iC=\Sym^i(\Cone(\tilde N\to\tilde L))=L\Sym^i(L/N)$、提升图、$\varphi_C$ 拟同构）；**注**（$V_X$ 的 étale 局部性） |
| 3.7.9. | p.218–219 | **引理**（$V$ 是因子化代数，$\mathcal D$-模结构＝标准结构）+ **证明**（沿余维 1 对角线的平坦性）；p.219：$q:X^n\to X^{n-1}$、$p:X^n\to X$、(3.7.9.1) $0\to q^*L^\natural_{X^{n-1}}\to L^\natural_{X^n}\to j'_*j'^*p^*L^\ell_X\to 0$、PBW $\mathrm{gr}U=\Sym$、两步滤过、$Q=U(L^\natural_{X^n})/q^*U(L^\natural_{X^{n-1}})$、(3.7.9.2) $0\to q^*V_{X^{n-1}}\to V_{X^n}\to Q_{L^\natural_0}\to 0$ |
| 3.7.10. | p.219 | $V^r$ 与手征乘积 $\mu:j_*j^*V_X\boxtimes V_X\to\Delta_*V_X$ 的显式描述（$j_*j^*V_{X\times X}\xrightarrow{\sim}j_*j^*V_X\boxtimes V_X$、$1_{X\times X}\mapsto1_X\boxtimes1_X$、$\mu$ 的复合与 $\Delta^*V_{X\times X}=V_X$）；$i:L\to V^r$ 的引入 |
| 3.7.11. | p.219–220 | **命题**（$i:L\to V^r$ 是 Lie*-代数态射并满足泛性 $\Hom_{\mathcal{CA}(X)}(V^r,A)\cong\Hom_{\Lie^*(X)}(L,A^{\Lie})$）+ **证明**：一般构造（$A^\natural_X:=A^{\Lie\natural}_X$、$H^0p_{2*}j_*j^*A\boxtimes M=A^\natural_X\otimes M$、(3.7.11.1) $\bullet=\bullet_M:=p_{2*}(\mu_M)$、练习、$\bullet_M$ 决定 $\mu_M$、$A^\natural_X\to A^\ell$ 与标准投影一致）、子引理 $\bullet_L$ 与 $L^\natural$-作用一致（$V^{r\natural}_X:=H^0p_{2*}j_*j^*p_1^*V_X$、$l'(l\bullet_Lv)=[l',l]\bullet_Lv+l\bullet_L(l'v)$）、命题证明的完成（$\tilde\psi:V_X\to A^\ell$、$\tilde\psi i=\psi$） |
| 3.7.12. | p.220–221 | (3.7.12.1) $U(\prod L_\alpha)\xrightarrow{\sim}\otimes U(L_\alpha)$（跨页断句：p.220 末 "…(see 3.4.15 and"，p.221 首 "3.7.1)…"）；对角映射给出余积 $U(L)\to U(L)\otimes U(L)$，$U(L)$ 是 Hopf 手征代数 |
| 3.7.13. | p.221 | 手征 PBW：$A_0\subset A_1\subset\cdots$、1-生成滤过（$j_*j^*A_i\boxtimes A_j\to\Delta_*A_{i+j}$ 满射）、$A_{i+1}:=\mu(j_*j^*A_1\boxtimes A_i)$、由 $(R,M)$ 或由 $M$ 生成、$M$ 正规化 $R$、$\Sym^\bullet M^\ell\to\mathrm{gr}_\bullet A^\ell$ 与 Coisson 括号相容 |
| 3.7.14. | p.221–222 | $L^{tor}$、$L\to U(L)$ 零化 $[L^{tor},L^{tor}]$、$U(L)\xrightarrow{\sim}U(L/[L^{tor},L^{tor}])$、PBW 滤过、(3.7.14.1) $\Sym^\bullet L^\ell\twoheadrightarrow\mathrm{gr}_\bullet U(L)^\ell$、(3.7.14.2) $\Sym^\bullet(L/[L^{tor},L^{tor}])^\ell\twoheadrightarrow\mathrm{gr}_\bullet U(L)^\ell$、**定理**（(3.7.14.2) 是同构；$L$ 为 $\mathcal O_X$-平坦时 (3.7.14.1) 亦同构）+ **证明**（$H^0\mathrm{gr}_iC$、$H^{-1}\mathrm{gr}_iC$、$d^{-2,1}_1$ 与 Lie*-括号一致、脚注 58、高阶 $d^{p,q}_r$ 消失） |
| 3.7.15. | p.222 | $U(L)$-模的显式描述：**命题**（$\Ind=\Ind_L:\mathcal M(X,L)\to\mathcal M(X,U(L))$ 是左伴随诱导函子）+ **证明**（$L\oplus M$ 与 $\mathbb G_m$-分次）+ (3.7.15.2) $\Ind M\xrightarrow{\sim}U(L^\natural_X)\otimes_{U(L^\natural_0)\otimes\mathcal O_X}M$ + **注** (i)(ii)(iii)（PBW 滤过 $(\Ind M)_i=U(L)_iM$、$(\Sym L)\otimes M\twoheadrightarrow\mathrm{gr}\Ind M$、$\Ind_A$ 的分解 $N\mapsto N/JN$、$\mathcal O$-模版本） |
| 3.7.16. | p.222–223 | **手征 $L$-模 / $L^{ch}$-模的定义**：$\mu=\mu_{LM}\in P^{ch}_2(\{L,M\},M)$、$j':U'\hookrightarrow X^3$、截断李作用公理、(3.7.16.1) $j'_*j'^*(L\boxtimes L\boxtimes M)\to\Delta^{1=2}_*j_*j^*(L\boxtimes M)\to\Delta^{(3)}_*M$、$\Delta^{1=2}:(x,y)\mapsto(x,x,y)$、$[\,]_L\boxtimes\id_M$、$\Delta^{1=2}_*(\mu_{LM})$；**例**（$M$ 支撑于 $x$：$j_{x*}j_x^*L$ 的 $*$-作用）；p.223：$\mathcal M(X,L^{ch})$ 是阿贝尔范畴、$L^{ch}$-运算的相容性条件、$P^{ch}_{L^{ch}I}(\{M_i\},N)$、伪张量结构 $\mathcal M(X,L^{ch})^{ch}$ |

无编号但已译出的段落：`Remark.`（3.7.6 前无；3.7.8 的注、3.7.8 第二个证明后的注、3.7.15 的注 (i)(ii)(iii)）、`Lemma.`（3.7.8、3.7.9）、`Proposition.`（3.7.11、3.7.15）、`Theorem.`（3.7.14）、`Proof.`（3.7.8 两个、3.7.9、3.7.11、3.7.14、3.7.15）、`Sublemma.` 与 `Proof of Sublemma.`、`End of proof of Proposition.`、`Exercise:`、`Example.`、脚注 53–59。

## 3. 编号段落数核对（任务书 vs 源文）

任务书标“编号段落 11 个，首 3.7.6.，末 3.7.16.”。逐字核对源文：**确为 11 个**（源文第 2、169、197、289、358、379、498、514、527、573、615 行），与任务书一致，**不存在折行误计**。

两处易误计的地方已排除：

1. 源文 p.221 页首行 `3.7.1) that one has a canonical isomorphism...` 是 3.7.12 那句话的**跨页续行**（p.220 末为 `...(see 3.4.15 and`），不是编号段落；本块把 `% [p.221]` 页标记插在“与 3.4.15 与”之后、`3.7.1）`之前，句子不断行。
2. 源自 03-08 块尾的斜体行 `In 3.7.6–3.7.11 we assume that X is affine.`（p.215 上半，03-08.txt:430）**不属本块**，未重复收录；本块从 `3.7.6.` 起。

故 `\srcnum` 数 = 11，与任务书、源文三者一致。

## 4. 新术语（术语表未收，建议入库）

| english | 建议中译 | 依据 |
|---|---|---|
| chiral envelope | 手征包络 | 术语表 chiral 已收，envelope 新配 |
| vacuum representation | 真空表示 | vacuum 按表作“真空” |
| standard morphism | 标准态射 | 3.4.x 的 *standard morphisms*，与 factorizable 结构配套 |
| enveloping associative algebra | 包络结合代数 | enveloping algebra 已收，此处强调 associative |
| homological Chevalley complex | 同调 Chevalley 复形 | Chevalley 保留，homological 作“同调”区别于 cohomological |
| coinvariants | 余不变量 | co- 统一作“余” |
| 1-generated (filtration) | 1-生成的 | 原文数字前缀，保留 |
| normalizes | 正规化 | $M$ normalizes $R$ |
| torsion submodule | 挠子模 | torsion 按表作“挠” |
| sublemma | 子引理 | |
| truncated version (of the axiom) | “截断”版本 | 原文带引号，译文保留引号 |
| Lie DG algebra | Lie DG 代数 | DG 保留 |
| $*$-bracket / $*$-action | $*$-括号 / $*$-作用 | 符号保留 |

## 5. 公式与源文不一致处（均已回看页面图 p217–p225）

1. **p.215，(3.7.6.1)**：文本层作 `H0(pIjI)·`，页面图放大后确认是**下标 bullet**，故作 $H^0(p_Ij_I)_{\bullet}$；同一段的右模版本 `H0(pIjI)∗` 为**下标 star**，作 $(p_Ij_I)_*$。二者不同，照录。
2. **p.215，左 $p_I^*\mathcal D_X$-模**：文本层作 `p·I D_X`，页面图 $p_I$ 右上有一极小标记，按数学含义与版式作 $p_I^*\mathcal D_X$（**待确认**，见第 9 节）。
3. **p.215，$j_I:V=V_{\tilde I}$**：文本层作 `V = VJ`，页面图确为 $V_{\tilde I}$（$I$ 上有波浪号）。
4. **p.216，(ii)**：文本层作 `F ˜ XI`、`Φ XI`，页面图是**上标波浪号** $\tilde F_{X^I}$、$\tilde\Phi_{X^I}$；$H^0p_{I\bullet}\tilde F$ 的下标 bullet 亦按图。
5. **p.216，(3.7.6.6)**：文本层把 $\prod$ 抽成 `Q`，按图全部重建为 $\prod_S$、$\prod_i$；图中 $(L^\natural_{X^I})^{S}$ 的**上标 $S$** 表示 $S$ 重积（与下一行 $\prod_Sq_s^*L^\natural_{X^{I\setminus I_s}}$ 对应），照录。
6. **p.216，(iii)**：`(pIjI)·j∗I (∆·DR(∆∗L)⊠OXI)`，放大裁切图确认 $\Delta$ 上是**上标 bullet**，作 $\Delta^{\bullet}\mathrm{DR}(\Delta_*L)$（**存疑**，见第 9 节）。
7. **p.217，(3.7.7.2)**：文本层作 `⊗S .../U(L♮XI )q∗sL♮XI\Is`，按图重建为 $\bigotimes_S U(L^\natural_{X^I})/U(L^\natural_{X^I})q_s^*L^\natural_{X^{I\setminus I_s}}$（分子随 $s$ 变化，外套 $\bigotimes_S$）。
8. **p.218，第二个证明**：`L̃1 := L1 × N2` 等四项与页面图逐字核对一致（脚注 54）；$\Cone(\tilde N\to\tilde L)$、$L\Sym^i(L/N)$ 照录。
9. **p.219–220**：$H^0p_{2*}j_*j^*A\boxtimes M=H^0(p_{2*}j_*j^*A\boxtimes\omega_X)\otimes^!M=A^\natural_X\otimes M$ 中的 $\otimes^!$（shriek 张量）与图一致；$A^\natural_X:=A^{\Lie\natural}_X$ 的上标两段照录。
10. **p.221，(3.7.12.1)**：文本层把 $\prod$ 抽成 `Q`，实为**乘积** $U(\prod L_\alpha)$（不是 $\coprod$），按图作 $\prod$。
11. **p.221–222，3.7.14 证明**：`Ltor`（多处）与文本层的 `Ltors` 混用；页面图一律作 $L^{tor}$，译文统一为 $L^{tor}$。$H^{-1}\mathrm{gr}_iC=\cdots$ 在原本中是**行内无编号公式**（跨两行），本块改为无编号两行 `aligned` 展示（**不改编号**，仅为可读性与避免溢出）。
12. **p.222，(3.7.16.1)**：`∆1=2 ∗ j∗j∗(L⊠M)` 按图作 $\Delta^{1=2}_*j_*j^*(L\boxtimes M)$；其后 `∆(3) ∗ M` 作 $\Delta^{(3)}_*M$。
13. **文本层坏点重建**（均据页面图）：`F˜`→$\tilde F$；`Φ˜`→$\tilde\Phi$；`q∗s`→$q_s^*$；`j[I/S]∗`→$j^{[I/S]*}$；`ΠS`→$\prod_S$；`⊗S`→$\bigotimes_S$（3.7.7.2）与 $\otimes_S$（3.7.6.5 的 $\prod$）区分；`DR(L)`→$\mathrm{DR}(L)$；`Cone`→$\Cone$；`Sym`→$\Sym$；`TorOX`→$\Tor^{\mathcal O_X}$；`Σ2`→$_{\Sigma_2}$；`sgn`→$\mathrm{sgn}$。
14. **记号体例**：$P^{ch}_2$、$P^{ch}_3$、$P^{ch}_I$ 保留斜体上标；$\mathcal M^\ell$、$\mathcal M^r$、$\mathcal R(X)$、$\mathcal Q(I)$ 照原书；$\mathbb G_m$、$\mathbb Z$、$\Lambda^2$ 按图。

## 6. 图表

本块含 **2 个交换图**，均以 `tikzcd` 重建，无 `% DIAGRAM-MISSING`、无 `% DIAGRAM-CHECK`：

1. **(3.7.6.6)**（p.216，带编号）：三列两行——上行 $\prod_Sp_s^*L^\natural_{X^{I_s}}\to(L^\natural_{X^I})^S\leftarrow L^\natural_{X^I}$，下行 $(L^\natural_0\otimes\mathcal O_{X^I})^S\to\prod_Sq_s^*L^\natural_{X^{I\setminus I_s}}\leftarrow L^\natural_0\otimes\mathcal O_{X^I}$；三个竖箭头**向上**（嵌入），按图用 `\arrow[u, hook]` 画在下列单元上。
2. **3.7.8 第二个证明中的提升图**（p.218，无编号）：$\tilde L_1\xrightarrow{\tilde\varphi_L}\tilde L_2$、$\tilde N_1\xrightarrow{\tilde\varphi_N}\tilde N_2$，竖箭头向上（嵌入），同样处理。

## 7. 自检结果

| 项目 | 结果 |
|---|---|
| `grep -c '\srcnum'` | **11**（= 源文 11 个编号段落） |
| 页标记 `% [p.NNN]` | **9**（p.215、216、217、218、219、220、221、222、223） |
| Markdown 围栏 ` ``` ` | 0 |
| `\begin`/`\end` | 20 / 20（17 个 `equation*` + 2 个 `tikzcd` + 1 个 `aligned`） |
| 编号公式 `\tag` | **17**（3.7.6.1–6、3.7.7.1–2、3.7.9.1–2、3.7.11.1、3.7.12.1、3.7.14.1–2、3.7.15.1–2、3.7.16.1），与源文编号逐一对应，无增无减 |
| 脚注 | 7（对应原书 53–59） |
| 花括号 | 470 / 470 平衡 |
| `$` | 1034，成对 |
| 双反斜杠 `\\` | 3（全部是 `tikzcd`/`aligned` 的行分隔符，非转义命令） |
| 禁用命令（`\newcommand/\label/\ref/\cite/\usepackage/\documentclass/\def`） | 0 |
| 英文整段残留 | 无（仅保留 de Rham、Chevalley、Lie、Coisson、Hopf、étale、Tor、Cone、DG 等固定术语与符号，及首现括注） |
| 测试编译 | 用项目 `preamble.tex` 套 wrapper 试编译（xelatex，两遍）：**0 error、0 Overfull、0 Missing character**，7 页；仅中文断行的 Underfull hbox 提示（正常）。逐页看版式：两个交换图、17 个编号公式、长公式（3.7.14 证明）均在版心内 |

## 8. 跳过内容

- p.215 上半属上一块（03-08）的 3.7.4–3.7.5 及斜体行 `In 3.7.6–3.7.11 we assume that X is affine.`：不属本块，未收录（已核 03-08.txt:430）。
- p.223 本块末句之后（`3.7.17.` 起，含 (3.7.18.1)）属下一块（03-10），未收录。
- 本块正文、脚注 53–59 全部译出，无省略、无合并、无概括。

## 9. 待确认

1. **(3.7.6.1) 的 $(p_Ij_I)_{\bullet}$ 与右版本的 $(p_Ij_I)_{*}$**：原书此处记号极小，已按放大图区分作下标 bullet / 下标 star，供统稿核对（两处若统一成 $*$ 会改变数学含义：前者是复形的前推，后者是 0 次前推）。
2. **左 $p_I^*\mathcal D_X$-模**：源文该处上标几乎不可辨，按其数学含义作 $p_I^*\mathcal D_X$；若原书实为 $p_I\mathcal D_X$（BD 旧记号），需统稿统一。
3. **$\Delta^{\bullet}\mathrm{DR}(\Delta_*L)$**：$\Delta$ 后的上标 bullet 已放大确认，但 BD 记号中同一位置亦可能是 $\Delta^{\cdot}$；照图作 $\bullet$。
4. **3.7.14 证明中的行内无编号公式**：原书行内跨两行排版，本块改为无编号 `aligned` 两行（不影响编号）；若统稿要求完全照原书行内排版，可回退为行内数学。
5. **“编号行 + 引理/命题另起一行”的版式**：因 `preamble` 中 `\srcnum` 与 `\bdhead` 都自带 `\par`，`\srcnum{3.7.8.}\bdhead{引理.}` 会排成“3.7.8.”独占一行、下一行“**引理.** 设……”；此与 03-02、03-05、03-06、03-07 各块的排法完全一致，非本块独有，故未改动。
6. 原书 $L^{tor}$ 与 $L^{tors}$ 混用，已按页面图统一为 $L^{tor}$。
