# 03-02 块报告

## 一、块信息

| 项目 | 内容 |
| --- | --- |
| 块号 | 03-02 |
| 章 / 节 | 第 3 章《局部理论：手征基础》/ §3.3「手征代数与手征模」 |
| 原书印刷页 | p.164 – p.172（共 9 页） |
| 对应 PDF 页 | p166 – p174（PDF 页 = 印刷页 + 2） |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\03-02.txt`（406 行，9 个页段） |
| 页面图 | `C:\Users\admin\Downloads\bd_src\pages\p166.png` – `p174.png` |
| 块首 | `3.3. Chiral algebras and modules`（节标题，其后为引言 `In this section we study ...`） |
| 块尾 | `... a chiral algebra in the category of universal D-modules on curves; see 2.9.9.` |
| 块性质 | 节首块，故块首写 `\section{手征代数与手征模}`；§3.4「因子化」属 03-03 块，不在本块内 |

## 二、交付文件

- 译文：`源码\chapters\03-02.tex`（212 行，26 673 字节）
- 本报告：`工程文件\block-reports\03-02-report.md`

## 三、编号段落清单（14 段）

| 编号 | 内容摘要 |
| --- | --- |
| 3.3.1. | 对 $k$-operad $\mathcal B$，$X$ 上的 $\mathcal B^{ch}$ 代数是伪张量范畴 $\mathcal M(X)^{ch}$ 中的 $\mathcal B$-代数；范畴 $\mathfrak B(\mathcal M(X)^{ch})$ 记作 $\mathcal B^{ch}(X)$；$3.2$ 的典范伪张量函子 $\alpha,\beta$ 给出 $\mathcal B$-代数范畴间的函子 (3.3.1.1)；主要对象是 $\mathrm{Lie}^{ch}$ 代数，由 1.1.10 得 $\mathrm{Lie}(\mathcal M(X)^{!}\otimes\mathrm{Lie})=\mathrm{Com}^{!}(X):=\mathrm{Com}(\mathcal M(X)^{!})$，于是 (3.3.1.2)；$\beta^{\mathrm{Lie}}$ 忠实、$\alpha^{\mathrm{Lie}}$ 全忠实 |
| 3.3.2. | $\mathrm{Lie}^{ch}$ 代数 $A$：$\mu=\mu_A\in P^{ch}_2(\{A,A\},A)$ 为交换子、$[\ ]=[\ ]_A\in P^{*}_2(\{A,A\},A)$ 为 $*$-Lie 括号 $\beta(\mu)$；称 $\mu$ 为手征乘积；Lie 代数层 $h(A):=h(\beta^{\mathrm{Lie}}(A))$ 通过 $\mu_A$ 的导子作用；交换性 $[\ ]_A=0$；$\mathrm{Lie}^{ch}_{com}(X)$ 与 (3.3.2.1) |
| 3.3.3. | 单位 $1=1_A:\omega_X\to A$，$\mu_A(1,\mathrm{id}_A)\in P^{ch}_2(\{\omega_X,A\},A)$ 为单位运算 $\varepsilon_A$；含幺 $\mathrm{Lie}^{ch}$ 代数 = 手征代数，$\mathcal{CA}(X)\subset\mathrm{Lie}^{ch}(X)$ 为保单位态射的子范畴，$\mathrm{Lie}^{ch}(X)$ 亦记 $\mathcal{CA}_{nu}(X)$；“添加单位”函子 $B\mapsto B^{+}:=B\oplus\omega_X$；理想、商、层性；$A^{Lie}:=\beta^{\mathrm{Lie}}(A)$；$L$-作用；$\mathcal{CA}(X)_{com}$；(3.3.3.1) $\operatorname{Comu}_{\mathcal D}(X)=\operatorname{Comu}^{!}(X)\xrightarrow{\sim}\mathcal{CA}(X)^{com}$；极大交换商；练习（生成元两两交换则交换） |
| 3.3.4. | $A$-模 = 含幺 $A$-模：$\mu_M(1_A,\mathrm{id}_M)\in P^{ch}_2(\{\omega_X,M\},M)$ 为单位运算 $\varepsilon_M$；非含幺（手征）$A$-模；$A^{+}$-模；增广伪张量结构 $\mathcal M(X,A)^{ch}$、子空间 $P^{ch}_{AI}(\{M_i\},N)\subset P^{ch}_I(\{M_i\},N)$、增广函子 $M\mapsto h^{A}(M):=h(M)^{h(A)}$；练习（存在 $n=n(a,m,i)$ 使 $\mu_N(\mathrm{id}_A,\varphi)(fa\boxtimes m)=\varphi(\mu_{M_i},\{\mathrm{id}_{M_{i'}}\}_{i'\neq i})(fa\boxtimes m)$）；例（$\omega$ 的遗忘函子是增广伪张量范畴的等价） |
| 3.3.5. | 注 (i) $A$-模结构 $\Leftrightarrow$ $A\oplus M$ 上的手征代数结构；(ii) 对 $\mathcal O_X$-模亦然，$\mathcal M_{\mathcal O}(X,A)$ 与诱导/限制伴随忠实函子 (3.3.5.1) $\mathcal M_{\mathcal O}(X,A)\rightleftarrows\mathcal M(X,A)$；练习（$\mathcal O$-模 + $A$-作用 + 右 $\mathcal D$-模结构，$M^{\ell}$ 上作用水平） |
| 3.3.6. | 经 $\beta$，$A$-模自动是 $A^{Lie}$-模：(3.3.6.1) $\beta_A:\mathcal M(X,A)\to\mathcal M(X,A^{Lie})$ 延拓为伪张量函子 $\beta_A=\beta_A^{ch}$；$h(A)$ 的作用与 Leibniz 法则；命题：$\beta_A$ 有左伴随 $\operatorname{Ind}_A=\operatorname{Ind}_A^{ch}$，且延拓为 $\beta_A^{ch}$ 的左伪张量伴随；证明分两步 (a) 三元组 $(\mathcal I,\alpha,\mu)$、$[A^{tors},N^{tors}]$、$N^{v}$、$j_*j^{*}$ 与 $\Delta_*$ 的三角；(b) 取商得 $\operatorname{Ind}_A N$；伴随性留给读者；注（$I$ 是 $A$-子模、$F_1\subset F_2\subset j^{(3)}_*j^{(3)*}\mathcal O_{X^3}$ 的技巧） |
| 3.3.7. | $a$ 杀死 $m$（$\mu_M(fa\boxtimes m)\in\Delta_*M$ 对一切 $f\in j_*j^{*}\mathcal O_{X\times X}$ 消失）；零化子 $\operatorname{Ann}(m)$；中心化子 $\operatorname{Cent}(m)$ 是手征子代数；$A$-中心截面；两者皆局部；练习 (i) lisse 生成子模 (ii) $\varphi\mapsto\varphi(1)$ 与 $\operatorname{Hom}_{\mathcal M(X,A)}(A,M)$ (iii) 极大常 $\mathcal D_X$-子模 (iv) 拟凝聚时是理想 + 脚注 8、9；$\operatorname{Ann}(M)$、$\operatorname{Cent}(M)$；中心、中心 $Z(A)$、$\mathcal M(X,A)^{ch}_{cent}$、$\mathcal M(X,A)_{cent}$、$M^{cent}$、$M_{cent}$、极大交换商 $A_{com}$ |
| 3.3.8. | **引理**：显然函子 $\mathcal M(X,A_{com})^{ch}_{cent}\to\mathcal M(X,A)^{ch}_{cent}$ 是伪张量范畴的等价。**证明**：$A$ 在中心模上的作用经 $A_{com}$ 分解；$\mu_M(\mu_A,\mathrm{id}_M)$ 在 $f\cdot a_1\boxtimes a_2\boxtimes m$ 上消失，由 Jacobi 恒等式得证。□ |
| 3.3.9. | $R$ 交换手征代数，$R^{\ell}$ 交换 $\mathcal D_X$-代数；$\alpha$ 把 $R^{\ell}$-作用与中心手征 $R$-作用等同：(3.3.9.1) $\mathcal M(X,R^{\ell})\xrightarrow{\sim}\mathcal M(X,R)_{cent}$；(3.3.9.2) $\mathcal M(X,R^{\ell})^{ch}\xrightarrow{\sim}\mathcal M(X,R)^{ch}_{cent}$；注：对非含幺交换 $\mathcal D_X$-代数 $R^{\ell}$，$\mathcal M(X,R^{\ell})^{ch}$ 与非含幺手征 $R$-代数仍有意义（用 3.1.3） |
| 3.3.10. | 把 $\mathcal M(X)^{ch}$ 换成 $\mathcal M(X,R^{\ell})^{ch}$ 后全节结论仍成立；手征 $R$-代数 $(A,i)$、范畴 $\mathcal{CA}(X,R^{\ell})$；$R$-中心 $A$-模 / $\operatorname{Spec}R^{\ell}$ 上的 $A$-模；例：$L$ 作用于 $A$，$L$ 为向量 $\mathcal D_X$-丛，Chevalley 拓扑 DG $\mathcal D_X$-代数 $\mathcal C(L)=\varprojlim\mathcal C(L)/\mathcal C^{\ge\ell}(L)$，则 $\mathcal C(L,A)$ 是拓扑 DG 手征 $\mathcal C(L)$-代数（$\mathcal C(L)$-形变）；$R^{\ell}[\mathcal D_X]$-模的局部性、$\mathcal D_X$-空间 $\mathcal Y$、$\mathcal M(\mathcal Y)^{ch}$、$\mathcal{CA}(\mathcal Y)$、$\mathcal M(\mathcal Y,A)^{ch}$；$\mathcal Y$ 常值（$\mathcal Y=X\times Y$）情形与手征 $\mathcal O_Y$-代数；基变换 $\mathcal{CA}(X,R^{\ell})\to\mathcal{CA}(X,F^{\ell})$、$A\mapsto A\otimes_{R^{\ell}}F^{\ell}$ |
| 3.3.11. | Coisson 代数是手征代数的“经典极限”：单参数平坦族 $A_t$（平坦 $k[t]$-模）、$A:=A_{t=0}:=A_t/tA_t$ 交换；$*\text{-}$括号 $[\ ]_t$ 被 $t$ 整除，$\{\ \}_t:=t^{-1}[\ ]_t$ 是 $A_t$ 上的 Lie$^{*}$ 括号，相应 Lie$^{*}$ 代数通过伴随作用作用于 $A_t$；模 $t$ 归约得 $A^{\ell}$ 为交换 $\mathcal D_X$-代数、$\{\ \}:=\{\ \}_{t=0}$ 为其上 Coisson 括号；$A_t$ 称为 Coisson 代数 $(A^{\ell},\{\ \})$ 关于参数 $t$ 的量子化；注（与 3.2.5、1.4.28 及通常量子化图像之别：operad $\mathcal{A}ss$ 是 $\mathcal{P}ois$ 的形变，此处 operad $\mathrm{Lie}$ 固定而 $\mathcal M(X)$ 的伪张量结构按 3.2 形变）；模 $t^{n+1}$ 的量子化 $(A^{(n)},\{\ \}^{(n)},\alpha)$、群胚、形式量子化 |
| 3.3.12. | 滤过 $A_0\subset A_1\subset\cdots$、$\bigcup A_i=A$、$\mu(j_*j^{*}A_i\boxtimes A_j)\subset\Delta_*A_{i+j}$；$\mathrm{gr}\,A$ 为 $\mathrm{Lie}^{ch}$ 代数；含幺滤过、交换滤过；$\mathrm{gr}\,A$ 为交换手征代数时 $\mathrm{gr}\,A^{\ell}$ 为 Coisson 代数、$\{\ \}\in P^{*}_2(\{\mathrm{gr}_iA,\mathrm{gr}_jA\},A_{i+j-1})$ 来自 $A$ 的 Lie$^{*}$ 括号；Rees 代数 $A_t:=\oplus A_i$ 是 $k[t]$-平坦的手征 $k[t]$-代数（脚注 10），$A_{t=1}=A$、$A_{t=0}=\mathrm{gr}\,A$，交换滤过时其 Coisson 括号即 3.3.11 者 |
| 3.3.13. | $\mathcal{H}o\mathcal{CA}(X)$：DG 超手征代数范畴对拟同构的局部化（脚注 11）；可考虑非含幺情形；注意 DG 手征代数范畴**不是**闭模型范畴（手征代数的余积通常不存在）；注 (i) 同伦 Lie operad $\widetilde{\mathrm{Lie}}$ 的 $\widetilde{\mathrm{Lie}}$-代数、同伦范畴是否等价未知、同伦下降未知；(ii) 态射 $\phi:A\to B$ 给出 DG 函子 $\mathcal M(X,B)\to\mathcal M(X,A)$，$\phi$ 为拟同构时导出范畴的函子 $\mathcal{DM}(X,B)\to\mathcal{DM}(X,A)$ 是否为等价未知 |
| 3.3.14. | 上述定义在 $(\mathfrak g,K)$-模情形有直接对应（见 3.1.16）；函子 (3.1.16.2) 把手征代数变为手征代数，特别地 $\operatorname{Aut}k[[t]]$-模范畴中的手征代数即泛手征代数（曲线上的泛 $\mathcal D$-模范畴中的手征代数）；见 2.9.9 |

## 四、公式编号（共 8 个，与源文一致）

(3.3.1.1)、(3.3.1.2)、(3.3.2.1)、(3.3.3.1)、(3.3.5.1)、(3.3.6.1)、(3.3.9.1)、(3.3.9.2)。

另有三处未编号的展示公式，用 `\[...\]` 排版：3.3.3 的 $B\mapsto B^{+}:=B\oplus\omega_X$、3.3.4 注 (iii) 的两项重合条件、3.3.6 证明中的正合列 $A\boxtimes N^{v}\to j_{*}j^{*}(A\boxtimes N^{v})\to\Delta_{*}A\otimes N^{v}\to0$ 与证明末的伴随性映射 $\varphi\mapsto\varphi(\{i_{N_i}\})$；3.3.11 的量子化条件与 3.3.10 的基变换式则为行内式。

## 五、新术语（本块首现者）

| 原文 | 本块译法 | 依据 |
| --- | --- | --- |
| chiral algebra / chiral module | 手征代数 / 手征模 | 术语表 |
| chiral product | 手征乘积 | 术语表 |
| chiral operation | 手征运算 | 术语表 |
| pseudo-tensor category | 伪张量范畴 | 术语表 |
| unital / non-unital | 含幺 / 非含幺 | 术语表 |
| horizontal section | 水平截面 | 术语表 |
| annihilator | 零化子 | 术语表 |
| centralizer | 中心化子 | 术语表 |
| central module | 中心模 | 术语表 |
| filtration / graded | 滤过 / 分次的 | 术语表 |
| chiral $A$-operation | 手征 $A$-运算 | 术语表组合 |
| unit morphism | 单位态射 | 与“单位”条一致 |
| adding of unit | 添加单位 | 3.3.3 语境 |
| maximal commutative quotient | 极大交换商 | — |
| commutator | 交换子 | 标准译名 |
| center of $A$ | $A$ 的中心 | 3.3.7 |
| Coisson algebra / bracket | Coisson 代数 / Coisson 括号 | 术语表：Coisson 固定不译 |
| quantization / formal quantization | 量子化 / 形式量子化 | 00-01、02-12 已用 |
| Rees algebra | Rees 代数 | 人名不译 |
| homotopy category | 同伦范畴 | 标准译名 |
| quasi-isomorphism | 拟同构 | 标准译名 |
| model category | 模型范畴 | 标准译名 |
| homotopy descent | 同伦下降 | 与“下降”条一致 |
| fusion product | 融合积 | 与 03-01 一致 |
| chiral $R$-algebra | 手征 $R$-代数 | 术语表组合 |
| $R$-central $A$-module | $R$-中心 $A$-模 | — |
| one-parameter flat family | 单参数平坦族 | — |
| universal chiral algebra | 泛手征代数 | — |
| operad | operad（运算元） | 术语表：首现括注 |
| Chevalley topological DG algebra | Chevalley 拓扑 DG 代数 | 人名不译 |
| adjoint action / adjoint | 伴随作用 / 伴随 | 标准译名 |
| augmented pseudo-tensor structure | 增广伪张量结构 | 与 02-06 的“增广”一致 |
| forgetful functor | 遗忘函子 | 标准译名 |
| lisse | lisse（不译） | 02-03 等既有块的处理 |

## 六、与源文不一致处及存疑公式（除注明者外均照录原文）

1. **p.170（3.3.11）笔误**：原书印作 “This means that the $\ast$ bracket $[\ ]_t$ on $A_t$ is **divisible by $h$**”，上下文（$A=A_t/tA_t$、$\{\ \}_t:=t^{-1}[\ ]_t$）显然应为 `divisible by $t$`，`h` 是 `t` 的误排。译文按文意作“被 $t$ 整除”，并以 `\zhnote{原文作“被 $h$ 整除”，按上下文应为 $t$}` 登记，未改写原句结构。
2. **p.169（3.3.8 证明）记号不一致**：先设 $a,a'\in A$、$m\in M$，随后却写 $f\cdot a_1\boxtimes a_2\boxtimes m$（$a_1,a_2$ 未定义），显系同一对元素。照录原文，未统一。
3. **p.168（3.3.4 练习）**：式中 $\mu_{M_i}$ 出现两次，`φ(µ_{M_i}, {id_{M_{i'}}}_{i'≠i})` 与 `µ_N(id_A, φ)` 并列，原书如此；照录。
4. **p.167（3.3.4 注 (iii)）**：上标写作 $P^{ch}_{\tilde I}(\{P,M_i\},N)$（$\tilde I$ 为带波浪的 $I$），与上文 $P^{ch}_I$ 不同，疑为排版变体；照录作 `\tilde I`。
5. **p.169（3.3.10）**：例中 $\mathcal C(L)=\varprojlim\mathcal C(L)/\mathcal C^{\ge\ell}(L)$ 的极限号原书作 $\underleftarrow{\lim}$，本译用 `\varprojlim`。
6. **p.166（3.3.3）笔误**：原书 “For a $\mathrm{Lie}^{*}$ algebra $L$, an $L$-action on $L$ is a $\mathrm{Lie}^{*}$ action of $L$ on the $\mathcal D$-module $A$ ...”，第二个 $L$ 应为 $A$。译文按 $A$ 处理（“$A$ 上的 $L$-作用”）。
7. **p.169（3.3.9 末注）**：原书 “(use 3.1.3)” 与同段 “3.1.14(ii)” 编号层级并存，均照录，未校正。

以上 7 处只作登记；第 1 处因会误导读者，已在译文中以 `\zhnote` 就地说明，第 6 处按文意径改（该处若不改则句子无意义），其余保持原样。

## 七、脚注

原文脚注 6–11 共 6 条，本块全部译出，用 `\footnote` 排版（LaTeX 自动重编号，正文显示序号与书中 6–11 不同，属版式差异）：

- 脚注 6（p.166）：$B^{+}$ 的 Jacobi 恒等式由 3.1.13(ii) 得出。
- 脚注 7（p.166）：单位被任意 $L$-作用（以及 $A^{\ell}$ 的任意水平截面）自动固定。
- 脚注 8（p.168）：$m$ 为 $M^{\ell}$ 的水平截面，由 (i) $\mu_M(\cdot,m)$ 在 $A\boxtimes\omega_X$ 上消失，得 $\mathcal D$-模态射 $\varphi_m:A\to M$；Jacobi 恒等式（限制在 $j^{(3)}_*j^{(3)*}A\boxtimes A\boxtimes M$ 的无极点截面上）表明 $\varphi_m$ 是 $A$-模态射；$m\mapsto\varphi_m$ 是 (ii) 的逆。
- 脚注 9（p.168）：练习 (iv) 的证明梗概（取 $n\ge0$、$j_*\mathcal O_U\cdot a\boxtimes b$、$\mu_A(j_*\mathcal O_U\cdot P\boxtimes m)$、$f\cdot a\boxtimes b\boxtimes m$ 的 $\mathcal D$-模生成、$n$ 次幂消灭、Jacobi 恒等式）。
- 脚注 10（p.171）：$A_t$ 上的手征乘积与分次相容且来自 $A$ 上的手征乘积；乘以 $t$ 是嵌入 $A_i\hookrightarrow A_{i+1}$ 之和。
- 脚注 11（p.171）：$\mathcal{H}o\mathcal{CA}(X)$ 良定义（无集合论困难）：任何表示态射 $A\to B$ 的图都可换为子图，除末项 $B$ 外各项基数不超过 $A$ 的基数。

## 八、图表与排版

- 本块无图、无表、无交换图。
- (3.3.5.1) 的伴随对用 `\rightleftarrows` 排印；3.3.6 证明中的三角用 `\to`、`j_*j^{*}`、`\Delta_*` 线性排印，未画交换图（原书亦为行内式）。
- 页标记 `% [p.164]` … `% [p.172]` 共 9 行，逐页置于该页首段之前；`% [p.164]` 在节标题之前。
- 文件首部 3 行注释说明来源页、块号与“任务书 16 段实为 14 段”的差异。
- 节标题按任务书作 `\section{手征代数与手征模}`，其后紧接 `% [p.164]` 与引言段。

## 九、自检清单

- [x] `grep -c '\\srcnum'` = **14**（源文实有编号段落 3.3.1–3.3.14）
- [x] `grep -c '% \[p\.'` = **9**（p.164–p.172，与页数一致）
- [x] 花括号配对：`{` 617 / `}` 617，深度平衡
- [x] `\begin` 8 / `\end` 8（8 个 `equation*`）
- [x] 公式编号 8 个，与源文逐一核对：3.3.1.1、3.3.1.2、3.3.2.1、3.3.3.1、3.3.5.1、3.3.6.1、3.3.9.1、3.3.9.2
- [x] 每行 `$` 成对，无未闭合数学模式
- [x] 无 Markdown 围栏、无 `\documentclass`、无 `\usepackage`、无双反斜杠误写
- [x] 全书 `xelatex main.tex` 试编译通过：exit 0，main.pdf 158 页，§3.3 起于 PDF 第 135 页，0 error
- [x] 逐段翻译，无省略、无合并、无概括；段落切分与源文一致
- [x] 术语按表，首现“中文（English）”；固定不译词照 STYLE_GUIDE
- [x] 中文字数：**3 998**

## 十、关于“编号段落数”的差异说明（任务书 16 vs 实际 14）

任务书写“16 个编号段落、首 3.3.1、末 3.3.14”，但 3.3.1–3.3.14 只有 14 段。差额 2 来自源文折行把行首交叉引用误计为编号段落：

1. 源文第 311 行（p.166）以 `3.3.3). Suppose that L is a vector D_X-bundle ...` 开头——这其实是上一句 “... acts on A (see 3.3.3).” 折行后的尾巴，不是段落编号；
2. 源文第 374 行（p.170）整行只有 `3.3.11.`——这是上一段末 “... the above coisson bracket equals the one from 3.3.11.” 折行后的尾巴，也不是段落编号。

`grep '^3\.3\.[0-9]\+\.'` 得 15 项（含第 2 条例外），去掉即 14 项，与 `\srcnum` 计数、与全书体例（3.3.1–3.3.14）完全吻合。译文按 14 段处理。
