# 块报告 · 03-10

## 1. 基本信息

- 底本：`C:\Users\admin\Downloads\bd_src\chunks_v2\03-10.txt`（537 行，23 868 字节，正文英文字符约 22 133）
- 原书印刷页：**p.223–p.231**（PDF 225–233），页标记 9 个
- 块首：`3.7.17. If X is affine, then M(X, L^ch)^ch can be described as follows.`（p.223 中部；本节 3.7 的 `\section{从 Lie* 代数到手征代数}` 已在前块给出，故直接 `\srcnum`）
- 块尾：`It has degree 1 with respect to both the structure degree and the (·)-grading.`（p.231 中部；p.231 余下自 `3.8.10.` 起属下一块 03-11）
- 块内含一个节标题：`3.8. BRST, alias semi-infinite, homology`（p.227 中下部），已作 `\section{BRST（又称半无限）同调}`；p.227、p.229、p.231 页眉的同一行属 running head，未重复收录
- 交付：`源码/chapters/03-10.tex`（234 行，27 996 字节）
- 中文字数（汉字计）：**3631**

## 2. 编号段落清单（共 18 个）

| 编号 | 页码 | 内容 |
|---|---|---|
| 3.7.17. | p.223 | 仿射情形下 $\mathcal{M}(X,L^{ch})^{ch}$ 的描述：手征配对 $\mu_{LM}$ ⟺ 态射 $\bullet_\mu:L^\natural_X\otimes M\to M$；限制到 $L^\natural_0\otimes M=\Gamma(X,h(L))\otimes M$；引理（$\mu_{LM}$ 是手征作用 ⟺ $\bullet_\mu$ 是 $L^\natural_X$ 的作用）；$j^{(I)}_*j^{(I)*}\boxtimes M_i$ 上的 $L^\natural_{X^I}$-模结构 $a_i$（$\Delta^i:X^I\hookrightarrow X^{\tilde I}$）、$\sum_{i\in I}a_i$；$\Delta^{(I)}_*N$ 的作用态射；引理（$\varphi$ 相容 ⟺ $L^\natural_{X^I}$-模态射） |
| 3.7.18. | p.223–224 | 手征 $U(L)$-模结构 ⟹ 手征 $L$-作用；$U(L)$-运算自动是 $L^{ch}$-运算；(3.7.18.1) 伪张量函子 $\mathcal{M}(X,U(L))^{ch}\to\mathcal{M}(X,L^{ch})^{ch}$；命题（伪张量范畴的等价）与证明；推论（$\mathrm{Ind}$ 为左伴随）与证明 |
| 3.7.19. | p.224 | $U(L)^{as}_x$ 的描述：$\hat h^{Lie}_x(L):=\hat h^{Lie}_x(j_{x*}L)$、拓扑包络代数（左理想基的完备化）；命题 (3.7.19.1) $U(\hat h^{Lie}_x(L))\overset{\sim}{\to}U(L)^{as}_x$ 与证明（连续性、3.6.6 注 (i)、2.5.15/3.7.18/3.6.6/3.7.16 的离散模范畴等价、完备分离性） |
| 3.7.20. | p.224–225 | **扭包络代数**：$L^\flat$、水平截面 $1^\flat$、$U(L)^\flat=U(L^\flat)/(1-1^\flat)$、泛性质；PBW 滤过与 (3.7.20.1) $\mathrm{Sym}^\cdot L^\ell\twoheadrightarrow\mathrm{gr}^\cdot U(L)^\flat$；命题（$L$ 平坦 ⟺ 同构）与证明（$\varepsilon:=1-1^\flat$ 平移滤过、余核 $\mathrm{Sym}\,L^\ell$）；余积给出 $U(L)$-余作用、$U(L)^\flat$ 为 $U(L)$-余主齐性空间；**第二个 (3.7.20.1)**：Picard 群胚态射 $\mathcal{P}(L)\to\mathcal{P}(U(L))$；练习 + 脚注 60 |
| 3.7.21. | p.225 | 函子 $\mathcal{M}(X,U(L)^\flat)\to\mathcal{M}(X,L)$ 与左伴随 $\mathrm{Ind}^\flat_L$；$\mathrm{Ind}^\flat_LM=\mathrm{Ind}_{L^\flat}M/(1-1^\flat)\mathrm{Ind}_{L^\flat}M$；(3.7.21.1) $\mathrm{Sym}^\cdot L^\ell\otimes M\twoheadrightarrow\mathrm{gr}^\cdot\mathrm{Ind}^\flat M$；引理（$L$ 平坦 ⟹ 同构）与证明 |
| 3.7.22. | p.225 | (3.7.19.1) 的扭版本：$\hat h^{Lie}_x(L^\flat)\twoheadrightarrow\hat h^{Lie}_x(L)$ 连续开、核 = $k=\hat h_x(j_{x*}\omega_{U_x})\xrightarrow{1^\flat}\hat h^{Lie}_x(L^\flat)$ 的像；命题 (3.7.22.1) $U(\hat h^{Lie}_x(L))^\flat\overset{\sim}{\to}U(L)^{\flat as}_x$ 与证明 |
| 3.7.23. | p.226 | 泛对 $(i,\psi)$ 与 $A\circledast U(L)$；$=U(A^{Lie}\rtimes L)/$显然关系；第二种构造 $=\mathrm{Ind}_L A$；PBW 滤过为手征代数滤过、(3.7.23.1) $A\otimes\mathrm{Sym}^\cdot L^\ell\to\mathrm{gr}^\cdot(A\circledast U(L))$；注 (i) 平坦时同构；脚注 61 |
| 3.7.24. | p.226 | 3.7.23 与 3.7.20 的结合：$A\circledast U(L)^\flat=A\circledast U(L^\flat)/(1-1^\flat)(\cdots)=\mathrm{Ind}^\flat_LA$；PBW 平坦时同构；**注**（$A\circledast U(L)^\flat$-模 ⟺ $A^{Lie}\rtimes L^\flat$ 的手征作用） |
| 3.7.25. | p.226–227 | **Virasoro 向量**：$\Theta^c_{\mathcal{D}}$、$U(\Theta)^c$、$U(\Theta)^c\to A$ ⟺ $\iota^c$；(3.7.25.1) 伴随/Lie 作用；$\iota:\Theta_{\mathcal{D}}\to A/\omega1_A$；**例**（Sugawara：$\mathfrak{g}$、$\kappa$、$\mathfrak{g}^\kappa_{\mathcal{D}}$、$\gamma$、$\mathrm{ad}_\gamma$、$\epsilon_\gamma$、$\kappa$-正规化）；**注**（$\gamma$ 唯一性、$\kappa(x,y)+\frac12\mathrm{Tr}(\mathrm{ad}_x\mathrm{ad}_y)$）；(3.7.25.2) $\mathcal{O}_{X\times X}(\Delta)\to j_*j^*A\boxtimes A\to\Delta_*A$、$\phi\in\Delta_*\omega_X$、消灭 $\mathcal{O}_{X\times X}(-2\Delta)$；(3.7.25.3) $s_\gamma:\Theta^{(-2\kappa(\gamma))}_{\mathcal{D}}\to A$；引理 + 脚注 62 + 证明 |
| 3.8.1. | p.228 | **手征 Weyl 代数**：$\langle\ \rangle_T\in P^*_2(\{T,T\},\omega_X)$、$T^\flat=T\oplus\omega_X$、$\mathcal{W}=\mathcal{W}(T,\langle\ \rangle_T)=U(T)^\flat$、PBW（$T^\flat=\mathcal{W}_1$、$\mathrm{gr}^\cdot\mathcal{W}=\mathrm{Sym}^\cdot T$）、经典/Coisson Weyl 代数 $\mathcal{W}^c$ |
| 3.8.2. | p.228 | 非退化 $\langle\ \rangle_T$、$T\overset{\sim}{\to}T^\circ$、中心 $=\omega_X$；(3.8.2.1) 一对伴随函子 $M\mapsto M\otimes\mathcal{W}(T)$ / 中心化子 |
| 3.8.3. | p.228 | 引理：$\mathcal{M}(X,A)\to\mathcal{M}(X,A\otimes\mathcal{W}(T))$ 完全忠实；像 = $T^\flat$ 局部幂零作用；$T$ 纯奇时为互逆等价 |
| 3.8.4. | p.228–229 | $T=V\oplus V'$、$\langle\ \rangle\in P^*_2(\{V',V\},\omega_X)$、$\mathcal{W}=\mathcal{W}(V,V',\langle\ \rangle)$、嵌入 $\mathrm{Sym}V,\mathrm{Sym}V'\hookrightarrow\mathcal{W}(V,V')$；额外 $\mathbb{Z}$-分次 $T^{\flat(\pm1)},T^{\flat(0)}$、$\mathcal{W}^{(\cdot)}$、$\mathrm{gr}_a\mathcal{W}^{(n)}$；脚注 65；**注**（第二滤过、$\mathrm{gr}'_\cdot\mathcal{W}=\mathrm{Sym}V'\otimes\mathrm{Sym}_\cdot V$、脚注 66、$\mathrm{Sym}V'$-cdo） |
| 3.8.5. | p.229 | **Tate 扩张再探**：$\mathcal{W}^{(0)}_2$、$\mathcal{W}^{(0)}_2/\omega=V\otimes V'$、$\mathcal{W}^{(\pm1)}$、$V\otimes V'$ 的 $\ast$-作用、1.4.2 的结合$^*$代数对照、(3.8.5.1) $0\to\omega\to\mathcal{W}^{(0)}_2\to\mathcal{G}\to0$、$\mathcal{G}^{-\flat}$、(3.8.5.2) $\mathcal{W}^{(0)}_2\overset{\sim}{\to}\mathcal{G}^{-\flat}$ |
| 3.8.6. | p.229–230 | **手征 Clifford 代数**：$L^\circ$、$(\ )\in P^*_2(\{L^\circ,L\},\omega_X)$、$\mathcal{C}l=\mathcal{W}(L[1],L^\circ[-1],\langle\ \rangle)$、$\mathcal{C}l^{(\cdot)}$、$\mathcal{C}l_1$、$\mathrm{gr}\,\mathcal{C}l$、$\mathcal{C}l^{(0)}_2$ 与手征乘积；(3.8.6.1) $\mathcal{C}l^{(0)}_2\overset{\sim}{\to}\mathcal{G}^\flat$、伴随作用的等同 |
| 3.8.7. | p.230 | $L$ 为 Lie$^*$ 代数、$\mathfrak{gl}(L)=L\otimes L^\circ$、Tate 扩张 $\mathfrak{gl}(L)^\flat$、$L\to\mathfrak{gl}(L)$、拉回 $L^\flat$、$\beta:L^\flat\to\mathfrak{gl}(L)^\flat\subset\mathcal{C}l$ |
| 3.8.8. | p.230 | **BRST 数据** $(A,\alpha)=(A,L,\alpha)$、$\alpha(1^\flat)=-1_A$、(3.8.8.1) $\ell^{(0)}:=\alpha+\beta$、$L_\dagger=\mathrm{Cone}(\mathrm{id}_L)$、(3.8.8.2) $\ell:L_\dagger\to A\otimes\mathcal{C}l$、$\ell^{(-1)}:L[1]\to A\otimes\mathcal{C}l^{(-1)}$ |
| 3.8.9. | p.230–231 | **BRST 荷**：Chevalley 微分 $\delta$、$\mathrm{ad}_{\ell^{(0)}}=[\delta,\mathrm{ad}_{\ell^{(-1)}}(a)]$；引理（$[\ell^{(0)},\mathrm{id}]$ 与 $[\ell^{(-1)},\delta]$ 相等）；(3.8.9.1) $\tilde\chi$、(3.8.9.2) $\chi:L\otimes L^\circ\to A\otimes\mathcal{C}l^{(1)}[1]$、(3.8.9.3) $\partial=\partial_{A,\alpha}:=\chi(\mathrm{id}_L)$；BRST 荷与 BRST 微分 $d_{A,\alpha}$ |

无编号但已译出的段落：`Proposition.` ×4（3.7.18 后、3.7.19、3.7.20、3.7.22）、`Corollary.` ×1、`Lemma.` ×6（3.7.17 内 2、3.7.21、3.7.25、3.8.3、3.8.9）、`Remark.` ×3（3.7.24 后、3.7.25 的 $\kappa$-正规化、3.8.4 后）、`Example.` ×1（Sugawara）、`Exercise.` ×1、`Proof.` ×7、脚注 60–66（7 条）。

## 3. 编号段落数核对（任务书 vs 源文）

任务书标“编号段落 18 个，首 3.7.17.，末 3.8.9.”。逐字核对源文：**确为 18 个**，行号（`03-10.txt`）为
2（3.7.17）、59（3.7.18）、87（3.7.19）、139（3.7.20）、168（3.7.21）、180（3.7.22）、230（3.7.23）、259（3.7.24）、275（3.7.25）、359（3.8.1）、370（3.8.2）、382（3.8.3）、387（3.8.4）、416（3.8.5）、453（3.8.6）、486（3.8.7）、494（3.8.8）、506（3.8.9）。

任务书提醒“折行可能把行首交叉引用或节标题行误计”——**本块未发生此类误计**：所有 `3.x.y` 式引用都出现在句子内部（如 85 行 `the second lemma in 3.7.17.`、260 行 `that we have A, L as in 3.7.23`），无一在行首独立成段；p.227、p.229、p.231 页眉的 `3.8. BRST, ALIAS SEMI-INFINITE, HOMOLOGY` 是 running head（全大写排版），也不是编号段落。故源文 18 个、`\srcnum` 18 个、任务书 18 个，三者一致。

另：`3.8.3.` 在源文中作 `3.8.3. Lemma. ...`（编号段落内嵌引理），按编号段落计入，未当作无号 `Lemma.`。

## 4. 新术语（术语表未收，建议入库）

| english | 建议中译 | 依据 |
|---|---|---|
| chiral pairing | 手征配对 | |
| $\ast$-operation / $\ast$-action | $\ast$-运算 / $\ast$-作用 | 术语表 action→作用 |
| chiral $L^{ch}$-operation | 手征 $L^{ch}$-运算 | |
| pseudo-tensor functor | 伪张量函子 | 术语表 pseudo-tensor category 已收 |
| twisted enveloping algebra | 扭包络代数 | |
| $\flat$-twisted chiral enveloping algebra | $\flat$-扭手征包络代数 | |
| horizontal section | 水平截面 | |
| cotorsor | 余主齐性空间 | 术语表已收 |
| Picard groupoid | Picard 群胚 | Picard 保留，groupoid→群胚 |
| topological enveloping algebra | 拓扑包络代数 | |
| completion / complete and separated | 完备化 / 完备且分离 | |
| semi-direct product | 半直积 | |
| Virasoro vector | Virasoro 向量 | Virasoro 保留 |
| stress-energy tensor | 应力-能量张量 | |
| central charge | 中心荷 | |
| Sugawara construction / tensor | Sugawara 构造 / Sugawara 张量 | Sugawara 保留 |
| $\kappa$-normalized | $\kappa$-正规化 | |
| symmetric ad-invariant tensor | 对称 ad-不变张量 | |
| BRST charge / differential / datum | BRST 荷 / BRST 微分 / BRST 数据 | BRST 保留 |
| BRST reduction | BRST 约化 | |
| contractible Lie$^*$ algebra | 可缩 Lie$^*$ 代数 | |
| Chevalley differential | Chevalley 微分 | |
| chiral Weyl algebra | 手征 Weyl 代数 | |
| coisson Weyl algebra | Coisson Weyl 代数 | 术语表 coisson 已收 |
| chiral Clifford algebra | 手征 Clifford 代数 | |
| locally nilpotent | 局部幂零 | |
| fully faithful | 完全忠实 | |
| centralizer | 中心化子 | |
| purely odd | 纯奇 | |
| quantum Drinfeld-Sokolov reduction | 量子 Drinfeld-Sokolov 约化 | 人名保留 |
| chiral W-algebra | 手征 W-代数 | |
| chiral envelope | 手征包络 | |
| redundant $\mathbb{Z}$-grading | 冗余 $\mathbb{Z}$-分次 | |
| $\omega$-extension | $\omega$-扩张 | |
| Tate extension | Tate 扩张 | Tate 保留 |
| skew-symmetric pairing | 斜对称配对 | |
| directed/… (无) | — | |

## 5. 公式与源文不一致处（均已回看页面图 p225–p233）

1. **p.223，块首**：该页前 6 段（`P^{ch}_3({L,L,M},M)` 起，含 (3.7.16.1) 与 Example）属上一块 03-09，本块从 `3.7.17.` 起译，未重复收录。
2. **`A ⊛ U(L)` 的符号（p.226，源文文本层作 `A ⊙∗U(L)`）**：页面图（p228.png，已 5 倍放大裁剪核对）实为**圆圈内一个星号**，即 `\circledast`，且**没有**额外上标 `*`。文本层的 `⊙∗` 是字形误识。全块统一作 `A\circledast U(L)`（共 14 处）。
3. **`𝒞l(T)^{(0)}_2`（p.230，3.8.7）**：文本层与页面图（p232.png 放大核对）均作 `𝒞l(T)^{(0)}_2`，但上下文未定义 `T`（3.8.6–3.8.7 只出现 $L$、$L^\circ$），疑原书应为 `𝒞l^{(0)}_2`。**照录 `\mathcal{C}l(T)^{(0)}_{2}`**，未擅改，供统稿定夺。
4. **(3.7.20.1) 在原书中出现两次**：p.224 末的 Coisson 满射 $\mathrm{Sym}^\cdot L^\ell\twoheadrightarrow\mathrm{gr}^\cdot U(L)^\flat$ 与 p.225 的 Picard 群胚态射 $\mathcal{P}(L)\to\mathcal{P}(U(L))$ 共用编号 (3.7.20.1)。按“编号必须与源文完全一致”，两者都作 `\tag{3.7.20.1}`（`equation*` 无 `\label`，不会冲突）。**这是原书编号重复，非笔误抄录**。
5. **$\mathfrak{g}$ 与 $\mathfrak{gl}(L)$（p.227、p.230）**：文本层作普通 `g`/`gl(L)`；放大页面图（p229.png、p232.png）确认为 fraktur，故作 `\fg`、`\mathfrak{gl}(L)`。
6. **`L^♮_X`（p.223–224）**：文本层作 `L♮X`，页面图（p225.png）确为上标 ♮、下标 $X$，即 `L^{\natural}_{X}`；同理 $L^{\natural}_0$、$L^{\natural}_{X^I}$、$L^{\natural}_{X^{\tilde I}}$。
7. **`T^{♭(−1)}`（p.229）**：♭ 与 $(-1)$ 同处上标位，作 `T^{\flat(-1)}`（$T^{\flat(1)},T^{\flat(0)}$ 同）。
8. **`d_{A,\alpha}` 与 `∂`（p.230–231）**：BRST 荷作 $\partial=\partial_{A,\alpha}$（页面图为卷曲 ∂），其伴随导子（BRST 微分）在 p.231 作 $d_{A,\alpha}$（两种字母，非同一符号，照录）。
9. **`the commutative! algebra`（p.230）**：原文在 commutative 后加感叹号强调。译文保留该强调，作“（见 1.4.10；原文在 “commutative” 之后加了感叹号以示强调）”，未增删数学内容。
10. **`algbera`（p.225）**：原书拼写错误（应为 algebra），译作“拓扑结合代数”，不另出注。
11. **文本层坏点重建**（均据页面图确认）：`j(I)∗j(I)∗⊠Mi` → $j^{(I)}_{*}j^{(I)*}\boxtimes M_i$；`∆i : XI ,→XI` → $\Delta^i:X^I\hookrightarrow X^{\tilde I}$；`P ch 2`/`P ∗ 2` → $P^{ch}_2$/$P^*_2$；`hx(jx∗L)` → $h_x(j_{x*}L)$；`ĥLie x` → $\hat h^{Lie}_x$；`L♭ℓ` → $L^{\flat\ell}$；`W(−1) 1` → $\mathcal{W}^{(-1)}_1$；`Sym a−n 2 V` → $\mathrm{Sym}^{\frac{a-n}{2}}V$；`gr′(·)W` → $\mathrm{gr}'_{\cdot}\mathcal{W}$；`Cl(1) 1 ⊠ Cl(−1) 1` → $\mathcal{C}l^{(1)}_1\boxtimes\mathcal{C}l^{(-1)}_1$；`Cone(idL)` → $\mathrm{Cone}(\id_L)$；`ℓ(−1)` → $\ell^{(-1)}$；`dA,α`（p.230 的定义式）→ $\partial_{A,\alpha}$。
12. **记号体例**：伪张量运算作 $P^*_2,P^{ch}_2$（正体 P，与页面图一致）；Picard 群胚作 $\mathcal{P}(L)$（花体）；微分算子环作 $\DD_X$（preamble 宏）；$\boxtimes$、$\twoheadrightarrow$、$\hookrightarrow$、$\xrightarrow{\sim}$ 均按图重建；$\big(\boxtimes_{i'\ne i}\id_{M_{i'}}\big)$ 原书用大号 ⊠ 带下标，本块作 `\boxtimes_{i'\neq i}` 排右下标（不影响语义）。

## 6. 图表

本块无交换图、无图表；无 `% DIAGRAM-MISSING`、无 `% DIAGRAM-CHECK`。

## 7. 自检结果

| 项目 | 结果 |
|---|---|
| `grep -c '\srcnum'` | **18**（= 源文 18 个编号段落 = 任务书 18） |
| 页标记 `% [p.NNN]` | **9**（p.223–p.231，逐页一次，页码与印刷页一致） |
| Markdown 围栏 ` ``` ` | 0 |
| `\begin`/`\end` | 19 / 19（全部 `equation*`） |
| 无号行间公式 `\[ … \]` | 4 对 |
| 编号公式 `\tag` | **19**（3.7.18.1、3.7.19.1、3.7.20.1×2、3.7.21.1、3.7.22.1、3.7.23.1、3.7.25.1–3、3.8.2.1、3.8.5.1–2、3.8.6.1、3.8.8.1–2、3.8.9.1–3） |
| `\section` | 1（`BRST（又称半无限）同调`，位置在 p.227 原位） |
| 脚注 | 7（对应原书 60–66） |
| 花括号 | 平衡（程序化扫描，深度归零、无负深度） |
| `$` | 1058，成对（偶） |
| 双反斜杠 `\\` | 0 |
| 禁用命令（`\documentclass/\usepackage/\newcommand/\label/\ref/\cite`） | 0 |
| 英文整段残留 | 无（仅保留 BRST、Tate、Weyl、Clifford、Virasoro、Sugawara、Hopf、Picard、Coisson、DG、cdo、Drinfeld-Sokolov、Kac-Moody 等固定不译词与人名） |
| 测试编译 | `test_0310.tex`（`\input{preamble}` + 本块）以 xelatex 2 遍编译：**0 error、0 Overfull hbox、0 Missing character**，7 页；抽查 p.1（3.7.17–3.7.19）、p.4（Sugawara + 节标题）版式，公式与中文均正常 |

## 8. 跳过内容

- 仅跳过 p.223 页首属上一块（03-09）的 6 段（含 (3.7.16.1) 与 Example）与 p.231 尾部属下一块（03-11）的 `3.8.10.` 及其后内容。
- 本块 p.223（自 3.7.17 起）至 p.231（至 “...the (·)-grading.” 止）的正文、7 条脚注全部译出，无省略、无合并、无概括。

## 9. 待确认

1. `𝒞l(T)^{(0)}_2`（p.230）中的 `(T)`——疑原书应为 `𝒞l^{(0)}_2`，已照录，请统稿定夺。
2. (3.7.20.1) 在原书两个不同公式上重复使用，本块照录两处；若统稿要求“一号一公式”，需另立编号规则（本块不擅改）。
3. `T^{\flat(-1)}` 的 ♭ 与 $(-1)$ 在原书中同处上标；本块排作 `T^{\flat(-1)}`（紧凑），若统稿希望更醒目可改 `T^{\flat,\,(-1)}`。
4. p.230 的 `the commutative! algebra` 感叹号强调，译文以括注保留；若统稿认为不需保留，删除括注即可，不影响数学。
