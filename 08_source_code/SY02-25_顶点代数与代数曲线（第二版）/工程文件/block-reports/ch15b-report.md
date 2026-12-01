# ch15b 块交稿报告

块：第 15 章 §15.3.3 尾部–§15.5（原书 pp.255–266；底本 PDF p-267–p-278，p.278 为空白页）
译稿：`源码/chunks/ch15b.tex`（630 行、22 795 字符、汉字 4 398 个）
编译：`tools/check_chunk.py ch15b` → **error 0 / missing char 0 / Overfull 0 / undefined 7**（7 处全为跨块 `\ref`，见 §7）；`check_ch15b.pdf` 共 **9 页**

---

## 1. 结构对照（原书编号一处不缺）

| 原书编号 | 中文标题 / 内容 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| — | 承接 ch15a 末句（$U(V_{-h^\vee}(\fg))$ 的元素与 $d$ 交换、$S_n$（$n\le-2$）的多项式映入 $\mathcal W_{-h^\vee}(\fg)$、$\fg=\mathfrak{sl}_2$ 的特例） | 255 | 正文首段（句首接「。」，不设小标题） |
| 15.3.3 | 有理 W-代数：$k=-h^\vee+p/q$、[FKW] 猜想与陪集实现；$C^\bullet_k(M)$ 复形、$\mathcal W_k(\fg)$ 的作用函子、[FKW] 的消失性定理与 [A] | 255 | `\para{15.3.3}{有理 W-代数}` |
| §15.4 | 第二次计算（开篇：另法计算上同调、极限复形、筛选算子核之交、自由场实现） | 255 | `\section{第二次计算}`＋`sec:15.4` |
| 15.4.1 | $k\to\infty$ 的极限（$\tilde C^\bullet_{\mathbf k}$、$C^\bullet_{\mathbf k}$、(15.4.1)、$d_{\mathbf k}$、$C^\bullet_\infty$（15.4.2）） | 255–256 | `\para{15.4.1}{$k\to\infty$ 的极限}`＋`eq:15.4.1`、`eq:15.4.2` |
| 15.4.2 | 极限中微分的作用（$\tilde\chi$、超 Leibniz 律、$d_{st}$ 与 $\tilde\chi$ 的四个作用公式） | 256 | `\para{15.4.2}{极限中微分的作用}`＋`align*` |
| 15.4.3 | 联络（$\mathcal C'(\fg)$、$N_+[[t]]$ 的规范变换、(15.4.3)、Chevalley 复形、(15.4.4)、$\mathfrak a_+$、$\Img\ad p_-$） | 256–257 | `\para{15.4.3}{联络}`＋`eq:15.4.3` |
| 15.4.4 | 引理：$N_+[[t]]$ 的作用自由，商 $\simeq\mathcal C(\fg)\simeq\mathfrak a_+[[t]]$ | 257 | `\statement{引理}{15.4.4}{}`＋`thm:15.4.4` |
| 15.4.5 | 证明（主分次分解、(15.4.4)、$\ad p_-$ 的单射性、唯一性） | 257 | `\statement{证明}{15.4.5}{}`＋`eq:15.4.4` |
| 15.4.6 | 推论：$H^0_\infty(\fg)\simeq\Fun\mathfrak a_+[[t]]$，$i>0$ 时为零 | 257 | `\statement{推论}{15.4.6}{}`＋`thm:15.4.6` |
| 15.4.7 | 一般 $k$ 时 $C^\bullet_k(\fg)_0$ 的上同调（上同调半连续性、Serre–Hochshild 谱序列、$\tilde H^\bullet_k(\fg)$、$\pi_0$、$\tilde\pi_i$） | 258–259 | `\para{15.4.7}{…}` |
| 15.4.8 | 反向谱序列（双复形、$E_1^{0,0}$ 与 $E_1^{1,0}$、$\tilde H^1_k(\fg)$） | 259 | `\para{15.4.8}{反向谱序列}` |
| 15.4.9 | 引理：$H^i(\fn_+,\C)\simeq\bigoplus\C_{w(\rho)-\rho}$ | 259 | `\statement{引理}{15.4.9}{}`＋`thm:15.4.9` |
| 15.4.10 | 零次与一次上同调群（(15.4.5)、$\pi_0$、$\tilde\pi_i$、$\nu$、OPE、(15.4.6)(15.4.7)、福克模 $\pi_{-\alpha_i/\nu}$） | 259–260 | `\para{15.4.10}{…}`＋`eq:15.4.5`–`eq:15.4.7` |
| 15.4.11 | 把 $\mathcal W_k(\fg)$ 描述为 $\pi_0$ 的顶点子代数（$\chi=\sum\psi^*_{\alpha_i,1}$、$\psi^*_{\alpha_i}(z)$、(15.4.8)、定理 15.4.12） | 260–261 | `\para{15.4.11}{…}`＋`eq:15.4.8` |
| 15.4.12 | 定理：$\mathcal W_k(\fg)=\bigcap_{i\in I}\Ker_{\pi_0}\int V_{-\alpha_i/\nu}(z)dz$ | 261–262 | `\statement{定理}{15.4.12}{}`＋`thm:15.4.12` |
| 15.4.13 | 注（复形 $\pi_0\to\bigoplus\tilde\pi_i$、延拓复形、BGG 消解、$q$-Serre 关系、$r^\vee$） | 262 | `\para{15.4.13}{注}` |
| 15.4.14 | $\mathfrak{sl}_2$ 的情形（$\beta=-\sqrt{2/(k+2)}$、$c(k)$、$T^\beta(z)$、两条 OPE、$[T^\beta,\int V_\beta]=0$） | 262–263 | `\para{15.4.14}{$\mathfrak{sl}_2$ 的情形}` |
| 15.4.15 | W-代数的对偶性（$\pi^{\fg}_0\simeq\pi_{0,i}\otimes\pi^\perp_{0,i}$、(15.4.9)、一般单李代数） | 263 | `\para{15.4.15}{W-代数的对偶性}`＋`eq:15.4.9` |
| 15.4.16 | 命题（[FF7]）：$\mathcal W_k(\fg)\simeq\mathcal W_{k'}({}^L\fg)$、(15.4.10) | 263–264 | `\statement{命题}{15.4.16}{（[FF7]）}`＋`eq:15.4.10` |
| 15.4.17 | 注（$\mathcal W_\tau(\fg)$ 族、对偶内积、临界水平、几何朗兰兹） | 264 | `\para{15.4.17}{注}` |
| §15.5 | 文献注记（[BS1][BS2]、[FF5,F2,FKW]、[FF7,F1]、[dBT]、[FF8]、[DS]） | 264–265 | `\section{文献注记}`＋`sec:15.5` |

**块边界**：起于承接 ch15a 的「。」（ch15a 止于「……是中心的」），止于 p.265 §15.5 末句「引理 15.4.4 取自 [DS]。」。**未写 `\chapter`**，章标题与 §15.1–§15.3 在 ch15a。

**编号统计**：10 条 `\tag` 公式（(15.4.1)–(15.4.10)，连续无缺号）；34 个无编号显示式（含 4 条一组的微分作用公式）；12 个 `\para`；6 个 `\statement`（引理 2、证明 1、推论 1、定理 1、命题 1）；4 条 `\zhnote`；7 处 `\ref`（目标全在块外）。

---

## 2. 公式核对清单（逐条比对页面图 p-267–p-278）

| 编号 | 原书页 | 内容要点 | 结果 |
| --- | --- | --- | --- |
| (15.4.1) | 256 | $\mathbf k^{-r}\tilde J^{\bar a(1)}_{n_1}\cdots\tilde J^{\bar a(r)}_{n_r}\psi^*_{\alpha(1),m_1}\cdots\psi^*_{\alpha(s),m_s}\vert 0\rangle$ | 一致（$J$ 上为波浪号 $\tilde J$，非 $\hat J$；已核页面图两处） |
| (15.4.2) | 256 | $\Fun\fb_+[[t]]\otimes\bigwedge^\bullet\fn_+[[t]]^*$ | 一致 |
| (15.4.3) | 257 | $x(t):A(t)\mapsto[x(t),p_-+A(t)]+\partial_t x(t)$ | 一致 |
| (15.4.4) | 257 | $\partial_t-p_- -A(t)=\exp(\ad U(t))\cdot(\partial_t-p_- -B(t))$ | 一致（$\exp$ 后括号、乘点逐个核对） |
| (15.4.5) | 259 | $\hat h^i(z)=h^i(z)+\sum_{\alpha\in\Delta_+}(\alpha,\alpha_i):\psi_\alpha(z)\psi^*_\alpha(z):$ | 一致（求和限 $\alpha\in\Delta_+$，张量记号在 $(\alpha,\alpha_i)$ 之后） |
| (15.4.6) | 260 | $\overline h^i(z)\psi^*_{\alpha_j}(w)=-\frac{(\alpha_i,\alpha_j)}{\nu}\frac{\psi^*_{\alpha_j}(w)}{z-w}+\reg$ | 一致（负号、分式结构、$z,w$ 位置） |
| (15.4.7) | 260 | $[\overline h^i_n,\psi^*_{\alpha_j}(z)]=-z^n\frac{(\alpha_i,\alpha_j)}{\nu}\psi^*_{\alpha_j}(z)$ | 一致 |
| (15.4.8) | 261 | $\partial_z\psi^*_{\alpha_i}(z)=-\frac1\nu:\overline h^i(z)\psi^*_{\alpha_i}(z):$ | 一致 |
| (15.4.9) | 263 | $\Ker_{\pi_0}\int V_\beta(z)dz=\Ker_{\pi_0}\int V_{-2/\beta}(z)dz$ | 一致 |
| (15.4.10) | 263 | $\Ker_{\pi_0}\int V_{-\alpha_i/\nu}(z)dz=\Ker_{\pi_0}\int V_{\alpha^\vee_i\nu}(z)dz$，$\alpha^\vee_i=2\alpha_i/(\alpha_i,\alpha_i)$ | 一致 |

**另核的关键无编号式**（均与页面图逐字一致）：$C^\bullet_k(M)=M\otimes\bigwedge^\bullet_{\fn_+}$（无张量下标，p.255）；$\C[\mathbf k,\mathbf k^{-1}]$ 与 $\C[\mathbf k^{-1}]$ 两个基环（p.255–256）；四个微分作用公式的上标 $c^{\bar a\beta}_{\alpha_i}$、$c^{\alpha\bar a}_{\bar b}$、$c^{\beta\gamma}_\alpha$ 与 $(J^{\bar a},J^\alpha)$（p.256）；$C^\bullet_\infty(\fg)_0\simeq\Sym\fb_-((t))/\fb_-[[t]]\otimes\bigwedge^\bullet\fn_+[[t]]^*$（p.256）；$\fb_+=\bigoplus_{i\ge0}\fb_{+,i}$、$\mathfrak a_+=\bigoplus_{j\in E}\mathfrak a_{+,j}$（p.257）；$H^1(\fn_+,\C)\simeq\bigoplus_{i\in I}\C_{-\alpha_i}$ 与 $H^\bullet(\fn_+[[t]],\Fun\overline{\mathcal C}'(\fg))\simeq(\Fun\fh[[t]])\otimes H^\bullet(\fn_+,\C)$（p.259）；$\C[\mathbf k^{-1}\hat h^i_n]_{i\in I;n<0}\vert0\rangle$（p.259）；OPE $\hat h^i(z)\hat h^j(z)=\frac{(k+h^\vee)(\alpha_i,\alpha_j)}{(z-w)^2}+\reg$（p.260，左端第二个因子印 $z$，见 §5）；$\nu=\sqrt{k+h^\vee}$、$\overline h^i_n=\hat h^i_n/\nu$、$[\overline h^i_n,\overline h^j_m]=n(\alpha_i,\alpha_j)\delta_{n,-m}$（p.260）；$\chi=\sum_{i\in I}\psi^*_{\alpha_i,1}$（p.261）；$[d_{st},\hat f_i(z)]=\frac{2}{(\alpha_i,\alpha_i)}(:\hat h^i(z)\psi^*_{\alpha_i}(z):+(k+h^\vee)\partial_z\psi^*_{\alpha_i}(z))$ 与 $\sum_{\beta,b}c^{\alpha_i,b}_\beta c^{-\alpha_i,\beta}_b=\frac12\Tr_\fg\ad e_i\ad f_i=h^\vee(e_i,f_i)=\frac{2h^\vee}{(\alpha_i,\alpha_i)}$（p.261）；$q=\exp(\pi i/r^\vee(k+h^\vee))$（p.262）；$T^\beta(z)=\frac12:b(z)^2:+(\frac\beta2-\frac1\beta)\partial_z b(z)$ 与 $\left(\frac12:b^2:+\lambda\partial_z b\right)V_\beta(w)=\frac12\beta(\beta-2\lambda)\frac{V_\beta(w)}{(z-w)^2}+\frac{\partial_w V_\beta(w)}{z-w}+\reg$、$T^\beta(z)V_\beta(w)=\partial_w\big(V_\beta(w)/(z-w)\big)+\reg$（p.263，后者页面图无负号）；$\pi^{\fg}_0\simeq\pi_{0,i}\otimes\pi^\perp_{0,i}$ 与 $\int V_{-\alpha_i/\nu}(z)dz=\int V_{-\alpha_i/\nu}(z)dz\otimes\Id$（p.263）；$(\alpha^\vee_i,\alpha^\vee_j)=r^\vee({}^L\alpha_i,{}^L\alpha_j)$（内积的规范化式）与 $(k+h^\vee)r^\vee=(k'+{}^Lh^\vee)^{-1}$（p.264）。

据此共改正 3 处译稿自身的抄录错误（均在合册前修掉，非原书问题）：(15.4.1) 与 $k^{-1}\tilde J$ 段的 $\hat J\to\tilde J$（7 处）、$C^\bullet_k(M)$ 张量积上多余的 $_{V^\bullet_{\fn_+}}$ 下标、$\tilde C^\bullet_{\mathbf k}$ 的基环与商对象（$\C[\mathbf k,\mathbf k^{-1}]$；商是 $C^\bullet_k$ 而非 $C^\bullet_{\mathbf k}$）。

---

## 3. 译注清单（4 条，12 页／4 条，符合「每 2–3 页≤1 条」）

| # | 位置 | 落点 | 依据标注 |
| --- | --- | --- | --- |
| 1 | §15.4.3 末（引理 15.4.4 前） | $\fb_+=\mathfrak a_+\oplus\Img\ad p_+$ 的末项应为 $\Img\ad p_-$，据同页 §15.4.5 证明首行与上文「$\ad p_-$ 的像投影同构到 $\fb_+/\mathfrak a_+$」 | [来源：原书 p.257 §15.4.5 证明] |
| 2 | §15.4.10 首段 | 「Serre–Hochshild」应拼作 Hochschild | [来源：原书 p.259] |
| 3 | §15.4.11 的 OPE 前 | 左端第二个因子应为 $\hat h^j(w)$，页面图印 $\hat h^j(z)$，右端分母 $(z-w)^2$ 可证 | [来源：原书 p.260] |
| 4 | §15.4.17 对偶性定义 | 第二个限制应为 $\tau'\vert_{{}_{L}\fh}$，$\tau'$ 才是 ${}^L\fg$ 上的内积 | [来源：原书 p.264 同段] |

无「无外部依据」类译注。

---

## 4. 新增术语（13 条，已追加至 `工程文件/work/glossary.tsv` 末尾）

| english | 中文 | 依据 |
| --- | --- | --- |
| simply-laced | 单边 | §15.3.3（p.255） |
| Langlands dual | 朗兰兹对偶 | §15.4.16（p.264），记作 ${}^L\fg$ |
| geometric Langlands correspondence | 几何朗兰兹对应 | §15.4.17（p.264） |
| principal gradation | 主分次 | §15.4.5 证明（p.257） |
| gauge transformation | 规范变换 | §15.4.2–§15.4.3（p.256–257）；gauge action 见 ch08b |
| resolution | 消解 | §15.4.13（p.262） |
| BGG resolution | BGG 消解 | §15.4.13（p.262） |
| limit complex | 极限复形 | §15.4.1（p.255） |
| q-Serre relations | q-Serre 关系 | §15.4.13（p.262） |
| semi-continuity | 半连续性 | §15.4.3（p.257） |
| exponents | 指数集 | §15.4.5 证明（p.257） |
| quantum Drinfeld–Sokolov reduction | 量子 Drinfeld–Sokolov 约化 | §15.4 标题（p.255） |
| Cartan matrix | Cartan 矩阵 | §15.4.16（p.264） |

沿用既有条目：screening operator 筛选算子、W-algebra W-代数、vertex superalgebra 顶点超代数、vertex Poisson algebra 顶点泊松代数、Heisenberg 顶点代数、福克表示、Verma 模、外尔群、余根、lacing number（**中文作「lacing 数」**，ch14 已登记，本块照用而未另立「系边数」）、Drinfeld–Sokolov reduction。

---

## 5. 原文笔误与疑点（详见 `ch15b-formula-fixes.tsv`，共 7 条）

1. **p.257，§15.4.3 末**：$\fb_+=\mathfrak a_+\oplus\Img\ad p_+$ 应为 $\Img\ad p_-$。照排，加【原文如此】。
2. **p.259，§15.4.10**：「Serre–Hochshild」应为 Hochschild。照排，加【原文如此】。
3. **p.260，§15.4.11**：OPE 左端 $\hat h^i(z)\hat h^j(z)$ 第二个因子应为 $\hat h^j(w)$。照排，公式前加【原文如此】。
4. **p.264，§15.4.17**：$\tau\vert_{\fh}$ 与 $\tau\vert_{{}_{L}\fh}$ 中的后者应为 $\tau'\vert_{{}_{L}\fh}$。照排，加【原文如此】。
5. **p.264，§15.4.17**：原文同一句连用两个 there（“suggests that there there may be a ‘quantum deformation’”）。译文只译一处，不设标记（英文虚词重复无法照排）。
6. **p.259，引理 15.4.9**：$H^i(\fn_+,\C)\simeq\bigoplus\C_{w(\rho)-\rho}$ 的 $\oplus$ 下未写下标（正文已说明和取遍长度 $\ell(w)=i$ 的 $w$）。公式照排，登记备查。
7. **p.255 / p.256，§15.4.1**：$\tilde C^\bullet_{\mathbf k}(\fg)_0$ 对 $\C[\mathbf k,\mathbf k^{-1}]$ 自由，$C^\bullet_{\mathbf k}(\fg)_0$ 是其 $\C[\mathbf k^{-1}]$-子模，$C^\bullet_k(\fg)_0$ 是 $\tilde C$ 模 $(\mathbf k^{-1}-k^{-1})$ 之像的商。三者基环不同、非笔误，登记以免合册时被「统一」。

---

## 6. 排版说明

- 10 条编号公式全用 `equation`＋`\tag`＋`\label`，标签统一 `eq:15.4.n`；断言编号用 `\begingroup\makeatletter\def\@currentlabel{15.4.n}\label{thm:15.4.n}\makeatother\endgroup`（`\statement` 的编号是字面文本，不走计数器，写法照 ch15a）。
- 四条微分作用公式合成一个 `align*`（原书为四行独立显示式，无编号，合并后不改变内容）。
- 段内长公式改为独立显示处：$\nu=\sqrt{k+h^\vee}$、$\overline h^i(z)$ 与 $\overline h^i_n$ 的定义、$[\overline h^i_n,\psi^*_{\alpha_j}(z)]$ 后的特例式、$T^\beta(z)$ 的定义、两条 OPE、$[T^\beta,\int V_\beta]=0$、$\int V_{-\alpha_i/\nu}=\int V\otimes\Id$；均未改动符号与上下标。
- 4 条脚注（`\zhnote`）落于被注段落所在页；`\begingroup\interfootnotelinepenalty=10000` 已置于块首。原书无脚注，全部为译注。
- 无图表、无 `tikzcd`；页数 9 对原书 12 页（p.266 空白，正文止于 p.265），中文更紧凑，逐页目视无挤压、无孤行、无 Overfull。

---

## 7. 未决事项 / 合册注意

1. **上同调下标 $\infty$ 与 $k$**：$H^\bullet_k(\fg)$、$\tilde H^\bullet_k(\fg)$ 的下标在 §15.4.7 起为 $k$；$C^\bullet_\infty$、$H^\bullet_\infty$ 专指 $k=\infty$ 的极限。原书即如此区分，勿统一。
2. **$\tilde J$ 与 $\hat J$ 两套记号**：§15.4.1–§15.4.2 的极限生成元是 $\tilde J^{\bar a}_n$（(15.4.1)、$\mathbf k^{-1}\tilde J$ 段）；§15.4.11 起回到 §15.2 的场 $\hat J^a(z)$（对应 $f_i$）与 $\hat h^i(z)$。合册时勿互换。
3. **粗体 $\mathbf k$ 与数 $k$**：$\tilde C_{\mathbf k}$、$C_{\mathbf k}$、$d_{\mathbf k}$ 中的 $\mathbf k$ 是形式变量（可代入 $k$）；$C_k$、$H_k$、$W_k$ 中的 $k$ 是数。原书严格区分，勿合并。
4. **跨块引用 7 处显示 ??**：`thm:15.1.9`（3 次）、`thm:15.1.3`、`thm:12.3.10`、`thm:5.2.5`、`thm:18.4.4`。合册后自动解析；若 ch15a 尚未定义 `thm:15.1.9`/`thm:15.1.3`，需回填。
5. **章号**：本块不含 `\chapter`；`check_chunk.py` 因 `\setcounter{chapter}{14}`＋`\setcounter{section}{3}` 把两节显示为 14.4/14.5，合入 `main.tex`（第 15 章）后即为 15.4/15.5，非错误。
6. **块首的「。」**：ch15a 末行是「……是中心的」，句子未完（原书 p.254 跨页），故本块正文以「。」开头接续，合册时不要删。
7. **术语一致性**：lacing number 沿用 ch14 的「lacing 数」（本块首次用到其定义处已补「即 Dynkin 图中连接两顶点的边数的最大值」）；若ch14 正文实际作「lacing number」全英文，请以 glossary 为准统一。
8. **`\mathrm{Vir}_{c(k)}`**：原书用正体 $\mathrm{Vir}$，本块照排；$V_\beta$、$T^\beta$ 的上下标照原书。
