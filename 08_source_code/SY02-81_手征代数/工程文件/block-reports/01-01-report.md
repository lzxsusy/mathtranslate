# 块 01-01 译稿报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/01-01.txt`（499 行；PDF p.13–20 / 印刷页 p.11–18）
- 输出：`源码/chapters/01-01.tex`（257 行；首行 `\chapter{公理模式}`，其后为章首题词与 `\section{伪张量范畴}`；末句为 p.18「……且 $L\to L^\dagger$ 是 $\cB$ 代数的态射。」）
- 指标：编号段落 16 个（`\srcnum` 实测 16，1.1.1.–1.1.16.，首末对应）；页标记 8 个（p.11–p.18 全覆盖，每页一次）
- 中文字数：3959（仅计 CJK 汉字；含 LaTeX 源码总字符 26608）

## 一、段落清单（源文 → 译文，逐段对应，无合并无省略）

| 源文位置 | 内容 | 译文 |
|---|---|---|
| p.11 | 章首：`CHAPTER 1 / Axiomatic Patterns` | `\chapter{公理模式}` |
| p.11 | 题词（俄文四行，Nakhimov）+ 署名行 + 脚注 †（英译） | `quote`+`flushright`+脚注 1 |
| p.11 | 1.1 节引言 3 段（概念、历史与文献、本节安排） | 3 段 |
| p.11–12 | 1.1.1（$\mathcal S$、$I$-运算、复合映射 (1.1.1.1)）+ (a)(b) + (i)(ii) 公理 + 记号约定（$P_{J/I}$、$P_n$） | 1 段 + 两组 `enumerate` + 2 段 |
| p.12 | 1.1.2（$\Hom(L,M)=P_1$、通常范畴、$(P_I)$ 作函子、平凡伪张量结构） | 2 段 |
| p.12 | 1.1.3（可表的、伪张量积、$\varepsilon_\pi$ (1.1.3.1)、对称幺半特例） | 3 段 + (1.1.3.1) |
| p.12 | 1.1.4（单对象伪张量范畴 = operad，$\cB_n=P_n^{\cB}$） | 1 段 |
| p.13 | Examples (i) 线性序 operad $\Sigma$ (ii) 投影 operad (iii) 树 operad | `\bdhead{例.}` (i)(ii)(iii) |
| p.13 | 1.1.5（伪张量函子、其态射、复合）+ 伴随对 $a$ + 脚注 2 + `\bdhead{练习.}` | 3 段 + 1 式 + 脚注 |
| p.13–14 | 1.1.6 Examples (i) 伪张量子范畴/全伪张量子范畴 + 任意子类 + 注（$\MM^\otimes$ 泛构造）(ii) 可表情形 + 交换图 (1.1.6.1) (iii) $\cB$ 代数/$\cB(\MM)$ (iv) 积 (v) $\cA$-作用 (vi) 交换幺半群 | `\bdhead{例.}` (i)–(vi) + `\bdhead{注.}` + 图 + 脚注 3 |
| p.14–15 | 1.1.7（伪张量 $\cA$-范畴）+ 线性情形 3 段（加性、阿贝尔、$k$-线性）+ $Ass/Com/Lie/Pois$ | 1 段 + 3 段 + 脚注 4 |
| p.15 | 1.1.8 注 (i) 自由 $\cB$ 代数 $\mathcal F_{\cB}(I)$ (ii) $\mathcal{P}ois$ 分次、$\cA ss$ 滤过 | 1 段 + (i)(ii) |
| p.15 | 1.1.9（张量积 $\bigotimes\NN_j$ 及其 $P_I$） | 1 段 + 1 式 |
| p.15 | 1.1.10（$\MM\otimes\LL ie$、$P_I^{\MM\otimes\LL ie}$）+ 引理 + 证明 | 1 段 + 2 式 + `引理.` + `证明.` |
| p.16 | 1.1.11（材料后文不用）+ 二次 operad 预备 2 段 + 二次对偶的构造 + 引理 (1.1.11.1) + 证明 + $\cA=\cB=\mathcal{C}om$ 特例 | 1 段 + 2 段 + 4 式 + `引理.` + `证明.` + 1 段 |
| p.16 | 1.1.12 注（由 $\MM\otimes\LL ie$ 重构 $\MM$ 的张量结构） | 1 段 + 4 式 |
| p.17 | 1.1.13（严格 $R$-operad）+ (1.1.13.1)(1.1.13.2) + `注.` (i)(ii) | 3 段 + 2 式 + 注 |
| p.17 | 1.1.14 例（余交换 Hopf 代数 $\Rightarrow\cB^R$） | `\bdhead{例.}` + 1 式 |
| p.17 | 1.1.15（层化、伪张量范畴层） | 1 段 |
| p.18 | 1.1.16 超约定：超对象 2 段 + DG 超对象 + $\MM^{s\Z}$ 2 段 + 伪张量超结构 2 段 + `\bdhead{记号.}`（$L^\dagger$、$k^\dagger$） | 8 段 + 2 式 + 脚注 5、6 |

脚注共 6 条：题词 1 条（原书 †，译文按连续编号作 1）+ 正文 5 条（原书 1–5）。故正文脚注号较原书整体后移 1，已在下文第四节说明。

## 二、公式清单

编号式 6 个，均用 `equation*` + `\tag`：

- (1.1.1.1) `P_I({L_i},M) × ∏_I P_{J_i}({K_j},L_i) → P_J({K_j},M)`，`(φ,(ψ_i)) ↦ φ(ψ_i)`
- (1.1.3.1) `ε_π: ⊗_J K_j → ⊗_I(⊗_{J_i} K_j)`
- (1.1.6.1) 交换图（tikzcd）：`⊗_J τ(K_j) →^ν_J τ(⊗_J K_j)`，`↓ε_π^N`，`↓τ(ε_π^N)`，`⊗_I(⊗_{J_i}τ(K_j)) →^{⊗_Iν_{J_i}} ⊗_I τ(⊗_{J_i}K_j) →^{ν_I} τ(⊗_I(⊗_{J_i}K_j))`
- (1.1.11.1) `𝒜(ℳ⊗ℬ) = (𝒜•ℬ^!)(ℳ) = ℬ^!(ℳ⊗𝒜^!)`
- (1.1.13.1) `P_I^*({L_i},M) := Hom_{modR^{⊗I}}(⊗L_i, M⊗_R ℬ_I)`
- (1.1.13.2) `P_I^!(D,{C_i}) := Hom_{Rmod}(D, ℬ_I⊗_{R^{⊗I}}(⊗_I C_i))`

未编号式 20 个（`\[ \]` 20 对）：1.1.1(a) 的 `P_I^{ℳ}({L_i},M)=P_I({L_i},M)`；1.1.5 的 `a`；1.1.6(i) 的 `P_I^{𝒯}⊂P_I^{ℳ}`；1.1.6(v) 的两个（`(A_1⊗A_2)⊗M ≅ A_1⊗(A_2⊗M)`、`P_I^{ℳ}({M_i},N)→P_I^{ℳ}({A_i⊗M_i},(⊗A_i)⊗N)`）；1.1.8 的 `ℬ_I→ℱ_ℬ(I)`；1.1.9 的 `P_I({⊗N_{j_i}},⊗K_j):=⊗_{j∈J}P_I^{N_j}(...)`；1.1.10 的 `P_I^{ℳ⊗ℒie}` 与证明中 `P_2^{ℳ⊗ℒie}(M)=P_2^{ℳ}(M)⊗ℒie_2`、`[e_1,[e_2,e_3]]+[e_3,[e_1,e_2]]+[e_2,[e_3,e_1]]=0`；1.1.11 的 `Hom(𝒜,𝒫^quad)→Hom(𝒜,𝒫)`、证明中 `Hom(𝒜,𝒫⊗ℬ)→Hom(𝒜•ℬ^!,𝒫)` 与 `Hom(𝒜_2,(𝒫⊗ℬ)_2)=𝒜_2^!⊗𝒫_2⊗ℬ_2=Hom((𝒜•ℬ^!)_2,𝒫_2)`；1.1.12 的 4 个（复合、和映射、`K` 的复合）；1.1.14 的复合映射；1.1.16 的 `P_I({V_i⊗L_i},U⊗M)` 与 `P_I({L_i[a_i]},M[b])` 等。

逐条对页面图（`bd_src/pages/p013.png`–`p020.png`，1275×1650）核对；源文文本层上下标掉行、分式散开处（如 (1.1.11.1) 的 `𝒜(ℳ⊗ℬ)=(𝒜•ℬ^!)(ℳ)`、1.1.14 的大复合映射、1.1.16 的 `Hom(M,N)^i=∏Hom(M^a,N^{a+i})`）均裁剪放大后照录。

## 三、术语处理

冻结术语按 `术语表.tsv` 照用（pseudo-tensor category 伪张量范畴、pseudo-tensor functor 伪张量函子、pseudo-tensor product 伪张量积、operad 保留并从「operad（运算元）」起首现、representable 可表的、symmetric monoidal 对称幺半、colored operad 有色 operad、monoid 幺半群、graded 分次的、filtration 滤过、flat 平坦、cokernel 余核、Hopf algebra 保留、Grothendieck topology 保留）。块内 `\term` 首次出现 1 处：pseudo-tensor category。

本块首次出现、术语表未收的处理（建议入表）：

| 英文 | 译法 | 备注 |
|---|---|---|
| endooperation | 自运算 | 1.1 引言 |
| I-operation | $I$-运算 | 1.1.1(a) |
| composition map | 复合映射 | |
| one element set | 单元素集 | |
| surjective map | 满射 | |
| trivial pseudo-tensor structure | 平凡伪张量结构 | 1.1.2 |
| pseudo-tensor extension | 伪张量扩张 | 1.1.5 |
| adjoint pair / left adjoint | 伴随对 / 左伴随 | 1.1.5 |
| pseudo-tensor subcategory | 伪张量子范畴 | 1.1.6(i) |
| full pseudo-tensor subcategory | 全伪张量子范畴 | 1.1.6(i) |
| operad of linear orders | 线性序 operad | 1.1.6 例 (i) |
| operad of projections | 投影 operad | 例 (ii) |
| operad of trees | 树 operad | 例 (iii) |
| B algebra | $B$ 代数 | 1.1.6(iii) |
| A-action | $A$-作用 | 1.1.6(v) |
| additive / abelian（伪张量 $k$-范畴） | 加性的 / 阿贝尔的 | 1.1.7 |
| k-envelope | $k$-包络 | 1.1.7 |
| multiplicity free monomial | 重数自由单项式 | 1.1.8(i) |
| decreasing filtration | 递减滤过 | 1.1.8(ii) |
| quadratic operad / quadratic dual | 二次 operad / 二次对偶 | 1.1.11 |
| strict R-operad | 严格 $R$-operad | 1.1.13 |
| cocommutative Hopf algebra structure | 余交换 Hopf 代数结构 | 1.1.14 |
| sheaf of categories / sheaf of pseudo-tensor categories | 范畴层 / 伪张量范畴层 | 1.1.15 |
| gluing property | 粘合性质 | 1.1.15 |
| super object / super complex | 超对象 / 超复形 | 1.1.16 |
| DG super category | DG 超范畴 | 1.1.16 |
| Koszul rule of signs | Koszul 符号规则 | 1.1.16 |
| multiplicity（重数）/ cyclic transposition | 重数 / 循环置换 | 1.1.12 |
| associativity / commutativity constraint | 结合约束 / 交换约束 | 1.1.12 |
| multicategories / multilinear categories | 多重范畴 / 多线性范畴 | 1.1 引言（原文 [La]、[Li][B2]） |

## 四、与源文的不一致 / 存疑点

1. **1.1.9 的指标**：原文排版作 `P_I({⊗N_{j_i}},⊗K_j):=⊗_{k,j}P_I^{N_j}(...)`，下标「k,j」在文中无对应量，按上下文（`j∈J`、`j_i∈J_i`）译为 `\bigotimes_{j\in J}`。属排版讹误，非改义。
2. **p.15 疑似原文笔误**：`they give rise, respectively, to associative, commutative and associative, Lie, and Poisson algebras`，第二个 `and associative` 并列不通，按 `commutative associative` 处理，译作「结合代数、交换代数、李代数与 Poisson 代数」。
3. **p.18 拼写**：`naturally a comutative DG k-algebra` → 按 `commutative` 译。
4. **p.13 疑似原文笔误**：`for any L_i, M ∈ 𝒫` 中的 `𝒫` 应为子范畴 `𝒯`，译文作 `\mathcal T`。
5. **p.14 疑似原文笔误**：`So if a A is a ℬ algebra in 𝒜` 多一冠词，按 `A` 译。
6. **题词**：原文为俄文，正文按原书脚注英译转译；脚注以「【原书脚注】」保留英文原句并附中译，以免读者无从核对。
7. **脚注编号**：题词脚注在原书为 †，译文统一用阿拉伯数字连续编号，故正文 5 条脚注的编号由 1–5 变为 2–6（内容与位置不变）。若 Lead 希望严格复刻 †，需在 `preamble.tex` 层面给出 `\fnsymbol` 机制，本块不宜私设。
8. **1.1.14 的 $!$ 结构**：原文 `Note that the ! pseudo-tensor structure coincides with ...`，句首即数学符号「!」，译文照录（`注意 $!$ 伪张量结构与 …`），未改写为「§! 伪张量结构」之类。
9. **1.1.16 的 $k[-1]$ 说明**：原文 `the commutative graded Lie super algebra k[−1]`，其中「commutative」指括号平凡的（交换的）分次李超代数，译文照字面作「交换分次李超代数」，未改作「阿贝尔」。
10. **1.1.13 的 $P^!_\cdot$**：原文 `P^!_·(D,{C}) = Hom_{Rmod}(D,C) (= Hom_{Rmod°}(C,D))`，下标为「·」，译文中以 `P^!_\cdot` 照排。

## 五、图表

本块 1 张交换图 (1.1.6.1)，已用 `tikzcd` 复原（3 行 × 2 列，左列 `⊗_Jτ(K_j) → ⊗_I(⊗_{J_i}τ(K_j)) → ⊗_Iτ(⊗_{J_i}K_j)`，右列 `τ(⊗_JK_j) → τ(⊗_I(⊗_{J_i}K_j))`，箭头标注 `ν_J`、`ε_π^{N}`、`⊗_Iν_{J_i}`、`τ(ε_π^{N})`、`ν_I`），编译后位置与编号 (1.1.6.1) 均正常。无 `% DIAGRAM-MISSING`。

## 六、自检

- `\srcnum` 计数：16（= 任务书指标；1.1.1.–1.1.16.）
- 页标记：`% [p.11]` … `% [p.18]` 共 8 个，每页恰 1 个，覆盖任务书 p.11–p.18；落点按印刷页首行（p.12 在 1.1.1(b) 前、p.13 在 1.1.6 例前、p.14 在 1.1.6(ii) 前、p.15 在「具体说来，伪张量 $k$-范畴…」前、p.16 在 1.1.11 的段落中间、p.17 在 1.1.13 的 `J↠I` 后、p.18 在 1.1.16 的 $M[1]$ 定义处）
- 反斜杠：全部单写（`grep '\\\\[a-zA-Z]'` 无命中），无 Markdown 围栏、无 preamble
- 结构：`equation*` 6 对、`\[ \]` 20 对、`tikzcd` 1 对、`enumerate` 2 对、`quote`/`flushright` 各 1 对；花括号 357/357 平衡；`$` 1054（偶）；`\bdhead` 10 处（定义×1、例×1、练习×1、注×2、引理×2、证明×2、记号×1），另有行内加粗引导词 5 处（例×2、注×2、超约定×1）——用于紧接 `\srcnum` 的段落，若用 `\bdhead`（其定义含 `\par`）会把编号与引导词拆成两段，故改 `\textbf{…}\hspace{0.5em}` 保持同段
- 未编号小节：Definition./Examples./Exercise./Remark./Lemma./Proof./Notation. 全部译出，无遗漏；1.1.1 的 (a)(b)(i)(ii)、1.1.6 的 (i)–(vi)、1.1.8 的 (i)(ii)、1.1.13 注的 (i)(ii) 逐条对应
- 编译：以 `preamble.tex` + 本块单独编译（xelatex，两遍），**exit 0，7 页，0 错误、0 Missing character、0 Overfull/Underfull**；逐页渲染核对排版（页 1–7）
- **环境问题（需 Lead 处理，与 01-02 报告一致）**：本机 `fontset=fandol` 的 CJK 字体不被 dvipdfmx 嵌入，`pdftoppm`/`pdftotext` 下汉字整段消失（仅余公式与空白），此为全局 preamble/工具链问题，**不是本块 .tex 的问题**；本块 .tex 不含任何字体设定
