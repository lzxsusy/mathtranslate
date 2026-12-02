# 块报告 · 03-08

## 1. 基本信息

- 底本：`C:\Users\admin\Downloads\bd_src\chunks_v2\03-08.txt`（430 行，20 644 字符）
- 原书印刷页：**p.208–p.215**（PDF 210–217），页标记 8 个
- 块首：`3.6.15. Suppose M is an A-module.`（编号段落；p.208 中部起，该页上半属前块 03-07 的 3.6.13 末段与 3.6.14，本块未重复收录）
- 块尾：`In 3.7.6–3.7.11 we assume that X is affine.`（p.215 中部）
- 本块含**节标题** `3.7. From Lie* algebras to chiral algebras`（源文第 254 行），已译作 `\section{\texorpdfstring{从 Lie$^*$ 代数到手征代数}{从 Lie* 代数到手征代数}}`；3.6 为续块，未重复 `\section`。
- 交付：`源码/chapters/03-08.tex`（194 行，18 126 字符）
- 中文字数（汉字计）：**3311**

## 2. 编号段落清单（共 12 个）

| 编号 | 页码 | 内容 |
|---|---|---|
| 3.6.15. | p.208 | $M$ 为 $A$-模 $\Rightarrow$ $M^\ell$ 上典范 $A^{as}$-作用；$M\boxtimes\mathcal{O}_Y$ 为 $A_Y$-模、$(j_*j^*M\boxtimes\mathcal{O}_X)/M\boxtimes\mathcal{O}_X$ 支撑于对角线；$M^\ell=\Delta^!(\cdots)=h(\cdots)$、由 (3.6.13.2) 得 $A^{as}$-模；$h$ 为沿 $X\times Y$ 的 $X$-重分量的积分（2.1.16）；关于 $X$ 的无穷小对称沿 $Y$-重分量的作用等变，故作用与联络相容（脚注 46、47） |
| 3.6.16. | p.209 | **命题**：范畴的典范等价 (3.6.16.1) $\mathcal{M}(X,A)\xrightarrow{\sim}\mathcal{M}^\ell(X,A^{as})$；证明（$M\mapsto M^\ell$、Kashiwara 引理、$A_Y$-模对角线支撑、用 (3.6.13.2) 与 $\nabla$） |
| 3.6.17. | p.209–210 | 离散 $A^{as}$-作用与手征 $A$-作用的 1-1 对应改写：$A^{as}\otimes M$ 上的拓扑与完备化 $A^{as}\hat\otimes M$；$j_*j^*A\boxtimes M$ 的拓扑、$A_\xi\otimes m\subset W$、完备化是拓扑 $D_X\boxtimes\mathcal{O}_X$-模；(3.6.17.1) $(j_*j^*A\boxtimes M)^\wedge\xrightarrow{\sim}\Delta_*(A^{as}\hat\otimes M)$；$\mu_M$ 与 $\cdot_M$ 的等同条件；p.210 起始的 $D_X$-模情形：作用延拓、拓扑 $D_{X\times X}$-模同构、$\mu_M$ 水平 $\Leftrightarrow$ $\cdot_M$ 水平 |
| 3.6.18. | p.210 | **交换情形**：$A$ 交换 $\Rightarrow$ $A^{as}_x,A^{as}$ 交换；回顾 $x\in X(k)$（2.4.8）与 2.4.9 的几何描述；$\mathcal{O}_x\hat\otimes F$（在 $x$ 的图处的形式完备化）、$K_x\hat\otimes F$（关于 $x$ 的方程的局部化）、$D_{X\times Y/Y}$-代数；(3.6.18.1) 三重 $\operatorname{Hom}$ 等同；第一个 $\operatorname{Hom}$ 为 $\mathcal{O}_Y$-代数连续态射（脚注 49）；(3.6.18.1) 是 (3.5.4.2) 中代数态射的子集 |
| 3.6.19. | p.210 | **引理**：$\varphi:A^\ell\to B^\ell$ 为交换 $D_X$-代数的形式光滑态射 $\Rightarrow$ $A^{as}_x\to B^{as}_x$ 形式光滑；"形式光滑"换"形式 étale"同样成立（脚注 50）；证明：$F$、$I^2=0$、$\varphi$-相容 $f,g$、提升 $h$；(3.6.18.1) 改写为 $D_{X\times Y/Y}$-代数态射 $f',g'$；局部化（[RG]）设 $X,Y$ 仿射，$\Gamma$ 为整体截面函子，$\Gamma f',\Gamma g'$ 与联络相容，形式光滑给出 $\Gamma h'$，再回到 $h$；形式 étale 情形留给读者 |
| 3.6.20. | p.210–211 | **整体 Wick 代数**：$X$ 仿射曲线；$T^wA(X)=\bigoplus T^{w\,n}A(X)$、$T^{w\,n}A(X)=\Gamma(U^{(n)},A^{\boxtimes n})$；$\bar T^wA(X)=\bigoplus H^0_{DR}$（脚注 51，右 $D$-模与"中间"上同调）；$\Sigma_n$-作用、$\sigma_i$、$\mu_i$、$\mu_i\sigma_i=-\mu_i$；$\bar I^wA(X)$（$r(\bar a)=\bar a-\sigma_i\bar a-\mu_i\bar a$）、$A^w(X)=\bar T^w/\bar I^w$；递增滤过 $A^w_n(X)$；注 (i) étale 基变换与预层 $A^w$、(3.6.20.1) $h(A)\to A^w_1$；(ii) 用 $\Gamma(X^n,A^{\boxtimes n}\otimes_{\tilde\Delta^{(n)}}\mathcal{O}_X)$ 的局部变体；性质 (i) 交换滤过 $[A^w_m,A^w_n]\subset A^w_{m+n-1}$、(ii) 相互交换态射的像、$R^w$ 交换、$A^w$ 为 $R^w$-代数 |
| 3.6.21. | p.211–212 | **命题**：滤过代数典范同构 $\operatorname{Sym}h(\omega)\xrightarrow{\sim}\omega^w$；证明：由 (3.6.20.1) 得态射、化归 $\operatorname{Sym}^nH^1_{DR}(X)\to\operatorname{gr}_n\omega^w(X)$；满性（$K$、$\operatorname{Sym}^nH^1_{DR}(X)\subset H^1_{DR}(X)^{\otimes n}=H^n_{DR}(X^n)$、$\Sigma_n$ 作用乘符号特征、谱序列与滤过 $W$）；p.212 单性（$k=\mathbb{C}$、$H_1(X,\mathbb{C})$、$\operatorname{Spec}\operatorname{gr}\omega^w(X)$、整同调类 $\gamma$、$\gamma^w$、法坐标 $y_\alpha$、有向闭路 $\gamma_{\alpha\epsilon}$、闭链 $\gamma_n$、$\int_{\gamma_n}$、$T^w\gamma$ 消灭 $\bar I^w\omega(X)$）；脚注 52；随后 Remark：$A^w\otimes B^w\to(A\otimes B)^w$ 来自 $A^w\otimes_{\operatorname{Sym}h(\omega)}B^w\to(A\otimes B)^w$，后者不必满射 |
| 3.7.1. | p.213 | 遗忘函子 $\mathcal{CA}(X)\to\mathcal{L}ie^*(X)$、$A\mapsto A^{Lie}$；**定理**：左伴随 $U:\mathcal{L}ie^*(X)\to\mathcal{CA}(X)$；手征包络代数/chiral envelope 命名；证明：由 $(L,P)$ 自由生成、$P=\operatorname{Ker}[\,]_L$ 的像、$A'$ 与 $i_{A'}[\ ]_L-[\ ]_{A'}i_{A'}^{\boxtimes2}$ 的像生成的理想 |
| 3.7.2. | p.213 | **定义** Jacobi 型 $k$-operad $\mathcal{B}$（由 $\mathcal{B}_1,\mathcal{B}_2$ 生成、$\alpha(x_1,\alpha'(x_2,x_3))=\beta(x_3,\beta'(x_1,x_2))+\gamma(x_2,\gamma'(x_3,x_1))$）；$\mathcal{L}ie,\mathcal{P}oiss,\mathcal{C}om,\mathcal{A}ss$ 为例；**定理**：$\beta^{\mathcal{B}}$ 有左伴随 $U_{\mathcal{B}}:\mathcal{B}^*(X)\to\mathcal{B}^{ch}(X)$；与"添加单位"复合得 $U$；证明思路（可表性、二元手征伪张量积、二次部分、Jacobi 性质） |
| 3.7.3. | p.213–214 | 3.4.10 的补充：$\mathcal{M}(X^{\mathcal{S}})_\Delta$、与 $\mathcal{M}(X)^{\mathcal{S}}$ 等价（$I\mapsto\Delta^{(I)}_!M_{X^I}$）、$\Delta^{(\mathcal{S})}_*$ 的嵌入；p.214 左伴随 $\epsilon$、$M\mapsto\varinjlim\Delta^{(I)}_!M_{X^I}$；(3.7.3.1) 两个伪张量函子；$\mathcal{B}^*(X^{\mathcal{S}})$、$\mathcal{B}^{ch}(X^{\mathcal{S}})$、$\beta^{\mathcal{S}}$、左伴随 (3.7.3.2) $U^{\mathcal{S}}_{\mathcal{B}}$；$U^{\mathcal{S}}_{\mathcal{B}}(L)$ 的显式构造（$\Phi^*,\Phi^{ch},i^{ch},\alpha,\beta,\mathcal{I}$） |
| 3.7.4. | p.214–215 | 回到 3.7.2：$\Delta^{(\mathcal{S})}_*L$、$U:=U^{\mathcal{S}}_{\mathcal{B}}(\Delta^{(\mathcal{S})}_*L)$、引理保证 $U\in\mathcal{M}(X^{\mathcal{S}})_\Delta$、$U_{\mathcal{B}}(L):=\epsilon(U)$、泛性；**引理**及证明 (a) $\mathcal{B}_I^{\alpha\beta}$ 与 Jacobi 型的等价刻画、(b) $\Phi^{ch}=\bigoplus\Phi^{ch}_n$、$\Phi^{ch}_n=(L^{\otimes_{ch}I}\otimes\mathcal{B}_I)_{\operatorname{Aut}I}$、$N$、$K_{\alpha\beta}$、化归 $M$；p.215 (b) 续：$U_{\alpha\beta}$、$j_{\alpha\beta}$、$F,G,H$、$M_{X^J}=\bigoplus_{J\twoheadrightarrow I}\Delta^{(J/I)}_*(L^{\boxtimes I}\otimes H)$；(c) $U_{I_1I_2}$ 上两层的重合、$H$ 限制为零、并集为补集 |
| 3.7.5. | p.215 | 回到 3.7.1 设定；$U(L)$ 作为因子化代数（连典范 $D$-模结构）的显式构造；$X$ 仿射；辅助李代数 $L^\natural$（3.7.6）、手征包络在 3.7.7 构造（记 $V$）、泛性在 3.7.11；**注**：$L^\natural$ 非局部、补救办法（(3.7.6.1) 改用形式邻域上同调、代价是非拟凝聚模）；末行斜体：`在 3.7.6–3.7.11 中我们假设 X 是仿射的。` |

无编号但已译出的段落：`Example.`（p.209）、`Variant.`（p.209）、`Remark.`（p.209、p.212、p.215）、`Proposition.`（p.209、p.211）、`Lemma.`（p.210、p.214）、`Proof.`（p.209、p.210、p.211、p.213、p.214）、`Definition.`/`Theorem.`（p.213 各二处）、`Proof of Lemma.`（p.214）、3.7 节首三段引言，以及脚注 46–52。

## 3. 编号段落数核对（任务书 vs 源文）

任务书标"编号段落 13 个"。按源文逐段核对，**本块实为 12 个编号段落**：3.6.15.（第 2 行）、3.6.16.（23）、3.6.17.（42）、3.6.18.（76）、3.6.19.（98）、3.6.20.（130）、3.6.21.（179）、3.7.1.（286）、3.7.2.（299）、3.7.3.（317）、3.7.4.（355）、3.7.5.（415）。

差异原因：源文第 254 行 `3.7. From Lie* algebras to chiral algebras` 是**节标题**，其行首形如编号，被任务书误计为第 13 个编号段落。按用户指示"以源文三节编号段落为准"，正文写 **12 个 `\srcnum`**，节标题按体例写成 `\section{...}`（不计 `\srcnum`）。

另核：本块内 `3.6.13`、`3.6.14`、`3.6.16.1`、`3.7.3.2` 等行首交叉引用均出现在句中或公式内，不会被误计。

## 4. 新术语（术语表未明确收，建议入库）

| english | 建议中译 | 依据 |
|---|---|---|
| discrete module | 离散模 | 书中 "discrete $A^{as}$-modules" |
| horizontal (action / connection) | 水平的 | "horizontal $A^{as}$-action" |
| chiral enveloping algebra / chiral envelope | 手征包络代数 / 手征包络 | 3.7.1 命名段 |
| twisted envelope | 扭包络 | 3.7 引言 |
| vacuum representation | 真空表示 | 3.7 引言 |
| vertex algebra | 顶点代数 | 3.7 引言（术语表若无则收录） |
| factorization algebra | 因子化代数 | 3.7 引言 |
| operad of Jacobi type | Jacobi 型 operad | 3.7.2 定义 |
| formally smooth / formally étale | 形式光滑 / 形式 étale | 3.6.19 |
| sign character | 符号特征 | 3.6.21 证明 |
| tubular neighbourhood | 管状邻域 | 3.6.21 单性证明 |
| normal coordinate function | 法坐标函数 | 同上 |
| oriented closed loop / cycle | 有向闭路 / 闭链 | 同上 |
| regular embedding | 正则嵌入 | 同上 |
| integral homology class | 整同调类 | 同上 |
| subquotient | 子商 | 3.7.3 |
| presheaf | 预层 | 3.6.20 注 (i) |
| pseudo-tensor product / pseudo-tensor functor | 伪张量积 / 伪张量函子 | 3.7.2–3.7.3 |
| increasing filtration | 递增滤过 | 3.6.20、3.7.4 |
| global sections functor | 整体截面函子 | 3.6.19 证明 |
| (global) Wick algebra | （整体）Wick 代数 | 3.6.20 |
| localization with respect to an equation | 关于该方程的局部化 | 3.6.18 |

术语表中已冻结者（手征代数、手征包络、因子化代数、拟凝聚、滤过、分次、留数、Lie* 代数、$D$-模、$\boxtimes$、$\hat\otimes$、$\Delta_*$ 等）一律照表。

## 5. 公式核对与源文/文本层问题（均已回看页面图 p210–p217）

1. **文本层压平上下标**（全块通例）：`Aas`→$A^{as}$、`Aℓ`→$A^\ell$、`M ℓ`→$M^\ell$、`Tw n`→$T^{w\,n}$、`Tw`→$\bar T^w$、`Iw`→$\bar I^w$、`Aw`→$A^w$、`Bαβ I`→$\mathcal{B}_I^{\alpha\beta}$、`L⊗ch I`→$L^{\otimes_{ch}I}$、`L♮`→$L^\natural$、`US B`→$U^{\mathcal{S}}_{\mathcal{B}}$、`Φch n`→$\Phi^{ch}_n$。均按图恢复。
2. **p.208，3.6.15**：页面图作 $(j_*j^*M\boxtimes\mathcal{O}_X)/M\boxtimes\mathcal{O}_X$（$j^*$ 只作用于 $M$），文本层 `j∗j∗M ⊠OX` 同此；初稿误写成 $j_*j^*(M\boxtimes\mathcal{O}_X)$，已按图改正（3 处）。
3. **p.209，(3.6.16.1)**、**p.210，(3.6.18.1)**（三个 $\operatorname{Hom}$）、**p.209，(3.6.17.1)**：按图重建，编号照录。
4. **p.211–212，(3.6.20.1)** $h(A)\to A^w_1$；**3.6.21** 命题的 $\operatorname{Sym}h(\omega)\xrightarrow{\sim}\omega^w$ 与积分泛函 $\int_{\gamma_n}$：按图。
5. **p.213–214，(3.7.3.1)** 两个伪张量函子（注意上标 $*$ 与 $ch$、下标 $\Delta$）、**(3.7.3.2)** $U^{\mathcal{S}}_{\mathcal{B}}:\mathcal{B}^*(X^{\mathcal{S}})\to\mathcal{B}^{ch}(X^{\mathcal{S}})$：按图。
6. **p.214–215，引理证明 (b)**：$\Phi^{ch}_n=(L^{\otimes_{ch}I}\otimes\mathcal{B}_I)_{\operatorname{Aut}I}$、$N=\sum_{\alpha\ne\beta\in I}K_{\alpha\beta}\otimes\mathcal{B}_I^{\alpha\beta}$、$K_{\alpha\beta}$ 为 $(L\otimes_*L)\otimes_{ch}L^{\otimes_{ch}(I\setminus\{\alpha,\beta\})}$ 在 $L^{\otimes_{ch}I}$ 中的像；$M_{X^J}=\bigoplus_{J\twoheadrightarrow I}\Delta^{(J/I)}_*(L^{\boxtimes I}\otimes H)$：按图。
7. **源文自身疑点（照译不改）**：
   - p.212 Remark 引 "property (iii) in 3.6.20"，但 3.6.20 中实际只列出性质 (i)(ii)；**照译 (iii)**，供统稿定夺。
   - 3.6.20 的 Remark (i)(ii) 与随后"性质 (i)(ii)"重号，原书如此，未改编号。
   - 文本层 `cosidered`（p.209）= considered，笔误，不影响译文。
8. **记号体例**：$\mathcal{B}$ 表 operad、$B$ 表其代数范畴；$\Sigma_n$ 表对称群（书用 $\Sigma$，非 $\mathfrak{S}$）；$X^{\mathcal{S}}$、$\mathcal{S}^{\circ}$ 用花体 $\mathcal{S}$；$\otimes_{ch}$ 保留下标 $ch$。

## 6. 图表

本块无交换图、无图表；无 `% DIAGRAM-MISSING`、无 `% DIAGRAM-CHECK`。

## 7. 自检结果

| 项目 | 结果 |
|---|---|
| `grep -c '\srcnum'` | **12**（= 源文 12 个编号段落；任务书 13 的解释见第 3 节） |
| 页标记 `% [p.NNN]` | **8**（p.208–p.215 各一） |
| 编号公式 `\tag` | **6**（3.6.16.1、3.6.17.1、3.6.18.1、3.6.20.1、3.7.3.1、3.7.3.2） |
| 脚注 | **7**（对应原书 46–52） |
| Markdown 围栏 ` ``` ` | 0 |
| 双反斜杠 `\\` | 0 |
| `\begin`/`\end` | 6 / 6（6 个 `equation*`） |
| 花括号 | 平衡（净差 0） |
| `$` | 成对 |
| 测试编译 | 用项目 `preamble.tex` 包 `_tmp_0308.tex` 编译：**0 error、0 Overfull**，6 页；抽查 p.1–p.6 版式，中文、公式、`\tag` 编号、脚注均正常；唯一警告为 3.6.21 前一句的 `Underfull \hbox (badness 1057)`，属正常断行，不影响版式 |
| 编号标题排版 | 3.6.16/3.6.18/3.6.19/3.6.20 的 run-in 标题用 `\srcnum{...}\textbf{...}` 与编号同行（若用 `\bdhead` 会被 `\par` 断成两行、并出现孤立编号，已改） |

## 8. 跳过内容

- p.208 页首属上一块（03-07）的 3.6.13 末段与 3.6.14 全部内容，本块未重复收录。
- 页末脚注 **44、45**（锚点在 3.6.13/3.6.14 的句子，属前块）未收录，避免与 03-07 重复；脚注 **53**（锚点在 3.7.6，属下一块 03-09）未收录。其余脚注 46–52 全部译出。
- 除上述外，本块正文无省略、无合并、无概括。

## 9. 待确认

1. 任务书"13 个编号段落"与源文 12 个的差异，已按"以源文为准"处理（见第 3 节），统稿时可回改任务书。
2. 脚注 44、45 归属：若 03-07 未收，需在本块前补；建议统稿时核对 03-07 末尾。
3. p.212 Remark 引用的 "3.6.20 性质 (iii)" 与 3.6.20 实际只列 (i)(ii) 不符——照录，待定是否加译注。
4. 3.7 节标题中的 `Lie*` 依体例作 `Lie$^*$`（与 02-06 节标题一致），正文中 "Lie* 代数" 保留星号不加数学模式。
