# 02-09 块 交付报告

## 一、基本信息

| 项 | 值 |
|---|---|
| 块号 | 02-09（第 2 章 2.6.1 – 2.7.2） |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\02-09.txt`（481 行） |
| 原书页范围 | 印刷页 113–120（PDF 115–122，页面图 `pages\p115.png`–`p122.png` 全部核对过） |
| 块首 | `2.6.1. According to 1.4.18 we have the category Cois(X) = Cois(M*!(X)) …`（续块，编号段起，故直接 `\srcnum`，无 `\chapter`/`\section`） |
| 块尾 | `… We denote the canonical morphism j∗j*(V ⊠ V′) → ∆∗G♭ by µ = µG.`（2.7.2 末） |
| 译文 | `源码\chapters\02-09.tex`（180 行，28444 字节，UTF-8） |
| 中文字数 | 汉字 3645（不含标点与公式） |
| 编号段落 | 10 个 `\srcnum`：2.6.1–2.6.8（8）+ 2.7.1、2.7.2（2），见第二节清单 |
| 页标记 | 8 个（p.113–p.120 各一行 `% [p.N]`） |
| 带号公式 | 4 个：(2.6.8.1)、(2.6.8.2)、(2.7.2.1)、(2.7.2.2)，均用 `\begin{equation*}\tag{…}` |
| 脚注 | 14 条（原书 73–86，自动重排为 1–14） |
| 节标题 | `\section{Tate 扩张}`（第 2.7 节，编号由 LaTeX 自动生成）；2.6 节标题在上一块，本块不重复 |

## 二、自检结果

```
$ grep -c '\srcnum' 02-09.tex                                  → 10   （任务书要求 10 ✓）
$ grep -o '% \[p\.[0-9]*\]' 02-09.tex | sort -u | wc -l        → 8    （任务书要求 8 ✓，且与总数相等，无重复）
$ grep -c '```' 02-09.tex                                      → 0    （无 Markdown 围栏 ✓）
$ 花括号 { }                                                   → 558 / 558 （配对 ✓）
$ \begin / \end                                                → 4 / 4     （均为 equation*，配对 ✓）
$ '\' 双反斜杠                                                  → 0 处     （正文无反斜杠成对书写 ✓）
$ \begin{equation*} / \tag                                     → 4 / 4     （✓）
$ \footnote                                                    → 14       （原书 73–86 ✓）
$ \bdhead                                                      → 25
$ \hfill$\square$（证明末）                                      → 10
$xelatex 两遍                                                   → 0 error，0 overfull，1 underfull，0 warning
```

`srcnum` 清单（按出现顺序）：
`2.6.1. 2.6.2. 2.6.3. 2.6.4. 2.6.5. 2.6.6. 2.6.7. 2.6.8. 2.7.1. 2.7.2.`

页标记清单（按出现顺序）：`113 114 115 116 117 118 119 120`。

## 三、编译验证

用临时壳 `源码\test_0209.tex`（`\input{preamble}` + `\input{chapters/02-09}` + `\end{document}`）xelatex 两遍：

```
Output written on test_0209.pdf (6 pages).
LaTeX Error: 0    Overfull: 0    Underfull: 1 (badness 1107, 行 6–7)    Warning: 0
```

- 该壳里没有 `\chapter`，节标题显示为「0.1」；并入 `main.tex`（`02-01` 起 `\chapter{D-概形的几何}` = 第 2 章）后即为「2.7 Tate 扩张」，与源文一致。
- 唯一的 Underfull 来自 2.6.2 引理 (ii) 一条含长公式的行，属正常断行，未作改动。
- 编译用临时壳与产物已删除，未在仓库留下文件。

## 四、公式与版式重建说明

1. **文本层丢上下标/丢符号，全部按页面图重建**：
   - 2.6.1 范畴是 `\operatorname{Cois}(\mathcal{M}^{*!}(X))`（$\mathcal{M}$ 为花体，文本层作 `M`）；代数用 $\mathcal{D}_X$（花体 D）。
   - 2.6.2 证明里的 `ad−1 ¯l (Aξ)` 实为 `\operatorname{ad}_{\bar l}^{-1}(A_\xi)`，页面上 $\bar l$ 有横线。
   - 2.6.3 注：`\hat h^A_x(\Omega_A)=\varprojlim\Omega_{A^\ell_{\xi x}}`，页面上 $\ell$ 与 $\xi x$ 是 $A$ 的双层上下标。
   - 2.6.5 `= ∏ Spf A^{as}_s`（文本层作 `Q`）——页面确为大写 **∏**，不是 ∐；同页 (2.6.8) 前的 `n⊥/b ≅ ∏ kγ` 也是 ∏。
   - 2.6.6 证明 `τ◦ = τ`，页面是 $\tau^\circ=\tau$（上标小圆圈，不是复合号）。
   - 2.6.6 证明「非退化斜对称配对 **∈** P*₂({Cone(τ),Cone(τ)},R)」：书中 ∈ 前确实空缺（疑原书漏排一个符号），译文照录为「一个非退化斜对称配对 $\in P^*_2(\dots)$」，未擅自补符号。
   - 2.6.7 的 $\mathfrak{F}$ 是 fraktur F（文本层作 `F`），全书同一记号；$A^\ell$ 上标是 $\ell$（不是 1）；$1^\kappa$ 是上标 kappa。
   - 2.7.1 的 $L^\natural$（♮）、$L^\flat$（♭）严格区分；范畴记号为花体 $\mathcal{E}$、$\mathcal{CE}$。
   - 2.7.2 结尾 `\Delta_\bullet(V\otimes V')` 中的下标在页面印刷模糊（似为 $\Delta_\bullet$，与前面的 $\Delta_*$、$\Delta^!$ 并列），译文按 $\Delta_\bullet$ 录，已在第七节标注。
2. **(2.7.2.2)**：文本层 `V ⊠V′ ε−→j∗j*(V ⊠V′) π−→∆*(V ⊗V′)`，按页面补全箭头上下标 `\xrightarrow{\ \varepsilon\ }`、`\xrightarrow{\ \pi\ }`，末为 `\longrightarrow0`；并补句末句点。
3. **页眉页脚一律不译**（源文每页首的 `2.6. COISSON ALGEBRAS 113` 之类只转成 `% [p.N]`）。
4. **跨页句子**：2.6.8(a) 的句子跨 p.115/116（「…$\mathfrak{F}_G$、$\mathfrak{F}_T$ 是诱导的 $G$- 与 $T$-主齐性空间；」+「伴随作用给出…」），2.7.1(iii) 的句子跨 p.118/119（「…$\mathcal{E}(A)$ 的每个对象都可看作」+「$\mathcal{E}(A^{Lie})$ 的对象…」），页标记按「`%` 吃换行、不打断段落」处理，保持同段。
5. **2.6.8(c) 的 (2.6.8.1)(2.6.8.2)** 均独立成显示式并带 `\tag`，与书中编号位置一致。

## 五、术语处理（术语表冻结，全部照表）

- 照表：Coisson 代数、Coisson 括号、Coisson 结构、Lie\* 代数、Lie\* 代数胚、Lie 余代数胚、椭圆（elliptic）、非退化、辛（symplectic）、锚态射、Kac-Moody、BRST、哈密顿约化、动量映射、手征同调、手征量子化、手征代数、D-模、$\mathcal{D}_X$-概形、$\mathcal{D}_X$-代数、紧合（proper）、光滑、凝聚、可数生成、完备化、主齐性空间（torsor）、线丛、平坦/忠实（函子）、增广、伪张量、张量范畴、结合、交换、中心扩张、截面、理想、商、纤维、对角嵌入、补嵌入、推出（push-out）、正合序列、余核、支撑。
- 首现加英文：Coisson 代数（coisson algebra）、Lie 余代数胚、主齐性空间（torsor）、辛的（symplectic）、椭圆的（elliptic）、非退化的、变位表示（metaplectic representation）。
- 固定不译词照 STYLE_GUIDE：Coisson、Tate、oper、BRST、BV、Kac-Moody、Virasoro、Heisenberg、Clifford、Chevalley、Borel、Cartan、Weyl、Griffiths、Gelfand-Dikii、Lefschetz、étale、pro、operad。
- 星号系统一律保留上标：Lie$^*$、结合$^*$、$P^*_2$、$\mathcal{O}^*_X$、$\mathfrak{g}^*$，与原书区分；$A^\ell$、$\Theta^\ell$、$A^{as}$、$A^{cois}$、$\Xi^{as}$、$\Xi^{cois}$、$\Xi^{Lie}$ 的上标一律照书。
- **新术语（术语表未收，已尽量贴字面，供后续登记）**：oper（不译，作「$\mathfrak{g}$-oper」）、双微分算子（bidifferential operator）、Coisson 子代数、Coisson 模、Lie\* 子代数、Lie\* 代数胚结构、Lie 代数胚、Lie 余代数胚、前推（push-forward）、中心态射、循环性质（cyclic property）、循环同调（cyclic homology）、导子（derivation）、交换子（commutator）、双边理想（two-sided ideal）、含幺（unital）、泛导子（universal derivation）、完美（perfect，$[A,A]=A$）、扭对称代数（twisted symmetric algebra）、扭 Kac-Moody 扩张、水平联络、水平形式、Griffiths 横截性、约化（reduction，$G$-结构到 $B$ 的 reduction）、规范作用（gauge action）、规范群 $\mathcal{J}Aut$、余代数胚、伪张量范畴、符号元素（symbolic elements）、局部线性紧空间（locally linearly compact spaces）、Tate 向量空间、半整体（semi-global）、函数芽（germs）、本质奇点（essential singularities）、伴随群（adjoint group）、幂零根（nilradical）、非退化特征（non-degenerate character）、单根、Cartan 环面、刚性（rigid）、检验代数（test algebra）、半单（semi-simple）、$L^2$ 情形。
- 人名与文献标签原样保留：[T]、[DS]、[BD]、[Fr]、[FBZ]、[DLM]、[DG1]、[DG2]、[Ku]、[KuM]、[Ma]、[Di]、[Sa]、[DJKM]、[DJM]、[KP]、[SW]、[PS]、[Kap2]、[BS]、[FKRW]、[KR]、[BBE]、[Dr2]、[Lef]；A. Brehm、《动物的生活》、*Blatta germanica* 按原文。

## 六、与源文的排版取舍

1. **行内标题**：`Lemma / Proposition / Remark / Proof` 一律 `\bdhead{引理.}`/`\bdhead{命题.}`/`\bdhead{注.}`/`\bdhead{证明.}`；带小标题的编号段（2.6.6「Elliptic brackets」、2.6.7「The coisson structure on Conn(F)」、2.6.8「The coisson structure on the moduli of opers」、2.7.1「Some concrete nonsense」、2.7.2「The Tate extension in the D-module setting」）写成 `\srcnum{…}\textbf{标题.}`，标题用 STYLE_GUIDE 的译法：椭圆括号、$\operatorname{Conn}(\mathfrak{F})$ 上的 Coisson 结构、oper 模空间上的 Coisson 结构、一些具体的废话、$\mathcal{D}$-模情形下的 Tate 扩张。
2. **2.7 节导言首句**「In this section dim X = 1.」在书中是斜体独立句，译文用 `\textit{本节中 $\dim X=1$。}` 保留斜体。
3. **编号段落与紧随的 \bdhead**：2.6.4 写作 `\srcnum{2.6.4.}\bdhead{引理.}`（与兄弟块 02-06 的 `\srcnum{2.5.6.}\textbf{…}` 同一写法）。
4. **脚注编号**：原书 73–86 由 LaTeX 自动重排为 1–14，正文未手写编号；脚注文本中保留原文的引号、斜体书名与页码。
5. **「设 κ 非退化」**：原文 "Suppose that the form κ is non-degenerate."（p.115、p.116 两处）译作「设 $\kappa$ 非退化。」，未加「型」字以免「设型」误读为「设类型」；「对称双线性型」处仍用「型」。

## 七、已知取舍与原文疑点（未擅改，照录并在此标注）

1. **p.119（2.7.1(iv)）**：原文印 `If z♮ ∈ h(A) is such that z := π(z♮) ∈ h(A) …`。按上下文 $z^\natural$ 应在 $h(A^\natural)$、$z=\pi(z^\natural)$ 在 $h(A)$，此处疑为原书把 $h(A^\natural)$ 误排成 $h(A)$（源文 txt 与页面图一致，两处都是 $h(A)$）。译文照录 $z^\natural\in h(A)$，未改。
2. **p.120（2.7.2）**：`v ⊗ v′(dt)−1 ∈ ∆•(V ⊗ V′) ⊂ ∆∗(V ⊗ V′)` 的下标 $\Delta_\bullet$ 在页面上印刷不清（与 $\Delta_*$、$\Delta^!$ 并列出现），译文按 $\Delta_\bullet$ 录。
3. **p.115（2.6.6 证明）**：「非退化斜对称配对 ∈ P*₂(…)」原文 ∈ 前空缺一个符号（应为配对的名字或 $\langle\,,\,\rangle$），照录空缺，未补。
4. **p.116（2.6.8(c)）**：`the restriction of 𝔉_G^A to Spec A/I` 中的上标 $A$ 按页面保留为 $\mathfrak{F}^A_G$（书中记号，未解释）。
5. **页标记位置**：p.119 的标记落在 2.7.1(iii) 一句话的中部（该页正好从此句中间开始），按「`%` 吃换行、句子不断」处理，未把句子拆成两段。
6. **2.6.2 引理前的假设句**「For the rest of the section we assume that X is a curve.」独立成段，与源文一致，未并入编号段。
7. 2.6.8(a) 的脚注 77 中「单根对应的直线之直和」按书；「非退化意指 ψ 在每条直线上都不为零」照录。

## 八、未纳入的内容

- **2.6 节标题与节导言**（`2.6. Coisson algebras` 及其下关于哈密顿形式主义历史、[DG1]–[DLM] 的一段，p.113 上半）属上一块（02-08），本块自 `2.6.1.` 起，未重复。
- **2.7.3 及以后**（`Let us define now the Lie* bracket [ ]_G♭ on G♭.` 起）属下一块，本块止于 p.120 末行的 `… by µ = µG.`。
- 原书**脚注 72 及以前**属上一块，本块脚注为原书 73–86。
