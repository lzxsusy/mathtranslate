# 块 00-01 译稿报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/00-01.txt`（440 行；PDF p.3–9 / 印刷页 p.1–7）
- 输出：`源码/chapters/00-01.tex`（157 行；首行 `\frontchapter{导言}{intro}`，末行到 p.7 脚注 4 的 "care of its infrared behavior."）
- 指标：编号段落 0 个（`\srcnum` 应为 0，实测 0）；页标记 7 个（p.1–p.7 全覆盖）
- 中文字数：4189（仅计 CJK 汉字）

## 一、段落清单（源文 → 译文，逐段对应，无合并无省略）

| 源文位置 | 内容 | 译文 |
|---|---|---|
| p.1 | 俄文题词（3 行）+ 署名行 + † 脚注 | 题词正文译成中文，署名行保留转写，† 脚注照译（见下文「存疑点 1、2」） |
| p.1 | 0.0（2 段） | `\bdhead{0.0.}` 2 段 |
| p.1 | 0.1 首段 + (0.1.1) + 3 段说明 | 4 段 + (0.1.1) |
| p.2 | (0.1.2)(0.1.3)(0.1.4) 及其间说明（4 段） | 照译 |
| p.2 | 代数观点 2 段（A 的一般定义 + 生成元与关系） | 2 段 |
| p.2 | 「局部 Poisson 括号」用 A 表述 + (0.1.5) + V 的两种解释 + (0.1.6) | 照译 |
| p.2 | (0.1.5) 的性质 + 几何改写 + (0.1.7) + ⊠ 的定义 | 3 段 |
| p.3 | 0.1 续（对任意光滑簇有意义 / 需要在 D_X-模范畴做多线性代数） | 2 段 |
| p.3 | Remarks (i)(ii) | `\bdhead{注.}` + (i)(ii) 两段 |
| p.3 | 0.2（3 段：ℳ^ℓ(X)、标准例子、无对偶的缺陷） | 3 段 |
| p.3 | 0.3 首段 + (0.3.1) + ∗I-运算及其复合（含脚注 2） | 2 段 + (0.3.1) |
| p.4 | 0.3 续（伪张量结构、operad、Lie* 代数、h(M)） | 4 段 |
| p.4 | 0.4（左右 D-模等同、⊗^!、⊗^{I,J}_{i_0,j_0} 图式、复合张量结构） | 3 段 + 1 个未编号长式 |
| p.4 | 0.5（互补性原则、Lie(G) 例子、对偶恒等式） | 3 段 |
| p.5 | 0.6（Coisson 代数 = 复合设定下的 Poisson 代数） | 1 段 |
| p.5 | 0.7（归纳仿射归纳概形 ⟨𝒴⟩、形式去心圆盘、r_x、量子化后零纤维→哈密顿约化、H^ch_0） | 4 段 |
| p.5 | 0.8（两种进路、j^{(I)}、P^{ch}_I、手征伪张量结构、手征代数定义） | 3 段 + (0.8.1) |
| p.5 | 0.9 首段 + (0.9.1) + 说明 | 2 段 + (0.9.1) |
| p.6 | 0.9 续（参数族 A_t、{ } := (t^{-1}[ ]_{μ_t})|_{t=0}、手征结构是复合张量结构的量子化） | 3 段 |
| p.6 | 0.9 续（Coisson 量子化的困难、线性括号、手征包络、mod t^2、[Tam1]、手征世界与结合代数的平行） | 2 段 |
| p.6 | 0.10（手征同调 H^ch_i、共形块、A^as_x、r_x、经典极限） | 2 段 |
| p.6 | 0.11（"交换代数"进路、ℛ(X)、因子化代数、手征乘积的复合式、张量范畴） | 5 段 + 1 个未编号复合式 |
| p.7 | 0.12（de Rham 同调、DG 手征代数、C^ch(X,A)_{𝒫𝒬}、BV 结构、Quillen 模型范畴的局限，含脚注 4） | 4 段 |
| p.7 | 0.13（ope、Δ̂_*A^ℓ、形式幂级数、Δ̃_*A^ℓ、粘合同构、Lie* 括号 = ope 的极点部分） | 6 段 |

脚注：†（题词）、1（共形场论的纯全纯部分）、2（改用右 D-模的理由）、3（"动态"与"静态"两种观点）、4（𝒫 解紫外问题、𝒬 管红外行为）——全部译出，编号与原书一致。

## 二、公式清单

编号式 10 个，均用 `equation*` + `\tag`：

- (0.1.1) `{u(x),u(y)}=\sum_{i=1}^n \varphi_i(x,u(x),u'(x),\dots)\delta^{(i)}(x-y),\ \varphi_i\in A`
- (0.1.2) (0.1.3)（对 i,j 求和，含 ∂_x^i∂_y^j 与 ψ^{f,g}_{ij}∈A）
- (0.1.4) `(\partial_x+\partial_y)(a\delta)=(\partial_x a)\cdot\delta`
- (0.1.5) `A\otimes_{\C}A\to V`
- (0.1.6) `f(x,y)\cdot(a\delta)=(f(x,x)a)\cdot\delta`
- (0.1.7) `\cA\boxtimes\cA\to\Delta_*\cA`
- (0.3.1) `P_I^*(\{L_i\},M):=\Hom(\boxtimes L_i,\Delta^{(I)}_*M)`
- (0.8.1) `P_I^{ch}(\{L_i\},M):=\Hom(j^{(I)}_*j^{(I)*}\boxtimes L_i,\Delta^{(I)}_*M)`
- (0.9.1) `0\to\Hom(A^{\ell\otimes2},A^\ell)\to P_2^{ch}(\{A,A\},A)\to P_2^*(\{A,A\},A)`

未编号式 3 个：p.4 的 `\otimes^{I,J}_{i_0,j_0}` 映射式（无编号显示式，单行，非 tikzcd）；p.6 因子化代数的复合（同样用无编号显示式）；p.6 的 `\{\ \}:=(t^{-1}[\ ]_{\mu_t})|_{t=0}` 为行内公式。

公式逐条对 page 图（p003–p009，1275×1650）核对过：上下标位置、⊗ 的下标 C、δ 与 δ^{(i)} 的区别、Δ_* 与 Δ^! 的方向、j^{(I)}_*j^{(I)*} 的星号次序均已照录。

## 三、术语处理

冻结术语按 `术语表.tsv` 照用（chiral algebra 手征代数、coisson algebra Coisson 代数、factorization algebra 因子化代数、pseudo-tensor/compound tensor 伪张量/复合张量、Lie* algebra Lie*-代数、operad（运算元）、ope 保留、conformal block 共形块、Ran space ℛ(X) 保留记号等）。

本块新出现、术语表未收的处理（建议入表）：

| 英文 | 译法 | 备注 |
|---|---|---|
| coisson bracket | Coisson 括号 | 与 coisson algebra 一致 |
| compound tensor category / structure | 复合张量范畴 / 复合张量结构 | |
| pseudo-tensor structure | 伪张量结构 | |
| ∗I-operations | *I-运算 | 星号保留，中文「运算」 |
| chiral I-operations | 手征 I-运算 | |
| Lie* algebroid | Lie*-代数胚 | |
| space of classical fields | 经典场空间 | |
| local Poisson bracket | 局部 Poisson 括号 | |
| sheaf of middle de Rham cohomology | 中间 de Rham 上同调的层 | |
| compound Poisson | 复合 Poisson | 与 "chiral Poisson"（手征 Poisson）并列 |
| D_X-scheme | D_X-概形 | |
| ind-affine ind-scheme | 归纳仿射归纳概形 | |
| formal punctured disc | 形式去心圆盘 | |
| momentum map | 矩映射 | |
| Hamiltonian reduction | 哈密顿约化 | |
| hamiltonian vector fields | 哈密顿向量场 | 原文小写，译文统一 |
| factorization algebra structure | 因子化代数结构 | |
| unit section | 单位截面 | |
| configuration of n points | n 个点的构型 | |
| chiral chain complex | 手征链复形 | |
| gluing isomorphism | 粘合同构 | |
| polar part | 极点部分 | Lie* 括号 = ope 的极点部分 |
| comeuppance | 代价 | 原文戏谑，译作「代价在于……」 |
| contractible | 可缩的 | |

## 四、与源文的不一致 / 存疑点

1. **题词（西里尔字母）**：底本 p.1 题词为俄文。按体例题词正文译成中文；署名行原作 `Анон., «Акт экспертизы», ок. 1956.`，但工程主字体 Latin Modern（lmroman10-italic / -regular）**不含西里尔字形**，实测产生 114 条 `Missing character`。故署名行改用底本 PDF 文本层自带的拉丁转写 `Anon., ``Akt \`ekspertizy'', ok. 1956.`（与 `chunks_v2/00-01.txt` 第 6 行一致）。若后续改用含西里尔的字体（如 Noto Serif），可一行改回原文。
2. **题词脚注标记**：原书用 †，与正文脚注 1–4 分开编号。译文用 `\textsuperscript{\dag}\footnotetext`（局部重定义 `\thefootnote` 为 `\dag` 并把 `footnote` 计数器归零），以保证后文脚注仍是 1–4，与原书对应。编译残留一条无害警告：`hyperref Warning: Ignoring empty anchor on input line 6`。
3. "the space(s) of classical fields" 的 (s) 未逐字保留，译作「经典场空间」；中文无单复数，若加「（一个或多个）」反伤文气。
4. "if X is compact" 译作「紧」（代数几何惯例），未译作「紧致的」。
5. 0.4 中 `A\otimes A` 与源文 `A ⊗_C A` 一致处，第一个 ⊗ 的 C 下标未重复标出（源文该处亦仅在下标行给出）。
6. 0.5 末句 "This is a very awkward thing to do however" 译作「然而，当同时处理 ! 与 * 运算时，这是一件非常笨拙的事」——把 however 的时间状语从句提前，语义不变。
7. 0.11 "ℛ(X) carries a natural filtration ℛ(X)_n" 译作「ℛ(X) 带有自然滤过 ℛ(X)_n」，未添加「分次」字样。

## 五、图表

本块无插图、无交换图需要 tikzcd。p.4 的 `⊗^{I,J}_{i_0,j_0}` 是带长下标的映射式（非交换图），用无编号显示式 `\[ … \]` 排印（单行长式，实测未超出版心），未用 `% DIAGRAM-MISSING`。

## 六、自检

- `\srcnum` 计数：0（= 任务书指标 0）
- 页标记：`% [p.1]` … `% [p.7]`，共 7 个，覆盖任务书 p.1–p.7
- 反斜杠：全部单写（`\chapter` 级命令无 `\\`），文件内无 Markdown 围栏
- 环境配平：`equation*` 10 对、`quote` 1 对；`\bdhead` 15 处（0.0、0.1、注、0.2–0.13）
- 编译：`源码/_check0001/check.tex`（`\input{../preamble}` + `\input{../chapters/00-01}`）用 xelatex 两遍，exit 0，6 页，0 错误，0 缺字，无 Overfull box
- 目视：110 dpi 逐页检查 p.1–p.6，题词、11 个编号公式、长图式、脚注、页眉（导言／手征代数）均正常；末页约 1/3 满（章末自然结束）
