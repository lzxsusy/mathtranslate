# ch12 块交稿报告

块：第 12 章全章（原书 pp.203–220；底本 PDF p-215–p-232）
译稿：`源码/chunks/ch12.tex`（495 行、30 564 字符、汉字 7 531 个）
编译：`tools/check_chunk.py ch12` → **error 0 / undefined 0 / missing char 0 / Overfull 0**；`check_ch12.pdf` 共 **14 页**

---

## 1. 结构对照（原书编号一处不缺）

| 原书编号 | 中文标题 / 内容 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| — | 章引言（正则化问题；外尔代数的各种完备化；正规序使仿射 Kac–Moody 代数作用于福克表示，得 Wakimoto 模） | 203 | `\chapter{自由场实现 II}\label{ch:12}` 后首段 |
| §12.1 | 无限维情形的外尔代数 | 203 | `\section`＋`sec:12.1` |
| 12.1.1 | 半无限支集的 $\delta$ 函数（(12.1.1)；$\KK\oplus\Omega_\KK$；完备外尔代数 $\widetilde A$；$M=M_{\OO\oplus\Omega_{\OO}}$） | 203–204 | `\para{12.1.1}{半无限支集的 $\delta$ 函数}`＋`eq:12.1.1` |
| 12.1.2 | 注：$A$ 的元素是有限多项式，$\widetilde A$ 的元素是任意级数（(12.1.2)） | 204 | `\statement{注}{12.1.2}{}`＋`eq:12.1.2` |
| 12.1.3 | 另一种完备化：朴素微分算子（$A^\natural$；$\widetilde{\Sym}(\KK)$、$\widetilde{\Sym}(\Omega_\KK)$；$M_\KK\simeq\Fun\KK$；不可公度的拉格朗日子空间；$h_0$） | 204 | `\para{12.1.3}{另一种完备化：朴素微分算子}` |
| 12.1.4 | 提升为微分算子（(12.1.3)；两条候选完备化；「错误」与「正确」的完备化） | 205 | `\para{12.1.4}{提升为微分算子}`＋`eq:12.1.3` |
| 12.1.5 | $\widetilde A$ 中函数与向量场的类似物（$\widetilde A_0$、$\widetilde A_{\le1}$、$I_{N,M}$） | 205–206 | `\para{12.1.5}{$\widetilde A$ 中函数与向量场的类似物}` |
| 12.1.6 | 命题：(1) $\widetilde A_{\le1}$ 是李代数、$\widetilde A_0$ 是理想；(2) $\widetilde A_0\simeq\Fun\KK$；(3) 商同构于 $\Vect\KK$ | 206 | `\statement{命题}{12.1.6}{}` |
| 12.1.7 | 证明（满射 $p,q,r$ 与 $s_{n,m}$；具体换元 $a_n\mapsto\partial/\partial x_n$、$a^*_n\mapsto x_{-n}$） | 206–207 | `\statement{证明}{12.1.7}{}` |
| 12.1.8 | 不分裂（(12.1.4)；为什么不能像 (12.1.3) 那样分裂） | 207 | `\para{12.1.8}{不分裂}`＋`eq:12.1.4` |
| 12.1.9 | 引理：序列 (12.1.4) 不分裂 | 207 | `\statement{引理}{12.1.9}{}` |
| 12.1.10 | 证明（(12.1.5)(12.1.6)；$[\overline z_n,\overline z_m]=0$ 而 $[z_n,z_m]=-\delta_{n,-m}$；修正项 $y_m$ 不可能存在） | 207 | `\statement{证明}{12.1.10}{}`＋`eq:12.1.5`、`eq:12.1.6` |
| 12.1.11 | 注：$\mathcal E$ 与 $\widehat{\mathcal E}$、$\fgl_\infty$、万有中心扩张、$\mathcal H$、$\widehat\fg$ 与 $\Vir$、主李代数 | 208 | `\statement{注}{12.1.11}{}` |
| §12.2 | 局部完备化 | 208 | `\section`＋`sec:12.2` |
| 12.2.1 | 局部完备化的定义（$U(M)$、局部泛函、局部元素） | 208–209 | `\para{12.2.1}{局部完备化的定义}` |
| 12.2.2 | 局部扩张（$A_{0,\mathrm{loc}}$、$A_{\le1,\mathrm{loc}}$、$\mathcal T_{\mathrm{loc}}$、(12.2.1)） | 209 | `\para{12.2.2}{局部扩张}`＋`eq:12.2.1` |
| 12.2.3 | 2-上闭链（一般构造 $\gamma(a,b)$；(12.2.2)(12.2.3) 的正规序截面） | 209–210 | `\para{12.2.3}{2-上闭链}`＋`eq:12.2.2`、`eq:12.2.3` |
| 12.2.4 | 正规序（湮灭/产生算子；${:}P{:}$；例 ${:}a_5a^*_{-4}a_{-2}a^*_{-5}{:}$） | 210 | `\para{12.2.4}{正规序}` |
| 12.2.5 | 场的收缩（两条 OPE；(12.2.4)(12.2.5)；单配对、重数、多重配对 $f_B$、收缩 ${:}P(z)Q(w){:}_B$） | 211 | `\para{12.2.5}{场的收缩}`＋`eq:12.2.4`、`eq:12.2.5` |
| 12.2.6 | 引理（Wick 公式） | 211 | `\statement{引理}{12.2.6}{（Wick 公式）}` |
| 12.2.7 | 例：${:}a^*(z)^2\partial_za(z){:}\,{:}a(w)\partial_w^2a^*(w){:}$ 的 OPE | 212 | `\statement{例}{12.2.7}{}` |
| 12.2.8 | 2-上闭链的计算（场 $Y(Pa_{-1},z)$ 的形状；单项式->多项式 $P$） | 212 | `\para{12.2.8}{2-上闭链的计算}` |
| 12.2.9 | 引理：$Y(Pa_{-1},z)Y(Qa_{-1},w)$ 的四项展开 | 212 | `\statement{引理}{12.2.9}{}` |
| 12.2.10 | 双收缩（单收缩给出向量场的交换子；差异来自双收缩） | 212 | `\para{12.2.10}{双收缩}` |
| 12.2.11 | 回到嵌入（$\widetilde e$、$\widetilde h$、(12.2.6)；射影提升；$\widetilde f$、(12.2.7)(12.2.8)） | 212–213 | `\para{12.2.11}{回到嵌入}`＋`eq:12.2.6`–`eq:12.2.8` |
| 12.2.12 | 习题：验证 $\widetilde e,\widetilde h,\widetilde f$ 的 OPE 为水平 $-2$ 的 $\widehat{\fsl}_2$ | 214 | `\statement{习题}{12.2.12}{}` |
| 12.2.13 | 命题：扩张类的限制与水平 $-2$ 中心扩张类的像重合 | 214 | `\statement{命题}{12.2.13}{}` |
| 12.2.14 | 推论：$\widehat{\fsl}_2\to U(M)$（$K\mapsto-2$），从而 $V_{-2}(\fsl_2)\to M$ | 214 | `\statement{推论}{12.2.14}{}` |
| §12.3 | Wakimoto 实现 | 214 | `\section`＋`sec:12.3` |
| 12.3.1 | 定理：(1) (12.3.1) 的对应给出 $w_k$ 与 $\widehat{\fsl}_2\to U(W_k)$；(2) Segal–菅原向量的像 (12.3.2)；$k\ne-2$ 时为共形顶点代数同态 | 214 | `\statement{定理}{12.3.1}{}`＋`eq:12.3.1`、`eq:12.3.2` |
| 12.3.2 | 注：$b(z)b(w)$ 与 $h(z)h(w)$ 的 OPE；$k=-2$ 的退化；不可约性与 $w_k$ 的单射性 | 215 | `\statement{注}{12.3.2}{}` |
| 12.3.3 | Wakimoto 模（$W_{\nu,k}=M\otimes\pi^{2(k+2)}_\nu$；$\Z$-双分次） | 215 | `\para{12.3.3}{Wakimoto 模}` |
| 12.3.4 | 顶分量（(12.3.3)；$\fsl_2$ 的作用；反变 Verma 模 $M^*_\nu$） | 215 | `\para{12.3.4}{顶分量}`＋`eq:12.3.3` |
| 12.3.5 | 一般 $\fg$ 的情形（$G/B_-$、$U\simeq\C^d$、$\widetilde A^{\fg}$；$a_{\alpha,n},a^*_{\alpha,n}$；$M_{\fg}$；$A^{\fg}_{\le1,\mathrm{loc}}$） | 215–216 | `\para{12.3.5}{一般 $\fg$ 的情形}` |
| 12.3.6 | 定理（[FF1, FF2, F6]）：提升 $\widehat\fg\to A^{\fg}_{\le1,\mathrm{loc}}$（$K\mapsto-h^\vee$）与 $V_{-h^\vee}(\fg)\to M_{\fg}$ | 216 | `\statement{定理}{12.3.6}{（[FF1, FF2, F6]）}` |
| 12.3.7 | 临界水平（(12.3.4)；$\widetilde u(z)$；$u(z)u'(w)$ 的 OPE；$K$ 的公式；Killing 型的一半；$h^\vee$） | 216 | `\para{12.3.7}{临界水平}`＋`eq:12.3.4` |
| 12.3.8 | 注：提升之集是 $H^1(L\fg,A^{\fg}_{0,\mathrm{loc}})$ 上的主齐性空间；$(L\fh)^*\simeq\fh^*\otimes\Omega_\KK$；仿射联络；${}^LH$-丛 | 217 | `\statement{注}{12.3.8}{}` |
| 12.3.9 | 其他水平（另一个 $\widehat\fh$ 拷贝；$\pi^{(k+h^\vee)}$；$W_k=M_{\fg}\otimes\pi^{(k+h^\vee)}$） | 217 | `\para{12.3.9}{其他水平}` |
| 12.3.10 | 定理：$V_k(\fg)\hookrightarrow W_k$、$\widehat\fg\hookrightarrow U(W_k)$（$K\mapsto k$）；$W_{\nu,k}=M_{\fg}\otimes\pi^{2(k+h^\vee)}_\nu$ | 217–218 | `\statement{定理}{12.3.10}{}` |
| 12.3.11 | 半无限诱导（$M_\chi$、$M^*_\chi$；函子 $F'_i,F^i$；$\widehat\fg=\fn_-((t))\oplus\widehat\fh\oplus\fn_+((t))$；$U^{\infty/2}(\widehat\fg)$；$W_{\chi(t)}$；$\chi(t)dt$ 像联络；$W_{\nu,k}$） | 218–219 | `\para{12.3.11}{半无限诱导}` |
| §12.4 | 文献注记（Wakimoto；Feigin–Frenkel；半无限上同调；$U^{\infty/2}$ 的各种定义） | 219 | `\section`＋`sec:12.4`（两段） |

**块边界**：本块含 `\chapter{自由场实现 II}\label{ch:12}`，起于章引言（p.203），止于 p.219 §12.4 末句「……双模 $U^{\infty/2}(\widehat\fg)$ 的各种定义见 [Vo2, Ar, Soe]。」原书 p.220 为空白页（无正文），故正文 17 页、译稿 13 页。

**编号统计**：18 条 `\tag` 公式（(12.1.1)–(12.1.6)、(12.2.1)–(12.2.8)、(12.3.1)–(12.3.4)）；19 个 `\para` 小标题；17 个 `\statement`（注 3＋命题 2＋引理 3＋证明 2＋例 1＋习题 1＋推论 1＋定理 3，其中定理 12.3.1 含两小项）；3 条 `\zhnote`；4 个 `\term`。

---

## 2. 公式核对清单（逐条比对页面图 p-215–p-231）

| 编号 | 原书页 | 内容要点 | 结果 |
| --- | --- | --- | --- |
| (12.1.1) | 203 | $a_n=t^n,\ a^*_n=t^{n-1}dt,\ n\in\Z$ | 一致（行末句点照排） |
| (12.1.2) | 204 | $\sum_{n>0}P_na_n+\sum_{m>0}Q_ma^*_m+R,\ P_n,Q_m,R\in A$ | 一致 |
| (12.1.3) | 205 | $0\to\Fun\KK\to A^\natural_{\le1}\to\Vect\KK\to0$ | 一致 |
| (12.1.4) | 207 | $0\to\Fun\KK\to\widetilde A_{\le1}\to\Vect\KK\to0$ | 一致 |
| (12.1.5) | 207 | $z_m=\sum_{k+l=m}{:}a^*_ka_l{:},\ m\in\Z$ | 一致 |
| (12.1.6) | 207 | $\overline z_m=\sum_{k\in\Z}x_k\frac{\partial}{\partial x_{k+m}}$ | 一致 |
| (12.2.1) | 209 | $0\to A_{0,\mathrm{loc}}\to A_{\le1,\mathrm{loc}}\to\mathcal T_{\mathrm{loc}}\to0$ | 一致 |
| (12.2.2) | 210 | $\xi=\int P(a^*(z),\partial_za^*(z),\dots)a(z)z^ndz$ | 一致 |
| (12.2.3) | 210 | $\imath(\xi)=\int{:}P(a^*(z),\partial_za^*(z),\dots)a(z){:}z^ndz$ | 一致 |
| (12.2.4) | 211 | $\partial_z^na(z)\partial_w^ma^*(w)=(-1)^n\frac{(n+m)!}{(z-w)^{n+m+1}}+{:}\cdots{:}$ | 一致（指数 $n+m+1$、阶乘 $(n+m)!$ 逐个核对） |
| (12.2.5) | 211 | $\partial_z^ma^*(z)\partial_w^na(w)=(-1)^{m+1}\frac{(n+m)!}{(z-w)^{n+m+1}}+{:}\cdots{:}$ | 一致（行末无标点，照排） |
| (12.2.6) | 213 | $[h_n,h_m]=-4n\delta_{n-m}$ | **原书如此**，见第 5 节第 2 条 |
| (12.2.7) | 213 | $\imath(f(z))=\widetilde f(z)=-{:}a^*(z)^2a(z){:}$ | 一致 |
| (12.2.8) | 213 | $\widetilde f(z)=-{:}a^*(z)^2a(z){:}-2\partial_za^*(z)$ | 一致 |
| (12.3.1) | 214 | $e(z)\mapsto a(z)$；$h(z)\mapsto-2{:}a^*(z)a(z){:}+b(z)$；$f(z)\mapsto-{:}a^*(z)^2a(z){:}+k\partial_za^*(z)+a^*(z)b(z)$ | 一致（三行 `aligned` 逐项核对） |
| (12.3.2) | 214 | $S\mapsto\big((k+2)a^*_{-1}a_{-1}+\frac12b_{-1}^2+\frac12b_{-2}\big)\vert 0\rangle$ | 一致（左边 $S$ 的定义式为无编号显示） |
| (12.3.3) | 215 | $\overline W_{\nu,k}=\C[a^*_0]\cdot v_{\nu,k}$ | 一致 |
| (12.3.4) | 216 | $[u_n,u'_m]=n(u,u')K\delta_{n,-m}$ | 一致 |

**另核的关键无编号式**（均与页面图一致）：$(t^n,t^{m-1}dt)=\Res_{t=0}t^{n+m-1}dt=\delta_{n,-m}$、$(t^n,t^m)=(t^{n-1}dt,t^{m-1}dt)=0$（p.203）；$h_0=-2\sum_{n\in\Z}a^*_na_{-n}$（p.204）；$[\overline z_n,\overline z_m]=0$、$[z_n,z_m]=-\delta_{n,-m}$、$[z_n+y_n,z_m+y_m]=0$、$\overline z_n\cdot y_m-\overline z_m\cdot y_n=-\delta_{n,-m}$（p.207）；$U(M)\overset{\mathrm{def}}{=}(M\otimes\C((t)))/\Img(T\otimes1+\Id\otimes\partial_t)$（p.208）；$\gamma(a,b)=\imath([a,b])-[\imath(a),\imath(b)]$（p.209）；${:}a_5a^*_{-4}a_{-2}a^*_{-5}{:}=a^*_{-4}a^*_{-5}a_{-2}a_5$（p.210）；$a(z)a^*(w)=\frac{1}{z-w}+{:}a(z)a^*(w){:}$、$a^*(z)a(w)=-\frac{1}{z-w}+{:}a^*(z)a(w){:}$（p.211）；配对函数 $(-1)^n\frac{(n+m)!}{(z-w)^{n+m+1}}$ 与 $(-1)^{m+1}\frac{(n+m)!}{(z-w)^{n+m+1}}$、${:}P(z)Q(w){:}_\emptyset={:}P(z)Q(w){:}$（p.211）；例 12.2.7 的三行展开（p.212）；引理 12.2.9 的四行（p.212）；$\imath(h(z))=\widetilde h(z)=-2{:}a^*(z)a(z){:}=Y(-2a^*_0a_{-1}\cdot v,z)$、$\widetilde h(z)\widetilde h(w)=-\frac{4}{(z-w)^2}+{:}\widetilde h(z)\widetilde h(w){:}$、$\widetilde e(z)\widetilde f(w)=\frac{\widetilde h(w)}{z-w}+\text{reg.}$、$a(z)\partial_wa^*(w)=\frac{1}{(z-w)^2}+\text{reg.}$（p.213）；$W_k=M\otimes_\C\pi^{2(k+2)}$（p.214）；$b(z)b(w)=\frac{2(k+2)}{(z-w)^2}+{:}b(z)b(w){:}$、$h(z)h(w)=-\frac{4}{(z-w)^2}+\frac{2(k+2)}{(z-w)^2}+\mathrm{reg.}=\frac{k(h,h)}{(z-w)^2}+\mathrm{reg.}$（p.215）；$[a_{\alpha,n},a^*_{\beta,m}]=\delta_{\alpha,\beta}\delta_{n,-m}$、$[a_{\alpha,n},a_{\beta,m}]=[a^*_{\alpha,n},a^*_{\beta,m}]=0$、$a_{\alpha,n}\vert 0\rangle=0\ (n\ge0)$、$a^*_{\alpha,n}\vert 0\rangle=0\ (n>0)$（p.216）；$\widetilde u(z)=-\sum_{\alpha\in\Delta_+}\alpha(u){:}a^*_\alpha(z)a_\alpha(z){:}$、$u(z)u'(w)=-\frac{\sum_{\alpha\in\Delta_+}\alpha(u)\alpha(u')}{(z-w)^2}+{:}u(z)u'(w){:}$、$K=-\frac{1}{(u,u')}\sum_{\alpha\in\Delta_+}\alpha(u)\alpha(u')$、$\Tr_{\fn_+}(\ad u\,\ad u')=\frac12\Tr_{\fg}(\ad u\,\ad u')=h^\vee(u,u')$（p.216）；$0\to C\to\widehat\fg\to\fg\to0$、$(L\fh)^*\simeq\fh^*\otimes\Omega_\KK$（p.217）；$M_\chi=\Ind^{\fg}_{\fb_+}\C_\chi=U(\fg)\otimes_{U(\fb_+)}\C_\chi=H_0(\fb_+,U(\fg)\otimes_\C\C_\chi)$、$M^*_\chi=\Coind^{\fg}_{\fb_-}\C_\chi=\Hom^{\mathrm{res}}_{U(\fb_-)}(U(\fg),\C_\chi)=H^0(\fb_-,\Hom^{\mathrm{res}}_\C(U(\fg),\C_\chi))$、函子三行、$\widehat\fg=\fn_-((t))\oplus\widehat\fh\oplus\fn_+((t))$、$\widehat\fh=\fh((t))\oplus\C K$（p.218）；$\chi(t)dt\in\fh((t))^*dt$、$k_1+k_2=-2h^\vee$、$(-h^\vee,-h^\vee)$（p.218–219）。

---

## 3. 译注清单（3 条，14 页／3 条，符合「每 2–3 页≤1 条」）

| # | 位置 | 落点 | 依据标注 |
| --- | --- | --- | --- |
| 1 | §12.2.5，多重配对的例子（p.211） | $\partial_z^2a^*(w)$ 的下标应为 $w$；说明「同页紧随的配对与例 12.2.7 均作 $\partial_w^2$」 | [来源：原书 p.211 §12.2.5，对照同页下文与 p.212 例 12.2.7] |
| 2 | §12.2.10 段末（引理 12.2.9 之后） | 引理第三项系数 $(-1)^m$ 应为 $(-1)^n$：求和只对 $n$，$m$ 未被绑定 | [来源：原书 p.212 引理 12.2.9 与同页例 12.2.7 的用法] |
| 3 | (12.2.6) 之后（p.213） | $[h_n,h_m]=-4n\delta_{n-m}$ 应为 $-4n\delta_{n,-m}$；由同页 $\widetilde h\widetilde h$ 的 OPE 作留数即得 | [来源：原书 p.213 公式 (12.2.6) 与同页 $\widetilde h\widetilde h$ 的 OPE] |

三条均为「原文如此 + 照排 + 不改动公式」型，无「无外部依据」类译注；无纯直觉型添注（本章论证密集，未额外加注）。

---

## 4. 新增术语（8 条，已追加至 `工程文件/work/glossary.tsv`）

| english | 中文 | 依据 |
| --- | --- | --- |
| contraction | 收缩 | §12.2.5「场的收缩」（p.211）；首现给英文 |
| commensurable | 可公度的 | §12.1.3「不可公度的拉格朗日子空间」（p.204）；首现给英文 |
| semi-infinite induction | 半无限诱导 | §12.3.11（p.218）；首现给英文 |
| Langlands dual group | Langlands 对偶群 | 注 12.3.8 的 ${}^LH$（p.217） |
| Lagrangian subspace | 拉格朗日子空间 | §11.2.9；ch11 已用而未登记，本块补登 |
| big cell | 大胞腔 | §11.3.3（$U=N_+\cdot[B_-]$）；ch11 已用而未登记，本块补登 |
| topological vector space | 拓扑向量空间 | §11.3.1；ch11 已用而未登记，本块补登 |
| homogeneous component | 齐次分量 | §11 分次结构处；ch11 已用而未登记，本块补登 |

（前 4 条首现在 ch12；后 4 条为补登，首现在 ch11，已在备注中注明「ch11 已用而未登记，ch12 补登」。）

---

## 5. 原文笔误与疑点（详见 `ch12-formula-fixes.tsv`，共 8 条）

1. **p.211，§12.2.5 的配对例子**：印作 ${:}a(w)\partial_z^2a^*(w){:}$，下标 $z$ 应为 $w$（同页紧接的配对写 $(\partial_za(z),\partial_w^2a^*(w))$，p.212 例 12.2.7 亦作 $\partial_w^2$）。照排，句末加【原文如此】。
2. **p.212，引理 12.2.9 第三项**：系数印作 $(-1)^m$，但该和只对 $n$ 求和，$m$ 不受约束；只有第四项的双重求和同时含 $n,m$。照排，于 §12.2.10 段末加【原文如此】。
3. **p.213，(12.2.6)**：印作 $[h_n,h_m]=-4n\delta_{n-m}$，$\delta$ 的下标应为 $n,-m$（由同页 $\widetilde h(z)\widetilde h(w)=-\frac{4}{(z-w)^2}+{:}\cdots{:}$ 作留数即得 $-4n\delta_{n,-m}$）。照排，公式后加【原文如此】。
4. **p.219，§12.3.10 之后的 $W_{\nu,k}$**：印作 $\pi^{2(k+h^\vee)}_\nu$，而上一行是 $\pi^{(k+h^\vee)}$，多一个因子 $2$。按本节水平口径（$\pi^{(k+h^\vee)}$ 的水平为 $k+h^\vee$）应以无 $2$ 者为是。**照排，登记备查，未加【原文如此】**（不能排除作者另有所指，留合册时与 ch14 交叉核对）。
5. **p.211，§12.2.5**：`occuring`（同页三处）为 `occurring` 之误。译文按「出现」处理，不设标记（英文字母层面，无法照排）。
6. **p.212，§12.2.11 首段**：`possibile` 为 `possible` 之误。译文按「可能」处理，不设标记。
7. **p.214，推论 12.2.14**：`and it gies rise to` 为 `gives rise to` 之误。译文按「诱导」处理，不设标记。
8. **p.215，注 12.3.2 末句**：`On can also show` 为 `One can also show` 之误。译文按「还可以证明」处理，不设标记。

---

## 6. 排版与核对说明

- **无图、无表**：本章原书没有插图与表格，故译稿不含 TikZ、`\srcpage`、`\caption`。
- **长公式处理**：引理 12.2.9 的四行、例 12.2.7 的三行、定理 12.3.1 的三行对应、函子三行均用 `align*` 折行（行首 `&`，续行 `&\quad`），未溢出；全书无 Overfull。
- **行内公式**：$\widetilde A^{n',m'}_{\le1}$、$A^{\natural n',m'}_{\le1}$、$\Vect^{n',m'}\KK$ 等双上标一律用 `\widetilde A^{n',m'}_{\le1}` 写法（先上下标后嵌套），编译未见拥挤。
- **脚注**：3 条 `\zhnote` 分别落在第 7、8 页附近（被注段落均在同页），块首已置 `\begingroup\interfootnotelinepenalty=10000`，块末 `\endgroup`。
- **引号**：全块用直角引号「」，与 ch04、ch10b、ch11、ch13、ch14 一致（STYLE_GUIDE 第 104 条列的是“”，两派并存，本块从多数派）。
- **页数**：14 页对原书正文 17 页。中文更紧凑；逐页目视（PyMuPDF 110 dpi 渲染 14 页）未见公式越界、孤行或脚注错页。

---

## 7. 未决事项 / 合册注意

1. **`\chapter` 在本块**：ch12 是整章开头，`\chapter{自由场实现 II}\label{ch:12}` 写在本块首行；`check_chunk.py` 用 `\setcounter{chapter}{11}`，单独编译时显示「第 12 章」，合册后不变。
2. **跨块引用一律直书编号，不用 `\ref`**：§11.2.9、§11.2.10、§11.3.2、§11.3.3、§11.3.4、§11.3.6、§11.3.7、公式 (11.2.3)(11.2.4)(11.2.7)(11.2.8)(11.3.1)(11.3.3)(11.3.6)(11.3.8)、引理 11.1.4、引理 11.3.8、注 2.2.6、注 2.3.9、定理 4.1.2、定义 2.2.2、§2.1.1、§2.1.2、§2.4.1、§3.3、公式 (3.4.1)、§4.1.1、§4.2.7、§5.2.1、§5.4.1、§8.1、§18.4.9、§A.4、第 13 章相关处。块内 18 条 `\eqref` 全部有目标（`undefined 0`）。
3. **记号铁律**（合册后不可全局替换）：
   - 完备外尔代数 $\widetilde A$、另一种完备化 $A^\natural$、$\widetilde A_0$、$\widetilde A_{\le1}$、$\widetilde A^{n,m}_{\le1}$、$A^{\natural n,m}_{\le1}$、$A^\natural_0$、$A^\natural_{\le1}$：**上标 $\natural$ 与下标位置分开写**（$A^\natural_0$ 不是 $A_0^\natural$）。
   - 向量场空间 $\Vect\KK$；其局部版本为花体 $\mathcal T_{\mathrm{loc}}$（**不是 $T_{\mathrm{loc}}$**）；一般 $\fg$ 的版本为 $\mathcal T^{\fg}_{\mathrm{loc}}$。
   - 中心扩张的类与上同调：$H^1(L\fg,A^{\fg}_{0,\mathrm{loc}})$、$(L\fh)^*\simeq\fh^*\otimes\Omega_\KK$；Langlands 对偶群写 ${}^LH$（左前置上标）。
   - 分裂映射写 $\imath$（dotless i），不要改成 $\iota$ 或 $i$。
   - 海森堡顶点代数 $\pi^{2(k+2)}$、福克表示 $\pi^{2(k+2)}_\nu$；一般 $\fg$ 的版本为 $\pi^{(k+h^\vee)}$、$\pi^{2(k+h^\vee)}_\nu$（**后者与原书不一致，见第 5 节第 4 条**）。
   - 场 $W_{\nu,k}$、$\overline W_{\nu,k}$（顶分量）、$M_{\fg}$、$U^{\infty/2}(\widehat\fg)$；$\widehat\fg=\fn_-((t))\oplus\widehat\fh\oplus\fn_+((t))$。
   - 正规序一律写 ${:}\cdots{:}$（`{:}` 花括号包住冒号，避免间距错误）；原文行末的「: .」「: ,」照排。
4. **术语统一**：顶分量（$\overline W_{\nu,k}$）与 ch14 一致（ch14 亦作「顶分量」）；大胞腔、去心圆盘、半无限、拉格朗日子空间、拓扑向量空间、齐次分量沿用 ch11。
5. **`main.tex`／`preamble.tex` 未改**；本块只用 preamble 已有宏（`\OO`、`\KK`、`\C`、`\Z`、`\fg`、`\fh`、`\fn`、`\fb`、`\fsl`、`\fgl`、`\Vir`、`\Vect`、`\Fun`、`\Sym`、`\Hom`、`\End`、`\Ind`、`\Coind`、`\Img`、`\Id`、`\Res`、`\Tr`、`\tr`、`\ad`、`\reg`、`\imath`、`\wt` 等），未新增 `\newcommand`。
6. **待复核的两处判断**：p.219 的 $\pi^{2(k+h^\vee)}_\nu$ 是否应改作 $\pi^{(k+h^\vee)}_\nu$（本块按原书照排并登记）；12.3.4 标题「顶分量」是否与 ch14 的用法完全同指（ch14 的 $\overline W_{\lambda,k}$ 与本块 $\overline W_{\nu,k}$ 为同一对象，已对齐）。
