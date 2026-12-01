# ch15a 译稿报告：量子 Drinfeld–Sokolov 约化与 W-代数（§15.1–§15.3）

- 块：`ch15a`（原书第 15 章开头 + §15.1–§15.3，印刷 pp.245–254，底本 PDF pp.257–266）
- 译稿：`源码\chunks\ch15a.tex`，604 行（含首部 4 行说明注释），22 651 字符，汉字 4 540
- 编译：`check_chunk.py ch15a` → **error 0，undefined 0，missing char 0，Overfull 0**；共 **9 页**（页数从 `_build/ch15a/check_ch15a.pdf` 读；脚本页数列因中文长路径折行恒显示 `?`）
- 公式核对：底本页面图 p-257…p-266 逐页比对（110 dpi 全页；凡有疑处 300–400 dpi 局部放大复核）。公式、式号、段号一字未动

## 1. 结构对照

| 原书编号 | 中文标题／内容 | 原书页 | 译稿位置（行） |
| --- | --- | --- | --- |
| CHAPTER 15 | 量子 Drinfeld–Sokolov 约化与 W-代数（`\chapter`，`\label{ch:15}`） | 245 | 6–18 |
| §15.1 | BRST 复形 | 245 | 20 |
| 15.1.1 | 费米顶点超代数 | 245 | 23–58 |
| (15.1.1) | $[\psi_{i,n},\psi^*_{j,m}]_+=\delta_{i,j}\delta_{n,-m}$ 等三条 | 245 | 32–37 |
| 15.1.2 | 李代数在 $\bigwedge_U$ 上的表示 | 246 | 60–87 |
| (15.1.2) | $\widetilde h^a(z)=\sum_i f^a_{ij}:\psi_i(z)\psi^*_j(z):$ | 246 | 63–68 |
| 引理 15.1.3 | $h^a\otimes t^n\mapsto\widetilde h^a_n$、$K\mapsto\Id$ 给出 $\widehat{\fh}$-模结构 | 246 | 89–93 |
| 15.1.4 | 复形 | 246–247 | 95–146 |
| (15.1.3) | $C^\bullet_k(\fg)=V_k(\fg)\otimes\bigwedge^\bullet\fn_+$ | 246 | 109–113 |
| (15.1.4) | $Q$ 及 $Q(z)=Y(Q,z)$ | 247 | 128–140 |
| (15.1.5) | $d_{st}\overset{\mathrm{def}}{=}Q_{(0)}=\int Q(z)dz$ | 247 | 142–146 |
| 练习 15.1.5 | $Q(z)Q(w)$ 正则；$d_{st}^2=0$ | 247 | 148–149 |
| 注 15.1.6 | Clifford 模与 Chevalley 复形的类比 | 247 | 151–161 |
| 15.1.7 | 用 Drinfeld–Sokolov 特征标作扭 | 247–248 | 163–204 |
| (15.1.6) | $\chi(e^\alpha_n)$ 的分段定义 | 247 | 166–174 |
| (15.1.7) | $d(z)$（两行） | 248 | 207–214 |
| 15.1.8 | 上同调上的顶点代数结构 | 248 | 206–255 |
| (15.1.8) | $\deg A_n$、$\deg\psi_{\alpha,n}$、$\deg\psi^*_{\alpha,n}$ | 248 | 239–247 |
| 定理 15.1.9 | $\mathcal W_k(\fg)$ 由 $W_i$ 生成；$H^i_k(\fg)=0\ (i\ne0)$ | 248 | 257–260 |
| §15.2 | 主定理的证明 | 249 | 261 |
| 15.2.1 | 复形 $C^\bullet_k(\fg)$ 的分解 | 249 | 264–298 |
| (15.2.1) | $\widehat J^a(z)$ | 249 | 270–277 |
| (15.2.2) | $C^\bullet_k(\fg)_0$ 的单项式 | 249 | 280–287 |
| (15.2.3) | $C^\bullet_k(\fg)\simeq C^\bullet_k(\fg)_0\otimes C^\bullet_k(\fg)'$ | 249 | 290–298 |
| 引理 15.2.2 | 两个子空间都是顶点子代数 | 249 | 300–302 |
| 15.2.3 | 证明 | 249–250 | 304–320 |
| 15.2.4 | 与微分的交换关系（六个） | 250 | 322–355 |
| 引理 15.2.5 | 上同调按张量积分解 | 250 | 357–359 |
| 15.2.6 | 复形 $C^\bullet_k(\fg)'$ 的上同调 | 250 | 361–373 |
| 引理 15.2.7 | 上同调作为顶点超代数的同构 | 251 | 375–380 |
| 15.2.8 | 双复形 | 251 | 382–396 |
| 15.2.9 | 谱序列 | 251–252 | 398–473 |
| (15.2.4) | $[\chi,\widehat J^{\bar a}(z)]$ | 251 | 399–406 |
| (15.2.5) | $p_-=\sum_i\frac{(\alpha_i,\alpha_i)}{2}f_i$ | 251 | 408–412 |
| (15.2.6) | $C^\bullet_k(\fg)_0\simeq V(\mathfrak a_-)\otimes\widetilde C^\bullet_k(\fg)_0$ | 252 | 442–449 |
| 引理 15.2.10 | 关于 $\chi$ 的第 0 上同调为 $V(\mathfrak a_-)$ | 252 | 475–477 |
| 15.2.11 | 定理 15.1.9 证明的完成 | 252–253 | 479–513 |
| §15.3 | 例子 | 253 | 515 |
| 15.3.1 | 共形向量 | 253 | 518–547 |
| (15.3.1) | $T(z)=\frac{1}{k+h^\vee}S(z)+\partial_z\rho^\vee(z)+\cdots$ | 253 | 528–541 |
| 15.3.2 | 特例：$\fsl_2$、$\fsl_3$、$k\to\infty$、$k=-h^\vee$ | 254 | 549–604 |

块边界：起于 `\chapter{量子 Drinfeld–Sokolov 约化与 W-代数}\label{ch:15}`（`ch15a.tex:6`），止于 §15.3.2 末句「$S(z)$ 的傅里叶系数是中心的」（`ch15a.tex:604`；原书句子未完，ch15b 从此接续）。本章无图、无表，无 `\label{fig:}`／`\label{tab:}`。

## 2. 公式核对清单

编号式（15 条）全部逐条比对页面图，编号、符号、上下标、括号与原文一致：

| 式号 | 内容要点 | 核对 |
| --- | --- | --- |
| (15.1.1) | $[\psi_{i,n},\psi^*_{j,m}]_+=\delta_{i,j}\delta_{n,-m}$；$[\psi_{i,n},\psi_{j,m}]_+=[\psi^*_{i,n},\psi^*_{j,m}]_+=0$ | ✔ 与 p.245 同 |
| (15.1.2) | $\widetilde h^a(z)=\sum_{n\in\Z}\widetilde h^a_nz^{-n-1}=\sum_i f^a_{ij}:\psi_i(z)\psi^*_j(z):$ | ✔ 波浪号与 $f^a_{ij}$ 位置同；右端缺 $j$ 求和，见 §3 |
| (15.1.3) | $C^\bullet_k(\fg)=V_k(\fg)\otimes\bigwedge^\bullet\fn_+$ | ✔ 上点＝荷分次 |
| (15.1.4) | $Q=\sum_{\alpha\in\Delta_+}e^\alpha_{-1}v_k\otimes\psi^*_{\alpha,0}\lvert0\rangle-\frac12\sum_{\alpha,\beta,\gamma\in\Delta_+}c^{\alpha\beta}_\gamma v_k\otimes\psi^*_{\alpha,0}\psi^*_{\beta,0}\psi_{\gamma,-1}\lvert0\rangle$ | ✔ 结构常数次序同 |
| (15.1.5) | $d_{st}\overset{\mathrm{def}}{=}Q_{(0)}=\int Q(z)dz$ | ✔ |
| (15.1.6) | $\chi(e^\alpha_n)=1$（$\alpha$ 单根且 $n=-1$），否则 $0$ | ✔ 分段括号、逗号同 |
| (15.1.7) | $d(z)$ 两行；末项 $+\sum_{i=1}^{\ell}\psi^*_{\alpha_i}(z)$ | ✔ 用 align，`\tag` 置末行 |
| (15.1.8) | $\deg A_n=-n-\operatorname{pr.\ gr.}A$；$\deg\psi_{\alpha,n}=-n-\operatorname{ht}\alpha$；$\deg\psi^*_{\alpha,n}=-n+\operatorname{ht}\alpha$ | ✔ 三行同 |
| (15.2.1) | $\widehat J^a(z)=J^a(z)+\sum_{\beta,\gamma\in\Delta_+}c^{a\beta}_\gamma:\psi_\gamma(z)\psi^*_\beta(z):$ | ✔ 上指标拉丁 $a$、希腊 $\beta,\gamma$ 同 |
| (15.2.2) | $\widehat J^{\alpha(1)}_{n_1}\cdots\widehat J^{\alpha(r)}_{n_r}\psi^*_{\alpha(1),m_1}\cdots\psi^*_{\alpha(s),m_s}\lvert0\rangle$ | ✔ |
| (15.2.3) | $C^\bullet_k(\fg)\simeq C^\bullet_k(\fg)_0\otimes C^\bullet_k(\fg)'$ | ✔ |
| (15.2.4) | $[\chi,\widehat J^{\bar a}(z)]=\sum_\beta([p_-,J^{\bar a}],J^\beta)\psi^*_\beta(z)$ | ✔ 上划线指标同 |
| (15.2.5) | $p_-=\sum_{i=1}^{\ell}\frac{(\alpha_i,\alpha_i)}{2}f_i$ | ✔ |
| (15.2.6) | $C^\bullet_k(\fg)_0\simeq V(\mathfrak a_-)\otimes\widetilde C^\bullet_k(\fg)_0$ | ✔ |
| (15.3.1) | $T(z)=\frac{1}{k+h^\vee}S(z)+\partial_z\rho^\vee(z)+\sum_{\alpha\in\Delta_+}\big((1-\operatorname{ht}\alpha):\psi_\alpha(z)\partial_z\psi^*_\alpha(z):+\operatorname{ht}\alpha:\psi^*_\alpha(z)\partial_z\psi_\alpha(z):\big)$ | ✔ 两行，编号居中同原书 |

无编号显示式（抽查要点）：反交换关系后的 $\psi_{i,n}\lvert0\rangle=0$ 两式、$Y(\psi_{i,-1}\lvert0\rangle,z)$／$Y(\psi^*_{i,0}\lvert0\rangle,z)$ 两式、$\operatorname{char}$ 两式、$\widehat{\fh}$ 的中心扩张交换关系、$V(\fh,U)=\Ind_{\fh[[t]]\oplus\C K}^{\widehat{\fh}}\C_1$、$[e^\alpha,e^\beta]=\sum_\gamma c^{\alpha\beta}_\gamma e^\gamma$、$Q(z)=Y(Q,z)$ 两行、$\chi=\sum_i\psi^*_{\alpha_i,1}=\sum_i\int\psi^*_{\alpha_i}(z)dz$、$d=d_{st}+\chi$、$\operatorname{pr.\ gr.}e_i=-\operatorname{pr.\ gr.}f_i=1$、$\operatorname{pr.\ gr.}h_i=0$、§15.2.4 的六个交换关系、$\operatorname{bideg}A_n=(-k,k)$ 与 $\operatorname{bideg}\psi^*_{\alpha,n}=(\operatorname{ht}\alpha,-\operatorname{ht}\alpha+1)$、$P^{(i)}(z)=\sum_nP^{(i)}_{(n)}z^{-n-1}$、$[\chi,\widehat I^\alpha_n]=\psi^*_{\alpha,n+1}$ 与 $[\chi,\psi^*_{\alpha,n}]_+=0$、$([p_-,I^\alpha],J^\beta)=\delta_{\alpha,\beta}$、$Y(W_i,z)=\sum_nW_{i,(n)}z^{-n-1}$、$\fsl_2$ 的 $T(z)$ 与 $c(k)=1-\frac{6(k+1)^2}{k+2}$、$\fsl_3$ 的 $c(k)=2-\frac{24(k+2)^2}{k+3}$、$W_2(z)W_2(w)$ 的 5 项 OPE、$\Lambda(w)=\frac{16}{22+5c}\big(:T(w)^2:-\frac{3}{10}\partial^2_wT(w)\big)$——均逐符号对过，未改。

记号照排：自由费米顶点超代数用大楔号 $\bigwedge$，Clifford 代数用 $\mathcal{C}l$（与 ch05a:572-602 一致）；$h^\vee$ 为对偶 Coxeter 数；$\rho^\vee$ 为 Weyl 向量对偶；$J^{\bar a}$、$\widehat J^{\bar a}$ 用上划线指标，$J^a$、$\widehat J^a$ 用拉丁指标；W-代数记 $\mathcal{W}_k(\fg)$（花体），生成元记斜体 $W_i$；$d_i$ 为指数。

## 3. 译注清单（4 条，均为页下 `\zhnote`）

| 位置（ch15a.tex 行） | 类型 | 内容 |
| --- | --- | --- |
| 69 | 【原文如此】 | (15.1.2) 右端只对 $i$ 求和，而 $j$ 在左端不出现；对照上一句 $\rho(h^a)\cdot v_j=\sum_i f^a_{ij}v_i$，此处按约定还应再对 $j$ 求和。来源：原书 p.246 式 (15.1.2) 上方的矩阵约定 |
| 223 | 易错点 | 荷分次（上标点）与 (15.1.8) 的 $\Z$-分次是两回事：前者是上同调分次，后者是共形分次（$L_0$ 本征值）；$d$ 保持荷分次且关于共形分次为 0 次，但两者数值不同。来源：原书 p.248 §15.1.8 |
| 493 | 点拨 | 此处 $X_1\in C^0_k(\fg)_0$ 而非常见的 $C^1_k(\fg)_0$：$\chi$ 与 $d_{st}$ 都把荷提高 1，方程 $\chi\cdot X_1=-d_{st}\cdot X_0$ 两端荷相等，$X_0$ 荷为 0，故 $X_1$ 荷仍为 0。来源：原书 p.252 §15.2.11 |
| 600 | 易错点 | $k=-h^\vee$ 是临界水平：$1/(k+h^\vee)$ 发散，$T(z)$ 不再是良定义的场，$W_1$ 不能取为共形向量；下一句指出 $S(z)$ 的傅里叶系数成为中心元。来源：原书 p.254 §15.3.2 |

平均密度：9 页 4 条（1 条原文笔误登记 + 3 条易错点／点拨），未超体例上限。

## 4. 新增术语（4 条，已追加至 `工程文件\work\glossary.tsv` 末尾，第 359–362 行）

charge gradation 荷分次｜principal gradation 主分次｜bicomplex 双复形｜exponents (of a Lie algebra) 指数

沿用既有定名（未重复登记）：BRST cohomology BRST 上同调、semi-infinite cohomology 半无限上同调（已由 ch12 首现）、Drinfeld–Sokolov reduction Drinfeld–Sokolov 约化、W-algebra W-代数、screening operator 筛选算子、Miura transformation 三浦变换、vertex superalgebra 顶点超代数、conformal vector 共形向量、conformal dimension 共形维数、central charge 中心荷、Fock space 福克空间、primary field 原初场、spectral sequence 谱序列、filtration 过滤、Koszul complex Koszul 复形、vertex Poisson algebra 顶点泊松代数。

## 5. 疑点与未决事项

1. **`\ref{thm:…}` 的绑定问题**：`\statement`（preamble.tex:160）不 step 任何计数器，紧跟其后的 `\label` 会绑到所在 section，`\ref` 印成「15.1」「15.2」。本块 6 个断言标签已用 `\begingroup\makeatletter\def\@currentlabel{15.1.3}\label{thm:15.1.3}\makeatother\endgroup` 修好（同 preamble.tex:178 `\frontchapter` 手法），PDF 中「引理 15.1.3」「定理 15.1.9」「引理 15.2.5」「引理 15.2.10」均已正确。ch14.tex、ch15b.tex 仍沿用旧的 `\statement{…}{n}{}\label{thm:n}` 写法，其中 ch15b 引用的 `\ref{thm:15.1.3}`、`\ref{thm:15.1.9}` 依赖本块标签，合册后能正确显示；ch15b 自己的 thm 标签仍需同样处理。
2. **术语表首现归属**：`vertex Poisson algebra 顶点泊松代数`、`Poisson algebra 泊松代数` 两行现记「首现 ch16a」，但本块 §15.3.2 已用这两个词，实际首现应为 ch15a。因规定只许追加，未改动原行，提请合册时更正。
3. **`semi-infinite cohomology`**：已在 ch12 首现并登记，故本块 §15.1.4 只在正文用「半无限上同调」，不再加 `\term`（初稿曾加，已删）。
4. **`\zhnote` 位置**：本块 4 条都挂在句末（显示式之前），未紧跟 `\end{align*}`，避开 ch14 交接单记的「脚注号独占一行」问题。
5. **原文 (15.3.2) 的 $:T(z)^2:$**：该句位于 $w$ 处的 OPE 展开中，同页 $\Lambda(w)$ 的定义却作 $:T(w)^2:$；按场的通用记法（以 $z$ 为场变量）可通，未加注、未登记。
6. **章标题中文被拉宽**：ctex 单行两端对齐所致（ch01 同样），全库现象，不在本块处理。
7. **`check_chunk.py` 的页数列**：脚本从 `.log` 读 `Output written on …`，中文长路径折行后匹配失败，恒显示 `?`；本块页数由 PDF 直接读出，全库同此，非本块问题。
8. **跨块引用**：§15.1.6 的「第 12 章」、§15.1.7 的「§16.7.3」「§16.8」、§15.3.2 的「§18.4」「§18.4.3」「§18.4.6」、§15.2.3 的「引理 12.2.6」、§15.3.2 的「定义 6.4.1」、§15.2.11 的「重构定理 4.4.1」一律直书原书编号；本块无 `\ref{ch:…}`，故 undefined 为 0。
9. **标签清单**：`ch:15`、`sec:15.1`–`sec:15.3`、`eq:15.1.1`–`eq:15.1.8` 与 `eq:15.2.1`–`eq:15.2.6` 与 `eq:15.3.1`（共 15 个）、`thm:15.1.3/15.1.9/15.2.2/15.2.5/15.2.7/15.2.10`（6 个）。本章无图表标签。
