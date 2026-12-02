# 02-03 块译校报告

## 一、基本信息

| 项 | 值 |
| --- | --- |
| 作品 | SY02-81《手征代数》(Beilinson–Drinfeld, *Chiral Algebras*) |
| 块号 | 02-03 |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\02-03.txt` |
| 源文件规模 | 799 行 / 24973 字节（UTF-8） |
| 原书印刷页 | p.68 – p.76（共 9 页） |
| 对应 PDF 页 | p.70 – p.78（PDF = 印刷页 + 2） |
| 页面图 | `C:\Users\admin\Downloads\bd_src\pages\p070.png` … `p078.png`（全部逐页比对） |
| 产物 | `C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\02-03.tex` |
| 块首形态 | 续块，直接从 `\srcnum{2.2.3.}` 起（源文首行 `2.2.3. The ∗pseudo-tensor structure.`），本块不写 `\section`（"2.2 复合张量结构"已在 02-02 块 p.67 起节） |
| 块尾 | 源文止于 `…yields an isomorphism (2.2.14.1) Diff_I({F_i},G)_D ≅ P^*_I({F_{iD}},G_D).`，译文止于公式 (2.2.14.1)，与任务书块尾行 `I({FiD}, GD).` 吻合 |

## 二、编号段落清单（12 段，与任务书一致）

| # | 编号 | 位置 | 标题 / 内容 |
| --- | --- | --- | --- |
| 1 | 2.2.3. | p.68 | ∗ 伪张量结构（pseudo-tensor structure），P^*_I 的定义与复合映射，注 (i)(ii)(iii) |
| 2 | 2.2.4. | p.69 | 例 (i) 诱导模上的 ∗ 伪张量结构、Diff_I；(ii) lisse 情形消失；(iii) de Rham DG 代数；练习（锥与 j_!ω_U） |
| 3 | 2.2.5. | p.69 | 嵌入 i: X ↪ Y 与 H^0i_*, H^0i^! 的伪张量函子性 |
| 4 | 2.2.6. | p.69–70 | 张量积映射 ⊗^I_{S,T} 与 α = k[−dim X] 的基变换计算 |
| 5 | 2.2.7. | p.70 | 增广函子（augmentation functor），h_{I,i_0}、Tr_{i_0}、h: M(X)^* → Sh(X)^⊗ |
| 6 | 2.2.8. | p.70–72 | 命题：h 非退化且可靠；证明（α 的单射性 + κ 的构造） |
| 7 | 2.2.9. | p.72 | M(X)^! 对 M(X)^* 的作用，DR_D 与 (2.2.9.2) |
| 8 | 2.2.10. | p.72 | 增强 de Rham 复形、同伦 D_X-平坦消解 P、引理（到群胚的函子平凡）及证明 (i)–(v)、两条注 |
| 9 | 2.2.11. | p.73–74 | dim X = 1 时 DR 的同伦伪张量延拓，\bar{\mathcal E} 与 (2.2.11.1) |
| 10 | 2.2.12. | p.74–75 | 增广复合严格 D_X-operad B^{*!}、⟨ ⟩^I_{S,T}、(2.2.12.1)(2.2.12.2) |
| 11 | 2.2.13. | p.75 | P_I 的存在性与 (2.2.13.1)(2.2.13.2) |
| 12 | 2.2.14. | p.76 | 诱导 D_X-模情形的 Diff_I ≅ P^*_I（2.2.14.1） |

`grep -c '\srcnum'` = **12**，编号顺序与源文逐字一致。

## 三、页标记（9 个）

`% [p.68]` … `% [p.76]`，每页起始一行，位置与源文页边界一一对应。`grep -c '^% \[p\.'` = **9**。

其中两处页边界落在句子／公式中途，均按"页标记独占一行、正文接续"处理，不拆句、不合并：

- p.68 → p.69：页标记落在 2.2.3(iii) 末尾段与 2.2.4 之间（正常段落边界）。
- p.74 → p.75：2.2.12 的长展示式 $(\bigotimes_S\mathcal B^*_{I_s})\otimes\cdots\otimes\omega_X^{\otimes T}=\omega_X^{-|S|+1}$ 跨页，页标记置于 `=\omega_X^{-|S|+1}` 之前，与源文断页位置一致。
- p.75 → p.76：2.2.13 末段与 2.2.14 之间。

## 四、编号公式（16 个，全部用 `\begin{equation*}\tag{…}`）

| 标签 | 内容 | 核对方式 |
| --- | --- | --- |
| (2.2.3.1) | $P^*_I(\{L_i\},M):=\operatorname{Hom}(\boxtimes L_i,\Delta^{(I)}_*M)$ | 页面图 p.68 |
| (2.2.3.2) | $P^*_I(\{L_i\},M)\otimes(\bigotimes_I P^*_{J_i}(\{K_j\},L_i))\to P^*_J(\{K_j\},M)$ | 页面图 p.68 |
| (2.2.4.1) | $\cdot_{\mathcal D}:\mathcal D\mathrm{iff}(X)^*\hookrightarrow\mathcal M(X)^*$ | 页面图 p.69 |
| (2.2.6.1) | $\otimes^I_{S,T}:\bigotimes_S P^*_{I_s}\to P^*_T(\{\bigotimes^!_{I_t}L_i\},\bigotimes^!_S M_s)$ | 页面图 p.69 |
| (2.2.7.1) | $h_{I,i_0}:P^*_I(\{L_i\},M)\otimes h(L_{i_0})\to P^*_{I\setminus\{i_0\}},\ \varphi\otimes\bar l\mapsto\varphi_{\bar l}$ | 页面图 p.70 + 放大 `e1.png` |
| (2.2.7.2) | $\varphi_{\bar l_{i_0}}(\boxtimes_{I\setminus\{i_0\}}l_i)=Tr_{i_0}\varphi(\boxtimes_I l_i)$ | 页面图 p.70 + 放大 `e2.png` |
| (2.2.7.3) | $h:\mathcal M(X)^*\to\operatorname{Sh}(X)^\otimes$ | 页面图 p.70 |
| (2.2.9.1) | $\otimes:\mathcal M(X)^!\otimes\mathcal M(X)^*\to\mathcal M(X)^*$ | 页面图 p.72 |
| (2.2.9.2) | $C\mathcal M(X)^!\to C\mathcal M(X)^*,\ M\mapsto M\otimes DR_{\mathcal D}$ | 页面图 p.72 |
| (2.2.10.1) | $C\mathcal M(X)^*\to C\operatorname{Sh}(X)^\otimes,\ M\mapsto h(M\otimes\mathcal P)$ | 页面图 p.72 |
| (2.2.11.1) | $DR:C\mathcal M(X)^*\otimes\bar{\mathcal E}\to C\mathcal D\mathrm{iff}(X)^*$ | 页面图 p.73 |
| (2.2.12.1) | $M\otimes_{\mathcal D_X}\mathcal B^*_I\xrightarrow{\sim}\Delta^{(I)\cdot}\Delta^{(I)}_*M$ | 页面图 p.75 |
| (2.2.12.2) | $\operatorname{Hom}_{\mathcal D_X^{\otimes I}}(\otimes L_i,M\otimes_{\mathcal D_X}\mathcal B^*_I)\xrightarrow{\sim}P^*_I(\{L_i\},M)$ | 页面图 p.75 |
| (2.2.13.1) | $\mathcal P_I(\{L_i\},M)=\underline{\operatorname{Hom}}_{\mathcal D_X^{\otimes I}}(\bigotimes_k L_i,M\otimes_{\mathcal D_X}\mathcal B^*_I)$ | 页面图 p.75 |
| (2.2.13.2) | $\mathcal P_I(\{L_i\},M)=\underline{\operatorname{Hom}}_{\mathcal D_X^{\otimes I}}(\bigotimes_k L_i,M\otimes_{\mathcal O_X}\mathcal B^*_I)$ | 页面图 p.75 |
| (2.2.14.1) | $\operatorname{Diff}_I(\{F_i\},G)_{\mathcal D}\xrightarrow{\sim}\mathcal P^*_I(\{F_{i\mathcal D}\},G_{\mathcal D})$ | 页面图 p.76 |

其余 6 处展示公式为无编号行间公式（`\[ … \]`）：

1. 2.2.3 的复合 $\boxtimes_J K_j\xrightarrow{\boxtimes\psi_i}\boxtimes_I\Delta^{(J_i)}_*L_i=\Delta^{(\pi)}_*(\boxtimes_I L_i)\xrightarrow{\Delta^{(\pi)}_*(\varphi)}\Delta^{(\pi)}_*\Delta^{(I)}_*M=\Delta^{(J)}_*M$
2. 2.2.3(iii) 的 $P^*_{\tilde I}(\{M_i,F\},G):=\operatorname{Hom}_{\mathcal D_X^{\boxtimes I}\boxtimes\mathcal O_X}((\boxtimes M_i)\boxtimes F,\Delta^{(\tilde I)}_*G)$ 及其后 $\Delta^{(\tilde I)}_*G$ 的展开
3. 2.2.6 的四行 aligned 计算（$\Delta^{(\pi_T)!}(\boxtimes_I L_i)$ 与 $\Delta^{(\pi_T)!}(\boxtimes_S\Delta^{(I_s)}_*M_s)$）
4. 2.2.6 末的 $\bigotimes_S P^*_{I_s}\to\operatorname{Hom}(\boxtimes_I L_i,\boxtimes_S\Delta^{(I_s)}_*M_s)\to\operatorname{Hom}(\boxtimes_T(\bigotimes^!_{I_t}L_i),\Delta^{(T)}_*(\bigotimes^!_S M_s))$
5. 2.2.8 证明开头的 $\alpha$ 映射（**为消除 62pt 溢出，由源文行内式改为展示式，内容未变**，见第七节第 9 条）
6. 2.2.12 的 $(\bigotimes_S\mathcal B^*_{I_s})\otimes_{\mathcal D_X^{\otimes I}}(\bigotimes_T\mathcal B^!_{I_t})=\mathcal O_X^{\otimes S}\otimes_{\mathcal O_X^{\otimes I}}(\mathcal D_X\omega_X^{-1})^{\otimes I}\otimes_{\mathcal O_X^{\otimes I}}\omega_X^{\otimes T}$

本块**无图、无表、无交换图**（源文所有箭头均为行内/行间线性箭头，未使用 tikzcd）。

## 五、脚注（8 条，编号 27–34）

p.70: 27, 28；p.71: 29, 30, 31, 32；p.76: 33, 34。全部译出，编号顺序不变，均用 `\footnote{…}` 就地安置：

- 27：此处把 $P^*$ 视为 étale 拓扑上的层。
- 28：命题的证明备注（诱导情形用左正合性 + 2.2.4(i)；凝聚情形用 2.1.6 引理 (ii)）。
- 29：更精确陈述见 2.2.15。
- 30：$\mathcal D_X^I$ 关于乘法构成半群。
- 31：$\Delta^{(I)*}\mathcal D_{X^I}=\Delta^{(I)*}\mathcal D^{\ell\boxtimes I}=\mathcal D^{\ell\otimes I}$（(2.1.2.4)），另见 2.2.9。
- 32：$R^\ell\to j_*j^*R^\ell$ 给出的同构。
- 33：$\operatorname{Diff}_I$ 层的 $X$-层化版本说明。
- 34：化归到 $F_i=\mathcal O_X$ 的论证。

## 六、术语处理

严格按已冻结的 `工程文件\术语表.tsv`，未改动任何条目。本块首现括注：

| 英文 | 处理 |
| --- | --- |
| pseudo-tensor structure | 伪张量结构（pseudo-tensor structure）（2.2.3 标题处首见括注） |
| compound tensor category | 复合张量范畴（compound tensor category）（p.70 首见括注） |
| augmentation functor | 增广函子（augmentation functor）（2.2.7 标题处首见括注） |
| trace morphism | 迹态射（trace morphism）（p.70 首见括注） |
| groupoid | 群胚（groupoid）（p.72 引理处首见括注） |
| reliable | 可靠的（reliable）（p.71 命题处首见括注） |
| holonomic | 完整（holonomic）（p.69 练习处首见括注） |
| operad | operad（运算元）（p.73 首见括注，其后径用 operad） |

沿用既有条目：D-module → D-模（行文中统一 $\mathcal D$-模、$\mathcal D_X$-模）、coherent → 凝聚的、quasi-coherent → 拟凝聚、induced module → 诱导模、pseudo-tensor functor → 伪张量函子、commutative → 交换、unital → 含幺、DG algebra → DG 代数、resolution → 消解、quasi-isomorphism → 拟同构、homotopically flat → 同伦平坦、Kashiwara 引理（人名保留）、de Rham（保留）、lisse（**保留原文不译**，与 02-02 块一致）。

本块新出现、表中无对应项者，暂定如下（**待术语表补录**）：

| 英文 | 暂定中译 |
| --- | --- |
| enhanced de Rham complex | 增强 de Rham 复形 |
| operad of projections | 投影 operad |
| normalized k-chains | 规范化 $k$-链 |
| classifying simplicial set | 分类单纯集 |
| contractible groupoid structure | 可缩群胚结构 |
| semigroup (with respect to multiplication) | 半群 |
| transposition (of multiples) | 交换两个因子的置换 |
| trivial functor (up to isomorphism) | 平凡函子 |
| ample line bundle | 丰沛线丛 |
| line bundle | 线丛 |
| two term resolution | 两项消解 |
| degree (of graded object) | 次数 |
| quasi-projective | 拟射影 |
| locally projective | 局部投射 |
| diagonal embedding | 对角嵌入 |
| transversality | 横截 |
| base change | 基变换 |
| Lie algebra of vector fields $\Theta_X$ | 向量场 Lie 代数 $\Theta_X$（符号不译） |

## 七、存疑与处理说明

1. **2.2.5「If Y is a closed subscheme」（p.69）**：按上下文（$N_i\in\mathcal M(X)$、$i_*N_i\in\mathcal M(Y)$、$i:X\hookrightarrow Y$）此处显系书误，应为 **X** 是闭子概形。**译文按 $X$ 处理**（"若 $X$ 是闭子概形"），此处与源文字面不一致，特此登记；若统稿要求严格照录，请改回 $Y$。
2. **2.2.10「choosen」（p.72）**：源文拼写错误（应为 chosen），译文按「可选取」处理，不影响数学内容。
3. **脚注 31 的 $i=\Delta^{(I)}$**：源文如此（该处 $i$ 指嵌入 $\Delta^{(I)}$），照录，未改为 $\Delta^{(I)}$ 以免与 (2.1.3.1) 的记法脱节。
4. **$\Delta^{(I)*}$ 与 $\Delta^{(I)\cdot}$ 的区分**：2.2.3(ii) 用 $\Delta^{(I)*}$（层论 $*$-拉回，投射系统），2.2.3(i)(iii)、2.2.8 证明、2.2.12.1 用 $\Delta^{(I)\cdot}$（到对角线的层论限制）。二者在源文中确为不同记号，已照录未统一；若统稿要统一需回原文核定。
5. **$\omega_X^{(1-|I|)}$ 与 $\omega_X^{-|I|}$、$\omega_X^{-|S|+1}$**：2.2.12 中 $\mathcal B^!_I=\mathcal D_X^{\otimes I}\otimes_{\mathcal O_X^{\otimes I}}(\omega_X^{(1-|I|)})$，而同一段的子模写作 $\omega_X^{-|I|}$，末行又作 $\omega_X^{-|S|+1}$。原书如此，照录，未作"统一"。
6. **花体字母族**：源文 operad 用花写体 $B$（本书记号），译文按 `\mathcal{B}` 排；$\mathcal C\mathrm{om}$、$\operatorname{Norm}$ 亦按源文的花体 Com、𝒩orm 近似排为 `\mathcal{C}\mathrm{om}`、`\operatorname{Norm}`。若全书法令要求改用其它字体族，可全局替换。
7. **有限集范畴记号**：源文作 Fraktur S，译文用 `\mathfrak{S}`（2.2.3、2.2.11 两处）。
8. **置换/交错记号**：2.2.12 的乘积号源文用大写 $\Pi$（非 $\prod$），译文照录为 `\Pi`；$\langle\ \rangle^I_{S,T}$（源文 `< >^I_{S,T}`）照录为 `\langle\ \rangle^I_{S,T}`。
9. **2.2.8 证明开头的 $\alpha$ 映射**：源文为行内式，单独成行时溢出 62pt（xelatex 实测 Overfull \hbox 62.08pt），故改为无编号展示式；**文字与公式内容一字未改**，仅换排版形式。改后重编译 0 overfull。
10. **2.2.10「homotopically $\mathcal D_X$-flat non-unital commutative$^{!}$ algebra」**：上标 `!` 属于 `commutative`（指 $!$ 张量结构下的交换性），已排为 `交换$^{!}$ 代数`，未误置到"代数"上。
11. **2.2.7 的上划线记号**：$\bar l\in h(L_{i_0})$ 与 $\varphi_{\bar l}$ 的上划线照录；2.2.8 证明中 $\bar{\mathcal P}$ 表示函子的像，亦照录。
12. **2.2.11 的 $E$ 与 $\mathcal E$**：源文单纯 operad 记 $E$，其规范化链 DG operad 记 $\mathcal E$，商记 $\bar{\mathcal E}$；三者字体不同，已分别排为 `E`、`\mathcal{E}`、`\bar{\mathcal{E}}`。
13. **公式重建方式**：以文本层为主，凡歧义（上下标位置、$\boxtimes$ 的下标、$\Delta^{(\pi)}$ 的 $X^I\hookrightarrow X^J$ 上标、$\alpha$ 的幂次、$pr_{I,i_0\cdot}$ 的下标点）均用 `read_image` 查看页面图，必要时用 PIL（`C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe`）局部放大核对；**p.68–p.76 全部逐页看过**。

## 八、自检结果

```
srcnum: 12       ['2.2.3.' … '2.2.14.']
页标记: 9        ['68','69','70','71','72','73','74','75','76']
Markdown 围栏: 0
\begin/\end: 17 / 17（16 个 equation* + 1 个 aligned）
\tag: 16
$ 计数: 1102（偶数）
花括号: 1135 / 1135（净差 0）
中文字符数: 3321（汉字计数，不含标点与公式）
```

- 无 `\documentclass`、无 `\usepackage`、无 `\newcommand/\def`、无 `\label/\ref/\cite`、无 Markdown 围栏、无反斜杠双写（仅 `aligned` 的行分隔用 `\\`，共 3 处）。
- 每页起始均有 `% [p.印刷页]`，共 9 行，与源文页边界一一对应。
- **编译验证**：用 `\input{preamble.tex}` + `\input{chapters/02-03.tex}` 的临时壳 `xelatex` 编译通过（exit 0，7 页，无 error，**0 Overfull/Underfull**）；临时文件已删除，未污染 `源码` 目录。
- 术语首现括注均已在正文落实；编号与源文完全一致。

## 九、遗留

- 第六节所列 18 条新术语建议补入 `工程文件\术语表.tsv`（本次未改该只读文件）。
- 第七节第 1 条（2.2.5 的 $Y$ → $X$）请统稿确认；若须严格照录原文，改一个字母即可。
- 第七节第 4、5、6 条建议统稿时回原文复核记号族与上标约定。
- 本块无遗留待译内容；块尾公式 (2.2.14.1) 与下一块（02-04，从 2.2.15 起）衔接。
