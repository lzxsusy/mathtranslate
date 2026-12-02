# cards-ch03 报告：第 3 章（原书 p.157–274）

- 范围：3.1–3.10；原文块 `03-01`…`03-17`；译文 `源码/chapters/03-*.tex` 只作行文参考（该目录正被校订，定义一律以英文原文块为准）。
- 产出：**16 张 concept + 8 张 statement**，写入 `资料卡/cards/concepts/`、`资料卡/cards/statements/`。
- 校验：24/24 可 `json.load`、UTF-8 无 BOM；`quote` 全部由构建脚本按行号从 chunk 逐字切片（非手抄），并断言 `quote in chunk_text`、`20 ≤ len ≤ 200`、全文唯一；仓库自带校验器 `工程文件/tools/check_cards.py` 全库输出 `cards=60 errs=0 warns=0`；`pages` 取原文块 `% ===== PDF page N (printed M) =====` 标记的印刷页 $M$，`pdf_pages = pages + 2`；`status="未复核"`、`rights="rewritten"`。

## concept 卡（16）

| id | 页 | 一句话 |
| --- | --- | --- |
| `SY02-81.concept.chiral-pseudo-tensor-structure` | 158 | 多重空间 $M(X^I)$ 上的复合张量结构 $P^{ch}_I=\operatorname{Hom}_{M(X^I)}(j_*j^*(\boxtimes L_i),\Delta_*N)$，使 $\mathcal{M}(X)^{ch}$ 成为 Abel 复合张量范畴；手征代数是其中的 Lie 代数，3.1–3.3 全部构造的载体。 |
| `SY02-81.concept.unital-chiral-algebra` | 165 | 带手征乘积 $\mu\in P^{ch}_2$ 与单位 $1_A:\omega_X\to A$（满足 $\mu(1_A,\mathrm{id})=\varepsilon_A$）的 $\mathrm{Lie}^{ch}$ 代数；等价于 $\mathcal{M}(X)^{ch}$ 中的交换代数，单位唯一、模范畴是增广伪张量范畴。 |
| `SY02-81.concept.chiral-module` | 166 | $A$-模 = 手征 Lie 模 + 手征 $A$-作用 $\mu_M$ 且 $1_A$ 作用为单位；$\mathcal{M}(X,A)$ 带增广伪张量结构，等价于 $A\oplus M$ 上使投影/嵌入为态射、$M^2$ 乘积为零的手征代数结构。 |
| `SY02-81.concept.ran-space` | 172 | $R(X)=\mathrm{Exp}(X)\setminus\{\varnothing\}$：$X$ 上有限非空点集的“所有位置”的空间，分层 $R(X)_n=\mathrm{Sym}^nX$ 去对角线；$X$ 线性连通时同伦平凡，是因子化代数的底空间。 |
| `SY02-81.concept.factorization-structure` | 175 | $R(X)$ 上 $\mathcal{O}$-模 $B$ 的因子化同构 $B_{[S_1]}\otimes B_{[S_2]}\xrightarrow{\sim}B_{[S_1\circ S_2]}$（$S_1,S_2$ 不交），满足结合/交换/单位公理；含幺者称因子化代数，$\mathrm{FA}(X)$ 是张量范畴、单位 $\mathcal{O}$。 |
| `SY02-81.concept.canonical-connection` | 179 | 因子化代数 $B$ 上唯一与因子化结构相容、使 $1_B$ 水平的左 $\mathcal{D}$-模结构（“典范联络”）；由 $1\boxtimes b-b\boxtimes1=(\partial_tb)\boxtimes1\cdot(t_2-t_1)$ 刻画，是 $B\rightsquigarrow B^{r}$ 的关键一步。 |
| `SY02-81.concept.ope` | 197 | 算子乘积展开：$I$-ope 空间 $O_I=\operatorname{Hom}(\boxtimes F_i,\tilde\Delta(I)_*G)$，二元 ope 是级数 $\sum(t_1-t_2)^i(f\circ_i f')$；复合一般不封闭，结合+交换+单位者称 ope 代数。 |
| `SY02-81.concept.associated-associative-algebra` | 202 | $A^{as}_x=\operatorname{End}(i_x^!=h)$：控制支撑在 $x$ 的全部手征 $A$-模的结合代数（$\mathcal{M}(X,A)_x\simeq A^{as}_x\text{-mod}$），是 Virasoro/仿射代数“真空模自同态”的手征版本。 |
| `SY02-81.concept.wick-algebra` | 206 | $A^w_x$：由正规序张量 $\bar T^w_xA$ 模去 $r(\bar a)=\bar a-\sigma_i\bar a-\mu_i\bar a$ 生成的理想，再添中心关系 $1_A\bar\nu=\operatorname{Res}_x\bar\nu$；编码顶点算子的正规序（Wick）规则，并有 $\delta:A^w_x\to A^{as}_x$。 |
| `SY02-81.concept.chiral-envelope` | 213 | 遗忘函子 $CA(X)\to\mathrm{Lie}^{*}(X)$ 的左伴随 $U$：由自由手征代数目去 $\mathcal{D}_X$-线性与括号关系得到，是“从 Lie$^{*}$ 代数到手征代数”的标准构造（顶点包络的手征版）。 |
| `SY02-81.concept.brst-homology` | 231 | BRST（半无限）复形 $C_{BRST}(L,A)=(A\otimes Cl,\ d_{A\otimes Cl}+d_{A,\alpha})$ 及其同调 $H^{BRST}_\bullet(L,M)$；$d=\chi(\mathrm{id}_L)$ 满足 $d^2=0$，是 W-代数量子 Drinfeld–Sokolov 约化的载体。 |
| `SY02-81.concept.chiral-differential-operator` | 241 | 手征微分算子代数（cdo）= 带交换滤过、$A_0=R$、$\operatorname{Sym}^\cdot\Theta_R\simeq\operatorname{gr}^\cdot A$ 的手征 $R^{Dif}$-代数；是“带联络的 $\mathcal{D}$-模”在 $\mathcal{D}_X$-概形世界的替身，一般只 étale 局部存在、无典范非扭者。 |
| `SY02-81.concept.chiral-extension` | 241 | 手征 Lie 代数胚 $(L,L^{\natural})$：扩张 $0\to B\to L^{\natural}\to L\to0$ 带与 Lie$^{*}$ 作用相容的手征 $R$-模结构，且对应的 $*$-运算 $=-\iota\tau\sigma$；其手征包络 $U(L)^{\natural}$ 给出 cdo 的 PBW 描述。 |
| `SY02-81.concept.theta-data` | 258 | 格手征代数的线性化数据 $(\kappa,\lambda,c)$：$\kappa$ 为 $\Gamma$ 上对称双线性型，$\lambda_\gamma$ 为 $X$ 上超线丛，$c_{\gamma_1,\gamma_2}:\lambda_{\gamma_1}\otimes\lambda_{\gamma_2}\sim\lambda_{\gamma_1+\gamma_2}\otimes\omega^{\otimes\kappa}$ 满足结合与扭交换 $(-1)^{\kappa}$。 |
| `SY02-81.concept.lattice-chiral-algebra` | 258 | 格手征代数 = jet 环面 $T^{\vee}_X$ 的 $F$-cotorsor（$F=F_X$ 为 $T^{\vee}_X$ 的函数环），即 $PHeis(X,\Gamma):=P(X,F)$ 的对象；非交换手征代数的主要例子，几何上来自局部 Picard 归纳概形。 |
| `SY02-81.concept.chiral-monoid` | 272 | $X$ 上的手征（因子化）幺半群 $(G,c)$：ind-代数空间 $G$ 带不交除子上的粘合 $c_{S_1,S_2}:G_{S_1}\times G_{S_2}\sim G_{S_1+S_2}$（结合、交换、与 (i) 相容）及条件 (a)–(c)；$\mathrm{CM}(X)$ 有有限投射极限。 |

## statement 卡（8）

| id | 页 | 一句话 |
| --- | --- | --- |
| `SY02-81.stmt.3.3.6` | 167 | $\beta_A:\mathcal{M}(X,A)\to\mathcal{M}(X,A^{Lie})$ 有左伴随 $\mathrm{Ind}_A$，并延拓为左伪张量伴随（$P^{ch}_{AI}(\{\mathrm{Ind}_A N_i\},M)\simeq P^{ch}_{A^{Lie}I}(\{N_i\},M)$）。 |
| `SY02-81.stmt.3.4.9` | 180 | 3.4 主定理：$\mathrm{FA}(X)\to CA(X)$，$B\mapsto B^{r}=\omega_X\otimes B_X$ 是范畴等价（几何定义 = 伪张量定义）。 |
| `SY02-81.stmt.3.5.10` | 198 | 双射 $P^{ch}_2(\{A,A\},A)\otimes\lambda_{\{1,2\}}\simeq O_2(\{A^{\ell},A^{\ell}\},A^{\ell})$ 把手征 Lie 括号集等同于交换结合 ope 代数乘积集，单位对应。 |
| `SY02-81.stmt.3.6.7` | 204 | $i_x^!=h:\mathcal{M}(X,A)_x\to A^{as}_x\text{-mod}$ 是范畴等价，逆函子 $i_{x*}$（Kashiwara 引理）。 |
| `SY02-81.stmt.3.7.1` | 213 | 3.7 主构造：遗忘函子 $CA(X)\to\mathrm{Lie}^{*}(X)$ 有左伴随 $U$（手征包络），由自由手征代数目关系显式给出。 |
| `SY02-81.stmt.3.7.14` | 221 | PBW 定理：$\operatorname{Sym}^\cdot(L/[L^{tor},L^{tor}])^{\ell}\xrightarrow{\sim}\operatorname{gr}^\cdot U(L)^{\ell}$；$L$ 平坦时即 $\operatorname{Sym}^\cdot L^{\ell}\xrightarrow{\sim}\operatorname{gr}^\cdot U(L)^{\ell}$。 |
| `SY02-81.stmt.3.8.10` | 231 | BRST 三性质：$[d,d]=0$（故 $d^2=0$）；$\ell:L^{\dagger}\to C_{BRST}(L,A)$ 是 DG Lie$^{*}$ 态射；$d$ 由 $ad_{\ell(-1)}=\ell(0)$ 唯一刻画（BRST 性质）。 |
| `SY02-81.stmt.3.10.4` | 259 | 3.10 结构定理：Picard groupoid 等价 $PHeis(X,\Gamma)\xrightarrow{\sim}P\theta(X,\Gamma)$，与 $\operatorname{Aut}(\Gamma)$-作用相容。 |

## 覆盖对照（任务指定概念 → 卡）

| 指定概念 | 卡 | 页 |
| --- | --- | --- |
| 手征运算 | `concept.chiral-pseudo-tensor-structure` | 158 |
| 手征代数 | `concept.unital-chiral-algebra`（另见既有 `concept.chiral-algebra`，p.5 概览） | 165 |
| 手征模 | `concept.chiral-module` | 166 |
| 因子化（因子化代数） | `concept.factorization-structure`（另见既有 `concept.factorization-algebra`，p.6） | 175 |
| OPE（算子乘积展开） | `concept.ope` | 197 |
| 从手征代数到结合代数 | `concept.associated-associative-algebra` + `concept.wick-algebra` | 202 / 206 |
| 从 Lie$^*$ 代数到手征代数 | `concept.chiral-envelope` | 213 |
| BRST（半无限）同调 | `concept.brst-homology` | 231 |
| 手征微分算子 | `concept.chiral-differential-operator` + `concept.chiral-extension` | 241 |
| 格手征代数 | `concept.lattice-chiral-algebra` + `concept.theta-data` | 258 |
| 手征幺半群 | `concept.chiral-monoid` | 272 |
| $\mathcal{D}_X$-模上的手征结构 | `concept.chiral-pseudo-tensor-structure` + `concept.canonical-connection` | 158 / 179 |
| 单位/结合结构 | `concept.unital-chiral-algebra`（单位唯一性、$\mu(1_A,\mathrm{id})=\varepsilon_A$、$B\mapsto B^{+}=B\oplus\omega_X$） | 165 |
| Goddard 唯一性 | **第 3 章未出现**（已全文 grep：无 Goddard） | — |
| Wakimoto 模 | **第 3 章未出现**（已全文 grep：无 Wakimoto） | — |

## 与既有卡的关系

- `chiral-algebra`（p.5）、`factorization-algebra`（p.6）、`chiral-homology`（p.7）是第 0 章导言层面的**概览卡**，未改动；本批新增的是第 3 章的**正式定义卡**，id 各不相同（`unital-chiral-algebra`/`factorization-structure`/`brst-homology`），`depends_on` 指向它们而非替换它们。
- `lie-star-algebra`（p.96）、`tate-extension`（p.120）、`picard-groupoid`（p.101）、`horizontal-section-space`（p.90）等 ch02 卡被 3.7/3.8/3.10 的新卡依赖，方向为“新卡 → 旧卡”，未改动旧卡。
- 全库 `depends_on` 均可解析（`check_cards.py` 0 warn）。

## 选卡说明与未做候选

- 3.4 主定理（3.4.9）与 3.3 归纳函子（3.3.6）各自成卡；3.4 的证明核心 Chevalley–Cousin 复形只写进 `proof_skeleton`，未单独立卡（与 `factorization-structure` 的“未做候选”一致）。
- 3.9 节按“对象（cdo）/构造（手征 $B$-扩张）/定理（PBW）”三分：`chiral-differential-operator`、`chiral-extension` 两卡；3.9.11 的 PBW 定理并入后者 `theorems`。
- 未做候选（按优先级）：3.3.8 中心模引理与 3.3.9 $R$-中心等价、3.4.7 典范联络的完整命题（已并入 `canonical-connection`）、3.4.14 自由手征代数、3.5.7 ope 复合的精确序列、3.6.11 的 $\bar T^w_xA$ 分次结构、3.7.12 Hopf 手征代数与 3.7.25 Sugawara 构造、3.8.5–3.8.6 手征 Weyl/Clifford 代数与 Tate 扩张的实现、3.8.16 W-代数量子 Drinfeld–Sokolov 约化、3.9.15 cdo 的 $\Theta$ 扩张刻画、3.10.14 支撑在 $x$ 的 $A_\theta$-模范畴 $\simeq T(K_x)^\theta$-模范畴。

## 存疑

1. `stmt.3.3.6` 引文 72 字符、`stmt.3.6.7` 89 字符，均起句在句中（原文跨行断句），定位唯一但可读性稍弱；已尽量取“编号 + 主句”的整行。
2. `concept.chiral-monoid` 引文含原文行内断字 `Chi-\nral monoid`，按逐字规则保留原样。
3. 记号：书中用 $\flat/\natural$ 上标（$L^{\flat}$、$L^{\natural}$、$G^{\flat}$），卡中统一写作 `L^{\natural}`、`G^{\natural}` 以贴合 Unicode 排版，未改 ch02 既有卡的 `\flat` 写法；如需统一，建议全库一次性替换。
4. `stmt.3.4.9` 的印刷页按引文所在页取 **180**（`03-04` 行 107，页标记 `printed 180`），与某些二手提纲标注的 179 略有出入；引文本身在该页，故以原文块为准。
