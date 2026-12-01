# ch18b 块交稿报告

块：第 18 章 §18.3 末段–§18.6（原书 pp.319–327；底本 PDF p-331–p-339，p-340 即原书 p.328 为空白页）
译稿：`源码/chunks/ch18b.tex`（509 行、19 252 字符、汉字 4 564 个）
编译：`tools/check_chunk.py ch18b` → **error 0 / undefined 0 / missing char 0 / Overfull 0**；`check_ch18b.pdf` 共 **7 页**（原书 9 页，中文更紧凑）

---

## 1. 结构对照（原书编号一处不缺）

| 原书编号 | 中文标题 / 内容 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| §18.3 末段 | 承接 ch18a：$X=\mathbb{P}^1$ 上三点、融合代数结构常数、Verlinde 公式；$\mathcal L_G$ 丰沛与模叠的 Proj；若共形块有乘积即得模叠描述 | 319 | 篇首续段（**无 `\section`**） |
| (18.3.1) | $C(X,x,L_k(\fg))\otimes C(X,x,L_m(\fg))\to C(X,x,L_{k+m}(\fg))$ | 319 | `\tag{18.3.1}`＋`eq:18.3.1` |
| §18.3 末段续 | Feigin–Stoyanovsky 的泛函实现（$\Omega(2nx)^{\boxtimes nk}$、$X^{nk}$、$n\ge g$）；$V_{\sqrt N\Z}$ 与 $J(X)$ 上 theta 函数；$V_\Z$ 的 Plücker 嵌入、$\dim C^L=1$、Sato–Krichever | 319 | 篇首三段 |
| §18.4 | 临界水平下仿射代数的局部化 | 319 | `\section{临界水平下仿射代数的局部化}`＋`sec:18.4` |
| 18.4.1 | 引理：$\mathcal Z(V_k(\fg))$ 是 $\fg[[t]]$-不变向量的子空间；$k\ne-h^\vee$ 时 $=\C v_k$ | 319 | `\statement{引理}{18.4.1}{}`＋`thm:18.4.1` |
| 18.4.2 | 证明（Segal–菅原算子 $S_0$；$S_0/(k+h^\vee)$ 与分次算子） | 319–320 | `\statement{证明}{18.4.2}{}` |
| 18.4.3 | 临界水平下的中心（$S_n$（$n\le-2$）、顶点泊松结构、$\epsilon=r^\vee(k+h^\vee)$、$\Fun\Op_\fg(D)$ 与 $\mathcal W_k(\fg)$、$\fsl_2$-oper 即射影联络） | 320–321 | `\para{18.4.3}{临界水平下的中心}` |
| 18.4.4 | 定理（Drinfeld 猜想）：带 $\Der\OO$-作用的 $\mathfrak z(\widehat\fg)\simeq\Fun\Op_{{}^{L}\fg}(D)$ | 320 | `\statement{定理}{18.4.4}{}`＋`thm:18.4.4` |
| 18.4.5 | 注：扭 $\Aut_x\times_{\Aut\OO}$、$G(\OO_x)$-不变向量、(18.4.1) | 320–321 | `\para{18.4.5}{注}` |
| (18.4.1) | $\mathfrak z(\widehat\fg)_x\simeq\Fun\Op_{{}^{L}\fg}(D_x)$ | 321 | `\tag{18.4.1}`＋`eq:18.4.1` |
| 18.4.6 | 例（$\fsl_2$：$S_n$ 与 Virasoro、$[S_n,S_m]$、$I_{q(t)}$、$\partial_t^2-q(t)$；一般 $\fg$：$V_\rho$、$\mathcal V_{\rho_x,x}$、$\mathfrak z(\widehat\fg)\simeq\mathcal W_{-h^\vee}(\fg)$） | 321–322 | `\para{18.4.6}{例}` |
| 18.4.7 | 余不变量的层（$\DD_{-h^\vee}$、$\omega\simeq\mathcal L_G^{-\otimes2h^\vee}$、$\DD'$、$\widetilde\Delta$、$\Fun_X$、$\Gamma_\nabla(X,\Spec\Fun_X)\simeq\Op_{{}^{L}\fg}(X)$） | 321–322 | `\para{18.4.7}{余不变量的层}` |
| (18.4.2) | $H(X,x,\mathfrak z(\widehat\fg))\otimes\OO_{\mathfrak M_G(X)}\to\DD'$ | 322 | `\tag{18.4.2}`＋`eq:18.4.2` |
| 18.4.8 | 定理：$\Fun\Op_{{}^{L}\fg}(X)\to\Gamma(\mathfrak M_G(X),\DD')$；BD3 的同构性、$\mu'$、滤过与 Hitchin 同态 | 322–323 | `\statement{定理}{18.4.8}{}`＋`thm:18.4.8` |
| 18.4.9 | 与几何 Langlands 对应的联系（根数据、对偶群、$\Delta'_\rho$、$\Delta_\rho$、$E_\rho$、Hecke 特征层） | 323–324 | `\para{18.4.9}{与几何 Langlands 对应的联系}` |
| §18.5 | 手征 de Rham 复形 | 324 | `\section{手征 de Rham 复形}`＋`sec:18.5` |
| 18.5.1 | 顶点超代数 $\widehat\Omega^\bullet_N$（$\widetilde A_N$、$M_N$、$\widehat M_N$、$C\ell_N$、$\bigwedge^\bullet_N$、微分 $d$） | 324–325 | `\para{18.5.1}{顶点超代数 $\widehat\Omega^\bullet_N$}` |
| 18.5.2 | 向量场的作用（$W_N,\OO_N,\Omega^i_N$、$a^*_i=t_i$、等同式与公式、(18.5.1)、$U(\widehat\Omega^\bullet_N)$） | 325 | `\para{18.5.2}{向量场的作用}` |
| (18.5.1) | $f(t_i)\partial_{t_j}\mapsto\Res\bigl(:f(a^*_i(z))a_j(z):+\sum_k:(\partial_{t_k}f)(a^*_i(z))\psi^*_k(z)\psi_j(z):\bigr)dz$ | 325 | `\tag{18.5.1}`＋`eq:18.5.1` |
| 18.5.3 | 引理（[MSV]）：(18.5.1) 是李代数同态 | 325 | `\statement{引理}{18.5.3}{（[MSV]）}`＋`thm:18.5.3` |
| 18.5.4 | 注：超对称异常相消 | 325 | `\para{18.5.4}{注}` |
| 18.5.5 | 局部化（$\Aut\OO_N$ 与内对称群、典范 $\widehat S$、$\widehat\Omega^\bullet(S)$、手征 de Rham 复形、半无限 de Rham 复形、弦论式不变量） | 325–326 | `\para{18.5.5}{局部化}` |
| 18.5.6 | 玻色对应物（$A^{\le i}_N$、$T_N$、delta 函数解释、扩张不分裂、(18.5.2)、gerbe、手征微分算子层） | 326 | `\para{18.5.6}{玻色对应物}` |
| (18.5.2) | $0\to\Omega^1_N/d\OO_N\to\widetilde W_N\to W_N\to0$ | 326 | `\tag{18.5.2}`＋`eq:18.5.2` |
| 18.5.7 | 旗流形的情形（$\fg((t))\to T_N$、水平 $-h^\vee$ 的 $\widehat\fg\to A^{\le1}_N$、$(\fg,B)$-结构、仿射代数群无障碍） | 326–327 | `\para{18.5.7}{旗流形的情形}` |
| §18.6 | 文献注记 | 327 | `\section{文献注记}`＋`sec:18.6` |

**块边界**：起于 p.318 末句 "…by computing the spaces of conformal blocks in the case" 之后的半句（p.319 首行 "of ℙ¹ and three points…"），止于 p.327 §18.6 末句「手征 de Rham 复形的 orbifold 版本由 [FrSz2] 引入。」。本块**不写 `\chapter`**；章标题与 §18.1–§18.3 前半在 ch18a。

**页缝处理**：ch18a 末段停在冒号处（「…来求 $\Gamma_k$ 的维数：」），本块以「…… 即曲线取 $\mathbb{P}^1$、其上取三个点，插入水平为 $k$ 的可积 $\widehat\fg$-模。」续起，省略号即页缝标记；若 ch18a 末句改措辞，合册时按 p.319 页面图对齐。

**编号统计**：5 条 `\tag` 公式（(18.3.1)、(18.4.1)、(18.4.2)、(18.5.1)、(18.5.2)，与页序一致）；21 个无编号显示式；11 个 `\para`；5 个 `\statement`（引理 2、证明 1、定理 2）；4 条 `\zhnote`；跨块引用一律写成文字（「§17.2.14」「定理 12.3.6」「命题 16.8.4」等），**不用 `\ref`**，故 `undefined 0`。

---

## 2. 公式核对清单（逐条比对页面图 p-331–p-339）

| 编号 | 原书页 | 内容要点 | 结果 |
| --- | --- | --- | --- |
| (18.3.1) | 319 | 三因子共形块的乘积（不是 $L_k\otimes L_m$ 而是 $C\otimes C$） | 一致 |
| — | 319 | 分次环 $\bigoplus_{k\ge0}\Gamma_{Nk}=\bigoplus_{k\ge0}C(X,x,L_k(\fg))$ | 一致（原书在「正比于」的两侧并列写出，照排） |
| — | 319 | $\Omega(2nx)^{\boxtimes nk}$ over $X^{nk}$，$n\ge g$（$g$ 为 $X$ 的亏格） | 一致（$g$ 与 $\Gamma_k$ 无关，勿误作群维数） |
| — | 319 | $V_{\sqrt N\Z}$、$V_\Z$、$\pi$、$C^L(X,x,V_\Z)$、$(V_\Z)^L_x$、$(L,s)\in\widehat J(X)$、$\mathbb{P}V_\Z^*$ | 一致（$L$ 为上标表示扭，不是指数） |
| (18.4.1) | 321 | $\mathfrak z(\widehat\fg)_x\simeq\Fun\Op_{{}^{L}\fg}(D_x)$ | 一致 |
| (18.4.2) | 322 | $H(X,x,\mathfrak z(\widehat\fg))\otimes\OO_{\mathfrak M_G(X)}\to\DD'$ | 一致（左端是 $\mathfrak z$ 不是 $\Fun$） |
| (18.5.1) | 325 | 留数公式，$\psi^*_k(z)$ 在左、$\psi_j(z)$ 在右，两项都有正规序 `: :` | 一致（逐符号放大核对，见译注 2） |
| (18.5.2) | 326 | $0\to\Omega^1_N/d\OO_N\to\widetilde W_N\to W_N\to0$ | 一致 |

**另核的关键无编号式**（均与页面图逐字一致）：

- p.319–320：$S_0=\frac12\sum_a J_{a,0}J^a_0+\sum_a\sum_{n>0}J_{a,-n}J^a_n$（**含 $n>0$ 一项，不是 $n\ge0$**）；$S_0/(k+h^\vee)$ 在 $k\ne-h^\vee$ 时等于分次算子。
- p.320：$\epsilon=r^\vee(k+h^\vee)$（$r^\vee$ 为 lacing 数，见 glossary）；$\Fun\Op_\fg(D)$ 作为 $k\to\infty$ 的极限 $\mathcal W_k(\fg)$；$\Vir_c$、$c\to\infty$。
- p.321：$\mathfrak z(\widehat{\fsl}_2)=\C[S_n]_{n\le-2}\cdot v_{-2}\subset V_{-2}(\fsl_2)$；$[S_n,S_m]=(k+2)\bigl((n-m)S_{n+m}+\frac{1}{12}k(n^3-n)\delta_{n,-m}\bigr)$；$\Sym'(vir_{-6})$；$q(t)=\sum_{n\le-2}q_nt^{-n-2}\in\C[[t]]$；$\Spec\C[S_n]_{n\le-2}=\Op_{\fsl_2}(D)$；$\partial_t^2-q(t)$；$I_{q(t)}$ 稳定 ⇔ $q_n=0$（$n<-2$）。
- p.321–322：$\DD_{-h^\vee}$、$\omega\simeq\mathcal L_G^{-\otimes2h^\vee}$、$\mathcal L_G^{-\otimes h^\vee}=\omega^{1/2}$；$\DD'$；$\widetilde\Delta(V)=H(X,x,V)\otimes\OO_{\mathfrak M_G(X)}$；$\Fun_X\overset{\mathrm{def}}{=}\Aut_X\times_{\Aut\OO}\Fun\Op_{{}^{L}\fg}(D)$；$\Gamma_\nabla(X,\Spec\Fun_X)\simeq\Op_{{}^{L}\fg}(X)$。
- p.322–323：$\mu'$ 的复合、$(V'_{\widehat\fg_x,G(\OO_x)})^{G(\OO_x)}$、$\Fun\Op_{{}^{L}\fg}(X)=H(X,x,\mathfrak z(\widehat\fg))$。
- p.323：$P=\Hom(H,\C^\times)$、$P^\vee=\Hom(\C^\times,H)$、$(P,P^\vee,\Delta,\Delta^\vee)$、$(P^\vee,P,\Delta^\vee,\Delta)$；$\Delta'_\rho=\DD'/(\DD'\cdot\mathfrak m_{\tilde\rho})$；$D\cdot\psi=\tilde\rho(D)\psi$；$\dim\Op_{{}^{L}\fg}(X)=\frac12\dim\mathfrak M_G(X)$；$\Delta_\rho=\Delta'_\rho\otimes\omega^{-\frac12}$；$\Delta'_\rho\simeq\widetilde\Delta(\mathcal V_{\rho,x})$；$E_\rho$；$\operatorname{Loc}_{{}^{L}G}(X)\to\mathfrak M_{{}^{L}G}(X)$。
- p.324：$[a_{i,n},a^*_{j,m}]=\delta_{i,j}\delta_{n,-m}$、$[a_{i,n},a_{j,m}]=[a^*_{i,n},a^*_{j,m}]=0$；$a_{i,n}|0\rangle=0$（$n\ge0$）、$a^*_{i,m}|0\rangle=0$（$m>0$）；$\widehat M_N=M_N\otimes_{\C[a^*_{i,0}]}\C[[a^*_{i,0}]]$；$[\psi_{i,n},\psi^*_{j,m}]_+=\delta_{i,j}\delta_{n,-m}$；$\widehat\Omega^\bullet_N=\widehat M_N\otimes\bigwedge^\bullet_N$；$d=\sum_i\Res a_i(z)\psi^*_i(z)dz$。
- p.325：$\C[[a^*_1,\dots,a^*_n]]\otimes\bigwedge^\bullet(\psi^*_1,\dots,\psi^*_N)$（**末一下标原书印小写 $n$**）；$f(t_i)\partial_{t_j}\mapsto f(a^*_i)a_j+\sum_{k=1}^N(\partial_{t_k}f)(a^*_i)\psi^*_k\psi_j$。
- p.326：$0\to A^0_N\to A^{\le1}_N\to T_N\to0$；$f(t_i)\partial_{t_j}\mapsto\Res :f(a^*_i(z))a_j(z):dz$；$g(t_i)dt_j\mapsto\Res g(a^*_i(z))\partial_za^*_j(z)dz$。
- p.326–327：$\fg((t))\to T_N$、$N=\dim G/B$；$\widehat\fg\to A^{\le1}_N$（水平 $-h^\vee$）；$V_{-h^\vee}(\fg)\to M_N$。

核对方式：先把底本文字层（`_底本/SY02-25/ch_blocks/ch18b.txt`）当定位草稿，**公式全部按页面图裁剪放大复核**——文字层会把 $\bigwedge^\bullet_N$ 压成「$V^\bullet_N$」、把 $\mathcal V$ 压成 $V$、把上下标压平，不可直接采信。三处易错处已专门放大：$\bigwedge^\bullet_N$（p.324，文字层误作 V）、$\mathcal V_{\rho,x}$（p.322–323，花体 V 与正体 $V$ 并存）、(18.5.1) 的 $\psi^*_k$ 与 $\psi_j$ 左右次序。

---

## 3. 译注清单（4 条）

| # | 位置 | 内容 | 依据 |
| --- | --- | --- | --- |
| 1 | §18.4.3（p.320，脚注 1） | 临界水平的要害：$S_0$ 与 $\widehat\fg$ 交换，但 $S_0/(k+h^\vee)$ 不再是分次算子 $L_0$ 的倍数，§18.4.2 中由 $\deg A=0$ 推出 $A\in\C v_k$ 的那一步随之失效，中心才可能变大；定理 18.4.4 把它精确算成 $\Fun\Op_{{}^{L}\fg}(D)$ | [来源：原书 §18.4.2–§18.4.3] |
| 2 | (18.5.1) 后（p.325，脚注 2） | 两项的来源：$a^*_i$ 是坐标乘法 $t_i$、$a_j$ 是求导 $\partial_{t_j}$；第二项来自 $\partial_{t_k}f$，其中 $\psi^*_k$ 在左、$\psi_j$ 在右，次序不能交换 | [译者按（无外部依据）：与本节无编号公式逐项对照即得] |
| 3 | 等同式后（p.325，脚注 3） | 【原文如此】第一因子写作 $\C[[a^*_1,\dots,a^*_n]]$，末一下标是小写 $n$；同书其余记号都是 $a^*_N$，此处应为 $N$，照原书排印 | [来源：原书 p.325，页面图 p-337 复核] |
| 4 | 18.5.5「保持 $V$ 上的顶点代数结构」（p.325，脚注 4） | 【原文如此】此处 $V$ 在上下文里没有定义，按文意指 $\widehat\Omega^\bullet_N$；§18.5.6 同一措辞处指 $\widehat M_N$，两处均照原书排印 | [来源：原书 p.325、p.326 页面图复核] |

条数密度：7 页（原书 9 页）4 条，符合「每 2–3 页 ≤1 条」。

另有两处**行内**`【原文如此】`（不设脚注，见 tsv）：$\Fun_X\Op_{{}^{L}\fg}(D)$ 的多余下标（p.322）；§18.5.7 先写 $M_N$、随即写 $\widehat M_N$（**经复核判为正常行文，未标【原文如此】**，仅登记备查）。

---

## 4. 新增术语（4 条，已追加至 `工程文件/work/glossary.tsv` 末尾）

fusion algebra 融合代数（p.319，本块 `\term` 首现）／root datum 根数据（p.323）／gerbe gerbe（保留原文，p.326）／holonomic holonomic（不译，p.323；与 ch13 的「holonomic 微分方程组」一致，本次补登）。

已存在、本块复用而未重登：critical level 临界水平、quasi-conformal 拟共形、coinvariant 余不变量、chiral de Rham complex 手征 de Rham 复形（glossary 首现记 ch19a，但本节 §18.5 是全书首次出现）、projective connection 射影联络、theta function theta 函数、Weyl algebra 外尔代数、Fock space/representation 福克空间/福克表示、lacing number lacing 数（ch14 已定，**未写「花边数」**）、uniformization theorem 单值化定理、Hecke eigensheaf Hecke 特征层（intro_b 已用）。

---

## 5. 原文笔误与疑点（详见 `ch18b-formula-fixes.tsv`）

1. **p.325**（§18.5.2）$\C[[a^*_1,\dots,a^*_n]]$——末一下标小写 $n$，应为 $N$。**照排＋【原文如此】＋译注 3**。
2. **p.325**（§18.5.5）"it preserves the vertex algebra structure on $V$"——$V$ 未定义，按文意指 $\widehat\Omega^\bullet_N$。**照排＋【原文如此】＋译注 4**。
3. **p.326**（§18.5.6）"This action again preserves the vertex algebra structure on $V$."——同一措辞，此处指 $\widehat M_N$。**照排＋【原文如此】＋译注 4（共用一条）**。
4. **p.322**（§18.4.7）$H(X,x,\Fun_X\Op_{{}^{L}\fg}(D))\simeq\Fun(\Op_{{}^{L}\fg}(X))$——左端第一个 $\Fun$ 多带下标 $X$，与上一行 $\Fun_X$ 的定义（$X$ 上的平坦丛）及 $H(X,x,-)$ 的用法都不合。**照排＋行内【原文如此】**。
5. **p.322**（§18.4.7）"a vector bundle … and the sections $Y_x$"——复数 sections 与单数下标 $Y_x$ 不一致，疑为 "the section $Y_x$"。译文作「截面 $Y_x$」；登记备查，正文不加标记。
6. **p.323**（§18.4.9）"Let $G$ be a simple (or, more generally, reductive) Lie group over $\C$ with a Cartan subgroup $H$."——此处原书作 Lie group（§18.5.7 则作 affine algebraic group），照译「李群」，不改。

---

## 6. 排版说明

- 小标题统一 `\statement{类型}{编号}{}`（标签 `thm:18.x.y`）与 `\para{编号}{标题}`；引理 18.5.3 的第三参数写 `（[MSV]）`，照原书 "Lemma ([MSV])"。
- 公式编号一律 `\tag{18.x.y}`＋`\label{eq:18.x.y}`；无编号显示式用 `\[ \]`；未用 `$$`、`eqnarray`、`\newcommand`。
- (18.3.1) 的 display 与「若能自然地定义共形块上的乘积」一段均在 p.319（本块内），故本块自带 `\tag{18.3.1}`；跨 p.318/p.319 的只有 "in the case | of ℙ¹" 一句。
- 已确认的记号约定（详见 `work/handoff/ch18b.md`）：共形块空间用**普通** $C(X,x,V)$、余不变量用 $H(X,x,V)$（不用 `\mathcal`）；圆盘用普通 $D$（`\DD` 专留给 D-模层 $\mathcal D$）；丛模叠用 $\mathfrak M_G(X)$（**与 ch18a 一致**，41 处；intro_b 与 ch20a 用 $\mathcal M_G$，见第 7 节）；扭丛与模族用花体 $\mathcal V_{-h^\vee}(\fg)$、$\mathcal V_{\rho,x}$，顶点代数本身用正体 $V$；$\operatorname{Loc}_{{}^{L}G}(X)$ 就地写（preamble 无 `\Loc`）。
- 名次表/文献引用按库内惯例写纯文本 `[BD3]`、`[MSV, GMS]`（不建 bib 键）。
- 未改 `preamble.tex`／`main.tex`／其他块；未新增宏。

---

## 7. 未决事项 / 合册注意

1. **节号显示 17.4–17.6 是脚本行为**：`check_chunk.py` 对 b 块只写 `\setcounter{chapter}{17}`（`CHAPTER_OF-1`），本块又不写 `\chapter`，故 check PDF 上显示「17.4 临界水平下仿射代数的局部化」等；合册进第 18 章后自动成为 18.4–18.6。与 ch15b/ch16b 情况相同，不是编号错误。
2. **渲染坑**：本机 poppler 缺 Adobe-GB1 语言包，`pdftoppm`/`pdftotext` 会把中文整页丢字（报 `Missing language pack for 'Adobe-GB1'`）；看版面用 Ghostscript（`gswin64c -sDEVICE=png16m -r120`）或 `mutool draw -F png`。已逐页目视 7 页：无溢出、无缺字、5 条编号式与 4 条脚注位置正常。
3. **$\mathfrak M_G(X)$ 与 $\mathcal M_G(X)$**：本块与 ch18a 用 `\mathfrak M_G(X)`（合计 68 处），`intro_b.tex`（2 处）与 `ch20a.tex`（5 处）用 `\mathcal M_G(X)`。原书印花体 $\mathcal M$，但同章连续性优先，故本块从 ch18a；**合册前建议全书统一一次**（若改 `\mathcal`，只需对 ch18a/ch18b 全局替换）。
4. **ch18a 衔接**：本块首行是续句「…… 即曲线取 $\mathbb{P}^1$、其上取三个点……」，不设标题；ch18a 应止于 p.318 末「…来求 $\Gamma_k$ 的维数：」。ch18a 头部注释已声明 §18.4 与 `thm:18.4.4` 由本块提供，本块确已提供 `sec:18.4`、`thm:18.4.1`、`thm:18.4.4`、`thm:18.4.8`。
5. **ch18b 之后的块**：§18.6 是第 18 章末节，本块收在第 18 章的文献注记；第 19 章从「一些层论」（§19.1）起，ch19a 已在库。
6. **$Y_x$**（§18.4.7）：原书 "the sections $Y_x$" 的复数与单数下标不一致，译文取单数，见 tsv 第 5 行。
