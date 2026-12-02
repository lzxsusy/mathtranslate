# 块 02-02 校订报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/02-02.txt`（印刷页 p.61–p.68 / PDF p.63–p.70，497 行）
- 校订对象：`源码/chapters/02-02.tex`（151 行，24821 字节）
- 页面图：`bd_src/pages/p063.png … p070.png`（关键段落与公式裁切放大 1.9–2 倍逐页核对）
- 体例/术语依据：`工程文件/STYLE_GUIDE.md`、`工程文件/术语表.tsv`

## 一、结论

| 级别 | 数量 | 说明 |
|---|---|---|
| **P1**（编号、页标记、数学/公式错误） | **修 2 处** | ①p.63 例 (i) 漏序号 "(i)"（后文有 (ii)）；②p.66 页标记错置一页（把 p.66 的整段内容压在 [p.65] 之下） |
| P2（排印/行文） | 修 1 类 2 处 | "被 $I$ 的某个幂零化"、"被 $\mathfrak{p}A_{\mathfrak{p}}$ 的某个幂零化" → "某个幂所零化"（避免与"幂零 nilpotent"混淆） |
| 遗留（源文自身问题，须 Lead 知悉） | 5 条 | 见第六节；均为原书可疑处，译文照录，未擅改 |

- 未改 `\srcnum` 编号体系、未加 `\label/\ref`、未新增 `\newcommand`、未动 `preamble.tex`/`main.tex`。
- 编译验证：`\input{preamble}+\input{chapters/02-02}`，xelatex 两遍，**6 页、0 错误**；1 处既有 Overfull（17.46pt，第 146–147 行 λ_I 那句，改前已存在，属排印、未动内容）。
- 另：译稿自报"页标记与源文页边界一一对应"，经核 **不成立**（p.66 一处），已修。

## 二、结构与硬指标（机械核对）

| 项 | 期望 | 实测 | 结论 |
|---|---|---|---|
| `\srcnum` | 9（2.1.11–2.1.17、2.2.1、2.2.2） | 9，连续无缺无重 | ✓ |
| 页标记 `% [p.N]` | 8（p.61–p.68 各一次） | 8，修后顺序与源文页首逐句对应 | ✓（修前 p.66 错位） |
| `\bdhead` 无编号小节 | 16 | 16（注 6、证明 3、引理 3、引理的证明 1、定理 1、例 2） | ✓ |
| 带号公式 `\tag` | 3（2.1.13.1、2.1.14.1、2.2.2.1） | 3，编号与源文一致 | ✓ |
| 脚注 | 原书 14–26 共 13 个 | 13，锚点位置一致 | ✓ |
| 花括号/`$`/环境 | 配平 | 差 0 / 偶 / `begin`3–`end`3 | ✓ |
| 块首/块尾 | `2.1.11.` 起、(2.2.2) 例止 | 一致 | ✓ 未越入 2.2.3（在下一块） |
| 交叉引用 | 与源文同 | 2.1.1(×2)、2.1.2(×3)、2.1.3、2.1.5、2.1.8、2.1.13(×9)、2.1.14(×5)、2.1.15、2.1.16、2.1.17(×3)、2.2.1(×2)、2.2.2(×3)、2.2.3、2.2.6–2.2.12、2.2.15、2.2.17–2.2.19、2.7.9 与源文计数逐一相同 | ✓ |

## 三、逐页核对（页码为印刷页）

- **p.61**：2.1.11 定义（拟诱导、$\operatorname{Tor}^{\mathcal{D}_X}_{>0}(M,L)=0$、Tor-维数、强非负）＋引理＋证明两段＋注 (i)(ii)。$P_a=0\ (a>\operatorname{codim}\eta)$、$P_0,\dots,P_{\operatorname{codim}\eta-1}$ 投射、$(M\otimes^{L}_{\mathcal{D}_X}L)_\eta=h(P_\eta)$、$a<0$ 方向与图一致。
- **p.62**：2.1.12（$H^{DR}_a(X,M):=H^{-a}_{DR}(X,M[n])$；$[0,2n]$ 与仿射时 $[n,2n]$ 的消失区间；$\Gamma^{\nabla}$ 与 $V\otimes\omega_X$ 的等价）、$M_{const}$、$M^{\ell}_{const}\cong H^{DR}_0(X,M)\otimes\mathcal O_X$、$\pi_s$、2.1.13 开头（$\Xi_x$ 是子滤子）。$H_0^{DR}$、$H^{DR}_a$ 上下标与图一致。
- **p.63**：2.1.13 续（$\hat h_x(M)=\varprojlim i^{!}_x(M/M_\xi)$、$O_x$、(2.1.13.1) $\operatorname{Hom}_{cont}(\hat h_x(M),F)=\operatorname{Hom}(M,i_{x*}F)$、$\hat h_x$ 右正合）、注 (i)(ii)、例 (i)。(2.1.13.1) 的 $\mathcal{D}_X$→$\mathcal{O}_X$、$\operatorname{Hom}_{cont}$ 下标与图一致。**P1-1：例 (i) 缺 "(i)"。**
- **p.64**：例 (ii)（$A^{\mathcal{D}}_\alpha$、$\Gamma(A_\alpha)$）、2.1.14 引理＋证明、注 (i)（Tate 向量空间、2.7.9）(ii)（$\phi_M$ 反例：$X=\operatorname{Spec}R$、$R=H^{DR}_0(X,\mathcal{D}_X)=\operatorname{Ext}^1_{\mathcal{M}(X)}(\omega_X,\mathcal{D}_X)$、$M\otimes_{\mathcal{D}_X}O_x=O_x/R\neq0$）、2.1.15（$\tilde h_x(M):=\varprojlim\hat h_x(M_\alpha)=\varprojlim M_\alpha\otimes_{\mathcal{D}_X}O_x$）。Ext 上标、$O_x/R$、∏/⊔ 与图一致。
- **p.65**：2.1.16 移动点（$\mathcal{D}_{X\times Y/Y}=\mathcal{D}_X\boxtimes\mathcal{O}_Y$、$\mathcal{M}(X\times Y/Y)$、$p_Y$、$h(N)=N\otimes_{\mathcal{D}_{X\times Y/Y}}\mathcal{O}_{X\times Y}$、$p^{\cdot}_Y\mathcal{O}_Y$、$i^{\cdot}_x=\operatorname{id}\times i_x$、$\hat h_{xf}((f\times\operatorname{id}_X)^*M)\xrightarrow{\sim}f^*\hat h_x(M)$）、注 (i)（$B\boxtimes\mathcal{O}_Y$、$(P\boxtimes\mathcal{O}_Y)_{\mathcal{D}}$、$B\otimes O_x$）、注 (ii)（$i^{!}_x(M/M_\xi)=i^{\cdot}_xh(M/M_\xi)$、在图像外与 $B$ 重合的拟凝聚子模）、注 (iii)（$L\boxtimes\mathcal{O}_X$、$\dim X\neq0$）；2.1.17 开头（$A$ 诺特、$I$-进完备、$C_0$、$I$-拓扑）。
- **p.66**：$B_M$ 邻域基、有限生成时 $I$-拓扑＝$I$-进拓扑、定理 (a)(b)、证明 (a)（$P$ 的序、Zorn、$L'=L+Ax$、$\tilde L'=L+U$、$U\subset Ax$、$L\cap U=\tilde L\cap Ax$）。**P1-2：页标记已移到 "…$A$-线性映射"／"都连续…" 之间，与源文页首 "is continuous. The set $B_M$…" 对齐。**
- **p.67**：证明 (a) 尾（$M/U\neq0$、$x$ 与 $M_i$ 像不同）、分离性归约、引理 $C'$ 的 (i)–(iv)、引理证明（$N_x=N\cap B$、$M^{l}_x=M_x\cap B$）、注 (iii) 的归约、归纳法（$C_i$、$P_i$、$M\to\prod_{\mathfrak p\in P_i}M_{\mathfrak p}$ 经 $\bigoplus$ 分解、核与余核 $\in C_{i-1}$、$A_{\mathfrak p}/\mathfrak pA_{\mathfrak p}$）；一维局部整环注开头。
- **p.68**：一维局部整环注尾、`\section{复合张量结构}`、2.2.1（$\otimes^{!}$、$M^{\ell}=M\omega_X^{-1}$、$M_1\otimes^{!}M_2=M^{\ell}_1\otimes_{\mathcal{O}_X}M_2$、$\omega_X$ 是单位对象）、2.2.2（第一展示式 $\otimes^{L!}_IM_i=\Delta^{(I)!}(\boxtimes(M_i[\dim X]))[-\dim X]=\Delta^{(I)!}(\boxtimes M_i)\otimes\lambda_I^{\otimes\dim X}[(|I|-1)\dim X]$、$\lambda_I=(k[1])^{\otimes I}[-|I|]$、(2.2.2.1)、例）。$|I|-1$ 指数、$[|I|\dim X]$ 位移经放大核对无误。

## 四、P1 清单（含页码、原文、原译、改后）

| # | 页（PDF） | 原文 | 原译（改前） | 改后 |
|---|---|---|---|---|
| 1 | p.63（PDF 65） | EXAMPLES. **(i)** Assume that $M$ is an induced $\mathcal{D}$-module, $M=B_{\mathcal{D}}$ (see 2.1.8), so $h(M)=B$. | `\bdhead{例.} 设 $M$ 是诱导 $\mathcal{D}$-模，…`（缺 "(i)"，而下一项作 "(ii)"，序号悬空） | `\bdhead{例.} (i) 设 $M$ 是诱导 $\mathcal{D}$-模，…` |
| 2 | p.66（PDF 68） | 该页以 "is continuous. The set $B_M$ of all submodules $\tilde M\subset M$ such that $M/\tilde M\in C_0$ is a base of neighborhoods of 0…" 起，页界落在 "…$A$-线性映射" 与 "都连续" 之间 | `% [p.66]` 放在 `\bdhead{定理.} (a)` 之前（第 95 行），使 $B_M$ 邻域基句、定理 (a)(b)、证明前半全落在 [p.65] 名下 | `% [p.66]` 移到 "…的 $A$-线性映射" 之后（第 94 行），段落按既有体例（见 `00-01.tex:18`）断行续写，8 个页标记总数不变 |

## 五、P2（已修）

| 位置 | 改前 | 改后 | 理由 |
|---|---|---|---|
| 2.1.17 开头（第 93 行） | $C_0$ 是 $A$-模 $M$ 的满子范畴，其中 $M$ 的每个元素被 $I$ 的某个幂**零化** | …被 $I$ 的某个幂**所零化** | "幂零化"易读成"幂零（nilpotent）"，原文为 annihilated by some power of $I$ |
| 2.1.17 归纳证明（第 130 行） | $M_{\mathfrak p}$ 的每个元素被 $\mathfrak pA_{\mathfrak p}$ 的某个幂零化 | …的某个幂所零化 | 同上（同一术语，两处统一） |

## 六、遗留问题（源文自身，译文照录，未擅改）

1. **p.61 / 2.1.11 定义**：原文作 "the Tor-dimension of $i^{!}_\eta C$ is **non-negative**"，紧接着的等价说法却是 "Tor-dimension of the stalk $C_\eta$ is $\le\operatorname{codim}\eta$"；字面"非负"与"$\le\operatorname{codim}$"不匹配，疑原书笔误（或应为 "$\le\operatorname{codim}\eta$"）。已放大 `c_p063_def2.png` 确认原文确为 "non-negative"，译文照录"Tor-维数非负"。
2. **p.62 / 2.1.12**：原文 $\pi_S=\oplus\pi_s:\oplus_S M^{\ell}_s\to H^{DR}_0(X,M[n])$，靶中带 $[n]$；而上式刚写 $H^0Ri^{!}_sM[n]=M^{\ell}_s$、$\pi_s$ 的靶是 $H^{DR}_0(X,M)$。已放大 `c_p064_mid.png` 确认原文确有 $[n]$（疑原书笔误），译文照录。
3. **p.64 / 2.1.14 注 (ii)**：原文 "Then $M\otimes_{\mathcal{D}_X}O_x=O_x/R\neq0$ and $\hat h_x(M)=0$ is the completion of $O_x/R$ with respect to the quotient topology; i.e., $\hat h_x(M)=0$." —— 语义上第一处 $\hat h_x(M)=0$ 应为"$\hat h_x(M)$ 是 $O_x/R$ 的完备化"，原书排印重复/错位。译文逐字照录，读者可能误读，**建议 Lead 决定是否加译注**。
4. **p.65 / 2.1.16**：原文用 $i^{\cdot}_x$（不是 $i^{!}_x$）表示 $\operatorname{id}\times i_x$，与同块 $i^{!}$ 并存；译文照录，未统一。
5. **p.67 / 2.1.17 引理 (iii) 的证明**：原书 "Choose open submodules $U_j\subset M_j$ so that for every $j\in J'$ the image of $x_j$ in $M_j/U_j$ is non-zero"，其中 $x_j$ 是 $\hat M_j$ 的元素而 $U_j$ 取在 $M_j$ 里（隐含用 $M_j\to\hat M_j$ 的像来读）；译文照录，未加说明。

## 七、明确核过、确认不需改的"可疑点"（附证据）

| 位置 | 疑点 | 结论 |
|---|---|---|
| p.61 $\operatorname{Tor}^{\mathcal{D}_X}_{>0}$、Tor-维数定义 | 疑漏"$\le\operatorname{codim}\eta$" | 图为原书原文，译文忠实（见遗留 1） |
| p.62 $\pi_S$ 靶 $H^{DR}_0(X,M[n])$ | 疑多 $[n]$ | 图为原书原文（见遗留 2） |
| p.63 (2.1.13.1) | $\operatorname{Hom}_{cont}$ 的 cont 下标、$i_{x*}F$ | 与图一致；右正合方向正确 |
| p.64 引理 2.1.14 证明中的 $h(M''_{O_x})\to h(M_{O_x})\to h(M'_{O_x})$ 与 $\hat h_x(M'')\to\hat h_x(M)\to\hat h_x(M')$ | 撇号/下标易混，正合方向易错 | 与图逐字一致 |
| p.65 $i^{!}_x(M/M_\xi)=i^{\cdot}_xh(M/M_\xi)$ | 两个不同上标是否混用 | 原书即如此，照录 |
| p.66 证明中 $U\subset Ax$ 且 $L\cap U=\tilde L\cap Ax$ | 方向易错 | 与图一致 |
| p.67 引理 (iii) $U_j\subset M_j$ | 是否漏 hat | 原书如此（见遗留 5） |
| p.68 (2.2.2.1) $H^{(|I|-1)\dim X}\Delta^{(I)!}(\boxtimes M_i)\otimes\lambda_I^{\otimes\dim X}$ | 指数、位移、$\Delta^{(I)!}$ | 放大核对无误；$\boxtimes$ 与 $\otimes$ 未混用 |
| $\boxtimes$ 全块 5 处 | 是否与 $\otimes$ 混用 | 均对应原文 $\boxtimes$（$\mathcal{D}_X\boxtimes\mathcal{O}_Y$、$L\boxtimes\mathcal{O}_X$、$\boxtimes M_i$、$\omega_X^{\boxtimes I}$、$\omega_{X^I}$） |
| 术语 | 拟诱导、强非负、凝聚、归纳对象、pro-对象、复合张量结构、伪张量、增广、非退化、可靠、de Rham 同调、Tate 向量空间 | 与 `术语表.tsv` 一致；`完整的（holonomic）`本块首见括注，块内后文只用中文，合体例 |
| operad | 表要求首现"operad（运算元）" | 全书首现在 01-01，本块直接用 operad 合规 |
| 英文残留 | — | 去公式与命令后仅 Krull / Tor- / Rham / Hom / pro- / holonomic / Verdier / lisse / Tate / Kashiwara / Zorn / operad，其余 0 |

## 八、覆盖率

- 编号段落 9/9（2.1.11、2.1.12、2.1.13、2.1.14、2.1.15、2.1.16、2.1.17、2.2.1、2.2.2）。
- 页 8/8（p.61–p.68），修后每个页标记都与源文页首句对齐。
- 无编号小节 16/16（注 6、证明 3、引理 3、引理的证明 1、定理 1、例 2）。
- 脚注 13/13（原书 14–26）。
- 行间公式：源文 6 组（3 无编号、3 带号），译文保留 4 组（2.1.12 的两处改为行内，数学内容不变）；3 个 `\tag` 编号与符号全部逐字对照原文与页面图。
- 术语按表抽核 20 余处，未见表外擅自改译。
