# 块报告 · 03-06

## 1. 基本信息

- 底本：`C:\Users\admin\Downloads\bd_src\chunks_v2\03-06.txt`（636 行，23 162 字节）
- 原书印刷页：**p.194–p.201**（PDF 196–203），页标记 8 个
- 块首：`3.4.24. Let MX be a DX-module, MXI the DXI-module defined by (3.4.23.1).`（编号段落，续块，故直接 `\srcnum{3.4.24.}`；节 3.4 的 `\section{因子化}` 已在前块给出）
- 块尾：`The construction of the global Wick algebra has to do with this question.`
- 节标题（本块新增 2 个）：`\section{算子乘积展开}`（§3.5 Operator product expansions）、`\section{从手征代数到结合代数}`（§3.6 From chiral algebras to associative algebras）
- 交付：`源码/chapters/03-06.tex`（231 行，27 378 字节）
- 中文字数（汉字计）：**3081**

## 2. 编号段落清单（共 16 个）

| 编号 | 页码 | 内容 |
|---|---|---|
| 3.4.24. | p.194 | $M_X$、$M^\ell_{X^I}$（(3.4.23.1)）、$D_X$-概形 $Y:=\mathbb{V}(M^\ell_X):=\operatorname{Spec}\operatorname{Sym}(M^\ell_X)$、多重 jet $D_{X^I}$-概形 $Y_{X^I}$；**命题**：$Y_{X^I}=\mathbb{V}(M^\ell_{X^I})$，典范同构 $Y_{X^I}\times_{X^I}U^{(I)}\xrightarrow{\sim}(Y_X)^I\times_{X^I}U^{(I)}\xrightarrow{\sim}\mathbb{V}(M^\ell_{X^I})\times_{X^I}U^{(I)}$ 在对角除子之补上唯一延拓；**证明**：$R$-点＝$(x_i)\in X(R)^I$ 加 $R\otimes D_X$-线性态射 $R\otimes M^\ell_X\to\varprojlim\mathcal{O}_{X\otimes R}/\mathcal{O}_{X\otimes R}(-nD_x)$；$L_x:=(j_x)_*j_x^*(\omega_X\otimes R)/(\omega_X\otimes R)$；$(p_R)_\cdot$ 为层论直接像；等价于 $R$-态射 $P_x\to R$，(3.4.24.1) $P_x=(p_R)_\cdot(\omega_X\otimes_{D_X}N^\ell_x)$、$N^\ell_x:=j_{x*}j_x^*(M^\ell_X\otimes R)/(M^\ell_X\otimes R)$；再由 (3.4.23.2) 比较得 $M^\ell_x=P_x$ |
| 3.5.1. | p.195 | $D_P$-层（$P_{\mathrm{\acute et}}$ 上任意左 $D$-模层）、范畴 $\overline{\mathcal{M}}^\ell(P)\supset\mathcal{M}^\ell(P)$、$\mathcal{O}_P$-张量积、闭嵌入 $i:Z\hookrightarrow P$ 与理想 $\mathfrak{J}$、$i^*F:=i_\cdot(F/\mathfrak{J}F)$ |
| 3.5.2. | p.195 | **引理** (i) $i^*$ 的右伴随 $\hat i_*$ 正合全忠实，把 $\overline{\mathcal{M}}^\ell(Z)$ 等同于满足 $F=\varprojlim F/\mathfrak{J}^nF$ 的 $D_P$-层；(ii) $i_*G:=(i_*\omega_Z)^\ell\otimes\hat i_*G$ 正合全忠实、为 $i^*$ 的右逆，像＝局部截面被 $\mathfrak{J}$ 的某幂零化者；(iii) $i_*(N^\ell)=(i_*N)^\ell$；**证明概要**：$\Gamma(U,\hat i_*G)=\operatorname{Hom}(i^*D_U,G_U)$、Kashiwara 引理；脚注 32：$(i_*\omega_Z)^\ell\in\mathcal{M}^\ell(P)$；**注**：$i^*$ 与张量积交换、$\hat i_*$ 为伪张量函子、$\hat i_*A$ 与 $i_*N$ |
| 3.5.3. | p.195 | 除子 $Z$、$j:U:=P\setminus Z\hookrightarrow P$；(3.5.3.1) $\tilde i_*G:=(\hat i_*G)\otimes j_*\mathcal{O}_U$；(3.5.3.2) 正合列 $0\to\hat i_*G\to\tilde i_*G\to i_*G\to0$；注：$\cdot\otimes j_*\mathcal{O}_U$ 是张量函子，故 $\tilde i_*$ 为伪张量函子 |
| 3.5.4. | p.195–196 | **引理** (i) $\tilde i_*G\to i_*G$ 是"作为 $j_*\mathcal{O}_U$-模的 $D_P$-层"到 $i_*G$ 的泛态射（$\mathcal{O}_P$-模亦然）；(ii) (3.5.4.1) $\operatorname{Hom}(F,\tilde i_*G)\xleftarrow{\sim}\operatorname{Hom}(F\otimes j_*\mathcal{O}_U,\tilde i_*G)\xrightarrow{\sim}\operatorname{Hom}(F\otimes j_*\mathcal{O}_U,i_*G)$；**证明**：Tate 模构造 $\tilde\alpha(f)=\varprojlim q^n\alpha(q^{-n}f)$；(3.5.4.2) 两个 $\varinjlim$ 的典范同构（p.196），$F_\xi$ 的刻画与逆映射 $\phi_\xi:=\phi^{-1}(\hat i_*G)$ 的限制；$F,G$ 拟凝聚时可取 $F_\xi$ 拟凝聚 |
| 3.5.5. | p.196 | $X$ 为曲线；$\hat\Delta^{(I)}_*G:=\Delta^{(I)}_*G$；(3.5.5.1) $\tilde\Delta^{(I)}_*G:=(\hat\Delta^{(I)}_*G)\otimes j^{(I)}_*\mathcal{O}_{U^{(I)}}$，$\hat\Delta^{(I)}_*G\hookrightarrow\tilde\Delta^{(I)}_*G$；显式描述 $\Delta^{(I)\cdot}\mathrm{pr}^*_0G=G$、$\hat\Delta^{(I)}_*G=\varprojlim\mathrm{pr}^*_0G/\mathfrak{J}_\Delta^n\mathrm{pr}^*_0G=\varprojlim\mathcal{O}_{X^I}/\mathfrak{J}_\Delta^n\otimes_{\mathcal{O}_X}G$；**例**：$I=\{1,2\}$ 时 $\hat\Delta^{(I)}_*G=G_1[\![t_1-t_2]\!]$、$\tilde\Delta^{(I)}_*G=G_1(\!(t_1-t_2)\!)$；一般 $S\in Q(I)$：(3.5.5.2) $\tilde\Delta^{(I/S)}_*F$；区间 $\mathcal{J}$：(3.5.5.3) $\tilde\Delta^{(\mathcal{J})}_*G$、$\mathcal{J}'\subset\mathcal{J}$ 的包含；**例**：$\tilde\Delta^{(\{I\})}_*G=\tilde\Delta^{(I)}_*G$ 与 $\tilde\Delta^{(\mathcal{J})}_*G=G_i(\!(t_1-t_2)\!)\cdots(\!(t_{n-1}-t_n)\!)$ |
| 3.5.6. | p.196–197 | 极大区间 $\mathcal{J}$（$|I_a|=a+1$）、投影 $\pi_{\mathcal{J}}:\tilde\Delta^{(\mathcal{J})}_*G\to\Delta^{(\mathcal{J})}_*G$（各 $\Delta^{(I/I_k)}_*\tilde\Delta^{(I_{\le k})}_*G\to\Delta^{(I/I_{k-1})}_*\tilde\Delta^{(I_{\le k-1})}_*G$ 的复合）、非平凡子模非平凡投影；$\operatorname{Hom}\xleftarrow{\sim}\operatorname{Hom}\hookrightarrow\operatorname{Hom}(\cdot,\Delta^{(\mathcal{J})}_*G)$；(3.5.6.1) $\operatorname{Hom}(\boxtimes L^\ell_i,\tilde\Delta^{(I)}_*M)\hookrightarrow P^{ch}_I(\{L_i\},M)\otimes\lambda_I$ |
| 3.5.7. | p.197 | Cousin 复形 $C(\omega)_{X^I}$ 张量 $(\hat\Delta^{(I)}_*G)\omega_{X^I}^{-1}[-|I|]$；$C_I(G)^m:=\bigoplus_{T\in Q(I,|I|-m)}\Delta^{(I/T)}_*\tilde\Delta^{(T)}_*G$，$C_I(G)^0=\tilde\Delta^{(I)}_*G$，为 $\hat\Delta^{(I)}_*G$ 的消解；**引理**：$N$ 为 $j^{(I)}_*\mathcal{O}_{U^{(I)}}$-模时 $0\to\operatorname{Hom}(N,C_I^0)\to\operatorname{Hom}(N,C_I^1)\to\operatorname{Hom}(N,C_I^2)$ 正合；**证明**：化到 $q=0$ 的局部情形，用 $\tilde\Delta^{(I)}_*G=\varprojlim\tilde\Delta^{(I)}_*G/q^n\hat\Delta^{(I)}_*G$ 与逐 $n$ 的正合列 |
| 3.5.8. | p.197–198 | (3.5.8.1) $O_I(\{F_i\},G):=\operatorname{Hom}(\boxtimes F_i,\tilde\Delta^{(I)}_*G)=\operatorname{Hom}((\boxtimes F_i)\otimes j^{(I)}_*\mathcal{O}_{U^{(I)}},\tilde\Delta^{(I)}_*G)$；$I$-ope 空间、étale 局部性；二元 ope 的级数写法 $\sum(t_1-t_2)^i(f\circ_i f')_2$；ope 不是 1.1 的运算；(3.5.8.2) 复合映射 $O_I\otimes(\bigotimes_I O_{J_i})\to\operatorname{Hom}(\boxtimes E_j,\tilde\Delta^{(\{I,J\})}_*G)$ 及两步复合的显式写法；"复合得很好"；(3.5.8.3) $\operatorname{Hom}(\otimes F_i,G)\subset O_I(\{F_i\},G)$ 及左端 ope 的复合与 $\mathcal{M}(X)^{!}$ 一致；$K\twoheadrightarrow J$ 的结合性：双重复合 $(\gamma(\delta_i))(\varepsilon_j)$、$\gamma(\delta_i(\varepsilon_j))$ 分别定义为两串复合（p.198），结合性即二者重合 |
| 3.5.9. | p.198 | 二元 ope $\circ\in O_2(\{G,G\},G)$、$a\boxtimes b\mapsto a\circ b\in\tilde\Delta_*G$；结合（两复合很好且 $\in O_3$ 相同）、交换（被坐标换位固定）、ope 代数乘积、ope 代数；单位＝水平截面 $1\in G$，$a\circ1,1\circ a\in\hat\Delta_*G\subset\tilde\Delta_*G$ 且模 $I_\Delta\hat\Delta_*G$ 等于 $a$；单位唯一；**注** (i) $\circ\in\operatorname{Hom}(G\otimes G,G)$ 时与 $\mathcal{M}(X)^{!}$ 的通常概念一致；(ii) 结合交换时 $\circ_3:=\circ(\{\circ,id_G\})$ 被 $S_3$ 固定 |
| 3.5.10. | p.198–199 | (3.5.10.1) $P^{ch}_2(\{A,A\},A)\otimes\lambda_{\{1,2\}}\xrightarrow{\sim}O_2(\{A^\ell,A^\ell\},A^\ell)$，$\mu\mapsto\circ_\mu$；**定理**：双射＝手征李括号↔交换且结合的 ope 代数乘积，单位对应；**证明**：$R:=j^{(I)}_*j^{(I)*}(A^{\ell\boxtimes I})$、$S\in Q(I,|I|-1)$ 的同构、3.5.7 正合列（$d^0,d^1$）；p.199：$I=\{1,2,3\}$、第三项 $=P^{ch}_3\otimes\lambda_{\{1,2,3\}}$、$\bar\circ_S$、$\bar\circ_3:=\sum\bar\circ_S$、$d^1(\circ(\circ,id))=\mu(\mu,id_A)$、$d^1(\bar\circ_3)$ 为 Jacobi 各项之和、$\circ$ 结合$\iff\bar\circ_3\in\operatorname{Im}d^0$ |
| 3.5.11. | p.199 | 因子化代数观点：$\circ_A:=\circ_{\mu_A}$ 是 $A^\ell_{X\times X}$ 的粘合数据；$a\circ_A b$＝$a\boxtimes b$ 限制到对角线的去心形式邻域；与张量积相容（3.4.15），$\otimes(\tilde\Delta_*A^\ell_\alpha)\to\tilde\Delta_*(\otimes A^\ell_\alpha)$ 把 $\otimes\circ_{A_\alpha}$ 送到 $\circ_{\otimes A_\alpha}$ |
| 3.5.12. | p.199–200 | **引理**：交换结合 ope 代数 $(A^\ell,\circ)$ 有典范 $I$ 重 ope 乘积 $\circ_I\in O_I(\{A^\ell\},A^\ell)$，由 (i) $|I|=1,2$ 与 (ii) $(\circ_I,\{\circ_{J_i}\})$ 复合得好且等于 $\circ_J$ 唯一确定；**证明**：对 $n>3$ 归纳，$\bar\circ_S:=\circ_S(\circ_{\{a,b\}},id_{A^\ell_i})_{i\ne a,b}\in\operatorname{Hom}(A^{\ell\boxtimes I},\tilde\Delta^{(I,S)}A^\ell)$、$\bar\circ_I:=\sum\bar\circ_S$、$d^1(\bar\circ_I)=0$、$\bar\circ_I=d^0(\circ_I)$；**注**：$\circ_I$ 即复合 $A^{\ell\boxtimes I}\to j^{(I)}_*j^{(I)*}A^{\ell\boxtimes I}\xrightarrow{\sim}j^{(I)}_*j^{(I)*}A^\ell_{X^I}\to\tilde\Delta^{(I)}_*A^\ell$ |
| 3.5.13. | p.199–200 | ope 语言重述 3.3：Lie* 括号 $[\ ]_\mu:A\boxtimes A\to\Delta_*A$＝$A^\ell\boxtimes A^\ell\xrightarrow{\circ}\tilde\Delta_*A^\ell\to\Delta_*A^\ell$ 张量 $id_{\omega_{X^2}}$；$[\ ]_\mu$ 是 $\circ$ 的奇异部分；交换$\iff\circ$ 取值于 $\hat\Delta_*A^\ell$，即 $\circ\in\operatorname{Hom}(A^{\ell\otimes2},A^\ell)$（3.5.8.3）；3.5.9 注 (i) 复证 (3.3.2.1)、(3.3.3.1) |
| 3.5.14. | p.200 | $G$-模＝$D_X$-层 $N$ 加 ope 配对 $\circ_N\in O_2(\{G,N\},N)$，两复合很好且 $\in O_3(\{G,G,N\},N)$ 相同；含幺 $G$-模；$A$-模 $M$ 的手征作用 $\mu_M\in P^{ch}_2(\{A,M\},M)$、相应 $\circ_M\in O_2(\{A^\ell,M^\ell\},M^\ell)$，$(A,\mu)$-模↔拟凝聚 $(A^\ell,\circ)$-模（3.5.10、3.3.5(i)）；局部坐标写法 $A^\ell\boxtimes M\to M_2(\!(t_1-t_2)\!)$、$\sum(t_1-t_2)^i(a\circ_i m)_2$、顶点算子 $m\mapsto a\circ_M m$ |
| 3.5.15. | p.200 | $(\mathfrak{g},K)$-模情形：$O_I(\{M_i\},N):=\operatorname{Hom}_{G_I}(\otimes M_i,\tilde\Delta^{(I)}_*N)$，$\tilde\Delta^{(I)}_*N:=\tilde F^{(I)}\otimes_{F^{(I)}}\hat\Delta^{(I)}_*N$；本节结果对 $(\mathfrak{g},K)$-模成立；$\mathfrak{g}=k$ 时＝顶点代数（[B1]、[K] 1.3）；$G=\operatorname{Aut}k[[t]]$（2.9.9）时＝拟共形顶点代数（[FBZ] 5.2.4）；函子把 ope 代数变为 ope 代数（同 3.3.14）；拟共形顶点代数在任意曲线上定义泛手征代数（[FBZ] 18.3.3） |

无编号但已译出的段落：`Proposition.`（3.4.24）、`Proof.`（3.4.24、3.5.4、3.5.7、3.5.10、3.5.12）、`Sketch of a proof.`（3.5.2）、`Lemma.`（3.5.2、3.5.4、3.5.7、3.5.12）、`Theorem.`（3.5.10）、`Remark(s).`（3.5.2、3.5.3、3.5.4.2、3.5.8、3.5.9、3.5.12）、`Example(s).`（3.5.5 两处）、脚注 32。

## 3. 编号段落数核对（任务书 vs 源文）

任务书标"编号段落 16 个，首 3.4.24.，末 3.5.15."。源文逐字核对：**确为 16 个**，即 3.4.24.（源文第 2 行）、3.5.1.（93）、3.5.2.（99）、3.5.3.（120）、3.5.4.（130）、3.5.5.（167）、3.5.6.（243）、3.5.7.（286）、3.5.8.（320）、3.5.9.（416）、3.5.10.（429）、3.5.11.（504）、3.5.12.（516）、3.5.13.（549）、3.5.14.（561）、3.5.15.（575）。`\srcnum` 数 = 16，三者一致。

**关于"行首误计"**：本块确有一处会误导计数——p.201（PDF 203）页首的源文行 `3.6.13–3.6.14. We describe arbitrary A-modules as modules over a sheaf of topolog-`。它其实是从 p.200 末句 `The situation when x varies is considered in 3.6.13–3.6.14.` 被版面折行拆出的续行，并非编号段落；若按"行首以 `3.x.y.` 开头"机械计数会多得 1 个（17）。本块按源文三节实际 run-in 编号段落计为 **16**，与任务书吻合。另：p.203 页面上 `3.6.1. A digression on ⊗` 起的文字属下一块（03-07），本块不译、不计。

## 4. 新术语（术语表未收或需补注，建议入库）

| english | 建议中译 | 依据 |
|---|---|---|
| operator product expansion (ope) | 算子乘积展开（ope 保留不译） | 原书本节定义，术语表 ope 未收 |
| ope algebra / ope algebra product | ope 代数 / ope 代数乘积 | 同上 |
| ope pairing | ope 配对 | 3.5.14 |
| binary ope | 二元 ope | 3.5.8、3.5.9 |
| $I$-fold ope product | $I$ 重 ope 乘积 | 3.5.12 |
| compose nicely | 复合得很好 | 原书斜体定义性用语 |
| $D$-sheaf | $D$-层 | 原书 "D-sheaves" |
| multijet $D_X$-scheme | 多重 jet $D_X$-概形 | 沿用 03-05 |
| diagonal divisor | 对角除子 | 沿用 03-05 |
| pseudo-tensor functor | 伪张量函子 | 沿用 2.x 块 |
| Cousin complex | Cousin 复形 | Cousin 保留 |
| Tate module construction | Tate 模构造 | Tate 保留 |
| glueing datum | 粘合数据 | 沿用 3.4 块 |
| singular part | 奇异部分 | 3.5.13 |
| iterated product | 迭代乘积 | 3.5.10 证明 |
| transposition of coordinates | 坐标换位 | 3.5.9 |
| Lie* bracket | Lie* 括号 | 术语表 Lie* algebra |
| horizontal section | 水平截面 | 沿用 03-05 |
| topological vector space / topology | 拓扑向量空间 / 拓扑 | §3.6 |
| monoidal $k$-category | 幺半 $k$-范畴 | 范畴论标准译名 |
| topological associative algebra | 拓扑结合代数 | §3.6 |
| normally ordered tensor product | 正规序张量积 | $\vec\otimes$ |
| normally ordered product | 正规序乘积 | §3.6 |
| observables (algebra of) | 可观测量（代数） | §3.6 |
| Wick algebra | Wick 代数 | Wick 保留 |
| filtered algebra | 滤过的代数 | §3.6 |
| rules of thumb | 经验法则 | §3.6 |
| quasi-conformal vertex algebra | 拟共形顶点代数 | quasi-conformal 的常规译法 |
| universal chiral algebra | 泛手征代数 | §3.5.15 |
| formal punctured disc | 形式去心圆盘 | 术语表 punctured disc |
| punctured formal neighbourhood | 去心形式邻域 | 3.5.11 |

## 5. 公式与源文不一致处（均已回看页面图 p196–p203，必要时放大）

1. **p.194 块首**：文本层 `MXI the DXI-module` 丢了上标 ℓ；页面图 p196 作 $M^\ell_{X^I}$（$D_{X^I}$-模）。又 $Y_{X^I}$ 的下标一律是 $X^I$ 而非 $X_I$（图 p196 放大确认：$Y_{X^I}\times_{X^I}U^{(I)}\xrightarrow{\sim}(Y_X)^I\times_{X^I}U^{(I)}$，右端是 $(Y_X)^I$ 不是 $(Y_X)_I$）。
2. **p.194 直接像记号**：文本层把层论直接像与 $D$-模直接像都压成 `p∗`/`p·`/`i·`。按图（p196/p197）区分：层论直接像 $(p_R)_\cdot$、$p_\cdot$、$i_\cdot$；$D$-模直接像 $i_*$、$p_*$、$\Delta^{(I)}_*$、$\hat\Delta^{(I)}_*$。
3. **p.195 三个 $i$ 变体**：文本层 `i∗`/`iˆ∗`/`i˜∗` 易混；图 p197 确认为 $i^*$（拉回）、$\hat i_*$（(i) 的右伴随）、$\tilde i_*$（(3.5.3.1) 的 Tate 型中间函子），另有不加帽的 $i_*$（(ii) 定义、(iii) 与 2.1.3 一致）。脚注 32 内容照录：`Here $(i_*\omega_Z)^\ell\in\mathcal{M}^\ell(P)$; see 2.1.1 and 2.1.3.`
4. **(3.5.4.2) 的两个 $\lim$**：文本层均作 `lim`。p198.png 放大后确认**两处都是 $\varinjlim$**（下方箭头朝右），故译文件作 `\varinjlim`×2。对照：3.5.7 证明中的 $\tilde\Delta^{(I)}_*G=\varprojlim\tilde\Delta^{(I)}_*G/q^n\hat\Delta^{(I)}_*G$ 经 p199.png 放大确认箭头朝左，作 `\varprojlim`；3.5.5 的两处 $\varprojlim$ 同。
5. **p.196 (3.5.5)**：文本层 `∆(I)∗G := ∆(I)·G`；图 p198 作 $\hat\Delta^{(I)}_*G:=\Delta^{(I)}_*G$（左端有帽、右端下标为 $*$）。同段的 $\Delta^{(I)\cdot}\mathrm{pr}^*_0G=G$ 上标是**中心点**（图放大可见），非 $*$。
6. **p.197 (3.5.6.1)**：文本层作 `Hom(⊠Lℓi, ∆(I)∗M)`；把 p199.png 该行放大后，$\Delta$ 上方有波浪号，作 $\tilde\Delta^{(I)}_*M$（与 (3.5.8.1) 的定义式一致，同一映射的另一写法）。$L^\ell_i$ 的下标为 $i$（连写，无逗号）。
7. **p.199 3.5.9 单位定义**：此处理想作罗马体 $I_\Delta$，与全章其余地方的 $\mathfrak{J}$ / $\mathfrak{J}_\Delta$ 不统一；p200.png 确认原书即作 $I_\Delta$，**照录**，未统一。
8. **p.199 3.5.12 证明**：$\bar\circ_S$ 与 $\bar\circ_I$ 取值于 $\operatorname{Hom}(A^{\ell\boxtimes I},\tilde\Delta^{(I,S)}A^\ell)$，此处的 $\tilde\Delta^{(I,S)}$ **无 $*$ 下标**（p201.png 确认），照录；同段前后其它 $\tilde\Delta$ 均带 $*$。
9. **p.198 3.5.5 例**：$\tilde\Delta^{(I)}_*G=G_i(\!(t_1-t_2)\!)\cdots(\!(t_{n-1}-t_n)\!)$，取 $G_i$（$i$ 为 $[1,n]$ 中任一元素），非 $G_1$；图 p198 确认。
10. **p.196 例**：$\hat\Delta^{(I)}_*G=G_1[\![t_1-t_2]\!]=G_2[\![t_1-t_2]\!]$ 用 $\backslash[\![ \!]$ 双括号，文本层的 `[[` 易被误读为下标；按图排为 `[\![ \!]`、`(\! \!)`。
11. **p.200 3.5.14**：$A^\ell\boxtimes M\to M_2(\!(t_1-t_2)\!)$、$\sum(t_1-t_2)^i(a\circ_i m)_2$——文本层把双括号与下标 2 拆散，按图 p202 重建。
12. **p.200 3.5.15**：$\tilde\Delta^{(I)}_*N:=\tilde F^{(I)}\otimes_{F^{(I)}}\hat\Delta^{(I)}_*N$（文本层 `F˜(I) ⊗ F(I) ∆ˆ(I) ∗ N`）；$G=\operatorname{Aut}k[[t]]$ 照录。
13. **p.200 §3.6**："正规序"张量积文本层只显示 `⊗` 加箭头，按图作 $\vec\otimes$；$A^{as}_x$、$A^w_x$ 的上标为 $as$、$w$。
14. **3.5.8 复合式的排版**：原书 (3.5.8.2) 后的两步复合是一行长公式折行；因体例禁止 `\\`（双反斜杠），本块拆成两个 `\[...\]`，箭头与项序不变。

## 6. 图表

本块无交换图、无图表；无 `% DIAGRAM-MISSING`、无 `% DIAGRAM-CHECK`。

## 7. 自检结果

| 项目 | 结果 |
|---|---|
| `grep -c '\srcnum'` | **16**（= 源文 16 个编号段落） |
| 页标记 `% [p.NNN]` | **8**（p.194–p.201） |
| Markdown 围栏 | 0 |
| `\begin`/`\end` | 13 / 13（13 个 `equation*`） |
| 编号公式 `\tag` | 13（3.4.24.1、3.5.3.1–2、3.5.4.1–2、3.5.5.1–3、3.5.6.1、3.5.8.1–3、3.5.10.1） |
| 脚注 | 1（对应原书 32） |
| 花括号 | 596 / 596 平衡 |
| `$` | 908，成对 |
| 双反斜杠 `\\` | 0（无 `\\` 换行、无 `split`） |
| 禁用命令（`\newcommand/\label/\ref/\cite/\usepackage/\documentclass`） | 0 |
| 英文整段残留 | 无（仅保留 ope、jet、Tate、Cousin、Wick、étale、Kashiwara、Lie*、Hom、Spec、Sym 等术语与符号） |
| 测试编译 | wrapper（`\input{preamble}`＋`\input{chapters/03-06}`）xelatex 编译：**0 error**，6 页；仅 1 处 `Overfull \hbox 8.3pt`（3.5.14 段内行内公式处，CJK 断行所致）；抽查第 1、3、5、6 页版式，中文与公式正常，长公式在版心内；编译产物已删 |

## 8. 跳过内容

- 无跳过。p.194–p.201 正文、脚注 32 全部译出，不省略、不合并、不概括。p.203 页面上 3.6.1 起的文字属下一块（03-07），按块边界未收录。

## 9. 待确认

1. 3.5.9 单位定义中 $I_\Delta$ 与全章 $\mathfrak{J}_\Delta$ 记号不统一——照原书，供统稿时决定是否统一。
2. 3.5.12 证明中 $\tilde\Delta^{(I,S)}$ 缺 $*$ 下标——照原书。
3. 3.5.8 的 (3.5.8.2) 复合式、3.5.10 证明中的正合列，原书均分两行排版；本块按"禁止双反斜杠"拆为两个 `\[...\]`，若统稿要求完全照原书折行可再调。
4. §3.5 标题按任务书作"算子乘积展开"，未加"（OPE）"（原书标题 `Operator product expansions` 亦无括号注）；若全书统一要求带缩写，可改 `\section{算子乘积展开（OPE）}`。
