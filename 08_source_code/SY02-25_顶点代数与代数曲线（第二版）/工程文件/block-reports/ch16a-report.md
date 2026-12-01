# ch16a 块交付报告

| 项 | 内容 |
| --- | --- |
| 块 | ch16a（第 16 章开头，§16.1–§16.4） |
| 原书范围 | 第 16 章 pp.267–278（PDF p.279–290） |
| 译稿 | `源码/chunks/ch16a.tex`（651 行） |
| 编译 | `tools/check_chunk.py ch16a`：error 0 / undefined 0 / missing char 0 / Overfull 0；10 页；Underfull 0 |
| 交稿时间 | 2026-11-23 |

## 1. 结构对照

| 原书编号 | 中文标题 / 内容 | 原书页 | 译稿行 |
| --- | --- | --- | --- |
| 章题 | 顶点李代数与经典极限 | 267 | 6（`\chapter`，`\label{ch:16}`） |
| §16.1 | 顶点李代数 | 267 | 31–34 |
| 16.1.1 定义 | 顶点李代数（公理：平移、斜对称、交换子，以及 $\Z$-分次） | 268 | 37–59 |
| 16.1.2 定义 | 顶点代数的极部 | 268 | 62–66 |
| 16.1.3 引理 | 顶点代数的极部是顶点李代数 | 268 | 69 |
| 16.1.4 证明 | 三条公理逐条验证 | 268 | 71–78 |
| 16.1.5 例 | $vir_c$、$v_k(\fg)$ 两个极部例子；$T(z)_-$ | 268–269 | 80–104 |
| 16.1.6 局部李代数 | $L(D^\times)$、$\partial$、$\Lie(L)$ 的定义 | 269 | 106–115 |
| 16.1.7 引理 | $\Lie(L)$ 是李代数，括号由 (16.1.2) 给出 | 269 | 117–124 |
| 16.1.8 证明 | 化归 $\Lie(L)_0=L/\Img T$，再用 (3.3.12) | 269–270 | 126–143 |
| 16.1.9 引理 | $\Lie(vir_c)$、$\Lie(v_k(\fg))$ 即 Virasoro / Kac–Moody 李代数 | 270 | 145–148 |
| 16.1.10 证明 | $L_n=(L_{-2}v_c)_{[n+1]}$、$C=(v_c)_{[-1]}$ | 270 | 150–153 |
| 16.1.11 包络顶点代数 | $Vac(L)=U(L)\otimes_{U(L)_+}\C$ | 270 | 155–168 |
| 16.1.12 命题 | $Vac(L)$ 上的顶点代数结构与伴随性 | 270–271 | 170–178 |
| 16.1.13 证明 | PBW 单项式上的延拓；$T|0\rangle=0$ | 271 | 180–201 |
| 16.1.14 定义 | 共形代数 | 271 | 203–207 |
| 16.1.15 向量丛 | 附着于顶点李代数的向量丛 $\mathcal{L}$、$\mathcal{L}^r$ | 271 | 209–218 |
| 16.1.16 命题 | $\mathcal{Y}_{-,x}$ 与 $\mathcal{Y}^\vee_{-,x}$ | 271 | 222–236 |
| §16.2 | 顶点泊松代数 | 271 | 238–241 |
| 16.2.1 定义 | 五元组 $(V,|0\rangle,T,Y_+,Y_-)$；$A\circ B=A_{(-1)}\cdot B$ | 271 | 244–247 |
| 16.2.2 例 | $V=\Sym L$；$\Sym'(vir_c)$、$\Sym'(v_k(\fg))$ | 272 | 249–262 |
| 16.2.3 极限 | $V^\epsilon=V\otimes\C[\epsilon]$，模 $\epsilon^2$ | 272 | 264–273 |
| 16.2.4 命题 | $V^0$ 自然获得顶点泊松结构 | 272 | 275 |
| 16.2.5 证明 | (16.2.1)(16.2.2) 与 $Y_-=\frac1\epsilon Y^\epsilon_-\bmod\epsilon$ | 272–273 | 279–321 |
| 16.2.6 推广 | 中心 $\mathcal{Z}(V)$ 与 $\mathcal{Z}(V^0)$ | 273 | 323–333 |
| 16.2.7 命题 | $\mathcal{Z}(V^0)$ 携带典范顶点泊松结构 | 273 | 335–341 |
| §16.3 | Kac–Moody 与 Virasoro 极限 | 273 | 343–347 |
| 16.3.1 定义 | 重标度 PBW 单项式张成的格；$V_\infty(\fg)$ | 274 | 383–391 |
| 16.3.2 定理 | $V_\infty(\fg)\cong\Sym'(v_1(\fg))$ | 274 | 394 |
| 16.3.3 证明 | 三类项分析；交换关系模 $\mathbf{k}^{-1}$ | 274–275 | 397–450 |
| 16.3.4 改变水平 | $V^\lambda_{\mathbf{k}}(\fg)$、$\overline{J}^a_m=\frac{\lambda}{\mathbf{k}}J^a_m$ | 275 | 452–464 |
| 16.3.5 Virasoro 情形 | $\Vir_{\mathbf{c}}$、$\Vir^\lambda_{\mathbf{c}}$、$\Vir^\lambda_\infty$ | 275 | 466–484 |
| §16.4 | 联络上的泊松结构 | 275 | 486–489 |
| 16.4.1 | Kirillov–Kostant 泊松结构 | 276 | 492–515 |
| 16.4.2 | 仿射代数与联络；(16.4.1)、余伴随作用计算 | 276–277 | 517–583 |
| 16.4.3 引理 | $\widehat\fg^*_1\cong$ 平凡 $G$-丛的联络空间 | 277 | 585–587 |
| 16.4.4 | 与顶点泊松代数的关系 | 277 | 589–607 |
| 16.4.5 引理 | $\Fun(\widehat\fg^*_k)_{loc}\cong\Lie(\Sym'v_k(\fg))$ | 278 | 609–610 |
| 16.4.6 | Kac–Moody 代数的定义（反向构造） | 278 | 612–635 |
| 16.4.7 推论 | $\widehat\fg$ 的刻画 | 278 | 637–640 |
| 16.4.8 | 重言泊松结构 | 278 | 642–650 |

**块边界**：起点为章首（`\chapter`），无须承接前块；终点按原书 p.278 末句在 "a connection on a $G$-bundle induces a connection on" 处截断，译稿收于「也就是说，$G$-丛上的联络诱导出」，末行以 `%` 注释标明截断，ch16b 应自「……上的联络」一类宾语续起。

**编号统计**：原书编号项 36 个，译稿 `\statement`/`\para` 共 36 个，一一对应；带 `\tag` 的编号公式 6 条（16.1.1、16.1.2、16.2.1、16.2.2、16.3.1、16.4.1），与原书一致；无编号 display 公式按原书排作 `\[ \]`。

## 2. 公式核对清单

| 编号 | 原书页 | 内容要点 | 结果 |
| --- | --- | --- | --- |
| 16.1.1 | 268 | $[A_{(m)},B_{(k)}]=\sum_{n\ge0}\binom{m}{n}(A_{(n)}\cdot B)_{(m+k-n)}$ | 逐字核对页面图，通过 |
| 16.1.2 | 269 | $[A_{[m]},B_{[k]}]=\sum_{n\ge0}\binom{m}{n}(A_{(n)}\cdot B)_{[m+k-n]}$ | 通过 |
| 16.2.1 | 272 | $A_{(m)}(B\circ C)=(A_{(m)}B)\circ C+B\circ(A_{(m)}C)$，$m\ge0$ | 通过（右端第二个 $\circ$ 见 §5-3） |
| 16.2.2 | 273 | $\frac1\epsilon(\tilde A_{(m)}\tilde B)_{(-1)}=\frac1\epsilon[\tilde A_{(m)},\tilde B_{(-1)}]\pmod\epsilon$ | 通过 |
| 16.3.1 | 274 | $\mathbf{k}^{-m}J^{a_1}_{n_1}\cdots J^{a_m}_{n_m}v_k=\overline{J}^{a_1}_{n_1}\cdots\overline{J}^{a_m}_{n_m}v_k$ | 通过（黑体 $\mathbf{k}$、上划线 $\overline{J}$ 均照原书） |
| 16.4.1 | 276 | $0\to\C K\to\widehat\fg\to L\fg\to0$ | 通过 |

无编号公式中重点核对者：16.1.1 的三条公理（含 $(e^{zT}Y_-(B,-z)A)_-$ 与 $\sum\binom{m}{n}(w^{m-n}Y_-(A_{(n)}B,w))_-$）；16.1.5 的 $T(z)_-=\sum_{n\ge-1}L_nz^{-n-2}$、$L_2\cdot L_{-2}v_c=\frac{c}{2}v_c$、$J^b_1\cdot J^a_{-1}v_k=k(J^b,J^a)v_k$；16.1.8 的 $(A\otimes f(t))_{(n)}\cdot(B\otimes g(t))=\sum_{j\ge0}\frac1{j!}(A_{(n+j)}B)\otimes(\partial_t^jf(t))g(t)$；16.2.5 的 $\frac1\epsilon[\tilde A_{(m)},\tilde B_{(-1)}]=\frac1\epsilon\sum_{0\le n\le m}\binom mn(\tilde A_{(n)}B)_{(m-1-n)}$；16.3.3 的两条交换关系（含 $\mathbf{k}^{-2}$ 与 $\overline{[J^a,J^b]}_{r+s}$ 整段上划线）；16.4.2 的三行对齐式 $\langle x\cdot(d+f),\overline y\rangle=\cdots$ 与 $g:d+f\mapsto d-g^{-1}dg+gfg^{-1}$。

## 3. 译注清单

| # | 位置 | 落点（原书页） | 依据标注 |
| --- | --- | --- | --- |
| 1 | 16.1.11 $Vac(L)$ | p.270 | [来源：原书 p.270 §16.1.11 与 p.271 §16.1.13] |
| 2 | 16.1.16 花体 $\mathcal{Y}$ 与 $Y_-$ 之别 | p.271 | [来源：原书 p.271 §16.1.16 排版] |
| 3 | 16.2.5 $B\circ C$ 右端 $\circ$ 与漏掉的 $\tilde B$ | p.273 | [来源：原书 p.273 §16.2.5] |
| 4 | §16.3 黑体 $\mathbf{k}$（形式变量）与 $k$（取值） | p.274 | [来源：原书 p.274 §16.3 开头] |

四条均为易错点/点拨，每条 ≤4 行，未复述原文；10 页 4 条，密度符合「每 2–3 页 ≤1 条」的上限（4 条 / 10 页）。

## 4. 新增术语（已追加至 `工程文件/work/glossary.tsv`，10 条）

polar part 极部｜local Lie algebra 局部李代数｜conformal algebra 共形代数｜symmetric algebra 对称代数｜coadjoint action 余伴随作用｜Hamiltonian operator 哈密顿算子｜residue pairing 留数配对｜Poisson manifold 泊松流形｜Poisson submanifold 泊松子流形｜affine algebra 仿射代数

（glossary 中 ch16a 原已预置 8 条，未改动；「local functional 局部泛函」「specialization 特化」「lattice 格」「ind-group」「gauge action」等已存在，未重复登记。）

## 5. 原文笔误与疑点（详见 `ch16a-formula-fixes.tsv`）

1. **$Vac(L)$**：原书把 $V^{\mathrm{ac}}$ 的「ac」排在 $V$ 的同一基线上（疑丢上标）；16.1.13 又三处作 $Vac_\lambda(L)$，其下标 $\lambda$ 在上下文中无处交代。两处均逐字照排，首个出现处加【原文如此】译注。
2. **16.2.5 $B\circ C=B_{(-1)}\circ C$**：按 §16.2 开头约定 $A\circ B=A_{(-1)}\cdot B$，右端第二个 $\circ$ 应为 $\cdot$。照排 + 译注。
3. **16.2.5 $\frac1\epsilon\sum\binom mn(\tilde A_{(n)}B)_{(m-1-n)}$**：$B$ 漏波浪号，应为 $\tilde B$。照排，与上条合并为同一条译注。
4. **16.2.5 "for any $C\in V^0$"**：公式实对任意 $A,B,C$ 成立，原书只写 $C$。照译，tsv 备查，不加行内标记。
5. **16.3.5 末 $Vir^\lambda_\infty$**：同段他处均排正体 $\Vir$，此处误排斜体「$Vir$」。照排，tsv 备查。
6. **16.1.2 标题 "Deﬁntion"**：原书缺 i（图像作 Definition）。按图像译作「定义」，不入 tsv（非公式）。

## 6. 图表与排版

- 全块 10 页，无浮动体（原书此段无图表），无跨页 display 公式被截断。
- 编译级别：error 0、undefined 0、missing char 0、Overfull 0、Underfull 0。
- 两条 footnote 型译注（#1、#3）落在页底，未产生孤行；#2 挂在句中、#4 贴在段末，均无跨页。
- `\statement` 定义末尾带 `\ignorespaces`，正文以数学或西文起首时会与编号粘连（如「引理 16.1.7.Lie(L)」）。本块在 16.1.7、16.1.9、16.1.12 三处补 `\ ` 消除粘连；其余（正文以汉字起首）与 ch15a 等已交付块一致。**合册时可考虑在 preamble 层统一处理，本块未改 preamble。**
- 16.1.12 的 $Y(A_{[-1]}|0\rangle,z)=\sum_n A_{[n]}z^{-n-1}$ 原书为行内式，本块改为 display，以免整行被拉松（无 Underfull 残留）。

## 7. 未决事项 / 合册注意

1. **末句截断**：译稿收于「……G-丛上的联络诱导出」，ch16b 须以宾语续接，合册时不要补句号或改动本块末句。
2. **记号铁律**（ch16b 及后文沿用）：形式变量黑体——$\mathbf{k}$（水平）、$\mathbf{c}$（中心荷）；特化取值正体 $k\in\C^\times$；$\overline{J}^a_m$、$\overline{L}_m$ 为整算子记号，上划线只盖 $J$/$L$；但 16.3.3 第二式上划线盖住整个 $[J^a,J^b]$（$\overline{[J^a,J^b]}_{r+s}$），不可「统一」。
3. **斜体 vs 正体**：$vir_c$、$v_k(\fg)$、$Vac(L)$ 均斜体照排（非 $\mathbf{vir}$、非 $\mathrm{Vac}$）；$\Vir_{\mathbf{c}}$ 正体。16.3.5 末的斜体 $Vir^\lambda_\infty$ 是原书笔误，已在 tsv 登记，合册勿改。
4. **花体**：$\mathcal{Y}_{-,x}$（16.1.16）、$\mathcal{L}$（16.1.15）、$\mathcal{Z}(V)$（16.2.6）、$\mathcal{C}onn$（16.4.3/16.4.7/16.4.8，原书即排花体 C）均保持花体。
5. 跨块引用：本块引用了 §1.4、§2.4.4、§4.1.1、§4.1.2、§5.7.2、§6.4.6、§6.5、§11.3.4、§12.2.1、§18.4，以及定理 2.3.11、命题 3.2.5、公式 (2.4.2)(3.3.12)、命题 16.2.4、引理 16.1.9，均为纯文本引用，未用 `\ref`，合册无 ?? 风险。
