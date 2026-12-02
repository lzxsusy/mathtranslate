# 块 01-02 译稿报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/01-02.txt`（449 行；PDF p.20–28 / 印刷页 p.18–26）
- 输出：`源码/chapters/01-02.tex`（221 行；首行 `\section{补充}`，末行为 p.26 的 `注意 P^{*!}_{I,·}=P^*_I，P^{*!}_{·,J}=P^!_J。`）
- 指标：编号段落 23 个（`\srcnum` 实测 23）；页标记 9 个（p.18–p.26 全覆盖）
- 中文字数：3535（仅计 CJK 汉字；含 LaTeX 源码总字符 19667）

## 一、段落清单（源文 → 译文，逐段对应，无合并无省略）

| 源文位置 | 内容 | 译文 |
|---|---|---|
| p.18 | 1.2 节引言（本节是 1.1 的续篇，后续各小节的安排） | 1 段 |
| p.18–19 | 1.2.1 首段 + (1.2.1.1) + 「自然」性 + 内蕴 𝒫-对象 + 内蕴对象的函子性 | 2 段 + (1.2.1.1) |
| p.19 | 1.2.2（内蕴函子性）+ (1.2.2.1) + 结合性一句 | 2 段 + (1.2.2.1) |
| p.19 | Example（ℰnd L 是幺半群） | `\bdhead{例.}` |
| p.19 | 1.2.3（𝒫* 的显式 X）+ (i)(ii) 同构条件 | 1 段 + (i)(ii) |
| p.19 | 1.2.4（增广伪张量结构 = 𝒮̂ 替换 𝒮）+ Examples (i)(ii)（张量范畴、Σ^ 与平凡 operad） | 1 段 + `\bdhead{例.}` (i)(ii) |
| p.20 | 1.2.5 + (1.2.5.1)(1.2.5.2) + 相容性 (i)(ii) 两条 + 态射定义 | 4 段 + 2 式 |
| p.20 | Remark（子函子、h(M)≡∅）+ Definition（非退化） | `\bdhead{注.}`、`\bdhead{定义.}` |
| p.20 | 1.2.6（h = 𝒫_∅）+ Lemma（一一对应） | 1 段 + `\bdhead{引理.}` |
| p.20–21 | 1.2.7 + (1.2.7.1) + h_n 公式 + (1.2.7.2) + 增广意义下的内蕴对象 | 4 段 + 3 式 |
| p.21 | 1.2.8（增广伪张量函子）+ Examples（Σ^-代数=半群、𝒜ss^、𝒞om^、单位元 1_A）+ Remark（1_A 是单位） | 1 段 + `\bdhead{例.}` + `\bdhead{注.}` |
| p.21 | 1.2.9（增广严格 R-operad）+ (1.2.9.1) + 结构态射 + ℬ^=𝒫*^(R)=𝒫!^(R) | 3 段 + (1.2.9.1) |
| p.22 | 1.2.10（余交换 Hopf 代数 → ℬ^{R^}，h=k，用余单位） | 1 段 |
| p.22 | 1.2.11（𝒜-作用）+ (a)(b) + 化归为 𝒫̃_I 的表述 + 改写为 k-线性 + Remark（张量范畴情形）+ 𝒜 模 operad | 3 段 + (a)(b) |
| p.22 | 1.2.12 Examples (i) 𝒜^m (ii) Σ^m 与 Σ^m_ℓ/Σ^m_r (iii) ∏^0_I 𝒞_i | `\bdhead{例.}` (i)(ii)(iii) |
| p.22–23 | 1.2.13（L:=τ(•)、M:=τ(*)、作用映射 𝒞_I→𝒫_Ĩ）+ 𝒞(ℳ) 与 ℳ(L) + Example（ℰnd L 是 Σ^m_ℓ-模） | 3 段 + `\bdhead{例.}` |
| p.23 | Variant（𝒫 带 ℳ-作用 𝒟，𝒫(L)=𝒫(L,𝒞,𝒟)） | `\bdhead{变体.}` |
| p.23 | 1.2.14 + Lemma（阿贝尔情形）+ 关于 𝒫(L,𝒞,𝒟) 的类似陈述 | 1 段 + `\bdhead{引理.}` + 1 段 |
| p.23 | 1.2.15 Examples (i) ℒie/ℬ^m (ii) 𝒜ss 与双模/左模/右模 | `\bdhead{例.}` (i)(ii) |
| p.23 | 1.2.16（𝒞(L)）+ (1.2.16.1) + 生成元与关系 + õ: Sets_LC→𝒞(L)mod + k-线性版本（包络代数） | 4 段 + (1.2.16.1) |
| p.23–24 | 1.2.17（𝒞(h(L))-作用）+ (1.2.17.1) | 1 段 + (1.2.17.1) |
| p.24 | 1.2.18（L-相容运算）+ 未编号式 + 脚注 6 + 𝒫_{LI} + h^L + 𝒫^{h(L)} + (1.2.18.1) + 末段（ℬ-代数 = 带导子作用） | 3 段 + 1 式 + 2 编号式 + 脚注 |
| p.25 | 横截/互补定义（\term 首现） | 1 段 |
| p.25 | 1.3.2 Proposition (i)(ii) + Proof (i)(ii) | `\bdhead{命题.}` + `\bdhead{证明.}` |
| p.25 | 1.3.3 Corollary (a)(i)(ii)(b) | `\bdhead{推论.}` |
| p.25 | 1.3.4（⟨F,G⟩ 与 k-线性版本 ⟨F,G⟩_k） | 2 段 |
| p.25–26 | 1.3.5 + (1.3.5.1) + 复合映射 + p.26 的 `𝒫^{*!}_{I,·}=𝒫^*_I, 𝒫^{*!}_{·,J}=𝒫^!_J` | 2 段 + (1.3.5.1) + 1 式 |
| p.26 | 1.3.6、1.3.7（定义的两个交换图） | **不在本块**：源文 chunk 在 1.3.5 末截断，故未译入 |

脚注：仅 1 条（原书脚注 6，·_N ∈ 𝒫_2({L,N},N)、·_{M_i} ∈ 𝒫_2({L,M_i},M_i) 为 L-作用）。

## 二、公式清单

编号式 11 个，均用 `equation*` + `\tag`：

- (1.2.1.1) `κ=κ_J(ε):𝒫_J({A_j},X)→𝒫_{J⊔I}({A_j,L_i},M)`，`κ(φ):=ε(φ,id_{L_i})`
- (1.2.2.1) `c∈𝒫_Ĩ({𝒫_I({L_i},M),𝒫_{E_i}({K_e},L_i)},𝒫_E({K_e},M))`
- (1.2.5.1) `h:ℳ→Sets`
- (1.2.5.2) `h_{I,i_0}:𝒫_I({L_i},M)×h(L_{i_0})→𝒫_{I∖{i_0}}({L_i},M)`
- (1.2.7.1) `h_I:𝒫_I({L_i},M)→Hom(⊗_I h(L_i),h(M))`
- (1.2.7.2) `h̄:h(𝒫_I({L_i},M))→𝒫_I({L_i},M)`，`λ↦h_{Ĩ,·}(ε_{I,{L_i},M},λ)`
- (1.2.9.1) `h^*(M):=M⊗_R h`，`h^!(D):=Hom_{Rmod}(D,h)`
- (1.2.16.1) `((ℓ_j),φ_1(φ_2,ψ_i))=((ψ_i(ℓ_j)_{j∈J_i},φ_1)·((ℓ_j)_{j∈J_·},φ_2))`
- (1.2.17.1) `ℳ(L,𝒞)→𝒞(h(L))-模（在 ℳ 中）`
- (1.2.18.1) `ℳ(L)→h(L)-模（在 ℳ 中）`
- (1.3.5.1) `𝒫^{*!}_{I,J}({L_i},{M_j}):=⟨𝒫^*_I({L_i},·),𝒫^!_J(·,{M_j})⟩`

未编号式 8 个：1.2.5(i) 的 h_{J,j_0} 两条恒等式、1.2.5(ii) 的两条、1.2.7 的 h_n 公式、1.2.18 的 L-相容性式、1.3.1 的 Q(I)_{≤S}/Q(I)_{≥S} 等同、1.3.5 的复合映射。

公式逐条对页面图（`bd_src/pages/p020.png`–`p028.png`，1275×1650）核对；源文文本层错位严重（上下标掉行、分式散开），凡不确定处（如 (1.2.5.2) 的 h_{I,i_0} 定义域、1.2.9 的 R^{⊗I∖{i_0}}-线性、(1.3.5.1) 的 ⟨⟩ 配对）均裁剪放大后照录。

## 三、术语处理

冻结术语按 `术语表.tsv` 照用（chiral algebra 手征代数、pseudo-tensor category 伪张量范畴、pseudo-tensor functor 伪张量函子、operad 保留、module operad 模 operad、enveloping algebra 包络代数、augmented 增广、representable 可表的、monoidal 幺半）。

本块首次出现、术语表未收的处理（建议入表）：

| 英文 | 译法 | 备注 |
|---|---|---|
| complement(s)（1.2 节标题） | 补充 | 任务书给定 |
| compound tensor category | 复合张量范畴 | |
| compound pseudo-tensor category / structure | 复合伪张量范畴 / 复合伪张量结构 | |
| inner object / inner Hom | 内蕴对象 / 内蕴 Hom | |
| augmentation functor | 增广函子 | |
| augmented operad | 增广 operad | |
| non-degenerate | 非退化 | |
| unit element | 单位元 | |
| L-compatible operation | L-相容运算 | |
| L-linear operation | L-线性运算 | |
| invariants | 不变量 | h(M)^{h(L)} |
| transversal | 横截 | 首现用 `\term` |
| complementary | 互补 | 首现用 `\term` |
| quotient（等价关系） | 商 | S 是 I 的商 |
| lattice | 格 | |
| support / tree / forest | 树 / 森林 | 1.3.2(ii) |
| Euler characteristic | 欧拉示性数 | 证明 (ii) |
| diagonal subspace | 对角子空间 | 1.3.2(i) |
| transpose（^tφ） | 转置 | 写作 `{}^t\varphi` |
| identification | 等同 | |
| wreath/plain category | 通常范畴 | plain category |
| A-module operad | A 模 operad | |
| two-sided module | 双模 | 1.2.15(ii) |
| derivation | 导子 | |
| counit | 余单位 | 1.2.10 的 ε:R→k |

## 四、与源文的不一致 / 存疑点

1. **块界**：源文 chunk 在 1.3.5 末（p.26 首行）截断，故 1.3.6「复合伪张量结构的定义」与其两个交换图（pp.26）不在本块，未译入。若 01-03 从 1.3.6 起译，两块可无缝衔接。
2. **1.2.18 疑似原文笔误**：原文作 "It is easy to see that composition of L-linear operations is L-linear."，按上下文（紧接 "Therefore 𝒫_{LI} is a pseudo-tensor structure on ℳ(L)"）此处应为 "L-compatible"。译文照字面作「L-线性运算的复合是 L-线性的」，未擅自改字，特此标注。
3. **p.21 的 h_n 公式**：原文末项作 `(...),a_{n-1})a_n`（以乘法记号 a_n 收尾，而非再写一次 h_{…}），译文照录。
4. **1.3.3(ii) 表述含混**：原文 "the pair T,J ∈ Q(I) is transversal as well as inf{T,J},S ∈ Q(J)" 语法不完整，译文按字面作「配对 (T,J)∈Q(I) 以及 (inf{T,J},S)∈Q(J) 也都是横截的」。
5. **1.2.5 的 Maps**：`h_{I,i_0}` 单射性中的 Maps 保留为 `\mathrm{Maps}`（原书即为罗马体 Maps，非 Hom）。
6. **记号照录**：`Ĩ := I ⊔ ·`、`V^·`（对角）、`ℳ^∘`、`Σ^m_{ℓ I}`/`Σ^m_{r I}`、`∏^0_I`、`ℬ^{R^}` 均按原书排版，未作「规范化」。
7. **1.2.16.1 的积**：原文以 `·` 表示 𝒞(L) 中的乘法，译文保留中点。
8. **1.2.17 的作用式**：`h_I(a_I(φ))(ℓ_i) ∈ End M` 中 `a_I` 为原书记号（作用映射），照录未改动。

## 五、图表

本块无插图。两个交换图（1.3.7 的相容性公理 (i)(ii)）属于 1.3.6–1.3.7，不在本块范围内，故本块无 tikzcd，也不需要 `% DIAGRAM-MISSING`。

## 六、自检

- `\srcnum` 计数：23（= 任务书指标 23；1.2.1–1.2.18 共 18 个 + 1.3.1–1.3.5 共 5 个）
- 页标记：`% [p.18]` … `% [p.26]`，共 9 个，覆盖任务书 p.18–p.26；位置按印刷页首行落点（p.19 在 (1.2.1.1) 前、p.20 在 1.2.5 前、p.22 在 1.2.10 前、p.26 在末句「注意 …」前）
- 反斜杠：全部单写（无 `\\section` 一类双写），文件内无 Markdown 围栏
- 环境配平：`equation*` 11 对、`\[ \]` 8 对、花括号 740/740；`\bdhead` 19 处（例×6、注×3、定义、引理×2、变体、命题、证明、推论）
- 未编号小节：Lemma./Proof./Remark./Example./Variant./Definition./Proposition./Corollary. 全部译出，无遗漏
- 编译：在本机以 `preamble.tex` + `\chapter{公理模式}` + 本块单独编译，xelatex 两遍 **exit 0，7 页，0 错误、0 缺字（Missing character）、0 Overfull/Underfull**
- **环境问题（需 Lead 处理）**：本机 MiKTeX 下 `fontset=fandol` 的 CJK 字体**不被 dvipdfmx 嵌入** —— `pdffonts` 只列出 LMRoman/CM 系列，`pdftotext` 报 `Missing language pack for 'Adobe-GB1'` 与 `Unknown font tag 'F5'`，PDF 中汉字整段消失（仅剩公式与空白）。用最小文档 `\documentclass[fontset=fandol]{ctexbook}` + 「中文测试」复现；换成 `fontset=windows` 后 SimSun 正常嵌入、文字可提取。仓库现有 `源码/main.pdf`（19:36 构建）同样无任何 CJK 字体，故此为全局 preamble/工具链问题，**不是本块 .tex 的问题**。建议 Lead 把 `preamble.tex` 第 5 行 `fontset=fandol` 改为 `fontset=windows`（或改用 fandol 的 TTF/换 fc-list 中可嵌入的中文字体）后重建。本块 .tex 不含任何字体设定，无需改动。
